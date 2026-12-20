"""List the landmarks above ground that visitors look for (hotels, sights, bus terminals, malls), each with the station exit nearest to it.

The page offers them in search and routes to that exit; the walk above ground is not drawn.
Same OSM dump as extract_corridor.py (public data, ODbL):
  curl "https://api.openstreetmap.org/api/0.6/map.json?bbox=135.4890,34.6960,135.5065,34.7070" -o osm.json
Run:
  python3 tools/extract_landmarks.py osm.json data/umeda-underground.json data/umeda-landmarks.json

Which ones: every hotel in the dump except DENY, and the sights, theatres, cinemas, parks, bus terminals, malls and public
services (post office, police, hospitals, tourist information) in PICK, chosen by hand on 2026-12-14; most of the sights
have a Wikidata entry. A name that is also a building with floors stays out of PICK, so search does not show it twice.
"""
import datetime, json, math, sys
from extract_corridor import clean, dist

PICK = {  # OSM id: Chinese kind word shown in search (it is also searchable)
    "node 3059628059": "巴士站", "node 4198473387": "巴士站", "node 5294759659": "巴士站",
    "way 482761129": "景點", "node 4325335299": "景點", "way 332292139": "景點", "node 4843226321": "劇場",
    "way 611406810": "景點", "way 178958707": "公園", "way 385292810": "公園", "way 1147393981": "公園",
    "way 1147393995": "公園", "node 4900389800": "景點", "node 9836021665": "景點", "way 541582128": "博物館",
    "node 6516105286": "景點", "node 12782416201": "博物館", "node 2666719768": "景點", "way 445480957": "景點",
    "way 484570654": "公園", "node 4923028842": "電影院", "node 3394153401": "電影院", "node 5302035707": "電影院",
    "node 5294765210": "電影院", "node 6024811141": "劇場", "node 12095159228": "劇場", "node 5634080296": "劇場",
    "node 12161386452": "景點", "way 154096307": "公園",
    "way 548027765": "商場", "way 179111592": "景點", "node 9840655056": "百貨公司", "node 3668881125": "商場",
    "node 5017837519": "商場", "node 4584816489": "商場", "way 162158418": "商場", "way 588689750": "商場",
    "node 6423375457": "商場", "way 162157502": "商場", "way 162158020": "商場", "way 958343155": "大樓",
    "way 178996305": "大樓", "way 174789734": "商場", "way 136809309": "景點",
    "node 5197886446": "郵局", "way 162157848": "警察局", "node 2293214795": "派出所", "way 162158341": "醫院",
    "way 1067614204": "醫院", "node 5800420226": "旅客服務中心", "node 6024811142": "旅客服務中心",
    "node 13516918772": "服務台", "way 1338274273": "景點", "way 549066320": "景點",
    "node 2088085392": "商店",  # ドン・キホーテ 梅田本店: asked for by name by the owner on 2026-12-19
}
# Hotels left out: love hotels, one whose OSM name puts it in another city, a second OSM entry of UMEDAHOLIC HOTEL,
# and 新阪急ホテルアネックス, closed in January 2025.
DENY = {"way 180400833", "way 181048584", "way 181048639", "way 181037065", "way 181072278", "way 164041058",
        "way 180581972", "node 13298987201"}
# Popular names OSM does not carry, from the place's own signs and site.
EXTRA = {"way 482761129": ["お初天神"], "node 4325335299": ["梅田スカイビル"], "way 136809309": ["ゲートタワービル"],
         "way 174789734": ["阪急メンズ大阪"],
         "node 2088085392": ["Don Quijote", "donki", "ドンキ", "ドンキホーテ", "唐吉軻德", "驚安殿堂", "驚安的殿堂", "唐吉訶德梅田", "梅田唐吉訶德", "唐吉軻德梅田", "donki umeda"]}  # osaka-info.jp/en/spot/hankyu-mens-hep-navio/ (Hankyu Men's Osaka, HEP Navio)
MAX_EXIT_M = 600  # further than this from every exit: left out, the page could not say which way to go


def centre(e, pos, ways):
    if e["type"] == "node":
        return e["lat"], e["lon"]
    ids = e["nodes"] if e["type"] == "way" else [n for m in e["members"] if m["type"] == "way" and m["ref"] in ways for n in ways[m["ref"]]["nodes"]]
    pts = [pos[n] for n in ids if n in pos]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None


def main(dump_path, network_path, out_path):
    dump, net = json.load(open(dump_path)), json.load(open(network_path))
    pos = {e["id"]: (e["lat"], e["lon"]) for e in dump["elements"] if e["type"] == "node"}
    ways = {e["id"]: e for e in dump["elements"] if e["type"] == "way"}
    start = next(n for n in net["nodes"] if n["draw"] == {"x": 0, "y": 0})
    lat0 = math.radians(start["lat"])
    draw_at = lambda p: {"x": round((p[1] - start["lon"]) * 111320 * math.cos(lat0)), "y": round((start["lat"] - p[0]) * 111320)}
    out, skipped = [], []
    for e in dump["elements"]:
        t, key = e.get("tags", {}), f"{e['type']} {e['id']}"
        hotel = t.get("tourism") in ("hotel", "hostel") or t.get("building") == "hotel"
        if not t.get("name") or key in DENY or not (key in PICK or hotel):
            continue
        name = clean(t["name"]) + (f" {clean(t['branch'])}" if key == "node 2088085392" and t.get("branch") else "")  # the brand has more shops on the map; the branch tells them apart
        where = centre(e, pos, ways)
        if not where:
            continue
        ex = min(net["exits"], key=lambda x: dist((x["lat"], x["lon"]), where))
        gap = round(dist((ex["lat"], ex["lon"]), where))
        if gap > MAX_EXIT_M:
            skipped.append(f"{name} ({gap} m)")
            continue
        zh = list(dict.fromkeys(clean(t[k]) for k in ("name:zh-Hant", "name:zh", "name:zh-Hans") if t.get(k) and clean(t[k]) != name))
        aka = list(dict.fromkeys([clean(t[k]) for k in ("name:en", "alt_name", "official_name") if t.get(k) and clean(t[k]) != name] + EXTRA.get(key, [])
                                  + ["".join(name.split())] * (name != "".join(name.split()))))  # 露 天神社: the page matches other names without spaces, so typing 露天神社 finds it
        out.append({"name": {"ja": name, "zh": zh, "aka": aka}, "kind": PICK.get(key, "飯店"), "lat": round(where[0], 7), "lon": round(where[1], 7),
                    "draw": draw_at(where), "exit": ex["name"]["ja"], "exit_node": ex["nearest_node"], "exit_m": gap,
                    "source": f"OpenStreetMap {key}"})
    # one place per name and spot: OSM may have one twice (a node and the building); two of a name further apart are two places
    uniq = []
    for x in sorted(out, key=lambda x: (x["kind"], x["name"]["ja"])):
        if not any(u["name"]["ja"] == x["name"]["ja"] and dist((u["lat"], u["lon"]), (x["lat"], x["lon"])) < 150 for u in uniq):
            uniq.append(x)
    json.dump({"licence": "ODbL 1.0 (derived from OpenStreetMap). © OpenStreetMap contributors. https://www.openstreetmap.org/copyright",
               "note": "Landmarks above ground, each with the nearest station exit (exit_m: straight-line metres). Chosen by tools/extract_landmarks.py.",
               "source_date": datetime.date.today().isoformat(), "landmarks": uniq}, open(out_path, "w"), ensure_ascii=False, indent=1)
    print(len(uniq), "landmarks; left out:", ", ".join(skipped), file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:4])
