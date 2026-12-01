// One storage API for game pages: Supabase when signed in, this browser's localStorage when not.
(function () {
  const key = (slug) => "bgc:" + slug;
  const readLocal = (slug) => {
    try { return JSON.parse(localStorage.getItem(key(slug)) || "{}"); } catch (e) { return {}; }
  };
  const writeLocal = (slug, obj) => {
    try { localStorage.setItem(key(slug), JSON.stringify(obj)); } catch (e) {}
  };

  window.BGCStore = {
    today() {
      const d = new Date();
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    },
    // -> Map challenge_id -> { date, note }
    async load(slug, user) {
      if (user) return BGC.entries(slug);
      return new Map(Object.entries(readLocal(slug)));
    },
    // entry === null removes the challenge (not done).
    async save(slug, id, entry, user) {
      if (user) return entry ? BGC.saveEntry(slug, id, entry) : BGC.removeEntry(slug, id);
      const o = readLocal(slug);
      if (entry) o[id] = entry; else delete o[id];
      writeLocal(slug, o);
    },
    localCount(slug) { return Object.keys(readLocal(slug)).length; },
  };
})();
