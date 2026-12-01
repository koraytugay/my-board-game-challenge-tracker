// Storage for game pages. Progress lives only in the account (Supabase); signed-out visitors see everything read-only.
(function () {
  window.BGCStore = {
    today() {
      const d = new Date();
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
    },
    // -> Map challenge_id -> { date, note } (empty when signed out)
    async load(slug, user) { return user ? BGC.entries(slug) : new Map(); },
    // entry === null removes the challenge (not done).
    async save(slug, id, entry) {
      return entry ? BGC.saveEntry(slug, id, entry) : BGC.removeEntry(slug, id);
    },
  };
})();
