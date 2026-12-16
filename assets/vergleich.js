// Zwei Kantone vergleichen (/vergleich/): zwei Auswahlfelder, darunter die sieben Zeilen beider Kantone nebeneinander.
// Die Daten schreibt build.py als JSON in die Seite (#vg-daten), die Texte als data-texte. Kennt keine Sprache, ruft
// nichts ab. Die Adresse nennt die Wahl: #zh-be wählt beide Kantone vor, #zh nur den ersten. Eine Wahl schreibt die
// Adresse nach, ohne die Seite neu zu laden. Ein Unterschied wird nur vermerkt, wo beide Zeilen einen Vergleichswert
// haben und er sich unterscheidet. Ohne Skript bleiben die Felder versteckt.
(function () {
  var wahl = document.querySelector('[data-vergleich]');
  var quelle = document.getElementById('vg-daten');
  var ergebnis = document.querySelector('[data-vg-ergebnis]');
  if (!wahl || !quelle || !ergebnis) return;
  var D = JSON.parse(quelle.textContent);
  var T = JSON.parse(wahl.getAttribute('data-texte'));
  var a = document.getElementById('vg-a'), b = document.getElementById('vg-b');
  var status = document.getElementById('vg-status');
  var paar = document.getElementById('vg-paar');
  var liste = ergebnis.querySelector('[data-vg-liste]');
  wahl.hidden = false;

  function el(tag, klasse, text) {
    var x = document.createElement(tag);
    if (klasse) x.className = klasse;
    if (text) x.textContent = text;
    return x;
  }
  function zelle(k, i) {
    var kt = D.k[k], z = kt.z[i];
    var c = el('div', 'vg-zelle');
    c.appendChild(el('span', 'vg-kt', kt.n));
    if (z[0]) c.appendChild(el('span', 'chip ' + z[1], z[0]));
    c.appendChild(el('p', 'vg-kurz', z[2]));
    var l = el('a', 'text-link vg-link', T.details);
    l.href = z[3];
    l.setAttribute('aria-label', T.details + ': ' + kt.n + ', ' + D.t[i]);
    var p = el('p', 'vg-mehr');
    p.appendChild(l);
    c.appendChild(p);
    return c;
  }
  function zeige() {
    var ka = a.value, kb = b.value;
    if (!ka || !kb || ka === kb) {
      ergebnis.hidden = true;
      liste.textContent = '';
      status.textContent = ka && ka === kb ? T.doppelt : '';
      return;
    }
    paar.textContent = D.k[ka].f + ' · ' + D.k[kb].f;
    liste.textContent = '';
    var kopf = el('div', 'vg-kopf');
    kopf.setAttribute('aria-hidden', 'true');
    kopf.appendChild(el('span', '', T.thema));
    kopf.appendChild(el('span', '', D.k[ka].n));
    kopf.appendChild(el('span', '', D.k[kb].n));
    liste.appendChild(kopf);
    var n = 0;
    for (var i = 0; i < D.t.length; i++) {
      var wa = D.k[ka].z[i][4], wb = D.k[kb].z[i][4];
      var anders = wa !== null && wb !== null && wa !== wb;
      var zeile = el('div', 'vg-zeile');
      zeile.setAttribute('data-vg-zeile', '');
      var h = el('h3', 'vg-thema', D.t[i]);
      if (anders) {
        n++;
        zeile.setAttribute('data-unterschied', '');
        h.appendChild(document.createTextNode(' '));
        h.appendChild(el('span', 'chip note vg-diff', T.unterschied));
      }
      zeile.appendChild(h);
      zeile.appendChild(zelle(ka, i));
      zeile.appendChild(zelle(kb, i));
      liste.appendChild(zeile);
    }
    ergebnis.hidden = false;
    var m = String(D.t.length);
    status.textContent = n === 0 ? T.s_keine : (n === 1 ? T.s_eins : T.s_viele.replace('{n}', n)).replace('{m}', m);
  }
  function ausAdresse() {
    var teile = location.hash.slice(1).toLowerCase().split('-');
    a.value = D.k[teile[0]] ? teile[0] : '';
    b.value = teile[1] && D.k[teile[1]] ? teile[1] : '';
    zeige();
  }
  function merke() {
    var h = a.value ? '#' + a.value + (b.value ? '-' + b.value : '') : '';
    if (location.hash !== h && window.history && history.replaceState) {
      history.replaceState(null, '', location.pathname + location.search + h);
    }
    zeige();
  }
  a.addEventListener('change', merke);
  b.addEventListener('change', merke);
  window.addEventListener('hashchange', ausAdresse);
  ausAdresse();
})();
