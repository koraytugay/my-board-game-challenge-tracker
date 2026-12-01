# Future considerations (not decided)

Ideas raised on 2026-11-30, parked for later discussion. Nothing here is a decision; `PLAN.md` stays the source of truth.

## Before the database goes live (cheap now, costly later)

1. **Save when each challenge was completed.** Add `completed_at timestamptz default now()` to `completions`. The UI can still show only done or not done; this keeps "recently completed" or a history possible later without losing data.
2. **Retiring challenges.** Ids are never reused, but challenges will be reworded or dropped. A `retired: true` flag in the JSON hides a challenge; existing completions are kept and not counted.
3. ~~Password reset~~: not possible with username sign-up (no email). The owner resets passwords in the Supabase dashboard when asked.
4. ~~Own email-sending service~~: not needed, since no email is sent (username sign-up, decided 2026-12-01). Only matters again if email sign-up comes back.
5. **Free projects are paused when inactive.** See the Supabase notes below.
6. **Account deletion and data export.** Deleting a user already removes their completions (`on delete cascade`). The site needs a "Delete my account" button; export is a simple query.
7. **Move demo progress into an account.** On first sign-in, offer to copy challenges ticked in the browser (localStorage) into the account.
8. **Ticking when the network fails.** Tick on screen straight away, save in the background, undo with a small message if the save fails.

## Features later (nothing above blocks them)

- **Rarity:** "12% of explorers beat Impossible". Needs a database function returning only totals, because each user can only read their own rows.
- **Public profiles and share links**, comparing with friends (already deferred in `PLAN.md`).
- **My games:** users follow the games they own, so the home page stays short.
- **Badges:** stars on the home page for reaching a game's progress stops.
- **Challenge suggestions from users:** needs moderation; wait for demand.

## Supabase notes (checked 2026-11-30)

- **Pausing:** Free projects with too little database activity over 7 days are paused. Paid plans are never paused. Resume from the dashboard ("Resume project"); data and settings come back. The restore window is up to 1 year per the current docs (older docs said 90 days); after it, only a backup download remains. Unofficial workaround: a scheduled ping (e.g. a GitHub Actions keepalive).
  Docs: https://supabase.com/docs/guides/platform/free-project-pausing
- **Built-in email:** (only relevant if email sign-up comes back) limited to about 2 emails per hour, and it only delivers to the project's team members, so outside users would never receive verification emails. Custom SMTP lifts this (30/hour by default, adjustable under Authentication > Rate Limits).
  Docs: https://supabase.com/docs/guides/auth/auth-smtp
