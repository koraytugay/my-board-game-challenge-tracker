-- Play sessions: one date, note and photo set that can be linked to any number of challenges
-- (or none). Adds a new table only; bgc_completions and its rows are untouched.
-- Session photos use the existing bucket and policies: <user id>/<game slug>/session-<session id>/<timestamp>.jpg
create table if not exists public.bgc_sessions (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null default auth.uid() references auth.users(id) on delete cascade,
  game_slug     text not null,
  played_on     date not null default current_date,
  note          text not null default '',
  challenge_ids text[] not null default '{}',
  created_at    timestamptz not null default now()
);
create index if not exists bgc_sessions_user_game on public.bgc_sessions (user_id, game_slug);

alter table public.bgc_sessions enable row level security;

create policy "bgc sessions read own"   on public.bgc_sessions for select using (user_id = auth.uid());
create policy "bgc sessions insert own" on public.bgc_sessions for insert with check (user_id = auth.uid());
create policy "bgc sessions update own" on public.bgc_sessions for update using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy "bgc sessions delete own" on public.bgc_sessions for delete using (user_id = auth.uid());
