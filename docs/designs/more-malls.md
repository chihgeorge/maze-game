# Design: グランフロント大阪 and KITTE大阪 shop lists

Branch: claude/more-malls
Status: APPROVED by the owner on 2026-12-19 (「先補還沒有的 直接做不需要我允許」, after a check of which well-known stores and malls the map still lacks)

## Problem

After PR #42 every department store in Umeda was on the map floor by floor, but the big malls beside them were not: グランフロント大阪 had its floors and lifts and only toilet rows, and KITTE大阪 (JPタワー大阪) had two empty floors.

## What it does

- グランフロント大阪: the shops of the official shop search (grandfront-osaka.jp/shop/search/, 306 entries, read 2026-12-19) are on their floors: 南館 B1–9F, 北館 B1–6F and 9F. The mall section is グランフロント大阪 南館, グランフロント大阪 北館, ナレッジキャピタル (the search's own group) or うめきた広場.
- うめきた広場 B1 and 1F shops sit on the 南館 B1 and 1F floors with the section うめきた広場: the map has no zone for the plaza, and the toilet row of 2026-12-15 (うめきた広場B1 UMEKITA SHIP横, from the official floor-map image) already sits on 南館 B1 the same way.
- KITTE大阪: the shops of the official shop guide (osaka.jp-kitte.jp/shop/) are on JPタワー大阪 B1–6F with their line of business, and one toilet row for each floor whose legend in the floor guide lists トイレ (all but 1F).
- New floors: `gfo-south-8f`, `gfo-south-9f`, `jptower-b1`, `jptower-3f` … `jptower-6f`. They are joined by the building floor chain the page already makes.

## What it does not do

- グランフロント大阪's search gives no line of business, only four groups. A row from レストラン is 餐廳 (咖啡 when its name says café, coffee or tea), a row from フード is 名店食品, and the rest get the new kind word 商店.
- The 10 hotel entries (no floor is given) and one office-only shop are left out. A shop OpenStreetMap already has on that floor is not added again (37 rows).
- No position inside a floor, no opening hours, no escalator or lift stops for the new floors.
- Not reached from here on 2026-12-19, so still missing: 心斎橋PARCO (HTTP 504), HEP FIVE, 阪急三番街, LINKS UMEDA, NU茶屋町 and ハービス (their sites timed out by curl and in a browser). 大丸心斎橋店 南館 still has no source for its join to 本館. E-ma, ブリーゼブリーゼ, ヒルトンプラザ and グラングリーン大阪 answer, but have no floor zones to hang shops on; they wait for a later round.

## Data

- `data/umeda-zones.json`: 260 グランフロント大阪 shops, 111 KITTE大阪 shops and 6 toilet rows; sources `gfo-shop-search` and `kitte-osaka-shops`. A グランフロント大阪 shop's source is the search URL with the shop's slug as fragment (the list links to gfo-sc.jp detail pages, which answered 404 that day); a KITTE大阪 shop's source is its own page.
- `index.html`: the kind word 商店, and a load-time check that a shop of each list is found with its section and that routes reach the new floors.
- The downloaded pages and the one-off build script stay in the session scratchpad (local only, not committed).
