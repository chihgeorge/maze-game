"""Extract the connected underground walking network around Umeda from an OSM dump, and the 1F and 2F corridors as separate pieces.
With --street, extract the street-level network of Shinsaibashi to Dotonbori and Namba instead (docs/designs/dotonbori.md).

Get the dump (public data, ODbL):
  curl "https://api.openstreetmap.org/api/0.6/map.json?bbox=135.4890,34.6960,135.5065,34.7070" -o osm.json
  Dotonbori: bbox=135.4970,34.6635,135.5070,34.6760
Run:
  python3 tools/extract_corridor.py osm.json data/umeda-underground.json
  python3 tools/extract_corridor.py --street osm.json data/dotonbori-streets.json data/umeda-underground.json data/umeda-zones.json
"""
import collections, datetime, heapq, json, math, sys, unicodedata

# shortcut: OSM has no ticket gates here, so the start is the underground node nearest this
# estimated position of the Midosuji Line south gate; replace with the gate node once it is mapped or checked on site
START = ("midosuji-umeda-south", "梅田駅 南改札付近", (34.7021, 135.4981))
END = ("higashi-umeda", "東梅田駅", (34.7005975, 135.4998423))  # OSM stop node 536381581
PED = {"footway", "corridor", "steps", "pedestrian", "path"}
PLACE_RADIUS_M = 40   # an exit further than this from the network is left out
SHOP_RADIUS_M = 100   # shops up to here are kept: OSM has no corridors inside most malls, so off_path_m tells the page how far the mapped path stops short
LANDMARK_RADIUS_M = 25
EXPECT_TEST_ROUTE_M = 276  # with the dump of 2026-12-03; change it together with the dump
AMENITIES = {"restaurant", "cafe", "fast_food", "bar", "pub", "bank", "pharmacy", "post_office", "toilets", "atm"}


def negative(value):
    try:
        return any(float(x) < 0 for x in str(value).replace(",", ";").split(";") if x.strip())
    except ValueError:
        return False


def dist(a, b):
    lat = math.radians((a[0] + b[0]) / 2)
    return math.hypot((a[0] - b[0]) * 111320, (a[1] - b[1]) * 111320 * math.cos(lat))


def clean(name):  # OSM names are third-party text: drop control and text-direction characters, cap the length
    return "".join(ch for ch in name if unicodedata.category(ch) not in ("Cc", "Cf")).strip()[:60]


def edge_type(tags):
    if tags["highway"] != "steps":
        return "flat"  # ramps are not distinguishable in OSM here; fill by hand
    return "escalator" if tags.get("conveying") in ("yes", "forward", "backward", "reversible") else "stairs"


