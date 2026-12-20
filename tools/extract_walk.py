"""The streets above ground around the Umeda exits, as a small walking graph.

The page joins a station exit to a place above ground along these streets (index.html, walkPath).
It is a picture of the way and a length, not part of the corridor network: no route passes through it.

  python3 tools/extract_walk.py osm.json data/umeda-underground.json data/umeda-walk.json

osm.json: the same dump as extract_corridor.py (public data, ODbL). The fourth argument is the day it was read.
"""
import datetime, json, math, sys

WALK = {"footway", "pedestrian", "path", "steps", "living_street", "residential", "service", "unclassified", "tertiary", "tertiary_link", "secondary", "secondary_link", "primary", "primary_link", "cycleway"}
REACH_M = 700  # the page leaves out places further than 600 m from every exit


def walkable(tags):
    if tags.get("highway") not in WALK:
        return False
    if tags.get("indoor") == "yes" or tags.get("tunnel") in ("yes", "passage") or tags.get("location") == "underground":
        return False
    if tags.get("level", "0") not in ("0", "0;1", "1"):  # an underground passage or an upper floor inside a building
        return False
    try:
        if float(tags.get("layer", "0")) < 0:
            return False
    except ValueError:
        return False
    return tags.get("foot") != "no" and tags.get("access") not in ("no", "private")


def metres(a, b):
    return math.hypot((a[0] - b[0]) * 111320, (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])))


def main(src, corridors, dst, day=None):
    dump = json.load(open(src))
    els = dump["elements"]
    at = {e["id"]: (e["lat"], e["lon"]) for e in els if e["type"] == "node"}
    exits = [(x["lat"], x["lon"]) for x in json.load(open(corridors))["exits"]]
    near = lambda p: any(metres(p, x) <= REACH_M for x in exits)
    ids, edges = {}, set()
    for w in els:
        if w["type"] != "way" or not walkable(w.get("tags", {})):
            continue
        for a, b in zip(w["nodes"], w["nodes"][1:]):
            if a in at and b in at and a != b and near(at[a]) and near(at[b]):
                edges.add(tuple(sorted((ids.setdefault(a, len(ids)), ids.setdefault(b, len(ids))))))
    # keep the largest joined piece: a stretch that joins nothing gives no way to walk
    adj = [[] for _ in ids]
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    seen, best = [-1] * len(ids), []
    for s in range(len(ids)):
        if seen[s] >= 0:
            continue
        part, todo = [], [s]; seen[s] = s
        while todo:
            n = todo.pop(); part.append(n)
            for m in adj[n]:
                if seen[m] < 0:
                    seen[m] = s; todo.append(m)
        if len(part) > len(best):
            best = part
    new = {n: i for i, n in enumerate(sorted(best))}
    pos = [None] * len(new)
    for osm, n in ids.items():
        if n in new:
            pos[new[n]] = [round(at[osm][0], 6), round(at[osm][1], 6)]
    out = {
        "licence": "ODbL 1.0, © OpenStreetMap contributors",
        "note": "Streets and footways above ground within %d m of a station exit, largest joined piece only. nodes: [lat, lon]; edges: [node, node]. Roads are kept as their centre line; trunk roads and motorways are left out. Not checked on site." % REACH_M,
        "source_date": day or datetime.date.today().isoformat(),
        "nodes": pos,
        "edges": sorted([new[a], new[b]] for a, b in edges if a in new and b in new),
    }
    assert len(out["nodes"]) > 500 and all(a != b for a, b in out["edges"]), "too few streets: is this the right dump?"
    open(dst, "w").write(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print("%d nodes, %d edges, %d of %d street nodes in the largest piece" % (len(pos), len(out["edges"]), len(best), len(ids)))


if __name__ == "__main__":
    main(*sys.argv[1:5])
