/* Gassi-Kompass: Verzeichnis /gemeinden/. Filter nach Kanton und Buchstabenleiste.
   Die Adresse trägt den Filter: /gemeinden/#ag zeigt nur Gemeinden des Kantons Aargau, /gemeinden/ alle.
   Ohne dieses Skript steht die ganze Liste da, die Kantonstafeln führen auf die Kantonsseiten.
   Alle Texte stehen als data-Attribute im HTML, dieses Skript kennt keine Sprache und ruft nichts ab. */
(function () {
  var wurzel = document.querySelector("[data-gm]");
  if (!wurzel) return;
  var chips = [].slice.call(wurzel.querySelectorAll("a.gm-kt"));
  var zeilen = [].slice.call(wurzel.querySelectorAll("li[data-kt]"));
  var gruppen = [].slice.call(wurzel.querySelectorAll(".gm-gruppe"));
  var buchstaben = [].slice.call(wurzel.querySelectorAll(".az a"));
  var status = wurzel.querySelector("[data-gm-status]");
  var kuerzel = chips.map(function (c) { return c.getAttribute("data-kt"); }).filter(Boolean);

  function zahl(n) { return wurzel.getAttribute(n === 1 ? "data-eins" : "data-mehr").replace("{n}", n); }

  function anwenden(kt) {
    var n = 0;
    zeilen.forEach(function (z) {
      var weg = !!kt && z.getAttribute("data-kt") !== kt;
      z.hidden = weg;
      if (!weg) n++;
    });
    var sichtbar = {};
    gruppen.forEach(function (g) {
      var leer = !g.querySelector("li:not([hidden])");
      g.hidden = leer;
      sichtbar[g.id] = !leer;
    });
    buchstaben.forEach(function (a) {
      var ziel = (a.getAttribute("href") || "").slice(1), aus = !sichtbar[ziel];
      if (aus) { a.setAttribute("aria-disabled", "true"); a.tabIndex = -1; } else { a.removeAttribute("aria-disabled"); a.removeAttribute("tabindex"); }
    });
    var name = "";
    chips.forEach(function (c) {
      var an = (c.getAttribute("data-kt") || "") === (kt || "");
      if (an) { c.setAttribute("aria-current", "true"); name = c.classList.contains("gm-alle") ? wurzel.getAttribute("data-alle-kt") : c.textContent.replace(/^[A-Z]{2}\s*/, "").trim(); }
      else c.removeAttribute("aria-current");
    });
    if (status) status.textContent = wurzel.getAttribute("data-status").replace("{kt}", name).replace("{n}", zahl(n));
  }

  function ausAdresse() {
    var h = decodeURIComponent(location.hash.replace(/^#/, "")).toLowerCase();
    if (h === "" || h === "alle") { anwenden(""); return; }
    if (kuerzel.indexOf(h) >= 0) anwenden(h); /* andere Anker (Buchstaben) lassen den Filter, wie er ist */
  }

  chips.forEach(function (c) {
    c.addEventListener("click", function (ev) {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button) return;
      ev.preventDefault();
      var kt = c.getAttribute("data-kt");
      if (kt) location.hash = kt;
      else { history.pushState(null, "", location.pathname + location.search); anwenden(""); }
    });
  });
  buchstaben.forEach(function (a) {
    a.addEventListener("click", function (ev) { if (a.getAttribute("aria-disabled") === "true") ev.preventDefault(); });
  });
  window.addEventListener("hashchange", ausAdresse);
  ausAdresse();
})();
