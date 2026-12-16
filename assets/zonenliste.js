// Liste der Hundezonen unter der Karte (/zh/zuerich/karte/): Suchfeld für den Namen, Wahl der Art und Statuszeile,
// alles im Browser. Ohne Skript stehen die Flächen nach Art in zugeklappten Gruppen da. Kennt keine Sprache: Die Texte
// kommen als data-texte aus build.py. Ruft nichts ab und lädt nie die Karte. Erst wenn die Karte geladen ist
// (Ereignis «karte-bereit» von assets/karte.js), bekommt jeder Eintrag den Knopf «Auf der Karte zeigen».
(function () {
  'use strict';
  var wahl = document.querySelector('[data-zonenliste]');
  var liste = document.querySelector('[data-zl-liste]');
  if (!wahl || !liste) return;
  var T = JSON.parse(wahl.getAttribute('data-texte'));
  var feld = document.getElementById('zonensuche');
  var status = document.getElementById('zl-status');
  var gruppen = [].slice.call(liste.querySelectorAll('[data-zl-gruppe]'));
  var eintraege = [].slice.call(liste.querySelectorAll('li[data-i]'));
  var zahlen = gruppen.map(function (d) { return d.querySelector('[data-zl-zahl]'); });
  var alle = zahlen.map(function (z) { return z.textContent; });
  var art = '', vorher = null;
  // wie such_norm() in build.py: klein, ohne Akzente, alles ausser Buchstaben und Ziffern als Leerzeichen
  function norm(s) {
    return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss')
      .replace(/[^a-z0-9]+/g, ' ').trim();
  }
  var namen = eintraege.map(function (li) { return norm(li.querySelector('b').textContent); });
  function setze(text, n, m) { return text.replace('{n}', n).replace('{m}', m); }
  function zeige() {
    var woerter = norm(feld.value).split(' ').filter(Boolean);
    var offen = art || woerter.length, n = 0, je = {};
    // Vor der ersten Eingabe merken, welche Gruppen offen waren: Ohne Suchwort und Wahl kehrt die Liste dorthin zurück.
    if (offen && !vorher) vorher = gruppen.map(function (d) { return d.open; });
    eintraege.forEach(function (li, i) {
      var g = li.parentNode.parentNode.getAttribute('data-zl-gruppe');
      var ok = (!art || g === art) && woerter.every(function (w) { return namen[i].indexOf(w) !== -1; });
      li.hidden = !ok;
      if (ok) { n++; je[g] = (je[g] || 0) + 1; }
    });
    gruppen.forEach(function (d, i) {
      var z = zahlen[i], k = je[d.getAttribute('data-zl-gruppe')] || 0;
      // Beim Filtern nennt die Zeile der Gruppe die Treffer darin («9 von 69 …»), sonst die Gesamtzahl wie gebaut
      z.textContent = offen ? z.getAttribute('data-teil').replace('{n}', k) : alle[i];
      if (offen) { d.hidden = !k; d.open = !d.hidden; }
      else { d.hidden = false; if (vorher) d.open = vorher[i]; }
    });
    if (!offen) vorher = null;
    var m = eintraege.length;
    status.textContent = !n ? T.s_keine : n === m ? setze(T.s_alle, n, m) : n === 1 ? setze(T.s_eins, n, m) : setze(T.s_teil, n, m);
  }
  wahl.addEventListener('click', function (ev) {
    var b = ev.target.closest('button[data-zl-art]');
    if (!b) return;
    var neu = b.getAttribute('data-zl-art');
    art = neu === art ? '' : neu;  // ein zweiter Druck hebt die Wahl auf
    [].forEach.call(wahl.querySelectorAll('button[data-zl-art]'), function (k) {
      k.setAttribute('aria-pressed', k.getAttribute('data-zl-art') === art ? 'true' : 'false');
    });
    zeige();
  });
  feld.addEventListener('input', zeige);
  // Knopf «Auf der Karte zeigen» erst mit geladener Karte. Den Klick nimmt assets/karte.js über data-karte-zeige.
  function knoepfe() {
    if (liste.hasAttribute('data-zl-karte')) return;
    liste.setAttribute('data-zl-karte', '');
    eintraege.forEach(function (li) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'zl-zeige';
      b.setAttribute('data-karte-zeige', li.getAttribute('data-i'));
      b.textContent = T.zeigen;
      b.setAttribute('aria-label', T.zeigen + ': ' + li.querySelector('b').textContent);
      li.appendChild(b);
    });
  }
  var karte = document.querySelector('[data-karte]');
  if (karte && karte.getAttribute('data-stand') === 'bereit') knoepfe();
  document.addEventListener('karte-bereit', knoepfe);
  wahl.hidden = false;
  zeige();
})();
