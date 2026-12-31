// BioZero: Tokyo. The hero brushes in the second word, and a story chapter shows its setup under its name
// (its title is "Name: map, Objective, Escape Plan", so the session window and gallery show the setup too).
GamePage.init({
  slug: 'biozero-tokyo', detail: () => '', titleHTML: 'BioZero<span>Tokyo</span>',
  row: (item, i) => {
    const [name, setup] = item.id.startsWith('story-') ? item.title.split(': ') : [item.title];
    return `<span class="num">${i + 1}</span><span class="txt">${setup ? `<b class="chapter">${name}</b>${setup.split(', ').map(s => `<small>${s}</small>`).join('')}` : name}</span>`;
  }
});
