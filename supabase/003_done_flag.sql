-- A row can now hold a date/note before the challenge is done, so "done" becomes its own flag.
-- Existing rows were all done, so they default to true.
alter table public.bgc_completions
  add column if not exists done boolean not null default true;

alter table public.bgc_completions alter column completed_on drop not null;
alter table public.bgc_completions alter column completed_on drop default;
