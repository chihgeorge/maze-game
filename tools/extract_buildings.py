"""List the shops of each named building, floor by floor, from the same OSM dump as extract_corridor.py.

OSM has no corridors inside most buildings, so the page shows a building floor as a card with its shops.
Run:
  python3 tools/extract_buildings.py osm.json data/umeda-buildings.json data/umeda-underground.json
The third file is the output of extract_corridor.py: its corridor nodes (underground, and the 1F and 2F pieces in "upper")
that lie inside a building's outline are listed with the building, so the page can join that floor of the building to the drawn corridors.
"""
import collections, contextlib, datetime, io, json, re, sys, unicodedata
from extract_corridor import AMENITIES, clean

MIN_SHOPS = 1  # a building with fewer shops that carry a floor tag is left out (owner, 2026-12-04: keep small buildings too; was 5)


def inside(pt, ring):  # ray casting; pt and ring are (lat, lon)
    y, x = pt
    hit = False
    for i in range(len(ring)):
        (y1, x1), (y2, x2) = ring[i], ring[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def named_buildings(dump):  # [(name, source, outline rings)], rings as (lat, lon) lists
    pos = {e["id"]: (e["lat"], e["lon"]) for e in dump["elements"] if e["type"] == "node"}
    ways = {e["id"]: e for e in dump["elements"] if e["type"] == "way"}
    ring = lambda w: [pos[n] for n in w["nodes"] if n in pos]

    # A building is a named way, or a named relation whose outline ways carry the shape (its name wins over the way's:
    # the way of グランフロント大阪 北館 is only called 北館).
    buildings, taken = [], set()
    for e in dump["elements"]:
        tags = e.get("tags", {})
        if e["type"] == "relation" and tags.get("name") and (tags.get("building") or tags.get("type") == "building"):
            rings = [ring(ways[m["ref"]]) for m in e["members"]
                     if m["type"] == "way" and m["ref"] in ways and m.get("role") in ("outer", "outline", "")]
            rings = [r for r in rings if len(r) > 3]
            if rings:
                buildings.append((clean(tags["name"]), f"OpenStreetMap relation {e['id']}", rings))
                taken.update(m["ref"] for m in e["members"] if m["type"] == "way")
    for w in ways.values():
        tags = w.get("tags", {})
        if tags.get("building") and tags.get("name") and w["id"] not in taken and len(w["nodes"]) > 3:
            buildings.append((clean(tags["name"]), f"OpenStreetMap way {w['id']}", [ring(w)]))
    return buildings


def keep_official(out, old_buildings):
    """Shops taken by hand from an official floor guide carry "url"; a new run from OSM puts them back on their building floor.
    A building is matched by its OSM id (source), which a rename does not change. A hand shop whose name OSM now has on the
    same floor is left out (dropped, and named on stderr): the OSM entry is kept. The same brand on another floor is a second branch, so it stays. Returns (kept, lost, dropped)."""
    by_source = {b["source"]: b for b in out}
    key = lambda s: re.sub(r"\s+", "", unicodedata.normalize("NFKC", s["name"]["ja"])).casefold()  # as the page's nameKey: width, spaces and case
    kept = lost = dropped = 0
    for ob in old_buildings:
        b = by_source.get(ob.get("source"))
        for level, shops in ob.get("floors", {}).items():
            hand = [s for s in shops if "url" in s]
            if not b:
                lost += len(hand)
                continue
            osm = {key(s) for s in b["floors"].get(level, []) if "url" not in s}
            new = [s for s in hand if key(s) not in osm]
            for s in hand:
                if key(s) in osm:
                    print(f"left out, OSM now has it on floor {level}: {s['name']['ja']}", file=sys.stderr)
            dropped += len(hand) - len(new)
            if new or level in b["floors"]:  # no empty floor the page would turn into a guessed zone
                b["floors"][level] = sorted(b["floors"].get(level, []) + new, key=lambda s: s["name"]["ja"])
            kept += len(new)
    for b in out:
        b["floors"] = dict(sorted(b["floors"].items(), key=lambda kv: int(kv[0])))
    return kept, lost, dropped


def _check_keep_official():  # self-check on a tiny fixture: kept, renamed, dropped as a duplicate on its floor, kept on another floor, lost with its building, floor order
    # Value: protects=an old floor that held only OSM shops and is gone from the new OSM run is not put back as an empty floor; fails_when=keep_official drops its `new or level in b["floors"]` guard;
    #   why_new=every old floor of the fixture had a hand shop; seam=none; no_claim=main's own steps (reading the old file, the exit before writing when shops would be lost)
    shop = lambda name, url=None: {"name": {"ja": name}, **({"url": url} if url else {})}
    out = [{"name": "A2", "source": "s1", "floors": {"1": [shop("b"), shop("ﾛ ｰ")]}}]
    old = [{"name": "A", "source": "s1", "floors": {"10": [shop("z", "u")], "-1": [shop("x", "u")], "1": [shop("a", "u"), shop("ロー", "u"), shop("B", "u")],
                                                       "2": [shop("ロー", "u")], "-2": [shop("w", "u")], "5": [shop("osm only")]}},
           {"name": "Gone", "source": "s2", "floors": {"1": [shop("y", "u")]}}]
    with contextlib.redirect_stderr(io.StringIO()):  # the fixture's own drop line is not a real one
        counts = keep_official(out, old)
    assert counts == (5, 1, 2), "keep_official counts"
    assert list(out[0]["floors"]) == ["-2", "-1", "1", "2", "10"] and [s["name"]["ja"] for s in out[0]["floors"]["1"]] == ["a", "b", "ﾛ ｰ"], "keep_official places"


def main(src, dst, corridors="data/umeda-underground.json"):
    dump = json.load(open(src))
    corridor = json.load(open(corridors))
    # The underground nodes come first, then the 1F and 2F nodes with the longest piece first: with nothing else to go by,
    # a walker who jumps to a floor lands on its first node.
    corridor_nodes = corridor["nodes"] + sorted(corridor.get("upper", {}).get("nodes", []), key=lambda n: n["piece"])
    pos = {e["id"]: (e["lat"], e["lon"]) for e in dump["elements"] if e["type"] == "node"}
    buildings = named_buildings(dump)

    floors = collections.defaultdict(lambda: collections.defaultdict(list))  # building index -> level -> shops
    below = []  # every underground shop that sits inside a named building, whatever the building's size
    street = []  # shops with one floor tag outside every named building (owner, 2026-12-04: keep them)
    on_corridor = {s["source"] for s in corridor.get("shops", [])}  # already on the underground passages
    for e in dump["elements"]:
        tags = e.get("tags", {})
        if e["type"] == "node":
            where = (e["lat"], e["lon"])
        elif e["type"] == "way" and e["nodes"] and all(n in pos for n in e["nodes"]):
            pts = [pos[n] for n in e["nodes"]]
            where = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        else:
            continue
        is_toilet = tags.get("amenity") == "toilets"  # kept without a name, as in extract_corridor.py
        if not (("name" in tags or is_toilet) and tags.get("shop") != "mall" and ("shop" in tags or tags.get("amenity") in AMENITIES)):
            continue
        home = next((i for i, (_, _, rings) in enumerate(buildings) if any(inside(where, r) for r in rings)), None)
        source = f"OpenStreetMap {e['type']} {e['id']}"
        shop = {"name": {"ja": clean(tags.get("name", "")) or "トイレ", "zh-Hant": ""}, "kind": tags.get("shop") or tags["amenity"], "source": source}
        try:
            level = int(tags.get("level", ""))  # one whole floor only: a department store tagged on ten floors is the building itself
        except ValueError:
            # No floor tag, outside every named building: a shop on the street (owner, 2026-12-19: fill in the street shops). level 0 is assumed;
            # a shop upstairs in a small unnamed building is written this way too, so the page says the floor is not tagged.
            if "level" not in tags and home is None and source not in on_corridor and not is_toilet:
                street.append({**shop, "level": 0, "level_assumed": True, "lat": round(where[0], 7), "lon": round(where[1], 7)})
            continue
        if home is None:
            if source not in on_corridor:
                street.append({**shop, "level": level, "lat": round(where[0], 7), "lon": round(where[1], 7)})
            continue
        floors[home][level].append(shop)
        if level < 0:
            below.append(source)

    out = []
    for i, by_level in floors.items():
        if sum(len(v) for v in by_level.values()) < MIN_SHOPS:
            continue
        name, source, rings = buildings[i]
        under = collections.defaultdict(list)  # floor -> corridor nodes inside the outline
        for n in corridor_nodes:
            if any(inside((n["lat"], n["lon"]), r) for r in rings):
                under[n["height_order"]].append(n["id"])
                by_level[n["height_order"]] += []  # the floor exists even when OSM has no shop on it
        out.append({"name": name, "source": source,
                    "floors": {str(level): sorted(shops, key=lambda s: s["name"]["ja"]) for level, shops in sorted(by_level.items())},
                    "corridor_nodes": {str(level): ids for level, ids in sorted(under.items())}})
    out.sort(key=lambda b: -sum(len(v) for v in b["floors"].values()))
    # Small buildings can share a name (two 水野ビル 700 m apart). The page keys a building by name, so a repeated
    # name gets its OSM neighbourhood, or else its OSM id, in brackets.
    tags = {f"OpenStreetMap {e['type']} {e['id']}": e.get("tags", {}) for e in dump["elements"] if e["type"] != "node"}
    seen = collections.Counter(b["name"] for b in out)
    for b in out:
        if seen[b["name"]] > 1:
            t = tags[b["source"]]
            b["name"] += f"（{t.get('addr:neighbourhood') or t.get('addr:quarter') or b['source'].replace('OpenStreetMap ', 'OSM ')}）"
    assert len({b["name"] for b in out}) == len(out), "two buildings share a name"
    assert any(b["name"] == "大阪駅前第1ビル" and "-2" in b["floors"] for b in out), "大阪駅前第1ビル B2 is missing"
    _check_keep_official()
    try:
        old = json.load(open(dst))["buildings"]  # a corrupt or odd file raises: it may hold hand-entered shops
    except FileNotFoundError:
        old = []
    kept, lost, dropped = keep_official(out, old)
    print(f"official shops kept {kept}, left out because OSM now has the name on that floor {dropped}")
    if lost:
        sys.exit(f"{lost} official shops would be lost: their building (by OSM id) is gone from the OSM list. {dst} was not written.")

    result = {
        "licence": "ODbL 1.0 (derived from OpenStreetMap). © OpenStreetMap contributors. https://www.openstreetmap.org/copyright",
        "note": "Shops by building and floor. level is the OSM level: 0 is the ground floor (1F), -1 is B1. "
                "inside_below lists every underground shop that sits inside a named building, so the page can tell "
                "a shop in a building from a shop on a public passage. corridor_nodes: nodes of umeda-underground.json that lie "
                "inside the building's outline, by floor; this comes from the shapes in OSM, not from a statement that the floor and the corridor are joined. "
                "street: shops with one OSM level that lie outside every named building and are not on the underground passages, with their position. "
                "A shop with url is not from OSM: it comes from the store's official floor guide (url; seen is the date it was read; category is the guide's own heading). "
                "Facts only, and no position: it is on that floor, not on a spot. tools/extract_buildings.py keeps these shops on a new run.",
        "source_date": datetime.date.today().isoformat(),
        "buildings": out,
        "inside_below": sorted(below),
        "street": sorted(street, key=lambda s: s["source"]),
    }
    json.dump(result, open(dst, "w"), ensure_ascii=False, indent=1)
    print(f"buildings {len(out)}, floors {sum(len(b['floors']) for b in out)}, shops {sum(len(v) for b in out for v in b['floors'].values())}, underground shops inside a building {len(below)}, street shops {len(street)}")
    for b in out[:12]:
        print(" ", b["name"], {k: len(v) for k, v in b["floors"].items()})


if __name__ == "__main__":
    main(*sys.argv[1:4])
