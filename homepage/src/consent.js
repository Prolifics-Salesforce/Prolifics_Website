/* Cookie consent (27 Nov 2026, UK GDPR and PECR). Nothing non-essential loads before a choice.
   - Accept all and Reject all are equal buttons on the first layer; Manage opens per-category switches.
   - The choice is kept in one first-party cookie, prolifics_consent, for 180 days. Changing the version below asks again.
   - "Cookie settings" in the footer (any element with data-cookie-settings) reopens the choices at any time.
   - Withdrawing consent deletes the cookies of that category and reloads, so tags stop at once.
   Add a tag to a category in CATS[...].scripts; it will only ever load after that category is accepted.
   29 Nov 2026: this site runs no HubSpot script in the browser (forms post to /api/lead), so the one optional category
   is analytics: Google Tag Manager, which carries Google Analytics 4. %GTM_ID% is filled in by build_home.py. */
(function () {
  var NAME = "prolifics_consent", VERSION = 1, DAYS = 180;
  var GTM = { id: "gtm-loader", src: "https://www.googletagmanager.com/gtm.js?id=%GTM_ID%",
              before: function () { (window.dataLayer = window.dataLayer || []).push({ "gtm.start": new Date().getTime(), event: "gtm.js" }); } };
  var CATS = {
    analytics: {
      label: "Analytics (Google Analytics)",
      text: "Counts visits and pages viewed so we can improve the site, through Google Tag Manager. Also keeps, in this browser only, a list of the pages you viewed here; if you send us a form, that list is sent with it. Cookies: _ga and _ga_<ID> (2 years).",
      scripts: [GTM],
      cookies: [/^_ga/, /^_gid$/, /^_gat/]
    }
  };
  var shown = Object.keys(CATS);

  function read() {
    try {
      var m = document.cookie.match(new RegExp("(?:^|; )" + NAME + "=([^;]*)"));
      var v = m && JSON.parse(decodeURIComponent(m[1]));
      return v && v.v === VERSION ? v : null;
    } catch (e) { return null; }
  }
  function write(c) {
    c.v = VERSION; c.at = new Date().toISOString();
    document.cookie = NAME + "=" + encodeURIComponent(JSON.stringify(c)) + "; Max-Age=" + DAYS * 86400 + "; Path=/; SameSite=Lax" + (location.protocol === "https:" ? "; Secure" : "");
  }
  function wipe(patterns) {
    var host = location.hostname.split("."), doms = [""];
    for (var i = 0; i < host.length - 1; i++) doms.push("; Domain=." + host.slice(i).join("."));
    document.cookie.split("; ").forEach(function (kv) {
      var n = kv.split("=")[0];
      if (patterns.some(function (p) { return p.test(n); }))
        doms.forEach(function (d) { document.cookie = n + "=; Max-Age=0; Path=/" + d; });
    });
  }
  function load(cat) {
    CATS[cat].scripts.forEach(function (s) {
      if (document.getElementById(s.id)) return;
      if (s.before) s.before();
      var el = document.createElement("script"); el.id = s.id; el.src = s.src; el.async = true; el.defer = true;
      document.body.appendChild(el);
    });
  }
  /* Journey before a form (29 Nov 2026). First party only: nothing here makes a network request, so it works when
     HubSpot or Tag Manager scripts are blocked. With analytics consent, each page view adds { path, title, ts } to
     localStorage "plx_journey" (last 30, a repeat of the page just before is skipped), and the first visit stores
     "plx_first": landing path, referrer, utm_source, utm_medium, utm_campaign and time. pages.js sends both with a
     form to /api/lead, which writes them to HubSpot contact properties. Only the path is kept, never the query
     string, and the referrer is kept without its query string. The list is not cleared on submit, so a later form
     shows the fuller journey. Without consent nothing is stored, and withdrawing consent deletes both keys.
     The owner is to confirm this rule with legal. */
  var J_KEY = "plx_journey", F_KEY = "plx_first", J_MAX = 30;
  function journey(on) {
    try {
      if (!on) { localStorage.removeItem(J_KEY); localStorage.removeItem(F_KEY); return; }
      var now = Date.now(), path = location.pathname.slice(0, 200), list = [];
      try { list = JSON.parse(localStorage.getItem(J_KEY)) || []; } catch (e) { list = []; }
      if (!Array.isArray(list)) list = [];
      if (!localStorage.getItem(F_KEY)) {
        var q = new URLSearchParams(location.search), ref = "";
        try { if (document.referrer) { var u = new URL(document.referrer); if (u.host !== location.host) ref = u.origin + u.pathname; } } catch (e) {}
        var cut = function (k) { return (q.get(k) || "").slice(0, 120); };
        localStorage.setItem(F_KEY, JSON.stringify({ landing: path, referrer: ref.slice(0, 300), utm_source: cut("utm_source"),
          utm_medium: cut("utm_medium"), utm_campaign: cut("utm_campaign"), ts: now }));
      }
      var last = list[list.length - 1];
      if (!(last && last.path === path)) {
        list.push({ path: path, title: document.title.slice(0, 120), ts: now });
        localStorage.setItem(J_KEY, JSON.stringify(list.slice(-J_MAX)));
      }
      // Article and event pages get their real title from HubSpot a moment after loading: keep that one.
      setTimeout(function () {
        try {
          var l = JSON.parse(localStorage.getItem(J_KEY)) || [], e = l[l.length - 1], t = document.title.slice(0, 120);
          if (e && e.path === path && e.title !== t) { e.title = t; localStorage.setItem(J_KEY, JSON.stringify(l)); }
        } catch (x) {}
      }, 3000);
    } catch (e) {}   // storage blocked or full: the site works the same without it
  }
  function apply(c, before) {
    journey(!!c.analytics);
    shown.forEach(function (k) {
      if (c[k]) load(k);
      else if (before && before[k]) { wipe(CATS[k].cookies); location.reload(); }
    });
  }
  function choose(c) {
    var before = read(); write(c); close(); apply(c, before);
    var live = document.getElementById("cmp-live"); if (live) live.textContent = "Cookie choices saved.";
  }
  var all = function (on) { var c = {}; shown.forEach(function (k) { c[k] = on; }); return c; };

  var bar, dlg, lastFocus;
  function btn(t, cls, fn) { var b = document.createElement("button"); b.type = "button"; b.className = cls; b.textContent = t; b.addEventListener("click", fn); return b; }
  function banner() {
    bar = document.createElement("section");
    bar.className = "cmp"; bar.setAttribute("aria-label", "Cookie choices");
    bar.innerHTML = '<p class="cmp-h">Your cookie choices</p><p class="cmp-p">We use cookies that this site needs to work. With your permission we also use Google Analytics cookies to count visits. Nothing optional is set until you choose. '
      + 'You can change your mind at any time from Cookie settings at the foot of every page. <a href="/cookies">Cookie policy</a></p><div class="cmp-b"></div>';
    var b = bar.querySelector(".cmp-b");
    b.appendChild(btn("Accept all", "cmp-btn", function () { choose(all(true)); }));
    b.appendChild(btn("Reject all", "cmp-btn", function () { choose(all(false)); }));
    b.appendChild(btn("Manage choices", "cmp-btn cmp-ghost", function () { open(); }));
    document.body.appendChild(bar);
  }
  function build() {
    dlg = document.createElement("div");
    dlg.className = "cmp-dlg"; dlg.hidden = true;
    dlg.setAttribute("role", "dialog"); dlg.setAttribute("aria-modal", "true"); dlg.setAttribute("aria-labelledby", "cmp-t");
    var rows = '<li><div><b>Strictly necessary</b><span>Remembers your cookie choices and keeps the site and its contact forms working. Always on.</span></div><span class="cmp-on">Always on</span></li>';
    shown.forEach(function (k) {
      rows += '<li><div><b id="cmp-l-' + k + '">' + CATS[k].label + '</b><span>' + CATS[k].text + '</span></div>'
        + '<label class="cmp-sw"><input type="checkbox" role="switch" data-cat="' + k + '" aria-labelledby="cmp-l-' + k + '"><span aria-hidden="true"></span></label></li>';
    });
    dlg.innerHTML = '<div class="cmp-card"><h2 id="cmp-t">Cookie settings</h2><p>Choose which optional cookies Prolifics may use. Switches are off until you turn them on. '
      + 'Details are in our <a href="/cookies">cookie policy</a> and <a href="/uk/privacy-notice">UK privacy notice</a>.</p><ul class="cmp-l">' + rows + '</ul><div class="cmp-b"></div></div>';
    var b = dlg.querySelector(".cmp-b");
    b.appendChild(btn("Save choices", "cmp-btn", function () {
      var c = {}; [].forEach.call(dlg.querySelectorAll("input[data-cat]"), function (i) { c[i.getAttribute("data-cat")] = i.checked; }); choose(c);
    }));
    b.appendChild(btn("Accept all", "cmp-btn", function () { choose(all(true)); }));
    b.appendChild(btn("Reject all", "cmp-btn", function () { choose(all(false)); }));
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { close(true); return; }
      if (e.key !== "Tab") return;
      var f = dlg.querySelectorAll("a[href], button, input"), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) close(true); });
    document.body.appendChild(dlg);
    var live = document.createElement("p"); live.id = "cmp-live"; live.className = "cmp-sr"; live.setAttribute("aria-live", "polite"); document.body.appendChild(live);
  }
  function open() {
    if (!dlg) build();
    var c = read() || {};
    [].forEach.call(dlg.querySelectorAll("input[data-cat]"), function (i) { i.checked = !!c[i.getAttribute("data-cat")]; });
    lastFocus = document.activeElement; dlg.hidden = false; document.documentElement.classList.add("cmp-lock");
    dlg.querySelector("input, button").focus();
  }
  function close(keepBar) {
    if (dlg) dlg.hidden = true; document.documentElement.classList.remove("cmp-lock");
    if (!keepBar && bar) { bar.remove(); bar = null; }
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-cookie-settings]");
    if (t) { e.preventDefault(); open(); }
  });
  var c = read();
  if (c) apply(c); else banner();
})();
