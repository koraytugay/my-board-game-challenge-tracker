// Storage for game pages: the account (Supabase) when signed in, this browser's localStorage when not.
// The two are separate: signing in does not copy browser data into the account.
(function () {
  const key = (slug) => "bgc:" + slug;
  const readLocal = (slug) => {
    try { return JSON.parse(localStorage.getItem(key(slug)) || "{}"); } catch (e) { return {}; }
  };
  const writeLocal = (slug, obj) => {
    try { localStorage.setItem(key(slug), JSON.stringify(obj)); } catch (e) { throw new Error("This browser would not let me save."); }
  };

  window.BGCStore = {
    today() {
      const d = new Date();
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    },
    // -> Map challenge_id -> { done, date, note }
    async load(slug, user) {
      if (user) return BGC.entries(slug);
      return new Map(Object.entries(readLocal(slug)));
    },
    // entry === null removes the row (nothing recorded for this challenge).
    async save(slug, id, entry, user) {
      if (user) return entry ? BGC.saveEntry(slug, id, entry) : BGC.removeEntry(slug, id);
      const o = readLocal(slug);
      if (entry) o[id] = entry; else delete o[id];
      writeLocal(slug, o);
    },
    // Play sessions: [{ id, date, note, ids }]. Signed out they live under bgc-sessions:<slug>.
    async sessions(slug, user) {
      if (user) return BGC.sessions(slug);
      try { return JSON.parse(localStorage.getItem("bgc-sessions:" + slug) || "[]"); } catch (e) { return []; }
    },
    async saveSession(slug, s, user) {
      if (user) return BGC.saveSession(slug, s);
      const list = (await this.sessions(slug, null)).filter((x) => x.id !== s.id).concat([s]);
      try { localStorage.setItem("bgc-sessions:" + slug, JSON.stringify(list)); } catch (e) { throw new Error("This browser would not let me save."); }
    },
    async removeSession(slug, id, user) {
      if (user) return BGC.removeSession(slug, id);
      const list = (await this.sessions(slug, null)).filter((x) => x.id !== id);
      localStorage.setItem("bgc-sessions:" + slug, JSON.stringify(list));
    },
    // Ids of challenges marked done in this browser (for the home page when signed out).
    localDoneIds(slug) { return Object.entries(readLocal(slug)).filter(([, e]) => e && e.done).map(([id]) => id); },
  };
})();
