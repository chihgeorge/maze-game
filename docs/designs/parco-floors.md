# Design: 心斎橋PARCO floors from the archived floor guide

Branch: claude/parco-floors
Status: APPROVED by the owner on 2026-12-19 (「用存檔做」, after the choice between the archive, waiting for a network in Japan, and leaving it out)

## Problem

心斎橋PARCO had two floors on the map (1F and 8F) and only the 16 shops the 大丸心斎橋店 guide lists there. Its own site (shinsaibashi.parco.jp) showed a maintenance page from the build machine from 2026-12-17 to 2026-12-19; the machine's connection leaves from the United States, and every PARCO store site gave the same page, so the page may be what the site shows outside Japan. That was not confirmed.

## What it does

- The Internet Archive (web.archive.org) holds the official floor guide, one page per floor (`/floor/detail/?f=b2f` … `14f`), saved between 2026-05-11 and 2026-08-12. The map now has all 16 floors, B2 to 14F, and 125 more shops with their line of business.
- Each row's `source` is the shop's own page on the official site; its `source_date` is the day the archive saved the floor page it was read from.
- A floor row was kept only if the shop is also in the official shop list the archive saved on 2026-09-17. Three were not and are left out (サテライト, コリー モア！, エクスジェル シーティングラボ).
- 8F keeps the rows from the 大丸心斎橋店 guide of 2026-12-17: they name the same shops and are newer.
- The floors are joined by a chain of 館內上下 connectors from B2 to 14F (the old one went from 1F straight to 8F). The way in is unchanged: 心斎橋駅 南改札 → 地下鉄連絡口 → lift → 1F.
- 心斎橋パルコ in kana finds the building. New kind words: 電影院, 劇場.

## What it does not do

- The data is 4 to 7 months old. A shop that opened or closed after the snapshots is wrong on the map; nothing later than 2026-09-17 was checked. Read the live floor guide when the site answers again.
- 13 shops of the September list have no floor on any saved floor page and are left out.
- No position inside a floor, no opening hours, no toilet rows (the floor pages list none), no lift or escalator stops. The guide does not say on which floor the station joins, so B2 is reached from 1F, not from the station.

## Data

- `data/umeda-zones.json`: 14 new zones `sb-parco-b2` … `sb-parco-14f`, 125 shop rows, 15 connectors `sb-up-sb-parco-*`, source `parco-shinsaibashi-floor-archive`.
- `index.html`: the two kind words, the alias, and a load-time check (a B2 and a 13F shop are found, the kana name finds the building, routes from 心斎橋駅 reach B2 and 14F).
- The downloaded pages and the one-off build script stay in the session scratchpad (local only, not committed).
