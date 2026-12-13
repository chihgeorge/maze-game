// Writes CHAR_FORM_PAIRS into index.html: which characters search treats as one (Japanese new form, Traditional, Simplified),
// so 551蓬萊 finds 551蓬莱 and 纪伊国屋 finds 紀伊國屋書店. Rule: docs/designs/chinese-names.md, Part 1.
// Run: node tools/char_form.mjs          (rewrites the line in index.html, prints the counts)
//      node tools/char_form.mjs --check  (exit 1 when the line differs from what the current data gives)
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repo = join(dirname(fileURLToPath(import.meta.url)), '..');
const LINE = /^const CHAR_FORM_PAIRS = '.*';$/m;
// 划 (to row) shares no meaning with 画 (picture); OpenCC joins them through 劃. Left out of every class.
const LEFT_OUT = new Set(['划']);

// One OpenCC table: [key, [values]] per line.
const table = name => readFileSync(join(repo, 'tools', 'opencc', `${name}.txt`), 'utf8').split('\n')
  .filter(l => l && !l.startsWith('#')).map(l => {
    const [k, v] = l.split('\t'), vs = v.split(' ');
    // CHAR_FORM_PAIRS is read back two code points at a time, so a longer entry would shift every pair after it.
    if ([k, ...vs].some(c => Array.from(c).length !== 1)) throw new Error(`${name}: not one character: ${l}`);
    return [k, vs];
  });

// Every character the page could search: the string values of the data files and index.html itself (labels are built from
// names, floor and zone names in these; KIND_ZH, ALIASES and the chip labels are in the page). A superset is safe: it only keeps more classes.
export function searchable(html) {
  const out = new Set(), add = s => { for (const c of s) out.add(c); };
  const walk = v => typeof v === 'string' ? add(v) : v && typeof v === 'object' && Object.values(v).forEach(walk);
  for (const f of readdirSync(join(repo, 'data')).filter(f => f.endsWith('.json'))) walk(JSON.parse(readFileSync(join(repo, 'data', f), 'utf8')));
  add(html.replace(LINE, ''));
  return out;
}

export function pairs(text) {
  const JP = table('JPShinjitaiCharacters'), TS = table('TSCharacters'), ST = table('STCharacters');
  const jpAll = new Set(JP.flatMap(([k, vs]) => [k, ...vs])), jpKeys = new Set(JP.map(([k]) => k)), tsKeys = new Set(TS.map(([k]) => k));
  const tsOf = new Map();  // Simplified form -> the Traditional keys that give it
  for (const [k, vs] of TS) for (const v of vs) { if (!tsOf.has(v)) tsOf.set(v, new Set()); tsOf.get(v).add(k); }
  const stOf = new Map(ST);
  // Shared: a Simplified character that stands for two or more Traditional ones (发 for 發 and 髮). A Japanese-table character never is.
  const shared = new Set([...ST.filter(([k, vs]) => vs.length >= 2).map(([k]) => k), ...[...tsOf].filter(([, ks]) => ks.size >= 2).map(([v]) => v)]
    .filter(c => !jpAll.has(c)));
  // A Traditional key that is also one of its own Simplified forms (阪 -> 阪 坂) is not joined to the others: 坂 is its own character.
  const selfKept = new Set(TS.filter(([k, vs]) => vs.length >= 2 && vs.includes(k)).map(([k]) => k));
  const parent = new Map(), find = x => { if (!parent.has(x)) parent.set(x, x); while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
  for (const [k, vs] of [...JP, ...TS.filter(([k]) => !selfKept.has(k)), ...ST]) for (const v of vs)
    if (v !== k && !shared.has(k) && !shared.has(v) && !LEFT_OUT.has(k) && !LEFT_OUT.has(v)) parent.set(find(k), find(v));
  const classes = new Map();
  for (const x of [...parent.keys()]) { const r = find(x); if (!classes.has(r)) classes.set(r, new Set()); classes.get(r).add(x); }
  const inText = c => [...c].some(x => text.has(x));
  // A shared character joins a class only when exactly one of its candidates occurs in the text; itself counts when it is one of its own Traditional forms (面).
  for (const s of [...shared].filter(s => !LEFT_OUT.has(s)).sort()) {
    const trad = new Set([...stOf.get(s) ?? [], ...tsOf.get(s) ?? []].filter(t => !LEFT_OUT.has(t)));
    const cands = new Set([...trad].map(t => t === s ? 'self' : parent.has(t) ? find(t) : null).filter(Boolean));
    const hit = [...cands].filter(r => r === 'self' ? text.has(s) : inText(classes.get(r)));
    if (hit.length === 1 && hit[0] !== 'self') classes.get(hit[0]).add(s);
  }
  const out = [], multi = [];
  for (const c of classes.values()) {
    if (!inText(c)) continue;
    const jp = [...c].filter(x => jpKeys.has(x)).sort(), tr = [...c].filter(x => tsKeys.has(x)).sort();
    if (jp.length > 1) multi.push([...c].sort().join(''));
    const target = jp[0] ?? tr[0] ?? [...c].sort()[0];
    for (const x of c) if (x !== target) out.push([x, target]);
  }
  return { pairs: out.sort((a, b) => a[0].codePointAt(0) - b[0].codePointAt(0)), multi: multi.sort() };
}

export const line = ps => `const CHAR_FORM_PAIRS = '${ps.map(([a, b]) => a + b).join('')}';`;

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const file = join(repo, 'index.html'), html = readFileSync(file, 'utf8');
  if (!LINE.test(html)) { console.error('index.html has no CHAR_FORM_PAIRS line'); process.exit(1); }
  const { pairs: ps, multi } = pairs(searchable(html)), want = line(ps);
  console.log(`${ps.length} pairs, ${Buffer.byteLength(want)} bytes; classes with two Japanese forms: ${multi.join(' ') || 'none'}`);
  if (process.argv.includes('--check')) {
    if (html.match(LINE)[0] !== want) { console.error('CHAR_FORM_PAIRS is stale: run node tools/char_form.mjs'); process.exit(1); }
  } else writeFileSync(file, html.replace(LINE, want));
}
