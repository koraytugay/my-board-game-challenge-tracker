-- Private bucket for challenge photos. Each user can only touch files under their own folder:
--   <user id>/<game slug>/<challenge id>/<timestamp>.jpg
-- Photos are shrunk in the browser before upload (about 2000px, JPEG, capped near 1.5 MB), so 2 MB is a safe limit.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('bgc-photos', 'bgc-photos', false, 2097152, array['image/jpeg'])
on conflict (id) do nothing;

create policy "bgc photos read own" on storage.objects for select to authenticated
  using (bucket_id = 'bgc-photos' and (storage.foldername(name))[1] = auth.uid()::text);

create policy "bgc photos insert own" on storage.objects for insert to authenticated
  with check (bucket_id = 'bgc-photos' and (storage.foldername(name))[1] = auth.uid()::text);

create policy "bgc photos delete own" on storage.objects for delete to authenticated
  using (bucket_id = 'bgc-photos' and (storage.foldername(name))[1] = auth.uid()::text);
