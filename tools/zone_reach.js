// Counts the zones and building-floor shops that the page's own route finder reaches. Run: node tools/zone_reach.js [--json]
// It takes buildingZones, findRoute and zoneEdges straight out of index.html (as tools/zone_routes.js does), so the count is
// what the page routes, not a second rule. Two counts:
//   with guesses  - the zone graph as the page builds it: generated building floors, guessed links, corridor nodes from building outlines
//   sourced only  - no generated or guessed connector, and a zone's corridor nodes only from data/umeda-zone-anchors.json
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const page = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const a = page.indexOf('// Shortest route over the edges'), b = page.indexOf('// One instruction per landmark');
if (a < 0 || b < a) { console.error('zone_reach: the slice markers are not in index.html'); process.exit(1); }
const { findRoute, zoneEdges, buildingZones, badConnectors, STEP_FREE_BAN } = new Function(page.slice(a, b) + '; return { findRoute, zoneEdges, buildingZones, badConnectors, STEP_FREE_BAN };')();
const read = f => JSON.parse(fs.readFileSync(path.join(root, 'data', f), 'utf8'));
const data = read('umeda-underground.json'), buildings = read('umeda-buildings.json').buildings;
// The corridor edges a route may use: underground, 1F and 2F, and the joins between them, as the 1F and 2F tries of routeFor() in index.html (world.roamEdges). Its underground tries reach a part of the same zones.
const up = data.upper ?? { edges: [], joins: [] }, ids = new Set([...data.nodes, ...(up.nodes ?? [])].map(n => n.id));
const corridors = [...data.edges, ...up.edges, ...up.joins.filter(([a, b]) => ids.has(a) && ids.has(b)).map(([from, to]) => ({ from, to, direction: 'both', length_m: 0, type: 'flat', source: 'join' }))];
// One fixed start on the underground network: the node the drawing counts from.
const start = data.nodes.find(n => n.draw.x === 0 && n.draw.y === 0)?.id;
if (!start) { console.error('zone_reach: no node at draw 0,0 to start from'); process.exit(1); }

