// Cyberion-specific rendering; everything else is in js/game-page.js.
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
const pips = n => Array.from({ length: 5 }, (_, k) => `<span class="pip${k < n ? ' on' : ''}"></span>`).join('');

GamePage.init({
  slug: 'cyberion',
  card: it => `
    <div class="card-head">${esc(it.title)}</div>
    <div class="card-body">
      <div class="pips" title="Starting Support tokens: ${it.tokens}">${pips(it.tokens)}</div>
      <p>${esc(it.blurb)}</p>
    </div>`,
  detail: it => `<div class="pips" title="Starting Support tokens: ${it.tokens}">${pips(it.tokens)}</div><p>${esc(it.blurb)}</p>`,
});
