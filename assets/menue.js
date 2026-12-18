/* Gassi-Kompass: Kopfzeile und «Nach oben».
   Auf dem Telefon öffnet der Knopf «Menü» die Punkte der Kopfzeile. Er schliesst mit Esc, mit einem Tipp daneben und
   beim Wechsel auf die breite Ansicht. «Nach oben» erscheint nach anderthalb Bildschirmen. Auf der Startseite und auf
   /gemeinden/ springt «Suche» ins Suchfeld, auf allen anderen Seiten führt der Link zur Startseite mit offener Suche.
   Alle Texte stehen als data-Attribute im HTML, dieses Skript kennt keine Sprache und ruft nichts ab. */
(function () {
  var kopf = document.querySelector(".kopf"), knopf = document.querySelector(".kopf-knopf");
  var reduziert = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (kopf && knopf) {
    var setze = function (auf) {
      kopf.classList.toggle("offen", auf);
      knopf.setAttribute("aria-expanded", auf ? "true" : "false");
      if (auf) knopf.setAttribute("aria-label", knopf.getAttribute("data-zu")); else knopf.removeAttribute("aria-label");
    };
    knopf.hidden = false;
    knopf.addEventListener("click", function () { setze(!kopf.classList.contains("offen")); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && kopf.classList.contains("offen")) { setze(false); knopf.focus(); }
    });
    document.addEventListener("click", function (ev) {
      if (kopf.classList.contains("offen") && !kopf.contains(ev.target)) setze(false);
    });
    if (window.matchMedia) {
      var breit = matchMedia("(min-width: 761px)");
      var wechsel = function () { if (breit.matches) setze(false); };
      if (breit.addEventListener) breit.addEventListener("change", wechsel); else if (breit.addListener) breit.addListener(wechsel);
    }
  }

  /* Suche im Kopf: ist das Suchfeld auf der Seite, geht der Fokus dorthin, sonst führt der Link zur Startseite */
  var suche = document.querySelector(".kopf-suche");
  function zumFeld() {
    var feld = document.getElementById("ortssuche");
    if (!feld || feld.closest("[hidden]")) return false;
    feld.scrollIntoView({ block: "center", behavior: reduziert ? "auto" : "smooth" });
    feld.focus({ preventScroll: true });
    return true;
  }
  if (suche) {
    suche.addEventListener("click", function (ev) {
      if (kopf && kopf.classList.contains("offen") && knopf) { kopf.classList.remove("offen"); knopf.setAttribute("aria-expanded", "false"); }
      if (document.getElementById("ortssuche") && zumFeld()) ev.preventDefault();
    });
    if (location.hash === "#ortssuche") {
      var versuche = 0, warte = setInterval(function () { if (zumFeld() || ++versuche > 20) clearInterval(warte); }, 50);
    }
  }

  /* «Nach oben» */
  var oben = document.querySelector(".nach-oben");
  if (oben) {
    var mass = 0, wartet = false;
    var pruefe = function () {
      wartet = false;
      var sichtbar = window.pageYOffset > window.innerHeight * 1.5;
      if (sichtbar === oben.hidden) oben.hidden = !sichtbar;
    };
    window.addEventListener("scroll", function () { if (!wartet) { wartet = true; requestAnimationFrame(pruefe); } }, { passive: true });
    oben.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduziert ? "auto" : "smooth" });
      var haupt = document.getElementById("inhalt");
      if (haupt) haupt.focus({ preventScroll: true });
    });
    pruefe();
  }
})();
