// All Supabase access lives here, so the rest of the site never touches it directly.
// Needs js/config.js and the supabase-js CDN script loaded first.
(function () {
  // If the CDN script was blocked or failed its integrity check, run signed out: progress stays in this browser.
  if (!window.supabase) {
    const off = () => Promise.reject(new Error("Sign-in is unavailable right now: the Supabase script did not load."));
    window.BGC = new Proxy({}, { get: (_, k) => (k === "user" ? async () => null : k === "onAuthChange" ? () => {} : off) });
    return;
  }
  const { supabaseUrl, supabaseKey } = window.BGC_CONFIG;
  const sb = window.supabase.createClient(supabaseUrl, supabaseKey);

  // Usernames become placeholder emails that are never shown or mailed.
  const DOMAIN = "bgc-tracker.app";
  const USERNAME_RE = /^[a-z0-9_]{3,20}$/;
  const toEmail = (u) => `${u}@${DOMAIN}`;
  const fromEmail = (e) => (e || "").split("@")[0];
  const toUser = (session) => (session && session.user ? { id: session.user.id, username: fromEmail(session.user.email) } : null);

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
      return toUser(data.session);
    },
    // Use the session the event carries and run cb outside the callback: calling Supabase from inside
    // onAuthStateChange can wait forever (supabase-js holds its auth lock), which left the page stale after sign out.
    onAuthChange(cb) {
      sb.auth.onAuthStateChange((_event, session) => { setTimeout(() => cb(toUser(session)), 0); });
    },
    // Sessions are readable by anyone (public profiles), so every read names whose rows it wants.
    // User id for a username, or null when there is no such account.
    async profileId(username) {
      const { data, error } = await sb.rpc("bgc_profile_id", { uname: username });
      if (error) throw error;
      return data;
    },
    // Map game_slug -> Set(challenge_id) done (listed in a session) for one user (home page counts).
    async completions(ownerId) {
      const { data, error } = await sb.from("bgc_sessions").select("game_slug, challenge_ids").eq("user_id", ownerId);
      if (error) throw error;
      const map = new Map();
      (data || []).forEach((r) => {
        if (!map.has(r.game_slug)) map.set(r.game_slug, new Set());
        (r.challenge_ids || []).forEach((id) => map.get(r.game_slug).add(id));
      });
      return map;
    },
    // ---- photos (private bucket, folder per user/game/challenge) ----
    async photoList(gameSlug, challengeId, ownerId) {
      const owner = ownerId || (await window.BGC.user()).id;
      const prefix = `${owner}/${gameSlug}/${challengeId}`;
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
    async sessions(gameSlug, ownerId) {
      const owner = ownerId || (await window.BGC.user()).id;
      const { data, error } = await sb.from("bgc_sessions")
        .select("id, played_on, note, challenge_ids").eq("game_slug", gameSlug).eq("user_id", owner);
      if (error) throw error;
      return (data || []).map((r) => ({ id: r.id, date: r.played_on, note: r.note, ids: r.challenge_ids || [] }));
    },
    // Every session of one user across all games, in one query (the Sessions page).
    async allSessions(ownerId) {
      const owner = ownerId || (await window.BGC.user()).id;
      const { data, error } = await sb.from("bgc_sessions")
        .select("id, game_slug, played_on, note, challenge_ids").eq("user_id", owner);
      if (error) throw error;
      return (data || []).map((r) => ({ id: r.id, slug: r.game_slug, date: r.played_on, note: r.note, ids: r.challenge_ids || [] }));
    },
    async saveSession(gameSlug, s) {
      const { error } = await sb.from("bgc_sessions").upsert(
        { id: s.id, game_slug: gameSlug, played_on: s.date || window.BGCStore.today(), note: s.note || "", challenge_ids: s.ids });
      if (error) throw error;
    },
    // Row first, photos after: if the photo removal fails the files are only orphaned, never a session left without its photos.
    async removeSession(gameSlug, id) {
      const photos = await window.BGC.photoList(gameSlug, "session-" + id);
      const { error } = await sb.from("bgc_sessions").delete().eq("id", id);
      if (error) throw error;
      if (photos.length) {
        const { error: e } = await sb.storage.from("bgc-photos").remove(photos.map((p) => p.path));
        if (e) console.warn("Session deleted, but its photos were not removed:", e);
      }
    },
  };
})();
