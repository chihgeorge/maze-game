# Street-front shops from official addresses (2026-12-19)

Thirteen shops Taiwanese writers often name stand on the streets of 心斎橋, 道頓堀 and なんば and were not in the OpenStreetMap shop data of the street map: 自由軒 難波本店, たこ焼道楽 わなか (千日前本店, 道頓堀店, アメリカ村店), 北極のアイスキャンデー 難波本店, 福八のたい焼き 心斎橋店, 欧風料理 重亭, 青木松風庵 月化粧 なんば店, なにわ名物 いちびり庵 道頓堀店, 古着屋JAM (心斎橋店, アメリカ村店), Elulu by JAM 心斎橋店, ドラッグストア コスモス 道頓堀店.

## How a row is made

- Name and address: the shop's own page (`source`, read on `seen`).
- Position: an OpenStreetMap building or node of that shop where one exists, else 国土地理院 address search of the official address, matched down to 番 and 号 (`position` says which). 出典：国土地理院. Google Maps was not used.
- The row joins the nearest street node, as the OpenStreetMap shops do. A position from an address is the building lot, not the shop door.
- The rows live in `data/dotonbori-streets.json` and carry `address`. `tools/extract_corridor.py --street` does not know them: after a rerun, add them again. A load-time check fails if they are gone.

## Left out

- Umeda and the edge of なんば have no street map: 一風堂 (梅田店, 梅田店 はなれ, なんば店), ねぎ焼やまもと 梅田エスト店, 古着屋JAM 梅田茶屋町店, 無人古着屋 STOPY なんば店, 三豊麺 なんば日本橋店, スーパー玉出 周防町.
- LOWECO by JAM 心斎橋店: 41 m from the nearest drawn street (limit 40 m).
- リトル大阪 道頓堀店: its page gives no address.
- 月化粧 inside 南海なんば駅 and 近鉄難波駅 (4 shops): the address is the whole station.
- なんばウォーク and 新梅田食道街: the official pages give exits and walking times but no floor or passage that the map can join; not added.

## Names

`nick` entries (see more-malls-2.md) were added for these shops and for four already on the map under another spelling: OSドラッグ, NEXT シカク, コナモンミュージアム, わなか.
