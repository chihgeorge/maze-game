# TODOS

Deferred from the plan approved on 2026-12-04. The reasons come from the review record in `PLAN.md`.

## Deferred

- E6 Public host and offline copy. Needed before the on-site walks; publishing is the owner's call, and a service worker needs HTTPS.
- E7 Share a route by link, and restore the route after a reload. Underground signal loss loses the route on reload; both use the route in the address.
- E8 "走回去" return route at arrival. Not needed for the tests in this plan.
- E9 Name the nearest exit at arrival. Not needed for the tests in this plan.
- E10 A path for 「不在」 answers back to OpenStreetMap. Needs the backend decision.
- E12 Map missing corridors upstream in OpenStreetMap, on the owner's visit. Coverage is the real gap: 243 of 367 shops have no mapped path near them.
- F9 A feedback link. A stranger who finds a wrong turn has no way to say so; a public issue link needs the public repository (E6).
- A layout for rotated phones. Today the page only promises that nothing is cut off and every control can be reached by scrolling.
- A list behind 「店家圖鑑」. The counter has no list to open.
- A written design system (DESIGN.md). None exists; the colours and sizes live only in the plan and the page.
- Chinese names for shops. Left out by the owner's instruction of 2026-12-03; all names are Japanese, so the filter cannot match Chinese typing.
- Browser Back from the walk layout returns to the plan layout. Today Back leaves the page.
- Tell ramps from flat paths in the extractor. `tools/extract_corridor.py` says to fill this in by hand.

## Skipped on purpose

- E11 Vibration at each turn. iOS Safari has no vibration API, so half the phones would get nothing.

## Route end is far from the shop (found 2026-12-03)

After shops were measured to the corridor itself, 186 shops count as reachable, but for 115 of them the route ends at a corridor node more than 40 m from the shop, because a route can only end at the two ends of a corridor stretch. Fix: cut a node into the corridor opposite the shop in `tools/extract_corridor.py`. Set aside by the owner in favour of the connectivity graph (`docs/designs/umeda-connectivity-graph.md`). `PLAN.md` still says 79 reachable shops in several places.
