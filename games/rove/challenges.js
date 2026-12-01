// ROVE challenges. The official rules sheet (Button Shy, ~/Downloads/rove-v2.png) names no missions
// or achievements; its only challenge is winning (7 missions) at each difficulty. Everything else is custom.
// Plain JS (not JSON) so the demo page also works when opened straight from disk.

const c = (id, title) => ({ id, title, source: 'custom' });

window.ROVE = {
  groups: [
    {
      id: 'diff',
      title: 'Difficulties',
      blurb: 'Complete 7 missions to win. Each difficulty sets how many cards you start with; the hand limit is always 5.',
      kind: 'difficulty',
      items: [
        { id: 'win-normal', title: 'Normal', hand: 5, pattern: '110011010', blurb: 'Win starting with a 5-card hand.' },
        { id: 'win-hard', title: 'Hard', hand: 4, pattern: '011110100', blurb: 'Win starting with a 4-card hand.' },
        { id: 'win-impossible', title: 'Impossible', hand: 3, pattern: '101010101', blurb: 'Win starting with a 3-card hand. Good luck, explorer.' },
      ].map(d => ({ ...d, source: 'official' })),
    },
    {
      id: 'feats',
      title: 'Expedition Feats',
      blurb: 'Clever plays within a single game. Any difficulty unless stated.',
      items: [
        c('feat-no-reshuffle', 'Win before the deck runs out (never flip the discard pile)'),
        c('feat-bonus-3', 'Earn bonus movement points (match a Movement Card’s pattern) 3 times in one game'),
        c('feat-one-card', 'Complete a mission using a single Movement Card'),
        c('feat-no-cards', 'Complete a mission without playing any Movement Card'),
        c('feat-full-hand', 'Win with 5 cards in hand'),
        c('feat-push-3', 'Push 3 modules with a single push move'),
        c('feat-all-six', 'Win after using all 6 module abilities'),
      ],
    },
    {
      id: 'grounded',
      title: 'Grounded Modules',
      blurb: 'Win while keeping some modules switched off. Any difficulty unless stated.',
      items: [
        c('gr-no-coil', 'Win without using Coil'),
        c('gr-no-brain', 'Win without using Brain'),
        c('gr-no-laser', 'Win without using Laser'),
        c('gr-one-ability', 'Win using at most 1 module ability'),
        c('gr-no-abilities', 'Win without using any module ability'),
        c('gr-hard-no-abilities', 'Win on Hard without using any module ability'),
        c('gr-impossible-two', 'Win on Impossible using at most 2 module abilities'),
      ],
    },
    {
      id: 'streaks',
      title: 'Long Haul',
      blurb: 'Back-to-back wins. A loss resets the streak.',
      items: [
        c('st-normal-3', 'Win 3 Normal games in a row'),
        c('st-hard-3', 'Win 3 Hard games in a row'),
        c('st-impossible-2', 'Win 2 Impossible games in a row'),
        c('st-ladder', 'Win Normal, then Hard, then Impossible, in a row'),
      ],
    },
  ],
  // One stop per 3 challenges, like the 7 missions of a game.
  trail: ['Crash site', 'Dune sea', 'Crater', 'Canyon', 'Ridge', 'Beacon', 'Rescue'],
};