def main(src, dst):
    dump = json.load(open(src))
    pos = {e["id"]: (e["lat"], e["lon"]) for e in dump["elements"] if e["type"] == "node"}
    node_tags = {e["id"]: e["tags"] for e in dump["elements"] if e["type"] == "node" and "tags" in e}

    # Only ways tagged below ground: indoor=yes at level 0 pulled routes up through street-level shops.
    ways = [e for e in dump["elements"]
            if e["type"] == "way" and e.get("tags", {}).get("highway") in PED
            and (negative(e["tags"].get("level", "")) or negative(e["tags"].get("layer", "")))
            and all(n in pos for n in e["nodes"])]

    adjacency = collections.defaultdict(list)
    for w in ways:
        for a, b in zip(w["nodes"], w["nodes"][1:]):
            adjacency[a].append((b, w))
            adjacency[b].append((a, w))

    # Keep the connected piece that holds the end station.
    t = min(adjacency, key=lambda n: dist(pos[n], END[2]))
    network, todo = {t}, [t]
    while todo:
        for v, _ in adjacency[todo.pop()]:
            if v not in network:
                network.add(v)
                todo.append(v)
    s = min(network, key=lambda n: dist(pos[n], START[2]))

    def keep(n):  # a junction, a dead end, a change of way, or an elevator
        return (n in (s, t) or len(adjacency[n]) != 2 or adjacency[n][0][1]["id"] != adjacency[n][1][1]["id"]
                or node_tags.get(n, {}).get("highway") == "elevator")

    kept = {n for n in network if keep(n)}
    today = datetime.date.today().isoformat()
    origin = pos[s]
    lat0 = math.radians(origin[0])

    # shortcut: draw position is metres east/south of the start, from OSM coordinates; hand-adjust when the plan view is drawn
    def draw_at(p):
        return {"x": round((p[1] - origin[1]) * 111320 * math.cos(lat0)), "y": round((origin[0] - p[0]) * 111320)}

    def levels(value):
        try:
            return [float(x) for x in str(value or "").replace(",", ";").split(";") if x.strip()]
        except ValueError:
            return []

    def node_floor(n):  # the floor of the level corridors that meet here; a stair top with none takes the stair's upper level
        flat = [levels(w["tags"].get("level")) for _, w in adjacency[n]]
        single = [lv[0] for lv in flat if len(lv) == 1]
        if single:
            return int(collections.Counter(single).most_common(1)[0][0])
        return int(max((max(lv) for lv in flat if lv), default=-1))

    def node_id(n):
        return START[0] if n == s else END[0] if n == t else f"osm-{n}"

    def metres(p):  # flat metres east and north of the start; good to a few centimetres over this area
        return ((p[1] - origin[1]) * 111320 * math.cos(lat0), (p[0] - origin[0]) * 111320)

    def seg_dist(p, a, b):  # metres from p to the segment a-b
        (px, py), (ax, ay), (bx, by) = metres(p), metres(a), metres(b)
        vx, vy = bx - ax, by - ay
        k = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy or 1)))
        return math.hypot(ax + vx * k - px, ay + vy * k - py)

    mid = (origin[0], origin[1] + 0.0005)
    assert seg_dist((origin[0] + 0.0001, mid[1]), origin, (origin[0], origin[1] + 0.001)) < 11.2, "a point beside the middle of a segment is near it"

    def build(adjacency, kept, node_id):  # edges between kept nodes, and every stretch of corridor with the two kept nodes of its edge
        edges, seen, pieces = [], set(), []
        for start in sorted(kept):
            for nxt, w in adjacency[start]:
                first, prev_n, cur, length = nxt, start, nxt, dist(pos[start], pos[nxt])
                walked = [start, nxt]
                while cur not in kept:
                    step = next(x for x in adjacency[cur] if x[0] != prev_n)
                    length += dist(pos[cur], pos[step[0]])
                    prev_n, cur = cur, step[0]
                    walked.append(cur)
                seen_id = (min(start, cur), max(start, cur), w["id"], round(length))
                if seen_id in seen or start == cur:
                    continue
                seen.add(seen_id)
                pieces += [(pos[u], pos[v], start, cur) for u, v in zip(walked, walked[1:])]
                tags, kind = w["tags"], edge_type(w["tags"])
                a, b = start, cur
                one_way = kind == "escalator" and tags.get("conveying") != "reversible"
                index = {n: i for i, n in enumerate(w["nodes"])}
                along = index[start] < index[first]  # do we walk in the way's own direction
                if one_way and along != (tags.get("conveying") != "backward"):
                    a, b, along = b, a, not along  # store from -> to in the direction people are carried
                incline = tags.get("incline")
                if incline in ("up", "down") and not along:
                    incline = "down" if incline == "up" else "up"
                edges.append({
                    "from": node_id(a), "to": node_id(b),
                    "direction": "one_way" if one_way else "both",
                    "type": kind,
                    "incline": incline if incline in ("up", "down") else None,  # along from -> to
                    "length_m": max(1, round(length)),
                    "hours": None,
                    "instruction_forward": {"ja": "", "zh-Hant": ""},
                    "instruction_back": None if one_way else {"ja": "", "zh-Hant": ""},
                    "hints": [],
                    "level_osm": tags.get("level"),
                    "source": f"OpenStreetMap way {w['id']}", "source_date": today,
                })
        return edges, pieces

    edges, pieces = build(adjacency, kept, node_id)

    # Underground shop names and exit numbers a traveller can read on site.
    shops, exits = [], []
    for e in dump["elements"]:
        tags = e.get("tags", {})
        if e["type"] == "node":
            where = (e["lat"], e["lon"])
        elif e["type"] == "way" and e["nodes"] and all(n in pos for n in e["nodes"]):
            pts = [pos[n] for n in e["nodes"]]
            where = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        else:
            continue
        is_exit = tags.get("railway") == "subway_entrance" and tags.get("ref")
        is_toilet = tags.get("amenity") == "toilets"  # kept without a name: a traveller looks for the room, not its name
        is_shop = (("name" in tags or is_toilet) and negative(tags.get("level", "")) and tags.get("shop") != "mall"
                   and ("shop" in tags or tags.get("amenity") in AMENITIES))
        if not (is_exit or is_shop):
            continue
        if is_exit:  # an exit hangs on the nearest kept node, as before
            near = min(kept, key=lambda n: dist(pos[n], where))
            gap = dist(pos[near], where)
        else:  # a shop is measured to the corridor itself, then hangs on the nearer end of that edge: a shop beside
            # the middle of a long straight corridor used to count as far, because the corridor has no node there
            gap, _, _, end_a, end_b = min((seg_dist(where, a, b), i, 0, u, v) for i, (a, b, u, v) in enumerate(pieces))
            near = min((end_a, end_b), key=lambda n: dist(pos[n], where))
        if gap > (PLACE_RADIUS_M if is_exit else SHOP_RADIUS_M):
            continue
        common = {"nearest_node": node_id(near), "lat": where[0], "lon": where[1], "draw": draw_at(where),
                  "source": f"OpenStreetMap {e['type']} {e['id']}", "source_date": today}
        if is_exit:
            exits.append({"name": {"ja": clean("出口" + tags["ref"]), "zh-Hant": ""}, "floor": 0, **common})
        else:
            shops.append({"name": {"ja": clean(tags.get("name", "")) or "トイレ", "zh-Hant": ""},
                          "kind": tags.get("shop") or tags["amenity"], "level_osm": tags["level"], "off_path_m": round(gap),
                          # a shop tagged on several levels is shown on its highest basement floor
                          "floor": int(max(x for x in levels(tags["level"]) if x < 0)),
                          "last_confirmed": None, "confirmations": 0, **common})

    named = [(p["name"]["ja"], (p["lat"], p["lon"])) for p in shops + exits]
    print("shops further than 40 m from a mapped path:", sum(p["off_path_m"] > PLACE_RADIUS_M for p in shops))

    def landmark(n):
        near = sorted((dist(pos[n], p), name) for name, p in named if dist(pos[n], p) <= LANDMARK_RADIUS_M)
        return "・".join(dict.fromkeys(name for _, name in near[:2]))

    nodes = []
    for n in sorted(kept, key=lambda n: dist(pos[n], origin)):
        fixed = START if n == s else END if n == t else None
        nodes.append({
            "id": node_id(n),
            "name": {"ja": fixed[1] if fixed else "", "zh-Hant": ""},
            "landmark": {"ja": landmark(n), "zh-Hant": ""},  # auto: nearest OSM names within 25 m
            "facility": "", "level_label": "", "height_order": node_floor(n),
            "draw": draw_at(pos[n]),
            "lat": pos[n][0], "lon": pos[n][1],
            "elevator": node_tags.get(n, {}).get("highway") == "elevator",
            "source": f"OpenStreetMap node {n}", "source_date": today,
        })

    # ---- 1F and 2F corridors: separate pieces for free walking. They are never merged into the underground network above,
    # because street-level paths pulled underground routes up; the page joins them only through connectors and "joins".
    def one_level(w):  # 0 or 1 when the way is tagged with exactly that one level
        lv = levels(w["tags"].get("level"))
        return int(lv[0]) if len(lv) == 1 and lv[0] in (0, 1) else None

    under_ways = {w["id"] for w in ways}
    other = [e for e in dump["elements"] if e["type"] == "way" and e.get("tags", {}).get("highway") in PED
             and e["id"] not in under_ways and all(n in pos for n in e["nodes"])]
    up_ways = [w for w in other if one_level(w) is not None]
    up_adj, up_level = collections.defaultdict(list), {}
    for w in up_ways:
        for a, b in zip(w["nodes"], w["nodes"][1:]):
            up_adj[a].append((b, w))
            up_adj[b].append((a, w))
            assert up_level.setdefault(a, one_level(w)) == up_level.setdefault(b, one_level(w)) == one_level(w), f"node on two floors: way {w['id']}"

    def up_keep(n):  # as keep(), plus the nodes shared with the underground network, so a join has a node on both sides
        return (len(up_adj[n]) != 2 or up_adj[n][0][1]["id"] != up_adj[n][1][1]["id"] or n in kept
                or node_tags.get(n, {}).get("highway") == "elevator")

    from extract_buildings import inside, named_buildings  # here, not at the top: that module imports this one
    rings = [r for _, _, rs in named_buildings(dump) for r in rs]
    comps, placed = [], set()
    for n in sorted(up_adj):
        if n in placed:
            continue
        comp, todo = {n}, [n]
        while todo:
            for v, _ in up_adj[todo.pop()]:
                if v not in comp:
                    comp.add(v)
                    todo.append(v)
        placed |= comp
        comps.append(comp)
    length_of = lambda comp: sum(dist(pos[a], pos[b]) for a in comp for b, _ in up_adj[a]) / 2
    # A piece with no node inside a named building belongs to no floor of any building: nothing could land on it.
    housed = [c for c in comps if any(up_keep(n) and any(inside(pos[n], r) for r in rings) for n in c)]
    housed.sort(key=lambda c: (-length_of(c), min(c)))  # piece 0 is the longest
    up_id = lambda n: f"up-{n}"
    up_nodes, up_edges = [], []
    for i, comp in enumerate(housed):
        up_kept = {n for n in comp if up_keep(n)}
        up_edges += build(up_adj, up_kept, up_id)[0]
        up_nodes += [{
            "id": up_id(n), "name": {"ja": "", "zh-Hant": ""}, "landmark": {"ja": "", "zh-Hant": ""},
            "facility": "", "level_label": "", "height_order": up_level[n], "piece": i,
            "draw": draw_at(pos[n]), "lat": pos[n][0], "lon": pos[n][1],
            "elevator": node_tags.get(n, {}).get("highway") == "elevator",
            "source": f"OpenStreetMap node {n}", "source_date": today,
        } for n in sorted(up_kept, key=lambda n: dist(pos[n], origin))]
    # Where OpenStreetMap has one node on both networks and the underground side arrives by stairs or an escalator, the walker
    # may step across. A shared node whose underground side is a level corridor is left out: its two floors disagree.
    up_ids = {n["id"] for n in up_nodes}
    joins = sorted([node_id(n), up_id(n)] for n in kept if up_id(n) in up_ids
                   and any(e["type"] != "flat" for e in edges if node_id(n) in (e["from"], e["to"])))
    assert not up_ids & {node_id(n) for n in kept} and all(i.startswith("up-") for i in up_ids), "an upper node id is also an underground id"
    assert all(e["from"] in up_ids and e["to"] in up_ids for e in up_edges), "an upper edge points at a missing node"
    assert not {e["source"] for e in up_edges} & {e["source"] for e in edges}, "one OSM way is in both networks"
    assert {n["piece"] for n in up_nodes} == set(range(len(housed))), "a piece has no node"
    assert all(a.split("-")[1] == b.split("-")[1] for a, b in joins if a.startswith("osm-")), "a join pairs two different OSM nodes"
    upper_checks = {"ways": sum(any(n in c for c in housed) for n in (w["nodes"][0] for w in up_ways)), "pieces": len(housed),
                    "nodes": len(up_nodes), "edges": len(up_edges), "joins": len(joins),
                    "left_out_pieces_outside_buildings": len(comps) - len(housed),
                    "left_out_ways_no_level": sum("level" not in w["tags"] for w in other),
                    "left_out_ways_other_level": sum("level" in w["tags"] and one_level(w) is None for w in other)}

    def route_length(ban=(), a=START[0], b=END[0]):
        graph = collections.defaultdict(list)
        for e in edges:
            if e["type"] in ban:
                continue
            graph[e["from"]].append((e["to"], e["length_m"]))
            if e["direction"] == "both":
                graph[e["to"]].append((e["from"], e["length_m"]))
        best, heap = {a: 0}, [(0, a)]
        while heap:
            d, u = heapq.heappop(heap)
            if u == b:
                return d
            for v, length in graph[u]:
                if d + length < best.get(v, math.inf):
                    best[v] = d + length
                    heapq.heappush(heap, (d + length, v))
        return None

    ids = {n["id"] for n in nodes}
    assert all(e["from"] in ids and e["to"] in ids for e in edges), "edge points at a missing node"
    assert all(p["nearest_node"] in ids for p in shops + exits), "place points at a missing node"
    assert route_length() is not None, "no route between the two test stations"
    checks = {
        "test_route_m": route_length(),
        "test_route_no_stairs_m": route_length(("stairs",)),
        "test_route_step_free_m": route_length(("stairs", "escalator")),
    }
    assert set(checks.values()) == {EXPECT_TEST_ROUTE_M}, f"test route changed: {checks}"
    # The test route has no stairs on it, so the three numbers above cannot show that the stairs ban works. This does.
    stairs = next((e for e in edges if e["type"] == "stairs"), None)
    if stairs:
        probe = {"from": stairs["from"], "to": stairs["to"],
                 "any_m": route_length((), stairs["from"], stairs["to"]),
                 "no_stairs_m": route_length(("stairs",), stairs["from"], stairs["to"])}
        assert probe["any_m"] != probe["no_stairs_m"], f"banning stairs changed nothing: {probe}"
        checks["stairs_probe"] = probe
    # A shop the page can lead to the door of: near a mapped path, on the path's own floor, and not a toilet.
    floor_of = {n["id"]: n["height_order"] for n in nodes}
    checks["reachable_shops"] = sum(p["off_path_m"] <= PLACE_RADIUS_M and p["kind"] != "toilets"
                                    and p["floor"] == floor_of[p["nearest_node"]] for p in shops)
    checks["upper"] = upper_checks
    assert checks["reachable_shops"] > 0, "no shop is reachable"
    assert any(p["kind"] == "toilets" for p in shops), "no toilet was exported"

    out = {
        "area": "梅田 地下ネットワーク",
        "licence": {
            "data": "ODbL 1.0 (derived from OpenStreetMap)",
            "openstreetmap": "© OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
            "osaka_city": "Not used in this file yet. When added: 「CC-BY4.0で提供いたします」 (https://www.city.osaka.lg.jp/toshikeikaku/page/0000369380.html); credit as 出典：大阪市ホームページ and state edits.",
        },
        "checks": checks,
        "nodes": nodes, "edges": edges, "shops": shops, "exits": exits,
        # 1F and 2F corridors: not part of the network above. The page walks them freely, and routes over them only when the network above gives no route.
        # joins: [underground node id, upper node id] where OpenStreetMap has one node on both.
        "upper": {"nodes": up_nodes, "edges": up_edges, "joins": joins},
    }
    json.dump(out, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))  # compact: phones download this file
    print(f"nodes {len(nodes)}, edges {len(edges)}, shops {len(shops)}, exits {len(exits)}")
    print("edge types:", dict(collections.Counter(e["type"] for e in edges)),
          "| one-way:", sum(e["direction"] == "one_way" for e in edges),
          "| network m:", sum(e["length_m"] for e in edges))
    print("shop kinds:", collections.Counter(p["kind"] for p in shops).most_common(8))
    print("nodes with a landmark:", sum(bool(n["landmark"]["ja"]) for n in nodes),
          "| elevators:", sum(n["elevator"] for n in nodes))
    print("node floors:", dict(collections.Counter(n["height_order"] for n in nodes)),
          "| shop floors:", dict(collections.Counter(p["floor"] for p in shops)))
    print("upper:", upper_checks, "| node floors:", dict(collections.Counter(n["height_order"] for n in up_nodes)), "| joins:", joins)
    print("checks:", out["checks"])


