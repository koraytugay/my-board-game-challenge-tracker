# My Board Game Challenge Tracker — Plan

> Status: **planning done; the real implementation has not started.** The only code is a throwaway **design demo** of the Cascadia page in `games/cascadia/` (see section 11). The owner approved its look ("exactly what I had in mind") and will start the real build in a later session. Do not start implementing until the owner says to.

This document is the hand-off for any agent (or person) continuing the work. Read all of it first.

---

## 1. What this site is

A **playful, colorful website** where the owner (Koray) tracks **challenges for board games**.

- The site has a **home page** with one card per game, and a **detail sub-page per game** that lists that game's challenges.
- The user **marks challenges as done / not done**. That is the whole interaction. Keep it simple: no dates, scores or notes.
- Challenges come from two sources:
  - **Official** challenges taken from the game's rulebook or website (e.g. the solo-mode challenges in `~/Downloads/Cascadia_Rules_bgg_.pdf`). These are extracted into the site.
  - **Custom** challenges the owner makes up when a game has none (or in addition).
- There will be **many games eventually**, but the list **grows slowly and is hand-curated**. Only Cascadia is decided so far. Do not design for games that have not been chosen.

## 2. What matters most (priorities)

1. **Each game's detail page must resemble the game.** The **color palette is the single most important thing**: get it right per game. Beyond color, use game box art (mostly) as a background, a fitting font, and small motifs (e.g. hexes for Cascadia). Third-party art should be used sparingly: mostly box art, maybe a small amount from rulebooks.
2. **The site as a whole must be consistent and colorful**: a shared skeleton and components, so it feels like one site even though every game page is themed differently.
3. **Simplicity of use**: done / not done checkboxes, nothing more.
4. **Accounts from the beginning**, so that others can sign up and use it later without any special key.

## 3. Decisions made