function count(sourcedOnly, ban) {
  const zones = read('umeda-zones.json'), anchors = read('umeda-zone-anchors.json'), made = buildingZones(zones, buildings);
  zones.zones.push(...made.zones);
  if (sourcedOnly) zones.connectors = zones.connectors.filter(c => c.verified !== 'guess');
  else {  // the same three lines as begin() in index.html
    zones.connectors.push(...made.connectors);
    for (const [z, ids] of Object.entries(made.nodes)) anchors.zone_nodes[z] = [...new Set([...(anchors.zone_nodes[z] ?? []), ...ids])];
  }
  // Shinsaibashi zones (sb-) are reached from their own stations, never from this Umeda start, so they are not counted.
  const counted = z => z !== 'ground' && !z.startsWith('sb-');
  const routed = zones.zones.map(z => z.id).filter(z => counted(z) && findRoute([...corridors, ...zoneEdges(zones, anchors, start, z)], start, z, ban));
  const shops = z => made.shops[z]?.length ?? 0, all = zones.zones.filter(z => counted(z.id));
  return { zones: routed.length, of_zones: all.length, shops: routed.reduce((n, z) => n + shops(z), 0), of_shops: all.reduce((n, z) => n + shops(z.id), 0), routed, shopsOn: shops };
}
// self-check: the data files the page reads, the files the service worker saves and the files deploy.sh copies are the same list
const names = (text, re) => [...text.matchAll(re)].map(m => m[1]).sort().join(' '), sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8'), sh = fs.readFileSync(path.join(root, 'tools', 'deploy.sh'), 'utf8');
const read_ = names(page, /(?:readData|optional)\('([\w-]+)'\)/g), saved = names(sw, /'data\/([\w-]+)\.json'/g), sent = names(sh, /data\/([\w-]+)\.json/g);
if (!read_ || read_ !== saved || read_ !== sent) { console.error(`zone_reach: the data file lists differ\n  index.html: ${read_}\n  sw.js:      ${saved}\n  deploy.sh:  ${sent}`); process.exit(1); }
// self-check: the zone file as written has no connector the page would leave out (the same rule as begin() in index.html)
const badLinks = badConnectors(read('umeda-zones.json')).map(c => c.id);
if (badLinks.length) { console.error(`zone_reach: connectors the page would leave out: ${badLinks.join(' ')}`); process.exit(1); }
// self-check: each zone_points entry names a zone and a corridor node the files have (the page takes a missing one for files out of step and only logs it)
const zf = read('umeda-zones.json'), zoneIds = new Set([...zf.zones, ...buildingZones(zf, buildings).zones].map(z => z.id));
const badPoints = Object.entries(read('umeda-zone-anchors.json').zone_points ?? {}).filter(([z, p]) => !zoneIds.has(z) || !ids.has(p.node)).map(([z]) => z);
if (badPoints.length) { console.error(`zone_reach: zone_points entries that name a zone or a corridor node the data does not have: ${badPoints.join(' ')}`); process.exit(1); }
const guesses = count(false), sourced = count(true);
// self-check: the top floors that only sourced lifts reach stay routed, and the building shops still land on them
// Value: protects=第1ビル 1F and ノースゲート B2 stay routed by sourced links with their shops; fails_when=their lift or entrance links are dropped, marked guess, or the zone id stops matching the building floor;
//   why_new=neither floor is on the way to a zone already listed here; seam=none; no_claim=that the links are right on site (unverified sources), or step-free reach
const mustReach = ['gfo-south-7f', 'gfo-north-9f', 'northgate-10f', 'northgate-b2', 'osaka-st-5f', 'ekimae1-1f', 'ekimae2-2f', 'ekimae3-2f', 'ekimae4-2f'].filter(z => !sourced.routed.includes(z) || !sourced.shopsOn(z));
if (mustReach.length) { console.error(`zone_reach: not routed by sourced links, or no shop on it: ${mustReach.join(' ')}`); process.exit(1); }
// self-check: the upper floor that sourced step-free lifts reach stays on a step-free route
// Value: protects=第2ビル 2F stays reachable with no steps by sourced lifts; fails_when=one of its lifts loses step_free yes, is dropped, or is marked guess;
//   why_new=the list above routes with stairs and escalators allowed, and zone_routes.js only prints its step-free route; seam=none; no_claim=that the lifts are step-free on site
const noSteps = ['ekimae2-2f'].filter(z => !count(true, STEP_FREE_BAN).routed.includes(z));
if (noSteps.length) { console.error(`zone_reach: not on a step-free route by sourced links: ${noSteps.join(' ')}`); process.exit(1); }
// self-check: the floors this graph gained on 2026-12-07 stay routed from the start as the page builds the graph, and the building shops still land on them
// Value: protects=阪神梅田本店 7F and 9F, 大阪梅田 2F and ヨドバシ梅田タワー 2F are routed from the default start and carry their building shops; fails_when=a zone's facility or floor stops matching the building data (the shops then land on a generated floor the sourced lifts do not reach), or the floor is cut off;
//   why_new=the sourced-only list cannot hold them (their way in is a corridor node from the building outline) and zone_routes.js does not read the building shops; seam=none; no_claim=that x01 to x13 are the links used (a dropped link is replaced by a guessed 館內上下 link here; zone_routes.js rides them), sourced-only or step-free reach
// twin-north-13f and southgate-8f are the top store floors of 阪急 and 大丸梅田 (2026-12-17), reached by the guessed 館內上下 chain.
// twin-north-b1 (before 2026-12-17 the generated bld:…ノース:-1) holds the 阪急うめだ本店 B1 floor-guide shops: without a route they are found by search but not reached
const mustReachGuess = ['twin-south-7f', 'twin-south-9f', 'hankyu-st-2f', 'yodobashi-2f', 'twin-north-b1', 'twin-north-13f', 'southgate-8f'].filter(z => !guesses.routed.includes(z) || !guesses.shopsOn(z));
if (mustReachGuess.length) { console.error(`zone_reach: not routed with guesses, or no shop on it: ${mustReachGuess.join(' ')}`); process.exit(1); }
// self-check: the 142 rows of the 阪急うめだ本店 B1 floor guide (read 2026-12-09) stay on that floor; the 2 OpenStreetMap shops alone pass the check above. Lower 142 only with a new read of the guide
const hankyuB1 = guesses.shopsOn('twin-north-b1');
if (hankyuB1 < 142) { console.error(`zone_reach: twin-north-b1 has ${hankyuB1} shops, fewer than the 142 of its floor guide`); process.exit(1); }
// self-check: taking links away can never add a zone
if (!sourced.routed.every(z => guesses.routed.includes(z))) { console.error('zone_reach: a zone is routed with sourced links only but not with guesses'); process.exit(1); }
if (process.argv.includes('--json')) console.log(JSON.stringify({ start, guesses: { ...guesses, shopsOn: undefined }, sourced: { ...sourced, shopsOn: undefined } }));
else for (const [name, c] of [['with guesses', guesses], ['sourced only', sourced]])
  console.log(`${name}: ${c.zones} of ${c.of_zones} zones routed, ${c.shops} of ${c.of_shops} building-floor shops`);
