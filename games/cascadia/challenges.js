// Cascadia challenges, extracted from the official rulebook (pages 13-14, plus the solo score chart on page 10).
// Plain JS (not JSON) so the demo page also works when opened straight from disk.
// Icon codes: wildlife = bear elk salmon hawk fox · habitats = river wetland forest mountain prairie · nature = nature token
// Scenario cards = Wildlife Scoring Card letters in the order Bear, Elk, Salmon, Hawk, Fox.

const t = (text, icons = []) => ({ text, icons });
const ALL_WILDLIFE = ['bear', 'elk', 'salmon', 'hawk', 'fox'];
const ALL_HABITATS = ['river', 'wetland', 'forest', 'mountain', 'prairie'];

window.CASCADIA = {
  groups: [
    {
      id: 'scn',
      title: 'Scenarios',
      blurb: 'Playable solo or multiplayer. Pass every objective of a scenario to earn it. Solo: start at 1 and work up to 15.',
      kind: 'scenario',
      items: [
        { n: 1, points: 80, cards: 'AAAAA', objectives: [] },
        { n: 2, points: 80, cards: 'BBBBB', objectives: [] },
        { n: 3, points: 80, cards: 'CCCCC', objectives: [] },
        { n: 4, points: 85, cards: 'DDDDD', objectives: [] },
        { n: 5, points: 85, cards: 'CDBBB', objectives: [t('Fully score Foxes 3 times', ['fox'])] },
        { n: 6, points: 85, cards: 'DBCCB', objectives: [t('Play at least 4 of each Wildlife', ALL_WILDLIFE)] },
        { n: 7, points: 90, cards: 'BCCDC', objectives: [t('Score at least 20 points in Hawks', ['hawk'])] },
        { n: 8, points: 90, cards: 'CBBAD', objectives: [t('End with at least 5 Nature Tokens', ['nature']), t('Bears cannot be placed next to Elk', ['bear', 'elk'])] },
        { n: 9, points: 90, cards: 'CADCB', objectives: [t('Play at least 10 of each Wildlife', ALL_WILDLIFE), t('Score at least 5 points in each Habitat', ALL_HABITATS)] },
        { n: 10, points: 95, cards: 'CBDBB', objectives: [t('Score 60 total points in Wildlife', ['wildlife-all']), t('Score at least 7 points in each of any 3 Habitats', ['habitat-any'])] },
        { n: 11, points: 95, cards: 'BAACA', objectives: [t('Score at least 30 points in Bears', ['bear']), t('Forests cannot be placed next to Rivers', ['forest', 'river'])] },
        { n: 12, points: 95, cards: 'ABAAC', objectives: [t('Fully score Salmon once', ['salmon']), t('Elk cannot be placed on Forests', ['elk', 'forest']), t('Score at least 12 points in any 1 Habitat', ['habitat-any'])] },
        { n: 13, points: 100, cards: 'DCCBC', objectives: [t('Fully score Elk once', ['elk']), t('Play at least 5 Hawks', ['hawk']), t('A Hawk must be adjacent to an Elk', ['hawk', 'elk'])] },
        { n: 14, points: 100, cards: 'ACBAD', objectives: [t('Mountains cannot be placed next to Prairies', ['mountain', 'prairie']), t('Wetlands cannot be placed next to Rivers', ['wetland', 'river']), t('Score 35 total points in Habitats', ['habitat-all'])] },
        { n: 15, points: 100, cards: 'ADADA', objectives: [t('End with at least 5 Nature Tokens', ['nature']), t('Score at least 7 points in each of any 3 Habitats', ['habitat-any']), t('Score at least 20 points in each of any 2 Wildlife', ['wildlife-any'])] },
      ].map(s => ({
        id: `scn-${String(s.n).padStart(2, '0')}`,
        title: `Scenario ${s.n}`,
        score: s.points,
        cards: s.cards,
        objectives: s.objectives,
        source: 'official',
      })),
    },
    {
      id: 'normal',
      title: 'Normal Game',
      blurb: 'Play a normal multiplayer game. If you win and the goal is met, you earn it (max one achievement per game).',
      kind: 'list',
      items: [
        'Score 80+ points', 'Score 85+ points', 'Score 90+ points', 'Score 95+ points', 'Score 100+ points',
        'Score 105+ points', 'Score 110+ points',
        'Have no Nature Tokens left',
        'Have no Bears', 'Have no Elk', 'Have no Salmon', 'Have no Hawks', 'Have no Foxes',
        'Have more than 10 of a single Wildlife',
        'Win majority for 3 Habitats',
        'Score 5+ points for all Habitats',
        'Score 12+ points for a single Habitat',
        'Score 15+ points from a single Habitat',
        'Score 10+ points for each Wildlife',
        'Score 20+ points for two Wildlife',
        'Score 30+ points for a single Wildlife',
        'End the game with 5+ Nature Tokens',
        'End the game with 10+ Nature Tokens',
        'Have no completed Keystone Habitats',
        'Only have 3 types of Wildlife',
      ].map((text, i) => ({ id: `normal-${String(i + 1).padStart(2, '0')}`, title: text, source: 'official' })),
    },
    {
      id: 'rule',
      title: 'Rule Restrictions',
      blurb: 'Play a multiplayer game with one restriction. Win it to earn that restriction.',
      kind: 'list',
      items: [
        'At least one Habitat must match when placing tiles',
        'No matching Habitats may touch when placing tiles (ignore Habitat scoring)',
        'Habitat scoring change: every corridor of exactly three scores 3 points',
        'Habitat scoring change: corridors must be 5+ in size to score',
        'Play with a display of only three pairs of tiles/tokens',
        'Play with two sets of Wildlife Scoring Cards; each player picks which one to score',
        'No Starter Habitat Tiles: start with two random Habitat Tiles',
        'Two Nature Tokens are required to take a Nature Token action',
        'You may not place the Wildlife Token on the Habitat Tile you just placed',
        'Revealing scoring cards: each player secretly holds one, and reveals it when playing a Nature Token',
      ].map((text, i) => ({ id: `rule-${String(i + 1).padStart(2, '0')}`, title: text, source: 'official' })),
    },
    {
      id: 'solo',
      title: 'Solo Ranks',
      blurb: 'The solo score chart (page 10). Not part of the 50 achievements, just fun to collect.',
      kind: 'list',
      counts: false,
      items: [
        ['60+', 'A good start!'], ['70+', "You're getting it!"], ['80+', 'Very Good!'],
        ['90+', 'Excellent!'], ['100+', 'Elite!'], ['110+', 'Ascended!!'],
      ].map(([pts, name], i) => ({ id: `solo-${i + 1}`, title: `${pts} points: ${name}`, source: 'official' })),
    },
  ],
  // The hiking trail on page 12: an achievement count unlocks each stop.
  trail: [
    { at: 8, name: 'River Study', habitat: 'river' },
    { at: 16, name: 'Wetland Study', habitat: 'wetland' },
    { at: 24, name: 'Forest Study', habitat: 'forest' },
    { at: 32, name: 'Mountain Study', habitat: 'mountain' },
    { at: 40, name: 'Prairie Study', habitat: 'prairie' },
    { at: 50, name: 'Cascadian Biologist', habitat: 'bio' },
  ],
};
