// The Last Lighthouse. A scenario shows its starting hand and sea as the real cards. The cards have no printed names,
// so the names (and the image files, cards/<name>.jpg, nightmare end up) are ours, after the picture on each card.
const cardImg = (name, side) => `<span class="lh-card ${side}"><img src="cards/${name.toLowerCase()}.jpg" alt="" loading="lazy" width="238" height="340"><small>${name}</small></span>`;
const setup = it => `
  <p class="lh-story">${it.blurb}</p>
  <div class="lh-label">Your hand</div>
  <div class="lh-cards">${it.hand.map(n => cardImg(n, 'trap')).join('')}</div>
  <div class="lh-label">The sea <span>lighthouse on the left</span></div>
  <div class="lh-cards sea">${it.nightmares.map(n => cardImg(n, 'nightmare')).join('')}${(it.traps || []).map(n => cardImg(n, 'trap')).join('')}</div>`;

GamePage.init({ slug: 'the-last-lighthouse', detail: setup });
