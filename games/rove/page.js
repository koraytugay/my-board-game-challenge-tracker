// ROVE-specific rendering; everything else is in js/game-page.js.
const MODULES = ['brain', 'coil', 'gripper', 'laser', 'motor', 'sensor'];
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

const hand = (it, i) => Array.from({ length: 5 }, (_, k) => `<span class="mini ${k < it.hand ? MODULES[(k + i) % 6] : 'empty'}"></span>`).join('');

GamePage.init({
  slug: 'rove',
  // The striped planet is the "O" of the logo; the landscape is fixed behind the page.
  titleHTML: 'R<span class="planet"></span>VE',
  scene: `<div class="scene" aria-hidden="true">
    <div class="sun"></div>
    <div class="ring"></div>
    <svg class="dunes" viewBox="0 0 1440 320" preserveAspectRatio="none">
      <path fill="var(--peach-light)" d="M0 140 L120 90 L230 130 L360 60 L480 120 L620 80 L760 140 L900 70 L1040 120 L1180 60 L1320 110 L1440 80 V320 H0Z"/>
      <path fill="var(--peach)" d="M0 190 C200 150 340 200 520 170 S880 130 1060 180 S1320 150 1440 170 V320 H0Z"/>
      <path fill="var(--dune)" d="M0 240 C240 200 420 250 700 220 S1120 200 1440 230 V320 H0Z"/>
      <path fill="var(--plum)" d="M0 280 C300 250 600 290 900 265 S1300 260 1440 275 V320 H0Z"/>
    </svg>
  </div>`,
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
