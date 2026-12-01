window.GamePage = { async init(cfg) {
  const SLUG = cfg.slug;
  const DATA = await (await fetch(cfg.dataUrl || 'challenges.json')).json();
  const counted = new Set(DATA.groups.filter(g => g.counts !== false).flatMap(g => g.items.map(i => i.id)));
  const TOTAL = Math.max(...DATA.trail.map(s => s.at));
  const byId = new Map();
  let entries = new Map();   // id -> { done, date, note }
  const isDone = id => !!(entries.get(id) && entries.get(id).done);
  let user = null;

  const el = (tag, cls, html) => { const n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // The page skeleton comes from challenges.json "meta" (+ optional cfg.titleHTML / cfg.scene), so a
  // game's index.html only needs fonts, stylesheets and scripts.
  const META = DATA.meta || {};
  document.title = (META.name || SLUG) + ' Challenges';
  document.body.insertAdjacentHTML('afterbegin', `${cfg.scene || ''}
    <div class="wrap">
      <div class="topbar"><a class="back" href="../../index.html">&larr; All games</a><div id="account"></div></div>
      <header class="hero"><h1>${cfg.titleHTML || esc(META.title || META.name || SLUG)}</h1><div class="sub">${esc(META.subtitle || '')}</div></header>
      <section class="trail-card" aria-label="Progress">
        <div class="trail-head">
          <h2>${esc(META.progressTitle || 'Progress')}</h2>
          <div class="trail-count"><span id="doneCount">0</span> <small>/ <span id="totalCount"></span> ${esc(META.unit || 'achievements')}</small></div>
        </div>
        <div class="track"><div class="track-fill" id="fill"></div><div id="stops"></div></div>
      </section>
      <main id="groups"></main>
      <footer>${esc(META.footer || '')}</footer>
    </div>
    <div id="toast" role="status"></div>`);

  function toast(msg) {
    const t = document.getElementById('toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('on'), 4000);
  }

  const isCards = g => g.kind === 'scenario' || g.kind === 'cards';

  function card(item, i) {
    const c = el('div', 'card');
    if (cfg.card) { c.innerHTML = cfg.card(item, i) + '<span class="status" hidden></span>'; return c; }
    c.innerHTML = `
      <div class="card-head">${esc(item.title)}${cfg.badge ? cfg.badge(item) : ''}</div>
      <div class="card-body"><div class="m-inline">${cfg.detail(item)}</div>
        <span class="status" hidden></span>
      </div>`;
    return c;
  }

  function row(item, i) {
    const r = el('div', 'row');
    if (cfg.row) { r.innerHTML = cfg.row(item, i) + '<span class="status" hidden></span>'; return r; }
    r.innerHTML = `<span class="num">${i + 1}</span><span class="txt">${esc(item.title)}</span><span class="status" hidden></span>`;
    return r;
  }

  function persist(id, entry) {
    const before = entries.get(id);
    if (entry) entries.set(id, entry); else entries.delete(id);
    sync();
    BGCStore.save(SLUG, id, entry, user).catch(err => {
      if (before) entries.set(id, before); else entries.delete(id);
      sync(); toast('Could not save: ' + (err.message || err));
    });
  }

  function openItem(group, item, i) {
    BGCModal.open({
      kicker: group.title,
      title: item.title,
      detailHTML: isCards(group) ? `<div class="m-card">${cfg.detail(item)}</div>` : '',
      entry: entries.get(item.id),
      signedIn: !!user,
      photoKey: { slug: SLUG, id: item.id },
      onChange: e => persist(item.id, e),
    });
  }

  function bind(node, group, item, i) {
    node.dataset.id = item.id; node.tabIndex = 0; node.setAttribute('role', 'button'); node.setAttribute('aria-haspopup', 'dialog');
    byId.set(item.id, item);
    node.addEventListener('click', () => openItem(group, item, i));
    node.addEventListener('keydown', e => { if (e.target === node && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); openItem(group, item, i); } });
  }

  const root = document.getElementById('groups');
  DATA.groups.forEach(g => {
    const sec = el('section', 'paper');
    sec.innerHTML = `<div class="sign">${esc(g.title)}<span class="cnt" data-cnt="${g.id}"></span></div><p class="blurb">${esc(g.blurb)}</p>`;
    const wrap = el('div', isCards(g) ? 'grid' : 'rows');
    g.items.forEach((it, i) => { const n = isCards(g) ? card(it, i) : row(it, i); bind(n, g, it, i); wrap.appendChild(n); });
    sec.appendChild(wrap); root.appendChild(sec);
  });

  const stops = document.getElementById('stops');
  DATA.trail.forEach(s => {
    const d = el('div', 'stop', `<div class="hex">${s.at}</div><div class="lbl">${esc(s.name)}</div>`);
    d.style.left = (s.at / TOTAL * 100) + '%'; if (cfg.trailColors) d.style.setProperty('--c', cfg.trailColors[s.color]);
    d.dataset.at = s.at; stops.appendChild(d);
  });
  if (cfg.onTrail) cfg.onTrail(stops);

  function sync() {
    document.querySelectorAll('[data-id]').forEach(n => {
      const on = isDone(n.dataset.id);
      n.classList.toggle('done', on);
      n.setAttribute('aria-label', byId.get(n.dataset.id).title + (on ? ' (done)' : ''));
      const st = n.querySelector('.status');
      st.hidden = !on;
    });
    DATA.groups.forEach(g => {
      const k = g.items.filter(i => isDone(i.id)).length;
      document.querySelector(`[data-cnt="${g.id}"]`).textContent = `${k} / ${g.items.length}`;
    });
    const n = [...entries.keys()].filter(id => isDone(id) && counted.has(id)).length;
    document.getElementById('doneCount').textContent = n;
    document.getElementById('totalCount').textContent = TOTAL;
    const fill = document.getElementById('fill');
    fill.style.width = (n / TOTAL * 100) + '%';
    fill.style.backgroundSize = (n ? 100 * TOTAL / n : 100) + '% 100%';
    document.querySelectorAll('.stop').forEach(s => s.classList.toggle('on', n >= +s.dataset.at));
    if (cfg.onSync) cfg.onSync(n, TOTAL);
  }

  async function refresh(u) {
    user = u; renderAccount(u);
    if (BGCModal.isOpen()) return;   // don't pull the data out from under an open dialog
    try { entries = await BGCStore.load(SLUG, u); } catch (e) { entries = new Map(); toast('Could not load your progress: ' + e.message); }
    sync();
  }
  sync();
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
} };
