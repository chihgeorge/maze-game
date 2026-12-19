# Design: the remaining malls, and the shops Taiwanese travellers look for

Branch: claude/more-malls-2
Status: APPROVED by the owner on 2026-12-19 (「全部都做 如果資料不夠就再去找別的來源」, then 「同時也幫我加入台灣人熱門的店家」)

## Problem

After 心斎橋PARCO the map still had no official shop list for about 17 malls in 梅田, 心斎橋 and なんば, and the owner asked whether the shops Taiwanese travellers talk about can be found.

## What it does

Shop lists read from each mall's own site on 2026-12-19, or from the Internet Archive copy of it when the site did not answer from the build machine (its connection leaves from the United States):

| Mall | Floors | Rows | Read from |
|---|---|---|---|
| HEP FIVE | B2–9F | 159 | archive, 2026-05-17 to 2026-10-12 |
| 阪急三番街 北館・南館 | B2–2F | 238 | archive, 2026-08-03 to 2026-10-11 |
| NU茶屋町, NU茶屋町プラス | B1–9F, 1F–3F | 75 | archive (four floors are 2024 to 2025 copies) checked against the operator's live English guide |
| ハービスPLAZA, ハービスPLAZA ENT | B2–6F, B2–7F | 149 | archive, 2026-06-08 to 2026-08-12 |
| E-ma | B2–6F | 36 | live (no line of business on the page) |
| ブリーゼブリーゼ | B1–6F, 33F | 38 | live |
| ヒルトンプラザ イースト・ウエスト | B2–8F | 94 | live |
| グラングリーン大阪 北館・南館, うめきた公園 | B1–30F | 130 | live |
| エキマルシェ大阪, クロスト | 大阪駅 1F, B1 | 65 | live |
| 梅田ロフト | 阪神梅田本店 6F | 1 | archive, 2026-11-20 |
| 心斎橋BIG STEP | B2–7F | 36 | live |
| 大丸心斎橋店 南館 | B1–7F | 16 | live |
| 高島屋大阪店 (with なんばダイニングメゾン) | B1–9F | 1,105 | live; brands of the official brand search, many are counters inside a department |
| なんばマルイ | B1–8F | 83 | live |
| なんばCITY 本館・南館 | B2–2F | 216 | live |
| なんばパークス | 1F–9F | 221 | live |

- Rows include the toilets a guide itself calls accessible (多目的トイレ and the like). A toilet a guide does not call accessible is not a row.
- Every new zone is reached by a route. Where the official page says how the building is reached, the link quotes it (`verified: desk`): ブリーゼブリーゼ B1 from ガーデンアベニュー, 阪急三番街 from 阪急大阪梅田駅, 心斎橋BIG STEP from 心斎橋駅 exit 8, 高島屋大阪店 from NAMBAなんなん exit E2. Where the page only says 直結 or gives a walking time, the link is marked 推測 (`verified: guess`) and its name says the way is not drawn.
- なんば: `sb-exit-namba-e2` is a new exit zone. `tools/extract_corridor.py --street` joins it to the street at its OpenStreetMap entrance, as it does the 心斎橋 exits, so routes from 心斎橋 walk the streets to it. Namba zone ids start `sb-nb-`; their map link says なんば.
- Search: a station's own zone (`root`) now comes first, so 心斎橋 still lists the station before 24 mall floors. New aliases: 難波パークス, 難波CITY, イーマ, ビッグステップ and others.

## Shops Taiwanese travellers look for

- Method: 106 public pages by Taiwanese writers (blogs, travel media, YouTube descriptions; Instagram gave no readable page and Threads only search snippets) were read on 2026-12-19 and the Osaka shops they name were counted by a name dictionary. 181 shops are named on two or more pages. The pages are leads only; nothing on the map cites them.
- Before this change the map's search found 138 of the 181. The new mall lists add DHC, 利久, LOWECO by JAM, まるしげ and others. Three more are added from the brand's or operator's own page: 青木松風庵（月化粧） at 高島屋大阪店 B1, アントレマルシェ 大阪店 at 大阪駅 1F, TAMLO at HEP FIVE 7F. 滝見小路 finds 梅田スカイビル.
- Official Chinese names, each from the brand's own Chinese-language page (`zh_name_url`), for 18 more brands: 唐吉訶德, 蟹道乐, 友都八喜, 愛電王, 任天堂, 三麗鷗, 角落小夥伴, 安利美特, 鬼塚虎, 餃子的王將, 台隆手創館, 大創, 北面／北臉, 叙叙苑, 藏壽司, 丸亀製麵, 摩斯漢堡, 麥當勞.
- Not added: 44 of the 102 brands checked have no official Chinese page and 17 keep their Japanese or Latin name there, so the names writers use for them (老爺爺起司蛋糕, 金龍拉麵, 達摩串炸, 國民藥妝 and others) still find nothing. Brands whose keyword entry would take more places than the 30 rows a search shows (スターバックス, ファミリーマート, ローソン, マツモトキヨシ, ユニクロ, スギ薬局) keep the Chinese keywords they had.
- Not on the map: 11 shops with no official page that could be read (板前焼肉一斗, 焼肉力丸, 花くじら and others), and street shops in なんば and 道頓堀 that OpenStreetMap does not name (自由軒, 北極のアイスキャンデー, 重亭, 福八, NEXT シカク). なんばウォーク and 新梅田食道街 have no zones.

## Names writers use (added 2026-12-19, branch claude/writer-names)

The owner decided on 2026-12-19 (「好」 to 「要不要放寬規則讓它們搜得到？」) that names Taiwanese writers use may be stored without an official source. `data/umeda-shop-info.json` holds them as `nick` on 36 entries, with `nick_match` (the name starts whose shops get them) and `nick_seen`. The page finds them like keywords, on every branch whose name starts with a `nick_match` name; a row found this way says 關鍵字. They are not shown as 中文名, and the writers' pages are not cited. Examples: 老爺爺起司蛋糕, 金龍拉麵, 達摩串炸, 國民藥妝, 大國藥妝, 一蘭拉麵, 唐吉軻德. A load-time check requires each entry's first `nick` to find a row.

## What it does not do

- LINKS UMEDA: only 15 rows could be read (the shop list loads by script and is not in the archive). Left out.
- EST: the official floor map has no floor numbers. Left out.
- 心斎橋OPA closed on 2026-01-12. 大丸梅田店 4F and 5F are closed for rebuilding (floor guide, 2026-12-19). エキマルシェ大阪ウメスト (8 shops) has no floor on the official page.
- Archive rows are 2 to 7 months old; a shop that changed since is wrong on the map.
- 大丸心斎橋店 南館: no official page says it is joined to 本館; the link is a guess at street level.
- No position inside a floor, no opening hours, no lift or escalator stops for the new malls.

## Data

- `data/umeda-zones.json`: 143 new zones, about 2,660 shop rows, 98 connectors, one source entry per mall.
- `data/dotonbori-streets.json`: なんば 出口E2 moves from `exits` to `joins`. Built from the OpenStreetMap dump of 2026-12-17.
- `tools/extract_corridor.py`: なんば added to the stations whose exit zones join the street.
- `data/umeda-shop-info.json`: `zh_name` on 18 brands.
- `index.html`: aliases, the なんば map link, root zones first in search, one load-time check.
- The downloaded pages and the one-off build scripts stay in the session scratchpad (local only, not committed).