| Area | Decision |
|---|---|
| Hosting | **GitHub Pages**, static site |
| Tech | **Vanilla HTML, CSS and JS.** No framework, no build step required |
| Styling | **Not `kt-styles`** (the owner's shared design system for his other sites). This site must be **more colorful** and has its own identity |
| Backend | **Supabase**, reusing one of the owner's existing free projects (decided 2026-12-01; PocketBase on GCP was considered and dropped). The project is shared with another app, so this site's table is named `bgc_completions` to avoid collisions |
| Auth | **Supabase Auth, username + password. No email asked, no verification** (decided 2026-12-01, replaces email + verification). See "Username sign-up" below |
| Data in Supabase | **Only completion state.** A row = done, no row = not done |
| Challenge definitions | **JSON files in the repo**, not in Supabase |
| Game list | **Hand-curated** `data/games.json` |
| Challenge state | Done / not done only |
| Anonymous visitors | Use the site **exactly like a signed-in user** (done, date, notes), but everything is saved in **this browser's localStorage**, never in the database (decision changed 2026-12-01; read-only was the previous decision). Photos need an account. Browser data and account data are separate; no import on sign-in yet |
| Challenge detail | Clicking a challenge opens a **modal** in the game's theme: details, Done toggle, date completed, notes. Done can only be set inside the modal (the checkbox on each row/card is just an indicator). Photos planned as a second step (Supabase Storage, private bucket, resized in the browser) |
| Home page progress | From the account when signed in, otherwise from this browser |
| First game | **Cascadia** |

### Superseded idea (do NOT build)
An earlier plan used a passphrase-encrypted credential so only the owner could write. It was dropped in favor of real accounts with Row Level Security. There is **no** `crypto.js`, no encrypted blob, no passphrase unlock.

### Explicitly deferred (not now, but do not block them)
- Seeing other people's achievements / public profiles (would need a `profiles` table and an opt-in public-read policy).
- Captcha on sign-up (Supabase supports Turnstile / hCaptcha; turn on later).
- Accounts beyond username + password (Google/GitHub, magic link).

## 4. Data model (Supabase)

```sql
create table bgc_completions (
  user_id      uuid not null default auth.uid() references auth.users(id) on delete cascade,
  game_slug    text not null,
  challenge_id text not null,
  completed_at timestamptz not null default now(),
  primary key (user_id, game_slug, challenge_id)
);

alter table bgc_completions enable row level security;

create policy "read own"   on bgc_completions for select using (user_id = auth.uid());
create policy "insert own" on bgc_completions for insert with check (user_id = auth.uid());
create policy "delete own" on bgc_completions for delete using (user_id = auth.uid());
```

- Ticking a challenge inserts a row; unticking deletes it.
- The anon key is public by design. It is safe because RLS blocks everything without a valid session. Nothing needs to be hidden or encrypted.
- Supabase project settings to check when the owner creates it: **email confirmation OFF** (usernames, no real emails), **Site URL and redirect URLs set to the GitHub Pages URL**.
- Challenge `id`s in the JSON must be **stable** (never renumber or reuse), because they are the keys stored in Supabase.
- Until the project exists, build against a **placeholder config** (URL + anon key in one small config file).

### Username sign-up (how it works with Supabase)

Supabase Auth needs an email or phone for every account, so the site turns the username into a placeholder email that is never shown or mailed (e.g. `koray` -> `koray@<placeholder domain>`; confirm Supabase accepts the chosen domain when the project is created). Email confirmation is OFF, so no email is ever sent.

- Usernames: lowercase, 3-20 characters, letters, digits and `_`; checked in the page before sign-up. Uniqueness comes free, because Supabase rejects a duplicate email.
- Consequences: there is **no self-service password reset** (the owner can reset a password in the Supabase dashboard); captcha on sign-up becomes more important, since nothing slows bots down.
- RLS and the `completions` table are unchanged.

## 5. Design system

**Layers**
1. **Shared layer (`css/site.css`)**: layout, home page, header, challenge row, checkbox, progress bar, account dialog. Bright, playful, multi-color, rounded shapes, friendly type.
2. **Per-game theme layer (`games/<slug>/theme.css`)**: sets CSS variables and adds the game-specific look.

**Theming through CSS variables.** Shared components use only variables such as `--bg`, `--surface`, `--ink`, `--accent`, `--accent-2`, `--done`. A game page sets them and the whole page re-skins. The palette therefore lives in one small block per game, easy to review and change.

**Palette first.** For each game, sample the dominant colors from the box art, propose roughly 5–6 swatches, and **get the owner's approval before building the page**.

**Resemblance beyond color**: box art as a blurred/tinted full-bleed background, one or two fonts that fit the game, small SVG motifs, and optionally a rulebook crop.

**Reference material the owner pointed to** (look at these for taste and technique):
- `~/github/koraytugay/harmonies-solo` (also https://github.com/koraytugay/harmonies-solo): warm brown palette, PNG assets in `resources/`, small inline-SVG patterns as textures.
- `~/github/koraytugay/cartographers-deck-engine` (also https://koraytugay.github.io/cartographers-deck-engine/): parchment and gold look (`#fdf5e6`, `#f2e1c1`, `#8b4513`, `#5d4037`, `#daa520`, `#ffd700`, `#4b6f44`, `#a52a2a`), Google Fonts Crimson Text and Old Standard TT, full-bleed background art that cross-fades (`bg-layer`).
- `~/github/koraytugay/my-board-game-collection`: BGG collection data and images (`collection.xml`, `images/`). Possibly useful as a source of box art. Its `challenges.html` is a different kind of challenge (collection-wide) and is not part of this project.
- More examples are linked from https://github.com/koraytugay/koraytugay.github.io (the README itself lists none; the owner may supply URLs).
- Other board-game repos live in `~/github/koraytugay/` (next-station-*, trial-by-fire, etc.).

**Copyright note**: box art is used sparingly and for a personal-scale site. Prefer palette and CSS/SVG motifs over lots of third-party imagery.

## 6. Structure

```
index.html                       home: card grid, one card per game
css/site.css                     shared skeleton + components (variable-driven)
js/app.js                        load challenges, overlay completion state, toggle
js/auth.js                       sign up / sign in / sign out, session state
js/supabase.js                   client + placeholder config
data/games.json                  slug, name, blurb, box image, palette
games/<slug>/index.html          thin page: loads shared JS/CSS + its theme.css
games/<slug>/theme.css           palette variables + game-specific look
games/<slug>/challenges.json     challenge definitions (stable ids, source: official|custom)
games/<slug>/box.jpg             box art (+ optional extras)
PLAN.md                          this file
```

Challenge JSON shape (suggested): `{ "id": "stable-id", "title": "...", "description": "...", "source": "official" | "custom" }`.

## 7. Behavior details

- **Home page**: card grid in each game's palette with box art; shows name, short blurb, challenge count. When signed in, also progress bar and "x / y done", plus a "completed" badge at 100%. A site-wide total at the top (when signed in).
- **Game page**: themed; list of challenges with checkboxes. Signed-out: read-only, with a sign-in prompt. Challenge text is static JSON, so it renders even if Supabase is down.
- **Header**: sign in / sign up dialog (username + password), sign out. A new account can tick straight away.

## 8. Per-game workflow (repeatable)

1. Owner gives a source (rulebook PDF or website) and/or their own challenge ideas.
2. Agent extracts official challenges into `challenges.json`; owner reviews.
3. Agent samples the box art, proposes the palette; owner approves.
4. Agent builds the themed page and adds the game to `data/games.json`.

## 9. Phases

1. **Foundation**: shared CSS and JS, auth UI, home page with one card, GitHub Pages deploy. Owner creates the Supabase project; agent provides the SQL above plus the settings to check.
2. **Cascadia pilot**: extract solo challenges from `~/Downloads/Cascadia_Rules_bgg_.pdf`, choose palette from box art, build the themed page, test sign-up, sign-in and tick flow end to end.
3. **Home page polish**: cards, progress, the colorful identity.
4. **More games, one at a time** (none chosen yet).
5. **Later**: viewing others' achievements, captcha, other login methods.

## 10. Open items

- Supabase project: reusing an existing one (owner to give URL + anon key; check auth settings, see section 4). Read `FUTURE.md` first: parked ideas and Supabase caveats (pausing, email limits).
- Cascadia box art file and palette not chosen yet.
- No game other than Cascadia is decided.
- Exact name/URL of the GitHub repo and Pages site not decided.

## 11. Approved design example: `games/cascadia/` (demo, not production)

The owner reviewed this demo and loved it: **use it as the reference for the look and feel of every game page.** It is standalone (no Supabase, no login, progress saved in `localStorage` only) and was meant to be thrown away or reworked into the real structure above.

View it: `cd` to the project root, run `python3 -m http.server 8000`, open http://127.0.0.1:8000/games/cascadia/index.html (also works from `file://`).

Files:
- `index.html`: page markup and the rendering/toggle script.
- `theme.css`: the Cascadia theme. Palette variables are at the top (sky, lake, forest, elk, berry, parchment, wood, badge green, plus wildlife and habitat colors). This is the model for the per-game theme layer.
- `challenges.js`: all 50 official achievements from the rulebook, as JS (so it works from disk). In the real build, move to `challenges.json` with stable ids.
- `box.jpg` (box art).

What it demonstrates (reuse the ideas):
- Box art as a fixed full-bleed background under a gradient; wide light letter-spaced title (Josefin Sans) and a serif body (Lora) like the box and rulebook.
- Rulebook-style components: wooden "sign" headings, parchment panels with a green border, green score badges, wildlife tokens (colored circles) and habitat hexes (CSS clip-path).
- Scenario cards show the Wildlife Scoring Card letters (Bear, Elk, Salmon, Hawk, Fox) and decoded objective icons.
- A "hiking trail" progress bar with stops at 8/16/24/32/40/50 achievements, as on rulebook page 12.
- Done toggle: click a card or row; keyboard accessible (`role=checkbox`, Space/Enter).

Challenge content extracted from `~/Downloads/Cascadia_Rules_bgg_.pdf`: 15 Scenarios (page 13, objectives are icons decoded with the key on page 12), 25 Normal Game and 10 Rule Restrictions achievements (page 14), and 6 solo ranks (page 10, not counted toward the 50).

Items for the owner to double-check in the decoded scenarios: scenarios 8 and 15 (pinecone + 5 read as "end with at least 5 Nature Tokens"), scenario 14 (green-yellow hex read as Wetland, blue as River), and the "Fully score ..." wording from the key.

## 12. Build log

- **Done:** home page, shared CSS (`css/site.css`, `css/components.css`), auth dialog, `js/backend.js` (only Supabase access), `js/store.js` (account when signed in, localStorage otherwise), `js/modal.js` (challenge modal), real Cascadia page (`games/cascadia/index.html` + `page.js` + `challenges.json`).
- **SQL to run in Supabase, in order:** `supabase/setup.sql`, then `supabase/002_details.sql` (adds `completed_on`, `note`, and an update policy), then `supabase/003_done_flag.sql` (adds a `done` flag so date and notes can be filled in before marking done).
- **Calico page** (`games/calico/`): 30 achievements from the rulebook (10 scenarios, 15 normal game, 5 rule restrictions). Scenario icons were decoded from rulebook pages 12-13; owner confirmed the cat objectives ("Gain 5 cats" in scenarios 2 and 7, "Gain 3 of the same cat" in scenario 5). Rank steps are at achievements 4, 8, 13, 18, 24 and 30 (counted from the cat-head shapes on the page 10 track; owner confirmed Budding Quilter is the 4th). Box art choice still unconfirmed. Cascadia and Calico share `js/game-page.js`; each game supplies only a small `page.js` config.
- **ROVE page** (`games/rove/`) now runs on the shared engine too: 21 challenges (3 official difficulties, 18 custom), stamp is the striped planet from the logo with a checkmark.
- **Challenge ids:** unique within a game (`scn-01`, `normal-03`, `win-hard` ...). The database key is the pair `game_slug` + `challenge_id`, so the pair is globally unique (e.g. `calico` + `scn-01`). Never rename or reuse an id once real progress exists. **Convention for new games:** use descriptive slug ids (`exp-babybots`), not running numbers; keep a number only when it is the game's own (Scenario 5 is `scn-05`). All games now use descriptive ids (Cascadia and Calico lists were converted on 2026-12-01 while the site held no real data); scenario ids keep the printed scenario number.
- **Photos:** signed-in users can add up to 6 per challenge in the modal. Shrunk in the browser first (`js/photos.js`: longest side 2000px, JPEG quality 0.9, usually 400-900 KB, capped near 1.5 MB). Stored in the private Supabase bucket `bgc-photos` under `<user id>/<game>/<challenge>/<timestamp>.jpg`; run `supabase/004_photos.sql`. Storage is shared with the owner's other app on the same free project (1 GB).
- **Cyberion page** (`games/cyberion/`): the rulebook (Shadi Torbey, inPatience) lists **no official challenges**, so the 19 challenges come from its rule options (3 Support-token difficulty settings: 2, 1 and 0 tokens; 5, 4 and 3 were removed as too easy and their ids sup-5, sup-4, sup-3 are retired, 6 expansions, 4 two-player) plus 6 custom feats. Owner removed the impossible ones (win without the Battery, all expansions with no Support tokens) and the win-streak group; Cyberion ids are descriptive (`feat-no-failsafe-loss`) so removing a challenge never leaves a numbering gap. Box art from the owner's collection data. Stamp is a mustard cog; progress track is the 5 Mainframe levels at 4, 8, 11, 15, 19.
- **Not done yet:**  `data/games.json` totals are typed by hand.

- **Destinies page** (`games/destinies/`): the rulebook (Michał Gołębiowski & Filip Miłuński) is a scan with no official challenges, so the 20 challenges (trimmed from 31 by the owner) come from its structure (5 scenarios, 2 solo modes, 3 heroes, Destiny paths and Finales) plus custom feats. Only "The Nature of the Beast" is named in the rulebook; the four campaign scenarios are titled "Campaign: Scenario 1-4" and can be renamed freely (ids stay). Heroes (Soldier, Nun, Woodsman) are the ones shown in the rulebook's character screen. Theme follows the box art (midnight slate, ember orange, cream-gold title); stamp is an ember seal; trail is Wanderer, Pilgrim, Hero, Chosen, Legend at 4, 8, 12, 16, 20. Box art cropped from the rulebook cover.

## Challenge-writing agreement (decided with the owner after the Destinies page)

- A challenge is an **achievement you sit down at the table for**: win the game in a certain way, or complete something concrete. It must give the session a purpose.
- **Must be easy to verify afterwards.** If you would have to remember or track something during play ("carry five items at once", "roll an automatic success"), it is not a good challenge. No incidental unlocks or things that merely happen mid-game.
- Good shapes: win on a harder setting, win with a specific character/faction/map, win with a handicap or restriction, hit a score or end condition, complete a scenario or campaign, win at a given player count (only if winning is individual-vs-individual, say so clearly).
- **Fewer is fine.** Some games naturally offer 5 or 10 challenges. Never pad to 30.
- **Rulebook-derived challenges stay** (difficulty settings, scenarios, expansions, solo modes, official goals). The agreement above applies to the custom ones we invent.
- Wording: say what counts as success in the game's own terms (e.g. Destinies is competitive, so "fulfil your Destiny first", not "win").
- Destinies is to be trimmed to this standard; the owner trimmed it from 31 to 20, removing every incidental mid-game "feat" except moving a Skill Marker to space 1. Other pages (Cascadia, Calico, ROVE, Cyberion) may be revisited against the same bar.

- **Trim pass (owner-reviewed, after the agreement above):** ROVE 21 → 15 (cut bonus-3, one-card, no-cards, push-3, all-six, st-ladder; kept full-hand, at-most-1-ability and the three Long Haul streaks by the owner's choice). Cyberion 19 → 18 (cut feat-all-abilities; kept duo-two-or-fewer-tokens and feat-repair-3-in-a-turn by the owner's choice). Cascadia and Calico are entirely rulebook-derived, so untouched. Trails rescaled: ROVE 2, 4, 6, 9, 11, 13, 15; Cyberion 4, 8, 10, 14, 18.

- **Point Galaxy page** (`games/point-galaxy/`, AEG / Flatout Games; rulebook is a scan): the 15 official Solo Mode Achievements from rulebook page 14 (score 50-70 in steps of 5; suns 10/15; planets 20/25/30; moons 10/15; all 7 Research Symbols; rocket tokens 7/12), plus 3 "defeat the AI on Easy / Medium / Hard" challenges from the solo scoring rules (E/M/H). 18 total, no invented feats. Each achievement requires beating the AI opponent. Purple-to-magenta space theme, white rounded title on a dark badge, striped-planet stamp; trail Cadet, Pilot, Navigator, Captain, Master at 4, 8, 12, 15, 18. Cover art from the owner's link, cropped (title + planets) for the card.
- **Point Galaxy additions (owner-approved):** 9 custom challenges on top of the 15 official + 3 AI-difficulty ones, now 27 total: score 75+/80+, 20+ points from suns, finish one/two Solar Systems with all 7 unique planets, win without Asteroid points, win without a Moon card, earn 5 Rocket Tokens, defeat the Hard AI by 15+ points. Rejected ideas: Asteroids 1st, scoring in all six categories, 5-player win, multi-player-count wins, Wormhole 7-planet system, 5+ Solar Systems. Trail 5, 11, 16, 22, 27.

## Design system (shared base + one signature per game)

- `css/game-base.css` is the shared skeleton for game pages: layout, spacing, trail mechanics, sections, rows, cards, stamp position and size, modal tokens. A game's `theme.css` only sets tokens (fonts, colours, panel/row/track tokens, background) and adds its signature details (hero title, panel flourish, stamp art). A new game page should be ~50 lines of theme.
- **Background:** blurred box art plus a wash (`--bg-blur`, `--bg-wash`, `--bg-pos`). The `url()` for the image must be set in the theme itself (`body::before { background-image: url('box.jpg') }`), NOT through a CSS variable: a relative url inside a custom property resolves next to the shared stylesheet and breaks.
- **Rules:** rows (number, text, stamp) are the default; cards only where the game has real cards (scenarios). Emoji/icons only where they carry information (Cascadia animals, Calico cats and buttons), never decoration. Stamps are thematic per game. No hover motion, symmetric shapes, no copying another game's signature (e.g. Calico's stitching).
- **All six pages are on the base** (Cascadia, Calico, ROVE, Cyberion, Destinies, Point Galaxy). Cascadia's background is now a sky-to-forest gradient instead of the box photo.
- **Cover art:** every page shows its box cover in the progress card's header row (`.trail-top` > `img.cover`, 124px tall), beside the title, with the trail running full width underneath. Source is `box.jpg` (Cascadia, Calico, ROVE, Cyberion) or `cover.jpg` (Destinies, Point Galaxy, whose `box.jpg` is a landscape crop for the home card). A new game page needs the same `trail-top` markup.
