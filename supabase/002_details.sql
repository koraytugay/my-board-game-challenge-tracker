-- Adds a date and a note to each completion, and lets the owner edit their own rows.
alter table public.bgc_completions
  add column if not exists completed_on date not null default current_date,
  add column if not exists note text not null default '';

create policy "bgc update own" on public.bgc_completions
  for update using (user_id = auth.uid()) with check (user_id = auth.uid());
