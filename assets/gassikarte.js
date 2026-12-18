/* Gassi-Karte der Schweiz (/karte/). Bis zum Klick auf «Karte laden» ruft die Seite nichts ab. Dann kommen das
   Kartenprogramm (Leaflet, /assets/karte/), die Kartenbilder und amtlichen Ebenen von wmts.geo.admin.ch, das
   Ortsverzeichnis (/assets/orte.json, /assets/orte-koord.json) und die Regeln dieser Sprache (daten.json).
   Was am Kreuz in der Kartenmitte gilt, rechnet das Skript im Browser: nächster Ort, seine Gemeinde und sein Kanton.
   Der Standort bleibt im Browser, die Seite sendet und speichert ihn nicht. Das Skript kennt keine Sprache. */
(function () {
  'use strict';
  var wurzel = document.querySelector('[data-gk]');
  if (!wurzel) return;
  var T = JSON.parse(wurzel.getAttribute('data-texte'));
  var K = JSON.parse(wurzel.getAttribute('data-konfig'));
  var LANG = wurzel.getAttribute('data-sprache');
  var feld = wurzel.querySelector('[data-karte-feld]');
  var start = wurzel.querySelector('[data-karte-start]');
  var knopf = wurzel.querySelector('[data-gk-laden]');
  var knopfOrt = wurzel.querySelector('[data-gk-laden-ort]');
  var status = wurzel.querySelector('[data-karte-status]');
  var panel = wurzel.querySelector('[data-gk-panel]');
  var kreuz = wurzel.querySelector('.gk-kreuz');
  var ortKnopf = wurzel.querySelector('[data-gk-ort]');
  var sucheBox = wurzel.querySelector('[data-gk-suche]');
  var eingabe = wurzel.querySelector('#gk-ort');
  var trefferListe = wurzel.querySelector('#gk-treffer');
  var ebenenBox = wurzel.querySelector('[data-gk-ebenen]');
  var ansage = wurzel.querySelector('[data-gk-ansage]');
  var grundBox = wurzel.querySelector('[data-gk-gruende]');
  var ruhig = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SCHWEIZ = [[45.75, 5.9], [47.86, 10.55]];
  var karte = null, ladung = null, D = null, O = null, C = null, G = null, ebenen = {};
  var wache = null, ortPunkt = null, ortKreis = null, ort = null, ortGezeigt = false, letzter = '';
  var zonen = [], zonenLaedt = {};  // Hundezonen als Flächen (K.zonen, heute nur die Stadt Zürich)

  function melde(text) { status.textContent = text; }
  function stand(s) { wurzel.setAttribute('data-stand', s); }
  function farbe(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
  function el(tag, klasse, text) {
    var x = document.createElement(tag);
    if (klasse) x.className = klasse;
    if (text != null) x.textContent = text;
    return x;
  }
  function link(href, text) { var a = el('a', 'text-link', text); a.href = href; return a; }
  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }

  function hole(tag, attribute) {
    return new Promise(function (ok, nein) {
      var x = document.createElement(tag);
      Object.keys(attribute).forEach(function (k) { x.setAttribute(k, attribute[k]); });
      x.onload = function () { x.onload = x.onerror = null; ok(); };
      x.onerror = function () { x.onload = x.onerror = null; x.remove(); nein(new Error(attribute.src || attribute.href)); };
      document.head.appendChild(x);
    });
  }
  function json(url) { return fetch(url).then(function (a) { if (!a.ok) throw new Error(url); return a.json(); }); }

  // Ortsverzeichnis: o = [Ortsname oder 0, PLZ, Gemeinde-Nr.], g = [Gemeindename, Kanton-Nr., {Sprache: Adresse} oder 0]
  function ortName(i) { var o = O.o[i]; return o[0] || O.g[o[2]][0]; }
  function kantonVon(i) { return O.k[O.g[O.o[i][2]][1]][0]; }
  // Ortsname mit Kanton in Klammern, ausser der Name endet schon auf das Kürzel («Bürglen OW», nicht «Bürglen OW (OW)»)
  function mitKanton(name, kt) { var K = kt.toUpperCase(); return / [A-Z]{2}$/.test(name) && name.slice(-2) === K ? name : name + ' (' + K + ')'; }

  function naechster(lat, lon) {
    var best = -1, bd = Infinity, kos = Math.cos(lat * Math.PI / 180);
    for (var i = 0, n = O.o.length; i < n; i++) {
      var dy = (C.c[2 * i] / 1e4 - lat) * 111.2, dx = (C.c[2 * i + 1] / 1e4 - lon) * 111.2 * kos, d = dy * dy + dx * dx;
      if (d < bd) { bd = d; best = i; }
    }
    return { i: best, km: Math.sqrt(bd) };
  }

  function km(x) {
    var s = x < 10 ? Math.max(x, 0.1).toFixed(1) : String(Math.round(x));
    return s.replace('.', T.km);
  }

  // Landesgrenze (wegnetz/grenze.json, LV95): liegt der Punkt in der Schweiz? Ohne Datei gilt nur die Grenze von 15 km.
  function nachLV95(lat, lon) {
    var p = (lat * 3600 - 169028.66) / 10000, l = (lon * 3600 - 26782.5) / 10000;
    return [2600072.37 + 211455.93 * l - 10938.51 * l * p - 0.36 * l * p * p - 44.54 * l * l * l,
            1200147.07 + 308807.95 * p + 3745.25 * l * l + 76.63 * p * p - 194.56 * l * l * p + 119.79 * p * p * p];
  }
  function ringe(f) {
    return f.map(function (r) { var e = r[0], n = r[1], aus = [e, n]; for (var i = 2; i < r.length; i += 2) { e += r[i]; n += r[i + 1]; aus.push(e, n); } return aus; });
  }
  function imRing(r, x, y) {
    var drin = false;
    for (var i = 0, j = r.length - 2; i < r.length; j = i, i += 2) {
      var xi = r[i], yi = r[i + 1], xj = r[j], yj = r[j + 1];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) drin = !drin;
    }
    return drin;
  }
  function inDerSchweiz(lat, lon) {
    if (!G) return true;
    var p = nachLV95(lat, lon);
    return G.some(function (f) { return imRing(f[0], p[0], p[1]) && !f.slice(1).some(function (loch) { return imRing(loch, p[0], p[1]); }); });
  }

  function md(s, y) { var p = s.split('-'); return new Date(y, +p[0] - 1, +p[1]); }

  // Leine im Wald heute, wie assets/heute.js auf der Kantonsseite
  function waldHeute(w) {
    if (!w.v) return null;
    var jetzt = new Date(), t = new Date(jetzt.getFullYear(), jetzt.getMonth(), jetzt.getDate()), y = t.getFullYear();
    var von = md(w.v, y), bis = md(w.b, y), tag = 864e5;
    var anz = function (n, form) { return n === 1 ? form[0] : form[1].replace('{n}', n); };
    if (t >= von && t <= bis) {
      var rest = Math.round((bis - t) / tag);
      return { an: true, gross: w.ig, text: w.it + (rest === 0 ? w.letzter : w.noch.replace('{n}', anz(rest, w.tage))) };
    }
    var naechste = t < von ? von : md(w.v, y + 1);
    return { an: false, gross: w.ag, text: w.at.replace('{j}', naechste.getFullYear()).replace('{n}', anz(Math.round((naechste - t) / tag), w.tagen)) };
  }

  function liste(titel, punkte) {
    if (!punkte || !punkte.length) return null;
    var d = el('details', 'gk-mehr'), s = el('summary', null, titel + ' (' + punkte.length + ')'), ul = el('ul');
    d.appendChild(s);
    punkte.forEach(function (p) { ul.appendChild(el('li', null, p)); });
    d.appendChild(ul);
    return d;
  }

  // Hundezonen: Ringe wie in assets/karte.js (Länge und Breite mal 100 000, danach Differenzen)
  function ring(flach) {
    var x = flach[0], y = flach[1], aus = [[y / 1e5, x / 1e5]];
    for (var i = 2; i < flach.length; i += 2) { x += flach[i]; y += flach[i + 1]; aus.push([y / 1e5, x / 1e5]); }
    return aus;
  }
  function imRingLL(r, lat, lng) {
    var drin = false;
    for (var i = 0, j = r.length - 1; i < r.length; j = i++) {
      if ((r[i][0] > lat) !== (r[j][0] > lat) && lng < (r[j][1] - r[i][1]) * (lat - r[i][0]) / (r[j][0] - r[i][0]) + r[i][1]) drin = !drin;
    }
    return drin;
  }
  // Überlappen sich Flächen, gilt die strengste: Hundeverbot vor Leinenpflicht vor Freilauf.
  // Die Stadt führt das Verbot in ihrer Liste zuletzt, darum nie einfach den ersten Treffer nehmen.
  function strenge(z) { return z.art === 'verbot' ? 2 : z.art === 'leine' ? 1 : 0; }
  function zoneAn(lat, lng) {
    if (!ebenen.zonen || !karte.hasLayer(ebenen.zonen)) return null;
    var beste = null;
    for (var i = 0; i < zonen.length; i++) {
      var z = zonen[i];
      if (!z.b.contains([lat, lng]) || (beste && strenge(z) <= strenge(beste))) continue;
      for (var t = 0; t < z.teile.length; t++) {
        var drin = false;
        z.teile[t].forEach(function (r) { if (imRingLL(r, lat, lng)) drin = !drin; });
        if (drin) { beste = z; break; }
      }
    }
    return beste;
  }
  function zonenLaden() {
    if (!K.zonen || !ebenen.zonen || !karte.hasLayer(ebenen.zonen) || karte.getZoom() < 11) return;
    var L = window.L, sicht = karte.getBounds();
    K.zonen.forEach(function (Z, nr) {
      if (zonenLaedt[nr] || !sicht.intersects(L.latLngBounds([Z.b[0], Z.b[1]], [Z.b[2], Z.b[3]]))) return;
      zonenLaedt[nr] = true;
      json(Z.u).then(function (d) {
        var leinwand = L.canvas({ padding: 0.3 });
        d.zonen.forEach(function (z) {
          var art = Z.a[String(z.z)];
          if (!art) return;
          var f = farbe('--k-' + art), teile = z.g.map(function (teil) { return teil.map(ring); });
          var form = L.polygon(teile, {
            renderer: leinwand, color: f, fillColor: f, interactive: false,
            weight: art === 'verbot' ? 1.5 : 2, fillOpacity: art === 'leine' ? 0.3 : 0.45,
            dashArray: (z.z === 8 || z.z === 9 || z.z === 12) ? '6 5' : null
          }).addTo(ebenen.zonen);
          zonen.push({ z: z, teile: teile, b: form.getBounds(), Z: Z, art: art });
        });
        wurzel.setAttribute('data-zonen', String(zonen.length));  // für den Test
        letzter = '';
        zeige();
      }).catch(function () { zonenLaedt[nr] = false; });
    });
  }

  function block(titel) {
    var b = el('div', 'gk-block');
    b.appendChild(el('h4', null, titel));
    return b;
  }

  function zeige() {
    if (!karte || !D) return;
    var mitte = karte.getCenter();
    var amOrt = ort && karte.distance(mitte, ort.ll) <= Math.max(60, Math.min(ort.genau, 400));
    var n = naechster(mitte.lat, mitte.lng);
    // Neu zeichnen, wenn Ort, Standort, Entfernung oder Tag wechseln
    var aussen = n.i < 0 || n.km > 15 || !inDerSchweiz(mitte.lat, mitte.lng);
    var zone = aussen ? null : zoneAn(mitte.lat, mitte.lng);
    var schluessel = n.i + '|' + amOrt + '|' + (aussen ? 'weit' : km(n.km)) + '|' + new Date().toDateString() + '|' + (zone ? zonen.indexOf(zone) : -1);
    if (schluessel === letzter) return;
    letzter = schluessel;
    panel.textContent = '';
    panel.hidden = false;
    var kopf = el('div', 'gk-kopf');
    kopf.appendChild(el('p', 'gk-wo', amOrt ? T.hier_ort : T.hier_mitte));
    panel.appendChild(kopf);
    if (aussen) { kopf.appendChild(el('p', null, T.ausland)); ansage.textContent = T.ausland; return; }
    var kt = kantonVon(n.i), k = D.k[kt], gem = O.g[O.o[n.i][2]];
    kopf.appendChild(el('h3', null, mitKanton(ortName(n.i), kt)));
    kopf.appendChild(el('p', 'gk-naechster', T.naechster.replace('{ort}', ortName(n.i)).replace('{km}', km(n.km))));
    ansage.textContent = mitKanton(ortName(n.i), kt);  // nur der Ort wird angesagt, nicht das ganze Panel
    if (zone) {  // Hundezone am Kreuz: die genaueste Angabe, darum zuerst
      var bz = block(T.zone_h);
      bz.appendChild(el('p', 'gk-gross', zone.z.n || T.ohne_name));
      bz.appendChild(el('p', null, T.zone[String(zone.z.z)]));
      var pz0 = el('p'); pz0.appendChild(link(zone.Z.k, zone.Z.t)); bz.appendChild(pz0);
      panel.appendChild(bz);
    }
    var seiten = gem[2] || {}, gpfad = seiten[LANG], g = gpfad && D.g[gpfad];
    // Gemeinde zuerst: Ihre Regeln gehen weiter als die des Kantons
    var bg = block(g ? g.h : gem[0]);
    if (g) {
      if (g.a) bg.appendChild(el('p', 'gk-achtung', g.a));
      var dl = el('dl', 'gk-zeilen');
      g.c.forEach(function (c) { dl.appendChild(el('dt', null, c[0])); dl.appendChild(el('dd', null, c[1])); });
      bg.appendChild(dl);
      var p1 = el('p'); p1.appendChild(link(gpfad, g.z)); bg.appendChild(p1);
      if (g.k) { var p2 = el('p'); p2.appendChild(link(g.k, g.kz)); bg.appendChild(p2); }
    } else {
      bg.appendChild(el('p', null, T.gemeinde_keine.replace('{gemeinde}', gem[0])));
      var anders = Object.keys(seiten)[0];
      if (anders) { var p3 = el('p'); p3.appendChild(link(seiten[anders], T.gemeinde_andere + ' (' + anders.toUpperCase() + ')')); bg.appendChild(p3); }
    }
    panel.appendChild(bg);
    if (k) {
      var bw = block(T.wald_h), h = waldHeute(k.w);
      if (h) {
        var gross = el('p', 'gk-gross ' + (h.an ? 'must' : 'free'), h.gross);
        bw.appendChild(gross);
        bw.appendChild(el('p', null, h.text));
      } else {
        bw.appendChild(el('p', 'gk-gross' + (k.w.t === 'must' ? ' must' : ''), k.w.w));
        bw.appendChild(el('p', null, k.w.k));
      }
      panel.appendChild(bw);
      var bk = block(k.n);
      [liste(D.lt, k.l), liste(D.vt, k.v)].forEach(function (x) { if (x) bk.appendChild(x); });
      if (k.x) {
        var dw = el('details', 'gk-mehr'); dw.appendChild(el('summary', null, T.wild_h)); dw.appendChild(el('p', null, k.x));
        var pw = el('p'); pw.appendChild(link(k.u + '#wild', T.wild_h)); dw.appendChild(pw);
        bk.appendChild(dw);
      }
      var pz = el('p'); pz.appendChild(link(k.u, k.z)); bk.appendChild(pz);
      panel.appendChild(bk);
    }
    if (D.b) { var bb = block(T.bund_h); bb.appendChild(el('p', null, D.b)); panel.appendChild(bb); }
  }

  function baue() {
    var L = window.L;
    var blatt = el('div', 'karte-blatt');
    blatt.setAttribute('role', 'region');
    blatt.setAttribute('aria-label', T.blatt);
    start.hidden = true;
    stand('bereit');
    feld.insertBefore(blatt, kreuz);
    karte = L.map(blatt, {
      attributionControl: false, fadeAnimation: false, zoomAnimation: !ruhig, markerZoomAnimation: !ruhig, inertia: !ruhig,
      minZoom: 8, maxZoom: 18, maxBounds: L.latLngBounds(SCHWEIZ).pad(0.15), zoomControl: false
    });
    L.control.zoom({ zoomInTitle: T.zoom_rein, zoomOutTitle: T.zoom_raus }).addTo(karte);
    // Kartenhintergrund: Luftbild (Vorgabe), grau oder farbig. Die Ebenen liegen immer darüber.
    var gruende = {}, grund = null;
    Object.keys(K.grund).forEach(function (name) {
      gruende[name] = L.layerGroup(K.grund[name].map(function (g) { return L.tileLayer(g.u, { minZoom: g.von, maxZoom: g.bis, opacity: g.o, zIndex: 0 }); }));
    });
    var waehleGrund = function (name) {
      if (grund) karte.removeLayer(grund);
      grund = gruende[name] || gruende[Object.keys(gruende)[0]];
      grund.addTo(karte);
      wurzel.setAttribute('data-grund', name);
    };
    Array.prototype.forEach.call(grundBox.querySelectorAll('[data-gk-grund]'), function (r) {
      r.addEventListener('change', function () { if (r.checked) waehleGrund(r.value); });
      if (r.checked) waehleGrund(r.value);
    });
    if (!grund) waehleGrund(Object.keys(gruende)[0]);
    K.ebenen.forEach(function (x) {
      ebenen[x.k] = L.layerGroup(x.u.map(function (u) { return L.tileLayer(u, { minZoom: 8, maxZoom: 18, opacity: x.o, zIndex: 2 }); }));
    });
    if (K.zonen) ebenen.zonen = L.layerGroup();
    L.control.attribution({ prefix: false }).addAttribution('© swisstopo, BAFU').addTo(karte);
    karte.fitBounds(SCHWEIZ);
    Array.prototype.forEach.call(ebenenBox.querySelectorAll('[data-gk-ebene]'), function (kasten) {
      var schalte = function () {
        var e = ebenen[kasten.getAttribute('data-gk-ebene')];
        if (kasten.checked) e.addTo(karte); else karte.removeLayer(e);
        if (kasten.getAttribute('data-gk-ebene') === 'zonen') { zonenLaden(); letzter = ''; zeige(); }
      };
      kasten.addEventListener('change', schalte);
      schalte();
    });
    karte.on('moveend', zeige);
    karte.on('moveend', zonenLaden);
    kreuz.hidden = false;
    ebenenBox.hidden = false;
    grundBox.hidden = false;
    sucheBox.hidden = false;
    ortKnopf.parentNode.hidden = false;
    wurzel._karte = karte;  // für den Test und die Fehlersuche
    melde(T.bereit);
    zeige();
    document.dispatchEvent(new CustomEvent('gk-bereit'));  // der Gassi-Planer (assets/gassiplan.js) zeigt sich
  }

  function lade() {
    if (ladung) return ladung;
    stand('laedt');
    melde(T.laedt);
    knopf.disabled = knopfOrt.disabled = true;
    ladung = Promise.all([
      window.L ? null : hole('link', { rel: 'stylesheet', href: '/assets/karte/leaflet.css' }),
      window.L ? null : hole('script', { src: '/assets/karte/leaflet.js' }),
      json('/assets/orte.json'), json('/assets/orte-koord.json'), json(wurzel.getAttribute('data-daten')),
      wurzel.getAttribute('data-grenze') ? json(wurzel.getAttribute('data-grenze')) : null
    ]).then(function (teile) {
      O = teile[2]; C = teile[3]; D = teile[4];
      if (teile[5]) G = teile[5].f.map(ringe);
      if (O.v !== C.v || !C.c || C.c.length !== O.o.length * 2) throw new Error('stand');
      baue();
    }).catch(function () {
      ladung = null;
      knopf.disabled = knopfOrt.disabled = false;
      start.hidden = false;
      stand('fehler');
      melde(T.fehler);
      throw new Error('karte');
    });
    return ladung;
  }

  function ortAus() {
    if (wache !== null) navigator.geolocation.clearWatch(wache);
    wache = null; ort = null; ortGezeigt = false; letzter = '';
    if (ortPunkt) { karte.removeLayer(ortPunkt); karte.removeLayer(ortKreis); ortPunkt = ortKreis = null; }
    ortKnopf.setAttribute('aria-pressed', 'false');
    ortKnopf.textContent = T.standort;
  }

  function ortAn() {
    if (!navigator.geolocation) { melde(T.standort_fehlt); return; }
    ortKnopf.setAttribute('aria-pressed', 'true');
    ortKnopf.textContent = T.standort_aus;
    melde(T.standort_sucht);
    wache = navigator.geolocation.watchPosition(function (p) {
      var L = window.L, wo = L.latLng(p.coords.latitude, p.coords.longitude);
      ort = { ll: wo, genau: p.coords.accuracy || 50 };
      if (!ortPunkt) {
        ortKreis = L.circle(wo, { radius: ort.genau, stroke: false, fillColor: farbe('--k-ort'), fillOpacity: 0.15, interactive: false }).addTo(karte);
        ortPunkt = L.circleMarker(wo, { radius: 7, color: '#fff', weight: 2, fillColor: farbe('--k-ort'), fillOpacity: 1, interactive: false }).addTo(karte);
      } else { ortKreis.setLatLng(wo).setRadius(ort.genau); ortPunkt.setLatLng(wo); }
      if (!ortGezeigt) {
        ortGezeigt = true;
        if (L.latLngBounds(SCHWEIZ).contains(wo)) { letzter = ''; karte.setView(wo, Math.max(karte.getZoom(), 15), { animate: !ruhig }); melde(T.standort_da); }
        else melde(T.standort_aussen);
      }
      zeige();  // auch ohne Bewegung der Karte: «An deinem Standort» oder nicht
    }, function () { ortAus(); melde(T.standort_fehlt); }, { enableHighAccuracy: true, maximumAge: 10000, timeout: 20000 });
  }

  // Ortssuche über dem Kartenfeld: Name oder Postleitzahl, höchstens 6 Treffer
  function suche() {
    trefferListe.textContent = '';
    var q = norm(eingabe.value);
    if (q.length < 2 || !O) return;
    var gesehen = {}, aus = [];
    for (var i = 0; i < O.o.length && aus.length < 60; i++) {
      var name = ortName(i), plz = String(O.o[i][1]);
      var passt = /^\d+$/.test(q) ? plz.indexOf(q) === 0 : norm(name).indexOf(q) === 0;
      var key = name + '|' + O.o[i][2];
      if (passt && !gesehen[key]) { gesehen[key] = 1; aus.push(i); }
    }
    // Genauer Name zuerst («Bern» vor «Bernex»), dann kürzere Namen, sonst Reihenfolge der Postleitzahl
    aus = aus.map(function (i, rang) { var n = norm(ortName(i)); return [n === q ? 0 : 1, n.length, rang, i]; })
      .sort(function (x, y) { return x[0] - y[0] || x[1] - y[1] || x[2] - y[2]; })
      .slice(0, 6).map(function (x) { return x[3]; });
    if (!aus.length) { trefferListe.appendChild(el('li', 'gk-leer', T.treffer_keine)); ansage.textContent = T.treffer_keine; return; }
    ansage.textContent = T.treffer.replace('{n}', aus.length);
    aus.forEach(function (i) {
      var li = el('li'), b = el('button', 'gk-treffer-k');
      b.type = 'button';
      b.appendChild(el('span', 'gk-t-name', ortName(i)));
      b.appendChild(el('span', 'gk-t-zu', O.o[i][1] + ' · ' + kantonVon(i).toUpperCase()));
      b.addEventListener('click', function () {
        trefferListe.textContent = '';
        eingabe.value = ortName(i);
        eingabe.focus({ preventScroll: true });
        if (wache !== null && !ortGezeigt) { ortGezeigt = true; melde(T.bereit); }  // die Wahl geht dem Standort vor
        karte.setView([C.c[2 * i] / 1e4, C.c[2 * i + 1] / 1e4], 14, { animate: !ruhig });
        feld.scrollIntoView({ block: 'nearest', behavior: ruhig ? 'auto' : 'smooth' });
      });
      li.appendChild(b);
      trefferListe.appendChild(li);
    });
  }

  knopf.hidden = false;
  knopfOrt.hidden = !navigator.geolocation;
  knopf.addEventListener('click', function () { lade().catch(function () {}); });
  knopfOrt.addEventListener('click', function () { lade().then(function () { if (wache === null) ortAn(); }).catch(function () {}); });
  ortKnopf.addEventListener('click', function () { if (wache === null) ortAn(); else { ortAus(); melde(T.bereit); zeige(); } });
  eingabe.addEventListener('input', suche);
  eingabe.addEventListener('keydown', function (ev) {
    if (ev.key === 'Enter') { var b = trefferListe.querySelector('button'); if (b) { ev.preventDefault(); b.click(); } }
  });
})();
