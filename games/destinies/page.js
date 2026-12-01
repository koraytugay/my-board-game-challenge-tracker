// Destinies-specific rendering; everything else is in js/game-page.js.
const esc = s => String(s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));

GamePage.init({
  slug: 'destinies',
  detail: item => `<p>${esc(item.blurb)}</p>`,
});
