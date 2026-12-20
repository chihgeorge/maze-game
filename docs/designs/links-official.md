# Building links from official floor maps (2026-12-19)

Fifteen links added with the malls of more-malls-2.md were guesses: the pages read then only said 直結 or gave a walking time. The official floor-map images and PDFs were read again, by eye where the page has no text.

## Changed

- Now `desk` (9): ggo-park-south, ggo-park-north, ema-diamor (joins E-ma B2, not B1: 「ディアモール直結」 is on the B2F map only), herbis-nishi-umeda (地下エントランス広場), herbis-wings (ガーデンアベニュー), hilton-west-nishi-umeda (連絡通路), sanbangai-wings (連絡通路, page text), sb-nb-city-wings (1F連絡通路 蔵前通り), sb-nb-parks-city (なんばカーニバルモール).
- Still `guess`, moved: ggo-jr now ends on 南館 2F (「JR大阪駅 接続ブリッジ」); the JR side is not written.
- New `desk` (4): 阪急三番街 1F between the wings, なんばCITY B1 between the wings, なんばCITY 南館 2F to なんばパークス 2F, 西梅田駅 to ヒルトンプラザ イースト B1.
- New `guess` (1): グラングリーン大阪 北館 2F to グランフロント大阪 北館 by 「グランフロント大阪 北接続ブリッジ」; the floor on the other side is not written.

Zones routed by sourced links only: 62 before, 74 after (`node tools/zone_reach.js`).

## Still guesses, nothing more found

nu-station (the gate is on 2F; the walk is on the ground), nu-plus-walk, sb-daimaru-south-walk (no link is drawn), sb-nb-marui-walk, sb-nb-city-takashimaya (the buildings are drawn side by side on B1F, 1F and 2F; no doorway is marked).

## Limits

- Most facts were read by eye from images; each claim says so.
- Both operators name 西梅田駅 北改札口; the map has one zone for the station, so the links start there.
- No page says whether a join has a lift: `step_free` stays unknown.
- Herbis pages are Internet Archive copies (2025-07 to 2026-08): herbis.jp does not answer this connection.
- Found and not added: ひらめきの道 (floors not written), ハービスPLAZA to ブリーゼブリーゼ and to ザ・リッツ・カールトン, ヒルトンプラザ ウエスト B2, なんばCITY 本館 2F to the station gates and to なんばパークス 2F, 本館 B2 to NAMBAなんなん.
