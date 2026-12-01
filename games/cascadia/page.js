// Cascadia-specific rendering; everything else is in js/game-page.js.
const EMOJI = { bear: '🐻', elk: '🦌', salmon: '🐟', hawk: '🦅', fox: '🦊', nature: '🌲' };
const WILDLIFE = ['bear', 'elk', 'salmon', 'hawk', 'fox'];
const HABITATS = ['river', 'wetland', 'forest', 'mountain', 'prairie'];
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

function icon(code) {
  if (WILDLIFE.includes(code) || code === 'nature') return `<span class="tok ${code}">${EMOJI[code]}</span>`;
  if (HABITATS.includes(code)) return `<span class="hexi ${code}"></span>`;
  if (code.startsWith('habitat')) return `<span class="hexi any"></span>`;
  if (code.startsWith('wildlife')) return `<span class="tok any">★</span>`;
  return '';
}

GamePage.init({
  slug: 'cascadia',
  trailColors: { river: 'var(--river)', wetland: 'var(--wetland)', forest: 'var(--forest-h)', mountain: 'var(--mountain)', prairie: 'var(--prairie)', bio: 'var(--berry)' },
  badge: item => `<span class="score-badge" title="Score at least ${item.score} points">${item.score}</span>`,
  detail: item => {
    const strip = [...item.cards].map((l, i) => `<div class="wl">${icon(WILDLIFE[i])}${l}</div>`).join('');
    const objs = item.objectives.length
      ? item.objectives.map(o => `<div class="obj"><span class="icons">${o.icons.map(icon).join('')}</span><span>${esc(o.text)}</span></div>`).join('')
      : `<div class="obj none">Just the score. Nothing else.</div>`;
    return `<div class="cards-strip" title="Wildlife Scoring Cards: Bear, Elk, Salmon, Hawk, Fox">${strip}</div>${objs}<p class="m-score">Score at least <b>${item.score}</b> points.</p>`;
  },
});
