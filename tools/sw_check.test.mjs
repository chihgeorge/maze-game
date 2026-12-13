// Runs sw.js against a fake browser (caches, fetch, events) to check the offline set: saved whole, answered whole, replaced whole.
// Run from anywhere: node --test tools/sw_check.test.mjs  (no browser needed). zone_reach.js checks sw.js lists every data file the page reads.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { appendFileSync, chmodSync, cpSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repo = join(dirname(fileURLToPath(import.meta.url)), '..');
const source = readFileSync(join(repo, 'sw.js'), 'utf8');
const origin = 'https://site.test', base = origin + '/';

// The same substitution as the sed line in tools/deploy.sh, read from that file so the two cannot drift apart.
function stamp(version) {
  const m = /sed "s\/([^/]+)\/([^/]+)\/" sw\.js/.exec(readFileSync(join(repo, 'tools', 'deploy.sh'), 'utf8'));
  assert.ok(m, 'deploy.sh has the sed line that stamps sw.js');
  const out = source.replace(m[1], m[2].replace('$version', version));
  assert.ok(out.includes(`VERSION = '${version}'`), 'the sed pattern matches sw.js');
  return out;
}

// One fake origin: `caches` survives between service workers, `net` is what the server answers now.
function browser() {
  const store = new Map(), net = { deploy: 'd1', calls: [] };
  const caches = {
    open: async name => {
      if (!store.has(name)) store.set(name, new Map());
      const c = store.get(name), key = r => new URL(typeof r === 'string' ? r : r.url, base);
      return {
        addAll: async reqs => { const got = await Promise.all(reqs.map(r => fetch(r))); reqs.forEach((r, i) => c.set(key(r).href, got[i])); },
        match: async (r, o) => { const u = key(r); if (o?.ignoreSearch) u.search = ''; return c.get(u.href)?.clone(); },
      };
    },
    keys: async () => [...store.keys()],
    delete: async name => store.delete(name),
  };
  const fetch = async r => { net.calls.push({ url: r.url ?? r, cache: r.cache }); return new Response(`${net.deploy} ${new URL(r.url ?? r, base).pathname}`); };
  return { store, net, caches, fetch };
}

function worker(code, b) {
  const on = {}, took = { over: 0 }, tabs = ['tab1'];
  const self = { addEventListener: (type, fn) => { on[type] = fn; }, skipWaiting: async () => { took.over++; }, clients: { claim: async () => {}, matchAll: async () => tabs.map(id => ({ id })) } };
  const Req = class extends Request { constructor(u, o) { super(new URL(u, base), o); } };
  new Function('self', 'caches', 'fetch', 'location', 'Request', code)(self, b.caches, b.fetch, { origin }, Req);
  const run = async type => { let p; on[type]({ waitUntil: x => { p = x; } }); await p; };
  const get = async (url, method = 'GET') => {
    let answer = null;
    on.fetch({ request: new Request(new URL(url, base), { method }), respondWith: r => { answer = r; } });
    return answer && (await answer).text();
  };
  return { install: () => run('install'), activate: () => run('activate'), message: async (data, from = 'tab1') => { let p; on.message?.({ data, source: { id: from }, waitUntil: x => { p = x; } }); await p; }, took, tabs, get };
}

const files = JSON.parse(/FILES = (\[[^\]]+\])/.exec(source)[1].replaceAll("'", '"'));

// Value: protects=the page and data on a phone come from one deploy; fails_when=a file is answered from the network or from another set, or a new set is not saved whole before the old one goes; why_new=no check ran sw.js; seam=fake caches and fetch, not a browser; no_claim=a real browser's install and update timing; extended: fails_when activate deletes a cache whose name does not start with umeda- (no_claim: caches of another app on the same origin in a real browser)
test('the saved set is fetched past the HTTP cache, answered with no network, and replaced as a whole', async () => {
  const b = browser();
  const v1 = worker(stamp('aaaaaaaaaaaa'), b);
  await v1.install();
  assert.equal(b.net.calls.length, files.length, 'install fetches each file once');
  assert.ok(b.net.calls.every(c => c.cache === 'reload'), 'install skips the HTTP cache');
  await v1.activate();
  b.net.deploy = 'd2'; b.net.calls.length = 0;  // a new deploy is live, but this worker's set stays
  for (const f of files) assert.equal(await v1.get(f), `d1 /${f.replace('./', '')}`, f);
  assert.equal(await v1.get('/?fps&dpr=1.5'), 'd1 /', 'a query opens the saved page');
  assert.equal(b.net.calls.length, 0, 'saved files never wait on the network');
  const v2 = worker(stamp('bbbbbbbbbbbb'), b);
  await v2.install();
  assert.equal(await v1.get('data/umeda-zones.json'), 'd1 /data/umeda-zones.json', 'while the new set installs the old worker still answers from its own set');
  assert.equal(v2.took.over, 0, 'an installed set waits: it must not take over a page that may still be reading its data');
  await v2.message('hello');
  assert.equal(v2.took.over, 0, 'only the take-over message lets it take over');
  v2.tabs.push('tab2');  // a second tab of the page is open and still loading
  await v2.message('take-over', 'tab1');
  assert.equal(v2.took.over, 0, 'one tab saying take-over must not switch another tab that is still reading its data');
  await v2.message('take-over', 'tab2');
  assert.equal(v2.took.over, 1, 'it takes over once every open tab holds all its data');
  await b.caches.open('other-app');  // a cache this site's worker did not make
  await v2.activate();
  assert.deepEqual([...b.store.keys()].sort(), ['other-app', 'umeda-bbbbbbbbbbbb'], 'activate deletes the old set and only caches named umeda-');
  for (const f of files) assert.match(await v2.get(f), /^d2 /, f);
});

