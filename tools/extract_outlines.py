"""Write the outline and the label point of each named building, for the flat map of the page.

Uses the same OSM dump as extract_corridor.py and extract_buildings.py (no download).
Run:
  python3 tools/extract_outlines.py osm.json data/umeda-outlines.json data/umeda-underground.json
The third file gives the origin and the data box: positions are in the same draw units as its nodes
(metres east and south of the node midosuji-umeda-south, the formula of draw_at() in extract_corridor.py).
"""
import datetime, json, math, sys
from extract_buildings import inside, named_buildings

PAD_M = 60  # a building is kept when a corner of it is inside the corridor box, or within this distance of it
TOLERANCE_M = 1  # a corner that is nearer than this to the line between its neighbours is dropped


def simpler(pts, tol):  # Douglas-Peucker on an open line of (x, y)
    if len(pts) < 3:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy) or 1e-9
    i, far = max(((i, abs((p[0] - a[0]) * dy - (p[1] - a[1]) * dx) / length) for i, p in enumerate(pts[1:-1], 1)), key=lambda t: t[1])
    return simpler(pts[:i + 1], tol)[:-1] + simpler(pts[i:], tol) if far > tol else [a, b]


def simpler_ring(ring, tol):  # a ring has no ends: cut it at its first corner and at the corner farthest from that one
    far = max(range(len(ring)), key=lambda i: math.hypot(ring[i][0] - ring[0][0], ring[i][1] - ring[0][1]))
    return simpler(ring[:far + 1], tol)[:-1] + simpler(ring[far:] + ring[:1], tol)[:-1]


def area(ring):  # shoelace, square metres
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))) / 2


def label_point(rings):
    """A point inside the building: the centre of the box around its rings; if that is in a courtyard or outside an
    L shape, the middle of the widest stretch of the largest ring on the row through that ring's own box centre."""
    xs, ys = [p[0] for r in rings for p in r], [p[1] for r in rings for p in r]
    mid = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    if any(inside(mid, r) for r in rings):
        return mid
    ring = max(rings, key=area)
    y = (min(p[1] for p in ring) + max(p[1] for p in ring)) / 2 + 0.01  # off the grid, so the row meets no corner
    cuts = sorted(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(ring, ring[1:] + ring[:1]) if (a[1] > y) != (b[1] > y))
    left, right = max(zip(cuts[::2], cuts[1::2]), key=lambda c: c[1] - c[0])
    return ((left + right) / 2, y)


def main(src, dst, corridors="data/umeda-underground.json"):
    dump = json.load(open(src))
    corridor = json.load(open(corridors))
    origin = next(n for n in corridor["nodes"] if n["draw"] == {"x": 0, "y": 0})
    lat0 = math.radians(origin["lat"])
    draw = lambda p: ((p[1] - origin["lon"]) * 111320 * math.cos(lat0), (origin["lat"] - p[0]) * 111320)  # as draw_at() in extract_corridor.py
    nodes = corridor["nodes"] + corridor.get("upper", {}).get("nodes", [])
    assert all(max(abs(a - b) for a, b in zip(draw((n["lat"], n["lon"])), (n["draw"]["x"], n["draw"]["y"]))) <= 0.51 for n in nodes), "the draw formula no longer matches the corridor file"
    x0, x1 = min(n["draw"]["x"] for n in nodes) - PAD_M, max(n["draw"]["x"] for n in nodes) + PAD_M
    y0, y1 = min(n["draw"]["y"] for n in nodes) - PAD_M, max(n["draw"]["y"] for n in nodes) + PAD_M

    out = []
    for name, source, rings in named_buildings(dump):
        rings = [[draw(p) for p in (r[:-1] if r[0] == r[-1] else r)] for r in rings]  # a ring is stored open
        if not any(x0 <= x <= x1 and y0 <= y <= y1 for r in rings for x, y in r):
            continue
        rings = [s for s in (simpler_ring(r, TOLERANCE_M) for r in rings) if len(s) > 2]
        if not rings:
            continue
        at = label_point(rings)
        # ray casting takes any pair as (row, column), so inside() from extract_buildings.py works on (y, x) here
        assert any(inside((at[1], at[0]), [(p[1], p[0]) for p in r]) for r in rings), f"the label point of {name} is outside its outline"
        out.append({"name": name, "source": source, "area": round(sum(area(r) for r in rings)), "label": {"x": round(at[0], 1), "y": round(at[1], 1)},
                    "outline": [[round(v, 1) for p in r for v in p] for r in rings]})
    square = [(0, 0), (5, 0.2), (10, 0), (10, 10), (0, 10)]
    assert simpler_ring(square, 1) == [(0, 0), (10, 0), (10, 10), (0, 10)] and area(square[:1] + square[2:]) == 100, "a corner 0.2 m off the line is dropped, the four real corners stay"
    out.sort(key=lambda b: -b["area"])  # the page gives the names of large buildings room first
    assert len(out) > 100 and any(b["name"] == "大阪駅前第1ビル" for b in out), "the outlines are missing"

    result = {
        "licence": "ODbL 1.0 (derived from OpenStreetMap). © OpenStreetMap contributors. https://www.openstreetmap.org/copyright",
        "note": "Outline and label point of each named building in or near the corridor box, largest first. Draw units: metres east (x) and south (y) "
                "of the node midosuji-umeda-south. outline: one list for each ring, as x, y, x, y, ...; a ring is not closed. "
                f"Corners nearer than {TOLERANCE_M} m to the line between their neighbours are dropped. area is in square metres.",
        "source_date": datetime.date.today().isoformat(),
        "buildings": out,
    }
    json.dump(result, open(dst, "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"buildings {len(out)}, rings {sum(len(b['outline']) for b in out)}, corners {sum(len(r) // 2 for b in out for r in b['outline'])}")
    for b in out[:8]:
        print(" ", b["name"], b["area"], "m2")


if __name__ == "__main__":
    main(*sys.argv[1:4])
