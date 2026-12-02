(async function () {
  const grid = document.getElementById("grid");
  const games = await (await fetch("data/games.json")).json();
  // Count only ids the game page counts, so stored rows for retired ids don't inflate the home page.
  const counted = new Map(await Promise.all(games.map(async (g) => {
    const d = await (await fetch(`games/${g.slug}/challenges.json`)).json();
    return [g.slug, new Set(d.groups.filter((x) => x.counts !== false).flatMap((x) => x.items.map((i) => i.id)))];
  })));
  let progress = new Map();
  let user = null;

  function draw() {
    grid.innerHTML = "";
    let doneAll = 0, totalAll = 0;
    games.forEach((g) => {
      const ids = user ? [...(progress.get(g.slug) || [])] : BGCStore.localDoneIds(g.slug);
      const done = ids.filter((id) => counted.get(g.slug).has(id)).length;
      doneAll += done; totalAll += g.total;
      const a = document.createElement("a");
      a.className = "game-card" + (done >= g.total ? " complete" : "");
      a.href = `games/${g.slug}/index.html`;
      a.dataset.slug = g.slug; a.draggable = false;
      a.style.setProperty("--c1", g.colors[0]); a.style.setProperty("--c2", g.colors[1]);
      a.style.setProperty("--c3", g.colors[2]); a.style.setProperty("--c4", g.colors[3]);
      a.innerHTML = `
        <div class="art" style="background-image:url('${g.box}')"></div>
        <div class="body">
          <h2></h2><p></p>
          <div class="meter"><i style="width:${(done / g.total) * 100}%"></i></div>
          <div class="count"></div>
        </div>`;
      a.querySelector("h2").textContent = g.name;
      a.querySelector("p").textContent = g.blurb;
      a.querySelector(".count").textContent = done ? `${done} / ${g.total} done${done >= g.total ? " ★" : ""}` : `${g.total} challenges`;
      grid.appendChild(a);
    });
    const tot = document.getElementById("total");
    tot.textContent = `${doneAll} of ${totalAll} challenges done` + (user ? "" : " · saved in this browser. Sign in to keep it in your account.");
  }

  // Hold a card ~0.3s, then move it: the others shift around it. Order lives in `games` (this visit only for now).
  let drag = null, held = null, justDragged = false;
  grid.addEventListener("pointerdown", (e) => {
    const card = e.target.closest(".game-card");
    if (!card || e.button !== 0) return;
    held = { card, x: e.clientX, y: e.clientY, id: e.pointerId,
      timer: setTimeout(() => { drag = held.card; drag.classList.add("dragging"); grid.setPointerCapture(held.id); }, 300) };
  });
  grid.addEventListener("pointermove", (e) => {
    if (held && !drag && Math.hypot(e.clientX - held.x, e.clientY - held.y) > 8) { clearTimeout(held.timer); held = null; }
    if (!drag) return;
    const over = document.elementFromPoint(e.clientX, e.clientY)?.closest(".game-card");
    if (!over || over === drag) return;
    const cards = [...grid.children];
    grid.insertBefore(drag, cards.indexOf(drag) < cards.indexOf(over) ? over.nextSibling : over);
  });
  const drop = () => {
    if (held) clearTimeout(held.timer);
    if (drag) {
      drag.classList.remove("dragging"); justDragged = true; setTimeout(() => { justDragged = false; });
      const at = new Map([...grid.children].map((c, i) => [c.dataset.slug, i]));
      games.sort((a, b) => at.get(a.slug) - at.get(b.slug));
    }
    drag = held = null;
  };
  grid.addEventListener("pointerup", drop);
  grid.addEventListener("pointercancel", drop);
  // A finished drag must not also open the game.
  grid.addEventListener("click", (e) => { if (justDragged) { e.preventDefault(); justDragged = false; } }, true);
  // Touch: stop the page scrolling and the long-press menu while a card is held.
  grid.addEventListener("touchmove", (e) => { if (drag) e.preventDefault(); }, { passive: false });
  grid.addEventListener("contextmenu", (e) => { if (held || drag) e.preventDefault(); });

  async function refresh(u) {
    user = u; renderAccount(u);
    try { progress = u ? await BGC.completions() : new Map(); } catch (e) { progress = new Map(); }
    draw();
  }
  draw();
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
})();
