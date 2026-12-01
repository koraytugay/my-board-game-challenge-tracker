// Calico-specific rendering; everything else is in js/game-page.js.
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

GamePage.init({
  slug: 'calico',
  trailColors: { orange: 'var(--q-orange)', teal: 'var(--q-teal)', green: 'var(--q-green)', pink: 'var(--q-pink)', purple: 'var(--q-purple)', navy: 'var(--q-navy)' },
  badge: item => `<span class="score-badge" title="Score at least ${item.score} points">${item.score}+</span>`,
  detail: item => `
    <div class="goals" title="Design Goal Tiles to play with">${item.goals.map(g => `<span class="goal${g === '≠' ? ' diff' : ''}">${esc(g)}</span>`).join('')}</div>
    <div class="cats" title="Cat Scoring Tiles to play with">${item.cats.map(c => `<span class="cat">🐱 ${esc(c)}</span>`).join('')}</div>
    <div class="objs">${item.objectives.length
      ? item.objectives.map(o => `<div class="obj"><span class="oi">${o.icon}</span><span>${esc(o.text)}</span></div>`).join('')
      : ''}</div>
    <p class="m-score">Score at least <b>${item.score}</b> points.</p>`,
});
