// Prints the test routes over the corridor data plus the zone graph. Run: node tools/zone_routes.js
// It takes findRoute and zoneEdges straight out of index.html, so the route rules cannot drift apart. It routes over the underground edges plus the zone links in one search, which is what routeFor() in index.html does for a zone destination; for two corridor nodes routeFor() tries the corridors alone first, and this tool does not.
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const page = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const code = page.slice(page.indexOf('// Shortest route over the edges'), page.indexOf('// One instruction per landmark'));
const { findRoute, zoneEdges, STEP_FREE_BAN } = new Function(code + '; return { findRoute, zoneEdges, STEP_FREE_BAN };')();
const read = f => JSON.parse(fs.readFileSync(path.join(root, 'data', f), 'utf8'));
const data = read('umeda-underground.json'), zones = read('umeda-zones.json'), anchors = read('umeda-zone-anchors.json');
const nameOf = Object.fromEntries(zones.zones.map(z => [z.id, `${z.facility} ${z.floor}`]));
const TESTS = [  // from, to, step-free only, 'none' when there must be no route
  ['ground', 'whity-b1'], ['kitashinchi-b1', 'hanshin-east-b2'], ['ground', 'diamor-b1', true],
  ['diamor-b1', 'ekimae1-b1'], ['ekimae4-b2', 'ekimae3-b2'], ['whity-b1', 'ekimae3-b2'], ['kitashinchi-b1', 'ekimae2-b2', true],
  ['ground', 'northgate-10f'], ['kitashinchi-b1', 'ekimae2-2f', true], ['whity-b1', 'osaka-st-5f'], ['ground', 'hep5-7f'],
  ['twin-south-b1', 'twin-south-9f'], ['midosuji-north-b1', 'hankyu-st-1f', true], ['midosuji-north-b1', 'yodobashi-2f'], ['ground', 'yodobashi-deck-2f', true],
  // Value: protects=阪神梅田本店 1F to 9F is ridden with no steps by the sourced lifts x08, x06, x09 to x13; fails_when=one of them is dropped, loses step_free yes or changes its zones;
  //   why_new=the B1 to 9F row above allows stairs and passes with any step_free value; seam=none; no_claim=that the lifts are step-free on site (source not verified)
  ['twin-south-1f', 'twin-south-9f', true],
  // Value: protects=x07 (阪神 B1 to 1F) stays out of step-free routes while no B1 door has a source (see TODOS.md, Group E); fails_when=x07 gets step_free yes, or another step-free link leaves 阪神 B1;
  //   why_new=every other row only asks that a route exists; seam=none; no_claim=the page's routes over the corridor nodes inside the store outline (this tool has none for 阪神 B1). Take the row out when a B1 door has a source.
  ['twin-south-b1', 'twin-south-9f', true, 'none'],
];
for (const [from, to, stepFree, none] of TESTS) {
  const steps = findRoute([...data.edges, ...zoneEdges(zones, anchors, from, to)], from, to, stepFree ? STEP_FREE_BAN : []);
  console.log(`\n${nameOf[from]} → ${nameOf[to]}${stepFree ? '（完全無階梯）' : ''}`);
  if (!steps) { console.log(none ? '  沒有路線（應該沒有）' : '  沒有路線'); if (!none) process.exitCode = 1; continue; }
  if (none) { console.log('  不該有路線：'); process.exitCode = 1; }
  const parts = []; let m = 0;
  for (const { edge } of steps) {
    if (!edge.link) { m += edge.length_m; continue; }
    if (m) parts.push(`通道 ${m} m`); m = 0;
    parts.push(`[${edge.link.id} ${edge.link.type} ${edge.link.name}${{ none: '・未核對', guess: '・推測' }[edge.link.verified] ?? ''}]`);
  }
  if (m) parts.push(`通道 ${m} m`);
  console.log('  ' + parts.join(' → '));
}
// Value: protects=no route over the real data rides one zone link twice, with no switch, no stairs or step-free; fails_when=findRoute() keeps an answer that rides a link twice (checked: returning the first answer gives 4, e.g. g07,w17,w18,g07);
//   why_new=the selfCheck cases use made-up zones only; seam=none; no_claim=the page's world (no 1F and 2F corridors, no building zones, and no corridors-first try of routeFor()), or that each route is the best one
const points = [...zones.zones.map(z => z.id), ...new Set([...Object.values(anchors.zone_nodes).flat(), ...Object.values(anchors.connector_nodes).flatMap(Object.values)])];
let swept = 0, repeats = 0;
for (const from of points) for (const to of points) for (const ban of from === to ? [] : [[], ['stairs'], STEP_FREE_BAN]) {
  const ids = findRoute([...data.edges, ...zoneEdges(zones, anchors, from, to)], from, to, ban)?.filter(s => s.edge.link).map(s => s.edge.link.id) ?? [];
  swept++;
  if (new Set(ids).size < ids.length) { repeats++; process.exitCode = 1; console.log(`\n同一條連接走了兩次：${from} → ${to} [${ban.join() || '無限制'}] ${ids.join(' → ')}`); }
}
console.log(`\n${points.length} 個起訖點、${swept} 次搜尋：${repeats ? `${repeats} 條路線把同一條連接走了兩次` : '沒有路線把同一條連接走兩次'}`);
