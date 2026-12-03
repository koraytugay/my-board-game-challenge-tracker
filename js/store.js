// Storage for game pages: the account (Supabase) when signed in, this browser's localStorage when not.
// The two are separate: signing in does not copy browser data into the account.
// Play sessions are the record: an achievement is done when a session lists it.
(function () {
  const sKey = (slug) => "bgc-sessions:" + slug;
  const read = (k, empty) => { try { return JSON.parse(localStorage.getItem(k) || empty); } catch (e) { return JSON.parse(empty); } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { throw new Error("This browser would not let me save."); } };

  const localSessions = (slug) => read(sKey(slug), "[]");

  window.BGCStore = {
    today() {
      const d = new Date();
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    },
    // -> [{ id, date, note, ids }]
    async sessions(slug, user) { return user ? BGC.sessions(slug) : localSessions(slug); },
    async saveSession(slug, s, user) {
      if (user) return BGC.saveSession(slug, s);
      write(sKey(slug), localSessions(slug).filter((x) => x.id !== s.id).concat([s]));
    },
    async removeSession(slug, id, user) {
      if (user) return BGC.removeSession(slug, id);
      write(sKey(slug), localSessions(slug).filter((x) => x.id !== id));
    },
    // Ids of achievements done in this browser (for the home page when signed out).
    localDoneIds(slug) { return [...new Set(localSessions(slug).flatMap((s) => s.ids))]; },
  };
})();
