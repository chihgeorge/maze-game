# Design: LUCUA floors and 阪急メンズ大阪

Branch: claude/more-floors
Status: APPROVED by the owner on 2026-12-18 (「全部樓層都加 並且所有梅田跟心齋橋缺的百貨也都加」)

## Problem

The owner asked why ルクア has no shops, and asked to add every LUCUA floor and every department store still missing in Umeda and Shinsaibashi. After PR #41 the map knew four department stores floor by floor, but not LUCUA (ルクア, ルクア イーレ, ルクア サウス) or 阪急メンズ大阪.

## What it does

- Every shop in the official LUCUA shop list (lucua.jp/data/shop-list.json, updated 2026-12-18) is on its floor. ルクア and ルクア イーレ share the floors of ノースゲートビルディング (B2–10F). ルクア サウス is 10F–16F of サウスゲートビルディング, above 大丸梅田店 (lucua.jp/special/south-open/). The mall section shows ルクア, ルクア イーレ, ルクア サウス, or a shared area: ルクア バルチカ (B2), ルクアフードホール (B2) or ルクアダイニング (10F).
- 阪急メンズ大阪 B1–5F. The store's site has no text list, so the names were read from its official floor-map images. OSM puts the store (node 5052411587) inside HEP NAVIO (way 174789734), so its floors are HEP NAVIO's.
- Toilet rows per floor: LUCUA from its service page (ルクア 1F, 2F and ルクア イーレ 1F have none), 阪急メンズ大阪 from its service page and floor maps (B1, 2F–5F).
- Search: ルクア, LUCUA 1100 find ノースゲートビルディング; ルクア サウス and LUCUA SOUTH find サウスゲートビルディング; 阪急メンズ大阪 finds HEP NAVIO's floors.
- Routes: floors are joined by the building floor chain the page already makes. HEP NAVIO has no drawn corridor and no stated underground link, so a guessed connector `mens-j3` joins it at exit J-3 (about 23 m from the outline in OSM), the way a landmark route ends at its nearest exit. The walk above ground is not drawn.

## What it does not do

- No position inside a floor, no escalator or lift stops (as PR #41).
- Most 阪急メンズ大阪 shop rows have no category: the floor maps label only a few areas (bags, cafés, a watch shop, cosmetics and a few brand or goods labels; 12 of 154 rows), so the rest get the kind word 百貨公司. A few names may be misread from the images.
- 心斎橋PARCO is still only 16 rows: its site answered HTTP 504 (maintenance) four times on 2026-12-18. 大丸心斎橋店 南館 is still out: no page states how it joins 本館.
- The 7 promotion spaces in the LUCUA list (category イベントスペース) are left out. Where OSM or an earlier guide already has a shop of the same name on that floor, the new row is not added.
- Opening hours are not added.

## Data

- `data/umeda-zones.json`: 692 shops (ルクア 243, ルクア イーレ 226, ルクア サウス 69, 阪急メンズ大阪 154) and 29 toilet rows. New zones: `northgate-4f`, `northgate-6f`, `southgate-10f` … `southgate-16f`, `hepnavio-b1` … `hepnavio-5f`. Each shop source is the list URL with a `#<zone>-<store>-shop-<n>` fragment, because two stores share a zone. New connector `mens-j3` and sources `hankyu-mens-floor`, `umeda-osm-hepnavio`.
- Toilets: one row per store and floor from lucua.jp/service/, except LUCUA B1 and B2, which already have the floor-map toilet rows of 2026-12-15 (the service page rows would repeat them under another name).
- Floor rows: a floor whose guide shops all share one mall section shows that section as its grey word, so サウスゲートビルディング 10F–16F read ルクア サウス and the other floors still read 大丸梅田店 (`zoneAka` in index.html).
- `data/umeda-zone-anchors.json`: `mens-j3` attaches to corridor node osm-9320739978 (exit J-3) on `whity-b1`.
- `index.html`: the aliases above, and a load-time check that the names find their buildings, a ルクア サウス and a 阪急メンズ大阪 shop are found with their area, and routes reach ルクア サウス 16F, 阪急メンズ大阪 5F and ノースゲートビルディング 6F.
- The research files and the one-off build script stay in the session scratchpad (local only, not committed). Access date of all sources: 2026-12-18.
