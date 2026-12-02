-- Public profiles (owner's decision: every account can be viewed, read-only, with ?profile=<username>).
-- Adds read access only; nobody can change or delete anyone else's rows, and no rows are changed.

-- Username -> user id, without exposing auth.users (usernames are stored as <username>@bgc-tracker.app).
create or replace function public.bgc_profile_id(uname text) returns uuid
language sql stable security definer set search_path = '' as $$
  select id from auth.users where email = lower(trim(uname)) || '@bgc-tracker.app'
$$;
revoke all on function public.bgc_profile_id(text) from public;
grant execute on function public.bgc_profile_id(text) to anon, authenticated;

-- Anyone may read play sessions (dates, notes, achievement ids). The site now filters its own queries by user_id.
create policy "bgc sessions read all" on public.bgc_sessions for select to anon, authenticated using (true);

-- Anyone may view photos in this site's bucket (only through signed links the page creates).
create policy "bgc photos read all" on storage.objects for select to anon, authenticated using (bucket_id = 'bgc-photos');
