# Design: Shop fronts and name signs in the first-person view

Written on 2026-12-09 by a background lane, not by /office-hours.
Branch: claude/scene-shopfronts
Repo: chihgeorge/maze-game
Status: The owner chose the direction on 2026-12-09. The details below are the lane's choices. `/review`, `/qa` and the ship review ran after this note was written. What they changed is marked below as changed by the review, by QA or by the ship review; what they left open is in `TODOS.md` under "Follow-ups to shop fronts in the first-person view".
Changes: `PLAN.md` "Not in scope" (the "Textures" line), section 4 (signs), section 14 (fog), section 18 (self-checks) and one known weak point. Each changed line is marked "Changed 2026-12-09" or "Added 2026-12-09" there.
Removed 2026-12-10 at the owner's request: the grey "?" token, the petals and the romaji reading under a name. Lines below that describe them are marked.

## The owner's decision

The owner wants the first-person walking view to show the scenery near the walker, the way a car's driving display shows the road around the car.

The main session looked for real imagery on 2026-12-09 and reported this (not checked again in this lane):

- MLIT indoor maps: none for Osaka.
- PLATEAU Osaka: above ground only.
- Mapillary: no underground images found.
- Google Street View: may not be shown beside a map that is not Google's.

So there is no open, continuous picture or 3D model of the Umeda underground.

The owner then chose (2026-12-09): draw the shop fronts and their name signs along the corridor in the first-person view, from the shop data the page already has. Drawn, not photographed. It must work with no signal and on a phone (375 x 812) by the freeze on 2026-12-18.

## What the view drew before

- Floor, walls 3 m to each side of every flat corridor, ceiling lights, route arrows.
- Each shop of `data/umeda-underground.json` was a round token on a stem, 2.4 m across, standing at the shop's own point. The walls did not hide it, so a token 30 m behind a wall showed through the wall.
- A token that would stand in the middle of the corridor was pushed to the wall on the side it had in the camera's view. That side could change when the camera turned.
- A token nearer than about 30 m had its name above it as outlined text. Names drew over each other and ran off the screen. In the densest view two names overlapped and two more were cut off at the edges.
- No shop front was drawn. A comment in `drawScene` said shop fronts would come with on-site data.

## What changes

All of this is in first person only. The flat map and the view from above draw the same pixels as before (checked, see "Checks").

1. **A front on the wall.** A shop with a point near a corridor gets a front on that corridor's wall: a pale panel from 0.3 m to 2.45 m and a band from 2.45 m to 3.05 m, both in the colour of the shop's kind. The front is drawn with its wall, so a nearer wall hides it. It is drawn only on the face of the wall that looks into the corridor.
2. **A round sign hung on the front.** The shop's token hangs before the front, 0.7 m inside the wall, its middle 2.2 m over the floor, 1.5 m across, with no stem. It keeps the icon, the grey "?" state and the petals (the grey state and the petals: removed 2026-12-10). A shop with no front keeps the old token on a stem at its own point.
3. **A name sign.** The name is dark text on a white board over the token. The board has a thin edge in the colour of the shop's kind (grey while the token is grey; removed 2026-12-10 with the grey token).
4. **The far wall is drawn before the near wall** of the same corridor, so a front on the far wall does not show through the near one. Before, the order was fixed, which did not matter while both walls had almost the same colour.
5. **One sentence in the credit line** says the fronts are a sketch: 「第一人稱裡的店面是示意圖：在通道的哪一邊依 OpenStreetMap，寬度、顏色和樣子不是實際的。」

No logo, no photo, no brand colour, no picture file, no network request, no new dependency, no new file for code, no new option or setting.

### Colour

A front and the edge of its name board use the colour of the shop's kind from the `KIND` table (restaurant, cafe, pharmacy and so on). They never use the colours of `OWN_ICON`, the table that gives ten named chains an icon of their own. 12 of the shops with a front are in that table (13 before the narrow-front rule of the review, which took away the front of one of them). A whole shop front in a chain's own colour would look more like that chain than a 4 px ring does, so the front stays with the kind. A self-check holds this.

A front keeps its kind's colour in every state. The token in front of it still shows the fog: grey with "?" until the player has answered 「在」. See "Open questions". (The fog and the 「在」 answer: removed 2026-12-10 at the owner's request; the token is drawn plain.)

## Which shops get a front

Rule (`frontOf`, `shopFronts` in `index.html`):

