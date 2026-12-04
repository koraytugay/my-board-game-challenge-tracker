// Sessions page: every play session across games (filter by game), and one session in detail
// with a photo gallery and the achievements it ticked. ?game=<slug>[&id=<session id>][&profile=<username>]
(async function () {
  const main = document.getElementById("main");
  const q = new URLSearchParams(location.search);
  const GAME = q.get("game"), ID = q.get("id"), PROFILE = q.get("profile");
  let PROFILE_ERR = false;   // a failed lookup is not the same as no such profile
  const OWNER = PROFILE ? await BGC.profileId(PROFILE).catch(() => { PROFILE_ERR = true; return null; }) : null;
  const games = (await (await fetch("data/games.json")).json()).sort((a, b) => a.name.localeCompare(b.name));
  const gameBy = new Map(games.map((g) => [g.slug, g]));
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const fmtDate = (d) => d ? new Date(d + "T00:00").toLocaleDateString(undefined, { weekday: "short", day: "numeric", month: "short", year: "numeric" }) : "No date";
  const link = (p) => "sessions.html?" + new URLSearchParams({ ...p, ...(PROFILE ? { profile: PROFILE } : {}) });
  if (PROFILE) document.getElementById("brand").href = "./?profile=" + encodeURIComponent(PROFILE);

  // Achievement titles per game, only ids the game still lists.
  const titles = new Map();
  async function titlesFor(slug) {
    if (!titles.has(slug)) {
      const d = await (await fetch(`games/${slug}/challenges.json`)).json();
      titles.set(slug, new Map(d.groups.flatMap((g) => g.items.map((i) => [i.id, { title: i.title, group: g.title }]))));
    }
    return titles.get(slug);
  }

  // Signed in or on a profile: one query for every game. Signed out: this browser's own sessions, game by game.
  async function load(user) {
    const who = PROFILE ? OWNER : user && user.id;
    const all = who ? (await BGC.allSessions(who)).filter((s) => gameBy.has(s.slug))
      : (await Promise.all(games.map(async (g) => (await BGCStore.sessions(g.slug, null)).map((s) => ({ ...s, slug: g.slug }))))).flat();
    return { who, all: all.sort((a, b) => (b.date || "").localeCompare(a.date || "")) };
  }
  // Tile photos load only when the tile scrolls near the screen.
  const seen = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { seen.unobserve(e.target); e.target._load(); } }), { rootMargin: "300px" });

  const photos = (s, who) => who ? BGC.photoList(s.slug, "session-" + s.id, who).catch(() => []) : Promise.resolve([]);

  // Every tile is drawn once; the game pills only hide and show them, so photos never load twice.
  function drawList(all, who) {
    const used = games.filter((g) => all.some((s) => s.slug === g.slug));
    main.innerHTML = `
      <section class="intro"><h1>${PROFILE ? esc(PROFILE) + "'s sessions" : "Sessions"}</h1></section>
      <nav class="s-filter" aria-label="Filter by game">
        <a href="${link({})}" data-game="">All games</a>
        ${used.map((g) => `<a href="${link({ game: g.slug })}" data-game="${g.slug}">${esc(g.name)}</a>`).join("")}
      </nav>
      <div class="s-grid">${all.length ? "" : '<p class="s-empty">No sessions yet. Log one from a game page.</p>'}</div>`;
    const grid = main.querySelector(".s-grid");
    all.forEach(async (s) => {
      const g = gameBy.get(s.slug);
      const a = document.createElement("a");
      a.className = "s-tile"; a.dataset.game = s.slug; a.href = link({ game: s.slug, id: s.id });
      a.style.setProperty("--c1", g.colors[0]); a.style.setProperty("--c2", g.colors[1]);
      a.innerHTML = `<div class="art" style="background-image:url('${g.box}')"><span class="pics" hidden></span></div>
        <div class="body"><h2>${esc(g.name)}</h2><b>${esc(fmtDate(s.date))}</b>
        <div class="n"></div></div>`;
      grid.appendChild(a);
      // Count only ids the game still lists: challenges removed later stay in old sessions but are not shown.
      titlesFor(s.slug).then((t) => { const n = s.ids.filter((id) => t.has(id)).length;
        a.querySelector(".n").textContent = n ? n + (n > 1 ? " achievements" : " achievement") : "No achievements"; }).catch(() => {});
      // The first photo replaces the box art once it loads.
      a._load = async () => {
        const p = await photos(s, who);
        if (!p.length) return;
        const img = new Image(); img.src = p[0].url; await img.decode().catch(() => {});   // swap only once loaded
        a.querySelector(".art").style.backgroundImage = `url('${p[0].url}')`;
        const c = a.querySelector(".pics"); c.hidden = false; c.textContent = p.length + (p.length > 1 ? " photos" : " photo");
      };
      seen.observe(a);
    });
    const filter = (slug) => {
      main.querySelectorAll(".s-filter a").forEach((b) => b.toggleAttribute("aria-current", b.dataset.game === slug));
      main.querySelectorAll(".s-tile").forEach((t) => (t.hidden = !!slug && t.dataset.game !== slug));
    };
    main.querySelectorAll(".s-filter a").forEach((b) => (b.onclick = (e) => {
      e.preventDefault(); filter(b.dataset.game); history.replaceState(null, "", b.href);
    }));
    filter(GAME && used.some((g) => g.slug === GAME) ? GAME : "");
  }

  async function drawDetail(all, who) {
    const list = all.filter((s) => s.slug === GAME);
    const i = list.findIndex((s) => s.id === ID);
    const s = list[i], g = gameBy.get(GAME);
    if (!s || !g) { main.innerHTML = `<section class="intro"><h1>Session not found</h1><p><a href="${link({})}">All sessions</a></p></section>`; return; }
    const t = await titlesFor(GAME);
    const ach = s.ids.map((id) => t.get(id)).filter(Boolean);
    const older = list[i + 1], newer = list[i - 1];
    main.innerHTML = `
      <nav class="s-crumbs"><a href="${link({})}">&larr; All sessions</a> · <a href="${link({ game: GAME })}">${esc(g.name)} sessions</a> · <a href="games/${GAME}/index.html${PROFILE ? "?profile=" + encodeURIComponent(PROFILE) : ""}">${esc(g.name)} page</a></nav>
      <section class="intro"><h1>${esc(g.name)}</h1><p class="s-date">${esc(fmtDate(s.date))}</p></section>
      <div class="s-detail" style="--c1:${g.colors[0]};--c2:${g.colors[1]}">
        <div class="s-gallery"><p class="s-empty">Loading photos…</p></div>
        <aside class="s-side">
          ${(s.note || "").trim() ? `<h2>Notes</h2><p class="s-note">${esc(s.note)}</p>` : ""}
          <h2>Achievements</h2>
          ${ach.length ? `<ul class="s-ach">${ach.map((a) => `<li><small>${esc(a.group)}</small>${esc(a.title)}</li>`).join("")}</ul>` : "<p>None this time.</p>"}
        </aside>
      </div>
      <nav class="s-pager">
        ${newer ? `<a class="btn ghost" href="${link({ game: GAME, id: newer.id })}">&larr; Newer session</a>` : "<span></span>"}
        ${older ? `<a class="btn ghost" href="${link({ game: GAME, id: older.id })}">Older session &rarr;</a>` : "<span></span>"}
      </nav>`;
    const pics = await photos(s, who);
    const gal = main.querySelector(".s-gallery");
    if (!pics.length) { gal.innerHTML = `<p class="s-empty">${who ? "No photos in this session." : "Photos need an account."}</p>`; return; }
    gal.innerHTML = `<div class="s-stage"><img class="s-img" alt=""><button type="button" class="s-nav s-prev" aria-label="Previous photo">&lsaquo;</button><button type="button" class="s-nav s-next" aria-label="Next photo">&rsaquo;</button><span class="s-count"></span></div>
      <div class="s-thumbs">${pics.map((p, k) => `<button type="button" aria-label="Photo ${k + 1}"><img src="${p.url}" alt=""></button>`).join("")}</div>`;
    let at = 0;
    const show = (k) => {
      at = (k + pics.length) % pics.length;
      gal.querySelector(".s-img").src = pics[at].url;
      gal.querySelector(".s-img").alt = `Photo ${at + 1} of ${pics.length}`;
      gal.querySelector(".s-count").textContent = `${at + 1} / ${pics.length}`;
      gal.querySelectorAll(".s-thumbs button").forEach((b, j) => b.setAttribute("aria-current", j === at));
    };
    gal.querySelectorAll(".s-nav, .s-count, .s-thumbs").forEach((b) => (b.hidden = pics.length < 2));
    gal.querySelector(".s-prev").onclick = () => show(at - 1);
    gal.querySelector(".s-next").onclick = () => show(at + 1);
    gal.querySelectorAll(".s-thumbs button").forEach((b, j) => (b.onclick = () => show(j)));
    gal.querySelector(".s-img").onclick = () => window.open(pics[at].url, "_blank");
    document.onkeydown = (e) => { if (e.key === "ArrowLeft") show(at - 1); if (e.key === "ArrowRight") show(at + 1); };
    show(0);
  }

  // The page's own first call and Supabase's sign-in event both arrive on load: draw once per user.
  let drawnFor;
  async function refresh(user) {
    if (PROFILE) renderProfile(PROFILE); else renderAccount(user);
    const key = user ? user.id : "";
    if (key === drawnFor) return;
    drawnFor = key;
    if (PROFILE && !OWNER) { main.innerHTML = `<section class="intro"><h1>${PROFILE_ERR ? 'Could not load this profile right now' : 'No profile called ' + esc(PROFILE)}</h1></section>`; return; }
    try {
      const { who, all } = await load(user);
      await (ID ? drawDetail(all, who) : drawList(all, who));
    } catch (e) { main.innerHTML = `<section class="intro"><h1>Could not load the sessions</h1><p>${esc(e.message || e)}</p></section>`; }
  }
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
})();
