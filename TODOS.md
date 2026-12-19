# TODOS

Deferred from the plan approved on 2026-12-04. The reasons come from the review record in `PLAN.md`.

## Deferred

- Department store floors (docs/designs/dept-floors.md, 2026-12-17): 心斎橋PARCO has only 16 Daimaru-run shops on 1F and 8F; its own site (shinsaibashi.parco.jp) answered HTTP 504 (maintenance) that day, so read its floor guide when it is back. 大丸心斎橋店 南館 waits for a source that says how it joins 本館. No guide says where the escalators and lifts stop, so steps between floors read 館內的樓梯、電扶梯或電梯，位置未收錄. Opening hours of the four stores are not in `data/umeda-shop-info.json` yet. Found by /qa on 2026-12-17 (low): a route up a store lists one 在館內上下樓 step per floor (8 lines from B1 to 阪急 8F), as every generated building floor chain does; and a store toilet row shows its floor twice (トイレ（阪急うめだ本店 B2）（大阪梅田ツインタワーズ・ノース B2）). Found by the /gstack-ship review on 2026-12-18 (low): 食祭テラス (阪神 1F, the store's event plaza) is still a shop row, and 仏具, 結納 and 印鑑・印刷 name a sales counter, not a shop; the 18 other event spaces and exchange machines were dropped. `tools/coverage.py` line 88 counts zones with no data connector over all zones, so docs/coverage.md section C now reads 「1 個；其中完全沒有連接器 21 個」: the store floors join by generated links. Count only `dead_zones` there (found by the /gstack-ship docs audit, 2026-12-18; left out of the store-floors PR at the review round cap).
- 心斎橋PARCO (docs/designs/parco-floors.md, 2026-12-19): all 16 floors are in, read from Internet Archive copies of the official floor guide saved 2026-05-11 to 2026-08-12, so the rows are 4 to 7 months old. When shinsaibashi.parco.jp answers again (it showed a maintenance page from the build machine, whose connection leaves from the United States), read the live floor guide and replace them; 13 shops of the 2026-09-17 shop list have no floor yet.
- Mall shop lists (docs/designs/more-malls.md, 2026-12-19): グランフロント大阪 and KITTE大阪 are in. Still missing, because their official sites did not answer from the build machine that day: 心斎橋PARCO (HTTP 504 since 2026-12-17), HEP FIVE, 阪急三番街, LINKS UMEDA, NU茶屋町, ハービス (timeouts). E-ma, ブリーゼブリーゼ, ヒルトンプラザ and グラングリーン大阪 answer but have no floor zones yet. グランフロント大阪 rows have only the search's four groups as category, so most read 商店; its 10 hotel entries have no floor. KITTE大阪 1F has no toilet row (the floor guide's legend lists none there).
- Popular places check (docs/popular-places-check.md, 2026-12-15): 60 of 200 popular places sit in buildings the map has but are not in search (most in ルクア, 大阪駅前第1〜4ビル, 阪急うめだ本店, JR大阪駅, LINKS UMEDA, グラングリーン大阪, 阪急三番街, グランフロント大阪); each needs the mall's official floor guide. 78 more are street-level shops (東通り, お初天神, 北新地), which the map does not cover.
- Two home versions are on trial (docs/designs/home-versions.md): after the owner picks one on the trip (2026-12-19), remove the other in its own PR: the switch row 首頁：地圖版｜第一人稱版, `umeda.home.v1`, and either 看附近店家 or the first-person opening. Seen in QA 2026-12-15: at the default start (梅田駅 南改札付近) the first-person view faces a corridor with few signs in view.
- E6 Public host and offline copy. Needed before the on-site walks; publishing is the owner's call, and a service worker needs HTTPS.
- E7 Share a route by link, and restore the route after a reload. Underground signal loss loses the route on reload; both use the route in the address.
- E8 "走回去" return route at arrival. Not needed for the tests in this plan.
- ~~E9 Name the nearest exit at arrival.~~ Done on branch claude/exit-number (docs/designs/exit-number.md): the arrival panel names the exit with the shortest walk and its metres, and the walk view bands its sign. Not step-free aware (the data has no lift or slope per exit).
- Exit signs in the walk view: at some sizes the code (出口11-21 ↑) is wider than the fixed yellow board and spills past both ends. Only the exit picked at arrival gets a board sized to its text. Found in QA 2026-12-14.
- The walk view's last frame on a route that ends by climbing stairs to an exit shows an empty scene: no exit sign, so the band for the exit picked at arrival is never seen there. Seen on 出口D-1 (found by /qa 2026-12-14; the same with the exit itself as the destination, so it predates the off-map destination).
- A route to a place off the map fits the home map to the route only; the place's small pin and name can sit under the floor buttons (30 m past the exit). Cosmetic (found by /qa 2026-12-14).
- E10 A path for 「不在」 answers back to OpenStreetMap. Needs the backend decision. (The 「不在」 answer: removed 2026-12-10 at the owner's request.)
- E12 Map missing corridors upstream in OpenStreetMap, on the owner's visit. Coverage is the real gap: 243 of 367 shops have no mapped path near them.
- F9 A feedback link. A stranger who finds a wrong turn has no way to say so; a public issue link needs the public repository (E6).
- A layout for rotated phones. Today the page only promises that nothing is cut off and every control can be reached by scrolling.
- A list behind 「店家圖鑑」. The counter has no list to open. (The counter: removed 2026-12-10 at the owner's request.)
- A written design system (DESIGN.md). None exists; the colours and sizes live only in the plan and the page.
- Chinese names for shops. Left out by the owner's instruction of 2026-12-03; all names are Japanese, so the filter cannot match a Chinese shop name. Since 2026-12-07 it does match a Chinese word for the shop kind (藥妝, 便利商店, 廁所), and since 2026-12-11 the Chinese and Japanese keywords of 94 shops (肉包 finds 551蓬萊).
- Browser Back from the walk layout returns to the plan layout. Today Back leaves the page.
- Tell ramps from flat paths in the extractor. `tools/extract_corridor.py` says to fill this in by hand.
- Back from free walking with 從這裡找路, the home panel reads 「你在 你現在的位置」: hereAsStart names the start 你現在的位置 and the new start line puts 你在 in front. Found by /qa on 2026-12-08 (low).
- The canvas credit 「© OpenStreetMap」 at the bottom left of the map draws over exit labels such as 出口D-33, on the home map and the free-walk map. Found by /qa on 2026-12-08 (low).
- 10 of 365 starts have no point on the home map, so picking one draws no green dot and the map stays where it was. Since 2026-12-08 the 你在 line says so (「這裡還沒有地圖位置」), and the summary says so when such a place is the destination (44 of 1,530 places). They are zones joined only by connectors, with no corridor node and no building outline. Borrowing a neighbour's point would put 你在這裡 in the wrong place; the fix is a sourced point for each zone. Found by the /gstack-ship coverage audit on 2026-12-08. 2026-12-08: ヨドバシ梅田タワー周りの上空デッキ 2F got one (`zone_points` in `data/umeda-zone-anchors.json`: the OSM node where Bデッキ meets the tower). Left, with the reason: 地上 1F is the whole street, not one spot; 御堂筋線梅田駅 北改札前 B1, 阪神大阪梅田駅 東口 B2 and 阪急百貨店への通路 B1 have no OSM feature that names them and no official page that states a position (the city's text version gives only turn-by-turn walks, and live Overpass was down on 2026-12-08, so only the OSM API map call and the local dump were searched); ACTⅢ, 老松ビル and 第二渋観ビル (1F and 2F each) have OSM outlines, but they lie 100 m to 300 m outside the corridor box that the map is held to, so a dot there would be off the map.
- Fixed 2026-12-08: an alias now matches without its spaces, so ルクアイーレ finds ルクア イーレ (ship review rv4/adversarial-native#4). LINKS UMEDA for ヨドバシ梅田タワー was left out: no official page could be fetched to source it. (Added 2026-12-15 from osaka-info.jp/spot/yodobashi-umeda/, with バルチカ03 for イノゲート大阪; see docs/popular-places-check.md.) Found by /review and /qa of the search aliases on 2026-12-08 (low).
- Another name shares the 30 search rows with every other match. In the destination box 阪急 gives 51 matches and none of the 5 阪急大阪梅田駅 rows is shown (阪急梅田 shows all 5). The other way round, 梅田 in the start box loses 9 name rows to サウスゲートビルディング floors, 大阪 loses 5, and 店 in the destination box loses 5. No exact name match is lost. The order of name matches and other-name matches is the owner's call. Found by the ship review and /qa on 2026-12-08 (low).
- The other name is shown on every floor of the building, also on floors the page adds from the building outline: サウスゲートビルディング 13F, 14F and 16F show 大丸梅田店. The sources place the store in the building; none states which floors of サウスゲートビルディング it holds, so the other name shows on every floor until a source does. The owner chose on 2026-12-09 to keep showing it on every floor. Found by the ship review on 2026-12-08 (low). Since 2026-12-18 a floor whose guide shops all share one mall section shows that section first: 10F–16F read ルクア サウス (lucua.jp/special/south-open/), B2–3F and 6F–8F read 大丸梅田店 (their guide shops are 大丸梅田店); 4F, 5F and 9F have no shop rows and still read 大丸梅田店.
- A row shows the first other name, not the one that was typed: LUCUA shows ルクア大阪, 阪神百貨店 shows 阪神梅田本店. Found by the ship review on 2026-12-08 (low).
- Names that still find nothing: text longer than the stored name (ルクア1100; LUCUA 1100 finds it since 2026-12-18), romaji and hiragana (Daimaru, Hankyu), Chinese station words (大阪站, 大阪車站). Another name finds the building's floors, not the shops inside it. Each new name needs an official source. Found by the ship review on 2026-12-08 (low).
- The check that every other name has a building fails, and the credit line shows 自我檢查沒過, if a visitor gets a zone file without one of the building names in ALIASES (11 since 2026-12-16; イノゲート大阪 comes from the buildings file, not the zones file, so a failed buildings file alone also trips it) (an older saved copy beside a new page). Read from the code, not reproduced. The owner chose on 2026-12-09 to ship it as a disclosed note. Found by the ship review on 2026-12-08 (low).
- The two row checks for other names paint 11 hidden rows inside `begin()` on every load (12 since the shop-row check of 2026-12-09 joined them), before the start and the search boxes are set up. No input was found that makes them fail. The owner chose on 2026-12-09 to keep them there for now. Found by the ship review on 2026-12-08 (low).
- `tools/coverage.py` reads only `data/*.json`, so section E of `docs/coverage.md` still lists 阪神梅田本店, 大丸梅田店, ルクア イーレ and ルクア大阪 as not found, though search now finds the building for each. Found by the ship review on 2026-12-08 (low).
- At 375 px, after a destination pick the fitted route can put the green start dot under the left edge of the 回到我 button (start 梅田駅 南改札付近, destination サウスゲートビルディング 1F). Older than the search aliases. Found by /qa on 2026-12-08 (low).

## After 看附近街景 and 拍這裡 (2026-12-08)

Removed 2026-12-10 at the owner's request: both features, and with them the open items of this section.

## Skipped on purpose

- E11 Vibration at each turn. iOS Safari has no vibration API, so half the phones would get nothing.

## Route end is far from the shop (found 2026-12-03)

After shops were measured to the corridor itself, 186 shops count as reachable, but for 115 of them the route ends at a corridor node more than 40 m from the shop, because a route can only end at the two ends of a corridor stretch. Fix: cut a node into the corridor opposite the shop in `tools/extract_corridor.py`. Set aside by the owner in favour of the connectivity graph (`docs/designs/umeda-connectivity-graph.md`). `PLAN.md` still says 79 reachable shops in several places.

## Route over the 1F and 2F corridors (found 2026-12-04, eng review)

- What: let routing use the 1F and 2F corridors (`upper` in `data/umeda-underground.json`), and take in the 11 stairs tagged level "0;1" that join the 1F and 2F pieces.
- Why: 6 pieces span two or more buildings (for example one 2F piece joins ノースゲートビルディング, ヨドバシ梅田タワー and グランフロント大阪 南館). These are sourced walks between buildings; today routes use guessed 館內上下 connectors there.
- Pros: cross-building routes get a real path and a distance; the Hankyu side no longer depends only on `g09`.
- Cons: routes would pass corridors nobody has confirmed, so the step list must mark them; street-level paths once pulled underground routes up (see the comment at `tools/extract_corridor.py:49`), so a rule must stop that.
- Context: in this round `upper.edges` is for free walking only (`docs/designs/pre-check-indoor-corridors.md`, step 2). Since D8, `plan()` in `index.html` tries `world.data.edges` first and `world.roamEdges` only when that gives no route; what remains is the 11 stairs and using these corridors for every route.
- Depends on: the on-site walk of 2026-12-19, to learn whether the OSM level tags can be trusted.

- [ ] QA 2026-12-05 ISSUE-002 (low): a building name on the flat map can sit under a map button (「HEP NAVIO」 under 定位我 at 375 px). Names avoid each other and the screen edge only.

## Left open by the review of 2026-12-06

- `describe()` in `index.html` takes 「未確認」 from the last node of a joined flat stretch. A 1F or 2F stretch followed by an underground one in the same line is not marked. No such route exists from the fixed start of `tools/zone_reach.js`; other starts were not probed.
- `buildPlaces()` in `index.html` decides "reachable" from the underground anchors only, so 3 zones of イノゲート大阪 get a route from `plan()` while their note says there is none.
- A drag forward that starts while the walker moves becomes a drag of the next stretch when the walker arrives (`scrubTo`). Not reproduced on a phone.
- No `lostpointercapture` handling in the view's gesture code: a pointer that never ends would block later gestures until a reload. No known trigger.
- While the walker is held between two nodes, 從這裡找路 and 回到找路畫面 are hidden, and 定位我 does nothing without saying so.
- `tools/coverage.py` has two fixed numbers in its text (「10 棟」 and 「94」).
- `v51` in `data/umeda-zones.json` is typed 電梯 between 1F and 2F while its source says the ride changes at 3F. This follows decision D4; a 1F to 3F connector would say it better.

## Left open by the review of 2026-12-07 (floor links of 大阪駅)

- `zoneEdges()` in `index.html` adds every connector both ways and does not read `direction`; `roamLinks()` does. All 127 connectors are `both` today. `v72` (階段・エスカレーター 67) is typed 電扶梯 and `both`: the data cannot say "escalator one way, stairs the other". Since the ship review of 2026-12-07 every escalator step and roam link is tagged 方向未確認, because no connector has a source for its direction.
- With 完全無階梯, 大阪駅 3F is reached over `c26 > v50 > v51 > v52 > c28`, and ノースゲートビルディング 2F and 3F over `v60 > v61 > v62`. Every hop is 未核對 and the walk between two lifts inside a zone is not typed. The page says 「部分未確認」.
- `routeFor()` now tries the corridors alone first. A destination that is a zone, not a corridor node, still competes on the fixed 100 m per link: from the default start the route to 大阪駅 1F takes the guessed `up:osaka-st-b1` (277 m) though `c26 > v72` has a source (358 m). With 避開樓梯 on it is the same, because 館內上下 is typed `unsure` and that switch bans only stairs. A search without guess links before the one with them would change this; the order is the owner's call.
- `routeFor()` tries underground corridors, underground plus zone links, 1F and 2F corridors, 1F and 2F plus zone links, in that order. So from the two 1F nodes of the underground file (`osm-9014035679`, `osm-8987123750`) a zone link, a guess included, comes before the drawn 1F and 2F corridors: 98 places route over `c37` and `up:osaka-st-b1` (377 m) while the drawn corridors connect at 697 m.
- With 避開樓梯, corridor-first makes 330 corridor-to-corridor routes ride more escalator edges than before, and some routes that used lift, ramp or passage links are up to 139 m longer (721 m against 582 m). With no switch, 606 have more stairs edges. No connector in the data is checked on site.

## Left open by the review of 2026-12-07 (floor links of six more buildings)

- No source found states which way an escalator runs: `w17`, `w25`–`w27`, `w36`–`w46` and `v72` are all `both`, and `zoneEdges()` adds every connector both ways.
- The hours on a connector are shown as a tag (「來源寫 …」) but the route search does not read them, and it does not know the day of the week.
- A step-free route to ノースゲートビルディング 5F–10F rides JR's lifts to 3F and the ルクア lifts above; the walk between the two on 3F has no record.
- The default route to ノースゲートビルディング B2 goes up to 1F and back down (484 m by the page's count; the way along B1 counts 786 m), because every link costs a fixed 100 m.
- 大阪駅 5F has no step-free way in: `w27` is an escalator and `w34` is `unknown`.
- `tools/zone_routes.js` exits 1 when a row has no route (since the ship review of 2026-12-07) but does not compare the route itself; read the four new rows after a data change.

## Left open by the ship review of 2026-12-07 (floor links of グランフロント)

No connector fails the check today, so none of these shows on the page now.

- `begin()` in `index.html` checks and filters the connectors only when the buildings file loaded. Without that file a connector that names an unknown zone still makes `zoneEdges()` throw.
- `buildingZones()` skips the guessed floor link when a hand-written connector joins the two floors. If `badConnectors()` then drops that connector, the two floors have no link.
- A dropped connector keeps its entry in `anchors.connector_nodes`, so `linkedZones()` still counts its zones as linked.
- `tools/zone_reach.js` runs `badConnectors()` on the zone file as written; the page runs it after the generated zones and connectors are added.
- `selfCheck()` covers `badConnectors()` alone: no row with an unknown `from`, and no check of the `begin()` wiring or of the repeated zone id check.
- One lift ride is one route step per floor at 100 m each (`v80`–`v92`): a ride to 南館 7F reads as five 搭電梯 lines and scores 500 m.
- `v88` (北館 1F–2F) names lifts 北2 and 北4 only; `v87` also names 北3.

## Left open by the ship review of 2026-12-06

- With the step-free or no-stairs switch on, a route no longer falls back to the 1F and 2F corridors (owner's decision of 2026-12-06): it says 「沒有符合條件的路線」. To offer these corridors again under the switches, each `upper.edges` entry first needs a checked type.
- Two of the four joins pair an underground node at B1 with a 1F node. The step list now says 「在這裡上到／下到 …（上下方式未確認）」 there, but the first-person walk still jumps one floor, and nobody knows how the floors join at that point.
- A floor button sets `map.pin`, and `roamPut` never clears it: after a move to another floor the map stays on the old floor until 回到我.
- `tools/zone_reach.js` builds the join edges by its own rule, not the page's `joinEdges`.
- `tools/deploy.sh` does not run `node tools/zone_reach.js` before it deploys.
- The same building name on two outlines shares one outline lookup (`drawMap`).
- A view of zero size gives NaN in `clampMap` and `fitSpan`. Known trigger since 2026-12-08 (rv23 adversarial-native#5, `index.html:1156`): the page loaded in a hidden frame keeps a NaN map and shows 自我檢查沒過, and showing the frame does not repair it. A phone tab was never seen at zero size. Fix: return from `render()` when the view is 0 wide or high.
- Fixed 2026-12-08: a late 定位我 reading can no longer arrive after the player left free walking and came back. Each press gets a number; a newer press or any change of screen drops a reading still on its way (`findMe`, `setLayout`).
- `paintTools` writes the DOM and reads `offsetHeight` on every frame. Not measured.
- `tools/coverage.py` writes names into markdown unescaped, and stops with IndexError if a `PLAN.md` heading is renamed.
- The plan summary says 「・無樓梯」 for a route that runs only over an unchecked 1F corridor with no connector (大阪駅 1F ↔ イノゲート大阪 1F, 24 m; 2 of 119,852 pairs). Leave the words out when a corridor step ends on a node with `piece` set.
- The step list's handling of join steps (`paintSteps`: skip them, and say so when the floor changes) has no check in `selfCheck()`; it was looked at in a browser on 2026-12-06.

## Left open by the ship review of 2026-12-08 (map-first home)

The owner chose to ship with these open. None fails the load-time check on a phone-size screen today; the lines below say where one fails at another size.

- `setLayout('plan')` puts `#result`, `#counter` and `#records` back into the panel on every `plan()`, so keyboard and screen-reader focus inside them is lost after each pick. (`#counter` and `#records`: removed 2026-12-10 at the owner's request; `#result` is left.)
- On a turned phone the fitted route can span up to twice `fitSpan`, so the zoom jumps back on the first pan.
- Fixed 2026-12-08 (aa9d4b3): `playerActed` also counts a trusted `focusin` or `scroll`, and a `ResizeObserver` on `#planUi` fits a still-fitted route again when the panel changes height. Left: an iOS VoiceOver swipe that neither moves DOM focus nor scrolls the panel is still not detected, and nothing was run on VoiceOver.
- The deferred screen checks put `map` back with `Object.assign`, which cannot remove the `map.fit` key that `fitRoute()` added. Harmless today, because `drawMap` also needs `!map.follow` and an exact match. A later handler that writes state the restore list does not cover would leak into a real session in the same way.
- `#hereFloor` starts without `hidden`, so an empty grey floor pill shows at the top of the home panel before the data arrives. On a failed load it stays. Fix: add `hidden` to the markup; `paintPlan()` already sets it.
- At 375 px, a route fitted toward the west draws the 目的地（地面） tag partly under the B1/B2 floor buttons. `fitRoute()` keeps the route points 80 px clear, but not the tag text. Found by /qa (low).
- rv23 adversarial-native#3 (`index.html:1888`): after a destination pick the home panel is scrolled down to 開始走, so a note written by `gpsSay` (for example 「那裡沒有收錄的通道」 after a tap off every corridor line) sits above the part of the panel on screen. A screen reader still hears it. Fix: scroll `#planNote` into view after writing it.
- rv23 adversarial-native#6 (`index.html:2346`): the tap self-check fails in a 200x200 window, and the page then shows 自我檢查沒過. 240x320 passes. No phone is that small.
- rv23 adversarial-native#1, rv24 adversarial-native#2 (`index.html:2248`): the screen checks run on every load, replace `navigator.geolocation.getCurrentPosition` while they run, and use `setTimeout` where `requestIdleCallback` is missing. A reviewer measured one block of 170 to 360 ms on a desktop; nothing was measured on a phone. Measure it on the Osaka phone before 2026-12-19, or put the checks behind a query flag.
- rv23 adversarial-native#2, rv24 adversarial-native#1 (`index.html:79`): nothing was run on WebKit, a real phone keyboard or a real compass. In a reviewer's 390x664 emulation the first result row sits at y 518, so the on-screen keyboard may cover the rows. Try typed search on a real phone.
- rv23 adversarial-native#7, rv24 adversarial-native#3 (`index.html:1984`): a tap on the home map moves the start to the nearer end of the tapped line (up to about 157 m from the tap) and replaces a start picked from the list. There is no undo.
- rv23 adversarial-native#8 (`index.html:760`): a URL fragment that names a panel element (for example `#q`) scrolls the panel at load. That counts as the player acting, so the screen checks skip that load.
- rv22 specialist-batched#2, rv24 specialist-batched#1 (`index.html:2232`): no check drives the `ResizeObserver` line, and the `render()` at the top of `screenChecks` hides its redraw from the other checks. Looked at by hand in a browser on 2026-12-08.
- rv24 specialist-batched#2 (`index.html:1992`): standing still in 自由逛, a tap on the top line picks the map point hidden under it and can start a walk (47 of 105 grid points at 375x812). It was the same before this branch. Fix: pass a top-line tap to `mapTap` only while the walker walks.
- rv24 adversarial-native#4 (`index.html:2565`): on a failed data load the records box (`#records`) stays under the full-screen map and cannot be touched. 重試 is in the panel. Fix: move `#records` into the panel with `#result`. (The records box: removed 2026-12-10 at the owner's request.)

## Left open by the ship review of 2026-12-08 (a home-map point for the Yodobashi deck)

- The home-map point of ヨドバシ梅田タワー周りの上空デッキ 2F is corridor node `up-5203859254`, the tower's 2F door. The page also counts that node as ヨドバシ梅田タワー 2F, so a tap on the deck's dot, or free walking on it, says ヨドバシ梅田タワー 2F. Routes are the same. `up-5178011606`, 3 m away on the same Bデッキ way and in no zone's list, is the other candidate. Owner's choice (low).
- 自由逛 from the deck start still shows the 「這一區的通道還沒有收錄」 card and no walker: only the home map reads `zone_points`. Giving the deck corridor nodes would make it walkable; not decided (low).
- `tools/deploy.sh` does not run `node tools/zone_reach.js`, so its self-checks (a mistyped `zone_points` id among them) stop a release only when someone runs the tool. True before this branch (low).
- A `zone_points` entry that is `null` or not an object throws in the load-time check (自我檢查沒過 shows and the later screen checks are skipped) and in `tools/zone_reach.js` (a stack trace, not the message). `pt?.node` and `p?.node` would fix it; the final review was read-only, so it was left (low).

## Left open by the ship review of 2026-12-11 (shop card)

Below the blocking floor; listed in the PR and not fixed there. None fails the load-time check on a phone-size screen today.

- A mouse-wheel zoom while the card is open does not clear `cardFollow`, so closing the card can move the map back to the walker or start. Touch and key pans already keep the player's view. Fix: `cardFollow = false` in the wheel listener (`index.html`, the `view` wheel handler).
- The screen check that the card names a shop's building floor fails, and the page shows 自我檢查沒過, when the zones, anchors or buildings file does not load. Fix: run it only when `world.zoneShops` has a shop.
- Turning the phone while the card is open fits the route again and can move the card's shop off screen (`refitPanel` skips while the card is open; the resize handler does not).
- After 帶我去, focus falls to the page body, because the focused button is removed. The old 自由逛 shop row did the same.
- A shop name with `/` (2 shops) puts `%2F` into the Google Maps link's path. What Google does with it is not checked; the `@lat,lon` part still centres the map on the shop.
- Not tried: a real phone's touch, real airplane mode, and whether Google lists the right branch first for every chain (checked by hand for one FamilyMart search, 2026-12-10).

## Left open by the ship review of 2026-12-11 (keywords and opening hours)

Below the blocking floor; listed in PR #24 and not fixed there. None fails the load-time check today.

- Fixed 2026-12-11 on the same branch: shops with their own hours now take their mall's `null` days (the 16 ホワイティうめだ shops show no badge on 12-31 unless their record lists that day); after a `null` day the badge says 已打烊 with no 明天 time and no overnight run; a query of only accents matches no keyword.
- Settled 2026-12-14: both FamilyMart pages of ディアモール大阪 (`/shop/famima/`, `/shop/famima2/`) state 休館日 12月31日(木)、1月1日(金), so both records list those days as closed.
- The OpenStreetMap ドトール that stands in for Diamor's (node 3668361221, own hours from shop.doutor.co.jp) has no 12-31 or 01-01 in its record, so it takes the mall's closed days as no badge on those days, while Diamor's own ドトール record says closed. Settle from Doutor's or Diamor's page. Its OpenStreetMap point also lies about 27 m from where Diamor's floor map puts its ドトール, so it may be another branch.
- A badge the minute update removed (a `null` day, or after `use_until`) does not come back until the list or card is painted again.
- Keyword hits sort before reachable-first and exact-name hits. A generic keyword shared by 3 to 5 shops (藥妝店, うどん, 牛丼) can push a shop whose own name matches past the 30 rows shown. Ranking is the owner's call; the design put keywords first on purpose.
- Badges can be up to a minute stale: the timer is not aligned to the minute and pauses in a background tab. Fix: also run `paintStates` on `visibilitychange`.
- Two load-time checks pick their test shop by data order (`banded`, `timed` in `begin()`); the `timed` one picks with the real clock and goes quiet after `use_until`. A data refresh could make them fail or skip while the code is right. Fix: pick the subject by the property under test, with `ui.now` set first, and restore `ui.now` in a `finally`.
- A shop-info file that loads but has the wrong shape stops `begin()`, not just the badges. Needs a bad deploy; the service worker keeps page and data in one set.
- Lookups by `source` use plain objects without `Object.hasOwn`; no current source collides with a prototype key.
- Two OpenStreetMap shops with the same name on one floor of one zone: the guide entry (hours, keywords) goes to the first.
- `tools/page_check.test.mjs` has no test that a lost keyword fails `page_check.mjs`.
- Settled 2026-12-14 in the data: 串かつだるま (node 11716551807 and `shopguide/245`) and 牛たん焼き 仙台 辺見 (node 11716551808 and `shopguide/266`) now carry 12-31 as `null` (no badge), from ホワイティうめだ's page: 12月31日は営業終了時間が早まります, no time given (`dates_url`). Neither shop's own page gives year-end hours; 辺見's 01-01 is still unknown and shows its normal hours. The code gap stays: an OpenStreetMap shop not linked to its mall's guide entry gets no mall days; fix by matching the mall by the hours record's URL.
- `jstNow` relies on `hourCycle: 'h23'`; an old WebKit without it would read afternoons as 12-hour time (the load-time check catches it). Fix: add `hour12: false`.
- The hours check (`okDays`) does not require a day's spans to be sorted and not to overlap, which `openState` assumes. Today's data meets both.
- Shop hours and keywords to check again before the next data refresh: see the data doubts in PR #24.
- Third keyword pass on 2026-12-14: 43 more shops got keywords and 22 more places got hours (sweets and 和菓子 counters in 阪急 and 阪神, cafés, bakeries, Zoff, SABON). Not added: すき家 (official Chinese name 食其家), なか卯 and PRONTO, because street-level shops have no search row; ロッテリア, whose Umeda branch is now a ゼッテリア; 元禄寿司 and はなだこ (no official page found); アイスモンスター (no longer in グランフロント大阪's guide). Hours left out because the branch could not be tied to a map place: 乃が美 (the 芝田 page names no building), カフェ・ド・クリエ and Seattle's Best Coffee (no hours on an official page), and the OpenStreetMap twins of shops whose mall page gives hours.
- Fourth keyword pass on 2026-12-14, from a popularity list: three web searches (Chinese, Japanese and English visitor guides and rankings, about 150 pages; third-party pages used only to rank, never as data) were merged into the 200 most-recommended Umeda shops. 47 already had keywords. 33 more shops now have keywords and 25 more places have hours (阪急 and 阪神 sweets counters, Grand Front shops, ホワイティうめだ restaurants, 阪急三番街). Not added: サラベス (the brand lists no Osaka store), 函館函太郎 (official page says 南館 7F, the map has B1), Zara Home (not in Grand Front's shop list), and サンシャイン, まきの, まんねん and きじ (no official page). AUX BACCHANALES's year-end hours are left out: the notice found was dated after the day it was read.
- About 95 of those 200 are not on the map at all: they are inside 阪急うめだ本店 and 大丸梅田店 above B1, LUCUA, 阪急三番街, HEP FIVE, KITTE大阪 and グラングリーン大阪, or on streets the map does not draw (for example Nintendo OSAKA, ポケモンセンター's floor, カカオサンパカ, ドン・キホーテ, 一蘭). Adding them needs shop positions, which this project does not take from unlicensed guides. The list is in the PR of this pass.
- Map positions that official pages contradict (OpenStreetMap data, not changed here): GARB MONAQUE is at うめきた広場 1F, not 南館 1F; Columbia is on 南館 4F, not 5F; 函館函太郎 is on 南館 7F, not B1; サンシャイン moved to 大阪駅前第3ビル B2 in 2025 (third-party lead only).

## Landmarks above ground (2026-12-14)

- A landmark routes to the exit nearest in a straight line. A hotel whose door faces another street, or a river or rail line between, can make another exit better. Fix by hand per landmark when a player reports it.
- 98 landmarks, not 100: the hand list stopped where the next candidates were plaques and small offices. Big buildings with floors (HEP FIVE, グランフロント大阪, 梅田スカイビル floors) are found as floors already and stay out.
- Love hotels are left out by id in `DENY`; a new one in a fresh OSM dump comes in as a plain hotel until it is added there.
- Most landmarks have no Chinese name in OSM; only 7 have one. Official Chinese names, from each place's own site, would help as they did for shops.

## Left open by the eng review of 2026-12-12 (Chinese shop-name search)
- More official Chinese names. The research of 2026-12-11 and 12 stopped at its time box; not reached: デメル, ヴィタメール, bills, ベルアメール, KIEFEL, PAUL and Ice Monster (Taiwan presence only on social pages that could not be read), and about 15 Japan-only chains. サイゼリヤ has only the mainland 萨莉亚 on an official page; its Taiwan and Hong Kong sites did not load. Rules and the research list: `docs/designs/chinese-names.md`. A second pass on 2026-12-14 added JINS and ネスプレッソ and found no official Chinese name for 16 more brands (list in the design doc); the keyword pass of the same day found 2 more: 源吉兆庵 (kitchoan.tw) and リンツ's 瑞士莲 (lindt.cn, Simplified), and none for 41 others it looked at. The popularity pass found 1 more: 辻利兵衛本店 辻利兵衛總店 (tsujirihei.co.jp, Traditional; モロゾフ and Columbia were already stored). The Alley (鹿角巷) and Bose (博士) appear only on third-party pages, and bose.cn did not load.
- Context-aware Simplified matching. A Simplified character that stands for two Traditional ones that both occur in the data (发 for 発 and 髪) matches only itself, even when the rest of the query would tell which one is meant. The visitor types Traditional, where this does not happen. OpenCC's phrase tables (`STPhrases`) could settle it per word; the page matches substrings, so it needs a word step first.
- Japanese pairs the class rule still joins. The Japanese table's edges are always kept, so 庄 and 荘 count as one (荘 also finds うなぎの中庄), and so do 塩 and 䀋. The ship review of 2026-12-13 took out the 7 OpenCC pairs of two distinct characters (坂 and 阪, 村 and 邨, and 5 more). A per-character list of left-out pairs in `tools/char_form.mjs` would settle the rest once a visitor hits one.

## Follow-ups to "Shops a visitor can recognise" (2026-12-08)

Left out of that change on purpose. `PLAN.md` section 5 has what was built.

- Readings for shop names with kanji (770 of 1,675 entries). Needs a sourced reading, for example OpenStreetMap `name:en` or `name:ja-Latn` tags (ODbL) or Wikidata labels (CC0); the page cannot work one out from kanji. (The romaji reading: removed 2026-12-10 at the owner's request.)
- Search by romaji. The filter matches the Japanese name, the Chinese kind word and, for 94 shops, their keywords (Latin ones without accents or spaces); typing "sutaba" finds nothing.
- Pictograms for public facilities (lifts, escalators, lockers, information desks). The data has toilets only.
- Station numbers and line colour chips for the stations and their exits.
- Drawings of landmarks a visitor can see from far off.
- `romaji()` reads は and へ as ha and he and hiragana おう as ō everywhere, and splits words only where the script changes (ドトールコーヒーショップ is one word). A sourced reading fixes each. (Removed 2026-12-10 at the owner's request.)
- The flat map names fewer shops by their Japanese name than before in a crowded view (6 or 7 where it named 11 to 16 in the densest B1 view at 375 px), because a name is no longer drawn over an icon.
- The reading is drawn by CSS from a `data-yomi` attribute, so it cannot be selected or found with the browser's find-in-page. (Removed 2026-12-10 at the owner's request.)
- No check reads where the destination's kind word is drawn: it moves over the 目的地 tag when the start's tag is under the pin (seen once by hand: セブン-イレブン B1 from Holly's Café). A check needs the text positions and a start close to a shop at every window size. The upper place can also fall under the top line or off the map when the pin is within about 72 px of the top edge (review rv2 red-team#1, worked out from the numbers, not seen).
- On a short or landscape window the map names few shops or none: icons stay 22 px and a name may not cover an icon (review rv1 adversarial-native#2). The zoom check skips its name clause under 400 px of window height for that reason. The skip reads the window's height, not the map's free height: 19 window sizes from 568x193 to 2000x405 load clean, but a window just over 400 px with a taller panel is not ruled out (review rv2 adversarial-native#3).
- Shop icons are drawn after the corridor lines and can cover parts of them (review rv1 adversarial-native#3). The route is drawn over the icons since the owner's ruling on review rv4.
- Done 2026-12-11 (shop card): a tap on a shop icon on the home map, or in 自由逛's top-down map, opens the shop card. ~~Shop icons on the home map look tappable, but a tap there still moves the start to the nearest corridor (older behaviour; review rv1 adversarial-native#5).~~

## Follow-ups to shop fronts in the first-person view (2026-12-09)

Left out of that change on purpose, or found while building it. `docs/designs/scene-shopfronts.md` has what was built. `/review`, `/qa` and the ship review ran on 2026-12-10; what the ship review left open is at the end of this section.

- Fronts for the 256 mall guide shops. They have a mall section and no point, so ディアモール大阪 and ホワイティうめだ show few fronts. Needs a sourced point for each shop, or the order of the shops along each section; the malls' own floor maps may not be traced.
- The owner's three choices in the design note: a front keeps its kind's colour while its token is grey; the round sign of a shop with a front is 1.5 m and has no stem; the 15 m limit (102 fronts; counted before the narrow-front rule of the review: 104, and 136 at 20 m, 220 at 40 m). (The grey token: removed 2026-12-10 at the owner's request.)
- The round signs of one wall hang in a line, so past about 12 m a nearer icon partly covers the next, and two or three signs have text at one time. Not tried: hanging neighbours at two heights, or a second row of boards.
- A round sign still shows through a wall of another corridor, as tokens did before. Only the fronts are hidden by walls.
- The destination pin (終) floats over the shop's own point, some metres behind the wall that carries the shop's sign.
- No check reads a front's colour or place back from the canvas. The rules are checked as functions, and since 2026-12-10 one load-time check reads the text a walk frame writes (the destination's name board comes last; the view from above names no other shop); the rest of the drawing was looked at in screenshots. Mutants that survive the page check (ship review p1, specialist-batched#1 and #2): a front in a chain's own colour, a front seen from behind its wall, the near wall drawn first, signs hung on fronts in the view from above, a board over an exit sign, a nearer icon not blocking a board.
- The draw time was read on a desktop in headless Chromium only. The reading on the Osaka phone before 2026-12-19 is still the owner's step.
- The street shops (268) have a point but are not drawn in first person, as before: no route reaches them.
- Older than this change, found while comparing pixels: in the view from above, the pixel row at the horizon (`H * 0.45`) keeps a trace of the frame drawn before it. Measured, not seen: after a switch from first person that row differs between two builds, and it is the same when both start from an empty canvas. Likely cause: `drawScene` fills the sky down to that line and the floor from it, the line is not on a whole pixel, and the canvas is not cleared first. Fix to try: round `HZ` to a device pixel, or fill the whole view first (low).
- Left open by the ship review of 2026-12-10 (p1), none of them blocking:
  - Done 2026-12-10 with the 阪急うめだ本店 B1 shops: the two walk-frame checks now fail when no walk frame was read (`check(seen.length > 0, ...)`; a scratch copy that tries no shop fails the page check). They try the first 12 places and read up to 4 walks (4 today) (specialist-batched#3, adversarial-native#3, Codex structured).
  - Those checks add about 35 to 40 ms to every load on a desktop, and about 200 ms with the processor slowed 4 times (adversarial-native#2). Kept on every load; capping at one walk is the cheaper choice.
  - `shopFronts()` runs in `begin()` before the places and the buttons are set up, with no guard: a shop with no point or an edge naming a missing node would leave the page with no places. Neither exists in today's data, and the page check in CI would fail first (adversarial-native#1).
  - The front's pale panel is the kind's colour with `40` added, which holds only while every `KIND` colour is 6-digit hex (adversarial-native#4).
  - Fronts and walls stop at 50 m but a front's round sign is drawn to 90 m with no stem, so discs of 10 px or less float there (adversarial-native#5).
  - A shop with no front for lack of room (2 today) keeps its token at its own point, which can overlap the round signs of the fronts beside it (Codex structured).
  - At the end of a route the destination's sign is inside the first-person frame for 25 of the 102 shops with a front (21 with the old token place): routes end at the nearest corridor node, a median 29.7 m from the sign (adversarial-native#6; older than this change).

## Left open by the review of 2026-12-09 (ディアモール大阪 guide shops)

- Floor of ディアモール大阪: OpenStreetMap puts 12 of the shops that stand for guide shops on level -2 (B2), while the mall's own guide and the zone say B1. One side is wrong. Look for leads anywhere (Google Maps may be used as a lead only), then settle it from the mall's floor map or the Osaka City barrier-free map before changing any floor in `data/`. A guide row is hidden only by an OSM shop on the same floor of the zone (the floor the page uses), so a shop the two sides put on different floors shows twice until this is settled.
- When an OSM row stands for a guide shop, the guide's mall section (`area`) is not shown on the OSM row.
- Near-duplicate names still show twice (DoCLASSE / DoCLASSE ディアモール大阪メンズ店, そじ坊 / 信州そば処そじ坊, ace / ace.BAGS&LUGGAGE, 12 TWELVE AGENDA / TWELVE AGENDA). Looser matching could merge different shops; decide a rule before changing it.
- Before guide shops go on a zone that is also a building floor: count that floor's OSM shops from the buildings file in `osmLeft` and in the load-time check, or both copies show.
- Guide shops need the buildings and anchors files to load; if either fails offline, all of them drop without a message.
- An OSM shop counts in its buildings-file zone and in its nearest corridor node's zone, so one OSM row can stand for a guide shop in each of two zones (the load-time check uses the same rule and cannot catch it). Count only the buildings-file zone when there is one, after checking which shops that moves.
- When two guide shops share a name, which one OSM stands for follows list order, not where the OSM shop is.
- The load-time check searches for one guide shop per zone; a non-array `shops` value would stop the rest of begin().
- `docs/coverage.md` counts the 256 guide shops (86 of ディアモール, 170 of ホワイティうめだ) in 建物樓層店家 (zone_reach), including the ones the page hides because OSM has them; `tools/coverage.py` D does not count guide shops at all.

## Left open by the review of 2026-12-09 (ホワイティうめだ guide shops)

- Branch suffixes keep a second row: 37 guide names end in a branch name such as `ホワイティうめだ店`, so OSM `スターバックス` and guide `スターバックスコーヒー ホワイティうめだ店`, OSM `すし金` and `梅田酒場 すし金 ホワイティうめだ店`, OSM `BREAK` and `CAFE BREAK` each show twice. B1 OSM shops whose nearest node is in no zone (中央軒, 丼丼亭, 屋台餃子 あらき and others) also show next to their guide row, because `whity-b1` has only 4 corridor nodes. Same open rule as the near-duplicate names above.
- OpenStreetMap puts Histoire, tutuanna and DoCLASSE nearest to `diamor-b1` nodes, while the ホワイティうめだ guide lists them in ホワイティ; both rows stay. One source is wrong or these are two branches: settle it from the mall floor maps, not by guessing.
- A broad kind word (餐廳, 居酒屋) reaches the 30-row cap before most guide shops; worse with each mall added.
- One guide category ends in `、` as the guide writes it (`クツ修理、カバン修理、合鍵、時計電池交換、`); `zh-Hant` is empty on every guide shop, so a later `?? name.ja` fallback would show blanks.

## Left open by the ship review of 2026-12-09 (阪神梅田本店 B1 floor-guide shops)

- The load-time check of the note under a zone's shops puts made-up lists in `world.zoneShops[zone]` and puts the real list back with a plain assignment. If `paintRoam()` throws on a made-up list, the zone keeps a made-up shop for that session. Put the swap in `try { ... } finally { ... }`, as the `marks()` helper does.
- If the 162 hand-entered shops go missing from `data/umeda-buildings.json` (for example `tools/extract_buildings.py` writes to a path that has no old file, so it keeps 0), every check stays green. Add `twin-south-b1` to `mustReachGuess` in `tools/zone_reach.js`; it already requires a shop on each floor it lists.
- `keep_official` counts a building as lost when OpenStreetMap still has the building but no shop with a level in it, and the update stops. The stop loses no data. Keep such a building by its OpenStreetMap id, and report it lost only when the building itself is gone.
- `keep_official` drops a hand-entered shop when OpenStreetMap has the same name on the same floor: its `category`, `url` and `seen` go, and a player's confirmation saved under its `source` has no shop. Guide names with a note in brackets (アイズデリ（伊藤ハム）, とり鹿（焼鳥）) do not match an OpenStreetMap name without the note, so both would show. (Confirmations: removed 2026-12-10 at the owner's request.)
- The `licence` field of `data/umeda-buildings.json` still says the whole file is ODbL from OpenStreetMap. `data/LICENCE.md` names the 162 entries as the exception and does not give their licence (the hand data of `data/umeda-zones.json` is CC BY 4.0). Decide it and write it in both places.
- Hand-entered shops have no end date: `seen` is saved and nothing reads it. Food-floor counters change often.
- The kind word follows the guide's heading: カレーのくち under 和菓子 shows 甜點, 阪神ビールスタンド shows 速食. The 吃的 chip lists 15 of the 162. A name with a variant character (鶴屋𠮷信, 本髙砂屋, 練りもんや㐂多) is not found when the common character is typed.
- `_check_keep_official()` runs only when `tools/extract_buildings.py` runs. CI runs the Node checks only.

## Left open by the 阪急うめだ本店 B1 floor-guide shops (2026-12-09)

- The row says 大阪梅田ツインタワーズ・ノース B1, not 阪急うめだ本店: `ALIASES` has no other name for this building, and each new name needs an official source that places the store in it. Typing 阪急うめだ本店 finds only the OpenStreetMap department-store row on B1. (2026-12-17: 阪急うめだ本店 and 阪急百貨店 now find the building, see docs/designs/dept-floors.md.)
- `data/umeda-zones.json` has no zone for any floor of the store. The 142 shops sit on the floor the page makes from the building data (`bld:大阪梅田ツインタワーズ・ノース:-1`; since 2026-12-17 the zone `twin-north-b1`), entered by the 7 corridor nodes inside the building's outline; no source states a B1 door, and `hankyu-dept-passage-b1` is not joined to it. All 142 get a route from the default start (checked in the page on 2026-12-09).
- B2 is not entered. The guide (`floorb2.html`, read 2026-12-09) has 74 rows; the page reaches B2 only by its guessed 館內上下 link from B1, and 7 rows are goods, not shop names (日本酒, 焼酎, 洋酒, ワイン, たまご, 煮魚, 焼魚). OpenStreetMap has ルピシア on B2, which the guide lists too.
- Only what the guide shows was entered. Its page source also holds, inside comments, クラブハリエ under 洋菓子 and a 薬局（院外処方箋受付） list (共栄薬局, ヘルスマート, 馬渡はちみつ); the page title still says 薬局. Read the page again before the trip.
- Not entered: たねや茶屋 under カフェ (OpenStreetMap has it on B1; its row has no heading or read date), and the 21 rows under そのほか, which are counters and event spaces (among them 海外お客様カウンター, 免税承り, 外貨両替機 and コインロッカー（有料）, which a visitor may look for).
- The kind word follows the guide's heading, as on the 阪神 floor: tea and coffee names under 洋菓子 (マリアージュ フレール, ムレスナティーハウス, 中村藤吉本店, ネスプレッソ, コーヒーギャラリーヒロ) and ヨックモック and 辻利兵衛本店 under 和菓子 show 甜點. The 吃的 chip lists none of the 142. Names are kept with the guide's own brackets (＆ OKOSHI（アンド オコシ）, CASANEO（カサネオ）, 四季の折詰 徳（のり）) and its half-width dot (トアロード･デリカテッセン).
- 20 names are on both food floors (赤福, 551蓬莱, RF1 and others); their rows differ only in the building name. This guide writes 鶴屋吉信 and 本高砂屋 with the common characters, the 阪神 guide 鶴屋𠮷信 and 本髙砂屋.
- Done in the same change: `tools/zone_reach.js` fails when `twin-north-b1` (before 2026-12-17 `bld:大阪梅田ツインタワーズ・ノース:-1`) is not routed or holds fewer than the 142 floor-guide shops. The 162 on the 阪神 floor still have no such check: if they go missing from `data/umeda-buildings.json`, every check stays green.

## Deferred from plan: docs/designs/find-missing-shops-and-links.md

All P1. Research stops on 2026-12-10.

- 大阪駅 B1–3F: links between floors (target: 78 shops). Partly done 2026-12-07: `v72` (B1–1F) and the level walks `c37`–`c39`. Added 2026-12-07: escalators 1F–2F–3F at the atrium (`w25`, `w26`, entered on ノースゲートビルディング where the maps draw them) and 3F–5F 時空の広場 (`w27`), and the city's lift 26 as a second source on `v61` and `v62`. Still missing: the direction of escalator 67 in `v72` (typed 電扶梯 both ways; no source found says which way it runs; the JR premises page returned 403 on 2026-12-07), and a named step-free lift for 3F–5F.
- グランフロント南館・北館: done 2026-12-07 for 南館 B1–7F (`v80`–`v86`) and 北館 B1–6F and 9F (`v87`–`v93`), from the official floor maps. The maps show which lifts are drawn on each floor, not a written list of stops. `v93` (北館 6F to 9F) is not marked step-free: no map of 7F and 8F is published. Still missing: 南館 11F (the data has no shop on 8F and 9F), the link from うめきた広場, and a node on the drawn corridors for each floor. Rule decided 2026-12-07 (in the zone file `note`): a lift of the same name drawn on the official floor maps of both floors counts as step-free, `verified: none`.
- 大阪駅前第1〜第4ビル: done 2026-12-07 for B2–2F (第1: B2–1F; the data has no shop on its 2F), lifts `w01`–`w15` and escalators `w36`–`w46`, from each building's tenant guide (a table of lift and escalator stops as a range, not floor by floor). The lifts of 第2 and 第4 are marked step-free (a wheelchair lift is stated), those of 第1 and 第3 are `unknown`. With 完全無階梯 only 第2 has a way in (`c23`); 第4 has none yet (`g04`, `c17`, `c18`, `w16` are `unknown`). The hours come from guides of 2021 to 2024; the 第3 lifts have none recorded because the guide gives no weekend hours. The old 館內上下 records `v10`–`v42` were removed. Still missing: where the lifts and escalators are on each floor, and a node on the drawn corridors for 1F and 2F.
- HEP FIVE: entered 2026-12-07 as guesses for B1–7F (`w20`–`w24`) and the 1F front entrance (`w35`) from the tourism bureau's accessibility page, which says every shop is reached by lift with no step but lists no stops. The official site did not load, so no floor map was read. Still open: one guide site says the ホワイティうめだ entrance is HEP FIVE B2F, and `g08` assumes B1. `w20`–`w24` carry `step_free: unknown` since the ship review of 2026-12-07, because a guessed lift must not put a 完全無階梯 route on five guesses; set them to `yes` only with a source that lists the stops.
- 大阪富国生命ビル: done 2026-12-07 for B2–1F (`w17`–`w19`) from the official floor maps. The escalator is labelled on both maps; the lift is an unnamed symbol at the same place on both, so `w18` is a guess.
- ノースゲートビルディング: B1–3F is done (`v60`, `v61`, `v62`). B2, 5F and 7F–10F done 2026-12-07 (`w28`–`w33`) from the ルクア floor maps, which print a name beside each lift; `w34` joins 5F to 時空の広場. Not known: which ルクア lift names are JR's lifts A, B and J, and how 11F is reached.
- Group A (10 buildings): searched again 2026-12-07; no statement good enough for a connector. Kept as 「沒有收錄」. What was found, for a later round: ハービスENT office tower has a B2 entrance from ガーデンアベニュー (a private guide site, office entrance only); 阪急グランドビル joins the 南北コンコース on 1F and the 東西通路 on 2F (a 阪急電鉄 drawing of 2012); NU茶屋町 is reached along the street from 茶屋町口 with some steps, and by lift inside (tourism bureau, no stops listed). ギャザ阪急 is at 芝田1-3-1 and is not 阪急ターミナルビル (芝田1-1-4), so the label in the research table of `PLAN.md` is wrong. The sites herbis.jp, nu-chayamachi.com, hankyu32.hankyu.co.jp, h-sanbangai.com and osgroup.co.jp timed out again.
- Group B (19 unplaced statements): searched again 2026-12-07. Entered: nothing as a connector. Found, not yet entered: ガーデンアベニュー runs from 阪神大阪梅田駅 西改札 and 四つ橋線西梅田駅 北改札 west to 西梅田公園, with slopes and a lift to the street at the west end (city map umeda05-2, floor not printed), so it can become a zone once a floor is stated; 阪急三番街 北館 and 南館 can be crossed on 1F and B2 only (a guide site of 2026-01); the 駅前ビル join ディアモール on the B2 level (press, not per building); 東梅田駅 exit 8 is labelled 駅前第4ビル, reached by a slope and then stairs on the station drawing. 阪急サン広場地下通り, the ホワイティ entrances of 阪急グランドビル, 阪急三番街, ツインタワーズ and HEPナビオ, and the HEP FIVE floor (B1 or B2): still no source.
- Group C (the 北改札 island): partly done 2026-12-07. The 6 shared OpenStreetMap nodes were already joined by `tools/extract_corridor.py`. Added: the city's lift 28 from 北改札前 B1 to the deck on 2F (`x03`, step-free) and from the street to the deck (`x05`, the same lift and the same claim), the deck to ヨドバシ梅田タワー 2F (`x04`), and 阪急 大阪梅田 1F–2F–3F by lift ❷ (`x01`, `x02`). `c34` now names the lift by the city's number 2 (⑤ was a photo number). Taken out in the review of 2026-12-07: two guessed deck links to ノースゲートビルディング 2F and グランフロント大阪 南館 2F. The sources say the deck meets 大阪駅 (カリヨン広場) and グランフロント (うめきた広場) on the 2F level of ヨドバシ and do not give the floor on the far side; as 100 m guesses they pulled 207 of 5,489 sampled routes onto a guess, 90 of them fully sourced before. Enter them again only with a source for the far-end floor. Not settled: `c35` (ヨドバシ梅田ビルのエレベーター, 北改札 to the street) and lift 28 (`x03`, `x05`) may be one lift under two names; no source in the file says so, so they stay apart. The added claim on `g09` says exits 4 and 5 are drawn as stairs with a lift symbol beside exit 5; `g09` stays 通道 with `step_free: unknown`, so 避開樓梯 still uses it. Lift ❷ is printed as B1F–10F but its B1 stop is not entered (`c34` is the B1–3F link). After the review no shop route uses `x03` or `x04` from the default start: ヨドバシ 2F is reached over two guessed 館內上下 links (200 m) before the sourced `g09 > x03 > x04` (300 m), the fixed-cost problem noted above. Still missing: a sourced link from the island to the drawn corridors (the station drawing shows the 北改札 and 中改札 concourses as separate areas, and only stairs 3A toward JR), and the lifts of ヨドバシ梅田タワー B1–8F (links-umeda.jp did not open).
- Group E (department stores): partly done 2026-12-07. 阪神梅田本店 B1–9F is entered (`x06`–`x13`) from the store's list of wheelchair-priority lifts and their stops; 8F is not a floor in the building data, so `x13` goes from 7F to 9F. `x07` (B1–1F) carries `step_free: unknown` on purpose: the only way into the store on B1 is the corridor nodes inside its outline, which no source states, and with `yes` a 完全無階梯 route rode `x07` up and straight back down to pass stairs on the B1 corridor (34 of 42,222 sampled routes). Set it to `yes` when a B1 door has a source and the bounce below is fixed. The B1 doors are not entered: the B1 map only labels door ② ディアモール側, and a guessed link there gave routes to the 駅前ビル a shortcut through the store (23 routes got shorter in the comparison of 2026-12-07), so it was taken out. 阪急うめだ本店 and 大丸梅田店 publish drawings of lifts but no list of stops, and 大丸 prints that stops may change, so nothing was entered. ルクア was done earlier (`w28`–`w33`).
- Fixed 2026-12-07 on `fix/zone-bounce`: a route no longer rides one zone link twice. `findRoute()` searches again while its answer rides a link twice, each time watching one more link, so it gives the shortest route that rides each link once (no limit on watched links; the same-zone sample below needed 5 at most, 5 ms per search on a desktop). In the sample of 42,222 routes, 183 rode a link twice before and 0 do now; 0 routes were lost and 179 got longer, because they now follow the corridors. Still open: between two corridor nodes of one zone that no underground corridor joins (1,124 ordered pairs sampled, 12 nodes a zone), `routeFor()` tries the 1F and 2F corridors before a ride round other floors: 811 pairs rode round before, 12 do now with both switches off, and 6 get no route. With 避開樓梯 on, 687 of those pairs get a ride round other floors that rides each link once and 193 get no route (853 and 29 before, when a round could ride a link twice). With 完全無階梯 on, 908 get no route (454 before, when the other 454 rode a link up and back). The page has no way to say "both doors are on the same floor, walk inside". `x07` stays `step_free: unknown` until a B1 door of 阪神 has a source.
- Found in the review of 2026-12-07, older than this change: section C of `docs/coverage.md` walks only `data/umeda-zone-anchors.json` and the hand-written connectors (`tools/coverage.py:46`), so a floor that is written by hand as a zone is listed as cut off although the page routes it over the corridor nodes of the building outline. The 13 floors added on 2026-12-07 moved the 「還沒找到」 count from 46 to 59. Use the same rule as `buildingZones()` in `index.html`, or take the routed list from `node tools/zone_reach.js --json`. Fixed 2026-12-08 on `fix/coverage-section-c`: sections C and D now take the routed list from `zone_reach.js --json`; D also looks up the `bld:` zone the page makes for a floor with no hand-written zone. Section C went from 17 zones to 1, 「還沒找到」 from 59 to 43, and section D from 511 shops to 323. The one left, `hanshin-east-passage-b1`, is not cut off: both of its connectors are drawn in the OSM corridors (`in_osm`), but it has no corridor node, so the page cannot pick it as a destination.
- The route comparison before a zone data change must use many starts and all three switch settings, not only the default start: the comparison of 2026-12-07 from the default start alone (459 same) missed both problems above.
- Record the numbers in `PLAN.md` at the cutoff, with a before figure for sourced-only coverage.

## Toilets on building floors (2026-12-15)

63 toilets were added to `data/umeda-zones.json` as zone entries (kind `toilets`) from official floor maps and Osaka City's バリアフリートイレマップ (umeda03, 2026-06). Station toilets say in `area` whether they are inside the fare gates. Left out:

- Upper floors (2F and above) of グランフロント大阪, LUCUA / LUCUA 1100, 大丸梅田店 and 阪神梅田本店: the official maps show them, but with ~60 more rows a search for 廁所 would push the underground ones past the 30-row limit. Add them when the list can rank by distance from the start.
- JR 大阪駅 and 北新地駅 ordinary toilets: jr-odekake.net refused automated reads (403); only the accessible ones from the city map are in.
- 大阪駅前第1ビル (no official site found), 阪急三番街, HEP FIVE, ヨドバシ梅田, KITTE大阪 (official sites unreachable on 2026-12-14). HEP FIVE B1 and ヨドバシ B1 have one accessible toilet each from the city's text list, with no position.
- 阪神大阪梅田駅 西口・百貨店口内 (B1) and the plain toilet at the east exit B1: no zone on that floor, or the floor was unclear on the map.
- 阪急大阪梅田駅 1F toilet by the 三番街 bus terminal: the map does not name the floor.
- A zone toilet has no point, so the route ends at the zone; the guide's words (e.g. 「サニーテラス H-28号階段横」) are in its name.
- JR 大阪駅 うめきた西口 (1F) and うめきた地下口 (B1) accessible toilets: the city map lists them, but the 大阪駅 zones are the main station, about 300 m away; they wait for an うめきた zone.
- 西梅田駅 north toilet (near exit 3): Osaka Metro's map draws it in the same colour as the free concourse but has no legend, so the data does not claim it is outside the gates.

## Left open by the Shinsaibashi zones (2026-12-16, docs/designs/shinsaibashi.md)

- Dotonbori streets (2026-12-17, docs/designs/dotonbori.md) leave open: 道頓堀橋/相合橋/日本橋 are car roads in OSM so not searchable; ひっかけ橋 has no source; 心斎橋 exit 6 and 4-a/4-b are not joined; the floor buttons and 去道頓堀 during a walk can draw the streets faint; no load check for the sky look; the 心斎橋筋 arcade roof is drawn as sky.
- Shinsaibashi zones have no map dot or line; the step list carries the route. OSM has positions for the subway exits and for クリスタ長堀, 大丸 and PARCO that could become `zone_points`-like map points.
- 6 shops that the research listed (DoCLASSE, PUAL CE CIN, ＱＢハウス, WithGreen, スキヤキフジオ, ドトールコーヒーショップ) have no page on the クリスタ長堀 shop list of 2026-12-16, so they are left out.
- 心斎橋PARCO: the official site was down all of 2026-12-16 (HTTP 503/504); its own access text, the floor that meets the station and its shops are missing. Its two connectors rest on 大丸 and OSAKA-INFO pages.
- No source found for: 大丸心斎橋店 南館 underground, 北改札 to 南改札 outside the gates, level numbers of the station floors (labels like 北改札外 stand in for them).
- 心斎橋 exit 6 escalator is out of service 2027-01-08 to 2027-03-19 (planned); 四ツ橋 exit 6 closes from 2027-01-13. Recorded in `unplaced`; revisit after the trip.
- 心斎橋PARCO B2F–14F shops: its site answered HTTP 504 (maintenance) four times on 2026-12-18; retry, and add its stated joins to 大丸心斎橋店 本館 (the Daimaru floor diagram draws a connecting passage on 2F–10F). 大丸心斎橋店 南館 still needs a source for its join to 本館.
- The page check got about 17% slower with the LUCUA and 阪急メンズ大阪 rows (62 s against 52 s on one machine; the route check 47 s against 41 s), and a slow CI runner took 152 s for one run, so the test's limit went from 150 s to 300 s on 2026-12-18. The cost is the load-time checks that walk every guide shop; sample them when it grows again.
- 阪急メンズ大阪 shop names are read from floor-map images: 3 names on 5F and 1F may be two shops each or misread; 142 of 154 rows have no category. A HEP NAVIO B1 link to the underground has no source yet, so routes end at exit J-3.
