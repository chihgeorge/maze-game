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
function run(inject = '') {
  const dir = mkdtempSync(join(tmpdir(), 'page-check-'));
  try {
    for (const f of ['index.html', 'sw.js', 'data']) cpSync(join(repo, f), join(dir, f), { recursive: true });
    if (inject) {
      const html = readFileSync(join(dir, 'index.html'), 'utf8');
      assert.ok(html.includes('</body>'));
      writeFileSync(join(dir, 'index.html'), html.replace('</body>', `<script>${inject}</script>\n</body>`));
    }
    const r = spawnSync(process.execPath, [script], { cwd: dir, encoding: 'utf8', timeout: 150000 });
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
