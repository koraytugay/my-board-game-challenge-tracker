// Challenge detail dialog, shared by all game pages. Styled with CSS variables from the game's theme.
// BGCModal.open({ title, kicker, detailHTML, entry, signedIn, photoKey: {slug, id} | null, onChange })
//   entry: { done, date, note } or undefined; onChange(entry | null) is called on every change (null = nothing recorded).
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
        <label>Date completed<input type="date" class="m-date"></label>
        <label>Notes<textarea class="m-note" rows="4" placeholder="How did it go? Anything to remember…"></textarea></label>
      </div>
      <div class="m-photos" hidden>
        <div class="m-label">Photos</div>
        <div class="m-grid"></div>
        <label class="btn ghost m-add">Add photo<input type="file" accept="image/*" hidden></label>
        <p class="m-perr" role="alert"></p>
      </div>
      <div class="m-foot"><button type="button" class="m-toggle"></button><span class="m-saved" aria-live="polite"></span></div>
      <div class="m-where"></div>
    </div>`;
  document.body.appendChild(dlg);
  const $ = (s) => dlg.querySelector(s);
  let cur = null, timer = null, dirty = false, photoKey = null, photoToken = 0;

  async function loadPhotos() {
    const token = ++photoToken, key = photoKey;
    if (!key) return;
    $(".m-perr").textContent = "";
    try {
      const list = await BGC.photoList(key.slug, key.id);
      if (token !== photoToken) return;
      const grid = $(".m-grid"); grid.innerHTML = "";
      list.forEach((p) => {
        const f = document.createElement("figure");
        f.innerHTML = '<a target="_blank" rel="noopener"><img alt="Challenge photo" loading="lazy"></a><button type="button" class="m-rm" aria-label="Remove photo">×</button>';
        f.querySelector("a").href = p.url; f.querySelector("img").src = p.url;
        f.querySelector(".m-rm").onclick = async () => {
          if (!confirm("Remove this photo?")) return;
          try { await BGC.photoRemove(p.path); loadPhotos(); } catch (e) { $(".m-perr").textContent = "Could not remove: " + e.message; }
        };
        grid.appendChild(f);
      });
      $(".m-add").hidden = list.length >= BGCPhotos.MAX_PER_CHALLENGE;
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
  $(".m-close").onclick = () => dlg.close();
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener("close", () => { if (cur) flush(); cur = null; });

  window.BGCModal = {
    open(opts) {
      dirty = false;
      cur = { entry: opts.entry, onChange: opts.onChange, signedIn: !!opts.signedIn };
      $(".m-kicker").textContent = opts.kicker || "";
      $(".m-title").textContent = opts.title;
      $(".m-detail").innerHTML = opts.detailHTML || "";
      $(".m-saved").textContent = "";
      $(".m-where").innerHTML = "";
      photoKey = opts.signedIn && opts.photoKey ? opts.photoKey : null; photoToken++;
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
  };
})();
