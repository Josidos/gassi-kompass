/* Gassi-Planer der Gassi-Karte (Entwurf vom 18. Dezember 2026). Plant im Browser eine Route auf dem Wegnetz von
   swissTLM3D (swisstopo): Rundgang mit gewünschter Länge oder Weg zu einem Ziel, auf Wunsch flach, durch Wald, Park
   oder am Wasser. Die Kacheln des Wegnetzes (/wegnetz/<e>_<n>.json, gebaut von tools/wegnetz.py) lädt das Skript erst
   nach dem Druck auf «Route planen». Start und Ziel bleiben im Browser. Das Skript kennt keine Sprache.
   Startadresse (seit 18. Dezember 2026): Erst nach dem Druck auf «Suchen» geht der eingegebene Text an die Adresssuche
   von geo.admin.ch (swisstopo). Gemerkte Startpunkte bleiben im Browser (localStorage, Schlüssel «gk-start»). */
(function () {
  'use strict';
  var wurzel = document.querySelector('[data-gk]');
  var box = document.querySelector('[data-gp]');
  if (!wurzel || !box) return;
  var T = JSON.parse(box.getAttribute('data-texte'));
  var QUELLE = box.getAttribute('data-netz');
  var KACHEL = 5000;
  var F = { wald: 1, wasser: 2, park: 4, wanderweg: 8, natur: 16, klein: 32, gross: 64 };
  var status = box.querySelector('[data-gp-status]');
  var ergebnis = box.querySelector('[data-gp-ergebnis]');
  var planKnopf = box.querySelector('[data-gp-planen]');
  var andereKnopf = box.querySelector('[data-gp-andere]');
  var zielKnopf = box.querySelector('[data-gp-ziel-setzen]');
  var startKnopf = box.querySelector('[data-gp-start-setzen]');
  var zielZeile = box.querySelector('[data-gp-ziel]');
  var distanz = box.querySelector('#gp-distanz');
  var distanzWert = box.querySelector('[data-gp-distanz-wert]');
  var adrForm = box.querySelector('[data-gp-adresse-form]');
  var adresse = box.querySelector('#gp-adresse');
  var adrListe = box.querySelector('[data-gp-adressen]');
  var merkKnopf = box.querySelector('[data-gp-merken]');
  var favBox = box.querySelector('[data-gp-favoriten]');
  var favListe = box.querySelector('[data-gp-fav-liste]');
  var SUCHE = box.getAttribute('data-adresssuche');
  var FAV = 'gk-start', FAV_MAX = 8;
  var index = null, kacheln = {}, linie = null, marken = [], ziel = null, start = null, setzMarken = {}, varianten = [], variante = 0;
  var startName = '', startFest = false;

  function melde(t) { status.textContent = t; }
  function art() { return box.querySelector('[name="gp-art"]:checked').value; }
  function wuensche() { return Array.prototype.map.call(box.querySelectorAll('[data-gp-wunsch]:checked'), function (x) { return x.value; }); }
  function flach() { return box.querySelector('#gp-flach').checked; }
  function zahl(x, stellen) { return x.toFixed(stellen).replace('.', T.komma); }

  // Umrechnung WGS84 <-> LV95 nach den Näherungsformeln von swisstopo (auf etwa 1 Meter genau)
  function nachLV95(lat, lon) {
    var p = (lat * 3600 - 169028.66) / 10000, l = (lon * 3600 - 26782.5) / 10000;
    return [2600072.37 + 211455.93 * l - 10938.51 * l * p - 0.36 * l * p * p - 44.54 * l * l * l,
            1200147.07 + 308807.95 * p + 3745.25 * l * l + 76.63 * p * p - 194.56 * l * l * p + 119.79 * p * p * p];
  }
  function nachWGS(e, n) {
    var y = (e - 2600000) / 1e6, x = (n - 1200000) / 1e6;
    var l = 2.6779094 + 4.728982 * y + 0.791484 * y * x + 0.1306 * y * x * x - 0.0436 * y * y * y;
    var p = 16.9023892 + 3.238272 * x - 0.270978 * y * y - 0.002528 * x * x - 0.0447 * y * y * x - 0.0140 * x * x * x;
    return [p * 100 / 36, l * 100 / 36];
  }

  function json(url) { return fetch(url).then(function (a) { if (!a.ok) throw new Error(url); return a.json(); }); }

  function ladeKacheln(e1, n1, e2, n2) {
    var holen = [], aktiv = [];
    return (index ? Promise.resolve(index) : json(QUELLE + 'index.json').then(function (x) { index = x; index.menge = {}; x.da.forEach(function (k) { index.menge[k] = 1; }); return x; }))
      .then(function () {
        for (var a = Math.floor(e1 / KACHEL); a <= Math.floor(e2 / KACHEL); a++) {
          for (var b = Math.floor(n1 / KACHEL); b <= Math.floor(n2 / KACHEL); b++) {
            var k = a + '_' + b;
            if (index.menge[k]) { aktiv.push(k); if (!kacheln[k]) holen.push(k); }
          }
        }
        return Promise.all(holen.map(function (k) { return json(QUELLE + k + '.json').then(function (x) { kacheln[k] = x.k; }); }))
          .then(function () { return aktiv; });
      });
  }

  // Netz aus den geladenen Kacheln: Knoten sind die Endpunkte, Schlüssel E*1e7+N
  // Nur die Kacheln dieser Planung; eine Kante steht in jeder Kachel, die sie berührt, und zählt einmal (id)
  function netz(aktiv) {
    var knoten = new Map(), kanten = [], gesehen = new Set();
    function id(e, n) {
      var s = e * 1e7 + n, i = knoten.get(s);
      if (i === undefined) { i = knoten.size; knoten.set(s, i); kn.push(e, n); nb.push([]); }
      return i;
    }
    var kn = [], nb = [];
    aktiv.forEach(function (k) {
      kacheln[k].forEach(function (z) {
        if (gesehen.has(z[0])) return;
        gesehen.add(z[0]);
        var e = z[5], n = z[6], pkt = [e, n];
        for (var i = 7; i < z.length; i += 2) { e += z[i]; n += z[i + 1]; pkt.push(e, n); }
        var a = id(pkt[0], pkt[1]), b = id(pkt[pkt.length - 2], pkt[pkt.length - 1]);
        if (a === b) return;
        var j = kanten.length;
        kanten.push({ f: z[1], l: Math.max(1, z[2]), auf: z[3] / 10, ab: z[4] / 10, a: a, b: b, p: pkt });
        nb[a].push(j); nb[b].push(j);
      });
    });
    return { kn: kn, nb: nb, kanten: kanten };
  }

  function naechsterKnoten(N, e, n) {
    var best = -1, bd = Infinity;
    for (var i = 0; i < N.nb.length; i++) {
      if (!N.nb[i].length) continue;
      var de = N.kn[2 * i] - e, dn = N.kn[2 * i + 1] - n, d = de * de + dn * dn;
      if (d < bd) { bd = d; best = i; }
    }
    return { i: best, m: Math.sqrt(bd) };
  }

  // Kosten einer Kante: Länge mal Vorlieben, Höhenmeter bei «möglichst flach», Strafe für schon benutzte Kanten
  function kosten(k, vorwaerts, W, platt, benutzt) {
    var c = k.l;
    if (k.f & F.gross) c *= 3; else if (k.f & F.klein) c *= 1.35;
    W.forEach(function (w) { c *= (k.f & F[w]) ? 0.5 : 1.3; });
    if (platt) c += 14 * (vorwaerts ? k.auf : k.ab) + 6 * (vorwaerts ? k.ab : k.auf);
    if (benutzt && benutzt[k.j]) c *= 4;
    return c;
  }

  function weg(N, von, nach, W, platt, benutzt) {
    var n = N.nb.length, dist = new Float64Array(n).fill(Infinity), vor = new Int32Array(n).fill(-1), heap = [[0, von]];
    dist[von] = 0;
    var ziehen = function () {
      var top = heap[0], letzt = heap.pop();
      if (heap.length) { heap[0] = letzt; var i = 0; for (;;) { var l = 2 * i + 1, r = l + 1, m = i; if (l < heap.length && heap[l][0] < heap[m][0]) m = l; if (r < heap.length && heap[r][0] < heap[m][0]) m = r; if (m === i) break; var t = heap[m]; heap[m] = heap[i]; heap[i] = t; i = m; } }
      return top;
    };
    var legen = function (x) { heap.push(x); var i = heap.length - 1; while (i) { var p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; var t = heap[p]; heap[p] = heap[i]; heap[i] = t; i = p; } };
    while (heap.length) {
      var top = ziehen(), d = top[0], u = top[1];
      if (d > dist[u]) continue;
      if (u === nach) break;
      var liste = N.nb[u];
      for (var i = 0; i < liste.length; i++) {
        var k = N.kanten[liste[i]]; k.j = liste[i];
        var vorwaerts = k.a === u, v = vorwaerts ? k.b : k.a, nd = d + kosten(k, vorwaerts, W, platt, benutzt);
        if (nd < dist[v]) { dist[v] = nd; vor[v] = liste[i]; legen([nd, v]); }
      }
    }
    if (!isFinite(dist[nach])) return null;
    var teile = [], u2 = nach;
    while (u2 !== von) { var j = vor[u2], k2 = N.kanten[j]; teile.push(j); u2 = k2.a === u2 ? k2.b : k2.a; }
    return teile.reverse();
  }

  function auswerten(N, start, kantenIds) {
    var r = { l: 0, auf: 0, ab: 0, wald: 0, wasser: 0, park: 0, gross: 0, pkt: [] }, u = start;
    kantenIds.forEach(function (j) {
      var k = N.kanten[j], vorwaerts = k.a === u, p = k.p.slice();
      if (!vorwaerts) { var q = []; for (var i = p.length - 2; i >= 0; i -= 2) q.push(p[i], p[i + 1]); p = q; }
      r.l += k.l; r.auf += vorwaerts ? k.auf : k.ab; r.ab += vorwaerts ? k.ab : k.auf;
      if (k.f & F.wald) r.wald += k.l; if (k.f & F.wasser) r.wasser += k.l; if (k.f & F.park) r.park += k.l; if (k.f & F.gross) r.gross += k.l;
      for (var m = r.pkt.length ? 2 : 0; m < p.length; m += 2) r.pkt.push(p[m], p[m + 1]);
      u = vorwaerts ? k.b : k.a;
    });
    return r;
  }

  // Wegpunkt eines Rundgangs: in der Nähe des Zielpunkts, mit Wunsch lieber an einem Weg mit Wald, Park oder Wasser,
  // nie an einer grossen Strasse
  function wegpunkt(N, e, n, rad, W) {
    var best = -1, bn = Infinity, r2 = rad * rad;
    for (var i = 0; i < N.nb.length; i++) {
      var liste = N.nb[i];
      if (!liste.length) continue;
      var de = N.kn[2 * i] - e, dn = N.kn[2 * i + 1] - n, d2 = de * de + dn * dn;
      if (d2 > r2) continue;
      var f = 0, gross = true;
      for (var j = 0; j < liste.length; j++) { var k = N.kanten[liste[j]]; f |= k.f; if (!(k.f & F.gross)) gross = false; }
      if (gross) continue;
      var note = Math.sqrt(d2);
      W.forEach(function (w) { if (!(f & F[w])) note += rad; });
      if (note < bn) { bn = note; best = i; }
    }
    return best >= 0 ? best : naechsterKnoten(N, e, n).i;
  }

  function rundgaenge(N, s, D, W, platt) {
    var aus = [], r = D / 3.6, e0 = N.kn[2 * s], n0 = N.kn[2 * s + 1];
    for (var w = 0; w < 8; w++) {
      var a = w * Math.PI / 4, b = a + Math.PI / 3;
      var p1 = wegpunkt(N, e0 + r * Math.cos(a), n0 + r * Math.sin(a), r * 0.35, W), p2 = wegpunkt(N, e0 + r * Math.cos(b), n0 + r * Math.sin(b), r * 0.35, W);
      if (p1 < 0 || p2 < 0 || p1 === s || p2 === s || p1 === p2) continue;
      var benutzt = {}, alle = [], ok = true;
      [[s, p1], [p1, p2], [p2, s]].forEach(function (paar) {
        if (!ok) return;
        var t = weg(N, paar[0], paar[1], W, platt, benutzt);
        if (!t) { ok = false; return; }
        t.forEach(function (j) { benutzt[j] = 1; });
        alle = alle.concat(t);
      });
      if (!ok) continue;
      var x = auswerten(N, s, alle), gut = 0;
      W.forEach(function (w2) { gut += x[w2] / x.l; });
      x.note = Math.abs(x.l - D) / D * 2 + (platt ? (x.auf / x.l) * 20 : 0) - gut * 1.2 + x.gross / x.l * 2;
      aus.push(x);
    }
    return aus.sort(function (p, q) { return p.note - q.note; });
  }

  function zeichne(r) {
    var L = window.L, karte = wurzel._karte;
    if (linie) karte.removeLayer(linie);
    marken.forEach(function (m) { karte.removeLayer(m); }); marken = [];
    Object.keys(setzMarken).forEach(function (k) { karte.removeLayer(setzMarken[k]); }); setzMarken = {};
    // Nach der Route beginnt die nächste wieder am Kreuz, ausser der Start kommt von einer Adresse oder ist gemerkt
    ziel = null; zielKnopf.setAttribute('aria-pressed', 'false');
    if (!startFest) { start = null; startKnopf.setAttribute('aria-pressed', 'false'); merkKnopf.hidden = true; }
    var ll = [];
    for (var i = 0; i < r.pkt.length; i += 2) ll.push(nachWGS(r.pkt[i], r.pkt[i + 1]));
    linie = L.polyline(ll, { color: getComputedStyle(document.documentElement).getPropertyValue('--k-ort').trim() || '#2D5476', weight: 5, opacity: 0.9 }).addTo(karte);
    marken.push(L.circleMarker(ll[0], { radius: 8, color: '#fff', weight: 2, fillColor: '#2B6537', fillOpacity: 1 }).addTo(karte));
    if (art() === 'ziel') marken.push(L.circleMarker(ll[ll.length - 1], { radius: 8, color: '#fff', weight: 2, fillColor: '#A3381C', fillOpacity: 1 }).addTo(karte));
    karte.fitBounds(linie.getBounds().pad(0.15));
    ergebnis.textContent = '';
    var km = r.l / 1000, min = Math.round(km / 4 * 60 + r.auf / 10);
    var kopf = document.createElement('p'); kopf.className = 'gp-summe';
    kopf.textContent = T.summe.replace('{km}', zahl(km, 1)).replace('{auf}', Math.round(r.auf)).replace('{min}', min);
    ergebnis.appendChild(kopf);
    var anteile = [];
    ['wald', 'wasser', 'park'].forEach(function (w) { var a = Math.round(r[w] / r.l * 100); if (a >= 5) anteile.push(T.anteil[w].replace('{p}', a)); });
    if (anteile.length) { var p = document.createElement('p'); p.textContent = anteile.join(', ') + '.'; ergebnis.appendChild(p); }
    if (r.gross / r.l > 0.1) { var g = document.createElement('p'); g.className = 'gp-achtung'; g.textContent = T.strasse; ergebnis.appendChild(g); }
    var h = document.createElement('p'); h.className = 'gp-hinweis'; h.textContent = T.hinweis; ergebnis.appendChild(h);
    ergebnis.hidden = false;
    andereKnopf.hidden = art() !== 'rund' || varianten.length < 2;
    box.setAttribute('data-gp-km', String(Math.round(r.l)));
  }

  function planen() {
    var karte = wurzel._karte;
    if (!karte) { melde(T.erst_karte); return; }
    var m = start || karte.getCenter(), s = nachLV95(m.lat, m.lng), W = wuensche(), platt = flach(), D = Number(distanz.value) * 1000;
    var z = null;
    if (art() === 'ziel') {
      if (!ziel) { melde(T.ziel_fehlt); return; }
      z = nachLV95(ziel.lat, ziel.lng);
    }
    var rand = 800 + (z ? 0 : D / 3.6);
    var e1 = Math.min(s[0], z ? z[0] : s[0]) - rand, e2 = Math.max(s[0], z ? z[0] : s[0]) + rand;
    var n1 = Math.min(s[1], z ? z[1] : s[1]) - rand, n2 = Math.max(s[1], z ? z[1] : s[1]) + rand;
    if ((e2 - e1) * (n2 - n1) > 900e6) { melde(T.zu_weit); return; }
    melde(T.rechnet);
    // Während der Planung keine Eingaben: sonst passten Start, Ziel und Art nicht mehr zur Rechnung
    var gesperrt = Array.prototype.filter.call(box.querySelectorAll('input, button'), function (x) { return !x.disabled; });
    gesperrt.forEach(function (x) { x.disabled = true; });
    ladeKacheln(e1, n1, e2, n2).then(function (aktiv) {
      var N = netz(aktiv), a = naechsterKnoten(N, s[0], s[1]);
      if (a.i < 0 || a.m > 400) throw new Error('kein-netz');
      if (z) {
        var b = naechsterKnoten(N, z[0], z[1]);
        if (b.i < 0 || b.m > 400) throw new Error('kein-netz');
        if (a.i === b.i) throw new Error('keine-route');
        var t = weg(N, a.i, b.i, W, platt, null);
        if (!t || !t.length) throw new Error('keine-route');
        varianten = [auswerten(N, a.i, t)];
      } else {
        varianten = rundgaenge(N, a.i, D, W, platt);
        if (!varianten.length) throw new Error('keine-route');
      }
      variante = 0;
      zeichne(varianten[0]);
      melde(T.fertig);
    }).catch(function (f) {
      melde(f && f.message === 'kein-netz' ? T.kein_netz : f && f.message === 'keine-route' ? T.keine_route : T.fehler);
    }).then(function () { gesperrt.forEach(function (x) { x.disabled = false; }); });
  }

  function zeigeArt() {
    var r = art() === 'rund';
    box.querySelector('[data-gp-rund]').hidden = !r;
    zielZeile.hidden = r;
  }

  distanz.addEventListener('input', function () { distanzWert.textContent = String(distanz.value).replace('.', T.komma) + ' km'; });
  Array.prototype.forEach.call(box.querySelectorAll('[name="gp-art"]'), function (x) { x.addEventListener('change', zeigeArt); });
  // Start und Ziel: das Kreuz in der Kartenmitte. Ohne gesetzten Start beginnt die Route am Kreuz.
  // Ein zweiter Druck hebt Start oder Ziel wieder auf
  function setze(welcher, knopf, farbe, text) {
    var karte = wurzel._karte, L = window.L, wo = karte.getCenter();
    if (setzMarken[welcher]) { karte.removeLayer(setzMarken[welcher]); delete setzMarken[welcher]; }
    if (welcher === 'start') { startFest = false; startName = ''; merkKnopf.hidden = true; }
    if (knopf.getAttribute('aria-pressed') === 'true') { knopf.setAttribute('aria-pressed', 'false'); melde(''); return null; }
    if (welcher === 'start') merkKnopf.hidden = false;
    setzMarken[welcher] = L.circleMarker(wo, { radius: 8, color: '#fff', weight: 2, fillColor: farbe, fillOpacity: 1, interactive: false }).addTo(karte);
    knopf.setAttribute('aria-pressed', 'true');
    melde(text);
    return wo;
  }
  startKnopf.addEventListener('click', function () { start = setze('start', startKnopf, '#2B6537', T.start_ok); });
  zielKnopf.addEventListener('click', function () { ziel = setze('ziel', zielKnopf, '#A3381C', T.ziel_ok); });
  planKnopf.addEventListener('click', planen);

  // Start an einer Adresse oder an einem gemerkten Punkt: bleibt gesetzt, bis «Start hier setzen» ihn aufhebt
  function setzeStart(lat, lng, name) {
    var karte = wurzel._karte, L = window.L, wo = L.latLng(lat, lng);
    if (!karte) { melde(T.erst_karte); return; }
    if (setzMarken.start) karte.removeLayer(setzMarken.start);
    setzMarken.start = L.circleMarker(wo, { radius: 8, color: '#fff', weight: 2, fillColor: '#2B6537', fillOpacity: 1, interactive: false }).addTo(karte);
    start = wo; startName = name; startFest = true;
    startKnopf.setAttribute('aria-pressed', 'true');
    merkKnopf.hidden = false;
    karte.setView(wo, Math.max(karte.getZoom(), 16));
    melde(T.start_von.replace('{name}', name));
  }
  function knopfZeile(text, aktion) {
    var li = document.createElement('li'), k = document.createElement('button');
    k.type = 'button'; k.className = 'dest'; k.textContent = text;
    k.addEventListener('click', aktion);
    li.appendChild(k);
    return li;
  }
  adrForm.addEventListener('submit', function (ereignis) {
    ereignis.preventDefault();
    var text = adresse.value.trim();
    adrListe.textContent = '';
    if (text.length < 4) { melde(T.adresse_kurz); return; }
    melde(T.adresse_sucht);
    fetch(SUCHE + '?type=locations&origins=address&sr=4326&limit=5&searchText=' + encodeURIComponent(text))
      .then(function (a) { if (!a.ok) throw new Error('suche'); return a.json(); })
      .then(function (d) {
        var treffer = (d.results || []).filter(function (r) { return r.attrs && isFinite(r.attrs.lat) && isFinite(r.attrs.lon) && r.attrs.label; });
        if (!treffer.length) { melde(T.adresse_keine); return; }
        treffer.forEach(function (r) {
          var name = String(r.attrs.label)  // nur als Text, nie als HTML
            .replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
          adrListe.appendChild(knopfZeile(name, function () { adrListe.textContent = ''; setzeStart(r.attrs.lat, r.attrs.lon, name); }));
        });
        melde(T.adresse_waehlen);
      })
      .catch(function () { melde(T.adresse_fehler); });
  });

  // Gemerkte Startpunkte: nur im Browser, je Eintrag Name, Breite und Länge
  function favLesen() {
    try {
      var x = JSON.parse(window.localStorage.getItem(FAV) || '[]');
      return Array.isArray(x) ? x.filter(function (f) { return f && typeof f.n === 'string' && isFinite(f.a) && isFinite(f.o); }) : [];
    } catch (f) { return []; }
  }
  function favSchreiben(liste) {
    try { window.localStorage.setItem(FAV, JSON.stringify(liste.slice(0, FAV_MAX))); return true; } catch (f) { return false; }
  }
  function favZeigen() {
    var liste = favLesen();
    favListe.textContent = '';
    liste.forEach(function (f) {
      var li = knopfZeile(f.n, function () { setzeStart(f.a, f.o, f.n); });
      var weg = document.createElement('button');
      weg.type = 'button'; weg.className = 'dest gp-weg'; weg.textContent = '×';
      weg.setAttribute('aria-label', T.entfernen.replace('{name}', f.n));
      weg.addEventListener('click', function () {
        favSchreiben(favLesen().filter(function (x) { return !(x.a === f.a && x.o === f.o); }));
        favZeigen();
        melde(T.entfernt.replace('{name}', f.n));
      });
      li.appendChild(weg);
      favListe.appendChild(li);
    });
    favBox.hidden = !liste.length;
  }
  merkKnopf.addEventListener('click', function () {
    if (!start) return;
    var a = Math.round(start.lat * 1e5) / 1e5, o = Math.round(start.lng * 1e5) / 1e5;
    var name = startName || T.punkt.replace('{lat}', a.toFixed(4)).replace('{lng}', o.toFixed(4));
    var liste = favLesen().filter(function (x) { return !(x.a === a && x.o === o); });
    liste.unshift({ n: name, a: a, o: o });
    if (!favSchreiben(liste)) { melde(T.nicht_gemerkt); return; }
    favZeigen();
    melde(T.gemerkt);
  });
  favZeigen();
  andereKnopf.addEventListener('click', function () { if (varianten.length) { variante = (variante + 1) % varianten.length; zeichne(varianten[variante]); } });
  // Erst mit geladener Karte: assets/gassikarte.js meldet «gk-bereit»
  document.addEventListener('gk-bereit', function () { box.hidden = false; zeigeArt(); });
})();
