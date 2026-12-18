#!/usr/bin/env python3
"""Generate docs/coverage.md from data/*.json and PLAN.md. Rerun: python3 tools/coverage.py

Google Maps links are plain search URLs built from our own names. Nothing is fetched from Google.
"""
import collections, json, re, subprocess
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
load = lambda n: json.loads((D / n).read_text(encoding="utf-8"))
B, Z, A, U = (load(f"umeda-{n}.json") for n in ("buildings", "zones", "zone-anchors", "underground"))
# This report covers Umeda: the Shinsaibashi zones (ids sb-, docs/designs/shinsaibashi.md) are reached from their own stations, not the Umeda start.
sb = lambda x: str(x).startswith("sb-")
Z = {**Z, "zones": [z for z in Z["zones"] if not sb(z["id"])], "connectors": [c for c in Z["connectors"] if not (sb(c["from"]) or sb(c["to"]))],
     "unplaced": [u for u in Z["unplaced"] if not sb(u.get("source"))]}
VER = {"guess": "推測", "none": "未核對", "desk": "桌面核對"}


def link(name, extra="大阪 梅田"):
    return f"[{name}](https://www.google.com/maps/search/?api=1&query={quote(name + ' ' + extra)})"


def label(level):  # OSM level 0 = 1F, -1 = B1
    level = int(level)
    return f"B{-level}" if level < 0 else f"{level + 1}F"


def nm(o):
    return (o["name"].get("ja") or o["name"].get("zh-Hant") or "").strip()


def shop_line(shops):
    c = collections.Counter(n for n in map(nm, shops) if n)
    unnamed = sum(1 for s in shops if not nm(s))
    out = [link(n) + (f"×{k}" if k > 1 else "") for n, k in c.items()]
    if unnamed:
        out.append(f"（無名 {unnamed} 間）")
    return "、".join(out) or "（沒有店）"


# ---- connectivity: what the page's own route finder reaches (tools/zone_reach.js runs the code of index.html).
# check=True: a failed run stops this script.
R = json.loads(subprocess.run(["node", str(ROOT / "tools" / "zone_reach.js"), "--json"], check=True, stdout=subprocess.PIPE, text=True).stdout)
conns = Z["connectors"]
reach = set(R["guesses"]["routed"]) | {"ground"}  # ground is an end point, not a place to route to
# section D builds `bld:<building>:<level>` ids the way buildingZones() in index.html does; stop if the page stops making them
assert any(z.startswith("bld:") for z in reach), "coverage.py: no bld: zone routed; did buildingZones() in index.html rename its zones?"
touched = {c[k] for c in conns for k in ("from", "to")}

by_zone = collections.defaultdict(list)
for c in conns:
    by_zone[c["from"]].append(c); by_zone[c["to"]].append(c)


def conn_text(zid):
    cs = by_zone.get(zid, [])
    return "、".join(f"`{c['id']}` {c['type']}（{VER.get(c['verified'], c['verified'])}）" for c in cs) or "無"


# ---- shops
bshop_src = {s["source"] for b in B["buildings"] for f in b["floors"].values() for s in f}
inside = set(B["inside_below"])
public = [s for s in U["shops"] if s["source"] not in bshop_src and s["source"] not in inside]
usrc = {s["source"] for s in U["shops"]}
zone_by_bf = {(q["facility"], q["floor"]): q["id"] for q in Z["zones"]}
bnames = [b["name"] for b in B["buildings"]]

n_floors = sum(len(b["floors"]) for b in B["buildings"])
n_shops = sum(len(f) for b in B["buildings"] for f in b["floors"].values())
noroute = collections.OrderedDict()  # (building, floor label) -> count of shops with no route
for b in B["buildings"]:
    for f, sh in b["floors"].items():
        zid = zone_by_bf.get((b["name"], label(f)), f"bld:{b['name']}:{int(f)}")  # buildingZones() in index.html names a floor with no zone so
        if zid in reach:
            continue
        k = sum(1 for s in sh if s["source"] not in usrc)
        if k:
            noroute[(b["name"], label(f))] = k

