// All Supabase access lives here, so the rest of the site never touches it directly.
// Needs js/config.js and the supabase-js CDN script loaded first.
(function () {
  const { supabaseUrl, supabaseKey } = window.BGC_CONFIG;
  const sb = window.supabase.createClient(supabaseUrl, supabaseKey);

  // Usernames become placeholder emails that are never shown or mailed.
  const DOMAIN = "bgc-tracker.app";
  const USERNAME_RE = /^[a-z0-9_]{3,20}$/;
  const toEmail = (u) => `${u}@${DOMAIN}`;
  const fromEmail = (e) => (e || "").split("@")[0];

  function cleanUsername(raw) {
    const u = (raw || "").trim().toLowerCase();
    if (!USERNAME_RE.test(u)) throw new Error("Username: 3-20 characters, lowercase letters, digits or _.");
    return u;
  }

  window.BGC = {
    async signUp(username, password) {
      const { error } = await sb.auth.signUp({ email: toEmail(cleanUsername(username)), password });
      if (error) throw new Error(/registered/i.test(error.message) ? "That username is taken." : error.message);
    },
    async signIn(username, password) {
      const { error } = await sb.auth.signInWithPassword({ email: toEmail(cleanUsername(username)), password });
      if (error) throw new Error("Wrong username or password.");
    },
    signOut: () => sb.auth.signOut(),
    async user() {
      const { data } = await sb.auth.getSession();
      const u = data.session && data.session.user;
      return u ? { id: u.id, username: fromEmail(u.email) } : null;
    },
    onAuthChange(cb) {
      sb.auth.onAuthStateChange(() => window.BGC.user().then(cb));
    },
    // Map game_slug -> Set(challenge_id) for the signed-in user (used for home page counts).
    async completions() {
      const { data, error } = await sb.from("bgc_completions").select("game_slug, challenge_id").eq("done", true);
      if (error) throw error;
      const map = new Map();
      (data || []).forEach((r) => {
        if (!map.has(r.game_slug)) map.set(r.game_slug, new Set());
        map.get(r.game_slug).add(r.challenge_id);
      });
      return map;
    },
    // Map challenge_id -> { date, note } for one game.
    async entries(gameSlug) {
      const { data, error } = await sb.from("bgc_completions")
        .select("challenge_id, done, completed_on, note").eq("game_slug", gameSlug);
      if (error) throw error;
      return new Map((data || []).map((r) => [r.challenge_id, { done: r.done, date: r.completed_on || "", note: r.note }]));
    },
    async saveEntry(gameSlug, challengeId, entry) {
      const { error } = await sb.from("bgc_completions").upsert(
        { game_slug: gameSlug, challenge_id: challengeId, done: !!entry.done, completed_on: entry.date || null, note: entry.note || "" },
        { onConflict: "user_id,game_slug,challenge_id" });
      if (error) throw error;
    },
    // ---- photos (private bucket, folder per user/game/challenge) ----
    async photoList(gameSlug, challengeId) {
      const u = await window.BGC.user();
      const prefix = `${u.id}/${gameSlug}/${challengeId}`;
      const { data, error } = await sb.storage.from("bgc-photos").list(prefix, { limit: 50, sortBy: { column: "created_at", order: "asc" } });
      if (error) throw error;
      const paths = (data || []).filter((o) => /\.jpg$/.test(o.name)).map((o) => `${prefix}/${o.name}`);
      if (!paths.length) return [];
      const { data: signed, error: e2 } = await sb.storage.from("bgc-photos").createSignedUrls(paths, 3600);
      if (e2) throw e2;
      return signed.filter((s) => s.signedUrl).map((s) => ({ path: s.path, url: s.signedUrl }));
    },
    async photoAdd(gameSlug, challengeId, blob) {
      const u = await window.BGC.user();
      const path = `${u.id}/${gameSlug}/${challengeId}/${Date.now()}.jpg`;
      const { error } = await sb.storage.from("bgc-photos").upload(path, blob, { contentType: "image/jpeg" });
      if (error) throw error;
    },
    async photoRemove(path) {
      const { error } = await sb.storage.from("bgc-photos").remove([path]);
      if (error) throw error;
    },
    // ---- play sessions (date, note, photos, linked challenge ids) ----
    async sessions(gameSlug) {
      const { data, error } = await sb.from("bgc_sessions")
        .select("id, played_on, note, challenge_ids").eq("game_slug", gameSlug);
      if (error) throw error;
      return (data || []).map((r) => ({ id: r.id, date: r.played_on, note: r.note, ids: r.challenge_ids || [] }));
    },
    async saveSession(gameSlug, s) {
      const { error } = await sb.from("bgc_sessions").upsert(
        { id: s.id, game_slug: gameSlug, played_on: s.date || window.BGCStore.today(), note: s.note || "", challenge_ids: s.ids });
      if (error) throw error;
    },
    async removeSession(gameSlug, id) {
      const photos = await window.BGC.photoList(gameSlug, "session-" + id);
      if (photos.length) {
        const { error } = await sb.storage.from("bgc-photos").remove(photos.map((p) => p.path));
        if (error) throw error;
      }
      const { error } = await sb.from("bgc_sessions").delete().eq("id", id);
      if (error) throw error;
    },
    async removeEntry(gameSlug, challengeId) {
      const { error } = await sb.from("bgc_completions").delete()
        .eq("game_slug", gameSlug).eq("challenge_id", challengeId);
      if (error) throw error;
    },
  };
})();
