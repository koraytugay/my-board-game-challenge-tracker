(async function () {
  const grid = document.getElementById("grid");
  const games = await (await fetch("data/games.json")).json();
  let progress = new Map();
  let user = null;

  function draw() {
    grid.innerHTML = "";
    let doneAll = 0, totalAll = 0;
    games.forEach((g) => {
      const done = user ? (progress.get(g.slug) || new Set()).size : 0;
      doneAll += done; totalAll += g.total;
      const a = document.createElement("a");
      a.className = "game-card" + (user && done >= g.total ? " complete" : "");
      a.href = `games/${g.slug}/index.html`;
      a.style.setProperty("--c1", g.colors[0]); a.style.setProperty("--c2", g.colors[1]);
      a.style.setProperty("--c3", g.colors[2]); a.style.setProperty("--c4", g.colors[3]);
      a.innerHTML = `
        <div class="art" style="background-image:url('${g.box}')"></div>
        <div class="body">
          <h2></h2><p></p>
          <div class="meter"><i style="width:${user ? (done / g.total) * 100 : 0}%"></i></div>
          <div class="count"></div>
        </div>`;
      a.querySelector("h2").textContent = g.name;
      a.querySelector("p").textContent = g.blurb;
      a.querySelector(".count").textContent = user ? `${done} / ${g.total} done${done >= g.total ? " ★" : ""}` : `${g.total} challenges`;
      grid.appendChild(a);
    });
    const tot = document.getElementById("total");
    tot.textContent = user ? `${doneAll} of ${totalAll} challenges done` : "Sign in to track your progress";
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
