// Challenge detail dialog, shared by all game pages. Styled with CSS variables from the game's theme.
// BGCModal.open({ title, kicker, detailHTML, entry, signedIn, photoKey: {slug, id} | null, onChange })
//   entry: { done, date, note } or undefined; onChange(entry | null) is called on every change (null = nothing recorded).
//   extraPhotoKeys: [{slug, id}] whose photos are shown view-only after the item's own (a challenge's sessions).
//   Session mode (opts.session): label "Date played", no done toggle, a Delete button (opts.onDelete),
//   and opts.beforePhoto() runs before an upload so the session row exists before its photos.
// Signed-out visitors can use it too (data stays in the browser); they get a note and a sign-in button.
(function () {
  const dlg = document.createElement("dialog");
  dlg.className = "bgc-modal";
  dlg.innerHTML = `
    <div class="m-head"><div><div class="m-kicker"></div><h2 class="m-title"></h2></div>
      <button type="button" class="m-close" aria-label="Close">×</button></div>
    <div class="m-body">
      <div class="m-detail"></div>
      <div class="m-extra">
        <label><span class="m-dlabel">Date completed</span><input type="date" class="m-date"></label>
        <label>Notes<textarea class="m-note" rows="4" placeholder="How did it go? Anything to remember…"></textarea></label>
      </div>
      <div class="m-photos" hidden>
        <div class="m-label">Photos</div>
        <div class="m-grid"></div>
        <label class="btn ghost m-add">Add photo<input type="file" accept="image/*" hidden></label>
        <p class="m-perr" role="alert"></p>
      </div>
      <div class="m-foot"><button type="button" class="m-toggle"></button><button type="button" class="m-delete">Delete session</button><span class="m-saved" aria-live="polite"></span></div>
      <div class="m-where"></div>
    </div>`;
  document.body.appendChild(dlg);
  const $ = (s) => dlg.querySelector(s);
  // Full-size photo viewer, so photos never open as a bare file URL in a new tab.
  const lb = document.createElement("dialog");
  lb.className = "bgc-lightbox";
  lb.innerHTML = `<button type="button" class="lb-close" aria-label="Close photo">×</button>
    <button type="button" class="lb-nav lb-prev" aria-label="Previous photo">‹</button>
    <img class="lb-img" alt="Challenge photo">
    <button type="button" class="lb-nav lb-next" aria-label="Next photo">›</button>
    <div class="lb-count"></div>`;
  document.body.appendChild(lb);
  let lbList = [], lbIdx = 0;
  function lbShow(i) {
    lbIdx = (i + lbList.length) % lbList.length;
    lb.querySelector(".lb-img").src = lbList[lbIdx].url;
    lb.querySelector(".lb-count").textContent = lbList.length > 1 ? `${lbIdx + 1} / ${lbList.length}` : "";
    lb.querySelectorAll(".lb-nav").forEach((b) => (b.hidden = lbList.length < 2));
  }
  function openLightbox(list, i) { lbList = list; lbShow(i); lb.showModal(); }
  lb.querySelector(".lb-close").onclick = () => lb.close();
  lb.querySelector(".lb-prev").onclick = () => lbShow(lbIdx - 1);
  lb.querySelector(".lb-next").onclick = () => lbShow(lbIdx + 1);
  lb.addEventListener("click", (e) => { if (e.target === lb || e.target.classList.contains("lb-img")) lb.close(); });
  lb.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") lbShow(lbIdx - 1);
    if (e.key === "ArrowRight") lbShow(lbIdx + 1);
  });

  let cur = null, timer = null, dirty = false, photoKey = null, photoToken = 0, extraKeys = [];

  async function loadPhotos() {
    const token = ++photoToken, key = photoKey;
    if (!key) return;
    $(".m-perr").textContent = "";
    try {
      const own = await BGC.photoList(key.slug, key.id);
      // Photos of linked sessions show after the challenge's own, view-only (removed from the session).
      const extra = (await Promise.all(extraKeys.map((k) => BGC.photoList(k.slug, k.id)))).flat();
      if (token !== photoToken) return;
      const list = own.concat(extra.map((p) => ({ ...p, session: true })));
      const grid = $(".m-grid"); grid.innerHTML = "";
      list.forEach((p, idx) => {
        const f = document.createElement("figure");
        f.innerHTML = '<button type="button" class="m-view" aria-label="View photo"><img alt="Challenge photo" loading="lazy"></button>' +
          (p.session ? '<span class="m-from">Session</span>' : '<button type="button" class="m-rm" aria-label="Remove photo">×</button>');
        f.querySelector("img").src = p.url;
        f.querySelector(".m-view").onclick = () => openLightbox(list, idx);
        if (!p.session) f.querySelector(".m-rm").onclick = async () => {
          if (!confirm("Remove this photo?")) return;
          try { await BGC.photoRemove(p.path); loadPhotos(); } catch (e) { $(".m-perr").textContent = "Could not remove: " + e.message; }
        };
        grid.appendChild(f);
      });
      $(".m-add").hidden = own.length >= BGCPhotos.MAX_PER_CHALLENGE;
    } catch (e) { if (token === photoToken) $(".m-perr").textContent = "Could not load photos: " + e.message; }
  }

  $(".m-add input").onchange = async (e) => {
    const file = e.target.files[0]; e.target.value = "";
    if (!file || !photoKey) return;
    const label = $(".m-add"); const btn = label.firstChild;
    $(".m-perr").textContent = "";
    label.classList.add("busy"); btn.textContent = "Shrinking and uploading…";
    try {
      const blob = await BGCPhotos.shrink(file);
      if (cur && cur.beforePhoto) await cur.beforePhoto();
      await BGC.photoAdd(photoKey.slug, photoKey.id, blob);
      await loadPhotos();
    } catch (err) { $(".m-perr").textContent = err.message; }
    finally { label.classList.remove("busy"); btn.textContent = "Add photo"; }
  };

  function paint() {
    const done = !!(cur.entry && cur.entry.done);
    $(".m-toggle").textContent = done ? "✓ Done (click to undo)" : "Mark as done";
    $(".m-toggle").classList.toggle("on", done);
    $(".m-toggle").setAttribute("aria-pressed", done);
    $(".m-date").value = (cur.entry && cur.entry.date) || ""; $(".m-note").value = (cur.entry && cur.entry.note) || "";
  }

  // Read the fields into an entry; null when there is nothing worth keeping.
  function collect(done) {
    const e = { done, date: $(".m-date").value, note: $(".m-note").value };
    return e.done || e.date || e.note.trim() ? e : null;
  }
  function emit(entry) {
    dirty = false; cur.entry = entry || undefined; cur.onChange(entry);
    $(".m-saved").textContent = "Saved";
  }
  function flush() {
    if (timer) { clearTimeout(timer); timer = null; }
    if (cur && dirty) emit(collect(!!(cur.entry && cur.entry.done)));
  }

  $(".m-toggle").onclick = () => {
    if (timer) { clearTimeout(timer); timer = null; }
    const becoming = !(cur.entry && cur.entry.done);
    if (becoming && !$(".m-date").value) $(".m-date").value = BGCStore.today();
    emit(collect(becoming));
    paint();
  };
  $(".m-date").onchange = () => { dirty = true; flush(); };
  $(".m-note").oninput = () => { dirty = true; $(".m-saved").textContent = ""; clearTimeout(timer); timer = setTimeout(flush, 700); };
  $(".m-note").onblur = () => { if (cur) flush(); };
  $(".m-delete").onclick = async () => {
    if (!cur || !cur.onDelete) return;
    const fn = cur.onDelete; dirty = false; clearTimeout(timer);
    if (await fn()) { cur = null; dlg.close(); }
  };
  $(".m-close").onclick = () => dlg.close();
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
  // A dialog reopened right after close() still gets the old close event: ignore it then.
  dlg.addEventListener("close", () => { if (dlg.open) return; if (cur) flush(); cur = null; });

  window.BGCModal = {
    open(opts) {
      dirty = false;
      cur = { entry: opts.entry, onChange: opts.onChange, signedIn: !!opts.signedIn, beforePhoto: opts.beforePhoto, onDelete: opts.onDelete };
      $(".m-toggle").hidden = !!opts.session; $(".m-delete").hidden = !opts.onDelete;
      $(".m-dlabel").textContent = opts.session ? "Date played" : "Date completed";
      $(".m-kicker").textContent = opts.kicker || "";
      $(".m-title").textContent = opts.title;
      $(".m-detail").innerHTML = opts.detailHTML || "";
      $(".m-saved").textContent = "";
      $(".m-where").innerHTML = "";
      photoKey = opts.signedIn && opts.photoKey ? opts.photoKey : null; photoToken++; extraKeys = opts.extraPhotoKeys || [];
      $(".m-photos").hidden = !photoKey; $(".m-grid").innerHTML = ""; $(".m-add").hidden = false;
      if (photoKey) loadPhotos();
      if (!opts.signedIn) {
        const p = document.createElement("p");
        p.textContent = "Saved in this browser only. Sign in to keep your progress in your account (and to add photos).";
        const b = document.createElement("button");
        b.type = "button"; b.className = "btn"; b.textContent = "Sign in";
        b.onclick = () => { dlg.close(); openAuth("in"); };
        $(".m-where").append(p, b);
      }
      paint();
      dlg.showModal();
    },
    isOpen: () => dlg.open,
    close: () => { if (cur) flush(); cur = null; dlg.close(); },
  };
})();
