// Runs tools/page_check.mjs against a throwaway copy of the page, each copy changed in one way, and reads its exit code and output.
// Run: node --test tools/page_check.test.mjs  (needs playwright and chromium, as page_check does)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repo = join(dirname(fileURLToPath(import.meta.url)), '..');
const script = join(repo, 'tools', 'page_check.mjs');

// Copies what index.html loads (itself, sw.js, data/), adds `inject` as a script after the page's own, and runs page_check there.
function run(inject = '', drop = '') {
  const dir = mkdtempSync(join(tmpdir(), 'page-check-'));
  try {
    for (const f of ['index.html', 'sw.js', 'data']) cpSync(join(repo, f), join(dir, f), { recursive: true });
    if (drop) rmSync(join(dir, drop));
    if (inject) {
      const html = readFileSync(join(dir, 'index.html'), 'utf8');
      assert.ok(html.includes('</body>'));
      writeFileSync(join(dir, 'index.html'), html.replace('</body>', `<script>${inject}</script>\n</body>`));
    }
    const r = spawnSync(process.execPath, [script], { cwd: dir, encoding: 'utf8', timeout: 420000 });  // a slow CI runner took 152 s for one run on 2026-12-18 (77 s on main the same day), and 250 s on main on 2026-12-20 after the street maps
    return { code: r.status, out: r.stdout, err: r.stderr };
  } finally { rmSync(dir, { recursive: true, force: true }); }
}

// Value: protects=the harness copy is complete, so the red cases below fail for their own reason; fails_when=index.html starts loading a file this copy leaves out, or page_check fails a clean page; why_new=no test ran page_check before; seam=none; no_claim=the real repo's page passes (CI runs that)
test('a clean copy passes', () => {
  const r = run();
  assert.equal(r.code, 0, r.err);
  assert.match(r.out, /page check passed/);
});

// Value: protects=an uncaught error after load fails the check; fails_when=page_check stops listening to pageerror; why_new=no test of page_check; seam=none; no_claim=errors thrown before page_check attaches its listeners
test('an uncaught error fails the check', () => {
  const r = run(`setTimeout(() => { throw new Error('pc-test-boom'); });`);
  assert.equal(r.code, 1);
  assert.match(r.err, /uncaught: pc-test-boom/);
});

// Value: protects=a load with no response (connection refused) fails the check and names its URL; fails_when=page_check drops the requestfailed listener, or the "Failed to load resource" filter swallows it with no URL; why_new=no test of page_check; seam=none; no_claim=other net:: error kinds
test('a network-level failed load fails the check and names the URL', () => {
  const r = run(`fetch('http://127.0.0.1:1/pc-test').catch(() => {});`);
  assert.equal(r.code, 1);
  assert.match(r.err, /http:\/\/127\.0\.0\.1:1\/pc-test/);
});

// Value: protects=route errors counted by tally() fail the check even with checkFailed false; fails_when=page_check stops parsing "error N" or accepts a non-zero count; why_new=no test of page_check; seam=none; no_claim=the real tally() counts errors correctly
test('tally() errors fail the check', () => {
  const r = run(`tally = () => 'tally: ok 1 same 0 none 0 error 2';`);
  assert.equal(r.code, 1);
  assert.match(r.err, /tally errors=2/);
  assert.match(r.err, /checkFailed=false/);
});

// Value: protects=a load that skipped the deferred screen checks does not count as a pass; fails_when=page_check passes when runScreenChecks only warned and set screenChecksRan; why_new=REGRESSION: page_check reads screenChecksRan as "ran", but it is also set on a skip; seam=none; no_claim=why a CI load would see player input
test('skipped screen checks fail the check', () => {
  const r = run(`playerActed = true;`);  // the same flag real input sets; runScreenChecks then skips and only warns
  assert.equal(r.code, 1, 'page_check passed a load whose screen checks were skipped:\n' + r.out);
  assert.match(r.err, /screen checks were skipped/);
});

// Value: protects=a failed page self-check fails CI on its own; fails_when=page_check stops reading checkFailed; why_new=only a manual probe covered it; seam=none; no_claim=any one self-check is right
test('checkFailed fails the check', () => {
  const r = run(`checkFailed = true;`);  // the flag alone, without check()'s console line
  assert.equal(r.code, 1);
  assert.match(r.err, /checkFailed=true/);
});

// Value: protects=a console error that is not a load failure fails the check and is printed; fails_when=page_check stops collecting console errors or the load-failure filter widens; why_new=no test failed without that collection; seam=none; no_claim=console.warn lines other than the skip
test('a console error fails the check and is printed', () => {
  const r = run(`console.error('pc-test-console');`);
  assert.equal(r.code, 1);
  assert.match(r.err, /pc-test-console/);
});

// Value: protects=a missing data file fails the check and names the URL; fails_when=page_check stops recording responses of 400 and up; why_new=only a manual probe covered it; seam=none; no_claim=the required underground file (that one stops the page before its checks; the timeout path was probed by hand)
test('a missing data file fails the check and names it', () => {
  const r = run('', join('data', 'umeda-zones.json'));
  assert.equal(r.code, 1);
  assert.match(r.err, /404 \S+\/data\/umeda-zones\.json/);
});

// Value: protects=page JavaScript cannot read dot-led paths such as .git from the checkout; fails_when=the dot-segment guard is removed or loosened; why_new=only a manual probe covered it; seam=none; no_claim=other ways out of the served folder
test('a dot-led path is refused', () => {
  const r = run(`fetch('/.git/config');`);
  assert.equal(r.code, 1);
  assert.match(r.err, /403 \S+\/\.git\/config/);
});

// Value: protects=CHAR_FORM_PAIRS in index.html matches the current data and OpenCC tables; fails_when=data or the page gains a character form, or tools/char_form.mjs changes, without a rerun;
//   why_new=new generated constant; seam=none; no_claim=variant pairs OpenCC lacks
test('CHAR_FORM_PAIRS is up to date', () => {
  const r = spawnSync(process.execPath, [join(repo, 'tools', 'char_form.mjs'), '--check'], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
});

// Value: protects=the class rule: Japanese-table edges are kept, a shared Simplified character joins a class only when exactly one candidate occurs in the text, and 划 stays out of 画;
//   fails_when=麺 is treated as shared again, 面 joins 麺, 发 joins a class when both 発 and 髪 occur, or the 划 exception is dropped; why_new=new rule; seam=the searchable text passed in; no_claim=OpenCC's pairs
test('the character-form class rule', async () => {
  const { pairs } = await import('./char_form.mjs');
  const map = text => new Map(pairs(new Set(text)).pairs);
  const a = map('面方麺麵发発髪画');
  assert.equal(a.get('麵'), '麺');
  assert.equal(a.get('面'), undefined);
  assert.equal(a.get('发'), undefined);
  assert.equal(a.get('划'), undefined);
  const b = map('发発');
  assert.equal(b.get('发'), '発');
  assert.equal(b.get('發'), '発');
  // 阪 is also one of its own Simplified forms (阪 -> 阪 坂), so 坂 stays its own character.
  const c = map('阪坂');
  assert.equal(c.get('坂'), undefined);
  assert.equal(c.get('阪'), undefined);
});
