// Gemeindeliste mit Filterfeld (Kantons- und Gemeindeseite). Ohne dieses Skript stehen alle Links im HTML, der Rest
// hinter «Alle N anzeigen» ist mit einem Klick auf die summary erreichbar, das Filterfeld bleibt versteckt.
// Mit Skript: Das Feld erscheint, beim Tippen werden Tafeln ausgeblendet, die nicht passen, das details geht auf.
// Gross- und Kleinschreibung und Akzente zählen nicht. Kennt keine Sprache (Texte stehen als data-Attribute) und ruft nichts ab.
(function () {
  function norm(t) {
    t = (t || '').toLowerCase();
    if (t.normalize) t = t.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    return t.replace(/[^a-z0-9]+/g, ' ').trim();
  }
  var boxen = document.querySelectorAll('[data-filter]');
  for (var i = 0; i < boxen.length; i++) (function (box) {
    var kopf = box.querySelector('[data-filter-kopf]');
    var feld = box.querySelector('[data-filter-feld]');
    var rest = box.querySelector('[data-filter-rest]');
    var leer = box.querySelector('[data-filter-leer]');
    if (!kopf || !feld) return;
    var tafeln = [].slice.call(box.querySelectorAll('a.dest'));
    var namen = tafeln.map(function (a) { return norm(a.textContent); });
    var warOffen = rest ? rest.open : false;
    kopf.hidden = false;
    feld.addEventListener('input', function () {
      var q = norm(feld.value), n = 0;
      if (q && !box.classList.contains('aktiv')) warOffen = rest ? rest.open : false;
      box.classList.toggle('aktiv', !!q);
      tafeln.forEach(function (a, k) {
        var da = !q || namen[k].indexOf(q) >= 0;
        a.hidden = !da;
        if (da) n++;
      });
      if (rest) rest.open = q ? true : warOffen;
      if (leer) leer.textContent = q && !n ? leer.getAttribute('data-text') : '';
    });
  })(boxen[i]);
})();
