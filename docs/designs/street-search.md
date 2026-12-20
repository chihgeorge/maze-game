# Several-word search and Umeda street shops (2026-12-19)

The owner typed 唐吉訶德 梅田 in Osaka and got nothing, then asked for a name-and-place search and for the street shops to be filled in.

## Several words

`matchRows` first looks for the whole text, as before. When nothing has it and the text is several words, a place is a hit when every word fits the place (name, kind, other names, keywords) or where it is (`whereOf`: area words, the building or exit its row names, that building's other names), and at least one word fits the place itself. 唐吉訶德 梅田, donki 道頓堀, ユニクロ ルクア, 一蘭 道頓堀, 藥妝 心斎橋 work.

Limits: areas go by id prefix. Every street shop from 心斎橋 to なんば carries all three area names, so 唐吉訶德 難波 also lists the 道頓堀 shop. Umeda words fit everything that is not 心斎橋, 道頓堀 or なんば.

## Umeda street shops

- Before: 268 shops with an OSM `level` tag outside every named building were drawn on the map and nothing more. A street shop with no `level` tag was dropped, which is most street-front shops.
- Now `tools/extract_buildings.py` keeps a named shop with no `level` tag that lies outside every named building: `level: 0`, `level_assumed: true`. 306 were added from an OSM dump of 2026-12-19; the other rows of `data/umeda-buildings.json` stay as read on its `source_date`.
- The page turns each street shop into a search row like a landmark (`world.streetMarks`, 573 rows): the route goes to the nearest station exit, and the row says 「路邊的店，樓層未標。」 or its floor, then the exit and the straight-line metres. The walk above ground is not drawn. Names writers use (`nick`) apply to these rows.

Limits: a shop upstairs in a small unnamed building, or one in an underground mall that OSM maps with no level, is also written as level 0; the row says the floor is not tagged. A shop with no level tag inside a named building is still left out: its floor is unknown.

## 2026-12-20: the card, the way, and a folded home panel

- A street shop tapped on the map now has the same route as its search row: its card offers 帶我去 and says which exit, which way (one of eight compass words, the straight line from the exit) and how many metres. Before, the card said there was no route.
- The last step of a route to a landmark or street shop names the way too, and says the dashed line on the map is a direction, not a path. The walk along the streets is still not drawn: Umeda has no street network in the data.
- The home panel has a handle (收起，地圖變大). Folded, it keeps the handle, an open shop card, the search box and, with a route, the summary and 開始走: 100 px instead of 374 px on a 375 x 812 screen. A focus on the search box opens it again. The state is not kept between visits.

## 2026-12-20: the way along the streets

- `data/umeda-walk.json` (made by `tools/extract_walk.py` from the OSM dump read 2026-12-19): 6,884 street and footway points above ground within 700 m of an Umeda exit, 8,005 edges, the largest joined piece only. Underground and indoor ways, trunk roads and motorways are left out; other roads are kept as their centre line.
- The page joins a landmark's or street shop's exit to it along these streets (`walkWay`, worked out when the place is first chosen) and draws that as the last stretch of the route. The last step says 「沿地圖上的路走約 N 公尺（直線 M 公尺）」. It is a picture and a length: no route passes through the streets, and first person does not show them.
- No way is shown, and the straight dashed line and its words stay, when the exit is more than 25 m or the place more than 40 m from a street, when nothing joins them, or when the way is more than 2.5 times the straight line (a sign that another exit or a crossing the data lacks is the real way). 579 of 672 places have a way.

Limits: OpenStreetMap does not say where a road can be crossed, so a way may cross a wide road where there is no crossing. The exit is still the nearest one in a straight line, not the one with the shortest walk. The search row still gives the straight-line metres.

## 2026-12-20: the streets on the map, decks at 2F, and an exit the streets join

- `data/umeda-walk.json` now gives each edge a floor and a stairs mark (`[node, node, floor, stairs]`; a ground edge with no stairs stays `[node, node]`): 6,947 points, 8,075 edges, of them 261 on a deck or footbridge at 2F, 71 at 3F and 327 steps. OpenStreetMap's `level` is the floor (0 is the ground); a footbridge with no level takes its `layer`, a guess. A road on a bridge stays on the ground floor.
- The flat map draws these streets under the corridors when it shows the ground floor or a floor above: the shown floor's in full, the others faint, steps dashed. On 2F the decks are the darker lines. B1 and B2 do not show them.
- A place keeps the exit nearest in a straight line when the streets join the two within 2.5 times the straight line. If not (the exit is not at a street, nothing joins them, or it is a long way round), the place takes the exit with the shortest way along the streets, up to 900 m, and its route ends at that exit. 72 places changed exit; 670 of 672 now have a way (before: 579). The two without one are inside 大阪駅 (時空の広場, 鉄道・大阪観光案内所).
- A place may lie 60 m from a street (before: 40 m). The search row and the card give the metres along the streets; the last step also says how many of them are on a deck at 2F.
- The way is found with a heap when the places are built: all 672 take about 0.1 s on a desktop, so the load check reads every place again.

Limits: crossings are still unknown. A deck's floor is a guess where OpenStreetMap has no level. First person does not show the streets. A route still cannot start from a street or pass along one: the streets join an exit to a place and nothing else.