# ---- Part 2 inputs
plan = (ROOT / "PLAN.md").read_text(encoding="utf-8")
sec = plan.split("## Research round before the checks", 1)[1].split("\n## ", 1)[0]
plan_rows = [re.split(r"\s*\|\s*", r.strip().strip("|")) for r in sec.splitlines() if re.match(r"\|\s*\d+\s*\|", r)]
unplaced = Z["unplaced"]
dead_zones = [q for q in Z["zones"] if q["id"] not in reach]
no_conn = [q for q in dead_zones if q["id"] not in touched]  # "其中" in the heading: only unreachable zones; store floors join by generated links, not data connectors

CAND = [  # well-known Umeda facilities, checked against our own files only
    ("阪急三番街", "地下商場"), ("阪急うめだ本店", "百貨店"), ("阪神梅田本店", "百貨店"), ("大丸梅田店", "百貨店"),
    ("ルクア大阪", "購物中心"), ("ルクア イーレ", "購物中心"), ("ハービスOSAKA", "辦公・購物"),
    ("ヒルトンプラザウエスト", "購物中心"), ("ヒルトンプラザイースト", "購物中心"), ("ドージマ地下センター（ドーチカ）", "地下街"),
    ("梅田スカイビル", "大樓"), ("ブリーゼタワー", "大樓"), ("阪急ブリーゼ", "大樓"), ("HEPナビオ", "購物中心"),
    ("大阪ステーションシティ", "購物中心"), ("ガーデンアベニュー（西梅田地下歩行者道路）", "地下通道"),
]
zjson = json.dumps({"z": Z["zones"], "c": conns, "u": unplaced}, ensure_ascii=False)


def cand_status(name):
    key = name.split("（")[0]
    if any(key in n for n in bnames):
        return None
    if key in zjson:
        return "只出現在連接資料（沒有收錄店家和樓層）"
    return "不在資料裡"


cands = [(n, k, s) for n, k in CAND if (s := cand_status(n))]
missing_items = len(plan_rows) + len(unplaced) + len(dead_zones) + len(cands)

# ---- write
L = []
w = L.append
w("# 梅田 收錄範圍一覽")
w("")
w(f"資料日期 {B['source_date']}。由 `tools/coverage.py` 從 `data/*.json` 產生，可重跑。")
w("Google 地圖連結只是用我們自己的名稱組成的搜尋網址，資料裡沒有任何來自 Google 的內容。")
w("")
w("## 摘要")
w("")
w(f"- 建物：{len(bnames)} 棟；另有地下街・車站・通道區塊（zone）共 {len(Z['zones'])} 個")
w(f"- 樓層：{n_floors} 層（建物）")
w(f"- 店家：建物內 {n_shops} 間；不屬於任何建物的地下通道店 {len(public)} 間")
w(f"- 連接器（connector）：{len(conns)} 條（推測 {sum(c['verified']=='guess' for c in conns)}、"
  f"未核對 {sum(c['verified']=='none' for c in conns)}、桌面核對 {sum(c['verified']=='desk' for c in conns)}）")
w(f"- 還沒找到：{missing_items} 項（PLAN 表 {len(plan_rows)}、unplaced {len(unplaced)}、"
  f"接不到地下通道網的區塊 {len(dead_zones)}、不在資料裡的設施 {len(cands)}）")
w(f"- 沒有路線的店：{sum(noroute.values())} 間，分布在 {len(noroute)} 個建物樓層（見第 2 部分 D；頁面顯示的 94 與這個算法不同，見該節說明）")
w(f"- 頁面排得出路線的建物樓層店家（`tools/zone_reach.js`，用頁面自己的找路程式，從地下通道一個固定起點排到每個區塊）："
  f"含推測 {R['guesses']['shops']} / {R['guesses']['of_shops']} 間（區塊 {R['guesses']['zones']} / {R['guesses']['of_zones']}）；"
  f"只算有來源 {R['sourced']['shops']} / {R['sourced']['of_shops']} 間（區塊 {R['sourced']['zones']} / {R['sourced']['of_zones']}）。"
  f"「只算有來源」不用推測的連接，也不用建物外框推出來的落點")
