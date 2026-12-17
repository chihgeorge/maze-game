// Opens index.html in headless Chromium and fails when the page's own self-check fails.
// Run from the repo root: node tools/page_check.mjs  (needs: npm i --no-save playwright && npx playwright install chromium)
// It serves the repo on a local port, waits for begin()'s deferred screen checks (screenChecksRan), then reads
// checkFailed, tally() and console errors.
import { createServer } from 'node:http';
import { readFile, writeFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { chromium } from 'playwright';

const root = process.cwd();
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webmanifest': 'application/manifest+json' };
const server = createServer(async (req, res) => {
  const path = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)).replace(/^([/\\])+/, '');
  if (path.split(/[\\/]/).some(seg => seg.startsWith('.'))) { res.writeHead(403).end(); return; }  // no .git, .github or ../: page JavaScript in a pull request must not read the checkout
  try {
    const body = await readFile(join(root, path || 'index.html'));
    res.writeHead(200, { 'Content-Type': types[extname(path || 'index.html')] ?? 'application/octet-stream' }).end(body);
  } catch { res.writeHead(404).end(); }
});
await new Promise(ok => server.listen(0, '127.0.0.1', ok));
const url = `http://127.0.0.1:${server.address().port}/`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 375, height: 812 } });
const errors = [];
page.on('console', m => {
  if (m.type() === 'error') errors.push(m.text());
  if (m.type() === 'warning' && /screen checks were skipped/.test(m.text())) errors.push(m.text());  // screenChecksRan is set on a skip too
});
page.on('pageerror', e => errors.push('uncaught: ' + e.message));
const missing = [];  // every failed load: a missing data file would make the page skip the checks that need it
page.on('response', r => { if (r.status() >= 400) missing.push(`${r.status()} ${r.url()}`); });
page.on('requestfailed', r => missing.push(`${r.failure()?.errorText ?? 'failed'} ${r.url()}`));  // a network-level failure has no response
let result;
try {
  await page.goto(url);
  await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan, null, { timeout: 90000 });
  result = await page.evaluate(() => ({ checkFailed, tally: tally(), lost: keywordsLost(), formsLost: formsLost() }));
  // --routes <file>: write one line per route (start, switch, destination, the nodes and links it walks), sorted, for a before/after diff of a change to routing or data.
  const routesAt = process.argv.indexOf('--routes');
  if (routesAt > 0) {
    if (!process.argv[routesAt + 1]) throw new Error('--routes needs a file name');
    const t0 = Date.now();
    const lines = await page.evaluate(() => {
      const key = p => `${p.type}|${p.node}|${p.base ?? p.name}`;
      const walk = (a, b, ban) => {
        try {
          const steps = a.node === b.node ? [] : routeFor(world, a.node, b.node, ban);
          return steps ? steps.map(s => s.node + (s.edge.link ? '~' + s.edge.link.id : '')).join(' ') : 'none';
        } catch (e) { return 'error ' + e.message; }
      };
      const start = world.starts.find(p => p.name === START_NAME), out = [];
      for (const p of world.places) for (const [n, ban] of [['any', []], ['free', STEP_FREE_BAN]]) out.push(`home ${n} ${key(p)} ${walk(start, p, ban)}`);
      const sb = [...new Map(world.places.filter(p => String(p.node).startsWith('sb-')).map(p => [p.node, p])).values()];
      for (const a of sb) for (const b of sb) out.push(`sb ${a.node} > ${b.node} ${walk(a, b, [])}`);
      return out.sort();
    });
    await writeFile(process.argv[routesAt + 1], lines.join('\n') + '\n');
    console.log(`routes: ${lines.length} lines in ${Date.now() - t0} ms`);
  }
  // The first-person home (docs/designs/home-versions.md): with it stored, the same load still runs every screen check, then opens free walking in first person.
  await page.evaluate(() => localStorage.setItem('umeda.home.v1', 'first'));
  await page.reload();
  await page.waitForFunction(() => typeof screenChecksRan !== 'undefined' && screenChecksRan, null, { timeout: 90000 });
  result.firstHome = await page.evaluate(() => ({ checkFailed, layout: ui.layout, view: ui.view, at: roam.at }));
} catch (e) {  // e.g. the page died before its deferred checks: show what it logged, not only the timeout
  console.error(`page check failed: ${e.message.split('\n')[0]}`);
  for (const line of errors.concat(missing)) console.error('  ' + line);
} finally {
  await browser.close();
  server.close();
}
if (!result) process.exit(1);
// The browser logs every failed load as a console error without its URL; failed loads are judged by URL in missing instead.
const real = errors.filter(e => !/^Failed to load resource/.test(e)).concat(missing);
console.log(result.tally);
const tallyErrors = Number(/error (\d+)/.exec(result.tally)?.[1] ?? NaN);
if (result.lost.length) real.push(`keywords that miss a place of their shop in the rows shown: ${result.lost.join(', ')}`);
if (result.formsLost.length) real.push(`searches that lose rows to character forms: ${result.formsLost.slice(0, 20).join(', ')}`);
const fh = result.firstHome ?? { error: "the reload with the first-person home stored did not finish" };
if (fh.checkFailed || fh.layout !== 'roam' || fh.view !== (fh.at ? 'first' : 'top')) real.push(`the first-person home did not open: ${JSON.stringify(fh)}`);
if (result.checkFailed || tallyErrors !== 0 || real.length) {
  console.error(`page check failed: checkFailed=${result.checkFailed}, tally errors=${tallyErrors}`);
  for (const e of real) console.error('  ' + e);
  process.exit(1);
}
console.log('page check passed');
