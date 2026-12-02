---
name: new-game
description: Add a new board game page to the Board Game Challenge Tracker from a rulebook (PDF) and cover art. Extracts official achievements, proposes custom ones for the owner to pick, builds the themed page on the shared base, registers the game on the home page, verifies with screenshots, and commits and pushes.
argument-hint: <rulebook path> [art path or URL] [game name]
---

# /new-game

Add a game to this site. The owner will usually pass a **rulebook** (often a scanned PDF in `~/Desktop` or `~/Downloads`) and some **art** (a file or an image URL, e.g. from Geekdo/BGG). Arguments: `$ARGUMENTS`.

First read `PLAN.md` (decisions, design rules, challenge-writing agreement) and `CLAUDE.md`. Look at an existing page for reference before writing anything: `games/point-galaxy/` (rows only), `games/cyberion/` (rows + cards), `games/destinies/` (dark theme).

If the rulebook or the game name is missing, ask once. If art is missing, look in `~/github/koraytugay/my-board-game-collection/images/` for the box art, otherwise ask. Do not ask other questions you can answer yourself.

## 1. Slug and files
Slug is kebab-case (`point-galaxy`). Create `games/<slug>/` with `index.html`, `page.js`, `theme.css`, `challenges.json`, `box.jpg` (and `bg.svg` or `bg.jpg` if the background is not the box).

## 2. Read the rulebook
- Try `pdftotext -layout file.pdf out.txt`. If it is empty, the PDF is a scan: render with `pdftoppm -r 95 -jpeg file.pdf <scratchpad>/p` and **Read the page images** (all pages: you need the whole game, not just the achievements page).
- Look for: an achievements or solo-mode achievements list (use it verbatim), scenarios or missions, difficulty settings, solo/AI modes and their levels, expansions, variants, player counts, characters/factions/maps. Note the publisher and designers for the footer.
- Download/save art into the scratchpad first; view it. Save `box.jpg` into the game folder: a decent-resolution crop (about 1000 px wide, landscape-ish ~16:9 to 4:3 works best for the home card, which shows a 150 px tall strip with `background-size: cover`). Avoid publisher logos and frame borders in the crop.

Card photos or a card/ability list are worth asking about when custom ideas depend on what is on the cards: count features and check that each idea is possible and not trivial before proposing it.

## 3. Challenges (follow the agreement in PLAN.md section 6)
1. **Official ones** (from the rulebook) go straight into `challenges.json`: achievements lists, difficulty levels, scenarios, expansions, solo modes. Keep them even if they look odd.
2. **Custom ones**: think of real achievements (win a certain way, finish something concrete, easy to verify afterwards, no mid-game tracking, no win streaks). **Do not add them yet.** After building the page with the official ones, show a **numbered list of custom ideas, per game, with a one-line reason each, and wait** for the owner's numbers. Then add exactly those.
3. Ids: descriptive slugs, unique per game, never numbers unless the game's own (`scn-05`). Groups: `kind: "list"` for rows (default), `"cards"`/`"scenario"` only when the game has real cards. Fewer is fine; 5 or 10 is fine.
4. Fill `trail` with about 5 named stops (names fit the theme and are short), last `at` equal to the counted total. Set `counts: false` on any group that should not count.

## 4. Build the page
- `index.html`: copy `games/point-galaxy/index.html` and change only the `<title>` and the Google Fonts `<link>`. The page markup is rendered by the engine from `meta` in `challenges.json` (see PLAN.md section 4): fill `meta` with `name`, `title` (hero text, exact case), `subtitle`, `progressTitle`, `unit` and `footer` (credit the rulebook's publisher/designers; say "the other challenges are custom" when there are custom ones). A hero needing markup (a logo letter) or a fixed decorative scene goes in `page.js` as `titleHTML` / `scene` (see `games/rove/page.js`).
- `page.js`: `GamePage.init({ slug: '<slug>', detail: () => '' });` for a rows-only game. Add `detail`/`card`/`row`/`badge` hooks only for real card art (see `games/cyberion/page.js`).
- `theme.css`: **palette first**: sample the box art (e.g. PIL `getcolors` on a downsized image), choose ~5-6 swatches, then write tokens (the full token list is in PLAN.md section 5) plus signature details: hero title treatment, a panel flourish, section label shape and `--sect` colours per `.paper:nth-of-type(n)`, and a **thematic done stamp** on `.status` (see existing themes for the mask-checkmark trick). Pick one or two Google Fonts that fit. Choose a background. **Preferred when the box art does not make a clean background** (lettering behind the title, low resolution, vague blob or cropped figure): a hand-written flat SVG scene, `bg.svg`; follow the recipe in PLAN.md section 5, "Illustrated backgrounds" (the owner loves this look). Otherwise: blurred box art with `body::before { background-image: url('box.jpg'); }` set **in the theme, not via a variable**, with `--bg-pos` placing the art so its own lettering is not behind the title; or an illustrated scene. **Never a fading-colour gradient background** (owner hates it); crop the box art without lettering (save as `bg.jpg`) if the full box does not work.
- Rules: rows by default; no decorative emoji; no hover motion; symmetric shapes; do not copy another game's signature; stop labels must not collide at 1200 px.
- Register in `data/games.json`: `{ "slug", "name", "blurb" (one playful line), "box": "games/<slug>/box.jpg", "total": <counted challenges>, "colors": [c1 border and solid progress bar, c2 title, c3 (unused), c4 accent] }`. Compute `total` from `challenges.json` with a script; never type it from memory.

## 5. Verify
Serve the repo (`python3 -m http.server <port> --bind 127.0.0.1`), screenshot the game page and the home page with headless Chrome (command in PLAN.md section 8), **view the PNGs** (include a tall 1200x2300 shot of the game page so the footer is visible, and a narrow 500x900 one), and fix: collisions in the trail labels, unreadable text, background art behind the title, footer or top bar unreadable on the background, wrong colours on the home card. Check that trail `at` values, `totalCount` and `games.json` total all match.

## 6. Document and ship
- Add a bullet for the game to `PLAN.md` section 7 (source of challenges, what is custom, rejected ideas, trail, theme/signature).
- **Commit and push** (end the commit message with the attribution line given in the session). Commit after the build, and again after each round of the owner's changes.
- Report briefly: what is official vs custom, the total, the look, and anything you were unsure about (e.g. names the rulebook does not give, decoded icons the owner should double-check). Then show the numbered custom-ideas list if not already agreed.