w("")
w("## 第 1 部分　已收錄")
w("")
w("樓層寫法：OSM level 0 = 1F，−1 = B1。「通道」欄：地下通道網 = OSM 地下通道有畫在這層；上層通道 = 1F/2F `upper` 通道；只有卡片 = 這層沒有畫通道，只有店家卡片。")
w("")
for b in B["buildings"]:
    w(f"### {link(b['name'])}")
    w("")
    cn = b.get("corridor_nodes", {})
    for f in sorted(b["floors"], key=int):
        lab = label(f)
        ids = cn.get(f, [])
        if any(i.startswith("osm-") for i in ids):
            cor = "地下通道網"
        elif ids:
            cor = "上層通道（1F/2F）"
        else:
            cor = "只有卡片"
        zid = zone_by_bf.get((b["name"], lab))
        cx = f"連接器 {conn_text(zid)}" if zid else "連接器：這層沒有區塊"
        w(f"- **{lab}**（{len(b['floors'][f])} 間）通道：{cor}；{cx}")
        w(f"  {shop_line(b['floors'][f])}")
    w("")
w("### 地下街・車站・通道區塊（沒有對應建物店家）")
w("")
bset = set(bnames)
for q in Z["zones"]:
    if q["facility"] in bset:
        continue
    nodes = "地下通道網" if q["id"] in A["zone_nodes"] else "只有區塊（沒有畫通道）"
    w(f"- {link(q['facility'])} {q['floor']}（`{q['id']}`）通道：{nodes}；連接器 {conn_text(q['id'])}")
w("")
w(f"### 地下通道上的店（不屬於任何建物，{len(public)} 間）")
w("")
w(shop_line(public))
w("")
w("## 第 2 部分　還沒找到")
w("")
w("### A　PLAN.md 研究表的 10 棟（2026-12-04 查過，沒有可引用的來源）")
w("")
for r in plan_rows:
    w(f"- {link(r[1])}：{r[3]}（查過：{r[2]}）")
w("")
w(f"### B　`unplaced`：有來源的說法，但放不到任何區塊（{len(unplaced)} 項）")
w("")
for u in unplaced:
    w(f"- {link(u['between'][0])}" + (f" ↔ {u['between'][1]}" if len(u["between"]) > 1 else "")
      + f"：{u['claim']}（`{u['source']}`）")
w("")
w(f"### C　接不到地下通道網的區塊（{len(dead_zones)} 個；其中完全沒有連接器 {len(no_conn)} 個）")
w("")
w(f"判斷法：頁面自己的找路程式（`tools/zone_reach.js`，推測的連接和建物外框推出的落點也算）從地下通道固定起點 `{R['start']}` 排不到路線。")
w("")
for q in dead_zones:
    own = [c["id"] for c in by_zone.get(q["id"], [])]
    tag = ("完全沒有連接器" if not own else
           "連接器都已畫在地下通道網裡（`in_osm`），但這個區塊沒有通道節點，頁面不能把它當目的地" if set(own) <= set(A["in_osm"]) and q["id"] not in A["zone_nodes"] else
           "有連接器但連不到地下通道網")
    w(f"- {link(q['facility'])} {q['floor']}（`{q['id']}`）：{tag}；{conn_text(q['id'])}")
w("")
w("### D　沒有路線的店（建物樓層，共 %d 間）" % sum(noroute.values()))
w("")
w("算法：頁面排不到該建物樓層（手寫的區塊，或頁面替沒有區塊的樓層產生的 `bld:` 區塊；同 C 的判斷法），且該店不在地下通道網的店單裡。頁面寫的 94 個地點用的是頁面自己的算法，這裡沒有重現。")
w("")
for (bn, fl), k in noroute.items():
    w(f"- {bn} {fl}：{k} 間")
w("")
w(f"### E　資料裡幾乎沒有的梅田設施（{len(cands)} 項）")
w("")
w("名單是常見設施，只拿來對我們自己的檔案，沒有查過 Google。")
w("")
for n, k, s in cands:
    w(f"- {link(n)}（{k}）：{s}")
w("")
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs" / "coverage.md").write_text("\n".join(L), encoding="utf-8")
print(f"buildings={len(bnames)} zones={len(Z['zones'])} floors={n_floors} shops={n_shops} public={len(public)} "
      f"connectors={len(conns)} part2={missing_items} noroute={sum(noroute.values())}")
