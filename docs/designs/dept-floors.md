# Design: department store floors in Umeda and Shinsaibashi

Branch: claude/dept-floors
Status: APPROVED by the owner on 2026-12-17 (scope: 4 stores now, 心斎橋PARCO when its site is back)

## Problem

The owner asked to add the department store floors in Umeda and Shinsaibashi. Before this change, the map had the stores' buildings but almost none of their shops. 阪急うめだ本店 could not be found by name. Shinsaibashi had only 大丸心斎橋店 本館 B1 and 心斎橋PARCO 1F, and neither floor had shops.

## What it does

- Every floor of 阪急うめだ本店 (B2–13F), 阪神梅田本店 (B2–9F), 大丸梅田店 (the 8 open floors) and 大丸心斎橋店 本館 (B2–10F) is a zone with its shop list. Each shop is taken from the store's own floor guide, with its name, category, the store's name as the area, and the source URL.
- Typing a brand name finds the floor it is on. A route then leads to that floor. In Umeda the route uses the building's floor chain that the page already makes. In Shinsaibashi, data connectors (館內上下) join the 本館 floors, and others join PARCO 1F to 8F.
- Each floor guide that lists toilets adds one toilet row per floor (トイレ（store floor）).
- Search: 阪急うめだ本店 and 阪急百貨店 find 大阪梅田ツインタワーズ・ノース. Source: hanshin.co.jp/company/press/pdf/20180409ume3.pdf, page 1, which says 梅田阪急ビル, home of 阪急うめだ本店, is renamed ツインタワーズ・ノース.
- A brand's Chinese name now reaches its department store branches, by the name rule that was already used for the Dotonbori branches.

## What it does not do

- It does not give a position within a floor. The guides give only a floor, and the project does not trace floor maps.
- It does not say which escalator or lift to take. No guide states where they stop. Steps say 館內的樓梯、電扶梯或電梯，位置未收錄, except where sourced lifts already existed (阪神, サウスゲートビルディング 1F–3F).
- 大丸心斎橋店 南館 is not included, because no source says how it joins 本館.
- 心斎橋PARCO has only the 16 Daimaru-run shops on 1F and 8F. Its own site was in maintenance (HTTP 504) on 2026-12-17.
- If OSM already has a shop with the same name on that floor of the building, the guide entry is not added, so the shop has one row instead of two. That row does not show the store's name as its area.
- Opening hours are not included.

## Data

- `data/umeda-zones.json`: 1,712 shops (阪急 802, 阪神 352, 大丸心斎橋 344, 大丸梅田 198, PARCO 16) and 42 toilet rows added on 47 floors: 32 new zones and 15 existing ones. One more new zone, `twin-north-b1`, holds none: the 142 阪急 B1 shops are already its building floor's shops in `data/umeda-buildings.json`. Rows under そのほか, イベントスペース, 催場 and 屋上広場 (counters and event spaces) and 7 阪急 B2 rows that name goods (日本酒, 焼魚 and others) are left out, as the 阪急 B1 entry of 2026-12-09 did. So are 15 event and promotion spaces listed among the shops (スークイベント, プロモーションスペース and others) and 3 currency-exchange machines and counters. A guide's opening-hours note after a name, `(※…)`, is cut off the name.
- `index.html`: a guide shop has no point, so its Google Maps link searches its name and its area: 心斎橋 for a zone whose id starts with `sb-`, otherwise 梅田. A load-time check covers the 心斎橋 case. Each shop source is the floor page URL with a `#<zone>-shop-<n>` fragment, so every source is unique. The page keys places by source.
- The research files and the one-off build script stay in the session scratchpad and are not committed. Every shop row carries its own source.
- Access date of all sources: 2026-12-17.
