(async function () {
  const grid = document.getElementById("grid");
  const games = (await (await fetch("data/games.json")).json()).sort((a, b) => a.name.localeCompare(b.name));
  // Count only ids the game page counts, so stored rows for retired ids don't inflate the home page.
  // One file failing to load leaves only that card uncapped (null), not the whole grid blank.
  const counted = new Map(await Promise.all(games.map(async (g) => {
    try {
      const d = await (await fetch(`games/${g.slug}/challenges.json`)).json();
      return [g.slug, new Set(d.groups.filter((x) => x.counts !== false).flatMap((x) => x.items.map((i) => i.id)))];
    } catch (e) { return [g.slug, null]; }
  })));
  let progress = new Map();
  let user = null;
  // ?profile=<username>: show that account's progress, read-only.
  const PROFILE = new URLSearchParams(location.search).get("profile");
  let PROFILE_ERR = false;   // a failed lookup is not the same as no such profile
  const OWNER = PROFILE ? await BGC.profileId(PROFILE).catch(() => { PROFILE_ERR = true; return null; }) : null;
  if (PROFILE) document.getElementById("sessionsLink").search = "?profile=" + encodeURIComponent(PROFILE);
  if (PROFILE) document.querySelector(".intro h1").textContent = OWNER ? `${PROFILE}'s challenges` : PROFILE_ERR ? 'Could not load this profile right now. Try again in a moment.' : `No profile called ${PROFILE}`;
  // Last known done ids per game, drawn at once (display only) until the real data arrives. Not for profiles.
  let cache = null;
  if (!PROFILE) try { cache = JSON.parse(localStorage.getItem("bgc-cache:home")); } catch (e) {}

  function draw() {
    grid.innerHTML = "";
    games.forEach((g) => {
      const ids = cache ? cache[g.slug] || [] : PROFILE || user ? [...(progress.get(g.slug) || [])] : BGCStore.localDoneIds(g.slug);
      const known = counted.get(g.slug), done = known ? ids.filter((id) => known.has(id)).length : Math.min(ids.length, g.total);
      const a = document.createElement("a");
      a.className = "game-card" + (done >= g.total ? " complete" : "");
      a.href = `games/${g.slug}/index.html` + (PROFILE ? "?profile=" + encodeURIComponent(PROFILE) : "");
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
  }

  async function refresh(u) {
    user = u;
    if (PROFILE) renderProfile(PROFILE); else renderAccount(u);
    const who = PROFILE ? OWNER : u && u.id;
    try { progress = who ? await BGC.completions(who) : new Map(); }
    catch (e) {   // keep what is on screen and the cache; say so instead of showing 0 everywhere
      const intro = document.querySelector(".intro");
      if (intro && !intro.querySelector(".load-error")) intro.insertAdjacentHTML("beforeend", '<p class="load-error">Could not load progress right now; showing what this browser saw last. Reload to try again.</p>');
      document.documentElement.classList.add("ready");
      return;
    }
    cache = null; draw();
    if (PROFILE) return;
    const seen = {};
    games.forEach((g) => { seen[g.slug] = u ? [...(progress.get(g.slug) || [])] : BGCStore.localDoneIds(g.slug); });
    localStorage.setItem("bgc-cache:home", JSON.stringify(seen));
    setTimeout(() => document.documentElement.classList.add("ready"), 50);
  }
  draw();
  BGC.onAuthChange(refresh);
  // Going back to this page can show the browser's saved copy from before; reload the counts then.
  window.addEventListener("pageshow", (e) => { if (e.persisted) BGC.user().then(refresh); });
  refresh(await BGC.user());
})();
