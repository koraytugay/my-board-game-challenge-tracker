// ROVE-specific rendering; everything else is in js/game-page.js.
const MODULES = ['brain', 'coil', 'gripper', 'laser', 'motor', 'sensor'];
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

const hand = (it, i) => Array.from({ length: 5 }, (_, k) => `<span class="mini ${k < it.hand ? MODULES[(k + i) % 6] : 'empty'}"></span>`).join('');

GamePage.init({
  slug: 'rove',
  card: (it, i) => {
    const cells = [...it.pattern].map(b => `<i class="${b === '1' ? 'on' : ''}"></i>`).join('');
    return `
      <div class="card-art"><div class="pattern" aria-hidden="true">${cells}</div><span class="tier">${esc(it.title)}</span></div>
      <div class="card-body">
        <div class="hand" title="Starting hand: ${it.hand} cards">${hand(it, i)}<b>${it.hand}</b></div>
        <p>${esc(it.blurb)}</p>
      </div>`;
  },
  detail: it => `<div class="hand" title="Starting hand: ${it.hand} cards">${hand(it, 0)}<b>${it.hand}</b></div><p>${esc(it.blurb)}</p>`,
  onTrail: stops => stops.insertAdjacentHTML('beforeend', `<svg class="rover" viewBox="0 0 40 34" aria-hidden="true"><circle cx="9" cy="5" r="4"/><path d="M11 7 L17 13" stroke="currentColor" stroke-width="2.5"/><path d="M12 12 H32 a3 3 0 0 1 3 3 V22 a6 6 0 0 1 0 12 H6 a6 6 0 0 1 0-12 h3 V15 a3 3 0 0 1 3-3Z"/><circle cx="23" cy="18" r="3" fill="#fff"/><circle cx="30" cy="18" r="3" fill="#fff"/></svg>`),
  onSync: (n, total) => { const r = document.querySelector('.rover'); if (r) r.style.left = (n / total * 100) + '%'; },
});
