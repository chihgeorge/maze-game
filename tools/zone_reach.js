// Counts the zones and building-floor shops that the page's own route finder reaches. Run: node tools/zone_reach.js [--json]
// It takes buildingZones, findRoute and zoneEdges straight out of index.html (as tools/zone_routes.js does), so the count is
// what the page routes, not a second rule. Two counts:
//   with guesses  - the zone graph as the page builds it: generated building floors, guessed links, corridor nodes from building outlines
//   sourced only  - no generated or guessed connector, and a zone's corridor nodes only from data/umeda-zone-anchors.json
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const page = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const a = page.indexOf('// Shortest route over the edges'), b = page.indexOf('// One instruction per landmark');
if (a < 0 || b < a) { console.error('zone_reach: the slice markers are not in index.html'); process.exit(1); }
const { findRoute, zoneEdges, buildingZones } = new Function(page.slice(a, b) + '; return { findRoute, zoneEdges, buildingZones };')();
const read = f => JSON.parse(fs.readFileSync(path.join(root, 'data', f), 'utf8'));
const data = read('umeda-underground.json'), buildings = read('umeda-buildings.json').buildings;
// The corridor edges a route may use: underground, 1F and 2F, and the joins between them, as the second try of plan() in index.html (world.roamEdges). Its first try, underground only, reaches a part of the same zones.
const up = data.upper ?? { edges: [], joins: [] }, ids = new Set([...data.nodes, ...(up.nodes ?? [])].map(n => n.id));
const corridors = [...data.edges, ...up.edges, ...up.joins.filter(([a, b]) => ids.has(a) && ids.has(b)).map(([from, to]) => ({ from, to, direction: 'both', length_m: 0, type: 'flat', source: 'join' }))];
// One fixed start on the underground network: the node the drawing counts from.
const start = data.nodes.find(n => n.draw.x === 0 && n.draw.y === 0)?.id;
if (!start) { console.error('zone_reach: no node at draw 0,0 to start from'); process.exit(1); }

function count(sourcedOnly) {
  const zones = read('umeda-zones.json'), anchors = read('umeda-zone-anchors.json'), made = buildingZones(zones, buildings);
  zones.zones.push(...made.zones);
  if (sourcedOnly) zones.connectors = zones.connectors.filter(c => c.verified !== 'guess');
  else {  // the same three lines as begin() in index.html
    zones.connectors.push(...made.connectors);
    for (const [z, ids] of Object.entries(made.nodes)) anchors.zone_nodes[z] = [...new Set([...(anchors.zone_nodes[z] ?? []), ...ids])];
  }
  const routed = zones.zones.map(z => z.id).filter(z => z !== 'ground' && findRoute([...corridors, ...zoneEdges(zones, anchors, start, z)], start, z));
  const shops = z => made.shops[z]?.length ?? 0, all = zones.zones.filter(z => z.id !== 'ground');
  return { zones: routed.length, of_zones: all.length, shops: routed.reduce((n, z) => n + shops(z), 0), of_shops: all.reduce((n, z) => n + shops(z.id), 0), routed };
}
// self-check: the data files the page reads, the files the service worker saves and the files deploy.sh copies are the same list
const names = (text, re) => [...text.matchAll(re)].map(m => m[1]).sort().join(' '), sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8'), sh = fs.readFileSync(path.join(root, 'tools', 'deploy.sh'), 'utf8');
const read_ = names(page, /(?:readData|optional)\('([\w-]+)'\)/g), saved = names(sw, /'data\/([\w-]+)\.json'/g), sent = names(sh, /data\/([\w-]+)\.json/g);
if (!read_ || read_ !== saved || read_ !== sent) { console.error(`zone_reach: the data file lists differ\n  index.html: ${read_}\n  sw.js:      ${saved}\n  deploy.sh:  ${sent}`); process.exit(1); }
const guesses = count(false), sourced = count(true);
// self-check: taking links away can never add a zone
if (!sourced.routed.every(z => guesses.routed.includes(z))) { console.error('zone_reach: a zone is routed with sourced links only but not with guesses'); process.exit(1); }
if (process.argv.includes('--json')) console.log(JSON.stringify({ start, guesses: { ...guesses, routed: undefined }, sourced: { ...sourced, routed: undefined } }));
else for (const [name, c] of [['with guesses', guesses], ['sourced only', sourced]])
  console.log(`${name}: ${c.zones} of ${c.of_zones} zones routed, ${c.shops} of ${c.of_shops} building-floor shops`);
