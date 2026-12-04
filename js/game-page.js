window.GamePage = { async init(cfg) {
  const SLUG = cfg.slug;
  const DATA = await (await fetch(cfg.dataUrl || 'challenges.json')).json();
  const counted = new Set(DATA.groups.filter(g => g.counts !== false).flatMap(g => g.items.map(i => i.id)));
  const TOTAL = Math.max(...DATA.trail.map(s => s.at));
  const byId = new Map();
  let user = null;
  let sessions = [];          // [{ id, date, note, ids }]; an achievement is done when a session lists it
  const isDone = id => sessions.some(s => s.ids.includes(id));
  let sessionsError = '';
  // ?profile=<username>: show that account's progress, read-only (no logging, no editing).
  const PROFILE = new URLSearchParams(location.search).get('profile');
  let PROFILE_ERR = false;   // a failed lookup is not the same as no such profile
  const OWNER = PROFILE ? await BGC.profileId(PROFILE).catch(() => { PROFILE_ERR = true; return null; }) : null;
  const profileQS = PROFILE ? '?profile=' + encodeURIComponent(PROFILE) : '';

  const el = (tag, cls, html) => { const n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // The page skeleton comes from challenges.json "meta" (+ optional cfg.titleHTML / cfg.scene), so a
  // game's index.html only needs fonts, stylesheets and scripts.
  const META = DATA.meta || {};
  document.title = (META.name || SLUG) + ' Challenges';
  document.body.insertAdjacentHTML('afterbegin', `${cfg.scene || ''}
    <div class="wrap">
      <div class="topbar"><a class="back" href="../../index.html${profileQS}">&larr; All games</a><div id="account"></div></div>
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
        <div class="trail-head"><h2>Sessions</h2><a class="all-sessions" href="../../sessions.html?game=${SLUG}${PROFILE ? '&profile=' + encodeURIComponent(PROFILE) : ''}">Gallery</a>${PROFILE ? '' : '<button type="button" class="btn" id="logSession">Log a session</button>'}</div>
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

  const fmtDate = d => d ? new Date(d + 'T00:00').toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) : 'No date';
  const byDate = () => [...sessions].sort((a, b) => (b.date || '').localeCompare(a.date || ''));

  function drawSessions() {
    const box = document.getElementById('sessionList'); box.innerHTML = '';
    if (sessionsError) { box.innerHTML = `<p class="blurb">${esc(sessionsError)}</p>`; return; }
    if (!sessions.length) { box.innerHTML = PROFILE ? '<p class="blurb">No sessions yet.</p>' : '<p class="blurb">No sessions yet. Log one to enter the date, notes and photos once for every achievement you got at the table, or for none.</p>'; return; }
    byDate().forEach(s => {
      const n = s.ids.filter(id => byId.has(id)).length, note = (s.note || '').trim();   // removed challenges are not counted
      const r = el('div', 'row session', `<span class="txt"><b>${esc(fmtDate(s.date))}</b> · ${n ? n + (n > 1 ? ' achievements' : ' achievement') : 'no achievements'}${note ? ' · ' + esc(note.length > 60 ? note.slice(0, 60) + '…' : note) : ''}</span>`);
      r.tabIndex = 0; r.setAttribute('role', 'button'); r.setAttribute('aria-haspopup', 'dialog');
      r.addEventListener('click', () => showSession(s));
      r.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); showSession(s); } });
      box.appendChild(r);
    });
  }

  // One date, note and photo set for a play session. Ticking an achievement here is the only way to mark it done;
  // deleting the session un-does what no other session lists.
  function openSession(s) {
    let saved = sessions.some(x => x.id === s.id);
    // shortcut: writes are not rolled back on failure, only reported; add rollback if saves start failing in practice.
    // Saves run one at a time, each sending the session as it is then, so a slow earlier save cannot land last and undo a later tick.
    let queue = Promise.resolve();
    const save = () => {
      if (!saved) { saved = true; sessions.push(s); }
      drawSessions(); sync();
      queue = queue.then(() => BGCStore.saveSession(SLUG, s, user)).catch(err => toast('Could not save the session: ' + (err.message || err)));
      return queue;
    };
    if (!saved && s.ids.length) save();   // opened from an achievement with it ticked: keep it even if nothing else changes
    const pick = DATA.groups.map(g => `<fieldset class="s-group"><legend>${esc(g.title)}</legend>${g.items.map(it =>
      `<label class="s-item"><input type="checkbox" value="${esc(it.id)}"${s.ids.includes(it.id) ? ' checked' : ''}><span>${esc(it.title)}</span>${isDone(it.id) && !s.ids.includes(it.id) ? '<small>done before</small>' : ''}</label>`).join('')}</fieldset>`).join('');
    BGCModal.open({
      kicker: 'Play session',
      title: saved ? fmtDate(s.date) : 'New session',
      detailHTML: `<div class="s-pick"><div class="m-label">Achievements from this session</div>${pick}</div>`,
      entry: { date: s.date, note: s.note },
      signedIn: !!user,
      photoKey: { slug: SLUG, id: 'session-' + s.id },
      beforePhoto: () => saved ? null : save(),
      onDelete: async () => {
        if (!saved) return true;
        if (!confirm('Delete this session and its photos? Achievements it ticked are no longer done, unless another session ticked them too.')) return false;
        await queue;   // a save still in flight would otherwise re-create the row after the delete
        try { await BGCStore.removeSession(SLUG, s.id, user); } catch (e) { toast('Could not delete: ' + (e.message || e)); return false; }
        sessions = sessions.filter(x => x.id !== s.id); drawSessions(); sync(); return true;
      },
      onChange: e => { s.date = e.date || BGCStore.today(); s.note = e.note; save(); },
    });
    document.querySelectorAll('.bgc-modal .s-item input').forEach(cb => cb.onchange = () => {
      const id = cb.value;
      s.ids = cb.checked ? [...s.ids, id] : s.ids.filter(x => x !== id);
      save();
    });
  }
  // On a profile a session opens read-only: date, notes, achievements and photos.
  function viewSession(s) {
    const items = s.ids.map(id => byId.get(id)).filter(Boolean).map(it => `<li>${esc(it.title)}</li>`).join('');
    BGCModal.open({
      readOnly: true, owner: OWNER,
      kicker: 'Play session', title: fmtDate(s.date),
      detailHTML: (s.note.trim() ? `<p class="m-note-view">${esc(s.note)}</p>` : '') +
        `<div class="m-label">Achievements</div>${items ? `<ul class="m-ach">${items}</ul>` : '<p class="m-todo">None this time.</p>'}`,
      photoKey: { slug: SLUG, id: 'session-' + s.id },
    });
  }
  const showSession = s => PROFILE ? viewSession(s) : openSession(s);
  const newSession = ids => ({ id: crypto.randomUUID(), date: BGCStore.today(), note: '', ids });
  if (!PROFILE) document.getElementById('logSession').onclick = () => openSession(newSession([]));

  // Read-only: an achievement shows the sessions that ticked it (date, notes) and their photos.
  function openItem(group, item, i) {
    const linked = byDate().filter(s => s.ids.includes(item.id));
    const list = linked.map(s => `<li><button type="button" class="m-link" data-sid="${s.id}">${esc(fmtDate(s.date))}</button>${s.note.trim() ? `<span>${esc(s.note)}</span>` : ''}</li>`).join('');
    BGCModal.open({
      readOnly: true,
      kicker: group.title,
      title: item.title,
      detailHTML: (isCards(group) ? `<div class="m-card">${cfg.detail(item)}</div>` : '') +
        (linked.length ? `<div class="m-label">Done in ${linked.length > 1 ? 'sessions' : 'session'}</div><ul class="m-linked">${list}</ul>`
          : PROFILE ? '<p class="m-todo">Not done yet.</p>' : '<p class="m-todo">Not done yet. Log a session to tick it.</p><button type="button" class="btn m-log">Log a session with this</button>'),
      signedIn: !!user, owner: OWNER,
      photoKey: linked.length ? { slug: SLUG, id: 'session-' + linked[0].id } : null,
      extraPhotoKeys: linked.slice(1).map(s => ({ slug: SLUG, id: 'session-' + s.id })),
    });
    document.querySelectorAll('.bgc-modal .m-link').forEach(b => b.onclick = () => {
      BGCModal.close(); showSession(sessions.find(s => s.id === b.dataset.sid));
    });
    const log = document.querySelector('.bgc-modal .m-log');
    if (log) log.onclick = () => { BGCModal.close(); openSession(newSession([item.id])); };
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

  // When the stop names would run into each other (narrow screens), they move into a list under the track.
  const trailCard = stops.closest('.trail-card');
  trailCard.appendChild(el('ul', 'stop-list', DATA.trail.map(s => `<li class="stop-item" data-at="${s.at}"><b>${s.at}</b> ${esc(s.name)}</li>`).join('')));
  function fitTrail() {
    trailCard.classList.remove('crowded');
    const boxes = [...stops.querySelectorAll('.lbl')].map(l => l.getBoundingClientRect());
    // a theme may hide the names on phones (zero width): list them then too
    trailCard.classList.toggle('crowded', boxes.some((b, i) => !b.width || (i && b.left < boxes[i - 1].right + 6)));
  }
  fitTrail();
  addEventListener('resize', fitTrail);
  document.fonts.ready.then(fitTrail);
  document.fonts.addEventListener('loadingdone', fitTrail);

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
    const n = [...counted].filter(isDone).length;
    document.getElementById('doneCount').textContent = n;
    document.getElementById('totalCount').textContent = TOTAL;
    const fill = document.getElementById('fill');
    fill.style.width = (n / TOTAL * 100) + '%';
    fill.style.backgroundSize = (n ? 100 * TOTAL / n : 100) + '% 100%';
    document.querySelectorAll('.stop, .stop-item').forEach(s => s.classList.toggle('on', n >= +s.dataset.at));
    if (cfg.onSync) cfg.onSync(n, TOTAL);
  }

  // The last loaded sessions are drawn at once on the next visit (display only), so the page doesn't jump from 0.
  const CACHE = PROFILE ? null : 'bgc-cache:' + SLUG;
  async function refresh(u) {
    user = u;
    if (PROFILE) renderProfile(PROFILE); else renderAccount(u);
    if (BGCModal.isOpen()) return;   // don't pull the data out from under an open dialog
    try {
      if (PROFILE && !OWNER) throw new Error(PROFILE_ERR ? 'the profile could not be loaded right now' : `there is no profile called ${PROFILE}`);
      sessions = PROFILE ? await BGC.sessions(SLUG, OWNER) : await BGCStore.sessions(SLUG, u); sessionsError = '';
      if (CACHE) localStorage.setItem(CACHE, JSON.stringify(sessions));
    } catch (e) { sessions = []; sessionsError = 'Could not load the sessions: ' + e.message; }
    sync(); drawSessions();
    setTimeout(() => document.documentElement.classList.add('ready'), 50);
  }
  try { sessions = CACHE && JSON.parse(localStorage.getItem(CACHE)) || []; } catch (e) { sessions = []; }
  sync(); drawSessions();
  BGC.onAuthChange(refresh);
  refresh(await BGC.user());
} };
