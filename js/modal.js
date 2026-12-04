// Challenge detail dialog, shared by all game pages. Styled with CSS variables from the game's theme.
// BGCModal.open({ title, kicker, detailHTML, entry, signedIn, photoKey: {slug, id} | null, onChange, onDelete, beforePhoto })
//   Editing a play session: entry { date, note }; onChange(entry) on every change; Delete button calls onDelete();
//   beforePhoto() runs before an upload so the session row exists before its photos.
//   opts.readOnly (an achievement): no fields, no uploads, photos view-only; extraPhotoKeys adds more photo folders.
//   opts.owner: whose photos to show (a public profile); otherwise the signed-in user's.
// Signed-out visitors can use it too (data stays in the browser); they get a note and a sign-in button.
(function () {
  const dlg = document.createElement("dialog");
  dlg.className = "bgc-modal"; dlg.setAttribute("aria-labelledby", "bgc-m-title");   // screen readers announce the title
  dlg.innerHTML = `
    <div class="m-head"><div><div class="m-kicker"></div><h2 class="m-title" id="bgc-m-title"></h2></div>
      <button type="button" class="m-close" aria-label="Close">×</button></div>
    <div class="m-body">
      <div class="m-detail"></div>
      <div class="m-extra">
        <label>Date played<input type="date" class="m-date"></label>
        <label>Notes<textarea class="m-note" rows="4" maxlength="5000" placeholder="How did it go? Anything to remember…"></textarea></label>
      </div>
      <div class="m-photos" hidden>
        <div class="m-label">Photos</div>
        <div class="m-grid"></div>
        <label class="btn ghost m-add">Add photo<input type="file" accept="image/*" hidden></label>
        <p class="m-perr" role="alert"></p>
      </div>
      <div class="m-foot"><button type="button" class="m-delete">Delete session</button><span class="m-saved" aria-live="polite"></span></div>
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
    lb.querySelector(".lb-img").alt = `Photo ${lbIdx + 1} of ${lbList.length}: ${$(".m-title").textContent}`;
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

  let cur = null, timer = null, dirty = false, photoKey = null, photoToken = 0, extraKeys = [], readOnly = false, owner = null;

  async function loadPhotos() {
    const token = ++photoToken, key = photoKey;
    if (!key) return;
    $(".m-perr").textContent = "";
    try {
      const own = await BGC.photoList(key.slug, key.id, owner);
      const extra = (await Promise.all(extraKeys.map((k) => BGC.photoList(k.slug, k.id, owner)))).flat();
      if (token !== photoToken) return;
      const list = own.concat(extra);
      const grid = $(".m-grid"); grid.innerHTML = "";
      list.forEach((p, idx) => {
        const f = document.createElement("figure");
        f.innerHTML = '<button type="button" class="m-view"><img alt="" loading="lazy"></button>' +
          (readOnly ? '' : '<button type="button" class="m-rm" aria-label="Remove photo">×</button>');
        f.querySelector("img").src = p.url;
        f.querySelector(".m-view").setAttribute("aria-label", `View photo ${idx + 1} of ${list.length}: ${$(".m-title").textContent}`);
        f.querySelector(".m-view").onclick = () => openLightbox(list, idx);
        if (!readOnly) f.querySelector(".m-rm").onclick = async () => {
          if (!confirm("Remove this photo?")) return;
          try { await BGC.photoRemove(p.path); loadPhotos(); } catch (e) { $(".m-perr").textContent = "Could not remove: " + e.message; }
        };
        grid.appendChild(f);
      });
      $(".m-add").hidden = readOnly || own.length >= BGCPhotos.MAX_PER_CHALLENGE;
      $(".m-photos").hidden = readOnly && !list.length;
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
    $(".m-date").value = (cur.entry && cur.entry.date) || ""; $(".m-note").value = (cur.entry && cur.entry.note) || "";
  }

  const collect = () => ({ date: $(".m-date").value, note: $(".m-note").value });
  function emit(entry) {
    dirty = false; cur.entry = entry || undefined; cur.onChange(entry);
    $(".m-saved").textContent = "Saved";
  }
  function flush() {
    if (timer) { clearTimeout(timer); timer = null; }
    if (cur && dirty) emit(collect());
  }

  $(".m-date").onchange = () => { dirty = true; flush(); };
  $(".m-note").oninput = () => { dirty = true; $(".m-saved").textContent = ""; clearTimeout(timer); timer = setTimeout(flush, 700); };
  $(".m-note").onblur = () => { if (cur) flush(); };
  $(".m-delete").onclick = async () => {
    if (!cur || !cur.onDelete) return;
    const fn = cur.onDelete, pending = dirty; dirty = false; clearTimeout(timer); timer = null;
    if (await fn()) { cur = null; dlg.close(); }
    else if (pending && cur) { dirty = true; flush(); }   // delete cancelled or failed: keep the edit typed just before
  };
  $(".m-close").onclick = () => dlg.close();
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
  // A dialog reopened right after close() still gets the old close event: ignore it then.
  dlg.addEventListener("close", () => { if (dlg.open) return; if (cur) flush(); cur = null; });

  window.BGCModal = {
    open(opts) {
      dirty = false;
      cur = { entry: opts.entry, onChange: opts.onChange, signedIn: !!opts.signedIn, beforePhoto: opts.beforePhoto, onDelete: opts.onDelete };
      readOnly = !!opts.readOnly;
      $(".m-extra").hidden = readOnly; $(".m-delete").hidden = !opts.onDelete; $(".m-foot").hidden = readOnly;
      $(".m-kicker").textContent = opts.kicker || "";
      $(".m-title").textContent = opts.title;
      $(".m-detail").innerHTML = opts.detailHTML || "";
      $(".m-saved").textContent = "";
      $(".m-where").innerHTML = "";
      owner = opts.owner || null;
      photoKey = (opts.signedIn || owner) && opts.photoKey ? opts.photoKey : null; photoToken++; extraKeys = opts.extraPhotoKeys || [];
      $(".m-photos").hidden = !photoKey; $(".m-grid").innerHTML = ""; $(".m-add").hidden = false;
      if (photoKey) loadPhotos();
      if (!opts.signedIn && !owner) {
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
