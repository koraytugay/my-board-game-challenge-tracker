-- Board game challenge tracker: completion state only.
-- A row = challenge done, no row = not done.
create table if not exists public.bgc_completions (
  user_id      uuid not null default auth.uid() references auth.users(id) on delete cascade,
  game_slug    text not null,
  challenge_id text not null,
  completed_at timestamptz not null default now(),
  primary key (user_id, game_slug, challenge_id)
);

alter table public.bgc_completions enable row level security;

create policy "bgc read own"   on public.bgc_completions for select using (user_id = auth.uid());
create policy "bgc insert own" on public.bgc_completions for insert with check (user_id = auth.uid());
create policy "bgc delete own" on public.bgc_completions for delete using (user_id = auth.uid());