STREET = {"pedestrian", "footway", "path", "living_street", "steps", "residential", "unclassified", "service"}
# An entrance of the Shinsaibashi underground is a zone of data/umeda-zones.json already: it joins the street there and is no
# street exit. Crysta refs are 北N, 南N, 中N; a 心斎橋 or 四ツ橋 station exit is its number.
CRYSTA_REF = {"北": "n", "南": "s", "中": "c"}
SB_STATIONS = {"心斎橋": "shinsaibashi", "四ツ橋": "yotsubashi", "なんば": "namba"}  # なんば: only an exit that is a zone joins (sb-exit-namba-e2, the way to 高島屋大阪店)
STREET_BOX = (34.6635, 135.4970, 34.6760, 135.5070)  # south, west, north, east: the dump's bbox; a way that runs out of it is cut at the edge
JOIN_GAP_M = 15  # every real join sits on a street (0 m); a farther one was joined to the wrong station
UNSETTLED_JOINS = {"sb-exit-shinsaibashi-6"}  # OSM puts it about 140 m north of where the Osaka Metro page says; joins once settled


def streets(src, dst, umeda_path, zones_path):
    dump = json.load(open(src))
    pos = {e["id"]: (e["lat"], e["lon"]) for e in dump["elements"] if e["type"] == "node"}
    node_tags = {e["id"]: e["tags"] for e in dump["elements"] if e["type"] == "node" and "tags" in e}
    today = datetime.date.today().isoformat()
    # The page draws every area from one origin: the Umeda node at draw (0, 0).
    o = next(n for n in json.load(open(umeda_path))["nodes"] if n["draw"] == {"x": 0, "y": 0})
    origin, lat0 = (o["lat"], o["lon"]), math.radians(o["lat"])

    def draw_at(p):
        return {"x": round((p[1] - origin[1]) * 111320 * math.cos(lat0)), "y": round((origin[0] - p[0]) * 111320)}

    def walkable(t):
        return (t.get("highway") in STREET and not negative(t.get("level", "")) and not negative(t.get("layer", ""))
                and t.get("access") not in ("private", "no") and t.get("foot") not in ("private", "no") and t.get("service") not in ("driveway", "parking_aisle")
                and t.get("indoor") != "yes")

    ways = [e for e in dump["elements"] if e["type"] == "way" and walkable(e.get("tags", {})) and all(n in pos for n in e["nodes"])]
    inside_box = lambda n: STREET_BOX[0] <= pos[n][0] <= STREET_BOX[2] and STREET_BOX[1] <= pos[n][1] <= STREET_BOX[3]
    adjacency = collections.defaultdict(list)
    for w in ways:
        for a, b in zip(w["nodes"], w["nodes"][1:]):
            if not (inside_box(a) and inside_box(b)):
                continue
            adjacency[a].append((b, w))
            adjacency[b].append((a, w))
    pieces, placed = [], set()
    for n in sorted(adjacency):
        if n in placed:
            continue
        comp, todo = {n}, [n]
        while todo:
            for v, _ in adjacency[todo.pop()]:
                if v not in comp:
                    comp.add(v)
                    todo.append(v)
        placed |= comp
        pieces.append(comp)
    pieces.sort(key=len, reverse=True)
    network = pieces[0]  # the small pieces are footways cut off in the data (a plaza, a car park path), not reachable on foot from the rest

    def keep(n):
        return len(adjacency[n]) != 2 or adjacency[n][0][1]["id"] != adjacency[n][1][1]["id"]

    kept = {n for n in network if keep(n)}
    node_id = lambda n: f"dt-osm-{n}"
    edges, seen, segs = [], set(), []
    for start in sorted(kept):
        for nxt, w in adjacency[start]:
            prev_n, cur, length, walked = start, nxt, dist(pos[start], pos[nxt]), [start, nxt]
            while cur not in kept:
                step = next(x for x in adjacency[cur] if x[0] != prev_n)
                length += dist(pos[cur], pos[step[0]])
                prev_n, cur = cur, step[0]
                walked.append(cur)
            seen_id = (min(start, cur), max(start, cur), w["id"], round(length))
            if seen_id in seen or start == cur:
                continue
            seen.add(seen_id)
            segs += [(pos[u], pos[v], start, cur) for u, v in zip(walked, walked[1:])]
            kind = edge_type(w["tags"])
            assert kind != "escalator", f"an escalator on the street (way {w['id']}): give it a direction as main() does"
            edges.append({"from": node_id(start), "to": node_id(cur), "direction": "both", "type": kind,
                          "length_m": max(1, round(length)), "source": f"OpenStreetMap way {w['id']}"})

    def seg_dist(p, a, b):  # metres from p to the segment a-b, flat over a few hundred metres
        k = math.cos(math.radians(p[0])) * 111320
        px, py, ax, ay, bx, by = p[1] * k, p[0] * 111320, a[1] * k, a[0] * 111320, b[1] * k, b[0] * 111320
        vx, vy = bx - ax, by - ay
        t = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy or 1)))
        return math.hypot(ax + vx * t - px, ay + vy * t - py)

    def nearest(where):  # (metres to the street, the nearer kept end of that stretch)
        gap, _, a, b = min((seg_dist(where, p, q), i, u, v) for i, (p, q, u, v) in enumerate(segs))
        return gap, min((a, b), key=lambda n: dist(pos[n], where))

    stations = [(e["tags"]["name"], (e["lat"], e["lon"])) for e in dump["elements"]
                if e["type"] == "node" and e.get("tags", {}).get("railway") == "station" and e["tags"].get("name")]
    zone_ids = {z["id"] for z in json.load(open(zones_path))["zones"]}
    shops, exits, joins, left = [], [], collections.defaultdict(list), collections.Counter()
    for e in dump["elements"]:
        tags = e.get("tags", {})
        if e["type"] != "node":
            continue
        where = (e["lat"], e["lon"])
        if tags.get("railway") == "subway_entrance":
            ref = tags.get("ref", "")
            if not ref or "閉鎖" in tags.get("name", ""):
                left["exit without a ref, or closed"] += 1
                continue
            station = min(stations, key=lambda s: dist(s[1], where))[0]
            zone = (f"sb-exit-crysta-{CRYSTA_REF[ref[0]]}{ref[1:]}" if ref[0] in CRYSTA_REF
                    else f"sb-exit-{SB_STATIONS[station]}-{ref.lower()}" if station in SB_STATIONS else None)
            gap, near = nearest(where)
            if zone in UNSETTLED_JOINS:
                left["Shinsaibashi exit with an unsettled position"] += 1
            elif zone in zone_ids and gap > JOIN_GAP_M:
                # the dump's west edge cuts off 四ツ橋 station, so its entrances pick 心斎橋 as nearest
                left["exit too far from a street to join (likely another station)"] += 1
            elif zone in zone_ids:
                joins[zone].append({"node": node_id(near), "source": f"OpenStreetMap node {e['id']}", "gap_m": round(gap)})
            elif zone and any(z.startswith(zone + "-") for z in zone_ids):
                left["Shinsaibashi exit that matches two zones (e.g. 4-a and 4-b)"] += 1
            elif gap <= PLACE_RADIUS_M:
                exits.append({"name": {"ja": clean(f"{station} 出口{ref}"), "zh-Hant": ""}, "floor": 0, "nearest_node": node_id(near),
                              "lat": where[0], "lon": where[1], "draw": draw_at(where), "entrance": e["id"],
                              "source": f"OpenStreetMap node {e['id']}"})
            continue
        if not tags.get("name") or negative(tags.get("level", "")) or tags.get("shop") == "mall" or not (
                "shop" in tags or tags.get("amenity") in AMENITIES):
            continue
        gap, near = nearest(where)
        if gap > PLACE_RADIUS_M:
            continue
        shops.append({"name": {"ja": clean(tags["name"]), "zh-Hant": ""}, "kind": tags.get("shop") or tags["amenity"], "floor": 0,
                      "off_path_m": round(gap), "nearest_node": node_id(near), "lat": where[0], "lon": where[1],
                      "draw": draw_at(where), "source": f"OpenStreetMap node {e['id']}"})

    # Streets and bridges are searched by name: one node of each named pedestrian street or bridge carries the name.
    names = collections.defaultdict(list)
    for w in ways:
        t = w["tags"]
        if t.get("name") and (t.get("bridge") == "yes" or t["highway"] == "pedestrian"):
            names[clean(t["name"])] += [n for n in w["nodes"] if n in kept]
    named = {}
    for name, ns in names.items():
        if ns:
            mid = (sum(pos[n][0] for n in ns) / len(ns), sum(pos[n][1] for n in ns) / len(ns))
            named.setdefault(min(ns, key=lambda n: dist(pos[n], mid)), name)
    labels = [(p["name"]["ja"], (p["lat"], p["lon"])) for p in shops]

    def landmark(n):
        near = sorted((dist(pos[n], p), name) for name, p in labels if abs(p[0] - pos[n][0]) < 0.0003 and dist(pos[n], p) <= LANDMARK_RADIUS_M)
        return "・".join(dict.fromkeys(name for _, name in near[:2]))

    nodes = [{"id": node_id(n), "name": {"ja": named.get(n, ""), "zh-Hant": ""}, "landmark": {"ja": landmark(n), "zh-Hant": ""},
              "height_order": 0, "draw": draw_at(pos[n]), "lat": pos[n][0], "lon": pos[n][1]}
             for n in sorted(kept, key=lambda n: dist(pos[n], origin))]
    ids = {n["id"] for n in nodes}
    assert all(e["from"] in ids and e["to"] in ids for e in edges), "edge points at a missing node"
    assert all(p["nearest_node"] in ids for p in shops + exits), "place points at a missing node"
    assert all(j["node"] in ids for js in joins.values() for j in js), "a join points at a missing node"
    assert not {x["entrance"] for x in exits} & {int(j["source"].split()[-1]) for js in joins.values() for j in js}, "an entrance is both a street exit and a join"
    checks = {"reachable_shops": sum(p["kind"] != "toilets" for p in shops), "pieces": len(pieces), "left_out_nodes_in_small_pieces": len(adjacency) - len(network),
              "named_nodes": len(named), "left_out_exits": dict(left)}
    out = {
        "area": "心斎橋〜道頓堀〜なんば 地上",
        "licence": {"data": "ODbL 1.0 (derived from OpenStreetMap)",
                    "openstreetmap": "© OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
                    "source_date": today},
        "checks": checks,
        "nodes": nodes, "edges": edges, "shops": shops, "exits": exits,
        # [Shinsaibashi exit zone, the street node nearest its OSM entrance]: the page adds these to the zone anchors when this file loads.
        "joins": {z: js for z, js in sorted(joins.items())},
    }
    json.dump(out, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"nodes {len(nodes)}, edges {len(edges)}, shops {len(shops)}, exits {len(exits)}, joined zones {len(joins)}")
    print("edge types:", dict(collections.Counter(e["type"] for e in edges)), "| network m:", sum(e["length_m"] for e in edges))
    print("checks:", checks)
    print("named:", sorted(named.values()))


if __name__ == "__main__":
    if sys.argv[1] == "--street":
        streets(*sys.argv[2:6])
    else:
        main(sys.argv[1], sys.argv[2])