- The shop has a point (`draw`) and a floor.
- Take every flat corridor edge whose two ends are on that floor and that has a wall (a wall stops 3 m short of a junction; a corridor with under 0.5 m of wall has none).
- The nearest such corridor within 15 m (`FRONT_M`) of the shop's point gets the front. The distance is measured to the stretch that has a wall.
- The side is the side of the centre line the point is on. A point exactly on the centre line counts as the right of the edge's direction.
- The front is centred where the point meets the corridor, 4 m wide (`FRONT_W`). Two fronts on the same wall meet half-way, so they never overlap. The front stays between the wall's two ends.

Why 15 m: the wall is drawn 3 m from the centre line, and a first-row shop in an underground mall is a few metres deep, so its point is within about 15 m. A point farther away is more likely a shop of a second row or of a corridor that OpenStreetMap does not have. Drawing it on this wall would put a front where the walker sees another shop. The count at other distances is below; it is one constant.

Measured in the page on 2026-12-09, after the page's own floor correction:

| | Count |
|---|---|
| Shop entries with a point underground (`data/umeda-underground.json`): 405 shops and 9 toilets | 414 |
| Get a front (100 shops and 2 toilets), all on B1, on 31 corridor edges | 102 |
| No front: within 15 m of a B1 corridor, but with less than 1.5 m of wall left beside the neighbours (the narrow-front rule below) | 2 |
| No front: 15 m to 40 m from the nearest B1 corridor | 116 |
| No front: over 40 m from the nearest B1 corridor | 75 |
| No front: on B2, where the data has one flat corridor, 3 m long, too short for a wall | 119 |

All 100 shops with a front are shops the page counts as reachable (220 in all).

Fronts at other values of `FRONT_M`, counted before the narrow-front rule below (at 15 m that rule takes 2 away): 76 at 10 m, 104 at 15 m, 136 at 20 m, 175 at 25 m, 191 at 30 m, 220 at 40 m.

Of the 102 fronts, 81 have the full 4 m and 21 are narrower because a neighbour or the wall's end is close. A front left with less than 1.5 m, the width of its sign, is no front: 2 shops at one wall's end (three shops at one spot) keep their token on a stem at their own point. Before the review of 2026-12-09 those 2 had a sign and no panel, and two signs hung at exactly one spot. The busiest wall has 14 fronts on one side.

Shops that cannot get a front, because they have no point on a corridor side:

- The 256 mall guide shops in `data/umeda-zones.json` (86 of ディアモール大阪, 170 of ホワイティうめだ). The guides give a mall floor and a section name such as センターモール, not coordinates.
- The 993 building-floor entries of `data/umeda-buildings.json`. They have a building and a floor only.
- The 268 street shops of `data/umeda-buildings.json` have a point, but the first-person view never drew them and still does not: there is no route to them.

A front for a guide shop would need a point for each shop, or at least the order of the shops along each section. That is a data change and is not part of this work.

## How a name sign stays readable on a phone

