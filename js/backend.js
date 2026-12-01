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
    // Returns Map game_slug -> Set(challenge_id) for the signed-in user ({} map if signed out).
    async completions(gameSlug) {
      let q = sb.from("bgc_completions").select("game_slug, challenge_id");
      if (gameSlug) q = q.eq("game_slug", gameSlug);
      const { data, error } = await q;
      if (error) throw error;
      const map = new Map();
      (data || []).forEach((r) => {
        if (!map.has(r.game_slug)) map.set(r.game_slug, new Set());
        map.get(r.game_slug).add(r.challenge_id);
      });
      return map;
    },
    async setDone(gameSlug, challengeId, done) {
      const t = sb.from("bgc_completions");
      const { error } = done
        ? await t.upsert({ game_slug: gameSlug, challenge_id: challengeId }, { onConflict: "user_id,game_slug,challenge_id", ignoreDuplicates: true })
        : await t.delete().eq("game_slug", gameSlug).eq("challenge_id", challengeId);
      if (error) throw error;
    },
  };
})();
