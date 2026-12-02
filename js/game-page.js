window.GamePage = { async init(cfg) {
  const SLUG = cfg.slug;
  const DATA = await (await fetch(cfg.dataUrl || 'challenges.json')).json();
  const counted = new Set(DATA.groups.filter(g => g.counts !== false).flatMap(g => g.items.map(i => i.id)));
  const TOTAL = Math.max(...DATA.trail.map(s => s.at));
  const byId = new Map();
  let entries = new Map();   // id -> { done, date, note }
  const isDone = id => !!(entries.get(id) && entries.get(id).done);
  let user = null;
  let sessions = [];          // [{ id, date, note, ids }]
  let sessionsError = '';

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
      <section class="sessions-card" aria-label="Play sessions">
        <div class="trail-head"><h2>Sessions</h2><button type="button" class="btn" id="logSession">Log a session</button></div>
        <div id="sessionList" class="rows"></div>
      </section>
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
    // Sessions only list done achievements: undoing one takes it out of every session that lists it.
    if (!(entry && entry.done)) sessions.filter(x => x.ids.includes(id)).forEach(x => {
      x.ids = x.ids.filter(k => k !== id);
      BGCStore.saveSession(SLUG, x, user).catch(err => toast('Could not update the session: ' + (err.message || err)));
      drawSessions();
    });
  }

  const fmtDate = d => d ? new Date(d + 'T00:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) : 'No date';
  const byDate = () => [...sessions].sort((a, b) => (b.date || '').localeCompare(a.date || ''));

  function drawSessions() {
    const box = document.getElementById('sessionList'); box.innerHTML = '';
    if (sessionsError) { box.innerHTML = `<p class="blurb">${esc(sessionsError)}</p>`; return; }
    if (!sessions.length) { box.innerHTML = '<p class="blurb">No sessions yet. Log one to enter the date, notes and photos once for every achievement you got at the table, or for none.</p>'; return; }
    byDate().forEach(s => {
      const n = s.ids.length, note = (s.note || '').trim();
      const r = el('div', 'row session', `<span class="txt"><b>${esc(fmtDate(s.date))}</b> · ${n ? n + (n > 1 ? ' achievements' : ' achievement') : 'no achievements'}${note ? ' · ' + esc(note.length > 60 ? note.slice(0, 60) + '…' : note) : ''}</span>`);
      r.tabIndex = 0; r.setAttribute('role', 'button'); r.setAttribute('aria-haspopup', 'dialog');
      r.addEventListener('click', () => openSession(s));
      r.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); openSession(s); } });
      box.appendChild(r);
    });
  }

  // One date, note and photo set for a play session; ticking a challenge here marks it done on the session's date.
  function openSession(s) {
    let saved = sessions.some(x => x.id === s.id);
    // shortcut: writes are not rolled back on failure, only reported; add rollback if saves start failing in practice.
    const save = () => {
      if (!saved) { saved = true; sessions.push(s); }
      drawSessions();
      return BGCStore.saveSession(SLUG, s, user).catch(err => toast('Could not save the session: ' + (err.message || err)));
    };
    const pick = DATA.groups.map(g => `<fieldset class="s-group"><legend>${esc(g.title)}</legend>${g.items.map(it =>
      `<label class="s-item"><input type="checkbox" value="${esc(it.id)}"${s.ids.includes(it.id) ? ' checked' : ''}><span>${esc(it.title)}</span>${isDone(it.id) && !s.ids.includes(it.id) ? '<small>already done</small>' : ''}</label>`).join('')}</fieldset>`).join('');
    BGCModal.open({
      session: true,
      kicker: 'Play session',
      title: saved ? fmtDate(s.date) : 'New session',
      detailHTML: `<div class="s-pick"><div class="m-label">Achievements from this session</div>${pick}</div>`,
      entry: { done: false, date: s.date, note: s.note },
      signedIn: !!user,
      photoKey: { slug: SLUG, id: 'session-' + s.id },
      beforePhoto: () => saved ? null : save(),
      onDelete: async () => {
        if (!saved) return true;
        if (!confirm('Delete this session and its photos? Its achievements stay marked done.')) return false;
        try { await BGCStore.removeSession(SLUG, s.id, user); } catch (e) { toast('Could not delete: ' + (e.message || e)); return false; }
        sessions = sessions.filter(x => x.id !== s.id); drawSessions(); return true;
      },
      onChange: e => {
        const old = s.date;
        s.date = (e && e.date) || BGCStore.today(); s.note = (e && e.note) || '';
        // Move the dates of achievements this session marked, so they follow the session.
        if (old !== s.date) s.ids.forEach(id => { const c = entries.get(id); if (c && c.done && c.date === old) persist(id, { ...c, date: s.date }); });
        save();
      },
    });
    document.querySelectorAll('.bgc-modal .s-item input').forEach(cb => cb.onchange = () => {
      const id = cb.value;
      s.ids = cb.checked ? [...s.ids, id] : s.ids.filter(x => x !== id);
      if (cb.checked && !isDone(id)) { const c = entries.get(id) || {}; persist(id, { done: true, date: s.date, note: c.note || '' }); }
      save();
    });
  }
  document.getElementById('logSession').onclick = () => openSession({ id: crypto.randomUUID(), date: BGCStore.today(), note: '', ids: [] });

  function openItem(group, item, i) {
    const linked = byDate().filter(s => s.ids.includes(item.id));
    BGCModal.open({
      kicker: group.title,
      title: item.title,
      detailHTML: (isCards(group) ? `<div class="m-card">${cfg.detail(item)}</div>` : '') +
        (linked.length ? `<div class="m-linked">Logged in session: ${linked.map(s => `<button type="button" class="m-link" data-sid="${s.id}">${esc(fmtDate(s.date))}</button>`).join(' ')}</div>` : ''),
      entry: entries.get(item.id),
      signedIn: !!user,
      photoKey: { slug: SLUG, id: item.id },
      extraPhotoKeys: linked.map(s => ({ slug: SLUG, id: 'session-' + s.id })),
      onChange: e => persist(item.id, e),
    });
    document.querySelectorAll('.bgc-modal .m-link').forEach(b => b.onclick = () => {
      BGCModal.close(); openSession(sessions.find(s => s.id === b.dataset.sid));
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
    try { sessions = await BGCStore.sessions(SLUG, u); sessionsError = ''; } catch (e) { sessions = []; sessionsError = 'Could not load your sessions: ' + e.message; }
    sync(); drawSessions();
  }
  sync();
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
} };
