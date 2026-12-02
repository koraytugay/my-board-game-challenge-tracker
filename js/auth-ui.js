// Header account area + sign in / sign up dialog. Fills <div id="account"></div> when it exists (game pages create it after load). Needs window.BGC.
(function () {
  const dlg = document.createElement("dialog");
  dlg.className = "auth-dialog";
  dlg.innerHTML = `
    <form method="dialog" id="authForm">
      <h2 id="authTitle">Sign in</h2>
      <label>Username<input name="u" autocomplete="username" autocapitalize="none" autocorrect="off" spellcheck="false" required></label>
      <label>Password<input name="p" type="password" autocomplete="current-password" minlength="6" required></label>
      <p class="auth-err" id="authErr" role="alert"></p>
      <div class="auth-actions">
        <button type="submit" class="btn" id="authGo">Sign in</button>
        <button type="button" class="btn ghost" id="authCancel">Cancel</button>
      </div>
      <p class="auth-switch"><a href="#" id="authSwitch">New here? Create an account</a></p>
    </form>`;
  document.body.appendChild(dlg);

  let mode = "in";
  const $ = (id) => dlg.querySelector("#" + id);
  function setMode(m) {
    mode = m;
    $("authTitle").textContent = m === "in" ? "Sign in" : "Create account";
    $("authGo").textContent = m === "in" ? "Sign in" : "Sign up";
    $("authSwitch").textContent = m === "in" ? "New here? Create an account" : "Have an account? Sign in";
    dlg.querySelector("[name=p]").autocomplete = m === "in" ? "current-password" : "new-password";
    $("authErr").textContent = "";
  }
  window.openAuth = (m) => { setMode(m || "in"); dlg.showModal(); };

  $("authSwitch").onclick = (e) => { e.preventDefault(); setMode(mode === "in" ? "up" : "in"); };
  $("authCancel").onclick = () => dlg.close();
  $("authForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = e.target;
    $("authGo").disabled = true;
    try {
      if (mode === "up") await BGC.signUp(f.u.value, f.p.value);
      await BGC.signIn(f.u.value, f.p.value);
      f.reset(); dlg.close();
    } catch (err) {
      $("authErr").textContent = err.message;
    } finally { $("authGo").disabled = false; }
  });

  function render(user) {
    const slot = document.getElementById("account");
    if (!slot) return;
    slot.innerHTML = user
      ? `<span class="who">Hi, <b></b></span> <button class="btn ghost" id="out">Sign out</button>`
      : `<button class="btn" id="in">Sign in</button>`;
    if (user) {
      slot.querySelector("b").textContent = user.username;
      slot.querySelector("#out").onclick = () => BGC.signOut();
    } else slot.querySelector("#in").onclick = () => openAuth("in");
  }
  window.renderAccount = render;
  // Viewing someone's public profile: say whose it is, and link back to your own progress (same page, no ?profile).
  window.renderProfile = (name) => {
    const slot = document.getElementById("account");
    if (!slot) return;
    slot.innerHTML = `<span class="who">Viewing <b></b></span> <a class="btn ghost" href="${location.pathname}">My progress</a>`;
    slot.querySelector("b").textContent = name;
  };
})();
