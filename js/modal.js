// Challenge detail dialog, shared by all game pages. Styled with CSS variables from the game's theme.
// BGCModal.open({ title, kicker, detailHTML, entry, onChange }) where entry is {date, note} or undefined (not done)
// and onChange(entry | null) is called whenever the user changes something.
(function () {
  const dlg = document.createElement("dialog");
  dlg.className = "bgc-modal";
  dlg.innerHTML = `
    <div class="m-head"><div><div class="m-kicker"></div><h2 class="m-title"></h2></div>
      <button type="button" class="m-close" aria-label="Close">×</button></div>
    <div class="m-body">
      <div class="m-detail"></div>
      <button type="button" class="m-toggle"></button>
      <div class="m-extra">
        <label>Date completed<input type="date" class="m-date"></label>
        <label>Notes<textarea class="m-note" rows="4" placeholder="How did it go? Anything to remember…"></textarea></label>
        <p class="m-saved" aria-live="polite"></p>
      </div>
      <p class="m-hint">Mark it as done to add a date and notes.</p>
      <p class="m-where"></p>
    </div>`;
  document.body.appendChild(dlg);
  const $ = (s) => dlg.querySelector(s);
  let cur = null, timer = null;

  function paint() {
    const done = !!cur.entry;
    const ro = !cur.signedIn;
    $(".m-toggle").hidden = ro;
    $(".m-hint").textContent = ro ? "" : "Mark it as done to add a date and notes.";
    $(".m-toggle").textContent = done ? "✓ Done" : "Mark as done";
    $(".m-toggle").classList.toggle("on", done);
    $(".m-toggle").setAttribute("aria-pressed", done);
    $(".m-extra").hidden = !done;
    $(".m-hint").hidden = done || ro;
    if (done) { $(".m-date").value = cur.entry.date || ""; $(".m-note").value = cur.entry.note || ""; }
  }
  function emit(entry) {
    cur.entry = entry; cur.onChange(entry);
    $(".m-saved").textContent = "Saved";
  }
  function flush() {
    if (timer) { clearTimeout(timer); timer = null; }
    if (cur && cur.entry) emit({ date: $(".m-date").value || BGCStore.today(), note: $(".m-note").value });
  }

  $(".m-toggle").onclick = () => {
    if (cur.entry) { emit(null); } else { emit({ date: BGCStore.today(), note: "" }); }
    paint();
  };
  $(".m-date").onchange = flush;
  $(".m-note").oninput = () => { $(".m-saved").textContent = ""; clearTimeout(timer); timer = setTimeout(flush, 700); };
  $(".m-note").onblur = flush;
  $(".m-close").onclick = () => dlg.close();
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener("close", () => { flush(); cur = null; });

  window.BGCModal = {
    open(opts) {
      cur = { entry: opts.entry, onChange: opts.onChange, signedIn: !!opts.signedIn };
      $(".m-kicker").textContent = opts.kicker || "";
      $(".m-title").textContent = opts.title;
      $(".m-detail").innerHTML = opts.detailHTML || "";
      $(".m-saved").textContent = "";
      $(".m-where").innerHTML = "";
      if (!opts.signedIn) {
        const b = document.createElement("button");
        b.type = "button"; b.className = "btn"; b.textContent = "Sign in to track your progress";
        b.onclick = () => { dlg.close(); openAuth("in"); };
        $(".m-where").appendChild(b);
      } else $(".m-where").textContent = "Saved to your account.";
      paint();
      dlg.showModal();
    },
    isOpen: () => dlg.open,
  };
})();
