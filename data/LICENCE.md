# Licences for the data files

| File | Licence | Credit |
|---|---|---|
| `umeda-underground.json` | ODbL 1.0 | © OpenStreetMap contributors |
| `umeda-zone-anchors.json` | ODbL 1.0 | © OpenStreetMap contributors (it points at OpenStreetMap nodes). The points in `shop_points` are facts read from ディアモール大阪's official floor map (https://www.diamor.jp/about/floor-map/): only the centre of each shop's shape, fitted to OpenStreetMap; the map itself is not copied. `shop_point_maps` names the map and the date read. |
| `umeda-buildings.json` | ODbL 1.0 | © OpenStreetMap contributors. Shops with a `url` field are not from OpenStreetMap: only facts (name, the guide's heading, floor) were taken from that store's official floor guide, named in the entry's `url` with the date read in `seen`. |
| `umeda-outlines.json` | ODbL 1.0 | © OpenStreetMap contributors |
| `umeda-shop-info.json` | ODbL 1.0 | © OpenStreetMap contributors (it points at OpenStreetMap nodes). Keywords and opening hours are facts only, taken from each shop's or mall's official page, named in `kw_url` or `url` with the date read in `kw_seen` or `seen`. |
| `umeda-zones.json` | CC BY 4.0 | maze-game contributors. Based on 大阪市 梅田地区バリアフリーマップ (CC BY 4.0), changed. Other sources are listed in the file's `sources` field, and each mall shop-guide entry in a zone's `shops` list names its own guide page in `source`; only facts were taken from them. |

`CHAR_FORM_PAIRS` in `index.html` (which characters search treats as one form) is derived from the OpenCC character tables (https://github.com/BYVoid/OpenCC), Apache License 2.0 (https://www.apache.org/licenses/LICENSE-2.0); the source files and their licence are in `tools/opencc/`.

- ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

The code has a different licence: see `LICENSE` in the repo root.
