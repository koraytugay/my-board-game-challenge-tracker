-- Sessions are now the only record of an achievement: done = listed in a session.
-- Turns every achievement marked done the old way into a session of its own (same date and note).
-- Adds rows only; bgc_completions is kept untouched. Safe to run twice (skips achievements a session already lists).
-- Photos stay in their old folders (<user>/<game>/<challenge>/) and the achievement view still shows them.
insert into public.bgc_sessions (user_id, game_slug, played_on, note, challenge_ids)
select c.user_id, c.game_slug, coalesce(c.completed_on, c.completed_at::date), coalesce(c.note, ''), array[c.challenge_id]
from public.bgc_completions c
where c.done
  and not exists (
    select 1 from public.bgc_sessions s
    where s.user_id = c.user_id and s.game_slug = c.game_slug and c.challenge_id = any (s.challenge_ids)
  );
