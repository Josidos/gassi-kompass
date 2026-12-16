// Rasse nachschlagen auf der Themenseite «Rasselisten und Hundeverbote» (/thema/rassen/ und ihre Fassungen).
// Die Suche bringt keine neue Angabe auf die Seite: Alle Punkte und Sätze der Karten «Rassen» stehen schon versteckt
// in der Seite (rassensuche() in build.py). Das Skript blendet ein, was zum Namen passt, und schreibt nur die
// Statuszeile, mit textContent. Es sagt nie, eine Rasse sei erlaubt. Kennt keine Sprache: Texte und gleichbedeutende
// Namen kommen als data-texte und data-namen aus build.py. Ruft nichts ab, speichert nichts.
(function () {
  'use strict';
  var wahl = document.querySelector('[data-rassensuche]');
  var erg = document.querySelector('[data-rs-ergebnis]');
  if (!wahl || !erg) return;
  var T = JSON.parse(wahl.getAttribute('data-texte'));
  var gruppen = JSON.parse(wahl.getAttribute('data-namen'));
  var feld = document.getElementById('rassensuche');
  var status = document.getElementById('rs-status');
  var beispiel = wahl.querySelector('[data-rs-beispiel]');
  var trefferListe = erg.querySelector('[data-rs-treffer]');
  var ohneBlock = erg.querySelector('[data-rs-ohne-block]');
  // wie rs_norm() in build.py: klein, ohne Akzente, «ß» als «ss», alles ausser Buchstaben und Ziffern als Leerzeichen
  function norm(s) {
    return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss')
      .replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function zusammen(s) { return s.replace(/ /g, ''); }
  var ohne = {};
  [].forEach.call(erg.querySelectorAll('[data-rs-ohne]'), function (li) { ohne[li.getAttribute('data-rs-ohne')] = li; });
  var kantone = [].map.call(erg.querySelectorAll('[data-rs-kt]'), function (li) {
    return {
      el: li, id: li.getAttribute('data-rs-kt'),
      e: [].map.call(li.querySelectorAll('[data-rs-e]'), function (x) {
        var n = norm(x.textContent);
        return { el: x, w: n.split(' '), z: zusammen(n), satz: x.hasAttribute('data-rs-satz') };
      })
    };
  });
  // Ist die ganze Eingabe ein Name aus RASSEN_NAMEN, zählen die anderen Namen seiner Gruppe mit.
  function varianten(q) {
    var alle = [q], zq = zusammen(q);
    gruppen.forEach(function (g) {
      if (g.some(function (v) { return zusammen(v) === zq; })) {
        g.forEach(function (v) { if (alle.indexOf(v) === -1) alle.push(v); });
      }
    });
    return alle;
  }
  // wie rs_passt() in build.py: jedes Wort ist Anfang eines Worts im Eintrag, oder die Eingabe ohne Leerzeichen
  // steht im Eintrag ohne Leerzeichen («pitbull» findet «Pit Bull Terrier»). In einem Satz des Texts stehen die
  // Wörter direkt hintereinander.
  function anfang(x, w) { return x.indexOf(w) === 0; }
  function passt(v, e) {
    var w = v.split(' '), ok;
    if (e.satz) {
      ok = false;
      for (var i = 0; !ok && i + w.length <= e.w.length; i++) {
        ok = w.every(function (x, j) { return anfang(e.w[i + j], x); });
      }
    } else {
      ok = w.every(function (x) { return e.w.some(function (y) { return anfang(y, x); }); });
    }
    return ok || e.z.indexOf(zusammen(v)) !== -1;
  }
  function zeige() {
    var q = norm(feld.value);
    beispiel.hidden = !!q;
    if (zusammen(q).length < 3) {
      erg.hidden = true;
      status.textContent = q ? T.s_kurz : '';
      return;
    }
    var alle = varianten(q), n = 0;
    kantone.forEach(function (k) {
      var m = 0;
      k.e.forEach(function (e) {
        var ok = alle.some(function (v) { return passt(v, e); });
        e.el.hidden = !ok;
        if (ok) m++;
      });
      k.el.hidden = !m;
      if (ohne[k.id]) ohne[k.id].hidden = !!m;
      if (m) n++;
    });
    trefferListe.hidden = !n;
    ohneBlock.hidden = n === kantone.length;
    erg.hidden = false;
    status.textContent = !n ? T.s_keine.replace('{q}', feld.value.trim())
      : n === 1 ? T.s_eins : T.s_viele.replace('{n}', n);
  }
  feld.addEventListener('input', zeige);
  wahl.hidden = false;
  zeige();
})();
