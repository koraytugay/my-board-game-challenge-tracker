# Board Game Challenge Tracker

Read `PLAN.md` first: it is the source of truth (decisions, structure, design rules, challenge-writing agreement, what each game page contains). To add a game, use the `/new-game` skill.

Standing rules from the owner:
- **Commit and push after every change.**
- Vanilla HTML/CSS/JS only; no framework, no build step. Never use or ask for the Supabase `service_role` key.
- **Never use gradient/fading-colour page backgrounds.** Use real art (box-art crop) or an illustrated scene.
- No hover motion. Symmetric shapes. Never copy another game's signature look.
- Challenges must be real achievements that are easy to verify afterwards; fewer is fine. Propose custom challenges as a numbered list and wait for the owner's picks.
- The site has real user data. Never rename or remove a challenge id (progress is stored by game slug + challenge id); reword titles in place instead. Database changes must keep existing rows.