// Value: protects=only this site's own files are saved, and a local edit is not hidden; fails_when=sw.js answers for other hosts, POSTs or api/answers from the cache, or an unstamped copy answers at all; why_new=no check ran sw.js; seam=fake caches and fetch; no_claim=Vercel's handling of api/answers
test('other hosts, POSTs, api/answers and an unstamped copy go to the network', async () => {
  const b = browser();
  const w = worker(stamp('cccccccccccc'), b);
  await w.install(); await w.activate();
  b.net.deploy = 'd2';
  assert.equal(await w.get('https://www.google.com/maps'), null);
  assert.equal(await w.get('api/answers', 'POST'), null);
  assert.equal(await w.get('api/answers'), 'd2 /api/answers');
  const local = worker(source, browser());
  await local.install(); await local.activate();
  assert.equal(await local.get('index.html'), null, 'the unstamped repo copy leaves every request to the network');
});

// Value: protects=every changed deploy gets a new cache name, so phones fetch the new set, and an unchanged redeploy keeps the saved one; fails_when=deploy.sh leaves index.html, sw.js or a data file out of the hash, or stops stamping the deployed sw.js; extended: fails_when deploy.sh stops deleting an api/ folder an older deploy left (its function would go live again); why_new=stamp() above only reads the sed line, nothing ran deploy.sh; seam=none; no_claim=the Vercel upload (a fake vercel on PATH stands in)
test('deploy.sh stamps a new version whenever the page, sw.js or a data file changes', () => {
  const dir = mkdtempSync(join(tmpdir(), 'deploy-check-')), data = files.filter(f => f.startsWith('data/'));
  try {
    for (const f of ['index.html', 'sw.js', 'package.json', 'tools/deploy.sh', ...data]) cpSync(join(repo, f), join(dir, f));
    mkdirSync(join(dir, 'bin'));
    writeFileSync(join(dir, 'bin', 'vercel'), '#!/bin/sh\nexit 0\n'); chmodSync(join(dir, 'bin', 'vercel'), 0o755);
    // PATH holds only the fake vercel and the system tools, so the real vercel can never run from here
    const deploy = () => {
      const r = spawnSync('/bin/sh', ['tools/deploy.sh'], { cwd: dir, env: { PATH: `${join(dir, 'bin')}:/usr/bin:/bin` }, encoding: 'utf8' });
      assert.equal(r.status, 0, r.stderr);
      const out = readFileSync(join(dir, '.site', 'umeda-underground', 'sw.js'), 'utf8'), v = /VERSION = '([0-9a-f]{12})'/.exec(out)?.[1];
      assert.ok(v, 'the deployed sw.js carries a 12-character hash');
      assert.equal(out, readFileSync(join(dir, 'sw.js'), 'utf8').replace("VERSION = 'unstamped'", `VERSION = '${v}'`), 'only the version changes in the deployed sw.js');
      return v;
    };
    const site = join(dir, '.site', 'umeda-underground');
    mkdirSync(join(site, 'api'), { recursive: true }); writeFileSync(join(site, 'api', 'answers.mjs'), '');  // left by an older deploy
    let v = deploy();
    assert.deepEqual(readdirSync(site).sort(), ['data', 'index.html', 'package.json', 'sw.js'], 'the deployed folder holds only the page, sw.js, package.json and data/: an old api/ function is gone');
    // extended 2026-12-11 (eng review E3): fails_when a data file is in sw.js FILES but deploy.sh does not copy it (the install's addAll gets a 404 and phones never take the new set), or the other way round
    assert.deepEqual(readdirSync(join(site, 'data')).sort(), data.map(f => f.slice('data/'.length)).sort(), 'the deployed data/ holds exactly the data files sw.js saves for offline use');
    assert.equal(deploy(), v, 'the same files give the same version');
    for (const f of ['index.html', 'sw.js', ...data]) {
      appendFileSync(join(dir, f), '\n');
      const next = deploy();
      assert.notEqual(next, v, `a change to ${f} gives a new version`);
      v = next;
    }
    assert.ok(readFileSync(join(dir, 'sw.js'), 'utf8').includes("VERSION = 'unstamped'"), 'the repo copy of sw.js stays unstamped');
  } finally { rmSync(dir, { recursive: true, force: true }); }
});