- **Distance.** A sign has text only within 30 m (`NAME_M`). Before, the rule was "the token is 34 px or more", which is 30 m at 375 px wide and farther on a wider screen. The destination's sign has text at any distance, as before.
- **Text size.** 18 px bold within about 11 m, then smaller, never under 12 px (it was 11 px). The reading is 0.72 of that, never under 10 px.
- **The name is the sign's own.** The Japanese name is drawn as the data has it, because the walker matches it against the real sign. Under a name written only in kana the board has a second line with the reading from the page's existing `romaji()` (コクミン, kokumin). A name with kanji has no reading, as elsewhere on the page. 32 of the 102 entries with a front have a reading (30 shops and the 2 toilets); 29 have kanji and none. Before the narrow-front rule it was 34 of 104. (The reading: removed 2026-12-10 at the owner's request; a board has the name only.)
- **Long names.** A name wider than 24 units is cut with … and gets no reading (a kanji or kana counts 2 units, a Latin letter 1). None of the names with a front is that long; 12 of the 414 are.
- **Dark on white.** `#33402c` on a white board for the name and `#5f6857` for the reading, the page's two text colours. The text no longer sits on the scene's colours.
- **Neighbours.** Signs get room in this order: the destination, then the nearest. A sign whose board would cover a board already placed, or would sit under the icon of a nearer shop, has no text; its icon and its front still show. It gets its text as the walker comes nearer. This uses the map's existing `placeLabels`. Changed by the review: a board that would cover an exit sign has no text either; the destination's board gives way to no exit sign. Changed by QA (ISSUE-001): the destination's board is painted after every other sign and is not faded with distance, so no nearer sign is painted over it.
- **Shops that face each other.** A board opens away from the middle of the view: to the left for an icon on the left, to the right for one on the right. Two shops across the corridor from each other both keep their text.
- **Screen edge.** A board is kept inside the view. A shop whose icon is outside the view has no text.

Known limits:

- The signs of one wall hang in a line toward the far end of the corridor. Past about 12 m a nearer icon partly covers the next one. In the densest view two or three signs have text at one time.
- When this note was written, a nearer exit sign or a nearer token could cover a farther board, as tokens covered each other before. Changed by the review and QA: a board that would cover an exit sign has no text, and the destination's board is painted last (see "Neighbours" above).

## Cost per frame

What is added: at load, one pass over the shops and the corridor edges (once). Per frame, two filled shapes for each front within 50 m on a wall that is drawn, one text measurement or two for each shop within 30 m, and one rounded box and one or two lines of text for each sign that has text. The tokens with a front are smaller than before (1.5 m against 2.4 m), so the nearest ones fill fewer pixels.

Measured on 2026-12-09 in headless Chromium (Playwright 1.65), 375 x 812 at 2 device pixels for each CSS pixel, on a desktop. The pose: start 出口C-49, destination OUTBACK STEAKHOUSE（B1）, 40 m into the 299 m B1 corridor from node `osm-9320739993`. It is the spot with the most shops within 30 m ahead and 15 m to either side (8) on any flat corridor of 60 m or more. Each number is the time of one `render()` plus a one-pixel read-back, which makes the browser paint at once. Median and 95th percentile in ms, two runs of each build.

| View | Before | After |
|---|---|---|
| Walk view, 351 x 455, standing at the pose (300 frames) | 1.0 / 1.1 to 1.2 | 1.2 / 1.4 |
| Full-screen first person, 375 x 812, at the pose | 1.6 / 1.7 to 1.8 | 1.7 / 1.9 to 2.1 |
| Walk view, 60 m of walking round the pose (360 frames) | 1.5 / 2.0 to 2.8 | 1.2 / 2.6 |
| Full-screen, the same 60 m | 2.0 to 2.1 / 2.6 to 3.5 | 1.6 / 1.9 |
| Walk view at the pose, processor slowed 4 times | 4.3 to 4.5 / 4.9 to 5.8 | 4.7 to 4.9 / 5.5 to 6.0 |
| Full-screen at the pose, slowed 4 times | 6.6 to 6.8 / 7.9 to 8.1 | 6.9 to 7.3 / 7.7 to 8.5 |
| Walk view, the 60 m, slowed 4 times | 6.4 to 6.6 / 13.4 to 13.7 | 5.0 to 5.1 / 6.6 to 10.0 |
| Full-screen, the 60 m, slowed 4 times | 9.3 to 9.9 / 13.7 to 16.1 | 6.7 to 7.1 / 7.9 to 10.6 |

The page's own drawing calls without the read-back take 0.1 ms before and 0.1 to 0.2 ms after at the pose. The slowest single frame in a first pass over the 60 m was 4.9 ms before and 3.9 ms after. The budget is 33 ms.

So standing at the densest spot costs about 0.1 to 0.2 ms more (0.1 to 0.7 ms with the processor slowed 4 times), and walking costs less than before, because the nearest tokens are smaller. This is a desktop reading. The reading on the owner's phone is still the owner's step (`PLAN.md` section 19).

## Checks

Load-time checks in `selfCheck()`, with made-up corridors, shops and names (no count from the live data):

- Side: a point south of a corridor that runs east is on the right, a point north of it on the left, and the camera agrees; the same wall is on the left when the walker comes the other way.
- Distance: a front at 15 m, none at 15.1 m, none from a corridor of another floor; a shop past the end of a wall is measured from the end; the nearest corridor wins.
- No overlap on a wall: full width alone, half-way to a close neighbour, inside the wall's ends, never backwards for two shops at one spot. Added by the review: a front with no room for its sign is no front (the middle one of three shops at one spot, and one squeezed to 1.4 m).
- Building the fronts: stairs, another floor and a far shop get none; a wall stops short of a junction and the front with it; the sign stands 0.7 m inside the wall on the shop's side. Added by the ship review: a wall and its front begin 3 m after a junction at the corridor's start, and at the node itself on a bend; a corridor too short for a wall gets no front, and the shop beside it takes the next corridor's wall.
- Sign text: none past 30 m unless it is the destination; the reading under a kana-only name and none for kanji or Latin letters; a long name is cut and has no reading. (The reading checks: removed 2026-12-10 with the reading.)
- Name signs: the nearer sign is placed first and one that would cover it has no text; a board stays inside the view; two shops that face each other both keep their text.
- Colour: a front takes the colour of the shop's kind, not the colour kept for one named shop.

Two checks run on the live data after load, as rules and not counts. The first: no front is narrower than its sign (1.5 m; before the review the rule was "runs backwards"), is on a corridor of another floor than its shop, or overlaps its neighbour on the same wall. The second, added by the ship review: the map has at least one front, and each shop's sign and its wall panel are the same front.

Two more checks, added by the ship review, read the text a walk frame writes. They run in the deferred screen checks, on up to 4 walks to a shop that has a front, each stopped where its sign is ahead: in first person the destination's name board is written after every other sign, and the same place seen from above writes no shop's name but the destination's. Changed on 2026-12-10, with the 阪急うめだ本店 B1 shops: both fail when they read no walk (none of the first 12 shops with a front has its sign ahead on its route), so a data change cannot switch them off without a failure.

Each rule was broken once in a scratch copy of the page (side flipped, no distance limit, no half-way rule, no 30 m limit, no cut, the named shop's colour, no edge rule). The page's check failed each time.

Also checked by hand on 2026-12-09, in headless Chromium at 375 x 812: the flat map (home screen with a route, and free walking) gives the same canvas pixels in both builds. The view from above gives the same pixels at 40 m, 120 m and 200 m of the test walk when both builds start from an empty canvas. Free walking in first person at a junction draws fronts and signs with no error.

## Out of scope

- Any picture, texture, logo or brand colour, and any file loaded from the network.
- Real shop widths, doors, windows, and real corridor widths. The data has none.
- Fronts for the 256 guide shops, the 993 building-floor entries and the 268 street shops.
- Fronts in the view from above and on the flat map.
- Walls that hide the round signs. A sign of another corridor still shows through a wall, as tokens did before. Only the fronts are hidden by walls.
- Moving the destination pin (終). It still floats over the destination's own point, which for a shop with a front is some metres behind the wall that carries its sign.
- Text drawn flat on the wall. On a wall seen from along the corridor, 4 m of wall is about 40 px wide at 10 m, too narrow for a name.
- Any change to `data/*.json`, `sw.js`, `api/`, `.github/` or `tools/deploy.sh`.

## Not checked

- Nothing was run on a real phone, on WebKit or on Firefox. The frame times are desktop Chromium only.
- Nothing was checked on site. Whether a shop is on the left or the right comes from OpenStreetMap points rounded to 1 m. The page says so in its caveat line and now in the credit line.
- No check reads a front's colour or place back from the canvas. The rules are checked as functions, and since the ship review two checks read the text a walk frame writes (see "Checks"); the rest of the drawing was looked at in screenshots.
- The view from above was compared at three spots of one walk, not at every spot.
- The new colours were not measured for contrast against the wall. The name text is on white and uses the page's two text colours.
- Screen readers: the first-person view is a canvas, and the fronts add nothing to the hidden live region.
- When this note was written, `/review`, `/qa` and the ship steps had not run. Changed: they have since run, in the main session (see "Status" at the top).

## Open questions for the owner

1. **Front colour and the fog.** Fronts show their kind's colour from the start, while the token stays grey with "?" until the shop is confirmed. Recommendation: keep it. A grey front was tried first and could hardly be seen against the wall, so the scenery the owner asked for was lost. The other choice is a grey front until 「在」, which fits "走過就上色" more strictly. (No longer open: the grey token and the 「在」 answer were removed 2026-12-10 at the owner's request.)
2. **The round sign is smaller with a front** (1.5 m, hung at 2.2 m, no stem) than the token of `PLAN.md` section 4 (2.4 m on a stem). Recommendation: keep it. At full size the nearest token covered its own front and the two next to it.
3. **15 m.** 102 entries get a front. At 20 m it is 136, at 40 m 220, with more fronts on the wrong corridor. Recommendation: 15 m until someone has walked there.
4. **Guide shops.** 256 shops of ディアモール大阪 and ホワイティうめだ have no point, so those two malls show few fronts. Recommendation: after the freeze, look for a sourced position for each (the malls' own floor maps may not be traced), or leave them as list entries.
