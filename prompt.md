# Prompt for the next agent

Read `PLAN.md` in this project fully, then look at the approved design demo in `games/cascadia/` (serve it with `python3 -m http.server 8000` from the project root, then open http://127.0.0.1:8000/games/cascadia/index.html).

We're starting the real build now: Phase 1 (foundation) and then Phase 2, turning the Cascadia demo into the real themed page.

Follow the plan's decisions:
- Vanilla HTML, CSS and JS, hosted on GitHub Pages. No framework, and no `kt-styles`.
- Supabase Auth with username and password (no email, no verification; see "Username sign-up" in PLAN.md).
- Only completion state is stored in Supabase. Challenge definitions live in the repo as JSON.

Before writing any code, give me a short step list and tell me what you need from me, such as creating the Supabase project.
