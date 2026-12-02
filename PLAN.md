# My Board Game Challenge Tracker: hand-off

This is the source of truth for any agent or person continuing the work. Read it fully first. `FUTURE.md` holds parked ideas and Supabase caveats (nothing there is decided). To add a game, use the **`/new-game` skill** (`.claude/skills/new-game/SKILL.md`).

**Status:** the site is live with **real user data**: challenge ids and game slugs are permanent (progress is keyed by them), and database changes must preserve existing rows. Seven pieces exist: home page, accounts, challenge modal with date/notes/photos, a shared page engine, a shared design base, and six game pages (Cascadia, Calico, ROVE, Cyberion, Destinies, Point Galaxy).

## 1. What this is

A playful, colourful static site (GitHub Pages: https://koraytugay.github.io/my-board-game-challenge-tracker/, repo `koraytugay/my-board-game-challenge-tracker`) where the owner (Koray) tracks **achievements for board games**. A home page has one card per game; each game has its own themed page listing its challenges. A challenge opens in a modal where you mark it done and can add a date, notes and photos.

Priorities: (1) each game page **resembles its game**, with the colour palette the most important thing; (2) the site as a whole is **consistent** (shared skeleton), colourful, simple; (3) accounts from the start so others can use it later.

## 2. Decisions (do not relitigate without asking)

| Area | Decision |
|---|---|
| Hosting / tech | GitHub Pages, **vanilla HTML/CSS/JS, no framework, no build step**. Not the owner's `kt-styles`; own identity, more colourful |
| Backend | **Supabase**, reusing an existing free project shared with another app. URL `https://uowppppahaisdtwoalyj.supabase.co`; the publishable key is in `js/config.js` and is safe to commit. **Never ask for or use the `service_role` key** |
| Auth | Username + password. Username becomes a hidden placeholder email `username@bgc-tracker.app`; "Confirm email" is off; sign-up returns a session immediately. Usernames: lowercase `[a-z0-9_]{3,20}`. No password reset (owner resets in the dashboard) |
| What is stored | Per user, per game: **play sessions** (date, note, photos, the achievement ids it ticked). An achievement is done when any session lists it. The older per-challenge rows (`bgc_completions`, `bgc:<slug>`) are kept but no longer written. Challenge definitions live in the repo as JSON, not in Supabase |
| Signed-out visitors | Use the site exactly like a signed-in user, saved in **localStorage** (`bgc:<slug>`, `{id:{done,date,note}}`). Separate from accounts, no import on sign-in (parked in FUTURE.md). Photos need an account |
| Marking done | **Only by logging a session** (owner's decision). Clicking an achievement opens a read-only view (sessions that ticked it with date and notes, and photos). The only way to un-do an achievement is deleting the session (or unticking it in that session). List/card stamps are non-clickable indicators |
| Public profiles | **Every account is public, read-only** (owner's decision): `?profile=<username>` on the home page or a game page shows that user's progress, sessions, notes and photos, with no Log/edit controls; the account area shows only "Viewing <name>" (a "My progress" button was removed at the owner's request). The parameter is carried between home and game pages. SQL `007_public_profiles.sql` (username lookup function `bgc_profile_id`, read-all policies on `bgc_sessions` and the `bgc-photos` bucket). Because sessions are readable by anyone, **every read in `js/backend.js` filters by `user_id`**; never rely on RLS to pick the signed-in user's rows |
| Game list | Hand-curated `data/games.json`; games are added one at a time |
| Workflow | **Commit and push after every change** (owner's standing instruction). End commits with the attribution line from the session |

## 3. Supabase

SQL the owner has run, in order: `supabase/setup.sql`, `002_details.sql`, `003_done_flag.sql`, `004_photos.sql`, `005_sessions.sql`, `006_sessions_from_completions.sql` (turns achievements marked done the old way into one session each; adds rows only, idempotent; until run, signed-in users do not see their older achievements as done). **`007_public_profiles.sql` must be run** for profile links to work; until then a profile link says there is no such profile.

- Table `public.bgc_completions`, key `(user_id, game_slug, challenge_id)`. Columns: `user_id` (default `auth.uid()`, references `auth.users`, cascade delete), `game_slug`, `challenge_id`, `completed_at`, `completed_on date null`, `note text`, `done boolean default true`. RLS: read, insert, update, delete own rows only.
- Table `public.bgc_sessions` (005): `id uuid` (made in the browser), `user_id`, `game_slug`, `played_on date`, `note`, `challenge_ids text[]` (zero or more), `created_at`; RLS own rows only. **Sessions are the record**: done = listed in a session (`isDone` in `js/game-page.js`; home counts via `BGC.completions()`, which reads sessions). The Sessions panel sits at the bottom of each game page; "Log a session" opens the session window (date, notes, photos, achievement checklist; autosaves; Delete session). An achievement that is not done offers "Log a session with this" (a new session with it ticked, saved at once). Photos: sessions use `<user id>/<game>/session-<id>/<timestamp>.jpg`; photos added to an achievement before sessions (`<user>/<game>/<challenge>/`) are shown view-only in its read-only view. Signed out: localStorage `bgc-sessions:<slug>`; old `bgc:<slug>` done entries become one session each on first read (`js/store.js`).
- Private storage bucket `bgc-photos`, RLS by folder `<user id>/<game>/<challenge>/<timestamp>.jpg`, 2 MB limit, image/jpeg only. Shared 1 GB free storage with the owner's other app.
- Photos are resized in the browser first (`js/photos.js`: longest side 2000 px, JPEG quality 0.9 lowered if above 1.5 MB, floor 0.5); max 6 per challenge; lightbox viewer with prev/next, arrow keys, Esc.
- `js/backend.js` is the **only** file that talks to Supabase. API: `signUp`, `signIn`, `signOut`, `user()`, `onAuthChange`, `completions()` (done ids per game from sessions, for the home page), `photoList`, `photoAdd`, `photoRemove`, `sessions(slug)`, `saveSession(slug, s)`, `removeSession(slug, id)`. `js/store.js` picks account vs localStorage.
- To wipe this site's data (owner-run SQL): `delete from public.bgc_completions; delete from auth.users where email like '%@bgc-tracker.app';` plus emptying the `bgc-photos` bucket in the dashboard.

## 4. Code structure

```
index.html, css/site.css, js/home.js      home page (card grid from data/games.json)
css/components.css                         buttons, auth dialog, challenge modal, photos, lightbox (variable-driven)
css/game-base.css                          shared skeleton for every game page (see section 5)
js/game-page.js                            the shared page engine: GamePage.init(cfg)
js/modal.js, photos.js, auth-ui.js         modal (session editor that autosaves, or read-only achievement view), photo resize, account area
js/backend.js, store.js, config.js         data access (section 3)
games/<slug>/index.html                    thin page: only <title>, the game's Google Fonts link, stylesheets and scripts (copy an existing one)
games/<slug>/page.js                       GamePage.init config
games/<slug>/theme.css                     tokens + signature details
games/<slug>/challenges.json               challenge definitions
games/<slug>/box.jpg                       box art (home card + blurred page background)
data/games.json                            slug, name, blurb, box, total, colors[4]
```

### `challenges.json`
```json
{ "meta": { "name": "Point Galaxy", "title": "Point Galaxy", "subtitle": "Solo Achievements", "progressTitle": "Galaxy Master", "unit": "achievements", "footer": "Credits line. Sign in to track your progress." },
  "groups": [ { "id": "scenarios", "title": "...", "blurb": "...", "kind": "list|cards|scenario",
    "counts": false,
    "items": [ { "id": "stable-descriptive-id", "title": "...", "source": "official|custom", "blurb": "optional" } ] } ],
  "trail": [ { "at": 4, "name": "Level I", "color": "optional key into cfg.trailColors" } ] }
```
- `meta` drives the page skeleton (the engine renders it, so game pages have no markup of their own): `name` (tab title "<name> Challenges"), `title` (hero text, exact case), `subtitle`, `progressTitle` (the trail card heading), `unit` (word after the count, e.g. achievements, challenges, deeds), `footer` (plain text, credit the rulebook and say "the other challenges are custom" when true).
- `kind: "cards"` or `"scenario"` render as cards (title in a header strip + `cfg.detail`/`cfg.card` body); anything else renders as plain **rows**. `counts:false` excludes a group from progress (Cascadia's solo ranks).
- **The last trail `at` must equal the number of counted challenges**, and `total` in `data/games.json` must match too (typed by hand; recompute after every add or cut). Trail has about 5 stops spread at roughly 20/40/60/80/100%.
- **Ids are descriptive slugs** (`exp-babybots`, `normal-score-80-points`); a number appears only when it is the game's own (`scn-05`). They are database keys: never rename or reuse once real data exists.

### `GamePage.init(cfg)` (js/game-page.js)
`slug` (required), `dataUrl`, `titleHTML` (hero HTML instead of `meta.title`, e.g. ROVE's planet "O"), `scene` (HTML inserted before the page wrapper, e.g. ROVE's fixed landscape), `detail(item)` (HTML shown in the modal and card body), `badge(item)`, `card(item,i)` (full custom card HTML), `row(item,i)` (custom row HTML), `trailColors`, `onTrail(stopsEl)`, `onSync(n,total)`. The engine builds the whole page (top bar with `#account`, hero, progress card with `#stops`/`#fill`/`#doneCount`/`#totalCount`, `#groups`, footer, `#toast`) from `meta` right after load, so `auth-ui.js` looks up `#account` lazily. Done state is shown by un-hiding the `.status` element; the aria label comes from the item title.

## 5. Design system: shared base + one signature per game

`css/game-base.css` owns layout, spacing, the progress trail, section panels, rows, cards, stamp position/size and modal tokens. A game's `theme.css` **only sets tokens** (`--font-head --font-body --ink --ink-soft --accent --on-accent --bar-ink --panel --panel-border --panel-radius --panel-shadow --row-bg --row-border --done-bg --done-border --modal-bg --track-bg --track-fill --stop-off --stop-on --bg-color --bg-blur --bg-wash --bg-pos`) and adds its **signature details**: the hero title, a panel flourish, section label shape and colours (`.paper:nth-of-type(n) { --sect: ... }`), and the **thematic done stamp** (drawn on `.status`, `::before`, `::after`; a mask checkmark is the usual trick). A theme is ~50-120 lines. Calico's and Cascadia's are longer only because of their card art.

Signatures today: Cascadia (wood signs, parchment with an inner rim, hex stamp, box-art crop background), Calico (dashed stitching, purple sewing-button stamp), ROVE (fixed desert landscape, striped-planet "O" and stamp, a rover that drives along the trail), Cyberion (riveted metal panels, cog stamp, stencil font), Destinies (gold double-line panels, ribbon labels, ember seal stamp, dark theme), Point Galaxy (white title on a dark badge, planet-colour section labels, ringed-planet stamp).

**Rules** (owner feedback; follow them):
- **Rows are the default** (number, text, stamp). Use cards only where the game has real cards (scenarios). Emoji/icons only where they **carry information** (Cascadia animals, Calico cats and buttons), never decoration (this was tried on Point Galaxy and rejected as "too much like a toy").
- **No hover motion** (the owner gets motion-sick). **Symmetry** everywhere (equal shadows and borders on all sides).
- **Never copy another game's signature** (Calico's stitching on Point Galaxy was rejected). Each page must be unique and resemble its game, but share the skeleton.
- **Background:** blurred box art plus a wash. **The `url()` must be set in the theme itself** (`body::before { background-image: url('box.jpg'); }`), never through a CSS variable: a relative url inside a custom property resolves next to the shared stylesheet and breaks. Choose `--bg-pos` so the art's own lettering is not behind the page title. **Never use a fading-colour gradient as the page background** (the owner calls it "that AI looking fading colors thing"; a sky-to-forest gradient on Cascadia was rejected as horrible). The background is always real art: a crop of the box art (like Calico's and Cascadia's `bg.jpg`, no lettering in the crop) or an illustrated scene (ROVE's landscape). If the box art really cannot work, use a plain flat colour, not a gradient.
- **Box covers inside the page were tried and removed** ("they just do not fit"). They still show on the home cards.
- Stop labels on the trail must not collide: keep names short, and check at 1200 px wide.
- Page transitions: cross-document view transition (fade, off for reduced motion) in `css/components.css`; Google Fonts stay on `display=swap` (`optional` was tried and rejected: it often showed a plain fallback font); the home header uses the same column as the game top bar so the account area does not move; progress bars only animate after the first real data (`html.ready`); the last loaded progress is cached in localStorage (`bgc-cache:home`, `bgc-cache:<slug>`, display only) and drawn at once on the next visit.
- Fonts via Google Fonts links in the page `<head>` (a display font and a body font that fit the game). Palette first: sample the box art, then build.

## 6. Challenge-writing agreement

- A challenge is an **achievement you sit down at the table for**: win the game in a certain way, or complete something concrete. It gives the session a purpose.
- **Easy to verify afterwards.** If you would have to remember or track something during play ("carry five items at once", "roll an automatic success"), it is not a challenge. No incidental unlocks.
- Good shapes: win on a harder setting, win with a specific character/faction/map, win with a handicap or restriction, hit a score or end condition, finish a scenario or campaign, win at a player count (only when winning is individual-vs-individual, and then say so clearly).
- **Fewer is fine.** 5 or 10 is fine; never pad to 30. Win streaks need tracking across sessions and were rejected (ROVE's three streaks remain only because the owner chose to keep them).
- **Rulebook-derived challenges stay** (difficulty settings, scenarios, expansions, solo modes, official goals). The agreement governs the custom ones.
- Word success in the game's own terms (Destinies is competitive: "fulfil your Destiny first", not "win").
- Workflow for custom ideas: **list them numbered, per game, and wait**. The owner replies with the numbers to keep. Do not add custom challenges before that.

## 7. Games built (what exists and why)

- **Cascadia** (`games/cascadia/`, 50 counted): all from the rulebook: 15 scenarios (objectives are icons decoded from the key on rulebook p.12), 25 Normal-game and 10 Rule-restriction achievements (p.14), plus 6 solo ranks that do not count (`counts:false`). Trail at 8/16/24/32/40/50 like the rulebook's hiking chart. Owner double-checked the decoded scenarios 8, 14, 15.
- **Calico** (`games/calico/`, 30): all from the rulebook: 10 scenarios (icons decoded from pp.12-13; the cat objectives were confirmed by the owner), 15 normal, 5 rule restrictions. Trail 4/8/13/18/24/30 (Budding Quilter is the 4th step). Background `bg.jpg` is a crop of the box art.
- **ROVE** (`games/rove/`, 15): 3 official difficulties (hand size 5/4/3) plus custom: win before the deck runs out, win with 5 cards in hand, "grounded modules" (no Coil/Brain/Laser, at most 1 / no / at most 2 module abilities, on Hard/Impossible), three win streaks. Trimmed from 21 in the owner's review.
- **Cyberion** (`games/cyberion/`, 18): the rulebook lists no achievements, so they come from its rule options: Support tokens 2/1/0 (5, 4, 3 retired as too easy), 6 expansions, two-player coop, plus custom feats (no Failsafe loss, Devious Cog level V once/twice, repair 3 machines in a turn, no Support discard). Owner removed impossible ones and the Long Haul group.
- **Destinies** (`games/destinies/`, 20): scanned rulebook with no achievements; built from its structure: 5 scenarios (only "The Nature of the Beast" is named; the campaign ones are "Campaign: Scenario 1-4", renamable), solo Explorer/Challenger, two/three players, heroes (Soldier, Nun, Woodsman), Destiny paths and Finale. Owner trimmed 31 to 20 and rewrote wins as "fulfil your Destiny". Dark ember theme from the box art.
- **Point Galaxy** (`games/point-galaxy/`, 27): the **15 official solo achievements from rulebook p.14** (score 50-70 by 5; suns 10/15; planets 20/25/30; moons 10/15; all 7 research symbols; rockets 7/12), 3 "defeat the AI on Easy/Medium/Hard" (from the solo scoring rules p.13), and 9 owner-approved customs (75/80 points, 20 sun points, one/two full 7-planet Solar Systems, win without Asteroid points, win without Moons, earn 5 Rocket Tokens, beat Hard AI by 15). Rejected ideas: first in Asteroids, score in all categories, 5-player win, wins at each player count, Wormhole 7-planet system, 5+ Solar Systems.
- **Welcome To...** (`games/welcome-to/`, 10, Blue Cocker Games / Deep Water Games, designed by Benoit Turpin; rulebook is a text PDF, 12 pages): **a solo page** (owner: "this page is solo specific mostly, so challenges must be solo"; the first version had multiplayer wins and the expert rules, which were removed). The rulebook has no achievements list, so the 10 come from its solo rules: fulfil all three City Plans before the Solo card appears, end the game by building every house, hire at least six temps (the solo minimum for the 7-point bonus), plus the 7 advanced City Plans (p.10), all marked official. Custom ideas not added yet; the owner has been shown a numbered list. Cream sketch-paper theme from the box: red script title with blue outline, teal sign labels, a marquee row of mustard bulbs on the progress card, little red house as the done stamp, heading "Your Perfect Home". Trail Intern, Surveyor, Foreman, Architect, Best Architect at 2, 4, 6, 8, 10. Box art from the collection data is only 492 px, so the page background is the blurred box under a cream wash.
- **That's Pretty Clever!** (`games/thats-pretty-clever/`, 16, Ganz schön clever by Wolfgang Warsch, Schmidt Spiele / Stronghold Games; text PDF, 8 pages): the rulebook has no achievements list, so the 8 official ones are its **solo score table** (p.8): 140+, 160+, 180+, 200+, 220+, 240+, 260+, more than 280, each with the table's rank name. "Try harder!" (< 140) was left out as not an achievement. 8 owner-picked customs (all of the list except "win a 4-player game"): full yellow, all blue, last green field, full orange, full purple, every fox, 30+ in every colour area, solo 200+ without a Reroll. Theme from the box: night-navy, neon-blue glow; dark score-sheet panels with a neon-blue rim, die-shaped section labels in die colours, die stamp with a check. Hero split into the box's two lines (white "That's Pretty", dark neon-ringed "Clever!"). Trail Pretty Good, Hats Off, Impressive, Genius, So Clever at 3/6/10/13/16. Art: Geekdo pic8014078; `bg.jpg` is the dice crop without lettering.
- **Harmonies** (`games/harmonies/`, 18, Johan Benvenuto, Libellud; text PDF, 7 sheets / 11 pages): **solo page**. The rulebook has no achievements list, so the 9 official ones come from its solo sun table (p.11): the 8 score thresholds 40/70/90/110/130/140/150/160 (1-8 suns) and the table's maximum of 11 suns (160+, Side A, no Nature's Spirit). 9 owner-picked customs: 20+ points from Trees / Mountains / Fields / Buildings, 19+ River (Side A), 4 Islands (Side B), 50+ from Landscapes, complete 3 Animal cards, 60+ from Animal cards (the owner lowered the last four from 5 / 60 / 6 / 70). Rejected: 110+ in each of the four board/Spirit setups, score in all five landscapes with 4 cards, 90+ without a Building. Theme from the box: sun yellow, indigo/bright blue lion, teal, ochre and plum hills; white outlined title, a symmetric striped-hills band on the progress card, gold-ended section labels, lion's-mane done stamp. Trail Field, River, Forest, Mountain, Harmony at 4/7/11/14/18. Art: Geekdo pic8026369; `box.jpg` is the lion crop without lettering and is also the background.
- **Onirim** (`games/onirim/`, 30, Shadi Torbey, Z-Man Games 2014 rulebooks / inPatience box; two text PDFs, rules 12 pages and Book of Expansions 16): no achievements list, so the 18 official ones are its modes: basic game solo and with two players, the 7 expansions, the 6 harder variants (Lost Steps, Impending Overload, Scatter the Ruins, Darker Premonitions with 5 and with 6, Intersections; Glyphs and Door to the Oniverse have none), and the 3 Little Incubus levels. 12 owner-picked customs: basic game with 10+ / 20+ cards left in the deck, no Key discarded, 3+ Keys in hand, all 10 Nightmares discarded; two / three / all seven expansions combined, Book of Steps + Glyphs, Book of Steps without a spell, Dreamcatchers with all 4 left / both Failsafe Books unused. Rejected: 6+ Towers in the row, 3+ Denizens left, two-player silent win. Dark theme from the box: midnight indigo, crayon blues, chunky white title ringed in black; a labyrinth border on the progress card, arched Door section labels in the four Door colours (plus violet and teal), Door stamp. Trail Library, Garden, Aquarium, Observatory, Oniverse at 6/12/18/24/30. Art: a 1386 px cover the owner linked (Amazon `713bzw1sgwL`); `box.jpg` is the title crop, `bg.jpg` the Nightmare crop without lettering.
- **Witchcraft!** (`games/witchcraft/`, 16, David Thompson, Roger Tankersley & Trevor Benjamin, Salt & Pepper Games / 25th Century Games; two text PDFs, rulebook and Tales of Wildegrens, 24 pages each): solo-only game with no achievements list, so all 16 are official modes: found Innocent on the easier / standard / harder Persuasion start (rulebook p.6), the 9 tales (7 and 8 are scored: at least "Victory"), and Major and Epic Victory for tales 7 and 8. Custom ideas not added yet; the owner has been shown a numbered list. Theme from the box: indigo night (blurred box art), moonlit cream panels, white swash title, a thorny bramble on the progress card, labels with an inner firelight line, witch's hat stamp. Trail Unease, Concern, Terror, Trial, Innocent at 3/6/10/13/16. Art: the owner's `pic7442805.jpg`; `box.jpg` is the crop above the lettering and is also the background.
- Box art for most games came from the owner's collection data (https://github.com/koraytugay/my-board-game-collection, local clone `~/github/koraytugay/my-board-game-collection`, `images/`) or a Geekdo image link the owner supplied.

## 8. Local development

- Serve: `python3 -m http.server <port> --bind 127.0.0.1` from the repo root (a port was kept in `/tmp/bgc_port`; pick any free port). Pages also work from the browser address `http://127.0.0.1:<port>/games/<slug>/index.html`.
- Screenshot to check a page (headless Chrome): `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1200,1500 --virtual-time-budget=6000 --screenshot=out.png http://127.0.0.1:<port>/games/<slug>/index.html`, then view the PNG. Canvas `toBlob` tests hang in headless Chrome, so the photo resize was never verified automatically.
- macOS: `sed -i` needs `-i ''`; prefer Python for multi-line edits. `pdftotext` and `pdftoppm` (poppler) are installed; rulebooks are often scans with no text layer, so render pages with `pdftoppm -r 95 -jpeg` and read the images.
- Scratch files go in the session scratchpad, not in the repo.

## 9. Open items

- `data/games.json` totals and each page's trail are maintained by hand; there is no script to check them (a small check script would be a good addition).
- Parked in `FUTURE.md`: import browser progress into the account on first sign-in, account deletion button, retiring challenges, optimistic saves, rarity. Public profiles are built (read-only links, section 2); comparing with friends is still parked. Captcha on sign-up is deferred.
- Cover art inside the game pages was removed; if revisited, find a per-theme placement.
- Cascadia and Calico use many emoji/icons that the owner explicitly likes; keep them.
