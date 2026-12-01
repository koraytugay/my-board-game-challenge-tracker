(async function () {
  const SLUG = 'cascadia';
  const EMOJI = { bear: '🐻', elk: '🦌', salmon: '🐟', hawk: '🦅', fox: '🦊', nature: '🌲' };
  const WILDLIFE = ['bear', 'elk', 'salmon', 'hawk', 'fox'];
  const HABITATS = ['river', 'wetland', 'forest', 'mountain', 'prairie'];
  const TRAIL_COLORS = { river: 'var(--river)', wetland: 'var(--wetland)', forest: 'var(--forest-h)', mountain: 'var(--mountain)', prairie: 'var(--prairie)', bio: 'var(--berry)' };

  const DATA = await (await fetch('challenges.json')).json();
  const counted = new Set(DATA.groups.filter(g => g.counts !== false).flatMap(g => g.items.map(i => i.id)));
  const total = counted.size;
  const byId = new Map();
  let entries = new Map();   // id -> { done, date, note }
  const isDone = id => !!(entries.get(id) && entries.get(id).done);
  let user = null;

  const el = (tag, cls, html) => { const n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  function toast(msg) {
    const t = document.getElementById('toast'); t.textContent = msg; t.classList.add('on');
    clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('on'), 4000);
  }

  function icon(code) {
    if (WILDLIFE.includes(code) || code === 'nature') return `<span class="tok ${code}">${EMOJI[code]}</span>`;
    if (HABITATS.includes(code)) return `<span class="hexi ${code}"></span>`;
    if (code.startsWith('habitat')) return `<span class="hexi any"></span>`;
    if (code.startsWith('wildlife')) return `<span class="tok any">★</span>`;
    return '';
  }

  const boxBtn = '<button type="button" class="box" aria-label="Toggle done">✓</button>';

  function scenarioDetail(item) {
    const strip = [...item.cards].map((l, i) => `<div class="wl">${icon(WILDLIFE[i])}${l}</div>`).join('');
    const objs = item.objectives.length
      ? item.objectives.map(o => `<div class="obj"><span class="icons">${o.icons.map(icon).join('')}</span><span>${esc(o.text)}</span></div>`).join('')
      : `<div class="obj none">Just the score. Nothing else.</div>`;
    return `<div class="m-card"><div class="cards-strip" title="Wildlife Scoring Cards: Bear, Elk, Salmon, Hawk, Fox">${strip}</div>${objs}<p class="m-score">Score at least <b>${item.score}</b> points.</p></div>`;
  }

  function card(item) {
    const c = el('div', 'card');
    c.innerHTML = `
      <div class="card-head">${esc(item.title)}<span class="score-badge" title="Score at least ${item.score} points">${item.score}</span></div>
      <div class="card-body">${scenarioDetail(item).replace('class="m-card"', 'class="m-inline"')}
        <div class="done-stamp">${boxBtn}<span class="lab"></span></div>
      </div>`;
    return c;
  }

  function row(item, i) {
    const r = el('div', 'row');
    r.innerHTML = `<span class="num">${i + 1}</span><span class="txt">${esc(item.title)}</span>${boxBtn}`;
    return r;
  }

  function persist(id, entry) {
    const before = entries.get(id);
    if (entry) entries.set(id, entry); else entries.delete(id);
    sync();
    BGCStore.save(SLUG, id, entry).catch(err => {
      if (before) entries.set(id, before); else entries.delete(id);
      sync(); toast('Could not save: ' + (err.message || err));
    });
  }

  function openItem(group, item, i) {
    BGCModal.open({
      kicker: group.title,
      title: item.title,
      detailHTML: group.kind === 'scenario' ? scenarioDetail(item) : '',
      entry: entries.get(item.id),
      signedIn: !!user,
      onChange: e => persist(item.id, e),
    });
  }

  function bind(node, group, item, i) {
    node.dataset.id = item.id; node.tabIndex = 0; node.setAttribute('role', 'button'); node.setAttribute('aria-haspopup', 'dialog');
    byId.set(item.id, item);
    const toggle = () => {
      if (!user) return openAuth('in');
      const cur = entries.get(item.id) || { date: '', note: '' };
      persist(item.id, cur.done ? { ...cur, done: false } : { done: true, date: cur.date || BGCStore.today(), note: cur.note });
    };
    node.addEventListener('click', e => { if (e.target.closest('.box')) { toggle(); } else openItem(group, item, i); });
    node.addEventListener('keydown', e => { if (e.target === node && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); openItem(group, item, i); } });
  }

  const root = document.getElementById('groups');
  DATA.groups.forEach(g => {
    const sec = el('section', 'paper');
    sec.innerHTML = `<div class="sign">${esc(g.title)}<span class="cnt" data-cnt="${g.id}"></span></div><p class="blurb">${esc(g.blurb)}</p>`;
    const wrap = el('div', g.kind === 'scenario' ? 'grid' : 'rows');
    g.items.forEach((it, i) => { const n = g.kind === 'scenario' ? card(it) : row(it, i); bind(n, g, it, i); wrap.appendChild(n); });
    sec.appendChild(wrap); root.appendChild(sec);
  });

  const stops = document.getElementById('stops');
  DATA.trail.forEach(s => {
    const d = el('div', 'stop', `<div class="hex">${s.at}</div><div class="lbl">${esc(s.name)}</div>`);
    d.style.left = (s.at / 50 * 100) + '%'; d.style.setProperty('--c', TRAIL_COLORS[s.habitat]);
    d.dataset.at = s.at; stops.appendChild(d);
  });

  function sync() {
    document.querySelectorAll('[data-id]').forEach(n => {
      const on = isDone(n.dataset.id);
      n.classList.toggle('done', on);
      const b = n.querySelector('.box'); if (b) b.setAttribute('aria-pressed', on);
      const lab = n.querySelector('.lab'); if (lab) lab.textContent = on ? 'Passed!' : 'Not yet';
    });
    DATA.groups.forEach(g => {
      const k = g.items.filter(i => isDone(i.id)).length;
      document.querySelector(`[data-cnt="${g.id}"]`).textContent = `${k} / ${g.items.length}`;
    });
    const n = [...entries.keys()].filter(id => isDone(id) && counted.has(id)).length;
    document.getElementById('doneCount').textContent = n;
    const fill = document.getElementById('fill');
    fill.style.width = (n / 50 * 100) + '%';
    fill.style.backgroundSize = (n ? 5000 / n : 100) + '% 100%';
    document.querySelectorAll('.stop').forEach(s => s.classList.toggle('on', n >= +s.dataset.at));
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
})();
