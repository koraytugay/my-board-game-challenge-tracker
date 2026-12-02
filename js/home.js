(async function () {
  const grid = document.getElementById("grid");
  const games = (await (await fetch("data/games.json")).json()).sort((a, b) => a.name.localeCompare(b.name));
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

  async function refresh(u) {
    user = u; renderAccount(u);
    try { progress = u ? await BGC.completions() : new Map(); } catch (e) { progress = new Map(); }
    draw();
  }
  draw();
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
})();
