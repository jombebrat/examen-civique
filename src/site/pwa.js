// Coq Civique : application installable (service worker) et bouton « Installer » de la page d'aide.
// Aucune invitation ne s'ouvre toute seule : on installe depuis /installer-application/ (lien en bas des pages).
(function () {
  "use strict";
  var cfg = window.COQ_PWA || {};
  if ("serviceWorker" in navigator && cfg.sw) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(cfg.sw, { scope: cfg.scope || "/" }).catch(function () {});
    });
  }
  var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true;
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var deferred = null;
  window.COQ_INSTALL = { standalone: standalone, ios: ios, available: function () { return !!deferred; }, prompt: prompt };
  function prompt() {
    if (!deferred) { if (cfg.guide) location.href = cfg.guide; return Promise.resolve(false); }
    deferred.prompt();
    return deferred.userChoice.then(function (c) { deferred = null; return c && c.outcome === "accepted"; }).catch(function () { return false; });
  }
  // On garde l'événement pour le bouton de la page d'aide, et le navigateur n'affiche pas non plus sa propre bannière
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault(); deferred = e;
    document.querySelectorAll("[data-install]").forEach(function (b) { b.hidden = false; });
  });
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-install]");
    if (!b) return;
    ev.preventDefault();
    if (deferred) { prompt(); return; }
    var t = document.getElementById(ios ? "iphone" : "android"); if (t) t.scrollIntoView({ behavior: "smooth" });
  });
  if (standalone) document.documentElement.classList.add("is-app");
})();
