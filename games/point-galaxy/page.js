// Point Galaxy rows get a themed medallion; everything else is in js/game-page.js.
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

function medallion(id) {
  const score = id.match(/^solo-score-(\d+)$/);
  if (score) return `<b class="num-med">${score[1]}</b>`;
  const e = id.includes('sun') ? '☀️' : id.includes('moon') ? '🌙' : id.includes('asteroid') ? '☄️'
    : id.includes('rocket') ? '🚀' : id.includes('research') ? '🔬' : id.startsWith('ai-') ? '🤖'
    : id.includes('solar') || id.includes('planet') ? '🪐' : '⭐';
  return `<span class="med">${e}</span>`;
}

GamePage.init({
  slug: 'point-galaxy',
  detail: () => '',
  row: it => `${medallion(it.id)}<span class="txt">${esc(it.title)}</span>`,
});
