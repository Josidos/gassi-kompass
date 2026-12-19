// Steht in der Adresse die id eines details (Zeile einer Themenseite wie #kt-ag, Pflicht oder lokale Regel wie #haftpflicht, Quellenliste im Fuss #quellen), wird es aufgeklappt, beim Laden und bei
// jedem Wechsel des Ankers. Ohne Skript bleiben die Zeilen zu und lassen sich von Hand öffnen. Kennt keine Sprache.
(function () {
  function auf() {
    var id = location.hash.slice(1);
    if (!id) return;
    try { id = decodeURIComponent(id); } catch (x) { return; }
    var d = document.getElementById(id);
    if (!d) return;
    // Das Ziel selbst (Zeile einer Kantons- oder Gemeindeseite wie #haftpflicht, #lokal-1) und alle details darum aufklappen.
    var geoeffnet = false;
    for (var n = d; n; n = n.parentElement) {
      if (n.tagName === 'DETAILS' && !n.open) { n.open = true; geoeffnet = true; }
    }
    if (d.tagName === 'DETAILS' || geoeffnet) d.scrollIntoView();
  }
  // Lange Quellenliste im Fuss: am Telefon zu, am breiten Bildschirm von Anfang an offen.
  if (window.matchMedia && window.matchMedia('(min-width: 860px)').matches) {
    var breit = document.querySelectorAll('details[data-breit-offen]');
    for (var i = 0; i < breit.length; i++) breit[i].open = true;
  }
  auf();
  window.addEventListener('hashchange', auf);
  // Gleicher Anker ein zweites Mal angeklickt: kein hashchange, die Zeile soll trotzdem wieder aufgehen.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a && a.getAttribute('href') === location.hash) setTimeout(auf, 0);
  });
})();
