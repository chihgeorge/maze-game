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
