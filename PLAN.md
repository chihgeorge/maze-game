## Implementation plan
# Plan: Umeda underground navigator, first-person view

Date: 2026-12-04. One developer, free and open source. Status: Approved by the owner on 2026-12-04.

This part is the folded plan (O61): every requirement is stated once, in its final form. The ids in parentheses point to the accepted lines in the review record below, which is history.

## Background

- Research note: `umeda-dungeon-research.md` (in this repo).
- Approved design doc (local only): `~/.gstack/projects/maze-game/`, file name `{user}-unknown-design-20261203-153026.md`. It set two products: Product 1 is open map data plus landmark navigation; Product 2 is a map-completion game on top of it.
- Design audit of the prototype (local only): `~/.gstack/projects/maze-game/designs/design-audit-20261203/design-audit-localhost.md`. Design score C+, 14 findings, 6 high.
- The design doc's Success Line reader test was lifted by the owner on 2026-12-04 (gate decision UC1). Everything in this plan is built.
- Art direction mock-ups (local only): `.gstack/tmp/art/`. The owner chose mock-up E, "走過就上色".

## What exists today

- `tools/extract_corridor.py`: reads an OpenStreetMap dump and writes the connected underground walking network.
- `data/umeda-underground.json` (256 KB, 28 KB gzipped), regenerated from the dump of 2026-12-03: 186 nodes, 203 edges (7,769 m), 376 shop entries of which 9 are toilets (6 of them within 40 m of a mapped path) and 367 are named shops, 98 exits. `checks.reachable_shops` is 79. The three route checks (`test_route_m`, `test_route_no_stairs_m`, `test_route_step_free_m`) are each 276. `checks.stairs_probe` is present. Derived from OpenStreetMap, ODbL.
- `index.html` (26 KB, no library): start and destination pickers, two step-free switches, a first-person corridor view on a 2D canvas with a hand-rolled perspective projection, a prompt bar, walk controls, a text list of steps. Ten shops have a hand-drawn picture of what they sell; the others use a category icon.
- Measured: 1.15 ms per frame on a desktop browser at phone size; page load 82 ms on localhost.

## Direction changes the owner made

On 2026-12-03:

1. The map is a first-person 3D view, "like VR", because following a camera is the easiest thing to understand. First-person is the main view.
2. The page must stay light: fast to open on a phone, low input delay.
3. Shop pictures must carry no trademark risk. They show what the shop sells. No logo and no brand colour is used.
4. Floors must be told apart (B1, B2, ground).

On 2026-12-04, at the final gate:

