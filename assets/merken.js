/* Gassi-Kompass: gemerkte Orte. Kennt keine Sprache, alle Texte kommen als data-Attribute aus build.py.
   Kantons- und Gemeindeseite: Knopf «Ort merken» neben dem Titel (button[data-merken], Kennung ohne Sprache wie «zh»
   oder «be/lyss»). Startseite: Abschnitt «Meine Orte» unter der Suche ([data-meine]), Namen und Ziele aus dem
   Kantonsraster und aus einem kompakten Verzeichnis der Gemeinden im Abschnitt selbst.
   Gespeichert wird nur im Browser (localStorage, ein Schlüssel «gk-orte»: Liste der Kennungen, zuletzt gemerkt zuerst,
   höchstens 12). Nichts wird gesendet. Lässt sich nicht speichern, bleibt der Knopf versteckt. */
(function () {
  var SCHLUESSEL = "gk-orte", MAX = 12;

  function lies() {
    try {
      var x = JSON.parse(window.localStorage.getItem(SCHLUESSEL) || "[]");
      return Array.isArray(x) ? x.filter(function (k) { return typeof k === "string" && /^[a-z]{2}(\/[a-z0-9-]+)?$/.test(k); }) : [];
    } catch (e) { return []; }
  }
  function schreibe(liste) {
    try { window.localStorage.setItem(SCHLUESSEL, JSON.stringify(liste.slice(0, MAX))); return true; } catch (e) { return false; }
  }
  /* Lässt sich speichern? Geprüft mit demselben Schlüssel: der alte Inhalt wird zurückgeschrieben. */
  function speicherDa() {
    try {
      var s = window.localStorage, alt = s.getItem(SCHLUESSEL);
      s.setItem(SCHLUESSEL, alt === null ? "[]" : alt);
      if (alt === null) s.removeItem(SCHLUESSEL);
      return true;
    } catch (e) { return false; }
  }
  if (!speicherDa()) return;

  /* Knopf auf Kantons- und Gemeindeseite */
  var knopf = document.querySelector("button[data-merken]");
  if (knopf) {
    var kennung = knopf.getAttribute("data-merken"), name = knopf.querySelector(".dest-name") || knopf;
    var zeige = function () {
      var an = lies().indexOf(kennung) >= 0;
      knopf.setAttribute("aria-pressed", an ? "true" : "false");
      name.textContent = knopf.getAttribute(an ? "data-an" : "data-aus");
    };
    knopf.addEventListener("click", function () {
      var liste = lies().filter(function (k) { return k !== kennung; });
      if (knopf.getAttribute("aria-pressed") !== "true") liste.unshift(kennung);
      schreibe(liste);
      zeige();
    });
    zeige();
    knopf.hidden = false;
    window.addEventListener("pageshow", zeige);
    window.addEventListener("storage", function (ev) { if (ev.key === SCHLUESSEL || ev.key === null) zeige(); });
  }

  /* Startseite: «Meine Orte» */
  var box = document.querySelector("[data-meine]");
  if (!box) return;
  var ul = box.querySelector("ul"), LANG = box.getAttribute("data-lang");
  function T(n) { return box.getAttribute("data-" + n) || ""; }
  var praefixe = {};
  try { praefixe = JSON.parse(T("praefixe")); } catch (e) { /* ungültig */ }
  /* Adresse einer Seite: Kennung ohne Sprache und Sprache der Seite, sonst null. */
  function zerlege(href) {
    href = href || "";
    var lang = null, rest = href;
    for (var l in praefixe) {
      if (praefixe[l] && href.indexOf(praefixe[l] + "/") === 0) { lang = l; rest = href.slice(praefixe[l].length); }
    }
    if (lang === null) for (var l2 in praefixe) if (!praefixe[l2]) lang = l2;
    var m = /^\/([a-z]{2}(?:\/[a-z0-9-]+)?)\/$/.exec(rest);
    return m && lang ? { k: m[1], l: lang } : null;
  }
  /* Alle Seiten, die der Abschnitt nennen kann: Kantonsraster (Kantone) und Verzeichnis der Gemeinden. */
  var seiten = {};
  [].forEach.call(document.querySelectorAll(".raster a.dest"), function (a) {
    var z = zerlege(a.getAttribute("href")), n = a.querySelector(".dest-name");
    if (z && n && !seiten[z.k]) seiten[z.k] = { name: n.textContent, href: a.getAttribute("href"), l: z.l, sub: [T("kanton")] };
  });
  /* Gemeinden: kompaktes Verzeichnis, das build.py in den Abschnitt schreibt: Kennung -> [Name, Sprache der Seite]. */
  var daten = box.querySelector("script[data-meine-daten]"), gm = {};
  try { gm = JSON.parse(daten ? daten.textContent : "{}"); } catch (e) { /* ungültig */ }
  Object.keys(gm).forEach(function (k) {
    if (seiten[k] || !gm[k] || typeof gm[k][0] !== "string") return;
    var l = gm[k][1], kt = seiten[k.split("/")[0]];
    seiten[k] = { name: gm[k][0], href: (praefixe[l] || "") + "/" + k + "/", l: l,
      sub: [kt ? T("kt").replace("{name}", kt.name) : "", T("lokal")].filter(Boolean) };
  });

  function zeigeListe() {
    var liste = lies().filter(function (k) { return seiten[k]; });
    ul.textContent = "";
    liste.forEach(function (k) {
      var s = seiten[k], li = document.createElement("li"), a = document.createElement("a");
      var n = document.createElement("span"), u = document.createElement("span"), weg = document.createElement("button");
      a.className = "meine-ort";
      a.href = s.href;
      if (s.l !== LANG) a.setAttribute("hreflang", s.l);
      n.className = "dest-name";
      n.textContent = s.name;
      u.className = "dest-sub";
      u.textContent = s.sub.concat(s.l !== LANG ? [T("in-" + s.l)] : []).join(" · ");
      a.appendChild(n);
      a.appendChild(u);
      weg.type = "button";
      weg.className = "meine-weg";
      weg.textContent = T("entfernen");
      weg.setAttribute("aria-label", T("entfernen-label").replace("{name}", s.name));
      weg.addEventListener("click", function () {
        var i = [].indexOf.call(ul.children, li);
        schreibe(lies().filter(function (x) { return x !== k; }));
        zeigeListe();
        /* Der Fokus bleibt in der Liste (nächster Ort, sonst der vorherige), sonst geht er zum Suchfeld. */
        var rest = ul.querySelectorAll(".meine-weg");
        var ziel = rest.length ? rest[Math.min(i, rest.length - 1)] : document.getElementById("ortssuche");
        if (ziel) ziel.focus();
      });
      li.appendChild(a);
      li.appendChild(weg);
      ul.appendChild(li);
    });
    box.hidden = !liste.length;
  }
  zeigeListe();
  window.addEventListener("pageshow", zeigeListe);
  window.addEventListener("storage", function (ev) { if (ev.key === SCHLUESSEL || ev.key === null) zeigeListe(); });
})();
