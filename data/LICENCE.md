# Licences for the data files

| File | Licence | Credit |
|---|---|---|
| `umeda-underground.json` | ODbL 1.0 | © OpenStreetMap contributors |
| `umeda-zone-anchors.json` | ODbL 1.0 | © OpenStreetMap contributors (it points at OpenStreetMap nodes) |
| `umeda-buildings.json` | ODbL 1.0 | © OpenStreetMap contributors. Shops with a `url` field are not from OpenStreetMap: only facts (name, the guide's heading, floor) were taken from that store's official floor guide, named in the entry's `url` with the date read in `seen`. |
| `umeda-outlines.json` | ODbL 1.0 | © OpenStreetMap contributors |
| `umeda-shop-info.json` | ODbL 1.0 | © OpenStreetMap contributors (it points at OpenStreetMap nodes). Keywords and opening hours are facts only, taken from each shop's or mall's official page, named in `kw_url` or `url` with the date read in `kw_seen` or `seen`. |
| `umeda-landmarks.json` | ODbL 1.0 | © OpenStreetMap contributors. Hotels, sights, terminals and malls above ground with the nearest station exit, made by `tools/extract_landmarks.py`. |
| `dotonbori-streets.json` | ODbL 1.0 | © OpenStreetMap contributors. The street-level network from 心斎橋 to 道頓堀 and なんば, its shops, station exits and the joins to the Shinsaibashi exit zones, made by `tools/extract_corridor.py --street`. |
| `umeda-walk.json` | ODbL 1.0 | © OpenStreetMap contributors. Streets and footways above ground within 700 m of an Umeda station exit, as a walking graph, made by `tools/extract_walk.py`. |
| `umeda-zones.json` | CC BY 4.0 | maze-game contributors. Based on 大阪市 梅田地区バリアフリーマップ (CC BY 4.0), changed. Other sources are listed in the file's `sources` field, and each mall shop-guide entry in a zone's `shops` list names its own guide page in `source`; only facts were taken from them. Shinsaibashi entries (ids starting `sb-`) record facts only from official pages of クリスタ長堀, Osaka Metro, 大丸心斎橋店 and OSAKA-INFO (大阪観光局), each named in the `sources` field; one exit name (南11) is from OpenStreetMap (© OpenStreetMap contributors, ODbL 1.0). |

`CHAR_FORM_PAIRS` in `index.html` (which characters search treats as one form) is derived from the OpenCC character tables (https://github.com/BYVoid/OpenCC), Apache License 2.0 (https://www.apache.org/licenses/LICENSE-2.0); the source files and their licence are in `tools/opencc/`.

- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

The code has a different licence: see `LICENSE` in the repo root.
