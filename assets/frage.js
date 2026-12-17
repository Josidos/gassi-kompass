/* Gassi-Kompass: Frage stellen (/frage/). Entwurf Chatbot, Stufe 1.
   Es antwortet kein Sprachmodell. Das Skript sucht in der Frage einen Ort (Gemeinde, Ortschaft, Postleitzahl,
   Kanton, aus /assets/orte.json) und ein Thema (Wörter aus /assets/frage-<Sprache>.json) und zeigt die passenden
   Karten der Seiten Wort für Wort, mit Link auf die Seite und die amtliche Quelle. Findet es nichts, sagt es das.
   Beide Dateien erzeugt build.py, sie laden beim ersten Antippen. Nichts wird gesendet oder gespeichert.
   Spracheingabe nur nach Klick und Hinweis: Die Spracherkennung des Browsers schickt die Aufnahme meist an den
   Hersteller (Chrome: Google). Alle Texte kommen als data-Attribute, das Skript kennt keine Sprache. */
(function () {
  var box = document.querySelector("[data-frage]");
  if (!box || !window.fetch) return;
  var form = box.querySelector("[data-frage-form]"), feld = document.getElementById("frage-feld");
  var status = document.getElementById("frage-status"), verlauf = box.querySelector("[data-frage-verlauf]");
  var LANG = box.getAttribute("data-lang") || "de", T = {};
  try { T = JSON.parse(box.getAttribute("data-texte") || "{}"); } catch (e) { /* leer */ }
  function t(name, werte) {
    var s = T[name] || "";
    for (var k in werte || {}) s = s.split("{" + k + "}").join(werte[k]);
    return s;
  }
  box.hidden = false;

  function norm(s) {
    return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
      .replace(/ß/g, "ss").replace(/[^a-z0-9]+/g, " ").trim();
  }
  /* Gleiches Wort mit anderer Endung, wie in assets/suche.js */
  function nah(w, m) {
    if (w === m) return true;
    if (m.length < 4) return false;
    var p = 0;
    while (p < w.length && p < m.length && w.charAt(p) === m.charAt(p)) p++;
    return p >= 4 && w.length + m.length - 2 * p <= 2;
  }

  /* ---------------------------------------------------------------- Daten */
  var orte = null, daten = null, laden = null, ortMap = null, codes = [];
  function lade() {
    if (laden) return laden;
    status.textContent = T.lade || "";
    laden = Promise.all([
      fetch("/assets/orte.json").then(function (r) { if (!r.ok) throw r.status; return r.json(); }),
      fetch("/assets/frage-" + LANG + ".json").then(function (r) { if (!r.ok) throw r.status; return r.json(); })
    ]).then(function (x) {
      orte = x[0]; daten = x[1];
      bereite();
      if (status.textContent === T.lade) status.textContent = "";
    }, function () {
      laden = null;
      status.textContent = T.fehler || "";
      throw new Error("laden");
    });
    return laden;
  }
  function dazu(name, ref) {
    var s = norm(name);
    if (!s) return;
    (ortMap[s] = ortMap[s] || []).push(ref);
  }
  /* ortMap: normierter Name oder Postleitzahl → [{g: Nr.} oder {k: Nr.}] */
  function bereite() {
    ortMap = {};
    codes = orte.k.map(function (k) { return k[0]; });
    orte.k.forEach(function (k, i) {
      for (var l in k[2]) dazu(k[2][l], { k: i });
    });
    var nachName = {};
    orte.g.forEach(function (g, i) {
      nachName[g[0]] = i;
      dazu(g[0], { g: i });
      var ohne = g[0].replace(/\s*\([A-Z]{2}\)$/, "");  /* «Corcelles (BE)» auch als «Corcelles» */
      if (ohne !== g[0]) dazu(ohne, { g: i });
      if (g[0].indexOf("/") > 0) g[0].split("/").forEach(function (teil) { dazu(teil, { g: i }); });
    });
    orte.o.forEach(function (o) {
      if (o[0]) dazu(o[0], { g: o[2], ort: o[0] });
      dazu(String(o[1]), { g: o[2] });
    });
    Object.keys(orte.a || {}).forEach(function (n) {
      var i = nachName[orte.a[n]];
      if (i !== undefined) dazu(n, { g: i });
    });
    for (var s in ortMap) {  /* jede Gemeinde nur einmal je Name */
      var seen = {};
      ortMap[s] = ortMap[s].filter(function (r) {
        var key = r.k !== undefined ? "k" + r.k : "g" + r.g;
        if (seen[key]) return false;
        seen[key] = 1;
        return true;
      });
    }
  }
  function seiteVon(gi) {  /* Adresse der Gemeindeseite in dieser Sprache mit Daten, sonst "" */
    var s = orte.g[gi][2];
    return s && s[LANG] && daten.g[s[LANG]] ? s[LANG] : "";
  }

  /* ---------------------------------------------------------------- Verstehen */
  function themaVon(wort) {
    var aus = [];
    daten.o.forEach(function (tid) {
      var liste = daten.w[tid] || [];
      for (var i = 0; i < liste.length; i++) {
        var w = liste[i];
        if (w.charAt(w.length - 1) === "*" ? wort.indexOf(w.slice(0, -1)) === 0 : nah(wort, w)) { aus.push(tid); break; }
      }
    });
    return aus;
  }
  function liesFrage(roh) {
    var woerter = norm(roh).split(" ").filter(Boolean);
    var stop = {}, vor = {}, vork = {}, art = {};
    (daten.artikel || []).forEach(function (w) { art[w] = 1; });
    daten.stop.forEach(function (w) { stop[w] = 1; });
    daten.vor.forEach(function (w) { vor[w] = 1; });
    daten.vork.forEach(function (w) { vork[w] = 1; });
    /* Kürzel eines Kantons zählt nur in Grossbuchstaben («ZH»), sonst wäre «so» oder «ge» ein Kanton */
    var kuerzel = -1, alles = roh === roh.toUpperCase();  /* ganz in Grossbuchstaben: «SO TEUER» ist kein Kürzel */
    if (!alles) (roh.match(/\b[A-Z]{2}\b/g) || []).forEach(function (c) {
      var i = codes.indexOf(c.toLowerCase());
      if (i >= 0) kuerzel = i;
    });
    var bester = null;
    for (var n = Math.min(4, woerter.length); n >= 1; n--) {
      for (var i = 0; i + n <= woerter.length; i++) {
        var phrase = woerter.slice(i, i + n).join(" "), refs = ortMap[phrase];
        if (!refs) continue;
        var davor = i > 0 ? woerter[i - 1] : "", nachVor = !!vor[davor], nachKt = !!vork[davor];
        if (n === 1 && !nachVor && !nachKt && (stop[phrase] || phrase.length < 3 || themaVon(phrase).length)) continue;
        /* Nach einem Artikel («im Zug», «am See») ist ein einzelnes Wort kein Ort, ausser ein Kanton, der nicht auch
           Gemeinde heisst («im Aargau», nicht «im Zug») */
        if (n === 1 && art[davor]) refs = refs.some(function (r) { return r.g !== undefined; }) ? [] :
          refs.filter(function (r) { return r.k !== undefined; });
        if (!refs.length) continue;
        var mitSeite = refs.some(function (r) { return r.g !== undefined && seiteVon(r.g); });
        /* Eine Zahl («2025») ist nur ein Ort, wenn kein Name passt */
        var punkte = n * 10 + (mitSeite ? 3 : 0) + (nachVor || nachKt ? 2 : 0) - (/^[0-9]+$/.test(phrase) ? 9 : 0);
        if (!bester || punkte > bester.punkte) bester = { punkte: punkte, i: i, n: n, refs: refs, kt: nachKt, name: phrase };
      }
    }
    var rest = woerter.slice();
    if (bester) rest.splice(bester.i, bester.n);
    var themen = [];
    rest.forEach(function (w) {
      themaVon(w).forEach(function (tid) { if (themen.indexOf(tid) < 0) themen.push(tid); });
    });
    themen.sort(function (a, b) { return daten.o.indexOf(a) - daten.o.indexOf(b); });
    themen = themen.slice(0, 2);
    var ort = bester ? waehleOrt(bester, kuerzel) : (kuerzel >= 0 ? { art: "k", kid: codes[kuerzel] } : null);
    /* Anschlussfrage nur mit «und» am Anfang oder ohne weiteres Wort: «Und in Bern?», «Bern?». Nicht «Wetter in Bern?» */
    var und = rest.length && daten.und.indexOf(rest[0]) >= 0;
    var inhalt = rest.filter(function (w) { return !stop[w] && !vor[w] && !vork[w] && daten.und.indexOf(w) < 0; });
    return { ort: ort, themen: themen, kurz: und || !inhalt.length };
  }
  /* Aus den Treffern eines Namens den gemeinten Ort: nach «Kanton» der Kanton, sonst die Gemeinde mit Seite in
     dieser Sprache, dann mit Seite in einer anderen, dann irgendeine Gemeinde, zuletzt der Kanton. */
  function waehleOrt(b, kuerzel) {
    var k = b.refs.filter(function (r) { return r.k !== undefined; });
    var g = b.refs.filter(function (r) { return r.g !== undefined; });
    if (kuerzel >= 0 && g.some(function (r) { return orte.g[r.g][1] === kuerzel; }))
      g = g.filter(function (r) { return orte.g[r.g][1] === kuerzel; });
    if (k.length && (b.kt || !g.length)) return { art: "k", kid: codes[k[0].k] };
    var stufen = [
      g.filter(function (r) { return seiteVon(r.g); }),
      g.filter(function (r) { var s = orte.g[r.g][2]; return s && Object.keys(s).length; }),
      g
    ];
    for (var s = 0; s < stufen.length; s++) {
      if (!stufen[s].length) continue;
      var r = stufen[s][0], gg = orte.g[r.g];
      /* mehr: Name oder Postleitzahl passt auf mehrere Gemeinden, die Antwort sagt, welche gemeint ist */
      var o = { art: seiteVon(r.g) ? "g" : "gk", gi: r.g, url: seiteVon(r.g), name: gg[0], kid: codes[gg[1]],
        ort: r.ort || "", mehr: g.length > 1 };
      if (!o.url && gg[2]) for (var l in gg[2]) { o.fremd = gg[2][l]; break; }
      return o;
    }
    return null;
  }

  /* ---------------------------------------------------------------- Antworten */
  function el(tag, klasse, text) {
    var x = document.createElement(tag);
    if (klasse) x.className = klasse;
    if (text) x.textContent = text;
    return x;
  }
  function link(href, text) {
    var a = el("a", "text-link", text);
    a.href = href;
    return a;
  }
  /* Karten zu den Themen, in der Reihenfolge der Themen. Zuerst Karten, deren Titel das Thema nennt (Thema
     vorn in der Liste), dann solche, in deren Text es steht. mitErsatz: Ohne Treffer gilt das verwandte Thema
     (daten.ersatz). Das nur, wenn weder Gemeinde noch Kanton eine Karte zum Thema selbst haben. */
  var ersatzVon = [];  /* Themen, für die passend() das verwandte Thema genommen hat */
  function passend(karten, themen, mitErsatz) {
    var aus = [];
    themen.forEach(function (tid) {
      var dazu = karten.filter(function (c) { return c[0].indexOf(tid) >= 0 && aus.indexOf(c) < 0; });
      var ers = (daten.ersatz || {})[tid];
      if (!dazu.length && ers && mitErsatz) ersatzVon.push(tid);
      if (!dazu.length && ers && mitErsatz) dazu = karten.filter(function (c) { return c[0].indexOf(ers) >= 0 && aus.indexOf(c) < 0; });
      dazu.sort(function (x, y) { return x[0].indexOf(tid) - y[0].indexOf(tid); });
      aus = aus.concat(dazu);
    });
    return aus;
  }
  function quellen(c) {
    var p = el("p", "src");
    p.appendChild(el("span", "", T.quelle));
    c[4].forEach(function (nr) {
      var q = daten.q[nr];
      if (!q) return;
      var a = el("a", "", q[0]);
      a.href = q[1];
      a.target = "_blank";
      a.rel = "noopener";
      p.appendChild(a);
    });
    return p;
  }
  function karte(c, seite) {
    var a = el("article", "card"), kopf = el("div", "card-top"), h = el("h3", "card-k");
    var l = el("a", "", c[1]);
    l.href = seite + "#" + c[5];
    h.appendChild(l);
    kopf.appendChild(h);
    a.appendChild(kopf);
    if (c[2]) a.appendChild(el("p", "card-v", c[2]));
    a.appendChild(el("p", "", c[3]));
    a.appendChild(quellen(c));
    return a;
  }
  /* Kurze Zeile «Titel: Wert» mit Link auf die Karte; ohne Wert nur der Titel. */
  function zeile(c, seite) {
    var li = el("li"), a = el("a", "", c[1]);
    a.href = seite + "#" + c[5];
    var s = el("strong");
    s.appendChild(a);
    li.appendChild(s);
    if (c[2]) li.appendChild(document.createTextNode(": " + c[2]));
    return li;
  }
  function uebersetzt(antwort, ue) {
    if (!ue) return;
    var p = el("p", "transl", ue[0] + " ");
    var a = el("a", "", ue[1]);
    a.href = ue[2];
    p.appendChild(a);
    antwort.appendChild(p);
  }
  function themaLinks(links, themen) {
    themen.forEach(function (tid) {
      var x = daten.t[tid];
      if (x && x[1]) links.appendChild(link(x[1][0], t("thema_link", { name: x[1][1] })));
    });
  }
  function bundKarten(antwort, themen, mitKopf) {
    if (!daten.b) return 0;
    var bk = passend(daten.b[1], themen, true).slice(0, 2);
    if (!bk.length) return 0;
    if (mitKopf) antwort.appendChild(el("p", "", T.bund));
    uebersetzt(antwort, daten.b[2]);
    bk.forEach(function (c) { antwort.appendChild(karte(c, daten.b[0])); });
    return bk.length;
  }

  /* Hat die Antwort ein verwandtes Thema gezeigt, sagt ein Satz direkt unter dem Kopf, welches. */
  function ersatzSatz(antwort) {
    var gesehen = {};
    ersatzVon.forEach(function (tid) {
      if (gesehen[tid]) return;
      gesehen[tid] = 1;
      var p = el("p", "", t("ersatz", { thema: daten.t[tid][0], verwandt: daten.t[daten.ersatz[tid]][0] }));
      antwort.insertBefore(p, antwort.children[1] || null);
    });
  }
  function antworte(f, ausKontext, ausThema) {
    ersatzVon = [];
    var antwort = el("div", "fr-antwort"), links = el("p", "fr-links");
    antwort.setAttribute("tabindex", "-1");
    var o = f.ort, themen = f.themen, namen = themen.map(function (x) { return daten.t[x][0]; }).join(", ");
    var kopf = el("h2", "fr-kopf");
    antwort.appendChild(kopf);
    if (ausKontext && o) antwort.appendChild(el("p", "", t("kontext", { ort: o.name || daten.k[o.kid][0] })));

    if (!o) {
      kopf.textContent = namen || T.wir;
      if (!themen.length) {
        antwort.appendChild(el("p", "", T.nichts));
        links.appendChild(link(box.getAttribute("data-start") || "/", T.zur_suche));
      } else if (themen.length === 1 && themen[0] === "reisen") {
        if (!bundKarten(antwort, themen, false)) antwort.appendChild(el("p", "", T.keine_angabe));
        themaLinks(links, themen);
      } else {
        antwort.appendChild(el("p", "", T.je_ort));
        bundKarten(antwort, themen, true);
        antwort.appendChild(el("p", "", t("ort_fehlt", { beispiel: T.beispiel })));
        themaLinks(links, themen);
      }
      antwort.appendChild(links);
      return antwort;
    }

    var K = daten.k[o.kid];
    if (o.art === "g") {
      var G = daten.g[o.url];
      kopf.textContent = (o.ort && norm(o.ort) !== norm(G[0]) ? o.ort + ", " : "") + G[0] +
        (K ? " · " + K[0] : "") + (namen ? " · " + namen : "");
      if (o.mehr) antwort.appendChild(el("p", "", t("mehrdeutig", { ort: G[0], kt: K ? K[0] : "" })));
      if (ausThema) antwort.appendChild(el("p", "", t("kontext_thema", { thema: namen })));
      uebersetzt(antwort, G[4]);
      if (!themen.length) {
        antwort.appendChild(el("p", "", t("ohne_thema", { in_ort: G[2] })));
        var ul = el("ul", "fr-zusatz");
        G[3].forEach(function (c) { ul.appendChild(zeile(c, o.url)); });
        antwort.appendChild(ul);
        links.appendChild(link(o.url, t("zur_seite", { name: G[0] })));
        antwort.appendChild(links);
        return antwort;
      }
      /* Zuerst das erste Thema der Frage. Hat die Gemeinde dazu eine Karte, steht sie ganz da und der Kanton als
         Zeile. Hat nur der Kanton eine (Leine im Wald), steht seine Karte ganz da, darunter, was die Gemeinde zu den
         übrigen Themen sagt. Gilt das verwandte Thema (ersatz), stehen Gemeinde und Kanton ganz da. */
      var gAlle = passend(G[3], themen), kAlle = K ? passend(K[3], themen) : [], ersatz = false;
      if (!gAlle.length && !kAlle.length) {
        gAlle = passend(G[3], themen, true); kAlle = K ? passend(K[3], themen, true) : []; ersatz = true;
      }
      var gErst = ersatz ? gAlle : passend(G[3], [themen[0]]);
      var gk = gAlle.slice(0, 3), kk = kAlle.slice(0, 2), gekuerzt = gAlle.length > 3;
      function kantonVoll() {
        antwort.appendChild(el("p", "", t("im_kanton", { im: K[1] })));
        uebersetzt(antwort, K[4]);
        kk.forEach(function (c) { antwort.appendChild(karte(c, K[2])); });
        if (kAlle.length > 2) gekuerzt = true;
      }
      if (gErst.length) {
        gk.forEach(function (c) { antwort.appendChild(karte(c, o.url)); });
        if (kk.length && ersatz) kantonVoll();
        else if (kk.length) {
          antwort.appendChild(el("p", "", t("im_kanton", { im: K[1] })));
          var zu = el("ul", "fr-zusatz");
          kk.forEach(function (c) { zu.appendChild(zeile(c, K[2])); });
          antwort.appendChild(zu);
        }
      } else if (kk.length) {
        kantonVoll();
        if (gk.length) {
          antwort.appendChild(el("p", "", t("im_kanton", { im: G[2] })));
          gk.forEach(function (c) { antwort.appendChild(karte(c, o.url)); });
        } else antwort.appendChild(el("p", "", t("lokal_nichts", { ort: G[0] })));
      } else {
        antwort.appendChild(el("p", "", t("lokal_nichts", { ort: G[0] })));
        if (!bundKarten(antwort, themen, true)) antwort.appendChild(el("p", "", T.keine_angabe));
      }
      if (gekuerzt) antwort.appendChild(el("p", "", T.mehr_karten));
      ersatzSatz(antwort);
      links.appendChild(link(o.url + (gk.length ? "#" + gk[0][5] : ""), t("zur_seite", { name: G[0] })));
      if (K && kk.length) links.appendChild(link(K[2], t("zur_seite", { name: K[0] })));
      themaLinks(links, themen);
      antwort.appendChild(links);
      return antwort;
    }

    /* Kanton, oder Gemeinde ohne eigene Seite in dieser Sprache: die Regeln des Kantons */
    var name = o.art === "gk" ? o.name : (K ? K[0] : o.kid.toUpperCase());
    kopf.textContent = (o.art === "gk" && K ? name + " · " + K[0] : name) + (namen ? " · " + namen : "");
    if (o.mehr) antwort.appendChild(el("p", "", t("mehrdeutig", { ort: o.name, kt: K ? K[0] : "" })));
    if (ausThema) antwort.appendChild(el("p", "", t("kontext_thema", { thema: namen })));
    if (o.art === "gk") {
      if (o.fremd) {  /* Seite nur in einer anderen Sprache */
        links.appendChild(link(o.fremd, t("zur_seite", { name: o.name })));
      } else antwort.appendChild(el("p", "", t("keine_seite", { ort: o.name })));
    }
    if (!K) {
      antwort.appendChild(el("p", "", T.keine_angabe));
      antwort.appendChild(links);
      return antwort;
    }
    uebersetzt(antwort, K[4]);
    var gekuerzt2 = false;
    if (!themen.length) {
      antwort.appendChild(el("p", "", t("ohne_thema", { in_ort: K[1] })));
      var liste = el("ul", "fr-zusatz");
      K[3].forEach(function (c) { if (c[2]) liste.appendChild(zeile(c, K[2])); });
      antwort.appendChild(liste);
    } else {
      var kk2 = passend(K[3], themen);
      if (!kk2.length) kk2 = passend(K[3], themen, true);
      if (kk2.length > 2) gekuerzt2 = true;
      kk2 = kk2.slice(0, 2);
      if (kk2.length) kk2.forEach(function (c) { antwort.appendChild(karte(c, K[2])); });
      else if (!bundKarten(antwort, themen, true)) antwort.appendChild(el("p", "", T.keine_angabe));
    }
    if (gekuerzt2) antwort.appendChild(el("p", "", T.mehr_karten));
    ersatzSatz(antwort);
    links.appendChild(link(K[2], t("zur_seite", { name: K[0] })));
    themaLinks(links, themen);
    antwort.appendChild(links);
    return antwort;
  }

  /* ---------------------------------------------------------------- Ablauf */
  var letzter = { ort: null, themen: [] };
  function frage(text) {
    text = String(text || "").trim().slice(0, 200);
    if (!text) return;
    lade().then(function () {
      var f = liesFrage(text), ausKontext = false, ausThema = false;
      var nurBund = f.themen.length && f.themen.every(function (x) { return x === "reisen"; });
      if (!f.ort && f.themen.length && !nurBund && letzter.ort) { f.ort = letzter.ort; ausKontext = true; }
      if (f.ort && !f.themen.length && f.kurz && letzter.themen.length && f.ort !== letzter.ort) {
        f.themen = letzter.themen;
        ausThema = true;
      }
      if (f.ort) letzter.ort = f.ort;
      if (f.themen.length) letzter.themen = f.themen;
      var du = el("p", "fr-du");
      du.appendChild(el("span", "fr-vh", (T.du || "") + ": "));
      du.appendChild(document.createTextNode(text));
      verlauf.appendChild(du);
      var a = antworte(f, ausKontext, ausThema);
      verlauf.appendChild(a);
      a.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }, function () { if (!feld.value) feld.value = text; /* Status nennt den Fehler */ });
  }
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var text = feld.value;
    feld.value = "";
    frage(text);
  });
  feld.addEventListener("focus", function () { lade().catch(function () {}); }, { once: true });
  Array.prototype.forEach.call(box.querySelectorAll("[data-frage-bsp]"), function (b) {
    b.addEventListener("click", function () { frage(b.textContent); });
  });

  /* ---------------------------------------------------------------- Spracheingabe */
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var mic = box.querySelector("[data-frage-mic]"), hinweis = box.querySelector("[data-frage-mic-hinweis]");
  if (!SR || !mic || !hinweis) return;
  mic.hidden = false;
  var einverstanden = false, rec = null, endtext = "";
  function micAus() {
    mic.setAttribute("aria-pressed", "false");
    mic.setAttribute("aria-label", T.mic);
    mic.title = T.mic;
  }
  function starte() {
    endtext = "";
    try {
      rec = new SR();
    } catch (e) { status.textContent = T.mic_fehler; return; }
    rec.lang = box.getAttribute("data-sprache") || "de-CH";
    rec.interimResults = true;
    rec.maxAlternatives = 1;
    rec.continuous = false;
    rec.onresult = function (ev) {
      var text = "";
      for (var i = 0; i < ev.results.length; i++) {
        text += ev.results[i][0].transcript;
        if (ev.results[i].isFinal) endtext = text;
      }
      feld.value = text;
    };
    rec.onerror = function (ev) {
      status.textContent = ev.error === "not-allowed" || ev.error === "service-not-allowed" ? T.mic_verboten : T.mic_fehler;
    };
    rec.onend = function () {
      rec = null;
      micAus();
      if (endtext) {
        if (status.textContent === T.hoert) status.textContent = "";
        feld.value = "";
        frage(endtext);
      } else if (status.textContent === T.hoert) status.textContent = T.mic_fehler;
    };
    try {
      rec.start();
    } catch (e) { rec = null; status.textContent = T.mic_fehler; return; }
    lade().catch(function () {});
    mic.setAttribute("aria-pressed", "true");
    mic.setAttribute("aria-label", T.mic_stop);
    mic.title = T.mic_stop;
    status.textContent = T.hoert;
  }
  mic.addEventListener("click", function () {
    if (rec) { rec.stop(); return; }
    if (!einverstanden) {
      hinweis.hidden = false;
      hinweis.querySelector("[data-frage-mic-ja]").focus();
      return;
    }
    starte();
  });
  hinweis.querySelector("[data-frage-mic-ja]").addEventListener("click", function () {
    einverstanden = true;  /* nur für diesen Besuch, nichts wird gespeichert */
    hinweis.hidden = true;
    mic.focus();
    starte();
  });
  function micNein() {
    hinweis.hidden = true;
    feld.focus();
  }
  hinweis.querySelector("[data-frage-mic-nein]").addEventListener("click", micNein);
  hinweis.addEventListener("keydown", function (ev) { if (ev.key === "Escape") micNein(); });
})();