5. Art direction "走過就上色" (mock-up E): a quiet world of a few soft colours, shops as floating round signs, progress painted onto the paths the traveller has walked, rounded controls. (O116 to O119) (Painting walked paths: removed 2026-12-10 at the owner's request.)
6. A view from above is added as a second view behind a switch. This supersedes the earlier rejection of a tilted overview. First-person stays the main view and is the view on load. (O120) Since 2026-12-08 this holds for the walk view; the home screen and free walking open on the flat map.
7. All gate items: the Success Line gate is lifted (UC1); unconfirmed shops are grey with a "?" (UC2); taste decisions D1 to D9 are accepted as recommended. (The grey "?": removed 2026-12-10 at the owner's request, with the 在/不在 question.)

On 2026-12-08:

8. The walk and free walking get a link out to street-level pictures (看附近街景) and the player's own photo of the place (拍這裡), turned into a small pixel picture on the phone and kept on that phone only. Rule 3 is about pictures the project ships; a player's own picture kept on the player's own phone is outside it, and publishing such pictures is a separate, later decision. (O124 to O128) (Removed 2026-12-10 at the owner's request: both the link and the photo.)

On 2026-12-09:

9. The first-person view shows the scenery near the walker, the way a car's driving display shows the road around the car: the shop fronts and their name signs along the corridor, drawn from the shop data the page already has. Drawn, not photographed. No open, continuous imagery or 3D model of the Umeda underground was found on that day. Rule 3 holds: a front has the colour of the shop's kind and the shop's name as text, with no logo, no brand colour and no photo. Design: `docs/designs/scene-shopfronts.md`.

## Hard constraints (unchanged)

- Do not trace official floor maps. Do not copy mall shop lists, except as facts: since 2026-12-08 (owner's decision) a mall's or store's own official shop guide may be entered as the shop name, the guide's category word and its section or floor, with that guide page as the source; no logos, photos or descriptions. Do not take data from Google Maps.
- The game must not affect the shops, and not every shop needs game content.
- No real-world prizes.
- Navigation wins when it conflicts with the game.

## Not in scope

- A server, accounts, sharing confirmations between players, photo upload, monsters, bosses, daily commissions.
- Chinese names for shops.
- Textures and device-orientation look-around. (Changed 2026-12-09, owner's decision 9: the first-person view draws shop fronts and name signs as flat colours and text from the shop data. No picture is loaded or shipped, so image textures stay out of scope, and so does device-orientation look-around.)
- On-site verification (planned for the owner's next visit).
- A test framework in the page itself, and a split into separate script and style files. The page has neither. (Changed 2026-12-09: CI, `.github/workflows/checks.yml`, opens `index.html` in headless Chromium with `tools/page_check.mjs` only to read the page's own self-check (since 2026-12-11 also `keywordsLost()`, the keyword row check that is too slow for every phone load), and with `tools/sw_browser.test.mjs` only to check the offline copy across two deploys.)
- A web font.
- Deleting a record in the page. Answering again for the same shop replaces the record. (O21) (The records: removed 2026-12-10 at the owner's request.)
- The data fields `last_confirmed` and `confirmations`. They are reserved for shared records in Product 2 and are not read or written. (O21)
- The deferred items in `TODOS.md`.

## Known weak points

- OpenStreetMap has no corridors inside most malls: 243 of the 367 named shops are more than 40 m from a mapped path, and B2 has 2 mapped segments.
- 45 more shops are within 40 m of a mapped path but on another floor than the path's end. The way up or down is not mapped. (O46)
- Positions are OpenStreetMap points rounded to 1 m; a sign that would stand in the corridor is pushed to the wall, so left and right may be wrong. (Changed 2026-12-09: in first person a shop within 15 m of a corridor on its floor has a front on that corridor's wall, on the side of the centre line its point is on, and that side no longer changes when the camera turns. Left and right still come from the same rounded points, and a front's width and look are not the real shop's. A shop with no front is still pushed as before.)
- The start node "梅田駅 南改札付近" is an estimated position; ticket gates are not mapped.
- The match between exit names in the data and the signs on site is unverified. (O9)
- Nothing has been checked on site. (Changed 2026-12-11: 94 shops have search keywords and 119 have opening hours from their own or their mall's pages, with mall hours for the other guide shops; the credit line says the shop on the day decides, and the open-now badges stop after 2027-03-31. The list of doubtful hours and keywords is in PR #24.) (Changed 2026-12-14: 170 shops have search keywords and 164 have opening hours; what those passes left out is in `TODOS.md`.)
- Frame time and animation smoothness have not been measured on a real phone.
- `python3 -m http.server` does not gzip; the 28 KB figure needs a host that compresses.
- O116 to O123 are the owner's decisions and have not been through the design or eng review.

## Success criteria

1. A first-time visitor on a phone gets from opening the page to pressing "開始走" on a destination they chose, with the start left as it is, in at most 3 taps and without reading instructions. The time is recorded; the target is 30 seconds. The 30-second figure is an estimate. (O73, D7)
2. 5 test walks on site: the prompt at each turn matches what the walker sees. This and the exit-name check are verified at the owner's next visit. Finishing the build does not depend on them. (O28)
3. On the owner's phone, over the home network, the walk animation holds 30 frames per second or better in both views. The method, the fallbacks and the finish rule are under "Performance". (O28, O43, O58, O63, O105, O123)
4. The owner watches 5 arrivals at a reachable shop, on site or off. It passes when at least 1 ends with one of the two stored answers (「在」 or 「不在」); 「我不在現場」 does not count. This is a smoke test and the owner's manual step, not a build requirement. It does not show that travellers will confirm unprompted. (O27, O38, O59) (Removed 2026-12-10 at the owner's request, with the 在/不在 question.)

## Requirements

Names used below: piece B is the entry (one question instead of a form); piece A is the arrival panel, the records and the counter; piece C is walked paths and fog. (The arrival question, the records, the counter, walked paths and fog: removed 2026-12-10 at the owner's request.)

### 1. Build order

- B in the new art style, then A, then the small audit fixes, then C (walked paths and fog), then the view from above. (O121, D1, D2)
- The view from above gets its own short design and eng review just before it is built, when the renderer after B is known. (O122)

### 2. Repository and data

Git and committed files:

- `git init` comes before the first code change. (O11)
- `.gitignore` lists `.gstack/`, `.claude/`, `__pycache__/` and `osm.json`. (O11, O37)
- `data/corridor-umeda-higashiumeda.json` is removed; it is unused since the whole-network file. (O11)
- No committed file holds an absolute home path. The restore-point comment on line 1 of `PLAN.md` is removed, and the first commit is made only after that. (O11, O44, O57)
- Before the first commit a search of every file to be committed for the home directory path and for the machine's name finds nothing. (O111)
- Before the build starts, the folded plan has two checks: a search of this part for the dead values listed in O98 finds nothing; and one independent reviewer compares this part with O1 to the last accepted line and reports any requirement lost or changed. (O61, O98)

The OpenStreetMap dump:

- The dump is not stored in the repository. The dump of 2026-12-03 is kept as `osm.json` in the project folder, not committed. The extractor is run on that file for this change, not on a fresh download. The numbers in this plan hold with that dump. (O30, O37)
- To regenerate: the `curl` command and the run command in the docstring at the top of `tools/extract_corridor.py`. (O30)

The extractor (`tools/extract_corridor.py`):

- It exports every toilet with a negative level; a toilet with no name is named "トイレ". With the 2026-12-03 dump that is 9 toilets, 6 of them within 40 m of a mapped path. (O8, O32)
- Exported toilets also count as landmarks for the nodes near them, like any named place, so a prompt can read "左轉（トイレ）". (O115)
- It removes control characters and text-direction override characters from every name and cuts a name at 60 characters. (O110)
- It writes `checks.reachable_shops`, counted by the reachable rule below: 79 with the 2026-12-03 dump. (O96)
- It writes `checks.stairs_probe`: for the first stairs edge in its output, the shortest length between its two ends with no ban and with stairs banned. The script fails when the data has a stairs edge and the two results are equal. (O97)
- The three route checks `test_route_m`, `test_route_no_stairs_m` and `test_route_step_free_m` in the data file's `checks` must each be 276 after regenerating, or the script fails. (O8, O24)

Definitions used by every part:

- "Shop": an entry in the data's shop list whose kind is not `toilets`. (O32, O107)
- "Reachable shop": a shop with `off_path_m <= 40` whose `floor` equals the `height_order` of its `nearest_node`. With the 2026-12-03 dump that is 79 shops, all on B1. (O46, O96)
- "Far shop": a shop with `off_path_m` above 40. "Other-floor shop": a shop within 40 m whose floor differs from its `nearest_node`. An other-floor shop is treated like a far shop: no confirm answers and no fog. (O15, O46)
- T is the number of reachable shops, computed from the data at load and not written into the code. With the 2026-12-03 dump T is 79. (O6, O46, D3)
- Toilets are destinations only: no confirm answers, no fog, not counted in T, not in "店家圖鑑", not in the 找店 chip. (O16, O32)
- One function answers "is this a shop" and one answers "is this shop reachable". The state drawing, the counter, the total, the arrival panel, the 找店 chip and the row order all use them; none repeats the test. (O107) (The state drawing and the counter: removed 2026-12-10 at the owner's request.)

Licence and privacy:

- The page keeps showing the OpenStreetMap attribution it shows today, and the data file keeps its `licence` block. (O62) (Added 2026-12-08: when `data/umeda-zones.json` has `shops_attribution`, the credit line also shows that mall shop-guide credit.) (Added 2026-12-11: when `data/umeda-shop-info.json` has loaded, the credit line also shows its `attribution`: the hours and keywords come from the shops' and malls' official pages, and the shop on the day decides.)
- Records are stored on the device only. Nothing is sent over the network. (O7)

### 3. Page structure and state

- `index.html` stays one file. (O109)
- Page state that is not the walk lives in one object: layout, chosen chip, filter text, start, destination, panel state. The page is painted from state by functions at the top level. No decision reads a value back from the page. (O109)
- One `setLayout()` switches between the two layouts. (O109)
- The chosen destination and the chosen start are held in state as the place object. The field's text is display only; editing the text clears the choice until a row is chosen again. (O99)
- Every name from the data file is put into the page as text, never as markup. The page has no `innerHTML`; the one existing use (the "no route" box) is rebuilt with `textContent`. (O65, O110)
- `nextMove` returns the action and the landmark as separate fields. The prompt text and the announced string are both built from that one result. (O68)
- New logic is written as functions that take data and return values, with no page access. (O108)
- The data file is fetched with `cache: 'no-cache'`, so a regenerated file is not hidden by an old cached copy. (O104)

### 4. Art direction "走過就上色"

Removed 2026-12-10 at the owner's request: the walked floor colour, the flowers, and the grey and petal shop looks. Corridors and shop tokens are drawn plain.

- Colours are CSS variables on `:root`. (O88)
- Values: page `#fffdf7`; text `#33402c`; small text `#5f6857`; walls not yet walked `#f8f6ef` and `#f1eee6`; floor not yet walked `#efece3`; walked floor `#bfe6a6`; exit sign `#ffd23f` with dark text; main button and chosen chip `#2e7d32` with white text (the lighter green of the mock-up fails the contrast rule under white text). (O116)
- The error box (`#ffe1dc` today) and the three floor-badge colours get no new value in O116 and stay as they are today. (O88)
- All text has a contrast of at least 4.5 to 1. (O88, O116)
- The focus ring is 3 px solid in the text colour with a 2 px offset. (O88)
- The font stack starts with `ui-rounded` and ends with `system-ui`. No web font is used: a Chinese and Japanese web font would break the owner's rule of a light page. (O88, O116)
- Controls are rounded: fields and buttons have a 24 px radius. (O116)
- Signs are round tokens on a thin stem, facing the camera: a white disc with a ring in the colour of the shop's kind, a flat icon of what the shop sells, and the name on a white label under it. (O117) (Changed 2026-12-09: in first person, the token of a shop with a front has no stem. It hangs before the front, 1.5 m across with its middle 2.2 m over the floor; on a stem it is 2.4 m across. The name is on a white board over the token. See "Shop fronts in the first-person view".)
- Icons are flat and drawn with canvas shapes. The 10 hand-drawn shops keep their own subject as a flat icon. No logo and no brand colour is used. (O117) (Added 2026-12-08: the flat map draws the same tokens, 22 px across, where it drew a dot. No new icon was drawn. See "Shops a visitor can recognise".)
- The route arrows are drawn on top of the floor and are always visible. (O118)

**Shop fronts in the first-person view (2026-12-09).** Owner's decision 9. The design note `docs/designs/scene-shopfronts.md` has the measurements, the limits and the open questions. The lane's choices in it have since been through `/review`, `/qa` and the ship review; the lines below hold what those changed, and `TODOS.md` what they left open.

- A shop of `data/umeda-underground.json` whose point is within 15 m of a flat corridor on its floor gets a front on that corridor's wall, on the side of the centre line its point is on: a pale panel under a band, both in the colour of the shop's kind, 4 m wide at most. Two fronts on one wall meet half-way and never overlap. A front left with less than 1.5 m of wall, the width of its sign, is no front: that shop keeps its token on a stem at its own point, so no two signs hang at one spot (review, 2026-12-09). A nearer wall hides a front; a front shows only on the face of the wall that looks into the corridor.
- Measured on 2026-12-09: 102 of the 414 entries get a front (100 shops and 2 toilets), all on B1. 2 more are within 15 m but have no room for a sign beside their neighbours. 116 are 15 m to 40 m from a B1 corridor, 75 are farther, and 119 are on B2, where the data has no corridor long enough for a wall. The 256 mall guide shops and the 993 building-floor entries have no point, so they cannot get one. The 268 street shops are not drawn in first person, as before.
- A front and the edge of its name board take the colour of the kind (`KIND`), never the colour that `OWN_ICON` keeps for one named chain. A front keeps its colour in every state; the token before it still shows the fog (section 14). (The fog: removed 2026-12-10 at the owner's request; the token is drawn plain.)
- A name sign is the Japanese name as the data has it, dark on a white board, 12 to 18 px, with the romaji reading under a name written only in kana. It has text only within 30 m of the walker; the destination's sign always has text. A name wider than 24 units is cut with … (a kanji or kana counts 2). (The romaji reading: removed 2026-12-10 at the owner's request.)
- Signs get room in this order: the destination, then the nearest. A sign whose board would cover one already placed, sit under a nearer shop's icon, or cover an exit sign has no text until the walker is nearer; the destination's board gives way to no exit sign. The destination's board is painted after every sign and is not faded with distance, so no nearer sign covers it (QA, 2026-12-09: 2 to 3 signs were painted over it at 20 to 45 m). A board opens away from the middle of the view, so two shops that face each other both keep their text, and it stays inside the view.
- The flat map and the view from above are unchanged. No data file, picture, dependency or setting was added. The credit line says the fronts are a sketch (店面是示意圖).
- Draw time in headless Chromium at 375 by 812, 2 device pixels per CSS pixel, at the spot with the most shops ahead, with a one-pixel read-back after each draw: full-screen first person 1.6 ms before and 1.7 ms after (95th percentile at most 1.8 and 2.1); with the processor slowed 4 times, 6.6 to 6.8 ms before and 6.9 to 7.3 ms after (95th percentile at most 8.1 and 8.5). The budget is 33 ms. The reading on the owner's phone is still the owner's step (section 19).

### 5. Plan layout

Shown from load until "開始走" is pressed. From top to bottom: (O70)

1. The title.
2. The view at 38dvh (minimum 220 px) with the prompt bar over it. The view-switch button is at a corner of the view. (O70, O120)
3. The label "你想去哪？" and the destination field.
4. The chips.
5. The result rows.
6. The start line "從哪裡出發？".
7. The two switches.
8. One caveat line.
9. The summary line.
10. "開始走" at full width and 48 px high.
11. The step list.
12. The credit line.

(Changed 2026-12-08: the title is kept for screen readers only, the view fills the screen, and items 3 to 12 sit in a panel over its lower part, under a first line "你在 <start>" with 定位我; "自由逛" follows "開始走", and the credit line is the panel's last line. See "Map-first home".)

On load: the start is "梅田駅 南改札付近", marked as a guess; there is no destination and no route. The home screen is a full-screen flat map round the start, about 350 m across, with "你想去哪？" in a panel over its lower part. (O12, O36, D6; changed 2026-12-08, see "Map-first home" below. O114's default destination is gone.)

**Map-first home (2026-12-08).** The owner chose a map-first home screen for first-time users (option A), over a smaller fix that kept the old layout.

- The map shows a green dot at the start with "你在這裡？（估計）" while the start is the guessed one, and "你在這裡" once it is set. The panel's first line says "你在 <start>" with a 定位我 button. The map's own 定位我 button and the 指南針 button, which free walking shows on its map, are not shown on the home screen: 定位我 is in the panel, and the start is a dot, so a compass heading would draw nothing. (Added 2026-12-14: a start that is a shop known only by its building floor reads "你在這裡？（大概）", because its dot is the floor's point, not the shop's. With no start the first line reads "你在哪？打你看到的店名，或點地圖上你的位置", and the guessed start's line ends "（猜的，打店名或點地圖可改）". See section 9.)
- A tap on a corridor line of the shown floor sets the start there (named 地圖上的綠點). 定位我 does the same with the nearest corridor within the reading. A tap off every corridor leaves the start and says why. A tap on the prompt bar (the line at the top of the map) is not a tap on the map under it: it changes nothing and says nothing. In free walking the map still takes a tap on that line, so a tap anywhere on the map stops a walker on the move. (Changed 2026-12-11: while the map draws shops, under 160 m across, a tap on a shop icon opens the shop card and leaves the start where it is; a tap on a corridor line away from the shops still sets the start, and closes an open card. Design: `docs/designs/shop-card.md`.) (Added 2026-12-14: on the home map, the card of a shop that is a start (section 9) also has 「我在這裡」 after 帶我去. It sets the start at that shop and closes the card; a shop that routes from its building floor keeps the tapped point for the dot. The card in free walking does not have it. Design: `docs/designs/where-am-i.md`.)
- Once a destination is picked, the map fits the whole route, 80 px clear of the buttons (on a short map, such as a phone held sideways, a quarter of the map's short side when that is less): thick orange along corridors, thin dashed orange across a zone link (only its two ends are known), and a red pin with "目的地" (and its floor when that is another floor). While the map still shows that fit, the route is fitted again when the panel changes height (text that arrives late, for example); a map the player has moved or zoomed is left as it is. (Changed 2026-12-11: not while the shop card is open; the player is looking at the shop.)
- The map is always north up, marked "北 ↑". 第一人稱 switches the home screen to the first-person view.
- The step list scrolls in the panel. 開始走 still opens the walk view.

**Shops a visitor can recognise (2026-12-08).** The owner asked how a visitor who does not read Japanese can recognise places, and chose: the kind's icon and a Chinese word for the kind on the map, and a romaji reading for a shop name written only in kana. (The romaji reading: removed 2026-12-10 at the owner's request. The icons and the Chinese kind word stay.)

Measured in `data/` on 2026-12-08: 1,675 shop entries; 404 names are Latin letters only, 501 are kana only, 770 have kanji. 682 entries have a point on the flat map (414 underground, 268 on the street); the 993 building-floor entries are in lists only.

- The flat map (home and free walking) draws a shop as the token of what it sells, 22 px across, from 160 m across (was a 4 px dot from 150 m). 160 m is two presses of ＋ from the home map (350, 233, 156); at 150 m the second press showed no shop.
- Where shops crowd, a shop whose icon would cover an icon already drawn stays a dot. In the densest B1 view at 375 px, 21 of the 35 shops in sight at 156 m get the icon. (Added 2026-12-08, owner ruling on review rv4: a shop whose icon would sit under a station, building or exit name or a tag on the map also stays a dot; those names are placed before the shops and written after them. The counts in this bullet and the next were measured before this rule.)
- From 110 m across (the third press, 104 m) an icon also carries the Chinese word for its kind from `KIND_ZH`, under the icon, when no other label is in the way. The Japanese name stays above the icon and gets room first: it is what the sign says, and the icon already shows the kind. A word or a shop name is not drawn over an icon (tried: names drawn over icons hid the icons in a crowded alley). (Added 2026-12-08, reviews rv4 and rv5: the route is painted over the shop icons, and a shop name or kind word is not drawn over the route of the shown floor, across the route's full width.) In the densest B1 view the map now names 6 or 7 shops where it named 11 to 16 before; one more press of ＋ names 10.
- The picked destination keeps its icon and its kind word at any zoom: on the home map the icon is the head of the red pin and the word sits under the pin's point, or over the 目的地 tag when the start's tag is in the way; in free walking the tapped shop keeps its icon, its ring and its word when the map is too wide to draw the other shops. (Changed 2026-12-11: this is now the shop on the shop card, tapped on either map, on its own floor; on the home map a card on the destination itself leaves it to the pin.)
- Every entry has an icon: 1,480 have their kind's own icon or one of the 10 hand-drawn subjects, and the other 195 keep the general shop bag. 1,671 have a kind word; the 4 of kind `yes` or `vacant` have none.
- A name written only in kana (Latin letters, digits, ー, ・ and spaces may be mixed in) gets a reading in Latin letters, worked out in the page by `romaji()`: 500 of the 1,675 entries, 270 different names. (The count of 501 kana-only names includes 「S・Fle'」, which has no kana.) Names with kanji get none: there is no source for their readings yet (TODOS). Names in Latin letters need none. (Removed 2026-12-10 at the owner's request: shop names show no reading.)
- The variant is Modified Hepburn with macrons, because the macron keeps ビル and ビール apart and one letter stands for one sound: ー is a macron, hiragana おう and おお are ō, ん is n (n' before a vowel or y), っ doubles the next consonant (tch before ch). A doubled う is written uu: the one case in the data, はなまるうどん, is two words. Hiragana, katakana and Latin runs are split by a space (ニューすしセンター is "nyū sushi sentā"). Known limit: は and へ are always ha and he. (Removed 2026-12-10 at the owner's request: shop names show no reading.)
- The reading is small text under the Japanese name, which stays first and unchanged, because the visitor matches the name against the sign. It shows in the destination and start rows, on the top line ("到 {name}"), on the walk's destination line, in the arrival heading and in the shop rows of free walking. It is not drawn on the map. It is a reading, not an English name; the credit line says so. No name is translated. (Added 2026-12-08, review rv4: the reading is CSS alt text "", so a screen reader reads the Japanese name alone.) (Removed 2026-12-10 at the owner's request: shop names show no reading.)
- Render time, 375 by 812 at 2 device pixels per CSS pixel on the desktop, densest B1 and street views at 156, 104 and 69 m across: the page's own drawing calls take 0.1 to 0.3 ms before and after. With the pixels read back after each draw, which forces the picture to be made at once: 0.6 to 1.0 ms before, 3.6 to 5.3 ms after (95th percentile 6.3 ms); with the processor slowed 4 times, 3.2 to 4.3 ms before and 13.1 to 17.0 ms after (95th percentile 19.4 ms). The budget is 33 ms. The cost is one picture per icon, as in the first-person view. The reading on the owner's phone is still the owner's step (section 19).
- No logo, brand colour, outside image, font or icon set was added, and no data file or network request.

Check: at 375 by 553 CSS px the view, the field and the chips are inside the viewport. (O70)

### 6. Walk layout

Shown from "開始走" until the layout is ended by a change (section 11). From top to bottom: (O70)

1. The title.
2. The view at 56dvh (minimum 280 px) with the prompt bar over it. The view-switch button is at a corner of the view. (O70, O120)
3. One line "→ {destination label}" with a "改" button.
4. "上一段", the play button and "下一段", each 48 px high.
5. The look buttons.
6. The slider.
6a. Added 2026-12-08, under "從這裡自由逛": 看附近街景, 拍這裡 and one line about manners; a stored picture of the place is drawn over the top left corner of the view. (O124 to O127) (Removed 2026-12-10 at the owner's request.)
7. The arrival panel when it is open. It is a block under the slider, not a layer over the view. (O79)
8. The step list.
9. The counter "店家圖鑑 n / T", only when n is 1 or more. (O82) (Removed 2026-12-10 at the owner's request.)
10. The records disclosure, above the credit line. (O83) (Removed 2026-12-10 at the owner's request.)
11. The credit line.

Check: at 375 by 553 CSS px the view, the prompt bar and the three walk buttons are inside the viewport. (O70)

Both layouts:

- The layouts are designed for a phone held upright, 320 to 430 CSS px wide. On a rotated phone nothing is cut off and every control can be reached by scrolling. Check: at 667 by 375 every control can be scrolled into view. (O91)
- The view height is set in `dvh` with a `vh` fallback. (O12, O26)
- Every button, switch and chip measures at least 44 by 44 CSS px. (O12, O26)

### 7. Prompt bar and announcements

- While the data loads the prompt bar reads "載入地圖中…". (O72)
- Plan layout: the floor badge and "你想去哪？在下面選" while no destination is picked (no route is set on load since 2026-12-08); otherwise the floor badge and "到 {destination name}". No turn instruction. (O72, D6) With no start: "先選出發地" and no floor badge. (Added 2026-12-08: a destination name written only in kana has its romaji reading in small text under it.) (The romaji reading: removed 2026-12-10 at the owner's request.)
- Walk layout: the floor badge and the turn instruction as today. (O72)
- The floor badge is the existing `.floor` element with its colour per floor (B1, B2, 地面). It is shown in both layouts. No floor is written as a text prefix. (O72) (Added 2026-12-16: a floor label with no level number, such as the Shinsaibashi zones' WEST TOWN or 北改札外, reads 樓層未確認, not 地面, on the badge and in the result rows. A zone with no floor label still counts as 地面.)
- `#hud` has no `aria-live`. A visually hidden live region holds the announced string. (O42)
- The announced string is the action plus the landmark, with no distance, no "現在" and no floor prefix, for example "左轉（出口6-71）", "下樓梯到 B2", "到達". It is rewritten only when it differs from the last announced string. (O12, O26, O52)
- "已記下。", "已複製" and the no-match sentence are also written to the hidden live region. (O93) ("已記下。" and "已複製": removed 2026-12-10 at the owner's request, with the answers and the copy button.)

### 8. Destination picker

The field:

- The placeholder is "店名（照招牌上的字）". (O77) (Changed 2026-12-07: the placeholder is "店名或類別（例：藥妝、廁所）".)
- With no chip chosen the filter searches shops, toilets, exits and the two stations. With a chip chosen it narrows the list that chip shows. (O22, O32, O49) (Changed 2026-12-07: the text also matches a Chinese word for the OpenStreetMap shop kind, from `KIND_ZH` in `index.html`, for example 便利商店 or 廁所; it is a word for the kind, not a Chinese name for the shop. Text that equals a chip label, for example 藥妝, also lists what that chip lists.) (Changed 2026-12-08: the text also matches another name visitors use for a building or station, from `ALIASES` in `index.html`: 大丸 finds the floors of サウスゲートビルディング, and LUCUA those of ノースゲートビルディング. 7 buildings and stations have such names; the sources are in the comment above that table. Another name finds the building's floors, not the shops inside it. Another name matches with or without its spaces: ルクアイーレ finds ルクア イーレ. The start filter matches these names too.) (Added 2026-12-08: the filter also finds the shops of a mall's own shop guide, the `shops` list of a zone in `data/umeda-zones.json`; today the 86 shops of ディアモール大阪 on `diamor-b1`. They are found by name or kind word like any shop, have no map point, route to their zone, and their row note adds the guide's mall section (商場分區). A guide shop that OpenStreetMap already has in the same zone on the same floor, with the same name ignoring case and spaces, shows once, as the OpenStreetMap row; one OpenStreetMap shop stands for one guide shop.) (Changed 2026-12-09: also the 170 shops of ホワイティうめだ on `whity-b1`, 256 guide shops in all.) (Added 2026-12-09: the filter also finds the 162 shops of the 阪神梅田本店 B1 food floor, taken from the store's official floor guide. They are the entries with a `url` field on 大阪梅田ツインタワーズ・サウス B1 in `data/umeda-buildings.json`; each also has the guide's heading in `category` and the date the guide was read in `seen`. They are found by name or kind word like any shop, have no map point and route to that floor's zone, `twin-south-b1`. Two of their kind words are not OpenStreetMap kinds: 生鮮 (`fresh_food`) and 名店食品 (`fine_food`) are in `KIND_ZH` for two of the guide's headings.) (Added 2026-12-09: also the 142 shops of the 阪急うめだ本店 B1 food floor, from that store's official floor guide: the entries with `url` on 大阪梅田ツインタワーズ・ノース B1, 304 floor-guide shops in all. `data/umeda-zones.json` has no zone for that floor; they route to the floor the page makes from the building data, `bld:大阪梅田ツインタワーズ・ノース:-1`, which a route enters by the corridor nodes inside the building's outline, as it does `twin-south-b1`. Their kinds are `confectionery`, `pastry`, `deli` and `bakery`, one per guide heading. Left out: たねや茶屋, which OpenStreetMap has on that floor, and the guide's そのほか list of counters and event spaces. B2 is not entered.) (Added 2026-12-11: the text also matches the Traditional Chinese and Japanese keywords of 94 shops from `data/umeda-shop-info.json`, for example 肉包 finds 551蓬莱. Every place of such a shop gets its keywords, and an OpenStreetMap shop that stands in for a guide shop takes that guide shop's. For keywords, Latin accents and spaces do not count, so pokemon finds Pokémon Center; kana marks do. Design: `docs/designs/keywords-hours.md`.) (Changed 2026-12-14: keywords of 170 shops.) (Added 2026-12-14: the filter, and the start filter, also find 98 landmarks above ground from `data/umeda-landmarks.json`, made by `tools/extract_landmarks.py` from the OpenStreetMap dump: 44 hotels, sights, theatres, cinemas, parks, 3 bus terminals, malls, and the post office, police, hospitals and tourist information. Each is found by its Japanese name, its OpenStreetMap Chinese and English names, a few other names in the tool's `EXTRA` (お初天神 for 露 天神社), and its Chinese kind word (飯店, 景點, 巴士站…). A route goes to the station exit nearest to it in a straight line; the row note names that exit and the distance, and the walk above ground is not drawn: the map shows the landmark's own spot after the route's end. As a start, it starts at that exit, like an exit.) (Changed 2026-12-15: 9 buildings and stations have other names in `ALIASES`: リンクス梅田 and LINKS UMEDA find ヨドバシ梅田タワー, and バルチカ03 finds イノゲート大阪. The landmark HEP NAVIO also takes 阪急メンズ大阪 from `EXTRA`. These came from a check of 200 popular places against the search; the check, its sources and the places still not found are in `docs/popular-places-check.md`.) (Added 2026-12-16: the filter, and the start filter, also find the Shinsaibashi area: the zones with ids starting `sb-` in `data/umeda-zones.json` (クリスタ長堀, 心斎橋駅, 四ツ橋駅, 長堀橋駅, 大丸心斎橋店 本館, 心斎橋PARCO and their street exits) and the 85 shops of the クリスタ長堀 shop guide on its four towns. A shop row there names its zone in its note and puts its grey word on a second line. No connector joins the two areas, and a route between two Shinsaibashi places uses zone links only, so it has no map dot or line and the step list carries it. 11 buildings and stations now have other names in `ALIASES`: CRYSTA NAGAHORI finds クリスタ長堀, and 大丸心斎橋店 and 大丸心斎橋 find 大丸心斎橋店 本館. Design: `docs/designs/shinsaibashi.md`.) (Added 2026-12-17: the filter also finds the shops of four department stores, floor by floor, each taken from the store's own floor guide: 阪急うめだ本店 B2–13F, 阪神梅田本店 B2–9F, the 8 open floors of 大丸梅田店 and 大丸心斎橋店 本館 B2–10F, plus the 16 Daimaru-run shops of 心斎橋PARCO on 1F and 8F. That is 1,712 shops and 42 toilet rows on 47 floors of `data/umeda-zones.json`. The 142 shops of the 阪急うめだ本店 B1 food floor now route to the zone `twin-north-b1`, which takes the place of the generated floor `bld:大阪梅田ツインタワーズ・ノース:-1`, and B2 is entered. 阪急うめだ本店 and 阪急百貨店 find 大阪梅田ツインタワーズ・ノース, so 12 buildings and stations now have other names in `ALIASES`. A brand's Chinese name from `data/umeda-shop-info.json` also reaches its department store branches. Design: `docs/designs/dept-floors.md`.) (Added 2026-12-18: also the 538 shops of LUCUA from its official shop list (ルクア and ルクア イーレ on ノースゲートビルディング B2–10F, ルクア サウス on サウスゲートビルディング 10F–16F) and the 154 shops of 阪急メンズ大阪 on HEP NAVIO B1–5F, read from the store's floor-map images, with 29 toilet rows. ルクア and LUCUA 1100 find ノースゲートビルディング, ルクア サウス and LUCUA SOUTH find サウスゲートビルディング, and 阪急メンズ大阪 also finds HEP NAVIO's floors. A route to HEP NAVIO ends at exit J-3 by a guessed link; the walk above ground is not drawn. Design: `docs/designs/more-floors.md`.)
- The filter compares `normalize('NFKC').toLowerCase()` of both sides. (O100)
- While an input method is composing (`isComposing`) the page does not rewrite the field or close the list. (O100)
- When the field gets focus the page scrolls so the field is at the top of the screen: `scrollIntoView({block: 'start'})`, called once per focus. (O75, O106)
- No match: "找不到。店名是招牌上的字（日文）；也可以點上面的分類。". (O77) (Changed 2026-12-07: "找不到。可以打中文類別（例：餐廳、藥妝、便利商店、廁所），或點上面的分類。店名是招牌上的字（日文）。".)
- (Added 2026-12-14) A Google Maps link or a coordinate pair pasted into the field is read as a place off the map and is not searched: the list shows that one place, with the exit nearest to it in a straight line and the metres from there, and picking it routes to that exit. A short link (`maps.app.goo.gl`) or a place more than 2 km from every exit gets a note instead, which cannot be picked. Picking a place saves it on this phone (`umeda.places.v1`, at most 20). `docs/designs/offmap-exit.md` has the rules.

The chips, in this order, 出口 first: (O22, D4)

| Chip | Lists |
|---|---|
| 出口 | the exits |
| 廁所 | kind `toilets` |
| 吃的 | kinds `restaurant`, `fast_food`, `pub`, `bar` |
| 咖啡 | kind `cafe` |
| 藥妝 | kinds `pharmacy`, `chemist`, `cosmetics` |
| 找店 | every shop (toilets are not shops) |
| 我的地點 | the places off the map saved on this phone; hidden while none is saved (added 2026-12-14) |

- A chip with no match in the loaded data is not shown. (O8)
- Chips are buttons 44 px high that wrap onto more rows; they do not scroll sideways. (O92)
- A chosen chip has `aria-pressed="true"` and the main-button colours (`#2e7d32` with white text). Pressing it again clears it. One chip at most is chosen. (O92, O116)

The result rows:

- They appear under the chips when a chip is chosen or the field holds text. (O75)
- Each row is a `button` at least 44 px high with the place's token icon, the name, the floor badge and the reach note if any. (O75, O93, O117) (Changed 2026-12-07: a shop or toilet row also shows its Chinese kind word after the name when its kind has one. The shop lines of free walking show it too.) (Changed 2026-12-08: the row of a building or station floor that has other names shows the first of them after the name, in the same small grey text: the row LUCUA finds shows ルクア大阪. It is the first name whichever one was typed.) (Added 2026-12-08: a name written only in kana has its romaji reading in small text under it, in these rows and in the shop lines of free walking. The filter does not search the reading.) (The romaji reading: removed 2026-12-10 at the owner's request.) (Added 2026-12-11: a shop row with opening hours shows an open-now badge after the name, green for 營業中 and red for 休息中, 已打烊 or 今天公休, because picking a row plans the route at once; a row found by a keyword starts its small grey note with 「關鍵字：<keyword>」. The shop card shows the same badge after its floor badge, and at most 3 Chinese and 2 Japanese keyword chips. A timer changes every badge on the page in place each minute.)
- Order: reachable shops, toilets, exits and stations first, then the others. Inside each group, the page's existing name order (`byName`). (O75, O113) (Changed 2026-12-09: inside each group, zone rows (the floors of a building, mall or station) come first, then OpenStreetMap shop rows, then mall guide shop rows, each in `byName` order. A shop row's label holds its zone's name, so typing a mall's or building's name still shows the zone inside the 30 rows.) (Changed 2026-12-09: shop rows from a store's official floor guide, the entries with `url` in `data/umeda-buildings.json`, sort with the mall guide shop rows, after the OpenStreetMap shop rows.) (Changed 2026-12-11: a row found by one of its shop's keywords comes before every other row; a search with no keyword hit keeps the order above.)
- At most 30 rows. When more match, a last line says "還有 N 個，再打幾個字". (O75)
- Choosing a row puts its label in the field, closes the list and draws the route. (O75)
- Emptying the field or pressing the chosen chip again clears the list. (O75)

Labels:

- A shop whose label (name plus floor) equals another's also shows the `landmark.ja` of its `nearest_node`. Labels still equal get "（1）", "（2）" in data order. (O48, O113)
- Same-named exits get "（1）", "（2）" only, in data order. (O48, O113)
- No two places in one list share a label. (O99)

Reach notes, shown in the result row and in the summary line only: (O76, O94)

- Far shop: "只到附近・還差 N 公尺", N being `off_path_m`.
- Other-floor shop: "只到附近・店在 {floor}".
- These shops stay selectable.

### 9. Start picker

- A line under the result rows, labelled "從哪裡出發？", with its own text filter over the exit names and the two stations. (O9, O50, O70) (Changed 2026-12-14: the filter also finds shops and toilets, beside the stations, exits and building floors. A shop is a start when a route can leave from its corridor node or from a building floor that is already a start. It is found as a destination is, by its Japanese name, Chinese name or keyword. In this list a shop row comes after the station, exit and floor rows unless its keyword or Chinese name matched, so 出口 lists exits first. The destination list keeps its order. The placeholder is "店名、車站或出口（例：551蓬萊）". Design: `docs/designs/where-am-i.md`.)
- (Added 2026-12-14) A shop start puts the green dot at the shop and routes from its corridor node. When the shop is more than 40 m from a mapped path (`off_path_m`), or on another floor than that node, the "你在" line says so and says where the route starts, for example "（離收錄的通道約 N 公尺，路線從通道開始）". A shop known only by its building floor routes from that floor, and the line adds "（只知道在 {floor} 內，地圖上的點是大概位置）" when the floor has a map point.
- It starts at "梅田駅 南改札付近". While that is the start, the start line shows "（估計位置）" after the name. (O50, O74)
- The exit names are the names stored in the data, for example "出口6-71". (O9, O14)

### 10. Switches, caveat and summary line

- The two switches 避開樓梯 and 完全無階梯 stay, both off by default. (O18)
- One caveat line under the switches, 13 px: "路線、樓梯和店的左右位置都依 OpenStreetMap，尚未現場確認。". (O84)
- The summary line reads "從 {start name} 出發・約 N 公尺", then "・無樓梯" only when the chosen route has no stairs edge, then the reach note when the destination has one. (O18, O74) (Added 2026-12-08: when the destination has no point on the map, the line ends with "・目的地還沒有地圖位置，地圖上不會標出"; for a start with none, the "你在" line ends with "（這裡還沒有地圖位置，地圖上不會標出）".)
- No route under the chosen switches: the existing "沒有符合條件的路線。" is shown and "開始走" is disabled. (O19) (Added 2026-12-16: when the start is in Umeda and the destination in Shinsaibashi, the prompt bar and the step list say "起點在梅田，目的地在心齋橋，中間要搭地鐵。請把起點改成心齋橋的車站或出口。" instead, and the mirror sentence for the other direction. A place is in Shinsaibashi when its node starts with `sb-`.)
- Start equal to destination: the existing "起點和目的地在同一個通道點。" is shown and "開始走" is disabled. (O19)

### 11. Walking and looking

The play button's label: (O71)

| State | Label |
|---|---|
| 0 metres, plan layout | "開始走" |
| the walk is moving | "停" |
| stopped between the start and the end | "繼續走" |
| at the end | "從頭再走" |

- "上一段", "下一段" and the slider work at any time. With no route (`walk.total` is 0) the slider and the walk buttons do nothing. (O51, O101)
- Changing the destination, the start or a switch, or pressing "改", sets the position to 0 metres, stops the walk and shows the plan layout. "改" also puts focus in the destination field. (O86)
- The look buttons turn the view 30 degrees per press. (O12, O26)
- Looking left or right, by button or by dragging, stops at 60 degrees each way and returns to straight ahead at the next move ("上一段", "下一段", the play button or the slider). (O85)

Reduced motion:

- `prefers-reduced-motion` is read with `matchMedia` each time a walk button is pressed, not once at load. (O112)
- With `prefers-reduced-motion: reduce` nothing moves until a button is pressed. (O26)
- "開始走" shows the walk layout and stays at 0 metres. (O87)
- The play button is not shown in the walk layout and "下一段" is the main button. (O87)
- "下一段" jumps to the next route point without animation. (O51)

### 12. Arrival panel

Removed 2026-12-10 at the owner's request: the 在/不在 question, its answers and their messages, and the romaji reading under the heading. A reachable shop's panel now shows its token, the heading, the 到了 sentence and "關閉". (Added 2026-12-14: when the route ends at a shop or toilet on an underground corridor node, the panel also says 「最近的出口：{code}」 and 「走約 N 公尺」 above "關閉", for the exit with the shortest walk, and the walk view puts a dark band round that exit's sign until the panel closes. Not for an exit, a station, a building floor or the 通道畫到這裡 panel. `docs/designs/exit-number.md` has the rules.) (Added 2026-12-14: for a place off the map the route ends at its exit, and the panel says 「要去：{place}」, 「從這個出口上去，再走約 N 公尺（直線）」 and a Google Maps walking link from the exit to the place, which reads 「Google 地圖・沒網路」 offline; a saved place also gets 「改名」 and 「刪掉這個地點」. The 通道畫到這裡 panel words the same lines from where the walk stopped. `docs/designs/offmap-exit.md` has the rules.) The rest of this section is the removed design, kept for history.

Opening and closing:

- Arrival has one entry and one exit. `arrive()` is called from exactly three places: the end of the walk animation, "下一段" reaching the end, and the slider's `change` event at the end. The panel does not open while the slider is being dragged. (O81, O101)
- `arrive()` does nothing when the panel is already open. Otherwise the panel opens every time the walk reaches the end, including after 「我不在現場」 or a stored answer. (O54, O101)
- `leave()` is called when the destination, the start or a switch changes, when "改" is pressed and when the slider leaves the end. It closes the panel. (O67, O101)
- The panel has a heading, and focus moves to that heading when the panel opens. (O93)

Content for a reachable shop: (O79, O117, D8)

- The shop's token at 96 CSS px.
- The heading "到了：{name}". (Added 2026-12-08: a name written only in kana has its romaji reading in small text under the heading.)
- When this shop already has a record: "你上次答：店在這裡" or "你上次答：店不在這裡", above the answers. (O33)
- The question "店在這裡嗎？".
- Three buttons of equal width: 「在」「不在」「我不在現場」.
- "關閉".

The answers:

- 「在」 is stored as "yes" and 「不在」 as "no". 「我不在現場」 stores nothing and closes the panel. (O79)
- After 「在」: the panel's content becomes "已記下。店家圖鑑 n / T" and "關閉". The counter and the shop's token update at once, without a reload. (O2, O33, O80)
- After 「不在」: the panel's content becomes "已記下，謝謝。", a "換個目的地" button and "關閉". "換個目的地" returns to the plan layout with focus in the destination field. (O80)
- If the write throws, the answer is not shown as saved and the panel shows "這台裝置存不了紀錄". (O102)

Content for any other destination (a far shop, an other-floor shop, a toilet, an exit, a station): (O4, O32, O46, O79, O94)

- The heading "到了：{name}".
- Far shop: the existing sentence 通道只畫到這裡。「店名」還在約 N 公尺外。 N is `off_path_m`. (O20, O94)
- Other-floor shop: the page's existing floor sentence (today: 它在 {floor}，比這裡低一層／高一層，上下樓的路還沒收錄。). (O94)
- "關閉".
- No confirm answers.

Storage unavailable: the heading, "這台裝置存不了紀錄" and "關閉". The three answers are hidden. (O5, O55, O79)

A layout change moves focus only as said for "換個目的地" and "改". (O93)

### 13. Records

Removed 2026-12-10 at the owner's request: the confirm records, the counter and the records disclosure. The page stores no records. (Added 2026-12-14: it stores the places off the map a visitor picked, under `umeda.places.v1`; see section 8.) The rest of this section is the removed design, kept for history.

Confirm records:

- localStorage key `umeda.confirm.v1`. (O5)
- The value is a JSON object from the shop's `source` string to `{answer: "yes" | "no", date: "YYYY-MM-DD"}`. A new answer for the same shop replaces the old one. (O5)
- The date is the device's local date, built from local year, month and day. (O102)
- Storage functions take the storage key as a parameter. (O45)
- Storage is available only if a test write and its removal succeed. If it is not available the page keeps navigating. (O5, O102)
- Each write reads the stored records again first, so an answer given in another tab is not lost. (O66)
- The records are read from storage once at load and after each write, and kept in memory. Nothing is parsed per frame. (O95)
- A stored value that is not valid JSON, or is valid JSON but not a plain object (null, an array, a string, a number), is treated as empty and is overwritten by the next answer. (O5, O34, O102)
- When reading, an entry counts only if it is an own property, a plain object, and its `answer` is exactly "yes" or "no". Other entries are ignored and kept. (O102)
- Records for shops no longer in the data are kept in storage and ignored. (O17)

Counter:

- One counter: "店家圖鑑 n / T", under the step list, shown only when n is 1 or more. (O82, D5, D9)
- n counts 「在」 records whose key is a reachable shop in the loaded data, so n never exceeds T. 「不在」 records and orphan records are not counted. With storage unavailable n is 0. (O5, O6, O17)

Records disclosure:

- A closed native `details` element labelled "測試用：我的確認紀錄", above the credit line. (O83)
- Inside it: the button "複製我的確認紀錄" and a sentence that the records stay on this device. (O7, O65, O83)
- The button puts the stored JSON on the clipboard. The copied text also contains the list of walked edges. (O7, O118)
- Where the clipboard API is missing (plain http on a LAN address) or the clipboard write is refused, the page shows the text in a selectable text area. (O7, O64)
- With no records, or with storage unavailable, the confirm records are given as `{}`. (O55)
- After a successful copy the button's text is "已複製" until the disclosure is closed. (O83)

### 14. Walked paths and fog

Removed 2026-12-10 at the owner's request: walked paths and the fog. Every corridor and shop token is drawn plain. The rest of this section is the removed design, kept for history.

Walked paths: (O118)

- A path segment counts as walked when the walk position has passed its far end with the play button or "下一段". Dragging the slider does not count.
- Walked segments are stored on the device under `umeda.walked.v1` as a list of edge ids. Each edge is stored once. The storage rules of the confirm records apply: availability test, read again before each write, a corrupt value is treated as empty. (O102, O118, O122)
- A walked segment's floor is drawn in the walked colour with a few small flowers. The flowers are placed by a fixed rule from the edge id, the same every time. Other floors stay in the not-yet-walked colour.

Fog: (O2, O15, O95, O119)

- A reachable shop without a 「在」 record on this device is a grey token with a "?" badge. Its name and its category icon stay readable.
- A reachable shop with a 「在」 record is the coloured token with a ring of petals.
- The destination of the current route is never grey.
- Far shops, other-floor shops and toilets are coloured tokens without petals and without a "?" badge.
- (Added 2026-12-09) A shop front in the first-person view keeps the colour of its kind in every state. The token before it and the edge of its name board follow the rules above: grey until the device has a 「在」 record.
- Confirmed state is never painted into the cached sign picture. `signImage` and its cache stay as they are; the grey state, the "?" badge and the petals are drawn over the token at draw time. (O95)
- A shop the device answered 「不在」 for is drawn as unconfirmed; only 「在」 records change the drawing. (O2, O6)

### 15. View from above

(O120; reviewed again before it is built, O122)

- A button at the corner of the view switches between "第一人稱" and "俯視". First-person is the view on load. (Changed 2026-12-08: this holds for the walk view, which opens in first person. The home screen and free walking open on the flat map, and there the button switches between "第一人稱" and "地圖". On the home screen it is hidden while there is no route and the map is shown.)
- The view from above is drawn on the same canvas from the same data.
- It shows the current floor only, tilted, with the direction of travel pointing up and the walker's position at the lower middle.
- It draws: corridors in the walked and not-yet-walked colours; the route as a line; the walker as a marker; tokens for the shops and exits near the walker; stairs and escalators marked; the floor badge. (The walked colour: removed 2026-12-10 at the owner's request.)
- The prompt bar, the walk buttons and the slider work the same in both views.

### 16. Loading and errors

- Until the data file has loaded, the field, the chips, the start line, the switches and "開始走" are disabled. (O78)
- The page tests `r.ok` before reading the file. Only a failed fetch or a failed parse shows the existing "資料檔讀不到。" and a "重試" button that reloads the page. (O19, O78, O103)
- An exception in the page's own setup after the data has loaded shows "自我檢查沒過" in the credit line and is written to the console. (O103)

### 17. Accessibility

- Touch targets of at least 44 by 44 CSS px for every button, switch and chip. (O12, O26)
- Tab shows a visible focus ring on each control. (O12, O26, O88)
- Result rows, chips, "改", "關閉" and "重試" are `button` elements. (O93)
- The live-region rules are in section 7; the focus rules are in sections 11 and 12; the reduced-motion rules are in section 11.

### 18. Self-checks

- The existing `selfCheck()` function runs on page load. All checks go through one `check(condition, message)` that logs to the console and sets a flag. No other assertion call is used. (O24, O108)
- When the flag is set the credit line at the bottom of the page shows "自我檢查沒過". The page still runs. (O24, O69, O108)
- `selfCheck()` uses the storage key `umeda.confirm.selfcheck` and removes it afterwards. It never reads or writes `umeda.confirm.v1`. (O45) (Removed 2026-12-10 at the owner's request, with the records.)
- The storage and drawing checks run after the data has loaded and use made-up shop objects, not real shops. (O53)
- Every pull request and every push to `main` runs the route checks (`tools/zone_routes.js`, `tools/zone_reach.js`) and `tools/page_check.mjs`. It waits for the deferred screen checks and fails on `checkFailed`, a tally error, a console error, any failed load, a skipped screen-check run, or (added 2026-12-11) a stored keyword that does not list one of its shops in the rows shown. `tools/page_check.test.mjs` tests page_check itself (added 2026-12-09). `tools/sw_check.test.mjs` and `tools/sw_browser.test.mjs` check the offline copy (added 2026-12-09, see "Offline copy").

Each of these has a check:

- The two predicates "is a shop" and "is reachable". (O107, O108)
- The page's own count of reachable shops equals `checks.reachable_shops` and is above 0. (O96)
- The reach note for one made-up far shop and one made-up other-floor shop. (O76)
- Row order: reachable rows come before far rows. The cap of 30 rows. (O75, O108) (Added 2026-12-09: after load, typing each mall's or building's name finds one of its zone rows in the 30 rows, or 30 zone rows whose labels hold that name; skipped when the zone file did not load.) (Added 2026-12-09: a made-up shop row from OpenStreetMap comes before a made-up mall-guide row and a made-up floor-guide row, though its name sorts last.)
- The filter: a full-width digit matches an exit name with a half-width digit; a lower-case Latin query matches an upper-case name. (O100)
- The Chinese kind word (added 2026-12-07): a kind word, or part of one, finds the shop; 廁所 finds a toilet; a chip label lists what the chip lists; an unknown kind, even one named like a built-in key such as `constructor`, has no word; after load every shop place carries the word for its kind, and a shop row shows it (added 2026-12-09).
- Other names for a building or station (added 2026-12-08): another name matches in any letter case and width, with or without its spaces, a later name in the list counts, and other text does not find the place. After load: every list in `ALIASES` is on a place of the start list, and 大丸 finds サウスゲートビルディング; the row LUCUA finds shows the building's name, its first other name and a floor; a place with an empty list of other names gets a row with no grey word. The three after-load checks are skipped when the zone file did not load. (Added 2026-12-15: after load, リンクス梅田 and LINKS UMEDA find ヨドバシ梅田タワー, バルチカ03 finds イノゲート大阪, and 阪急メンズ大阪 finds the landmark HEP NAVIO; skipped when the zone file did not load, and the HEP NAVIO part also when the landmark file did not load.)
- The Shinsaibashi area (added 2026-12-16), after load and only when the zone file has `sb-` zones: every Shinsaibashi zone is reached from 心斎橋駅 北改札外 by zone links, and no connector joins it to Umeda; クリスタ長堀, crysta nagahori, 大丸心斎橋, 心斎橋 and the first shop of each クリスタ長堀 town find their rows; a shop row there names its zone and a クリスタ長堀 row puts its grey word on a second line; the prompt bar says 樓層未確認 for a floor with no level number and 地面 for ground; a start in the other area gets the metro sentence, and two Umeda places keep "沒有符合條件的路線。". The floor-label check also asserts that a label with no level number has no floor.
- Mall guide shops (added 2026-12-08): a zone's own shops join its building shops on its floor, or stand alone when the building has none there; after load, every guide shop has a kind word and is either a place in its zone with a route and its mall section, found by typing its name among that zone's rows, or stood for by an OpenStreetMap shop of the same name in that zone and floor (one for one); the home panel's credit line carries the mall shop-guide credit when the zones file has one. The after-load guide check is skipped when the zone or buildings file did not load.
- Floor-guide shops (added 2026-12-09): after load, every shop with `url` in the buildings file is a place, has the guide's heading (`category`), a read date (`seen`) and a kind word, and is found by its name and by its kind word; it tests nothing when the zone or buildings file did not load. In the screen checks, with made-up shops standing in for a zone's list, the note under the zone's shop lines names where the list came from (OpenStreetMap, the official guide, or both), and a zone with no shop has no note.
- Label uniqueness: after the labels are built, no two places in one list share a label. (O99)
- Records: a round trip; a corrupt value; a valid JSON value that is not a plain object; an entry that is not an own property, not a plain object, or has another `answer`; the local date; a write that throws; an availability test that fails. All with the self-check key. (O5, O34, O102, O108) (Removed 2026-12-10 at the owner's request.)
- Orphan records and 「不在」 records are not counted. (O17, O108) (Removed 2026-12-10 at the owner's request.)
- Drawing: two made-up shops of the same kind, one with a 「在」 record; only that one is drawn as confirmed, and the drawing changes right after a record is written. The destination is never drawn as unconfirmed. (O2, O39, O95) (Removed 2026-12-10 at the owner's request.)
- The four labels of the play button. (O71, O108)
- The default destination: when it is missing from the data, the fallback is used and reported. (O108, O114) (Removed 2026-12-08 with the default destination. The check now asserts that the first screen is the home map round the guessed start, with no destination and no route.)
- The home map (added 2026-12-08): a picked route fits inside the map clear of the buttons, and again after a turn of the phone, and when the home panel changes height while the map still shows the fit; a map the player has moved is left alone when the panel changes height or when only the window's height changes (a keyboard opening); a tap on a corridor line or a 定位我 reading moves the start, and a reading that lands after a change of screen, a second press or a hand-set start does not; a tap on the prompt bar is not a map tap on the home screen, while free walking still takes it; the home screen shows neither 指南針 nor the map's own 定位我; a start with no map point says so on the "你在" line, and a destination with none in the summary line; the screen checks run only while the player has not acted since load, and hand the screen back as they found it.
- Shops a visitor can recognise (added 2026-12-08): a table of names and their readings, with a name with kanji, one without kana and one with an unknown kana getting none; a row carries the reading on the name, the style rule draws it, and a reused element drops an old one; the flat map draws icons with kind words after three presses of ＋ (104 m across), icons alone after two (156 m) and no shop at 200 m, and writes a shop's name by its icon; a picked shop shows its icon and word on the wide home map and its reading on the top line and the arrival heading, and a shop tapped in free walking keeps all three. (Added 2026-12-08, reviews rv4 and rv5: in the six most crowded views with a route, at three presses of ＋, the shop icons are painted under the route, no icon sits under a station, building or exit name, and no shop name or kind word covers the route's full width; the stylesheet gives the reading CSS alt text "".) (Added 2026-12-08: at 80 m across, a picked shop on the home map is drawn once, as the pin head, with no map icon or dot under its pin, and no station, building or exit name or red tag sits on the pin head; a shop tapped in free walking is drawn once, one icon and no dot; the home panel's credit line says the small Latin text is the kana reading, not an English name.) (The reading checks: removed 2026-12-10 at the owner's request.)
- The shop card (added 2026-12-11), in the deferred screen checks: a shop tapped on the home map opens its card with its name, kind word, 帶我去 and a Google Maps link that has no address when the browser is offline; ✕ closes it; a corridor tap away from the shops still moves the start and closes the card; 帶我去 makes the shop the destination and closes the card. Esc closes the card and gives focus back to what opened it, or to the map when that has left the page. A shop in a known building floor shows that floor's name on its card; a street shop's card says it has no route yet and has no 帶我去. The Google Maps link searches the shop's encoded name at its own point at street zoom, or its name and 梅田 when it has no point (changed 2026-12-17: its name and 心斎橋 for a Shinsaibashi shop with no point; that after-load check is skipped when the zone or buildings file did not load). In free walking a tapped shop opens its card in that panel, a move of the walker closes it, and 帶我去 there plans the route from the walker on the home screen.
- Shops as starts (added 2026-12-14), in the deferred screen checks: every shop start can be left from its corridor node or a building floor in the start list, and no other shop place is a start; 從哪裡出發 finds a shop by its Chinese name; 出口 there lists the exits before any shop row; the "你在" line is plain for a corridor shop near its node, and says where the route starts for a far one and for an other-floor one; a building-floor shop with a map point says its dot is rough, on that line and with "你在這裡？（大概）" on the map, and one with no point keeps only the no-point note; on the home map the card's 「我在這裡」 keeps the tapped point and closes the card, and free walking has no such button. Also: the shops-after rule leaves the destination list's order alone, and in the start list a keyword or Chinese-name hit still comes first (大丸梅田 lists 大丸 before the station rows).
- Shop keywords and opening hours (added 2026-12-11): a keyword finds its shop before name hits, in any case or width, with or without Latin accents and spaces, and a search with no keyword hit keeps its order; the open-now badge in Japan time on a phone set to any zone (before opening, open, between two intervals, after midnight for a close past 24:00, a closed weekday, a date override, the next opening tomorrow or days ahead, 24 小時營業, and the （商場） and （不定休） endings); which mall band a guide shop gets (area, floor-guide heading, the mall's shop list, the rest; none for an ATM or a bank); no badge after `use_until` or on a day the source gives no hours, and a shop's own hours give no badge on a day its mall closes or gives no hours unless they list that day. After load: every record of the shop-info file names a shop in the data, no keyword is a kind word or chip label, the hours are well formed, and a mall shop row shows its badge, which the minute update changes and takes away after `use_until`. In the screen checks a shop card shows its badge after the floor badge and its keyword chips, and the minute update changes the badge in place. `tools/page_check.mjs` checks every stored keyword against the rows (`keywordsLost()`).
- The nearest exit at arrival (added 2026-12-14): on a made-up corridor of two nodes, the walk counts the corridor metres and the straight leg from the exit's node to the exit, rounds to 10 m with at least 10 m, and finds no exit when none can be reached. After load: 鶴橋風月 names 出口H-58 at 130 m; 饂飩四国, 55 m off its corridor, is measured from its corridor node (出口6-13, 20 m); a toilet within 40 m of its node is measured from its own spot; an exit, a station and a building-floor shop get no exit line. Arriving at 鶴橋風月 writes both lines in the panel, an exit destination writes none, and "關閉" clears the exit. The band on the exit's sign is drawn on the canvas and not read back.
- A place off the map (added 2026-12-14): a table of pasted texts (a place link, where the pin wins over the map's centre; a search link; a bare pair with a comma, a full-width comma or full-width digits; a directions link, read for its goal; a broken %-name) gives the place and its name, while a short link is told apart and `B2, 3`, `2026, 12`, an out-of-range pair and plain text give no place; the nearest exit skips one off the corridors or with no position, and a point 3 km away is too far; the saved places, on an in-memory store, keep 20 at most, newest first and one per point, keep a renamed name and drop a place; a corrupt store reads as none and a full one refuses the save. After load: every exit has a position; the arrival panel for a place says 要去, the metres and the link from the exit, with no 最近的出口 line, and bands the exit; the 通道畫到這裡 panel words the lines from where the walk stopped and bands nothing; a start already at the exit gets the same link in the step list; a pasted place lists as its one row without squeezing its name, and a short link and a far place as a note. The link offline is checked by `/qa` only.
- Walked paths: a walked edge is stored once and survives a reload; a corrupt `umeda.walked.v1` is treated as empty; the flower rule gives the same result for the same edge id. (O122) (Removed 2026-12-10 at the owner's request.)
- The real place (added 2026-12-08): the street link's form, coordinates and heading; which place the link and the photo belong to; the 64 px rule; a picture stored, read, replaced and deleted in a made-up store, never `umeda.shots.v1`; a full or missing store; the block shows in the walk and in free walking only; 刪掉 taken and refused by a made-up store; a message about another place; a playing walk stopped by 刪掉照片; made-up canvas pixels. (O124 to O128) (Removed 2026-12-10 at the owner's request.)
- Shop fronts (added 2026-12-09), with made-up corridors, shops and names: which side of a corridor a shop's front is on, and that the camera agrees from both directions; no front past 15 m, on another floor, on stairs, or beyond a wall's end by more than 15 m; fronts on one wall never overlap and stay inside the wall; a sign has no text past 30 m unless it is the destination, has the reading under a kana-only name (removed 2026-12-10 at the owner's request), and a long name is cut; a sign that would cover a nearer one has no text, a board stays inside the view, and two shops that face each other both keep their text; a front takes the colour of the kind, not of a named chain. A front with no room for its sign is no front (three shops at one spot, and one squeezed to 1.4 m). After load, as a rule and not a count: no front in the live data is narrower than its sign, sits on another floor than its shop, or overlaps its neighbour. (Added 2026-12-10, ship review: with made-up corridors, a wall and its front begin 3 m after a junction at the corridor's start and at the node itself on a bend, and a shop beside a corridor too short for a wall takes its front on the next corridor's wall; after load, the live data has at least one front, and each shop's sign and its wall panel are the same front; in the deferred screen checks, on up to 4 walks to a shop that has a front, the first-person frame writes the destination's name board after every other sign, and the same place seen from above writes no shop's name but the destination's.) (Added 2026-12-10: those two checks fail when they read no walk, that is when none of the first 12 shops with a front has its sign ahead on its route, so a data change cannot switch them off without a failure.)
- Regression check for the rewritten `nextMove`: for a made-up route of three points with one left turn and a landmark, the prompt text equals today's strings: "N 公尺後左轉（mark）", "現在左轉（mark）" within 4 metres, "直走 N 公尺到達", "到了". (O68, O108)

### 19. Performance

- Opening the page with `?fps` in the address shows three numbers for the last walk: average frames per second, the slowest frame in milliseconds, and the 95th percentile frame time. Only the presence of `?fps` is read; its value is ignored. (O43, O105)
- The frame rate is measured in both views. (O123)
- The reading on the owner's phone, over the home network, is the owner's manual step. It names the phone model and notes whether the phone's low-power mode was on. (O28, O58, O63, O105)
- A second reading is taken on the desktop with the browser's CPU throttle at 4 times slower. (O63)
- Fallbacks when the owner's phone is under 30 frames per second. If shadows or flowers are the cause: shadows go first, then flowers. (O123) Otherwise: first cap the pixel ratio at 1, then draw only the 40 nearest signs. (O28) (The flowers: removed 2026-12-10 at the owner's request.)
- If every fallback still gives under 30, the build is not finished: the number is reported to the owner, who decides. (O43)
- The build is "finished, pending the owner's reading" when everything else passes. (O58)

### 20. Manual checklists

Phone, at home (owner):

- The page is served over plain http, so the text-area form of the copy button is the main path there and is the form that gets tested. (O29) (The copy button: removed 2026-12-10 at the owner's request.)
- With the on-screen keyboard open after typing in the destination field, at least one result row is visible. (O106)
- The frame-rate reading in both views, with the phone model and the low-power state. (O58, O63, O105, O123)
- Success criterion 1: taps and time. (O73)
- Success criterion 4: 5 watched arrivals. (O59) (Removed 2026-12-10 at the owner's request.)

Desktop (owner or one `/qa` pass):

- The viewport checks: 375 by 553 in both layouts; 667 by 375 with scrolling. (O70, O91, O108)
- The flows and layout items of the test plan file (local only: `~/.gstack/projects/maze-game/`, name pattern `{user}-unknown-eng-review-test-plan-{datetime}.md`). (O108)
- The frame-rate reading with the CPU throttle at 4 times slower. (O63)
- Tab shows a focus ring on each control; with `prefers-reduced-motion: reduce` nothing moves until a button is pressed. (O26)

On site, at the owner's next visit, in this order:

1. Step-free routes. (O60)
2. Exit names match the signs. (O9, O28)
3. The prompt at each turn of 5 walks matches what is seen. (O28)
4. Frame rate on the phone. (O28)

## Review record

### CEO review, Step 0 (2026-12-03, /autoplan, mode SELECTIVE EXPANSION)

Review depth: implementation-ready. Working plan: this file. CEO scope summary (local only): `~/.gstack/projects/maze-game/ceo-plans/2026-12-03-umeda-first-person-next-scope.md`. Decisions below are auto-decisions under the six /autoplan principles; the owner confirms them at the final gate.

#### 0A. Premise challenge

The real problem: a traveller in the Umeda underground cannot find a shop or an exit. The plan's pieces A and C work on a proxy (will people tap a confirm button, will a fog map attract players). Piece B and the arrival wording work on the problem itself. Doing nothing costs the world nothing; it costs the project its only evidence, because nothing has been tested with a person yet.

| # | Premise in the plan | Evidence | Verdict |
|---|---|---|---|
| P1 | First-person is the easiest view to follow | Owner decision on 2026-12-03; no test with a reader | accepted as owner direction, unverified |
| P2 | "the traveller who has just arrived is the only person certainly standing at the shop" | The walk is simulated: `index.html:407` "一路走到底" moves the camera to the end from anywhere. Arriving in the page is not arriving at the shop | wrong as written; fixed by E1 |
| P3 | Counters "n / 367" and "n / 222" | 243 of 367 shops are more than 40 m from a mapped path; the page already says so at `index.html:378-380`. Shops within 40 m: 124 (B1 80, B2 44) [measured: data/umeda-underground.json, 2026-12-03] | wrong denominators; fixed by E1 |
| P4 | A lost person can give the exit number above them as a start | 98 exits, 97 distinct names, one duplicate ("出口6-71" twice) [measured]. Every exit's nearest node is on B1. Whether the refs in OpenStreetMap match the signs is not checked | unverified; stations stay as a fallback |
| P5 | Device-only storage tells us whether the confirm tap works | The owner cannot read another person's localStorage, so "1 in 5 arrivals" cannot be counted | wrong; fixed by E2 and the reworded criterion |
| P6 | Six chips including 廁所 | The data has 0 toilets: the extractor requires a name tag (`tools/extract_corridor.py:143`), and the dump has 9 underground toilets, none with a name [measured] | wrong; fixed by E5 |
| P7 | A and C can start now | The approved design doc says Product 2 starts after the corridor passes the Success Line (a reader who has never been to Umeda gets 2 of 3 routes right by 2026-12-20), and that pixel art waits for it too. The owner already asked for pixel art and first-person on 2026-12-03 | conflict with the approved doc; queued as User Challenge UC1 |

#### 0B. Existing code leverage

| Sub-problem | Existing code | Reuse |
|---|---|---|
| Route and step-free filters | `findRoute` `index.html:61` | as is |
| Arrival wording for a shop the path does not reach | `shopNear` `index.html:375-381` | as is; the arrival panel shows this text |
| Turn prompt with the landmark | `nextMove` `index.html:199-215` | as is |
| Shop picture | `signImage`, `SPRITES`, `kindStyle` `index.html:130-235` | add a "not confirmed" variant |
| Destination list | `groups` and `places` `index.html:382-389` | the text filter and chips read the same list |
| Self-check on load | `selfCheck` `index.html:109` | add storage and chip checks |
| Extraction | `tools/extract_corridor.py` | one condition changed for toilets |

Nothing is rebuilt.

#### 0C. Dream state

```
CURRENT                          THIS PLAN                             12-MONTH IDEAL
Local prototype, one desktop     A phone-usable navigator: one         An open, on-site-checked map of the
browser, form first, nothing     question to start, honest arrival,    Umeda underground, hosted, offline,
tested with a person, no git.    local confirm records the owner       in several languages; confirmations
                                 can collect by hand, a visible        shared through a small backend and
                                 "not confirmed yet" state.            fed back to OpenStreetMap; the game
                                                                       (Product 2) on top.
```

The plan moves toward the ideal. The largest gap it does not touch: corridors missing from OpenStreetMap inside the malls (243 shops without a path). No piece of this plan adds a corridor.

Landscape [searched 2026-12-03]: JR East's Sta.Navi offers indoor positioning plus a 3D walkthrough and AR guidance for its stations, iPhone only, built on beacons. The search found no equivalent for Umeda. So a walkthrough view is a known pattern, and the open part here is the data and the no-install web page, not the 3D view. StreetComplete shows that one-question tasks work for map upkeep; published work names contributor retention as the limit of crowdsourcing.

#### 0D. Approach

| | A) plan as written | B) navigation only | C) split into modules plus a backend |
|---|---|---|---|
| What | A, B, C in `index.html` | B and the arrival wording; no collection, no fog | several files and a server for shared confirmations |
| Effort / risk | M / low | S / low | XL / high |
| Coverage | all three candidates the owner listed | drops two of them | adds work nobody asked for |

Chosen: A, with the order changed (D1). C has no evidence behind it. B is the fallback if UC1 is answered "keep the gate".

#### 0F and 0G. Scope decisions

HOLD checks: 3 files change (`index.html`, `tools/extract_corridor.py`, regenerated `data/umeda-underground.json`) plus `.gitignore`. No new service. Nothing in the plan is deferred.

10x version: every tap of 對 or 不對 by anyone improves the public map for the next traveller. That needs a backend and a path back to OpenStreetMap, so it is the 12-month target, not this plan.

| ID | Proposal | Effort | Risk | Decision | Principle and reason |
|---|---|---|---|---|---|
| E1 | Honest arrival: three answers (在現場・店在這裡 / 在現場・店不在 / 只是先看看); no confirm buttons when the path stops more than 40 m short; counters use the 124 reachable shops | S | low | ACCEPTED | P1: fixes premises P2 and P3 inside `index.html` |
| E2 | "複製我的確認紀錄" button: copies the local records as JSON, no network | S | low | ACCEPTED | P2: makes the confirm-rate criterion countable without a server |
| E3 | Records keyed by the shop's OpenStreetMap id (`source`), with a versioned storage key | S | low | ACCEPTED | P5: 54 shops share a name with another shop [measured], so the name cannot be the key |
| E4 | `git init`, `.gitignore`, remove the unused `data/corridor-umeda-higashiumeda.json` | S | low | ACCEPTED | P6: unblocks the outside reviewer and per-change commits |
| E5 | Export underground toilets that have no name; hide a chip that matches nothing | S | low | ACCEPTED | P1: the 廁所 chip is empty without it |
| E6 | Public hosting plus an offline service worker | M | med | DEFERRED | P3: publishing is the owner's call, and a service worker needs HTTPS |
| E7 | Share a route by link | S | low | DEFERRED | P3: not needed for the tests in this plan |
| E8 | "走回去" return-route button on arrival | S | low | DEFERRED | P3 |
| E9 | Arrival names the nearest exit to the shop | S | low | DEFERRED | P3 |
| E10 | A path for 不對 answers back to OpenStreetMap | L | med | DEFERRED | outside the blast radius; needs the backend decision |
| E11 | Vibration at each turn | S | low | SKIPPED | iOS Safari has no vibration API, so half the phones get nothing |

Taste decision D1 (order): B, then A, then the small audit fixes, then C. Reason: navigation wins over the game (hard constraint), B is the navigation piece, and C depends on A's records. The plan asked this as open question 2.

Taste decision D2 (fog): C stays in this plan, built last, under rule O2 below. The alternative is to defer C until after the reader test.

User Challenge UC1 (not auto-decided): the approved design doc gates pixel art and Product 2 work behind the Success Line reader test, due 2026-12-20, and that test uses a floor plan the owner has since dropped. Until the owner answers at the gate, the design doc's Success Line stays a requirement of this plan in its original wording.

Answers to the plan's open questions: (1) both already exist; the text step list stays under the view. (2) D1. (3) No; see E2. (4) One route walked by one person who has never been to Umeda, phone in hand, saying at each turn which way they would go; the owner notes each mismatch. This is success criterion 2 with n = 1.

#### 0I. Temporal interrogation

| When | What the implementer hits |
|---|---|
| Hour 1 | Shops have no id field; use `source`. The page fetches the data once, so the reachable-shop counts are computed at load |
| Hours 2-3 | `navigator.clipboard` does not exist on a plain-http LAN address, which is how the phone test runs; the copy button needs the text-area fallback. localStorage can throw in private mode |
| Hours 4-5 | The sign cache key (`index.html:220`) does not include the confirmed state; a confirmed shop would keep its grey picture until reload |
| Hour 6+ | The auto-played default route and `prefers-reduced-motion` conflict; with reduced motion the page shows the first frame and waits |

Effort for the accepted scope: human about 3 days; CC + gstack about 2 hours.

#### Decision ledger

| ID and owner | Contract and evidence | Current | Proposed | Status | Exact approval and scope |
|---|---|---|---|---|---|
| D1, CEO 0D | Build order; plan open question 2 | A, B, C | B, A, audit fixes, C | approved (auto, taste) | /autoplan P1+P2; order only |
| D2, CEO 0G | Fog map in or out; hard constraint "navigation wins" | in, grey "?" shopfront | in, last, name and icon stay visible | approved (auto, taste) | /autoplan P1; rule O2 only |
| E1, CEO 0G | Arrival honesty; `index.html:378-380`, `:407` | two buttons, n / 367 | three answers, 124 reachable | approved (auto) | /autoplan P1; O3, O4, O6 |
| E2, CEO 0G | Countable confirm rate | none | copy-records button | approved (auto) | /autoplan P2; O7 |
| E3, CEO 0G | Record key | "shop id" (no such field) | `source` string, key `umeda.confirm.v1` | approved (auto) | /autoplan P5; O5 |
| E4, CEO 0G | Repository | not a git repo | git init, ignore file, stale file removed | approved (auto) | /autoplan P6; O11 |
| E5, CEO 0G | 廁所 chip; `tools/extract_corridor.py:143` | 0 toilets | unnamed underground toilets exported | approved (auto) | /autoplan P1; O8 |
| E6-E10, CEO 0G | Expansions | not in plan | deferred | deferred | TODOS.md write pending owner approval |
| E11, CEO 0G | Vibration | not in plan | skipped | declined | no TODO |
| UC1, owner | Design doc Success Line and Product 2 gate | gate stands, original wording | owner decides at the gate | unresolved | none yet |

### CEO review, spec review loop and document approval (0H)

Three reviewer launches (the cap). Scores 6, 6, 6 of 10. Issues: 26, 18, 18; none repeated between rounds except the "line 1 of this file" wording. All 62 have a fix in O14 to O58. Issues verified: 18 of 18 edits from the third round are present in the accepted block (applied edits, not a verdict); spec not re-verified by a fourth review. Document approval: A (approve and continue), auto-decided under /autoplan P6. Metrics appended to `~/.gstack/analytics/spec-review.jsonl` (local only).

Taste decision D3 (from the third round): a shop is "reachable" only when it is within 40 m of a mapped path and on the same floor as the path's end. T is 79, not 124 [measured: data/umeda-underground.json, 2026-12-03].

### CEO review, dual voices

Claude subagent: completed, input hash 630d8b8a matched the snapshot. Codex: unavailable (`git rev-parse --show-toplevel` fails; the project is not a git repository). Tag: [subagent-only].

```
CEO DUAL VOICES — CONSENSUS TABLE:
  Dimension                             Claude subagent                 Codex   Consensus
  1. Premises valid?                    No: first-person and "arrival"  n/a     N/A
                                        are assumed
  2. Right problem to solve?            No: coverage is the problem     n/a     N/A
  3. Scope calibration correct?         No: build only the keep-gate    n/a     N/A
                                        branch
  4. Alternatives explored?             No: list-first, exits-first     n/a     N/A
  5. Competitive risks covered?         No positioning section          n/a     N/A
  6. 6-month trajectory sound?          No: polished features on        n/a     N/A
                                        unverified routes
```

Subagent findings and what was done with each:

| # | Finding (severity) | Disposition |
|---|---|---|
| F1 | The Success Line is suspended and nothing replaces it (critical) | Joins UC1. The primary review auto-kept A and C; the subagent says build only the keep-gate branch. The two reviews disagree, so the owner decides at the gate |
| F2 | First-person is assumed; a step list tolerates the data errors better (critical) | The owner chose first-person on 2026-12-03, so it stays. The step list stays (O35). The comparison "list only against first-person" is added to the rewritten test offered under UC1 |
| F3 | Coverage is the real gap; lead with exits and stations (critical) | Taste decision D4: the 出口 chip is first and the examples in the page use exits. Mapping corridors upstream to OpenStreetMap is deferred as E12 |
| F4 | The confirm test cannot fail (high) | Accepted: O59 counts only the two stored answers |
| F5 | Traveller and collector are two users (high) | Taste decision D5: this phase names the traveller as the user; the collection counter stays as the owner listed it and is flagged at the gate |
| F6 | "無樓梯" is printed from unchecked data (high) | Accepted: O60 |
| F7 | No positioning (medium) | The landscape note in Step 0C covers it; the subagent's claim about incumbents' indoor maps is from memory and is not added |
| F8 | 58 amendments are heavy for one developer (medium) | Accepted: O61 folds them into the plan body after the gate |
| F9 | No feedback channel (medium) | Deferred with E6: a public issue link needs the public repository |
| F10 | Attribution is not a requirement (medium) | Accepted: O62. The page already shows it at `index.html:416` |
| F11 | "Mid-range phone" became "the owner's phone" (medium) | Accepted: O63 |

Single-voice criticals (no outside confirmation): F1, F2, F3.

### CEO review, Sections 1 to 11

Current scope: mode SELECTIVE EXPANSION. Accepted: E1 to E5, D1 to D5, O1 to O69. Deferred: E6 to E10, E12. Declined: E11. Pending: UC1.

#### Section 1: Architecture

```
tools/extract_corridor.py --(osm.json, local)--> data/umeda-underground.json
                                                        |
                                                        v  fetch, once
index.html  +------------------------------------------------------------+
            | places list --> [NEW] destination filter + chips           |
            |             --> [NEW] start filter                         |
            | findRoute --> setRoute --> render (canvas) --> nextMove    |
            |                                |                 |         |
            |                                |                 +--> HUD text
            |                                |                 +--> [NEW] hidden live region
            |                                v                           |
            |              signImage  <-- [NEW] confirmed? --+           |
            |                                                |           |
            | walk reaches end --> [NEW] arrival panel --> [NEW] confirm store
            |                                                |    (localStorage,
            | [NEW] counters <-------------------------------+     umeda.confirm.v1)
            | [NEW] copy button <----------------------------+           |
            +------------------------------------------------------------+
```

Confirm record, four paths:

```
tap answer --> shop reachable? --> read store --> set key --> write --> counters + picture
happy:  yes ............ object .... ok ......... ok ....... updated
nil:    storage missing ........................................ answers hidden, message (O55)
empty:  no stored value --> {} ....... ok ......... ok ....... updated
error:  read gives bad JSON or non-object --> {} (O5, O34); write throws --> message, nothing counted
```

Arrival panel states:

```
closed --walk reaches end, reachable shop--> open(3 answers)
closed --walk reaches end, other target----> open(sentence only)
open --answer stored / 只是先看看 / destination changed--> closed
closed --walk reaches end again--> open        (O54)
Not possible: open while the walk is before the end; a stored answer for a non-reachable shop.
```

Findings: 1. The sign cache key at `index.html:220` has no confirmed state, so O2's "without a reload" needs the key to include it (covered by O2's test). Scaling: at 10 times the shops the per-frame sign loop is the first thing to slow down; O28's "40 nearest signs" is the answer. Single point of failure: the one data file; its failure message exists. Security: no endpoint and no mutation outside the device. Rollback: a static page under git; revert one commit, about one minute. No status artefact is added that nothing reads.

#### Section 2: Error and rescue map

```
CODEPATH                   | WHAT CAN GO WRONG                    | ERROR
---------------------------|--------------------------------------|--------------------------
load records               | storage blocked (private mode)       | SecurityError
                           | stored text is not JSON              | SyntaxError
                           | JSON is null, array, string, number  | (no throw; wrong type)
save record                | storage full or blocked              | QuotaExceededError, SecurityError
copy records               | clipboard API absent (plain http)    | TypeError (undefined)
                           | clipboard write refused              | NotAllowedError (rejection)
fetch data file            | network or 404                       | TypeError, bad status
                           | body is not JSON                     | SyntaxError
extractor                  | toilet change breaks a route check   | AssertionError

ERROR                        | RESCUED | ACTION                              | USER SEES
-----------------------------|---------|-------------------------------------|---------------------------
SecurityError on load/save   | Y       | treat as unavailable (O5, O55)      | 這台裝置存不了紀錄
SyntaxError on load          | Y       | treat as empty (O5)                 | counters at 0
wrong type on load           | Y       | treat as empty (O34)                | counters at 0
QuotaExceededError           | Y       | keep navigating, nothing counted    | 這台裝置存不了紀錄
clipboard absent             | Y       | text area (O7)                      | selectable JSON
clipboard refused            | was GAP | text area (O64)                     | selectable JSON
fetch failure, bad JSON      | Y       | existing catch `index.html:418`     | 資料檔讀不到。
AssertionError in extractor  | Y       | script exits, data file not written | traceback in the terminal
```

One gap found and closed by O64.

#### Section 3: Security and threat model

| Threat | Likelihood | Impact | Mitigated? |
|---|---|---|---|
| A shop or exit name edited in OpenStreetMap to hold markup, then rendered into the new filter list | Low | Med (script runs on the page; the only local data is the confirm records) | By O65: names go in with `textContent`. Today's code already does this except one constant string at `index.html:356` |
| The confirm records are a small trail of places and dates on the device | Low | Low | Local only; O7 sends nothing. Stated on the page next to the copy button (O65) |
| A pasted or shared record file misleads the owner's count | Low | Low | The count is a smoke test (O27) |

No secrets, no accounts, no dependencies, no endpoint.

#### Section 4: Data flow and interaction edge cases

| Interaction | Edge case | Handled? | How |
|---|---|---|---|
| Tap an answer | double tap | Y | same key, same value; the panel closes on the first |
| Tap an answer | two tabs open | was gap | O66: read the store again right before each write |
| Arrival panel open | destination changed | was gap | O67: the panel closes |
| Slider | dragged to the end | Y | counts as reaching the end (O54) |
| Slider | dragged back from the end | Y | the panel closes (O67) |
| Filter | no match, 1 character, Japanese or Chinese input | Y | O19; matching is a plain substring on the stored name |
| Filter | 474 entries | Y | one list, no paging needed at this size |
| Start equals destination, no route | | Y | O19 |
| Data regenerated, old records | | Y | O17 |

No flow shares state across an await: storage calls are synchronous and the single fetch finishes before any control is wired.

#### Section 5: Code quality

The new code follows the file's existing shape: plain functions, one data fetch, `$` for elements. One duplication risk: the announced string (O52) and the HUD text would both rebuild the same instruction. O68 has `nextMove` return the action and the landmark as fields so both are built from one result. No new abstraction is called for. `nextMove` already has five branches; O68 must not add a sixth.

#### Section 6: Tests

```
NEW THING                         | TEST TYPE              | HAPPY            | FAILURE                 | EDGE
----------------------------------|------------------------|------------------|-------------------------|--------------------------
confirm store                     | self-check on load     | round trip       | corrupt text            | null, array (O34)
reachable count T                 | self-check             | equals data scan | —                       | toilets excluded
chips                             | self-check             | each maps kinds  | empty chip hidden       | —
fog picture                       | self-check             | changes on 對    | destination never fogged| far shop never fogged
announced string                  | self-check             | one per instruction on the default route | — | no digits in it
arrival panel, filter, start pick | manual in the browser  | default route    | storage blocked         | two tabs, panel reopen
toilets export                    | extractor asserts      | 9 exported       | route checks not 276    | nameless named トイレ
44 px, focus ring, dvh, motion    | manual, O26 list       | —                | —                       | reduced motion on
frame rate                        | `?fps`, owner's phone  | 30 or more       | under 30: O28 steps     | throttled desktop run (O63)
```

What a green self-check does not prove: anything about a real phone, a real walk, or whether the map matches the site. Gap: the self-check writes only to the console, which nobody reads on a phone; O69 shows a failed check on the page. The chaos test: open the page with storage blocked and the data file missing; both messages must appear and nothing may throw.

#### Section 7: Performance

No query, no job, no pool. Memory: the sign cache at most doubles (a grey variant per picture), a few dozen 48 px canvases. The filter runs over 474 entries per keystroke. The three slowest new paths are all under a millisecond on the desktop measurement; the phone is unmeasured and O28 and O43 cover it. No issues found beyond the known unmeasured phone.

#### Section 8: Observability

There is no server, so there are no logs, metrics or alerts to add. What stands in: the `?fps` readout (O43), the visible self-check failure (O69), the copy-records button (O7). Gap: a stranger who finds a wrong turn has no way to say so; deferred with hosting (E6, F9).

#### Section 9: Deployment and rollout

Nothing is deployed; the page is served from the owner's machine. Order inside the change: the data file can be regenerated before or after the page change, because the page hides a chip that matches nothing. Rollback: `git revert` of the commit. Check after each change: load the page, the self-check is silent, the default route draws. No risks flagged.

#### Section 10: Long-term trajectory

Reversibility 5 of 5: static files under git, local records under a versioned key. Debt: `index.html` grows by roughly half and holds routing, rendering, entry and records in one file; acceptable until a second page exists. Path dependency: records keyed by OpenStreetMap ids move cleanly to a shared backend later, but an id changes when a mapper deletes and redraws a shop, and that record is then ignored (O17). After this ships: the on-site walk, hosting, then the shared records that make a confirmation useful to someone else. Looking back at the cherry-picks: E2 (copy button) lost most of its reason once the test became owner-observed; it stays because it is the only way to get records off a phone.

#### Section 11: Design and UX

What the traveller sees, in order: the view with the prompt bar; "你想去哪？" with chips; "從哪裡出發？"; the two switches; "約 N 公尺" and "開始走"; the step list; the counters and the copy button; the credit line.

| Feature | Loading | Empty | Error | Success | Partial |
|---|---|---|---|---|---|
| Data | first frame blank until the fetch returns: not specified | — | 資料檔讀不到。 | default route drawn | — |
| Destination filter | — | 找不到，換個字試試 | — | list narrows | — |
| Route | — | 起點和目的地在同一個通道點。 | 沒有符合條件的路線。 | 約 N 公尺 | 無樓梯 with its qualifier (O60) |
| Arrival | — | — | 這台裝置存不了紀錄 | 找到了 and answers | 通道只畫到這裡… |
| Counters | — | 0 / 79 | 0 / 79 | n / 79 | — |

```
open page --> default route drawn --> type or tap a chip --> pick destination --> (pick start)
     --> 約 N 公尺 --> 開始走 --> prompts at each turn --> end --> arrival panel --> answer --> closed
                                                               \--> 通道只畫到這裡 (no answers)
```

Findings: 1. The loading state before the data arrives is not specified; left to the design phase. 2. "0 / 79" is the first thing a newcomer sees of the collection and reads as a chore; left to the design phase with F5. A design review of this plan runs next as Phase 2.

### CEO review, required outputs

REALITY: premise-table finding 7 premises, 5 wrong as written and each fixed by an accepted requirement, unverified=2 (P1 first-person, P4 exit names) PLAN.md:167-184
REALITY: already-done pass not a git repository, so there is no history to search; the three files named by the plan exist and hold none of the new features index.html:42
REALITY: surface-check pass the plan names no CLI flag or HTTP route; the extractor's two commands are in its docstring tools/extract_corridor.py:4-6
REALITY: binding-decisions finding the approved design doc gates Product 2 work behind a reader test; the plan builds A and C before it; queued as UC1 PLAN.md:184
REALITY: numbers pass counts of 367 shops, 124 within 40 m, 79 reachable, 98 exits and 9 toilets are re-derived by script on 2026-12-03 and tagged measured where they appear tools/extract_corridor.py:15-17
REALITY: deferred-asks pass no linked issue PLAN.md:2
REALITY: pr-count pass not a git repository; one change series, no split PLAN.md:2

PLAN_REALITY line: see the phase report below.

#### NOT in scope

Deferred (TODOS.md write pending the owner's approval at the gate): E6 public hosting and offline use; E7 share a route by link; E8 return-route button; E9 nearest exit at arrival; E10 a path for 不對 answers back to OpenStreetMap; E12 mapping missing corridors upstream on the owner's visit; F9 a feedback link (with E6).

Rejected: E11 vibration (no iOS support). A backend, accounts, photo upload, monsters, bosses and daily commissions stay out as the plan says. Chinese shop names stay out by the owner's instruction of 2026-12-03.

#### What already exists

See 0B. Every sub-problem reuses a function in `index.html`; the only changed line outside it is the toilet condition near `tools/extract_corridor.py:143`.

#### Dream state delta

After this plan: a traveller can ask one question on a phone and follow prompts; the page is honest about where the map stops; 79 shops can be confirmed on one device. Still missing for the 12-month ideal: an on-site check of any route, corridors for 243 shops, hosting and offline use, other languages, and a place where one person's confirmation helps the next.

#### Failure modes registry

```
CODEPATH            | FAILURE MODE                 | RESCUED? | TEST?        | USER SEES?            | LOGGED?
--------------------|------------------------------|----------|--------------|-----------------------|--------
load records        | storage blocked              | Y        | manual       | 這台裝置存不了紀錄    | console
load records        | corrupt or wrong type        | Y        | self-check   | counters at 0         | no
save record         | quota or blocked             | Y        | manual       | 這台裝置存不了紀錄    | console
save record         | second tab wrote meanwhile   | Y (O66)  | manual       | both answers kept     | no
copy records        | clipboard absent or refused  | Y        | manual, phone| text area             | no
fetch data          | network, 404, bad JSON       | Y        | manual       | 資料檔讀不到。        | console
render names        | markup in an OSM name        | Y (O65)  | self-check   | plain text            | no
self-check          | a check fails                | Y (O69)  | —            | 自我檢查沒過          | console
extractor           | route check not 276          | Y        | assert       | traceback             | terminal
step-free line      | OSM tagging wrong on site    | N        | on-site only | 無樓梯 with qualifier | no
```

Critical gaps (not rescued, not tested, silent): 0. The last row is not rescued and not testable off site, but it is not silent: O60 puts the qualifier beside it.

#### Scope expansion decisions

Accepted: E1, E2, E3, E4, E5. Deferred: E6, E7, E8, E9, E10, E12. Skipped: E11. Full record: the 0F and 0G table above and the CEO scope summary.

#### Diagrams

Produced: system architecture, data flow with shadow paths, state machine, error map, user flow. Not applicable: deployment sequence and rollback flowchart (nothing is deployed; rollback is one `git revert`). Stale diagram audit: the three files this plan touches hold no ASCII diagram.

#### Implementation tasks

Synthesized from this review's findings. Each task derives from a specific finding above.

- [ ] **T1 (P1, human: ~30min / CC: ~3min)** — repository — git init, ignore file, remove the unused corridor file
  - Surfaced by: 0G E4; O11, O37, O57
  - Files: `.gitignore`, `data/corridor-umeda-higashiumeda.json`
  - Verify: `git status` lists no ignored path; no committed file holds an absolute home path
- [ ] **T2 (P1, human: ~1h / CC: ~5min)** — extractor — export underground toilets and regenerate the data from `osm.json`
  - Surfaced by: premise P6; O8, O32
  - Files: `tools/extract_corridor.py`, `data/umeda-underground.json`
  - Verify: the script prints 9 toilets and the three checks at 276
- [ ] **T3 (P1, human: ~1 day / CC: ~30min)** — entry — destination filter, chips, start picker, summary line with the step-free qualifier
  - Surfaced by: plan section B; O9, O18, O19, O22, O36, O48 to O51, O60, O65
  - Files: `index.html`
  - Verify: each state in O19 shows its sentence; self-check silent
- [ ] **T4 (P1, human: ~4h / CC: ~20min)** — accessibility and measurement — live region, 44 px, focus ring, dvh, reduced motion, look buttons, `?fps`, visible self-check failure
  - Surfaced by: audit findings 006 to 012; O12, O26, O42, O43, O52, O63, O68, O69
  - Files: `index.html`
  - Verify: the O26 list, by hand
- [ ] **T5 (P2, human: ~1 day / CC: ~30min)** — arrival and records — panel, store, counters, copy button (only if UC1 lifts or rewrites the gate)
  - Surfaced by: plan section A; O3 to O7, O17, O33, O34, O45 to O47, O53 to O55, O59, O64, O66, O67
  - Files: `index.html`
  - Verify: self-check covers the store; storage blocked shows the message
- [ ] **T6 (P2, human: ~4h / CC: ~15min)** — fog — unconfirmed style for reachable shops (only if UC1 lifts or rewrites the gate)
  - Surfaced by: plan section C; O2, O15, O39
  - Files: `index.html`
  - Verify: self-check picture test; the destination is never grey
- [ ] **T7 (P3, human: ~1h / CC: ~10min)** — plan — fold O1 to O69 into the plan body and write TODOS.md
  - Surfaced by: subagent F8; O61
  - Files: `PLAN.md`, `TODOS.md`
  - Verify: no O line contradicts the body

#### Completion summary

```
+====================================================================+
|            MEGA PLAN REVIEW — COMPLETION SUMMARY                   |
+====================================================================+
| Mode selected        | SELECTIVE EXPANSION                         |
| System Audit         | not a git repo; no TODOS.md; 3 learnings    |
| Step 0               | 7 premises (5 wrong, fixed); order B,A,C    |
| Section 1  (Arch)    | 1 issue found                               |
| Section 2  (Errors)  | 9 error paths mapped, 1 GAP (closed, O64)   |
| Section 3  (Security)| 2 issues found, 0 High severity             |
| Section 4  (Data/UX) | 9 edge cases mapped, 2 unhandled (closed)   |
| Section 5  (Quality) | 1 issue found                               |
| Section 6  (Tests)   | Diagram produced, 1 gap (closed, O69)       |
| Section 7  (Perf)    | 0 issues found                              |
| Section 8  (Observ)  | 1 gap found (deferred with hosting)         |
| Section 9  (Deploy)  | 0 risks flagged                             |
| Section 10 (Future)  | Reversibility: 5/5, debt items: 2           |
| Section 11 (Design)  | 2 issues, passed to the design phase        |
+--------------------------------------------------------------------+
| NOT in scope         | written (9 items)                           |
| What already exists  | written                                     |
| Dream state delta    | written                                     |
| Error/rescue registry| 9 rows, 0 CRITICAL GAPS                     |
| Failure modes        | 10 total, 0 CRITICAL GAPS                   |
| TODOS.md updates     | 7 items proposed, write pending the gate    |
| Scope proposals      | 12 proposed, 5 accepted                     |
| CEO plan             | written                                     |
| Outside voice        | codex unavailable (not a git repo)          |
| Lake Score           | N/A (no coverage-scored question)           |
| Diagrams produced    | 5 (architecture, data flow, state, error,   |
|                      | user flow)                                  |
| Stale diagrams found | 0                                           |
| Unresolved decisions | 1 (UC1)                                     |
| Reality rows         | 7/7 rows, 2 unverified                      |
+====================================================================+
```

Unresolved: UC1, the Success Line gate. Taste decisions for the gate: D1 order, D2 fog stays, D3 T is 79, D4 exits first, D5 the collection counter stays.

<!-- autoplan-accepted:ceo -->
- O1 Order: build B (entry), then A (arrival and collection), then the small audit fixes, then C (fog). This replaces "in this order" for A, B, C.
- O2 Fog rule: a shop without a 對 record on this device keeps its name text and its category icon readable; "not confirmed" is shown only as a grey tint and a small "?" badge. The destination of the current route is never drawn in the unconfirmed style. After a 對 record the shop shows its normal picture in the same session, without a reload. Test: a self-check asserts the destination's picture is the normal one, and that the picture changes right after a record is written.
- O3 Arrival panel, shop within 40 m of a mapped path (`off_path_m <= 40`): the sign large, "找到了", and three answers: 「我在現場，店在這裡」「我在現場，店不在這裡」「只是先看看」. The first two are stored; the third stores nothing and closes the panel.
- O4 Arrival panel, shop further than 40 m, an exit, or a station: the existing arrival sentence is shown and no confirm answers are offered.
- O5 Storage: localStorage key `umeda.confirm.v1`; a JSON object from the shop's `source` string to `{answer: "yes" | "no", date: "YYYY-MM-DD"}`; a new answer for the same shop replaces the old one. If localStorage is missing or throws, the page keeps navigating, the panel says "這台裝置存不了紀錄", and counters show 0. A stored value that is not valid JSON is treated as empty. Test: self-check covers a round trip and a corrupt value.
- O6 Counters: "店家圖鑑 n / T" and "梅田 B1 已確認 n / T" count 對 records only; T is the number of shops with `off_path_m <= 40` (all floors, and B1), computed from the data at load, not written into the code. With today's data T is 124 and 80.
- O7 Copy button: "複製我的確認紀錄" puts the stored JSON on the clipboard; where the clipboard API is missing (plain http on a LAN address) it shows the JSON in a selectable text area. Nothing is sent over the network.
- O8 Chips: each chip lists the shop kinds it matches; a chip with no match in the loaded data is not shown. `tools/extract_corridor.py` exports underground toilets that have no name, named "トイレ"; after regenerating the data the three route checks still print 276 m or the script fails.
- O9 Start by exit: a text filter over the exit names; two exits with the same name are told apart by their nearest landmark; the two stations stay as choices. The match between these names and the signs on site is unverified and is on the on-site checklist.
- O10 Success criterion 4 is measured as: 5 observed test sessions with people the owner recruits; each copies their records; at least 1 of 5 arrivals at a reachable shop has a stored answer. The other three criteria are unchanged.
- O11 Before the first code change: `git init`; `.gitignore` lists `.gstack/`, `.claude/`, `__pycache__/`; `data/corridor-umeda-higashiumeda.json` (unused since the whole-network file) is removed; no committed file holds an absolute home path, so the restore-point comment on line 1 of this file is removed after /autoplan finishes.
- O12 Unchanged from the plan and still required: announce the prompt only when the instruction changes; 44 px touch targets; a visible focus ring; `dvh` units; a reduced-motion check on the auto-walk; buttons for looking left and right; the default route ends at a shop that has a pixel image and is within 40 m of a mapped path.
- O13 The design doc's Success Line (a reader who has never been to Umeda, 2 of 3 routes right, by 2026-12-20) remains a requirement in its original wording until the owner decides UC1.
- Manual checklist on site (owner): exit names match the signs; the prompt at each turn of 5 walks matches what is seen; frame rate on a mid-range phone.
- O14 Superseded text in the plan above: section A's "two buttons: 對 / 不對" and "店家圖鑑 n / 367" (now O3, O6); section C's grey "?" shopfront and "n / 222" (now O2, O6); "in this order" (now O1); section B's "exit number" (now O9: the names stored in the data, for example "出口6-71"); "shop id" in section A means the shop's `source` string (O5).
- O15 Fog applies only to shops with `off_path_m <= 40`. A shop further than 40 m is always drawn with its normal picture and no "?" badge, because it can never be confirmed (O4).
- O16 Toilets are destinations only: no confirm answers, not counted in T, not in "店家圖鑑". T stays 124 and 80 after the toilet export.
- O17 Counter n counts 對 records whose key is a shop in the loaded data with `off_path_m <= 40`, so n never exceeds T. Records for shops no longer in the data are kept in storage and ignored.
- O18 The two switches (避開樓梯, 完全無階梯) stay, under the question, both off by default. The line before walking says "約 N 公尺" plus "無樓梯" only when the chosen route has no stairs edge.
- O19 Empty and error states: a filter with no match shows "找不到，換個字試試"; no route under the chosen switches shows the existing "沒有符合條件的路線。" and "開始走" is disabled; start equal to destination shows the existing "起點和目的地在同一個通道點。" and "開始走" is disabled; a data file that fails to load shows the existing "資料檔讀不到。".
- O20 The sentence for a shop further than 40 m is the existing one: 通道只畫到這裡。「店名」還在約 N 公尺外。 N is `off_path_m`.
- O21 Known limit: a record cannot be deleted in the page; answering again for the same shop replaces it. The data fields `last_confirmed` and `confirmations` are reserved for shared records in Product 2 and are not read or written by this plan.
- O22 Chips: 出口 lists the exits; 廁所 lists kind toilets; 吃的 lists restaurant, fast_food, pub, bar; 咖啡 lists cafe; 藥妝 lists pharmacy, chemist, cosmetics; 找店 lists every shop. The text filter narrows whatever list the chosen chip shows; with no chip chosen it searches shops and exits.
- O23 "Nearest landmark" in O9 is the `landmark.ja` of the exit's `nearest_node`; if two same-named exits still read the same, "（1）" and "（2）" are added in data order.
- O24 "Self-check" in O2 and O5 means the existing `selfCheck()` function that runs on page load; a failed check is a console error and the page still runs. "The three route checks" in O8 are `test_route_m`, `test_route_no_stairs_m` and `test_route_step_free_m` in the data file's `checks`; each must be 276.
- O25 Where the counters are: "店家圖鑑 n / T" is under the view beside the copy button; "梅田 B1 已確認 n / T" is in the top corner of the view and follows the floor the camera is on (B1 or B2); it is hidden on the ground floor.
- O26 Pass checks for O12: the prompt's live region text changes only when the instruction text (without the metres) changes; every button, switch and chip measures at least 44 by 44 CSS px; Tab shows a visible ring on each control; the view height is set in `dvh` with a `vh` fallback; with `prefers-reduced-motion: reduce` nothing moves until a button is pressed and "一路走到底" jumps to the end without animation; the look buttons turn the view 30 degrees per press.
- O27 O10 is a smoke test and the owner's manual step, not a build requirement: the owner watches 5 arrivals at a reachable shop, on site or off, and at least 1 ends with a tap on any of the three answers. It does not show that travellers will confirm unprompted.
- O28 Success criterion 2 (5 walks on site) and the exit-name check are verified at the owner's next visit; finishing the build does not depend on them. Success criterion 3 is measured on the owner's phone over the home network and is part of finishing. If it is under 30 frames per second: first cap the pixel ratio at 1, then draw only the 40 nearest signs.
- O29 During the phone test the page is served over plain http, so the text-area form of the copy button is the main path there and is the form that gets tested on the phone.
- O30 The OpenStreetMap dump is not stored in the repository. To regenerate: the `curl` command and the run command in the docstring at the top of `tools/extract_corridor.py`.
- O31 UC1 is decided by the owner at the final gate, which comes before any code change.
- O32 Toilets, replacing parts of O4, O6, O8, O15, O17 and O22: `tools/extract_corridor.py` exports every toilet with a negative level; a nameless one is named "トイレ". With the dump of 2026-12-03 that is 9 toilets, 6 of them within 40 m of a mapped path. Wherever these requirements say "shop" for fog, counters, T, confirm answers, "店家圖鑑" or the 找店 chip, kind `toilets` is excluded. Arriving at a toilet shows the arrival sentence and no confirm answers. With no chip chosen the text filter searches shops, toilets and exits.
- O33 After a stored answer the panel closes, both counters update and the shop's picture updates. When the destination already has a record, the panel shows "你上次答：店在這裡" or "你上次答：店不在這裡" above the three answers.
- O34 A stored value that is valid JSON but not a plain object (null, an array, a string, a number) is treated as empty.
- O35 The text list of steps and the walk controls stay, below the question.
- O36 On load: the start is "梅田駅 南改札付近"; the destination is "青山フラワーマーケット" (pixel image, 7 m from a mapped path), named by a constant in the code; the route is drawn and nothing moves until "開始走" is pressed; the question field is empty. Superseded 2026-12-08: no destination on load, see "Map-first home".
- O37 `.gitignore` also lists `osm.json`. The dump of 2026-12-03 is kept as `osm.json` in the project folder, not committed. The numbers in O6, O8, O16 and O32 (124, 80, 44, 276, 9, 6) hold with that dump; the extractor is run on that file for this change, not on a fresh download.
- O38 Success criterion 4, replacing its text in the plan and O10: the owner watches 5 arrivals at a reachable shop, on site or off; it passes when at least 1 ends with a tap on any of the three answers. O27's limits apply. O14's superseded list includes the criterion text and O10.
- O39 The second half of O2's test uses a reachable shop that is not the destination: its picture is the unconfirmed one before a 對 record and the normal one right after.
- O40 If the owner keeps the gate at UC1: build only B, O8, O11 and the audit fixes in O12 and O26 (the default route then ends at "東梅田駅"); A, C and the counters wait for the Success Line. If the owner lifts or rewrites the gate: build everything in O1's order. O13 is reworded: the design doc's Success Line is suspended pending UC1, because its test needs the floor plan the owner dropped.
- O41 Floor counter text: "梅田 B1 已確認 n / T" on B1 and "梅田 B2 已確認 n / T" on B2, each counting shops whose `floor` field is that floor. With the 2026-12-03 dump T is 80 and 44.
- O42 Screen readers: `#hud` loses `aria-live`; a visually hidden live region holds the instruction without the metres (for example "左轉（出口6-71）") and is rewritten only when that string changes.
- O43 Frame rate method: opening the page with `?fps` in the address shows the average frames per second of the last walk; the phone is the owner's phone (this replaces "mid-range phone"). If both fallbacks in O28 still give under 30, the build is not finished: the number is reported to the owner, who decides.
- O44 "This file" in O11 is `PLAN.md` in the project folder.
- O45 Storage functions take the storage key as a parameter. `selfCheck()` uses the key `umeda.confirm.selfcheck` and removes it afterwards; it never reads or writes `umeda.confirm.v1`.
- O46 "Reachable shop", replacing the definition in O3, O6, O15, O17, O32 and O41: `off_path_m <= 40`, kind not `toilets`, and the shop's `floor` equals the floor of its `nearest_node`. With the 2026-12-03 dump that is 79 shops, all on B1 (45 of the 124 within 40 m sit on another floor than the path's end, where the page already says the way up or down is not mapped). T is 79 for both counters. This replaces 124, 80 and 44 in O6, O16, O37 and O41. A shop within 40 m on another floor is treated like a far shop: the existing arrival sentence, no confirm answers, no fog.
- O47 The floor counter exists for B1 only and is hidden on any other floor. This replaces the B2 part of O25 and O41.
- O48 Same-named destinations: a shop whose label (name plus floor) equals another's also shows the `landmark.ja` of its `nearest_node`; labels still equal get "（1）", "（2）" in data order. Same-named exits get "（1）", "（2）" only; this replaces the landmark rule in O9 and O23.
- O49 With no chip chosen the destination filter searches shops, toilets, exits and the two stations.
- O50 Start picker: a second line under the destination question, labelled "從哪裡出發？", with its own text filter over exits and the two stations; it starts at "梅田駅 南改札付近".
- O51 "開始走" is the existing play button: it reads "開始走" while the walk is at 0 metres, and "一路走到底" or "停" afterwards as today. "上一段", "下一段" and the slider work at any time. With `prefers-reduced-motion: reduce`, "開始走", "一路走到底" and "下一段" each jump to the next route point without animation; this replaces "jumps to the end" in O26.
- O52 The announced string, replacing the example in O42: the action plus the landmark, with no distance, no "現在" and no floor prefix, for example "左轉（出口6-71）", "下樓梯到 B2", "到達". It is rewritten only when it differs from the last announced string.
- O53 The storage and picture checks of O2, O5 and O39 run after the data has loaded and use a made-up shop object, not a real shop.
- O54 The arrival panel opens every time the walk reaches the end, including after "只是先看看" or a stored answer.
- O55 When storage is unavailable the three answers are hidden and only "這台裝置存不了紀錄" is shown; the copy button gives `{}`. With storage available and no records it also gives `{}`.
- O56 UC1 keep-gate branch, adding to O40: the `?fps` readout and the frame-rate measurement are built in both branches; the default-route item of O12 is the one audit fix not built (the route ends at "東梅田駅"); A and C then wait for a reader test the owner rewrites for the first-person view, since the original cannot be run.
- O57 The first commit is made only after the restore-point comment is removed from line 1 of `PLAN.md`. `git init` itself may come earlier.
- O58 The frame-rate reading on the owner's phone is the owner's manual step. The build is "finished, pending the owner's reading" when everything else passes.
- O59 Success criterion 4, replacing the pass rule in O27 and O38: it passes when at least 1 of the 5 watched arrivals ends with one of the two stored answers; "只是先看看" does not count.
- O60 Beside "無樓梯" and beside each switch result the page shows "依 OpenStreetMap，尚未現場確認" until the on-site check. Step-free routes are first on the on-site checklist.
- O61 After the final gate and before the build, the accepted requirements are folded into the plan body so that no O line replaces another.
- O62 The page keeps showing the OpenStreetMap attribution it shows today, and the data file keeps its `licence` block.
- O63 The frame-rate reading names the phone model. A second reading is taken on the desktop with the browser's CPU throttle at 4 times slower.
- O64 The copy button also falls back to the text area when the clipboard write is refused, not only when the API is missing.
- O65 Every name from the data file is put into the page as text, never as markup. Beside the copy button the page says the records stay on this device.
- O66 Each write reads the stored records again first, so an answer given in another tab is not lost.
- O67 The arrival panel closes when the destination or the start changes, and when the slider leaves the end.
- O68 `nextMove` returns the action and the landmark as separate fields; the prompt text and the announced string are both built from that one result.
- O69 A failed self-check also shows "自我檢查沒過" in the credit line at the bottom of the page.
<!-- /autoplan-accepted:ceo -->

### Design review, Step 0 (2026-12-03, /autoplan)

- 0A. Initial rating: 4/10. The plan is exact about data rules, storage and tests. It does not say where anything sits on a phone screen, what the visitor sees before the data arrives, or what the result list looks like. A 10 for this plan: one layout with numbers for each of the six states (loading, planning, searching, ready, walking, arrived), every state's text written out, and a rule for each case where the data cannot take the traveller to the door.
- 0B. DESIGN.md: none. No design system exists. `/design-consultation` is the way to make one; this review uses the page's existing styles and universal principles.
- 0C. Existing patterns to reuse (all in `index.html`): page colours `#fafaf7` and `#1c1c1c`; the view's dark `#2b2f36`; floor badges `.floor` with one colour per floor (B1 `#8a6d1d`, B2 `#2f5d9b`, ground `#2f7d43`); the prompt bar `#hud` laid over the view; the three-button `#walkbar`; the slider `#pos`; the red `.none` box for "no route"; `.note` for small text; `SPRITES` and `signImage` for shop pictures.
- 0D. Focus: all seven passes (auto-decided, P1).
- Prior audit: the design audit of the prototype (C+, 14 findings). Its items on touch targets, focus ring, `dvh`, reduced motion and the live region are already in O12, O26, O42, O51 and O52. Its entry finding (a form before the view) is section B of the plan.
- Mockups: none generated. The designer tool is installed, but its comparison board needs the owner to pick a variant while the run is going, and this run asks the owner once, at the final gate. The layouts below are text wireframes.
- Design doc wireframe: the approved design doc has no `Wireframe:` line.
- Classifier (Pass 4): OPERATE. The visitor is finishing a task (get to a place). App UI rules apply.

### Design review, dual voices

CODEX SAYS (design, UX challenge): unavailable. The project is not a git repository, so the outside reviewer cannot start (`git rev-parse` fails: "fatal: not a git repository"). `outside_status: unavailable`. This is missing coverage, not a clean result.

CLAUDE SUBAGENT (design, independent review): completed. Input hash matched the snapshot (7425070a…). 25 findings: 3 critical, 10 high, 12 medium.

| # | Finding | Severity | Disposition |
|---|---------|----------|-------------|
| F1 | Walk controls sit below the question; view and "下一段" cannot be seen together | critical | Accepted: two layouts (O70) |
| F2 | On load the prompt bar gives a turn for a route nobody chose; criterion 1 passes with no action | high | Accepted: O72, O73. Taste D6, D7 |
| F3 | Start defaults silently to an estimated point | high | Accepted: O74 |
| F4 | Game counter in the view corner; floor has no visual rule | high | Accepted: O72 (floor badge), O82 (counter leaves the view) |
| F5 | Two counters always show the same number | medium | Accepted: O82 |
| F6 | Copy button is a research tool shown as normal UI | medium | Accepted: O83 |
| F7 | No loading state, no retry | high | Accepted: O78 |
| F8 | Result list unspecified | high | Accepted: O75 |
| F9 | Filter cannot match Chinese typing; all 367 names are Japanese only (checked) | high | Accepted: O77 |
| F10 | Arrival panel has no close control in two states | medium | Accepted: O79 |
| F11 | No success state after an answer | high | Accepted: O80 |
| F12 | A "no" answer is not drawn | medium | Deferred (NOT in scope): the panel already shows the earlier answer (O33) |
| F13 | Mid-walk changes and look limits unspecified | medium | Accepted: O85, O86 |
| F14 | Landscape and short screens | medium | Accepted in part: O91 (nothing is cut off); a landscape layout is deferred |
| F15 | 288 of 367 shops (78%) end with "the path stops here"; the traveller learns it only at the end | critical | Accepted: O75, O76 |
| F16 | "找到了" is claimed before the question; labels are long | high | Accepted: O79. Taste D8 |
| F17 | Panel flickers when the slider is moved near the end | medium | Accepted: O81 |
| F18 | One button carries three labels | medium | Accepted: O71, O87 |
| F19 | No layout specified for any screen | high | Accepted: wireframes in Pass 1, O70 |
| F20 | The plan is override lines on a superseded body | medium | Already O61: fold after the gate, before the build |
| F21 | Fog styling reads backwards: the 79 best-located shops look least reliable | critical | USER CHALLENGE UC2 (O89). Not auto-decided |
| F22 | Left and right may be wrong and the view shows them as fact | high | Accepted in part: one caveat line (O84). Drawing uncertain shops overhead is deferred: the data has no field that says which shops are uncertain |
| F23 | Where "開始走" lives is ambiguous | medium | Accepted: O70, O71 |
| F24 | "圖鑑" promises a gallery that does not exist | medium | Accepted in part: the counter is hidden at 0 (O82). The name stays. Taste D9 |
| F25 | The OpenStreetMap caveat is repeated three times | medium | Accepted: O84 |

Checked against the data on 2026-12-03: `zh-Hant` is empty for 367 of 367 shops; the largest `off_path_m` is 98; 243 shops are further than 40 m.

```
DESIGN OUTSIDE VOICES — LITMUS SCORECARD:
  Check                                    Claude  Codex  Consensus
  1. Brand unmistakable in first screen?   NO      N/A    N/A
  2. One strong visual anchor?             YES     N/A    N/A
  3. Scannable by headlines only?          NO      N/A    N/A
  4. Each section has one job?             NO      N/A    N/A
  5. Cards actually necessary?             YES     N/A    N/A
  6. Motion improves hierarchy?            YES     N/A    N/A
  7. Premium without decorative shadows?   YES     N/A    N/A
  Hard rejections triggered:               none    N/A    N/A
```

Evidence. 1: the page title is "梅田地下街導航（原型）" in 18 px; nothing else names the product (acceptable for a prototype; not changed). 2: the first-person view. 3: before this review the page had no headings between the view and the footer; O70 gives each block one visible label. 4: the old page mixed route planning and walking in one scroll; O70 splits them. 5: the page uses no cards. 6: the only motion is the walk itself. 7: the page has no shadows.

### Design review, Pass 1: information architecture (3/10 → 8/10)

Gap: no screen had an order. With the view at 58vh and O35 placing the walk controls below the question, the view and "下一段" could not be on one phone screen.

Plan layout (before "開始走"), 375 px wide. Superseded 2026-12-08 by the map-first home (section 5, "Map-first home"); kept as the record of the first design:

```
┌─────────────────────────────────────┐
│ 梅田地下街導航（原型）        18 px │
│ ┌─────────────────────────────────┐ │
│ │ [B1] 示範路線                   │ │  prompt bar, over the view
│ │                                 │ │
│ │      first-person view          │ │  38dvh, min 220 px
│ └─────────────────────────────────┘ │
│ 你想去哪？                          │  label
│ [ 店名（照招牌上的字）          ]  │  field, 44 px
│ [出口][廁所][吃的][咖啡]            │  chips, 44 px, wrap
│ [藥妝][找店]                        │
│ (result rows appear here)           │
│ 從哪裡出發？ [梅田駅 南改札付近 ]  │
│ ☐ 避開樓梯   ☐ 完全無階梯          │
│ 路線、樓梯和店的左右…尚未現場確認  │  one caveat line, 13 px
│ 從 梅田駅 南改札付近 出發・約 280 m│  summary line
│ [          開始走          ]        │  primary, full width, 48 px
│ 1. …  2. …                          │  step list
│ credit                              │
└─────────────────────────────────────┘
```

Walk layout (after "開始走"):

```
┌─────────────────────────────────────┐
│ 梅田地下街導航（原型）              │
│ ┌─────────────────────────────────┐ │
│ │ [B1] ↰ 111 公尺後左轉           │ │  prompt bar
│ │                                 │ │
│ │      first-person view          │ │  56dvh, min 280 px
│ │                                 │ │
│ └─────────────────────────────────┘ │
│ → 青山フラワーマーケット    [改]   │  one line, 44 px
│ [◀ 上一段][   停   ][下一段 ▶]     │  48 px
│ [↶ 看左邊]           [看右邊 ↷]    │  44 px
│ ──────────●──────────               │  slider
│ (arrival panel appears here)        │
│ 1. …  2. …                          │  step list
│ 店家圖鑑 3 / 79 (only when n ≥ 1)   │
│ ▸ 測試用：我的確認紀錄              │  closed disclosure
│ credit                              │
└─────────────────────────────────────┘
```

Order of attention. Plan layout: 1 the view (it shows what the product is), 2 the question, 3 "開始走". Walk layout: 1 the prompt bar, 2 the view, 3 "下一段". If only three things fit: prompt, view, "下一段".

Navigation: plan → ("開始走") → walk → ("改", or a change of destination, start or switch) → plan. Arrival is a state of the walk layout, not a third screen.

Size check at 375 by 553 CSS px (a small phone with the browser bar showing). Walk layout: title 35 + view 310 + line 44 + buttons 48 + gaps 36 = 473, under 553. Plan layout: title 35 + view 220 + label and field 76 + two chip rows 104 = 435, under 553.

### Design review, Pass 2: interaction states (5/10 → 9/10)

| Feature | Loading | Empty | Error | Success | Partial |
|---|---|---|---|---|---|
| Data file | Prompt bar "載入地圖中…"; field, chips and "開始走" disabled | n/a | "資料檔讀不到。" plus a "重試" button that reloads the page | The map round the start is drawn; prompt bar "你想去哪？在下面選" (before 2026-12-08: the demo route and "示範路線") | n/a |
| Destination filter | n/a | "找不到。店名是招牌上的字（日文）；也可以點上面的分類。" | n/a | The field shows the chosen label; the list closes | More than 30 matches: 30 rows, then "還有 N 個，再打幾個字" |
| Result row | n/a | n/a | n/a | Picture, name, floor badge | Far shop: "只到附近・還差 N 公尺". Other floor: "只到附近・店在 B2" |
| Route | n/a | Start equals destination: existing sentence, "開始走" disabled | No route under the switches: existing sentence in the `.none` box, "開始走" disabled | Summary line; "開始走" enabled | Far shop: the summary line repeats the row's note |
| Walk | n/a | n/a | n/a | Prompt per turn | Reduced motion: no auto-walk; "下一段" is the main button |
| Arrival, reachable shop | n/a | No earlier answer: question and three answers | Storage unavailable: "這台裝置存不了紀錄" and "關閉" | "已記下。" plus the counter, "關閉" | Earlier answer: "你上次答：…" above the answers |
| Arrival, anything else | n/a | n/a | n/a | "到了：{name}" and "關閉" | Far shop: the existing sentence (O20) and "關閉" |
| Copy records | n/a | Gives `{}` | Clipboard refused: text area | "已複製" for as long as the disclosure stays open | n/a |
| Self-check | n/a | n/a | "自我檢查沒過" in the credit line (O69) | nothing shown | n/a |

### Design review, Pass 3: user journey (4/10 → 8/10)

| Step | User does | User feels | Plan specifies |
|---|---|---|---|
| 1 | Opens the page underground, weak signal | Lost, in a hurry | "載入地圖中…" at once (O78) |
| 2 | Sees a corridor and "你想去哪？" | "This shows the place I am in" | View first, question second (O70); no turn text for a route they did not pick (O72) |
| 3 | Taps a chip, for example 廁所 | Relief: no typing | Chips are the main path (O77) |
| 4 | Reads the rows | Wants to know if it will work | Reachable first; far shops say so before the choice (O75, O76) |
| 5 | Checks the start | Doubt: "it thinks I am somewhere else" | The summary line names the start; the default says it is an estimate (O74) |
| 6 | Presses "開始走" | Commitment | One primary button; the page changes to the walk layout (O70) |
| 7 | Follows turn by turn | Confidence, or doubt at each junction | Prompt, view and "下一段" on one screen; one caveat line told them the data is unchecked (O84) |
| 8 | Arrives | Wants a clear end | "到了：{name}" and one question (O79) |
| 9 | Answers | Wants the tap to matter | "已記下。" and the counter (O80) |
| 10 | The shop is not there | Stranded | "換個目的地" goes back to the question (O80) |

Time horizons. First 5 seconds: the corridor view and one question. First 5 minutes: one route walked with the prompt always in sight. Long term: not covered by this plan; the counter is the only thing that carries over between visits, and it is hidden until the first answer.

Where it still breaks: step 7. Nothing has been checked on site, so a wrong turn instruction is possible and the page cannot know. That is the on-site checklist, not a design fix.

### Design review, Pass 4: AI slop risk (6/10 → 8/10)

Hard rejections: none apply. The first screen is a first-person corridor, not a card grid or a hero; there is no carousel and no stacked cards.

App UI rules. Calm surface: two surface colours and the dark view. Few colours: no new colour is added (O88). Utility copy: every string is orientation, status or action. Cards: none.

Blacklist item 11 (system font as the main face) applies and is kept on purpose: the owner's rule is a light page that opens fast on a phone, and a Chinese and Japanese web font is megabytes. This is recorded in O88 so it is a decision, not a default.

Browser surfaces: the focus ring is specified (O88). Selection colour, caret and scrollbars are left at browser defaults (NOT in scope).

Vague text made specific: "the sign large" is now 96 by 96 CSS px with `image-rendering: pixelated` (O79); "a counter on the page" has a place and a rule (O82); "six category chips" have a size, a wrap rule and a selected state (O92).

### Design review, Pass 5: design system (2/10 → 7/10)

No DESIGN.md. The plan named no colour, size or spacing. O88 lists the colours the page already uses as CSS variables and adds none. Sizes: body 16 px, prompt bar 18 px bold, small notes 13 px, controls 44 px high (walk buttons and "開始走" 48 px). New components and their fit: chip (a button with `aria-pressed`), result row (a button), arrival panel (a plain block, same border radius as the view), disclosure (native `details`). It stays at 7 because there is still no written design system; `/design-consultation` would make one and is not part of this plan.

### Design review, Pass 6: responsive and accessibility (6/10 → 8/10)

Already in the plan: 44 px targets, focus ring, `dvh` with a `vh` fallback, reduced motion, look buttons, a hidden live region with the action and the landmark (O12, O26, O42, O51, O52).

Added: the layouts are designed for a phone held upright, 320 to 430 px wide; wider screens keep the existing `max-width: 860px` column. Rotated phones: nothing is cut off and every control is reachable by scrolling (O91); a layout for them is deferred. Keyboard and screen reader rules for the new parts are in O93. All text keeps a contrast of 4.5 to 1 or better (O88).

### Design review, Pass 7: unresolved decisions

| Decision | If deferred, what happens |
|---|---|
| UC2: unconfirmed shops grey with "?" (O2), or confirmed shops get a "✓" and the rest stay normal | The build follows O2; the 79 best-located shops look the least reliable |
| D6: a labelled demo route on load, or no route until the visitor picks one | Demo route is built; replaced on 2026-12-08 by no route until a pick (map-first home) |
| D7: target for criterion 1 (30 seconds, 3 taps) | The 30-second figure is an estimate nobody measured |
| D8: short answer labels 「在」「不在」「我不在現場」 or the long ones from O3 | Short labels are built |
| D9: the name 「店家圖鑑」 for a counter with no list behind it | The name stays |

Resolved in this phase: 21 (O70 to O88, O90 to O93, less the ones above). Deferred to the gate: UC2 and D6 to D9.

### Design review, required outputs

NOT in scope (design):
- Generated mockups: the comparison board needs the owner during the run.
- A hint for which way a far shop lies from the end of the path: left and right are not reliable in the data.
- Drawing a shop the device answered 「不在」 for: the panel already shows the earlier answer.
- Metres from the start in each result row: needs a route per row.
- A layout for rotated phones.
- A web font; themed selection colour, caret and scrollbars.
- A list behind 「店家圖鑑」.
- A written design system (DESIGN.md).
- Drawing shops of uncertain side overhead: the data has no such field.

What already exists: see 0C above.

TODOS.md: two design items proposed for the final gate, with the CEO items: a layout for rotated phones; a list behind 「店家圖鑑」. Nothing is written to TODOS.md before the gate.

Implementation tasks (design):

- [ ] **TD1 (P1, human: ~3h / CC: ~20min)** — index.html — Two layouts: plan and walk (O70, O71, O86, O87)
  - Surfaced by: Pass 1, F1, F18, F23
  - Files: index.html
  - Verify: at 375 by 553 the view, prompt bar and three walk buttons are in the viewport in walk layout
- [ ] **TD2 (P1, human: ~3h / CC: ~20min)** — index.html — Result list with reach notes, chips, filter texts (O75, O76, O77, O92)
  - Surfaced by: Pass 2, F8, F9, F15
  - Files: index.html
  - Verify: self-check asserts a far shop's row carries its note and reachable rows come first
- [ ] **TD3 (P1, human: ~1h / CC: ~10min)** — index.html — Loading, retry, prompt bar per state, floor badge, summary line, one caveat line (O72, O74, O78, O84)
  - Surfaced by: Pass 2, F2, F3, F4, F7, F25
  - Files: index.html
  - Verify: with the data file renamed, the page shows the error and "重試"
- [ ] **TD4 (P2, human: ~2h / CC: ~15min)** — index.html — Arrival panel form, wording, after-answer state, open rule (O79, O80, O81); only when A is built
  - Surfaced by: Pass 3, F10, F11, F16, F17
  - Files: index.html
  - Verify: every panel state has "關閉"; moving the slider to the end and back does not open the panel twice
- [ ] **TD5 (P2, human: ~1h / CC: ~10min)** — index.html — One counter hidden at 0; copy button in a disclosure (O82, O83); only when A is built
  - Surfaced by: Pass 1, F5, F6, F24
  - Files: index.html
  - Verify: with no records the counter is absent
- [ ] **TD6 (P2, human: ~1h / CC: ~10min)** — index.html — Colour variables, focus ring, look limits, rotated phones, keyboard and screen reader rules (O85, O88, O91, O93)
  - Surfaced by: Pass 5, Pass 6, F13, F14
  - Files: index.html
  - Verify: Tab reaches every control with a visible ring; three presses of a look button stop at 60 degrees

Effort assumes feature work at about 10 times faster with the agent; the page is one file with no build step.

### Design review, completion summary

```
  +====================================================================+
  |         DESIGN PLAN REVIEW — COMPLETION SUMMARY                    |
  +====================================================================+
  | System Audit         | no DESIGN.md; UI scope: one page, 6 states  |
  | Step 0               | 4/10; all 7 passes                          |
  | Pass 1  (Info Arch)  | 3/10 → 8/10 after fixes                     |
  | Pass 2  (States)     | 5/10 → 9/10 after fixes                     |
  | Pass 3  (Journey)    | 4/10 → 8/10 after fixes                     |
  | Pass 4  (AI Slop)    | 6/10 → 8/10 after fixes                     |
  | Pass 5  (Design Sys) | 2/10 → 7/10 after fixes                     |
  | Pass 6  (Responsive) | 6/10 → 8/10 after fixes                     |
  | Pass 7  (Decisions)  | 21 resolved, 5 deferred to the gate         |
  +--------------------------------------------------------------------+
  | NOT in scope         | written (9 items)                           |
  | What already exists  | written                                     |
  | TODOS.md updates     | 2 items proposed                            |
  | Approved Mockups     | 0 generated, 0 approved                     |
  | Decisions made       | 23 added to plan (O70 to O88, O90 to O93)   |
  | Decisions deferred   | 5 (UC2, D6, D7, D8, D9)                     |
  | Overall design score | 2/10 → 7/10                                 |
  +====================================================================+
```

Below 8: Pass 5, because no design system exists. Outside coverage for this phase: unavailable.

<!-- autoplan-accepted:design -->
- O70 Two layouts on the one page. Plan layout, from load until "開始走" is pressed: title; the view at 38dvh (minimum 220 px) with the prompt bar over it; the label "你想去哪？" and the destination field; the chips; the result rows; the start line "從哪裡出發？"; the two switches; one caveat line (O84); the summary line (O74); "開始走" at full width and 48 px high; the step list; the credit line. Walk layout, from "開始走" until O86 ends it: title; the view at 56dvh (minimum 280 px) with the prompt bar over it; one line "→ {destination label}" with a "改" button; "上一段", the play button and "下一段", each 48 px high; the look buttons; the slider; the arrival panel when it is open; the step list; the counter and the records disclosure when A is built; the credit line. This replaces O35 and the placement in O25. Check: at 375 by 553 CSS px the view, the prompt bar and the three walk buttons are inside the viewport in the walk layout, and the view, the field and the chips are inside it in the plan layout. Superseded 2026-12-08 for the plan layout: a full-screen map with the rest in a panel over it, see "Map-first home".
- O71 The play button's label: "開始走" at 0 metres in the plan layout; "停" while the walk is moving; "繼續走" when stopped between the start and the end; "從頭再走" at the end. "一路走到底" is no longer used. This replaces the labels in O51.
- O72 The prompt bar. While the data loads: "載入地圖中…". Plan layout: the floor badge and "示範路線" while the destination is the one set on load, otherwise the floor badge and "到 {destination name}"; no turn instruction. Walk layout: the floor badge and the turn instruction as today. The floor badge is the existing `.floor` element with its colour per floor (B1, B2, 地面); it replaces the "B1｜" text prefix and is shown in both layouts. This replaces the prompt part of O36. Superseded 2026-12-08: with no destination the plan prompt is "你想去哪？在下面選", see "Map-first home".
- O73 Success criterion 1, replacing its text in the plan: a first-time visitor on a phone gets from opening the page to pressing "開始走" on a destination they chose, with the start left as it is, in at most 3 taps and without reading instructions; the time is recorded, and the target is 30 seconds. The 30-second figure is an estimate (taste decision D7).
- O74 The summary line reads "從 {start name} 出發・約 N 公尺", then "・無樓梯" when O18 allows it, then the note from O76 when the destination has one. While the start is "梅田駅 南改札付近" the start line shows "（估計位置）" after the name.
- O75 Result rows. They appear under the chips when a chip is chosen or the field holds text. Each row is a button at least 44 px high with the picture, the name, the floor badge and the note from O76 if any. Order: reachable shops, toilets, exits and stations first, then the others; inside each group, data order. At most 30 rows; when more match, a last line says "還有 N 個，再打幾個字". Choosing a row puts its label in the field, closes the list and draws the route. Emptying the field or pressing the chosen chip again clears the list. When the field gets focus the page scrolls so the field is at the top of the screen. Check: a self-check asserts that reachable rows come before far rows.
- O76 Reach notes, shown in the result row, in the summary line and at arrival. A shop further than 40 m from a mapped path: "只到附近・還差 N 公尺", N being `off_path_m`. A shop within 40 m on another floor than its `nearest_node`: "只到附近・店在 {floor}". These shops stay selectable. Check: a self-check asserts the note for one made-up far shop and one made-up other-floor shop.
- O77 The destination field's placeholder is "店名（照招牌上的字）". The no-match sentence, replacing the one in O19: "找不到。店名是招牌上的字（日文）；也可以點上面的分類。".
- O78 Loading and load failure. Until the data file has loaded, the field, the chips, the start line, the switches and "開始走" are disabled. When it fails to load, the page shows the existing "資料檔讀不到。" and a "重試" button that reloads the page.
- O79 The arrival panel is a block under the slider, not a layer over the view. Reachable shop: the shop's picture at 96 by 96 CSS px with `image-rendering: pixelated`; the heading "到了：{name}"; the question "店在這裡嗎？"; three buttons of equal width, 「在」「不在」「我不在現場」; and "關閉". 「在」 and 「不在」 are stored as "yes" and "no"; 「我不在現場」 stores nothing and closes the panel. Any other destination: the heading "到了：{name}", the reach note or the sentence of O20 when it applies, and "關閉". Storage unavailable: the heading, "這台裝置存不了紀錄" and "關閉". This replaces "找到了" and the three labels in O3, and the close rule in O55 (taste decision D8).
- O80 After 「在」: the panel's content becomes "已記下。店家圖鑑 n / T" and "關閉". After 「不在」: "已記下，謝謝。", a "換個目的地" button that returns to the plan layout with focus in the destination field, and "關閉". This replaces "the panel closes" in O33; the counter and picture updates of O33 stay.
- O81 The panel opens when the position reaches the end through the play button or "下一段", or when the slider is let go at the end. It does not open while the slider is being dragged. This narrows O54; O67 stays.
- O82 One counter: "店家圖鑑 n / T", shown under the step list only when n is 1 or more. The counter in the view ("梅田 B1 已確認 n / T") is not built. This replaces O25, O41 and O47 and the second counter in O6 (taste decision D9 covers the name).
- O83 The copy button sits inside a closed native `details` element labelled "測試用：我的確認紀錄", above the credit line, with the sentence that records stay on this device (O65). After a successful copy the button's text is "已複製" until the disclosure is closed.
- O84 One caveat line under the switches, 13 px: "路線、樓梯和店的左右位置都依 OpenStreetMap，尚未現場確認。". This replaces the repeated text of O60; the on-site order in O60 stays.
- O85 Looking left or right, by button or by dragging, stops at 60 degrees each way and returns to straight ahead at the next move ("上一段", "下一段", the play button or the slider).
- O86 Changing the destination, the start or a switch, or pressing "改", sets the position to 0 metres, stops the walk and shows the plan layout. "改" also puts focus in the destination field.
- O87 With `prefers-reduced-motion: reduce` the play button is not shown in the walk layout and "下一段" is the main button; "開始走" shows the walk layout and stays at 0 metres. This replaces the play-button part of O51.
- O88 Colours are CSS variables on `:root`, holding only the values the page uses today: page `#fafaf7`, text `#1c1c1c`, small text `#555`, view `#2b2f36`, error box `#ffe1dc`, and the three floor colours. No colour is added. The main button and a chosen chip are text colour with white text. The focus ring is 3 px solid in the text colour with a 2 px offset. All text has a contrast of at least 4.5 to 1. The font stays `system-ui`, on purpose: a Chinese and Japanese web font would break the owner's rule of a light page.
- O89 User Challenge UC2, decided by the owner at the final gate: how a shop's confirmed state is drawn. Until then O2 and O15 stand. The other choice: a reachable shop with a 「在」 record gets a white "✓" on a text-colour badge at the corner of its sign, and every other shop is drawn normally; then the grey tint, the "?" badge, the destination exception in O2 and all of O15 are not built, and the test in O39 checks that the badge appears right after a record is written.
- O90 Under the keep-gate branch of UC1 (O40, O56): O70 to O78, O84 to O88 and O91 to O93 are built; O79 to O83 and O89 wait with A and C. Arriving then shows the heading "到了：{name}", the reach note when there is one, and "關閉".
- O91 The layouts are designed for a phone held upright, 320 to 430 CSS px wide. On a rotated phone nothing is cut off and every control can be reached by scrolling. Check: at 667 by 375 every control can be scrolled into view.
- O92 Chips are buttons 44 px high that wrap onto more rows; they do not scroll sideways. A chosen chip has `aria-pressed="true"` and the colours of O88; pressing it again clears it. One chip at most is chosen.
- O93 Keyboard and screen readers for the new parts. Result rows, chips, "改", "關閉" and "重試" are `button` elements. The arrival panel has a heading, and focus moves to that heading when the panel opens. "已記下。", "已複製" and the no-match sentence are written to the hidden live region of O42. A change of layout moves focus only as O80 and O86 say.
- O94 At arrival, replacing "at arrival" in O76 and the middle clause of O79: a far shop shows the sentence of O20, and a shop on another floor shows the page's existing floor sentence. The short notes of O76 are used in the result row and the summary line only.
<!-- /autoplan-accepted:design -->

### Phase 2.5 (DX review): skipped

Skipped: no developer-facing scope. The scope check on the owner's original input gave `dxRequired: false`. A second run of the keyword check on the amended plan matches 7 words ("clipboard API", "`curl` command", "no library", "action"); all 7 come from requirement lines the reviews added, and the product has no interface for developers, so the first result stands.

### Eng review, Step 0: scope challenge (2026-12-04, /autoplan)

Code read for this review: `index.html` lines 54 to 421 (all script), `tools/extract_corridor.py` lines 1 to 40, 120 to 175 and 196 to 235, and the data file's keys and `checks`.

What already solves each sub-problem:

| Sub-problem | Existing code | Reuse |
|---|---|---|
| Route between two places | `findRoute` (index.html:61) | unchanged |
| Step list | `describe` (index.html:85), `update` (index.html:346) | unchanged; `update` loses the `select` reading |
| Turn prompt | `nextMove` (index.html:199) | returns fields (O68) |
| Shop picture | `signImage` and `signCache` (index.html:218) | unchanged; state is drawn over it (O95) |
| Floor badge | `.floor` classes (index.html:16) | reused in the prompt bar (O72) |
| Far-shop and other-floor sentences | `shopNear` (index.html:375) | unchanged at arrival (O94) |
| Place lists | `groups` (index.html:382), sorted by `byName` | become the result rows (O113) |
| Checks on load | `selfCheck` (index.html:109) | extended (O108) |
| Reference integrity in the data | asserts in the extractor (extract_corridor.py:203 to 205) | already present |

Minimum change: everything is in `index.html`; the extractor gets the toilet export and two more checks. Nothing here can be dropped without dropping an accepted requirement.

Complexity check: 6 files touched (`index.html`, `tools/extract_corridor.py`, `data/umeda-underground.json` regenerated, `.gitignore` new, `PLAN.md`, `TODOS.md` new), 1 file removed, 0 new classes or services. Under the limit of 8 files and 2 classes; the complexity questions are skipped.

Search check: no new architectural pattern, infrastructure or concurrency. Browser features used are standard and need no library: `localStorage`, `navigator.clipboard`, `matchMedia`, `dvh`, `scrollIntoView`, `String.prototype.normalize`, `details`. [Layer 1]

TODOS cross-reference: no `TODOS.md` exists. Distribution check: no build and no publish step; hosting is deferred (E6).

Scope Challenge result: scope accepted as-is. Findings from this step:

- [INFORMATIONAL] (confidence: 9/10) tools/extract_corridor.py:162 — `named = [(p["name"]["ja"], …) for p in shops + exits]`: once nameless toilets are exported as "トイレ" they also become node landmarks, so turn prompts can read "左轉（トイレ）". Accepted as intended (O115).
- [INFORMATIONAL] (confidence: 9/10) tools/extract_corridor.py:33 — `if tags["highway"] != "steps": return "flat"`: any path that is not tagged as steps is flat, so "完全無階梯" is only as good as the tagging. The caveat line (O84) covers it; step-free routes stay first on the on-site checklist (O60).

Reality rows:

REALITY: premise-table finding 8 premises checked, 6 verified against code or data, unverified=2 (frame rate on a real phone; turn prompts on site) PLAN.md:18
REALITY: already-done pass no git history and no base branch; index.html has no code for B, A or C yet (it still uses two select elements) index.html:33
REALITY: surface-check pass the extractor's command line matches its docstring and its two arguments; browser features named are standard tools/extract_corridor.py:5
REALITY: binding-decisions pass no recorded branch decisions; the owner's hard constraints are unchanged and no requirement breaks them PLAN.md:28
REALITY: numbers pass re-derived on 2026-12-04 [measured: data/umeda-underground.json]: 79 reachable shops, 276 for all three checks, 12 stairs and 4 escalator edges, 367 shops, 98 exits; effort figures are [estimated] PLAN.md:141
REALITY: deferred-asks pass no linked issue PLAN.md:1
REALITY: pr-count pass not a git repository and no ship policy file; one change set, committed per piece in the order of O1 PLAN.md:105

Premise table:

| Premise | Receipt | Verdict |
|---|---|---|
| 79 shops are reachable under O46 | data file, counted with `height_order` | verified |
| The three route checks are all 276 | data file `checks` | verified, and it is a weakness (O97) |
| Nodes have `height_order`, not `floor` | data file, first node | verified (O96) |
| `signImage` shares one picture among same-named or same-kind shops | index.html:220 | verified (O95) |
| The data has 0 toilets today | data file | verified |
| Every `nearest_node` exists | tools/extract_corridor.py:204 | verified |
| The walk holds 30 frames per second on the owner's phone | none | unverified |
| Turn prompts match the corridors on site | none | unverified |

### Eng review, dual voices

CODEX SAYS (eng, architecture challenge): unavailable. The project is not a git repository ("fatal: not a git repository"), so the outside reviewer cannot start. `outside_status: unavailable`. Missing coverage, not a clean result.

CLAUDE SUBAGENT (eng, independent review): completed. Input hash matched the snapshot (c14af182…). 22 findings: 4 high, 11 medium, 7 low.

| # | Finding | Severity | Disposition |
|---|---------|----------|-------------|
| H1 | The picture cache is shared; painting "unconfirmed" into it flips every shop with the same key | high | Accepted: O95 |
| H2 | O46 says `floor` of the node; nodes have `height_order`; T would be 0 with no error | high | Accepted: O96 |
| H3 | The three route checks are one check; no stairs on the test route | high | Accepted: O97 |
| H4 | 94 amendments are folded only after the gate, with no review of the fold | high | Accepted in part: O98 (the fold is checked and reviewed). Folding before the gate is not done: the run's tool keeps accepted lines byte for byte until it ends |
| M1 | Selection by label picks the wrong shop among same-named ones | medium | Accepted: O99 |
| M2 | Filter needs normalising and input-method care | medium | Accepted: O100 |
| M3 | Arrival is a state machine spread over five lines | medium | Accepted: O101 |
| M4 | Storage edge cases | medium | Accepted: O102 |
| M5 | Load path has no `r.ok` test; page errors are reported as a load failure | medium | Accepted: O103. The extractor half already exists (extract_corridor.py:203) |
| M6 | No deployment step; on-site walks need a public host | medium | Deferred with E6: publishing is the owner's call. Stale data after a regeneration: O104 |
| M7 | Underground signal loss loses the route on reload | medium | Deferred to TODOS.md with E7 (same mechanism: the route in the address) |
| M8 | Average frame rate hides stutter; low-power mode caps at 30 | medium | Accepted: O105 |
| M9 | Viewport check ignores the on-screen keyboard | medium | Accepted: O106 |
| M10 | Toilets are excluded by kind in six places | medium | Accepted: O107 |
| M11 | `console.assert` cannot drive O69; layout checks have no tool | medium | Accepted: O108 |
| L1 | One global `walk` gaining more state | low | Accepted: O109 |
| L2 | OSM names are third-party input | low | Accepted: O110 |
| L3 | No new network surface | low | No change needed |
| L4 | Check for the home path before the first commit | low | Accepted: O111 |
| L5 | Reduced motion can change while the page is open | low | Accepted: O112 |
| L6 | Browser Back in the walk layout leaves the page | low | Known limit (NOT in scope) |
| L7 | 30 rows of 195 matches are arbitrary | low | Reduced by O113 (name order, reachable first); known limit |

```
ENG DUAL VOICES — CONSENSUS TABLE:
  Dimension                           Claude  Codex  Consensus
  1. Architecture sound?               YES     N/A    N/A
  2. Test coverage sufficient?         NO      N/A    N/A
  3. Perf risks + budget/bench named?  YES     N/A    N/A
  4. Security threats covered?         YES     N/A    N/A
  5. Error paths handled?              NO      N/A    N/A
  6. Deployment risk manageable?       YES     N/A    N/A
```

Single-voice findings that fail silently and would pass a casual look: H1 (wrong pictures) and H2 (a total of 0). Both are fixed by a requirement with a check (O95, O96).

### Eng review, Section 1: architecture

```
tools/extract_corridor.py ──(run by hand on osm.json)──▶ data/umeda-underground.json
   + toilets (O32)                                          + checks.reachable_shops (O96)
   + stairs probe (O97)                                     + checks.stairs_probe (O97)
   + name cleaning (O110)                                           │ fetch, r.ok (O103)
                                                                    ▼
index.html ─────────────────────────────────────────────────────────────────────────
  pure functions (no DOM, checked on load)        state                    DOM
  ┌──────────────────────────────────────┐   ┌──────────────┐   ┌────────────────────┐
  │ findRoute, describe, nextMove (old)  │   │ walk (old)   │   │ canvas  render()   │
  │ isShop, isReachable (new, O107)      │──▶│ ui (new):    │──▶│ prompt bar         │
  │ reachNote (new, O76)                 │   │  layout      │   │ question + rows    │
  │ matchRows (new, O75, O100, O113)     │   │  chip, text  │   │ walk controls      │
  │ records: load, save, count (new, O5) │   │  from, to    │   │ arrival panel      │
  │ playLabel (new, O71)                 │   │  panel       │   │ counter, records   │
  └──────────────────────────────────────┘   └──────────────┘   └────────────────────┘
        ▲                                         │  setLayout(), arrive(), leave() (O101, O109)
        └── selfCheck() with check() (O108)       ▼
                                             localStorage  umeda.confirm.v1 (O5, O102)
```

Boundaries and coupling: one page, one data file, one storage key. The only new stored state is the records object. The only owner of the layout is `ui.layout`; the DOM is painted from state, never read back for decisions (today `update` reads the two `select` elements; they go away).

Design-twice: not triggered. The plan adds no module, service or public surface that other code calls; it stays one file. A split into `app.js` and `style.css` was considered and not taken: the owner's rule is one small page, and a split adds two requests.

Red flags screened:
- Split ownership: avoided by O99 and O109 (the chosen place is an object in state; the field's text is display only).
- Two ways to do one task: the "is a shop" and "is reachable" tests would have been written in six places; O107 makes each one function.
- Hand-synced list: the reachable count is computed in Python for the plan's numbers and in the page; O96 writes it into `checks` and the page compares. The chip table (O22) and the `KIND` table (index.html:121) both group shop kinds, for different purposes (lists and pictures); they stay separate and a self-check asserts every kind named by a chip exists in the data or the chip is hidden (already O8).
- Shallow module, leakage, temporal split, pass-through, importable internals: none found.

Data flow, four paths for the new record flow: happy (answer → re-read → write → count → panel text); nil (no storage → answers hidden, O55); empty (no records → counter hidden, O82); error (write throws after the probe → no "已記下。", the panel says "這台裝置存不了紀錄", O102).

Security: no network writes, no accounts. Third-party text (OpenStreetMap names) is always inserted as text (O65, O110). The records show where a person was and on which date; they stay on the device, and the page says so (O65).

One realistic production failure per new path:

| Path | Failure | Covered by |
|---|---|---|
| Data load | weak signal underground; the file never arrives | O78 message and "重試"; no offline copy (deferred, E6) |
| Result rows | same-named shops; the wrong one is chosen | O99 |
| Arrival panel | opens twice, or not at all under reduced motion | O101, O112 |
| Records | private mode throws on write | O102 |
| Fog or tick | one confirmation changes many pictures | O95 |
| Counter | total of 0 from a wrong field name | O96 |

Findings:
- [CRITICAL] (confidence: 9/10) index.html:220 — `key = sprite ? shop.name.ja : color + icon`: the cache key is shared, so confirmed state must not be painted into the cached picture. Disposition: accepted (O95).
- [CRITICAL] (confidence: 9/10) PLAN.md:141 — "the shop's `floor` equals the floor of its `nearest_node`": the node field is `height_order`. Disposition: accepted (O96).
- [INFORMATIONAL] (confidence: 9/10) index.html:418 — `.catch(err => { $('hudText').textContent = '資料檔讀不到。'` also catches errors thrown by the page's own setup, and line 373 has no `r.ok` test. Disposition: accepted (O103).
- [INFORMATIONAL] (confidence: 8/10) index.html:399 — `$('to').value = 1` picks the default destination by position. With the picker gone the default is found by name; if a regeneration removes that shop the page must still start. Disposition: accepted (O114).

Dispositions: 4 accepted.

### Eng review, Section 2: code quality

- [INFORMATIONAL] (confidence: 9/10) index.html:337 and index.html:343 — the play button's text is set in two places (`'▶ 一路走到底'`, `'⏸ 停'`); with four labels (O71) it needs one function. Disposition: accepted (`playLabel`, O108 checks it).
- [INFORMATIONAL] (confidence: 9/10) index.html:408 — `walk.t = walk.target = e.target.value / 1000 * walk.total`: with no route `walk.total` is 0 and line 328 divides by it. Disposition: accepted (O101).
- [INFORMATIONAL] (confidence: 9/10) index.html:412 — `walk.look -= (e.clientX - dragX) * 0.006` has no limit. Disposition: accepted (already O85).
- [INFORMATIONAL] (confidence: 9/10) index.html:356 — `out.innerHTML = '<p class="none">…'` is a constant, so it is safe today; it is the only `innerHTML` in the file. Disposition: accepted (O110: replaced, so a search for `innerHTML` finds nothing).
- [INFORMATIONAL] (confidence: 8/10) index.html:386 — the place lists are sorted with `byName`; O75 said "data order". Data order is the order of the dump and means nothing to a reader. Disposition: accepted (O113).
- [INFORMATIONAL] (confidence: 7/10) index.html:373 — everything after the fetch lives in one closure of 45 lines; with the new parts it would pass 200. Disposition: accepted (O109: top-level functions and one `ui` object).

Shared code: no extraction is proposed beyond the two predicates of O107, each with six callers named in the plan (fog or tick, counter, total, panel, 找店 chip, row order). No diagrams exist in the touched files.

Dispositions: 6 accepted.

### Eng review, Section 3: tests

Framework: none, and none is added. The project has one page with no build step; the existing pattern is `selfCheck()` on page load (index.html:109) and asserts in the extractor (extract_corridor.py:203). New logic is written as functions that take data and return values, so the same pattern covers it. Flows that need a browser are a written checklist, run by hand or by one `/qa` pass.

```
CODE PATHS                                              USER FLOWS
[+] index.html                                          [+] Find and walk
  ├── findRoute()                                         ├── [GAP] [→E2E] (browser) chip → row → 開始走 → walk → arrive
  │   └── [★★★ TESTED] route, one-way, two bans :112      ├── [GAP] far shop: note seen before the choice
  ├── SPRITES grid                                        ├── [GAP] change destination mid-walk → plan layout, 0 m
  │   └── [★★ TESTED] 12 by 12 and colours :116           └── [GAP] reduced motion: no auto-walk
  ├── nextMove() → fields (O68)                         [+] Confirm
  │   └── [GAP] CRITICAL regression: same prompt text     ├── [GAP] [→E2E] (browser) 在 → 已記下 → counter → picture
  ├── isShop(), isReachable() (O107)                      ├── [GAP] 不在 → 換個目的地
  │   └── [GAP] toilet, far, other floor, reachable       ├── [GAP] second visit shows 你上次答
  ├── reachable count == checks.reachable_shops (O96)     └── [GAP] two tabs: neither answer is lost
  │   └── [GAP]                                         [+] Error states
  ├── reachNote() (O76)                                   ├── [GAP] data file missing → message and 重試
  │   └── [GAP] far, other floor, none                    ├── [GAP] storage unavailable → no answers
  ├── matchRows() (O75, O100, O113)                       └── [GAP] no route under the switches
  │   ├── [GAP] reachable first, then name order        [+] Layout
  │   ├── [GAP] cap 30 and the "more" line                ├── [GAP] 375 by 553: walk layout fits
  │   └── [GAP] full-width digit, lower-case Latin        ├── [GAP] keyboard open: rows visible (phone)
  ├── labels unique (O99)                                 ├── [GAP] 667 by 375: everything reachable
  │   └── [GAP]                                           └── [GAP] slider near the end: panel opens once
  ├── records load/save/count (O5, O34, O102)
  │   ├── [GAP] round trip
  │   ├── [GAP] corrupt, non-object, bad entry
  │   ├── [GAP] write throws → not saved
  │   └── [GAP] orphan and "no" are not counted
  ├── state overlay (O95)
  │   └── [GAP] two same-kind shops, one confirmed
  ├── playLabel() (O71)
  │   └── [GAP] four states
  └── default destination exists (O114)
      └── [GAP]
[+] tools/extract_corridor.py
  ├── [★★ TESTED] references and test route :203
  ├── [GAP] stairs probe differs (O97)
  ├── [GAP] at least 1 toilet exported (O32)
  └── [GAP] reachable_shops written (O96)

COVERAGE: 3/33 paths tested (9%)  |  Code paths: 3/18 (17%)  |  User flows: 0/15 (0%)
QUALITY: ★★★:1 ★★:2 ★:0  |  GAPS: 30 (2 E2E)
```

Legend: ★★★ behavior + edge + error  |  ★★ happy path  |  ★ smoke check
[→E2E] = needs integration test  |  [→EVAL] = needs LLM eval

Every gap is closed by the plan: the 15 code-path gaps by checks named in O108 and O97, the 15 flow gaps by the checklist in the test plan file. LLM or eval scope: none; the plan has no prompt or model call.

Regression rule: `nextMove` is rewritten to return fields (O68) and its prompt text has no check today. The contract to keep: for a made-up route of three points with one left turn and a landmark, the prompt bar text is the same string as today ("N 公尺後左轉（mark）", "現在左轉（mark）" within 4 m, "直走 N 公尺到達", "到了"). This is required proof of an accepted change and is in O108.

Tests made obsolete by this plan: none.

Test plan file (local only): `~/.gstack/projects/maze-game/` with the name pattern `{user}-unknown-eng-review-test-plan-{datetime}.md`.

- [CRITICAL] (confidence: 9/10) index.html:199 — `function nextMove(t, i)` is rewritten with no check on its text. Disposition: accepted (O108).
- [INFORMATIONAL] (confidence: 9/10) index.html:112 — `console.assert(` reports to the console only; O69 needs a visible failure. Disposition: accepted (O108).
- [INFORMATIONAL] (confidence: 9/10) tools/extract_corridor.py:217 — `"test_route_no_stairs_m": route_length(("stairs",))` equals the unbanned length because the test route has no stairs. Disposition: accepted (O97).

Dispositions: 3 accepted. Gaps identified: 30.

### Eng review, Section 4: performance

Hot path: `render()` per frame. It projects 203 edges, 367 shops and 98 exits and was measured at 1.15 ms on a desktop at phone size. Budget: 33 ms per frame (30 frames per second) on the owner's phone. Bench step: the `?fps` readout (O43), now with the worst frame and the 95th percentile (O105). Fallbacks if it misses: pixel ratio 1, then the 40 nearest signs (O28).

- [INFORMATIONAL] (confidence: 8/10) index.html:295 — `for (const s of walk.data.shops) stand(…)`: the state overlay of O95 adds one record lookup per drawn shop per frame. The records must be read from storage once per change and kept in memory, not parsed per frame. Scale: up to 376 lookups per frame; `JSON.parse` per frame would dominate. Disposition: accepted (O95).
- Routing: `findRoute` scans a set of at most 186 nodes per step; one route is under 1 ms at this size. No change.
- Filtering: at most 474 strings per keystroke. No change.
- Memory: the picture cache holds at most one 48 by 48 canvas per sprite or kind. No change.

Dispositions: 1 accepted.

### Eng review, required outputs

NOT in scope (eng):
- A test framework or a browser test runner: one page, no build step.
- A split into separate script and style files.
- A public host and an offline copy (E6): publishing is the owner's call.
- The route in the address so a reload restores it (with E7).
- Browser Back returning from the walk layout to the plan layout.
- Sorting the extractor's output by OpenStreetMap id: this change runs on the kept `osm.json`, so the order is stable.
- Telling ramps from flat paths in the extractor (extract_corridor.py:35 says to fill by hand).

What already exists: the table in Step 0.

Failure modes registry (eng):

| Path | Failure | Test | Handling | Seen by the user |
|---|---|---|---|---|
| Fetch | 404 or no signal | checklist | O78, O103 | message and 重試 |
| Page setup | exception in the page's own code | self-check | O103 | "自我檢查沒過", not a false load error |
| Reachable total | wrong field → 0 | O96 check | compared with the extractor's count | "自我檢查沒過" |
| State overlay | shared picture flips many shops | O95 check | overlay at draw time | none |
| Record write | throws in private mode | O102 check | not saved, panel says so | clear message |
| Record read | corrupt or wrong shape | O34, O102 checks | treated as empty | none; next answer overwrites |
| Arrival | panel opens twice or never | O101 check, checklist | one `arrive()` | none |
| Filter | input method fires mid-composition | checklist | O100 | none |
| Step-free route | untagged steps exported as flat | on-site checklist | caveat line O84 | caveat, not an error |

Critical gaps (no test, no handling, silent): 0. The last row has handling only as a caveat; it is the first item of the on-site checklist.

Worktree parallelization: Sequential implementation, no parallelization opportunity. Every piece edits `index.html`.

TODOS.md (to be written after the final gate; nothing is written before it). Collected from all phases:
- E6 public host and offline copy. Needed before the on-site walks (M6).
- E7 share a route by link, and restore the route after a reload (M7).
- E8 "走回去" return route. E9 nearest exit at arrival.
- E10 a path for 「不在」 answers back to OpenStreetMap. E12 map missing corridors upstream.
- F9 a feedback link.
- A layout for rotated phones. A list behind 「店家圖鑑」.
- A written design system (DESIGN.md).

Implementation tasks (eng):

- [ ] **TE1 (P1, human: ~1h / CC: ~10min)** — tools/extract_corridor.py — Export toilets, write `reachable_shops` and the stairs probe, clean names (O32, O96, O97, O110)
  - Surfaced by: H2, H3, L2
  - Files: tools/extract_corridor.py, data/umeda-underground.json
  - Verify: `python3 tools/extract_corridor.py osm.json data/umeda-underground.json` prints checks with 276 three times, `reachable_shops` 79 and a stairs probe whose two numbers differ
- [ ] **TE2 (P1, human: ~2h / CC: ~15min)** — index.html — State object, `setLayout`, `arrive`, `leave`, predicates, load path (O99, O101, O103, O107, O109, O112, O114)
  - Surfaced by: M1, M3, M5, M10, L1, L5
  - Files: index.html
  - Verify: page loads with no "自我檢查沒過"
- [ ] **TE3 (P1, human: ~2h / CC: ~15min)** — index.html — `check()` and the new self-checks, including the `nextMove` regression check (O108)
  - Surfaced by: M11, Section 3
  - Files: index.html
  - Verify: breaking any one new function by hand shows "自我檢查沒過"
- [ ] **TE4 (P1, human: ~1h / CC: ~10min)** — index.html — Records: write probe, shape checks, local date, in-memory copy; state overlay (O95, O102)
  - Surfaced by: H1, M4, Section 4
  - Files: index.html
  - Verify: self-check with two same-kind shops; only when A is built
- [ ] **TE5 (P2, human: ~1h / CC: ~10min)** — index.html — Filter normalising and input-method care; name order (O100, O113)
  - Surfaced by: M2, Section 2
  - Files: index.html
  - Verify: self-check cases for a full-width digit and a lower-case Latin name
- [ ] **TE6 (P2, human: ~30min / CC: ~5min)** — index.html — `?fps` shows average, worst frame and 95th percentile; data fetched with `cache: 'no-cache'` (O104, O105)
  - Surfaced by: M6, M8
  - Files: index.html
  - Verify: open with `?fps`, walk once, three numbers appear
- [ ] **TE7 (P1, human: ~30min / CC: ~5min)** — repository — `git init`, `.gitignore`, fold the plan, dead-value search, home-path search, first commit (O11, O57, O61, O98, O111)
  - Surfaced by: H4, L4
  - Files: .gitignore, PLAN.md
  - Verify: both searches print nothing

Effort assumes feature work at about 10 times faster with the agent. Human total about 8 hours for the eng tasks; agent total about 70 minutes.

Completion summary (eng):
- Step 0: Scope Challenge — scope accepted as-is
- Reality rows: 7/7 applicable rows emitted, 2 unverified premises
- Architecture Review: 4 issues found
- Code Quality Review: 6 issues found
- Test Review: diagram produced, 30 gaps identified
- Performance Review: 1 issue found
- NOT in scope: written
- What already exists: written
- TODOS.md updates: 10 items proposed, to be written after the gate
- Failure modes: 0 critical gaps flagged
- Unresolved decisions: 0 in this review (UC1, UC2 and the taste decisions belong to the final gate)
- Outside voice: Codex, unavailable (not a git repository)
- Parallelization: 1 lane, 0 parallel / 1 sequential
- Lake Score: N/A (no completeness-scored questions were asked; all choices were auto-decided)

<!-- autoplan-accepted:eng -->
- O95 Confirmed state is never painted into the cached shop picture. `signImage` and its cache stay as they are; the grey tint and "?" of O2, or the "✓" of O89, are drawn over the picture at draw time. The records are read from storage once at load and after each write, and kept in memory; nothing is parsed per frame. Check, replacing the shop used in O39: two made-up shops of the same kind, one with a 「在」 record; only that one is drawn as confirmed.
- O96 In O46, "the floor of its `nearest_node`" means that node's `height_order`. The extractor writes `checks.reachable_shops` (79 with the 2026-12-03 dump), counted by the rule of O46. After the data loads, a self-check asserts that the page's own count equals it and is above 0.
- O97 The extractor adds `checks.stairs_probe`: for the first stairs edge in its output, the shortest length between its two ends with no ban and with stairs banned. The script fails when the data has a stairs edge and the two results are equal. The three checks of O24 stay.
- O98 Folding the plan (O61) has two checks before the build starts: a search of the folded plan for the dead values (the counter totals 367, 222, 124, 80 and 44; "找到了"; "一路走到底"; "對 / 不對"; "找不到，換個字試試") finds nothing outside the review record; and one independent reviewer compares the folded plan with O1 to the last accepted line and reports any requirement lost or changed.
- O99 The chosen destination and the chosen start are held in state as the place object. The field's text is display only; editing the text clears the choice until a row is chosen again. After the labels of O48 are built, a self-check asserts that no two places in one list share a label.
- O100 The text filter compares `normalize('NFKC').toLowerCase()` of both sides. While an input method is composing (`isComposing`) the page does not rewrite the field or close the list. Checks: a full-width digit matches an exit name with a half-width digit; a lower-case Latin query matches an upper-case name.
- O101 Arrival has one entry and one exit. `arrive()` is called from exactly three places: the end of the walk animation, "下一段" reaching the end, and the slider's `change` event at the end. `leave()` is called when the destination, the start or a switch changes, when "改" is pressed and when the slider leaves the end. `arrive()` does nothing when the panel is already open. With no route (`walk.total` is 0) the slider and the walk buttons do nothing. This carries O54, O67 and O81.
- O102 Records. Storage is available only if a test write and its removal succeed. If a later write throws, the answer is not shown as saved and the panel shows "這台裝置存不了紀錄". When reading, an entry counts only if it is an own property, a plain object, and its `answer` is exactly "yes" or "no"; other entries are ignored and kept. The date is the device's local date, built from local year, month and day. A stored value that is corrupt is treated as empty and is overwritten by the next answer. Checks: each of these cases, with the key of O45.
- O103 Loading: the page tests `r.ok` before reading the file. Only a failed fetch or a failed parse shows "資料檔讀不到。" and "重試". An exception in the page's own setup after the data has loaded shows "自我檢查沒過" in the credit line and is written to the console.
- O104 The data file is fetched with `cache: 'no-cache'`, so a regenerated file is not hidden by an old cached copy.
- O105 The `?fps` readout shows three numbers for the last walk: average frames per second, the slowest frame in milliseconds, and the 95th percentile frame time. The owner's reading (O58, O63) also notes whether the phone's low-power mode was on. Only the presence of `?fps` is read; its value is ignored.
- O106 The phone checklist adds: with the on-screen keyboard open after typing in the destination field, at least one result row is visible. Focus calls `scrollIntoView({block: 'start'})` once.
- O107 One function answers "is this a shop" (kind is not `toilets`) and one answers "is this shop reachable" (O46). The state drawing, the counter, the total, the arrival panel, the 找店 chip and the row order all use them; none repeats the test.
- O108 Self-checks. `console.assert` is replaced by one `check(condition, message)` that logs to the console and sets a flag; O69's "自我檢查沒過" is shown when the flag is set. New logic is written as functions that take data and return values, with no page access, and each has a check: the two predicates of O107; the count of O96; the notes of O76; row order, the cap of 30 and the cases of O100; label uniqueness (O99); the record cases of O102 and O34; orphan and 「不在」 records are not counted (O17); the drawing rule of O95; the four labels of O71; the default destination of O114. Regression check, required because `nextMove` is rewritten (O68): for a made-up route of three points with one left turn and a landmark, the prompt text equals today's strings ("N 公尺後左轉（mark）", "現在左轉（mark）" within 4 metres, "直走 N 公尺到達", "到了"). The viewport checks of O70 and O91 and the flows are a written checklist, run by hand or by one `/qa` pass; the list is in the test plan file.
- O109 Structure of `index.html`: it stays one file. Page state that is not the walk lives in one object (layout, chosen chip, filter text, start, destination, panel state); the page is painted from state by functions at the top level, and no decision reads a value back from the page. One `setLayout()` switches between the two layouts of O70.
- O110 Names from OpenStreetMap: the extractor removes control characters and text-direction override characters from every name and cuts a name at 60 characters. The page has no `innerHTML`; the one existing use (the "no route" box) is rebuilt with `textContent`.
- O111 Before the first commit a search of every file to be committed for the home directory path and for the machine's name finds nothing. This adds to O57.
- O112 `prefers-reduced-motion` is read with `matchMedia` each time a walk button is pressed, not once at load.
- O113 Inside each group of O75, rows are in the page's existing name order (`byName`), replacing "data order" there. The "（1）", "（2）" marks of O48 keep data order.
- O114 The default destination of O36 is found by name. If it is not in the loaded data, the destination is "東梅田駅" and a self-check reports it. Superseded 2026-12-08: there is no default destination, see "Map-first home".
- O115 Exported toilets also count as landmarks for the nodes near them, like any named place, so a prompt can read "左轉（トイレ）".
- Manual checklist (owner or one `/qa` pass), adding to the on-site checklist: the flows and layout items of the test plan file.
<!-- /autoplan-accepted:eng -->

<!-- AUTONOMOUS DECISION LOG -->
## Decision Audit Trail

One row per group of accepted lines; each O line above is the full wording.

| # | Phase | Decision | Classification | Principle | Rationale | Rejected |
|---|-------|----------|----------------|-----------|-----------|----------|
| 1 | CEO | Build order B, A, audit fixes, C (O1) | Taste D1 | P1+P2 | Navigation wins over the game; C needs A's records | A, B, C |
| 2 | CEO | Fog stays, last, name and icon visible (O2, O15) | Taste D2 | P1 | A grey "?" shopfront hides the landmark a walker needs | Defer C; fully hidden shopfront |
| 3 | CEO | Reachable = within 40 m and same floor; T = 79 (O46) | Taste D3 | P5 | 45 of 124 sit on another floor than the path's end | T = 124, 367 |
| 4 | CEO | 出口 chip first, exits as examples (O22) | Taste D4 | P3 | Exits are the best-covered data | Shops first |
| 5 | CEO | Collection counter stays (O6, O82) | Taste D5 | P6 | The owner listed it | Drop the counter |
| 6 | CEO | Storage, copy button, panel rules, toilets, git setup, checks (O3 to O12, O14, O16 to O45, O47 to O69) | Mechanical | P1, P5 | One clearly right wording each; closes gaps the plan left open | None |
| 7 | CEO | Success Line gate (O13, O31, O40, O56) | User Challenge UC1 | n/a | Not auto-decided; the two reviews disagree | n/a |
| 8 | Design | Two layouts, labels, prompt bar, rows, notes, states (O70 to O72, O74 to O78, O80, O81, O83 to O88, O90 to O94) | Mechanical | P5+P1 | Each fixes a named audit or review finding | None |
| 9 | Design | Labelled demo route on load (O72) | Taste D6 | P5 | A first view with a route shows what the page does | No route until a pick |
| 10 | Design | Criterion 1: 3 taps, target 30 s (O73) | Taste D7 | P5 | The 10-second criterion passed with no action | Keep 10 s to first prompt |
| 11 | Design | Short answer labels (O79) | Taste D8 | P5 | Three equal buttons fit 375 px | Long labels of O3 |
| 12 | Design | The name 「店家圖鑑」 stays, hidden at 0 (O82) | Taste D9 | P6 | The owner's word | Rename |
| 13 | Design | How confirmed state is drawn (O89) | User Challenge UC2 | n/a | Not auto-decided | n/a |
| 14 | Eng | Overlay at draw time, field name fix, stairs probe, fold checks (O95 to O98) | Mechanical | P5 | Four high findings; two failed silently | Paint into the cache |
| 15 | Eng | State, filter, arrival, records, load, fps, self-checks, structure (O99 to O115) | Mechanical | P5+P3 | One clearly right answer each | Split files; test framework |
| 16 | Eng | Public host, route in the address, return route, and the rest of the deferred list | Mechanical (deferred) | P2 | Publishing is the owner's call; outside this change | Build now |

### Owner revision at the final gate (2026-12-04)

The owner answered every gate item (UC1 lift the gate and build everything; UC2 unconfirmed shops grey with "?"; D1 to D9 as recommended), then asked for an art direction before approval. Five mock-ups were shown (local only, `.gstack/tmp/art/`): A neon pixel, B station signage, C paper sketchbook, D soft colour blocks with floating round signs, E colour-as-you-walk. D and E came from a look at how two location games draw their maps: a quiet world of a few soft colour blocks, landmarks as floating round signs, progress painted onto the world itself, round white controls. The owner chose E and added a switch to a view from above. These lines are the owner's decisions; they have not been through the design or eng review.

- O116 Art direction "走過就上色" (E). It replaces the colour values of O88 and its sentence "No colour is added"; the rest of O88 stays (CSS variables, 3 px focus ring, contrast of at least 4.5 to 1, no web font). Values: page `#fffdf7`, text `#33402c`, small text `#5f6857`, walls not yet walked `#f8f6ef` and `#f1eee6`, floor not yet walked `#efece3`, walked floor `#bfe6a6`, exit sign `#ffd23f` with dark text, main button and chosen chip `#2e7d32` with white text (the lighter green of the mock-up fails the contrast rule under white text). The font stack starts with `ui-rounded` and ends with `system-ui`. Controls are rounded: fields and buttons with a 24 px radius.
- O117 Signs are round tokens on a thin stem, facing the camera: a white disc with a ring in the colour of the shop's kind, a flat icon of what the shop sells, and the name on a white label under it. The 12 by 12 pixel pictures are replaced by flat icons drawn with canvas shapes; the 10 hand-drawn shops keep their own subject as a flat icon. No logo and no brand colour is used. This replaces the picture rules of O79 (96 by 96, pixelated): the arrival panel shows the token at 96 CSS px.
- O118 Walked paths. A path segment counts as walked when the walk position has passed its far end with the play button or "下一段" (not by dragging the slider). Walked segments are stored on the device under `umeda.walked.v1` as a list of edge ids, with the storage rules of O102. A walked segment's floor is drawn in the walked colour with a few small flowers placed by a fixed rule from the edge id (the same every time); other floors stay in the not-yet-walked colour. The route arrows are drawn on top and are always visible. The copy button's text also contains this list.
- O119 Fog in this style, carrying O2, O15, O46 and O95: a reachable shop without a 「在」 record is a grey token with a "?" badge and its name readable; with a record it is the coloured token with a ring of petals. The destination of the current route is never grey. Far shops and shops on another floor are coloured tokens without petals.
- O120 View from above. A button at the corner of the view switches between "第一人稱" and "俯視"; first-person is the view on load. The view from above is drawn on the same canvas from the same data: the current floor only, tilted, with the direction of travel pointing up and the walker's position at the lower middle; corridors in the walked and not-yet-walked colours, the route as a line, the walker as a marker, tokens for the shops and exits near the walker, stairs and escalators marked, and the floor badge. The prompt bar, the walk buttons and the slider work the same in both views. This supersedes, by the owner's decision of 2026-12-04, the earlier rejection of a tilted overview; first-person stays the main view. Changed 2026-12-08: first person is the view the walk opens in; the home screen and free walking open on the flat map, see "Map-first home".
- O121 Build order, replacing O1: B in the new style, then A, then the small audit fixes, then C (O118 and O119), then the view from above (O120).
- O122 The view from above gets its own short design and eng review just before it is built, when the renderer after B is known. Self-checks added: a walked edge is stored once and survives a reload; a corrupt `umeda.walked.v1` is treated as empty; the flower rule gives the same result for the same edge id.
- O123 Frame rate (O28, O43, O105) is measured in both views. If shadows or flowers push the owner's phone under 30 frames per second, shadows go first, then flowers.

### Owner addition (2026-12-08): the real place

Removed 2026-12-10 at the owner's request: 看附近街景, 拍這裡 and the stored pictures. The rest of this section is the removed design, kept for history.

The owner wants to understand the map faster while travelling. In the end players photograph the real scene and the photos become pixel pictures for everyone; this step is only the part that needs no server: a link out, and a photo that stays on the phone. The owner is the first player, on 2026-12-19. These lines have not been through a plan review.

- O124 Where. The walk and free walking only, not the home screen. The place is the corridor node the walker stands on in free walking, or the route point nearest the walk position; a zone with no corridors has no node, so it shows neither part. In the walk the block sits under "從這裡自由逛"; in free walking it sits under the row of links, in the part of the panel that is always in sight.
- O125 看附近街景. An ordinary link that opens in a new tab, in the form Google documents under "Maps URLs" for a panorama: `https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=<lat>%2C<lng>&heading=<degrees>`. The coordinates are the node's own from the data file, and the heading is the way the walker faces (east on the map is 90). The device's position is never read for it. The page embeds nothing, stores nothing and takes no data from what opens; the hard constraint "Do not take data from Google Maps" stays as it is. Looked at on 2026-12-08 in a desktop browser, seven places: of five underground nodes (four on B1, one on B2), one opened an underground panorama and four opened the street above; of two street exits, one opened the street at the exit and one a photo taken from a high floor nearby. None opened a plain map. So the label says 附近 (nearby) and the small print says that an underground place mostly shows the street above. Not looked at: a phone, where the link may open the Google Maps app.
- O126 拍這裡. A button opens the phone's camera through a file input (`accept="image/*" capture="environment"`); the page asks for no camera permission of its own. The photo is drawn to a canvas with its longer side at 64 px and its shape kept (a smaller picture is not enlarged), and only the canvas's PNG export is kept. The photo file itself is never stored and never sent; a canvas export carries no EXIF, so no place and no time ride along. No request carries the picture in any form. Shown 3 times as large (192 CSS px on the longer side, 2 times in the low panel of free walking) with `image-rendering: pixelated`: over the top left corner of the walk view, where it clears the prompt bar and the view button, and in the panel in free walking. It has alternative text. 刪掉照片 asks once, because a deleted picture cannot come back; a new photo replaces the old one without asking, since the button then reads 重拍這裡. After review (2026-12-08): 刪掉照片 also stops a walk that is playing, so the question stays with the place it is about. A message about a photo shows only under the place it is about; when the walker has moved on before the photo was ready, the message is read out and not shown. Storing or deleting a picture redraws the map, because the panel's height changes. In a browser that hands a page made-up canvas pixels (a guard against fingerprinting) 拍這裡 says that the picture cannot be made and does not open the camera.
- O127 Storage. localStorage key `umeda.shots.v1`: a JSON object from the corridor node's id to the PNG data URL. One picture for each place. The rules of O102 apply (read again before each write, a corrupt value is treated as empty) with one difference: pictures use the browser's storage itself, not the one that passed O102's write test, so a store too full for one more record still shows its pictures and lets them be deleted, which is what frees it. An entry counts only if it is an own property and a string that starts with `data:image/png;base64,`, so nothing but a picture this page made is ever given to an image element (any other text could be a web address, and showing it would fetch it). A write that throws says 「這台裝置存不下這張照片」 and what was stored stays. When the page cannot reach storage at all, 拍這裡 is hidden and a line says why. Not built: a cap on the number of pictures, a list, an export. Pictures share the browser's storage limit with the answers and the walked stretches, and a browser may clear a site's storage on its own; neither was measured (TODOS.md). Measured: a 48 by 64 picture is about 10,700 characters when it is soft and 14,400 when every pixel differs; 64 by 64 is at most about 19,100. The copy button's text does not contain the pictures.
- O128 One line of manners sits by the button: 「拍照請遵守現場的規定，盡量不要拍到人。」 The page does not say that any facility allows photos: nobody has checked. Self-checks added: the link's form and coordinates; the place rule; the 64 px rule on a made-up image; store, read, replace and delete under a made-up store; a full or missing store; and that the block shows in the walk and in free walking and not on the home screen. Added after review: made-up canvas pixels are told from drawn ones; 刪掉 against a made-up store, taken and refused; a message about another place is not shown; 刪掉照片 stops a playing walk. Not checked by any self-check: the camera, the file a phone hands over, the wait for a photo, a real browser that guards its canvas.

## 1F and 2F corridors (2026-12-04)

Built from `docs/designs/pre-check-indoor-corridors.md` (tasks T1–T10). `data/umeda-underground.json` has a new field `upper`: 276 nodes, 277 edges, 11 pieces, 4 joins. Free walking uses it; routes do not. (Changed later by D8 of `docs/designs/find-missing-shops-and-links.md`: a route tries the underground network first and uses the 1F and 2F corridors only when that gives no route, and never when 避開樓梯 or 完全無階梯 is on.) Measured numbers and the changes from the reviewed design are in that document under "Implementation notes". Open: T11 and T12 (north gate, 94 places, table of 10 buildings; cutoff 2026-12-10), then /qa and a real phone.

## Research round before the checks (2026-12-04, T11 and T12)

All pages were read on 2026-12-04. Only facts with a citable source went into `data/umeda-zones.json`.

North gate of 御堂筋線梅田駅 (connector `g09`, 北改札前 ↔ ヨドバシ梅田タワー B1): changed from 「推測」 to 「未核對」. One source states it (Wikipedia ja 「ヨドバシ梅田」: the north gate concourse is joined to B1). The Osaka Metro exit page agrees but does not state the floor (exits 4 and 5 lead to 「ヨドバシ梅田連絡通路」). No source was found for a B1 walk from the north gate to the JR side, or to the central and south gates outside the paid area.

| # | Building | Sources searched | Result |
|---|---|---|---|
| 1 | ハービスENT | Hanshin station map PDF, Osaka City umeda05-2, Wikipedia ja; herbis.jp did not open | Joined to the stations by underground passage (Wikipedia ja), floor not stated. Not written: no floor |
| 2 | 阪急グランドビル | Wikipedia ja; office.hankyu-hanshin.co.jp and hankyu32.hankyu.co.jp did not open | Nothing new |
| 3 | NU茶屋町 | Wikipedia ja, Osaka City umeda02-1, web search; nu-chayamachi.com did not open | No statement found |
| 4 | ギャザ阪急 (阪急ターミナルビル) | Osaka City umeda04-3, umeda04-1, umeda02-1, Wikipedia ja | B1 to the north gate by elevator ⑤ and an underground passage: already in the data as `c34`. Nothing names ギャザ阪急 |
| 5 | 梅田楽天地ビル | web search, Osaka City umeda05-1 | No statement found |
| 6 | 堂島アーバンライフ | web search, Osaka City umeda05-2 | No statement found |
| 7 | EXCEL UMEDA | web search | No statement found; the building was not identified |
| 8 | ACTⅢ | web search | No statement found; the building was not identified |
| 9 | GUILDビル | web search | No statement found; the building was not identified |
| 10 | 阪急芝田町ビル | web search, Osaka City umeda02-1 and umeda02-2 | No statement found |

No source says that any of the ten is not connected. The 94 places without a route stay as they are. Not searched: web.archive.org, the JR West station map, the drawings in the map PDFs (text only).


## Research round of 2026-12-07 (groups A, B, C and E)

Pages read on 2026-12-07, before the research cutoff of 2026-12-10. The work landed on `research/groups-a-b-c-e`, which builds on `research/grand-front-floor-links` and `research/remaining-floor-links`. The full notes for each group are in `TODOS.md` under "Deferred from plan: docs/designs/find-missing-shops-and-links.md". The letters are the ones that `TODOS.md` section uses: A and B are groups A and B of the design document; C is only the 北改札 island, a part of its group C, and E is only the department stores, a part of its group E. Source ids are the ones in `data/umeda-zones.json`. Nothing below was checked on site.

- **Group A (the 10 buildings of the table above):** nothing entered. No statement was good enough for a connector, so all ten stay 「沒有收錄」. Leads kept for a later round (not entered, single or weak sources): a B2 office entrance of ハービスENT from ガーデンアベニュー (a private guide site); 阪急グランドビル on the 南北コンコース at 1F and the 東西通路 at 2F (a 阪急電鉄 drawing of 2012); NU茶屋町 along the street from 茶屋町口 with some steps (tourism bureau, no lift stops listed). Correction to row 4 of the table: ギャザ阪急 (芝田1-3-1) is not 阪急ターミナルビル (芝田1-1-4). herbis.jp, nu-chayamachi.com, hankyu32.hankyu.co.jp, h-sanbangai.com and osgroup.co.jp timed out again.
- **Group B (19 statements with no place in the data):** nothing entered. Found but not entered: ガーデンアベニュー from 阪神 西改札 and 西梅田駅 北改札 west to 西梅田公園, with a lift to the street at the west end (city map umeda05-2, no floor printed); 阪急三番街 北館 and 南館 crossed on 1F and B2 only (a guide site); the 駅前ビル meeting ディアモール on B2 (press, not per building); 東梅田駅 exit 8 to 駅前第4ビル by a slope then stairs (station drawing). Nothing new found for: 阪急サン広場地下通り, the ホワイティ entrances of 阪急グランドビル, 阪急三番街, ツインタワーズ and HEPナビオ, and whether HEP FIVE meets ホワイティ on B1 or B2 (the statements already held for them are in `unplaced` of `data/umeda-zones.json`).
- **Group C (the 北改札 island):** partly done. Entered: the city's lift 28 from 北改札前 B1 to the deck on 2F (`x03`) and from the street to the deck (`x05`), both `osaka-city-bf-umeda02-3`; the deck to ヨドバシ梅田タワー 2F (`x04`, `avwatch-yodobashi-2017` and `osaka-city-bf-umeda05-3`, `step_free: unknown`); 阪急 大阪梅田 1F–2F–3F by lift ❷ (`x01`, `x02`, `hankyu-umeda-map-2026` and `hankyu-umeda-ev-2019`). `c34` now names the lift by the city's number 2 (`osaka-city-bf-text-2025`). Taken out in review: guessed deck links to ノースゲートビルディング 2F and グランフロント大阪 南館 2F, because no source gives the floor on the far side. Open: whether `c35` and lift 28 are one lift (unconfirmed, kept apart); a sourced link from the island to the drawn corridors; the lifts of ヨドバシ梅田タワー B1–8F (links-umeda.jp did not open).
- **Group E (department stores):** partly done. Entered: 阪神梅田本店 B1–9F by its wheelchair-priority lifts (`x06`–`x13`, `hanshin-dept-service`); 8F is not in the building data, so `x13` joins 7F to 9F. `x07` (B1–1F) stays `step_free: unknown` until a B1 door of the store has a source. A guessed B1 door at ディアモール was taken out because it gave routes a shortcut through the store. Not entered: 阪急うめだ本店 and 大丸梅田店, which publish lift drawings but no list of stops. ルクア was done earlier (`w28`–`w33`).

Not yet recorded: the coverage numbers at the cutoff and a before figure for sourced-only coverage (the last item of that `TODOS.md` section).

## Offline copy (2026-12-09)

`sw.js` saves `index.html` and the six data files (`data/umeda-shop-info.json` since 2026-12-11) as one set at install, fetched past the browser's HTTP cache, under the cache `umeda-<version>`, and answers them from that set with no network wait. A file outside the set, a POST, or another host goes to the network. `tools/deploy.sh` writes the version into the deployed copy of `sw.js`: the first 12 characters of a SHA-256 over `index.html`, `sw.js` and the data files, so a changed deploy always has a new cache name and the repo copy needs no edit. A new worker installs the whole new set and then waits until every open page has sent it `take-over` (`skipWaiting`, then `clients.claim`), and it deletes the older `umeda-` caches. A page sends `take-over` once it has read all its data, or when its data failed to load or its main script threw, so a fixed deploy is never held behind a broken one; it sends it again when its tab comes back to the front. Taking over earlier could hand a page that is still loading the page of one deploy and the data of the next. A page that is open keeps what it already loaded, and the next open gets the new set. The repo copy keeps the version `unstamped` and then leaves every request to the network, so a page edited on localhost is never hidden by a saved copy. `tools/sw_check.test.mjs` runs `sw.js` against a fake cache and network, and checks that `deploy.sh` copies exactly the data files `sw.js` saves; `tools/sw_browser.test.mjs` opens the page in headless Chromium across two deploys (two open tabs hand over, an offline open gets the new set, a failed load or a throwing main script still lets a fixed deploy take over, and the page runs with no service worker); `tools/zone_reach.js` checks that `sw.js`, `deploy.sh` and the page list the same data files.
