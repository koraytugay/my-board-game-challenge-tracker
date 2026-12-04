-- Server-side limits, so a script with a fresh account cannot fill the storage quota shared with the owner's other app.
-- The page already keeps to these (6 photos per session, short notes); this makes the database enforce them too.
-- Changes no rows: the table checks are added NOT VALID, so existing rows are never checked or touched.

-- How many photos a user already has, in total and in one folder (<user id>/<game slug>/<item id>/).
create or replace function public.bgc_photo_count(uid text, folder text) returns table (total int, in_folder int)
language sql stable security definer set search_path = '' as $$
  select count(*)::int,
         count(*) filter (where name like folder || '/%')::int
  from storage.objects
  where bucket_id = 'bgc-photos' and (storage.foldername(name))[1] = uid
$$;
revoke all on function public.bgc_photo_count(text, text) from public;
grant execute on function public.bgc_photo_count(text, text) to authenticated;

-- Replace the insert policy: own folder only (as before), at most 6 photos per session or challenge folder,
-- and at most 300 photos per account (about 450 MB at the 1.5 MB the page shrinks photos to).
drop policy if exists "bgc photos insert own" on storage.objects;
create policy "bgc photos insert own" on storage.objects for insert to authenticated
  with check (
    bucket_id = 'bgc-photos'
    and (storage.foldername(name))[1] = auth.uid()::text
    and (select c.in_folder < 6 and c.total < 300
         from public.bgc_photo_count(auth.uid()::text,
              array_to_string((storage.foldername(name))[1:3], '/')) c)
  );

-- Notes and achievement lists stay a sensible size.
alter table public.bgc_sessions
  add constraint bgc_sessions_note_len check (char_length(note) <= 5000) not valid;
alter table public.bgc_sessions
  add constraint bgc_sessions_ids_len check (coalesce(array_length(challenge_ids, 1), 0) <= 300) not valid;
