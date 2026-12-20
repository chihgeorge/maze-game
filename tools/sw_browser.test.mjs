// Opens the page in headless Chromium across two deploys of sw.js: the open pages send take-over, the new saved set replaces the old one, and an offline open gets the new set.
// Run: node --test tools/sw_browser.test.mjs  (needs playwright and chromium, as page_check does). tools/sw_check.test.mjs covers sw.js alone with no browser.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { readFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { dirname, extname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const repo = join(dirname(fileURLToPath(import.meta.url)), '..');
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json' };

// Serves a throwaway copy of the page (index.html, sw.js, data/) on a local port; files are read on each request, so a test can deploy again by writing them.
async function site() {
  const dir = mkdtempSync(join(tmpdir(), 'sw-browser-'));
  for (const f of ['index.html', 'sw.js', 'data']) cpSync(join(repo, f), join(dir, f), { recursive: true });
  const server = createServer(async (req, res) => {
    const path = new URL(req.url, 'http://x').pathname.slice(1) || 'index.html';
    let body;
    try { body = await readFile(join(dir, path)); } catch { res.writeHead(404).end(); return; }
    res.writeHead(200, { 'Content-Type': types[extname(path)] ?? 'application/octet-stream' }).end(body);
  });
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  return { dir, url: `http://127.0.0.1:${server.address().port}/`, close: () => { server.close(); rmSync(dir, { recursive: true, force: true }); } };
}

// Value: protects=two open tabs of an old deploy switch to a new deploy's saved set only through the page's take-over message, and offline opens get the new set; fails_when=index.html stops posting take-over to the waiting worker, or sw.js's client ids never all match in a real browser; why_new=sw_check fakes clients and never runs index.html, and the two-deploy browser run was by hand; seam=none; no_claim=that take-over waits for the data (data loads fast here), iOS Safari
test('two open tabs hand over to a new deploy, and an offline open gets the new set', { timeout: 240000 }, async () => {
  const { dir, url, close } = await site();
  const sw = readFileSync(join(repo, 'sw.js'), 'utf8');
  const deploy = v => writeFileSync(join(dir, 'sw.js'), sw.replace("VERSION = 'unstamped'", `VERSION = '${v}'`));  // what tools/deploy.sh does; sw_check tests its sed line
  const browser = await chromium.launch();
  try {
    const context = await browser.newContext();
    const keys = p => p.evaluate(async () => (await caches.keys()).sort().join()).catch(() => '');  // '' while the page reloads itself
    const open = async () => {
      const p = await context.newPage();
      await p.goto(url);
      await p.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan && navigator.serviceWorker.controller, null, { timeout: 90000 });
      return p;
    };
    deploy('aaaaaaaaaaaa');
    const tab1 = await open(), tab2 = await open();
    assert.equal(await keys(tab1), 'umeda-aaaaaaaaaaaa');
    await tab2.keyboard.press('Shift');  // tab2 is in use; tab1 was never touched

    const html = join(dir, 'index.html');
    writeFileSync(html, readFileSync(html, 'utf8').replace('</body>', '<!-- deploy-2 --></body>'));  // inside body: page.content() leaves out nodes after </html>
    deploy('bbbbbbbbbbbb');
    await tab1.evaluate(async () => (await navigator.serviceWorker.getRegistration()).update());
    const until = Date.now() + 30000;
    while ((await keys(tab1)) !== 'umeda-bbbbbbbbbbbb' && Date.now() < until) await new Promise(ok => setTimeout(ok, 200));
    assert.equal(await keys(tab1), 'umeda-bbbbbbbbbbbb', 'both tabs sent take-over, so the new set took over and the old set went');
    assert.equal(await tab2.evaluate(() => navigator.serviceWorker.controller.state), 'activated');
    await tab1.waitForFunction(() => document.body.innerHTML.includes('deploy-2'), null, { timeout: 30000 });  // the untouched tab moved to the new page by itself
    assert.ok(!(await tab2.content()).includes('deploy-2'), 'the tab in use keeps its page');
    await tab2.click('#newSet');
    await tab2.waitForFunction(() => document.body.innerHTML.includes('deploy-2'), null, { timeout: 30000 });

    await context.setOffline(true);
    const off = await context.newPage();
    await off.goto(url);
    assert.ok((await off.content()).includes('deploy-2'), 'an offline open gets the page of the new deploy');
    assert.equal(await off.evaluate(() => fetch('data/umeda-zones.json').then(r => r.ok)), true, 'and its data');
  } finally {
    await browser.close();
    close();
  }
});

