/* Gassi-Kompass: Punktkarte der Schweiz auf der Startseite. Färbt jeden Kanton nach der Leine im Wald von heute,
   zeigt beim Zeigen den Namen und führt beim Klick auf die Kantonsseite. Kennt keine Sprache: Ziele, Namen,
   Leinenzeiten und Texte stehen als JSON in data-daten, erzeugt von build.py. Ruft nichts ab, speichert nichts.
   Die Karte ist aria-hidden: Wer mit Tastatur oder Bildschirmleser liest, wählt den Kanton in der Liste darunter. */
(function () {
  var fig = document.querySelector("[data-ch-karte]");
  if (!fig) return;
  var D;
  try { D = JSON.parse(fig.getAttribute("data-daten")); } catch (e) { return; }
  var svg = fig.querySelector(".ch-svg"), name = fig.querySelector(".ch-name");
  var kt = {};
  fig.querySelectorAll("[data-kt]").forEach(function (u) { kt[u.getAttribute("data-kt")] = u; });

  // Leine im Wald heute: must (Leinenzeit läuft oder das ganze Jahr), note (je nach Gemeinde, eigener Titel des Kantons),
  // free (feste Zeit, heute nicht), none (keine feste Zeit). Wie assets/heute.js ohne Leinenzeit über den Jahreswechsel:
  // Kein Kanton hat eine; käme eine dazu, müssten beide Skripte sie kennen.
  var now = new Date(), y = now.getFullYear();
  var heute = new Date(y, now.getMonth(), now.getDate());
  function md(s) { var p = s.split("-"); return new Date(y, +p[0] - 1, +p[1]); }
  Object.keys(D.wald).forEach(function (k) {
    var w = D.wald[k], ton = "none";
    if (w === "j") ton = "must";
    else if (w === "g") ton = "note";
    else if (w && w.length === 2) ton = heute >= md(w[0]) && heute <= md(w[1]) ? "must" : "free";
    if (kt[k]) kt[k].setAttribute("class", "ch-kt " + ton);
  });
  fig.classList.add("ch-farbig");
  fig.querySelectorAll(".ch-legende,.ch-kopf").forEach(function (el) { el.hidden = false; });
  var T = D.t, datum = fig.querySelector("[data-ch-datum]");
  if (datum && T) {
    datum.textContent = T.datum.replace("{wt}", T.wt[now.getDay()])
      .replace("{t}", now.getDate() === 1 && T.erster ? T.erster : now.getDate() + T.punkt)
      .replace("{mon}", T.mon[now.getMonth()]).replace("{j}", y);
  }

  // Zeigen und Klicken. Zwischen den Punkten liegt Papier: gesucht wird darum auch rund um den Zeiger.
  var aktiv = null;
  function setze(k, x, y) {
    if (aktiv && kt[aktiv]) kt[aktiv].classList.remove("an");
    aktiv = k;
    if (!k) { name.hidden = true; svg.classList.remove("zeigt"); return; }
    kt[k].classList.add("an");
    svg.classList.add("zeigt");
    name.textContent = D.namen[k] || k.toUpperCase();
    name.hidden = false;
    if (x != null) {
      var r = fig.querySelector(".ch-feld").getBoundingClientRect();
      name.style.left = Math.max(0, Math.min(r.width - name.offsetWidth, x - r.left - name.offsetWidth / 2)) + "px";
      name.style.top = Math.max(0, y - r.top - 40) + "px";
    }
  }
  function finde(x, y) {
    var schritte = [[0, 0], [4, 0], [-4, 0], [0, 4], [0, -4], [7, 7], [-7, -7], [7, -7], [-7, 7], [10, 0], [-10, 0], [0, 10], [0, -10]];
    for (var i = 0; i < schritte.length; i++) {
      var el = document.elementFromPoint(x + schritte[i][0], y + schritte[i][1]);
      var u = el && el.closest ? el.closest("[data-kt]") : null;
      if (u && fig.contains(u)) return u.getAttribute("data-kt");
    }
    return null;
  }
  svg.addEventListener("pointermove", function (ev) {
    if (ev.pointerType !== "mouse") return;
    var k = finde(ev.clientX, ev.clientY);
    setze(k, ev.clientX, ev.clientY);
  });
  svg.addEventListener("pointerleave", function () { setze(null); });
  // Mit Finger zeigt der erste Tipp nur den Namen, erst ein zweiter Tipp auf denselben Kanton öffnet ihn:
  // Kleine Kantone sind am Telefon nur wenige Pixel gross.
  var finger = false;
  svg.addEventListener("pointerdown", function (ev) { finger = ev.pointerType !== "mouse"; });
  svg.addEventListener("click", function (ev) {
    var k = finde(ev.clientX, ev.clientY);
    if (!k) { setze(null); return; }
    if (finger && aktiv !== k) { setze(k, ev.clientX, ev.clientY); return; }
    if (D.ziele[k]) location.href = D.ziele[k];
  });

})();