// Value: protects=a deploy with a broken main data file is replaced by the next deploy on the phone's next reload; fails_when=the page whose data failed to load stops sending take-over, so the fixed set waits until every tab closes; why_new=the two-tab test only loads good data; seam=none; no_claim=a page that throws before its data loads, iOS Safari
test('a page whose data failed to load lets a fixed deploy take over', { timeout: 150000 }, async () => {
  const { dir, url, close } = await site();
  const sw = readFileSync(join(repo, 'sw.js'), 'utf8'), main = join(dir, 'data/umeda-underground.json'), good = readFileSync(main);
  const deploy = v => writeFileSync(join(dir, 'sw.js'), sw.replace("VERSION = 'unstamped'", `VERSION = '${v}'`));
  const browser = await chromium.launch();
  try {
    const page = await (await browser.newContext()).newPage();
    writeFileSync(main, '{ broken'); deploy('aaaaaaaaaaaa');
    await page.goto(url);
    await page.waitForFunction(() => navigator.serviceWorker.controller && $('hudText').textContent.includes('資料檔讀不到'), null, { timeout: 90000 });
    writeFileSync(main, good); deploy('bbbbbbbbbbbb');
    await page.evaluate(async () => (await navigator.serviceWorker.getRegistration()).update());
    const until = Date.now() + 30000;
    const keys = () => page.evaluate(async () => (await caches.keys()).join()).catch(() => '');  // '' while the page reloads itself
    while (await keys() !== 'umeda-bbbbbbbbbbbb' && Date.now() < until) await new Promise(ok => setTimeout(ok, 200));
    assert.equal(await keys(), 'umeda-bbbbbbbbbbbb', 'the fixed set took over the failed page');
    await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan, null, { timeout: 90000 });
    assert.equal(await page.evaluate(() => checkFailed), false, 'and the page opens the fixed deploy by itself');
  } finally {
    await browser.close();
    close();
  }
});

// Value: protects=a deploy whose main script throws before it reads any data is replaced by the next deploy; fails_when=the take-over code only runs inside the main script's data branches, so a broken script never sends it; why_new=the failed-load test above keeps the script working; seam=none; no_claim=the visibilitychange resend (needs the browser to stop the worker), iOS Safari
test('a deploy whose main script throws lets a fixed deploy take over', { timeout: 150000 }, async () => {
  const { dir, url, close } = await site();
  const sw = readFileSync(join(repo, 'sw.js'), 'utf8'), html = join(dir, 'index.html'), good = readFileSync(html, 'utf8');
  const deploy = v => writeFileSync(join(dir, 'sw.js'), sw.replace("VERSION = 'unstamped'", `VERSION = '${v}'`));
  const keys = p => p.evaluate(async () => (await caches.keys()).join()).catch(() => '');  // '' while the page reloads itself
  const until = async (p, want) => { const end = Date.now() + 30000; while (await keys(p) !== want && Date.now() < end) await new Promise(ok => setTimeout(ok, 200)); };
  const browser = await chromium.launch();
  try {
    const page = await (await browser.newContext()).newPage(), errors = [];
    page.on('pageerror', e => errors.push(e.message));
    deploy('aaaaaaaaaaaa');
    await page.goto(url);
    await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan && navigator.serviceWorker.controller, null, { timeout: 90000 });
    writeFileSync(html, good.replace('const $ = id =>', "throw new Error('broken deploy'); const $ = id =>")); deploy('bbbbbbbbbbbb');
    await page.evaluate(async () => (await navigator.serviceWorker.getRegistration()).update());
    await until(page, 'umeda-bbbbbbbbbbbb');
    await page.reload();
    await page.waitForTimeout(500);
    assert.ok(errors.some(m => m.includes('broken deploy')), 'the broken deploy is the one open');
    writeFileSync(html, good); deploy('cccccccccccc');
    await page.evaluate(async () => (await navigator.serviceWorker.getRegistration()).update());
    await until(page, 'umeda-cccccccccccc');
    assert.equal(await keys(page), 'umeda-cccccccccccc', 'the fixed set took over the broken page');
    await page.reload();
    await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan, null, { timeout: 90000 });
    assert.equal(await page.evaluate(() => checkFailed), false, 'and a reload opens the fixed deploy');
  } finally {
    await browser.close();
    close();
  }
});

// Value: protects=the page still starts where navigator.serviceWorker is missing (plain http, some private windows); fails_when=the take-over code reads navigator.serviceWorker without a guard and throws before begin(); why_new=page_check always runs with service workers on; seam=none; no_claim=a real browser without service workers (an init script deletes the property)
test('the page starts and passes its self-check with no navigator.serviceWorker', { timeout: 150000 }, async () => {
  const { url, close } = await site();
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage(), errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.addInitScript(() => { delete Navigator.prototype.serviceWorker; });
    await page.goto(url);
    await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan, null, { timeout: 90000 });
    assert.equal(await page.evaluate(() => 'serviceWorker' in navigator), false, 'the init script took the property away');
    assert.equal(await page.evaluate(() => checkFailed), false);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    close();
  }
});
