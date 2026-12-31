// Prüft die gebauten Seiten in einem echten Browser (Playwright), schmal (390 px) und breit (1280 px).
//   node tests/seiten.js                            prüft alle Seiten aus sitemap.xml und 404.html
//   node tests/seiten.js /lu/luzern/ bild.png       macht zusätzlich ein Bildschirmfoto dieser Seite (390 px)
//   node tests/seiten.js /lu/luzern/ bild.png 1280  dasselbe in 1280 px Breite
// Geprüft wird: Seite lädt, keine Skriptfehler, kein seitliches Überlaufen, genau eine Hauptüberschrift,
// alle internen Links und Dateien existieren, der Wald-Status wird gesetzt, die Ortssuche findet Orte
// und führt auf die richtige Seite, jede Themenseite führt jeden Kanton ihrer Sprache mit Quelle auf,
// jede Startseite zeigt 26 Kantonstafeln, das Gemeindeverzeichnis und eine Thementafel je Themenseite.
// Die Themenseiten nach Feld («vermisst», «gewerbe») führen zuoberst die Karte des Bundes und jeden Kanton mit
// dem Feld samt Quelle, eine Kantonsseite zeigt Abschnitt und Eintrag der Sprungleiste genau dann, wenn ihre Datei
// das Feld hat. «Hundepension» findet /thema/gewerbe/.
// Ruhende Themen (THEMEN mit 'bund' oder 'ruht'): Ohne Daten in einer Sprache gibt es dort keine Seite, keinen Eintrag in
// Sitemap und Suche und keinen Link darauf. Mit Daten gelten die Prüfungen nach Feld, die Karte des Bundes nur, wenn
// schweiz.json sie hat. Ein Thema nur des Bundes zeigt so viele Karten wie sein Block, jede mit Quelle, und /schweiz/ verlinkt es.
// Jede Kantonsseite hat genau einen Abschnitt #neuer-hund mit sechs Schritten, deren Links auf eine id derselben
// Seite führen, die es genau einmal gibt. Keine id kommt auf einer Seite doppelt vor. Jede Seite beginnt mit dem
// Sprunglink «Zum Inhalt», und sein Ziel gibt es. Jede Gemeindeseite hat die lokalen Regeln als Zeilen zum Aufklappen (zu beim Laden), eine Zeile je lokaler
// Karte (plus Freilaufzonen), die sechs Karten des Kantons in einem details und sechs Kurzzeilen auf Anker der Kantonsseite.
// Kantonsseiten und Seiten des Bundes haben genau eine Sprungleiste (nav.sprung) mit mindestens drei Links auf Ziele,
// die es genau einmal gibt, und eine Übersicht vor den Karten. Jede Karte hat ein h3.
// Sprachen: Seiten unter /fr-ch/ tragen lang="fr-CH", unter /it-ch/ lang="it-CH", unter /en/ lang="en", alle anderen lang="de-CH".
// hreflang muss in beide Richtungen stimmen, und die Ortssuche jeder Startseite wird mitgeprüft.
// Übersetzte Seiten (Feld uebersetzt_aus) tragen den Hinweis «Übersetzung», Originalfassungen nicht.
// Karte der Hundezonen (Adressen auf /karte/): Vor dem Klick auf «Karte laden» ruft die Seite nichts Fremdes ab.
// Nach dem Klick stehen alle Flächen aus zonen.json auf der Karte, fremd sind nur die Kartenbilder von swisstopo
// (im Test durch ein leeres Bild ersetzt), und ein Name aus der Liste der Freilaufzonen zeigt die Zone an.
// Die Liste aller Flächen führt jede Fläche der Geodatei, ihre Gruppen sind beim Laden zu, Wahl und Suche finden das
// Richtige, ohne etwas abzurufen, und nach dem Laden der Karte zeigt «Auf der Karte zeigen» die Fläche an.
// Der Test bricht auch ab, wenn eine Adresse aus dem letzten Commit in der Sitemap fehlt.
// Soll eine Seite wirklich verschwinden: node tests/seiten.js --entfernen-erlaubt
const http = require('http'), fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
// NUR=<regulärer Ausdruck> beschränkt die Prüfung jeder Seite (Abschnitt «Jede Seite, schmal und breit») auf passende Adressen, zum Üben: NUR='^/(gemeinden|thema)/$' node tests/seiten.js. Ein voller Lauf braucht rund 30 Minuten.
const NUR = process.env.NUR ? new RegExp(process.env.NUR) : null;
const TYP = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain' };
const lies = (...teile) => JSON.parse(fs.readFileSync(path.join(ROOT, ...teile), 'utf8'));
// Sprachen in der Reihenfolge, in der die Suche ausweicht: [Sprache, Präfix der Adresse, Datenordner, lang im HTML]
const SPRACHEN = [['de', '', ['data'], 'de-CH'], ['fr', '/fr-ch', ['data', 'fr-ch'], 'fr-CH'], ['it', '/it-ch', ['data', 'it-ch'], 'it-CH'], ['en', '/en', ['data', 'en'], 'en']];
const sollLang = s => (SPRACHEN.find(x => x[1] && s.startsWith(x[1] + '/')) || SPRACHEN[0])[3];
// Themen aus build.py: Zahl der Themenseiten und die wahlweisen Felder der Kantone mit eigener Themenseite
const THEMEN_PY = fs.readFileSync(path.join(ROOT, 'build.py'), 'utf8').match(/^THEMEN = \[([\s\S]*?)^\]/m)[1];
const THEMEN = (THEMEN_PY.match(/\{"id": "/g) || []).length;
const FELDER = [...THEMEN_PY.matchAll(/"feld": "([a-z-]+)"/g)].map(m => m[1]);
// Ruhende Themen: 'bund' (nur Karten des Bundes, Block themen.<bund> in schweiz.json) oder 'ruht' (Feld der Kantone,
// Karte des Bundes wahlweise). Ohne Daten in einer Sprache gibt es dort keine Seite, keinen Link und keinen Abschnitt.
const THEMEN_LISTE = [...THEMEN_PY.matchAll(/\{"id": "([a-z-]+)"([^}]*)\}/g)].map(m => ({ id: m[1], feld: (m[2].match(/"feld": "([a-z-]+)"/) || [])[1], bund: (m[2].match(/"bund": "([a-z-]+)"/) || [])[1], ruht: /"ruht": True/.test(m[2]) }));
const ordner = (...teile) => { const p = path.join(ROOT, ...teile); return fs.existsSync(p) ? fs.readdirSync(p) : []; };
const bundVon = dir => fs.existsSync(path.join(ROOT, ...dir, 'schweiz.json')) ? lies(...dir, 'schweiz.json') : {};
// Hat das Thema in der Sprache dieses Datenordners Daten? Wie thema_da() in build.py.
function themaDa(t, dir) {
  const b = bundVon(dir);
  if (t.bund) return !!(b.themen && b.themen[t.bund]);
  if (t.ruht) return (b.karten || []).some(c => c.id === t.id) || ordner(...dir, 'kantone').some(f => f.endsWith('.json') && lies(...dir, 'kantone', f)[t.feld]);
  return true;
}

function datei(url) {
  let p = decodeURIComponent(url.split('#')[0].split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const voll = path.join(ROOT, p);
  return voll.startsWith(ROOT) && fs.existsSync(voll) && fs.statSync(voll).isFile() ? voll : null;
}

(async () => {
  const server = http.createServer((req, res) => {
    const f = datei(req.url);
    if (!f) { res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(fs.readFileSync(path.join(ROOT, '404.html'))); return; }
    res.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' });
    res.end(fs.readFileSync(f));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const basis = 'http://127.0.0.1:' + server.address().port;
  const seiten = [...fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8').matchAll(/<loc>https:\/\/[^/]+([^<]*)<\/loc>/g)].map(m => m[1]);
  // Sitemap: jede Adresse trägt <lastmod> (Tag der letzten Änderung an Titel, Beschreibung, Text, Links oder Quellen,
  // nicht das Prüfdatum), kein Tag liegt in der Zukunft, und data/lastmod.json führt genau diese Adressen.
  const sitemapFehler = [];
  {
    const xml = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
    const morgen = new Date(Date.now() + 864e5).toISOString().slice(0, 10);
    const tage = {};
    for (const m of xml.matchAll(/<url><loc>https:\/\/[^/]+([^<]*)<\/loc>(?:<lastmod>([^<]*)<\/lastmod>)?<\/url>/g)) {
      tage[m[1]] = m[2];
      if (!/^\d{4}-\d{2}-\d{2}$/.test(m[2] || '')) sitemapFehler.push(`sitemap.xml: ${m[1]} ohne gültiges <lastmod>`);
      else if (m[2] > morgen) sitemapFehler.push(`sitemap.xml: ${m[1]} mit <lastmod> ${m[2]} in der Zukunft`);
    }
    if (Object.keys(tage).length !== seiten.length) sitemapFehler.push(`sitemap.xml: ${seiten.length} Adressen, aber ${Object.keys(tage).length} Einträge in der erwarteten Form`);
    let stand = null;
    try { stand = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'lastmod.json'), 'utf8')); } catch (e) { sitemapFehler.push('data/lastmod.json fehlt oder ist kein gültiges JSON: python3 build.py schreibt sie neu'); }
    if (stand) {
      for (const s of seiten) if (!stand[s] || stand[s][1] !== tage[s]) sitemapFehler.push(`data/lastmod.json: ${s} fehlt oder nennt einen anderen Tag als die Sitemap`);
      for (const s of Object.keys(stand)) if (!seiten.includes(s)) sitemapFehler.push(`data/lastmod.json: ${s} steht nicht in der Sitemap`);
    }
  }
  seiten.push('/404.html');
  const [fotoSeite, fotoDatei, fotoBreite] = process.argv.slice(2).filter(a => !a.startsWith('--'));
  const browser = await chromium.launch();
  const fehler = [...sitemapFehler];
  const alternativen = {};

  // Keine veröffentlichte Adresse darf verschwinden (Vergleich mit der Sitemap im letzten Commit)
  if (!process.argv.includes('--entfernen-erlaubt')) {
    let alt = '';
    try { alt = execFileSync('git', ['show', 'HEAD:sitemap.xml'], { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }); } catch (e) { /* kein Git: nichts zu vergleichen */ }
    for (const m of alt.matchAll(/<loc>https:\/\/[^/]+([^<]*)<\/loc>/g)) {
      if (!seiten.includes(m[1])) fehler.push(`${m[1]}: Adresse war veröffentlicht und fehlt jetzt. Adressen nie ändern, siehe CLAUDE.md.`);
    }
  }

  // Übersetzte Seiten (Feld uebersetzt_aus in der Datendatei) tragen den Hinweis «Übersetzung», alle anderen nicht.
  const uebersetzt = new Set();
  for (const [, pre, dir] of SPRACHEN) {
    if (fs.existsSync(path.join(ROOT, ...dir, 'schweiz.json')) && lies(...dir, 'schweiz.json').uebersetzt_aus) uebersetzt.add(`${pre}/schweiz/`);
    for (const f of ordner(...dir, 'kantone')) if (f.endsWith('.json') && lies(...dir, 'kantone', f).uebersetzt_aus) uebersetzt.add(`${pre}/${f.slice(0, -5)}/`);
    for (const kt of ordner(...dir, 'gemeinden')) {
      for (const f of ordner(...dir, 'gemeinden', kt)) if (f.endsWith('.json') && lies(...dir, 'gemeinden', kt, f).uebersetzt_aus) uebersetzt.add(`${pre}/${kt}/${f.slice(0, -5)}/`);
    }
  }

  // Ruhende Themen: Adressen, die es nicht geben darf (keine Seite, kein Eintrag in Sitemap und Suche, kein Link)
  const RUHT = new Set();
  for (const [lg, pre, dir] of SPRACHEN) {
    if (!seiten.includes(pre + '/')) continue;
    for (const t of THEMEN_LISTE) {
      const adr = `${pre}/thema/${t.id}/`;
      if (themaDa(t, dir)) { if (!seiten.includes(adr)) fehler.push(`${adr}: Das Thema hat Daten, die Seite fehlt in der Sitemap`); continue; }
      RUHT.add(adr);
      if (seiten.includes(adr) || datei(adr)) fehler.push(`${adr}: Das Thema ruht in dieser Sprache, die Seite darf es nicht geben`);
      if (fs.existsSync(path.join(ROOT, 'assets', `suche-${lg}.json`)) && fs.readFileSync(path.join(ROOT, 'assets', `suche-${lg}.json`), 'utf8').includes(`"${adr}"`)) fehler.push(`${adr}: Das Thema ruht, steht aber im Verzeichnis der Suche`);
    }
  }

  // Jede Seite, schmal und breit
  for (const breite of [390, 1280]) {
    const ctx = await browser.newContext({ viewport: { width: breite, height: 844 }, deviceScaleFactor: 1 });
    for (const s of seiten.filter(x => !NUR || NUR.test(x))) {
      const wo = `${s} (${breite} px)`;
      const page = await ctx.newPage();
      const meldungen = [];
      page.on('console', m => { if (m.type() === 'error') meldungen.push(m.text()); });
      page.on('pageerror', err => meldungen.push('Skriptfehler: ' + err.message));
      page.on('requestfailed', r => meldungen.push('Laden fehlgeschlagen: ' + r.url()));
      const antwort = await page.goto(basis + s, { waitUntil: 'load' });
      if (!antwort || antwort.status() !== 200) fehler.push(`${wo}: Status ${antwort && antwort.status()}`);
      for (const m of meldungen) fehler.push(`${wo}: ${m}`);
      const info = await page.evaluate(() => ({
        ueberlauf: document.documentElement.scrollWidth - window.innerWidth,
        h1: document.querySelectorAll('h1').length,
        titel: document.title,
        beschr: (document.querySelector('meta[name="description"]') || { content: '' }).content,
        kanon: (document.querySelector('link[rel="canonical"]') || { href: '' }).href,
        lang: document.documentElement.lang,
        hinweis: !!document.querySelector('[data-uebersetzung]'),
        alt: [...document.querySelectorAll('link[rel="alternate"][hreflang]')].map(x => [x.hreflang, new URL(x.href).pathname]),
        links: [...document.querySelectorAll('a[href^="/"], link[href^="/"], script[src^="/"]')].map(x => x.getAttribute('href') || x.getAttribute('src')),
        doppelt: (() => { const z = {}; for (const x of document.querySelectorAll('[id]')) z[x.id] = (z[x.id] || 0) + 1; return Object.keys(z).filter(i => z[i] > 1); })(),
        merken: [...document.querySelectorAll('button[data-merken]')].map(x => ({ k: x.getAttribute('data-merken'), sichtbar: !x.hidden && x.getAttribute('aria-pressed') === 'false' })),
        menue: { kopf: document.querySelectorAll('header.kopf').length, punkte: [...document.querySelectorAll('header.kopf nav.menue a')].map(x => x.getAttribute('href')), suche: !!document.querySelector('header.kopf a.kopf-suche'), position: document.querySelector('header.kopf') ? getComputedStyle(document.querySelector('header.kopf')).position : '', oben: document.querySelectorAll('button.nach-oben').length },
        sprung: (() => { const a = document.body.firstElementChild; const h = a && a.matches('a.skip[href^="#"]') ? a.getAttribute('href').slice(1) : null; return { da: !!h, ziel: !!h && !!document.getElementById(h) }; })(),
        wald: [...document.querySelectorAll('[data-wald]')].map(x => ({ saison: x.getAttribute('data-saison'), gross: x.querySelector('[data-heute-gross]').className, heute: !!x.querySelector('.now'), datum: x.querySelector('[data-heute-datum]').textContent, ohneAuszug: !!x.querySelector('[data-heute-gross]').closest('[data-nosnippet]') && !!x.querySelector('[data-heute-text]').closest('[data-nosnippet]') && x.querySelector('[data-heute-datum]').hasAttribute('data-nosnippet') }))
      }));
      if (info.ueberlauf > 0) fehler.push(`${wo}: läuft seitlich über (${info.ueberlauf}px)`);
      if (info.h1 !== 1) fehler.push(`${wo}: ${info.h1} Hauptüberschriften statt 1`);
      if (!info.titel) fehler.push(`${wo}: kein Seitentitel`);
      // Beschreibung im Kopf: nie leer; auf Kantons- und Gemeindeseiten aus den Daten (Ort, Prüfdatum, Kurzangaben), höchstens 360 Zeichen
      if (s !== '/404.html') {
        if (!info.beschr) fehler.push(`${wo}: keine Beschreibung im Kopf`);
        if (new URL(info.kanon || 'http://x/').pathname !== s || !/^https:\/\/gassi-kompass\.ch\//.test(info.kanon)) fehler.push(`${wo}: kanonische Adresse ${info.kanon || 'fehlt'}`);
      }
      for (const d of info.doppelt) fehler.push(`${wo}: id="${d}" kommt mehrfach vor`);
      if (!info.sprung.da) fehler.push(`${wo}: Der Sprunglink «Zum Inhalt» ist nicht das erste Element im body`);
      else if (!info.sprung.ziel) fehler.push(`${wo}: Das Ziel des Sprunglinks fehlt`);
      for (const l of new Set(info.links)) if (!datei(l)) fehler.push(`${wo}: Link ohne Ziel: ${l}`);
      // Knopf «Ort merken»: genau einer auf jeder Kantons- und Gemeindeseite, sichtbar, Kennung ohne Sprache
      const ortSeite = /^\/([a-z]{2}(?:\/[a-z0-9-]+)?)\/$/.exec(s.replace(/^\/(fr-ch|it-ch|en)(?=\/)/, ''));
      const sollMerken = ortSeite ? ortSeite[1] : null;
      if (ortSeite && (info.beschr.length > 360 || !/\d{2}\.\d{2}\.\d{4}/.test(info.beschr))) fehler.push(`${wo}: Beschreibung im Kopf ohne Prüfdatum oder länger als 360 Zeichen (${info.beschr.length})`);
      if (sollMerken ? info.merken.length !== 1 || info.merken[0].k !== sollMerken || !info.merken[0].sichtbar : info.merken.length) fehler.push(`${wo}: Knopf «Ort merken» ${sollMerken ? `fehlt, ist versteckt oder trägt nicht die Kennung ${sollMerken}` : 'gehört nicht auf diese Seite'}`);
      for (const l of new Set(info.links)) if (RUHT.has(l.split('#')[0])) fehler.push(`${wo}: Link auf das ruhende Thema ${l}`);
      for (const w of info.wald) {
        if (!w.heute || !w.datum) fehler.push(`${wo}: Heute-Markierung oder Datum fehlt`);
        if (w.saison === '1' && !/ (must|free)$/.test(w.gross)) fehler.push(`${wo}: Wald-Status wurde nicht gesetzt`);
        // Der Stand von heute darf nie als Auszug in Suchergebnissen stehen: Dort wäre er Tage später falsch.
        if (w.saison === '1' && !w.ohneAuszug) fehler.push(`${wo}: Tagesstatus der Tafel «Leine im Wald» ohne data-nosnippet`);
      }
      // Kopfzeile auf jeder Seite (Umbau vom 18.12.2026): genau eine, fixiert, mit Suche und 3 bis 5 Punkten, darunter Orte und Themen
      {
        const pre = (SPRACHEN.find(x => x[1] && s.startsWith(x[1] + '/')) || SPRACHEN[0])[1];
        if (info.menue.kopf !== 1 || info.menue.position !== 'sticky') fehler.push(`${wo}: Kopfzeile fehlt, ist doppelt oder nicht fixiert (${info.menue.kopf}, ${info.menue.position})`);
        if (!info.menue.suche) fehler.push(`${wo}: Suche fehlt in der Kopfzeile`);
        if (info.menue.punkte.length < 3 || info.menue.punkte.length > 5) fehler.push(`${wo}: ${info.menue.punkte.length} Punkte im Menü (soll: 3 bis 5, dazu die Suche)`);
        for (const z of [pre + '/gemeinden/', pre + '/thema/']) if (!info.menue.punkte.includes(z)) fehler.push(`${wo}: Menüpunkt ${z} fehlt`);
        if (info.menue.oben !== 1) fehler.push(`${wo}: ${info.menue.oben} Knöpfe «Nach oben» statt 1`);
      }
      if (info.lang !== sollLang(s)) fehler.push(`${wo}: lang="${info.lang}" statt "${sollLang(s)}"`);
      if (info.hinweis !== uebersetzt.has(s)) fehler.push(`${wo}: ${info.hinweis ? 'trägt den Hinweis «Übersetzung», ist aber eine Originalfassung' : 'ist eine Übersetzung, der Hinweis fehlt'}`);
      if (breite === 390) {
        alternativen[s] = info.alt;
        if (info.alt.length && !info.alt.some(a => a[0] === info.lang && a[1] === s)) fehler.push(`${s}: hreflang nennt die eigene Seite nicht`);
        for (const a of info.alt) if (!seiten.includes(a[1])) fehler.push(`${s}: hreflang ${a[0]} zeigt auf ${a[1]}, die Seite gibt es nicht`);
      }
      // Die Übersicht /thema/ (seit 18.12.2026) ist keine Themenseite: Sie hat keine Kantonszeilen, ihre Tafeln prüft der Block weiter unten.
      const sprache = SPRACHEN.find(x => s.startsWith(x[1] + '/thema/') && s !== x[1] + '/thema/');
      if (s === (SPRACHEN.find(x => x[1] && s.startsWith(x[1] + '/')) || SPRACHEN[0])[1] + '/') {
        const st = await page.evaluate(() => ({ kantone: document.querySelectorAll('.raster a').length, themen: document.querySelectorAll('.topics:not(.vg-start) a').length, gemeinden: document.querySelectorAll('.index a').length, kacheln: document.querySelectorAll('nav.kacheln a').length, tabellen: document.querySelectorAll('table').length }));
        const sp0 = SPRACHEN.find(x => x[1] + '/' === s);
        const sollT = THEMEN_LISTE.filter(t => themaDa(t, sp0[2])).length;
        // Umbau vom 18.12.2026: Die lange Gemeindeliste liegt auf /gemeinden/, die Startseite führt vier Kacheln (Orte, Themen, Vergleichen, Karte)
        if (st.kantone !== 26 || st.themen !== sollT || st.gemeinden || st.kacheln < 2 || st.tabellen) fehler.push(`${wo}: Startseite mit ${st.kantone} Kantonstafeln, ${st.themen} Thementafeln, ${st.gemeinden} Links einer Gemeindeliste, ${st.kacheln} Kacheln, ${st.tabellen} Tabellen (soll: 26, ${sollT}, 0, mindestens 2, 0)`);
        if (!await page.evaluate(() => !!document.getElementById('vergleich') && !!document.getElementById('orte') && !!document.getElementById('gemeinden'))) fehler.push(`${wo}: Anker #vergleich, #orte oder #gemeinden fehlt auf der Startseite`);
      }
      // /gemeinden/: jede Gemeinde mit Seite in dieser Sprache steht einmal in der Liste, A-Z-Leiste und Kantonsfilter führen auf Ziele,
      // der Filter über die Adresse (#ag) zeigt nur diesen Kanton und lässt sich wieder aufheben.
      const gmSeite = /^(\/fr-ch|\/it-ch|\/en)?\/gemeinden\/$/.exec(s);
      if (gmSeite) {
        const pre = gmSeite[1] || '';
        const soll = new Set(seiten.filter(x => new RegExp('^' + pre + '/[a-z]{2}/[a-z0-9-]+/$').test(x) && !/^\/en\//.test(x.slice(pre.length))).map(x => x.slice(pre.length))).size;
        const gm = await page.evaluate(() => ({ links: [...document.querySelectorAll('.gm-gruppe li a')].map(a => a.getAttribute('href')), az: [...document.querySelectorAll('.az a')].map(a => a.getAttribute('href').slice(1)), chips: [...document.querySelectorAll('.gm-kt[data-kt]:not(.gm-alle)')].map(a => a.getAttribute('data-kt')), suche: !!document.getElementById('ortssuche'), lis: [...document.querySelectorAll('.gm-gruppe li')].map(l => l.getAttribute('data-kt')) }));
        if (new Set(gm.links).size !== gm.links.length) fehler.push(`${wo}: Gemeinde doppelt in der Liste`);
        if (!gm.links.length || gm.links.length < Math.min(soll, 1)) fehler.push(`${wo}: Liste ohne Gemeinden`);
        if (pre === '' && gm.links.length !== soll) fehler.push(`${wo}: ${gm.links.length} Gemeinden in der Liste, ${soll} Seiten in der Sitemap`);
        if (!gm.az.length || gm.az.some(i => !i.startsWith('b-'))) fehler.push(`${wo}: Buchstabenleiste ohne Ziele`);
        if (!gm.suche) fehler.push(`${wo}: Suchfeld fehlt`);
        if (gm.chips.length < 20) fehler.push(`${wo}: nur ${gm.chips.length} Kantonstafeln`);
        if (breite === 390) {
          const kt = gm.chips.includes('ag') ? 'ag' : gm.chips[0], erwartet = gm.lis.filter(x => x === kt).length;
          await page.goto(basis + s + '#' + kt, { waitUntil: 'load' });
          let n = await page.evaluate(() => [...document.querySelectorAll('.gm-gruppe li')].filter(l => !l.hidden).length);
          if (n !== erwartet) fehler.push(`${wo}: Filter #${kt} zeigt ${n} statt ${erwartet} Gemeinden`);
          await page.click(`.gm-kt[data-kt="${gm.chips.find(c => c !== kt)}"]`);
          await page.waitForTimeout(100);
          n = await page.evaluate(() => ({ n: [...document.querySelectorAll('.gm-gruppe li')].filter(l => !l.hidden).length, h: location.hash }));
          if (n.n !== gm.lis.filter(x => x === n.h.slice(1)).length || !n.h) fehler.push(`${wo}: Klick auf Kantonstafel setzt den Filter nicht (${JSON.stringify(n)})`);
          await page.click('.gm-alle');
          await page.waitForTimeout(100);
          n = await page.evaluate(() => [...document.querySelectorAll('.gm-gruppe li')].filter(l => !l.hidden).length);
          if (n !== gm.lis.length) fehler.push(`${wo}: «Alle Kantone» zeigt ${n} statt ${gm.lis.length} Gemeinden`);
        }
      }
      // /thema/: Übersicht mit einer Tafel je Themenseite der Sprache
      const thSeite = /^(\/fr-ch|\/it-ch|\/en)?\/thema\/$/.exec(s);
      if (thSeite) {
        const sp1 = SPRACHEN.find(x => x[1] === (thSeite[1] || ''));
        const sollT = THEMEN_LISTE.filter(t => themaDa(t, sp1[2])).length;
        const n = await page.evaluate(() => document.querySelectorAll('main .topics a.topic').length);
        if (n !== sollT) fehler.push(`${wo}: Themenübersicht mit ${n} Tafeln statt ${sollT}`);
      }
      const kt = s.match(/^(\/fr-ch|\/it-ch|\/en)?\/([a-z]{2})\/$/);
      if (kt) {
        const dir = SPRACHEN.find(x => x[1] === (kt[1] || ''))[2];
        if (fs.existsSync(path.join(ROOT, ...dir, 'kantone', kt[2] + '.json'))) {
          for (const feld of FELDER) {
            const soll = lies(...dir, 'kantone', kt[2] + '.json')[feld] ? 1 : 0;
            const ist = await page.evaluate(f => document.querySelectorAll(`[data-${f}]`).length, feld);
            // Nebenthema: eine Zeile zum Aufklappen (details#<feld>) im Abschnitt #mehr, zu beim Laden
            const abschnitt = await page.evaluate(f => { const d = document.querySelectorAll(`section#mehr details.fold#${f}`); return d.length === 1 && !d[0].open && !!d[0].querySelector('summary .fold-k') && !!d[0].querySelector('.src a'); }, feld);
            if (ist !== soll || abschnitt !== !!soll) fehler.push(`${wo}: ${ist} Abschnitte «${feld}» (als Zeile in #mehr: ${abschnitt}), die Datei verlangt ${soll}`);
          }
          {
            const hatFeld = FELDER.some(f => lies(...dir, 'kantone', kt[2] + '.json')[f]);
            const m = await page.evaluate(() => ({ abschnitt: document.querySelectorAll('section#mehr').length, sprung: !!document.querySelector('nav.sprung a[href="#mehr"]') }));
            if (m.abschnitt !== (hatFeld ? 1 : 0) || m.sprung !== hatFeld) fehler.push(`${wo}: Abschnitt #mehr (${m.abschnitt}) oder sein Eintrag in der Sprungleiste (${m.sprung}) stimmt nicht, Felder: ${hatFeld}`);
          }
          // Zwei Kantone vergleichen: genau ein Link auf /vergleich/#<kt> in derselben Sprache, wenn es die Seite gibt
          const vgSoll = seiten.includes(`${kt[1] || ''}/vergleich/`) ? 1 : 0;
          const vgIst = await page.evaluate(h => document.querySelectorAll(`a[href="${h}"]`).length, `${kt[1] || ''}/vergleich/#${kt[2]}`);
          const vgAlle = await page.evaluate(() => document.querySelectorAll('main a[href*="/vergleich/"]').length);  // ohne den Menüpunkt «Vergleichen» in der Kopfzeile
          if (vgIst !== vgSoll || vgAlle !== vgSoll) fehler.push(`${wo}: ${vgIst} Links auf den Vergleich mit diesem Kanton (alle: ${vgAlle}), soll ${vgSoll}`);
          const sollD = lies(...dir, 'kantone', kt[2] + '.json').durchsicht ? 1 : 0;
          const istD = await page.evaluate(() => document.querySelectorAll('[data-durchsicht]').length);
          if (istD !== sollD) fehler.push(`${wo}: ${istD} Hinweise «durchsicht», die Datei verlangt ${sollD}`);
          // «Neu einen Hund»: genau ein Abschnitt mit sechs Schritten, jeder Link führt auf eine id, die es genau einmal gibt
          const nh = await page.evaluate(() => {
            const a = document.querySelectorAll('#neuer-hund');
            const links = a.length ? [...a[0].querySelectorAll('ol > li a[href^="#"]')].map(x => x.getAttribute('href').slice(1)) : [];
            return { abschnitte: a.length, schritte: a.length ? a[0].querySelectorAll('ol > li').length : 0,
                     ohneZiel: links.filter(i => document.querySelectorAll('[id="' + i + '"]').length !== 1), links: links.length };
          });
          if (nh.abschnitte !== 1 || nh.schritte !== 6 || nh.links !== 6) fehler.push(`${wo}: «Neu einen Hund» mit ${nh.abschnitte} Abschnitten, ${nh.schritte} Schritten und ${nh.links} Links (soll: 1, 6, 6)`);
          for (const i of nh.ohneZiel) fehler.push(`${wo}: «Neu einen Hund» verlinkt #${i}, das es nicht genau einmal gibt`);
        }
      }
      // Kantonsseite und Seite des Bundes: genau eine Sprungleiste mit mindestens drei Links, jedes Ziel genau einmal,
      // und die Übersicht vor den Karten (Kanton: sechs Zeilen, Bund: eine je Karte). Andere Seiten haben keine Sprungleiste.
      const istKt = kt && fs.existsSync(path.join(ROOT, ...SPRACHEN.find(x => x[1] === (kt[1] || ''))[2], 'kantone', kt[2] + '.json'));
      const istBund = /^(\/fr-ch|\/it-ch|\/en)?\/schweiz\/$/.test(s);
      const sp = await page.evaluate(() => {
        const n = document.querySelectorAll('nav.sprung');
        const links = n.length ? [...n[0].querySelectorAll('a')].map(x => x.getAttribute('href')) : [];
        const sec = document.getElementById('pflichten');
        const blick = sec ? sec.querySelector(':scope > [data-blick]') : null;
        const karten = sec ? sec.querySelector(':scope > .cards') : null;
        const folds = sec ? sec.querySelector(':scope > [data-folds]') : null;
        return { navs: n.length, links: links.length,
                 ohneZiel: links.filter(h => !h.startsWith('#') || document.querySelectorAll('[id="' + h.slice(1) + '"]').length !== 1),
                 zeilen: blick ? blick.querySelectorAll('li').length : 0,
                 karten: !!karten, zuerst: !!(blick && karten && (blick.compareDocumentPosition(karten) & Node.DOCUMENT_POSITION_FOLLOWING)),
                 kartenZahl: karten ? karten.querySelectorAll('.card').length : 0,
                 zeilenOhneZiel: blick ? [...blick.querySelectorAll('a')].map(x => x.getAttribute('href')).filter(h => document.querySelectorAll('[id="' + h.slice(1) + '"]').length !== 1) : [],
                 pflichten: folds ? [...folds.querySelectorAll(':scope > details.fold:not(.fold-umzug)')].map(d => ({ id: d.id, offen: d.open, kurz: !!d.querySelector(':scope > summary .fold-t'), quelle: !!d.querySelector('.src a') })) : [],
                 sticky: (() => { const n = document.querySelector('nav.sprung'); return n ? { fest: n.classList.contains('sprung-fest'), pos: getComputedStyle(n).position } : null; })() };
      });
      if (istKt || istBund) {
        if (sp.navs !== 1 || sp.links < 3) fehler.push(`${wo}: Sprungleiste ${sp.navs}-mal mit ${sp.links} Links (soll: 1, mindestens 3)`);
        for (const h of sp.ohneZiel) fehler.push(`${wo}: Die Sprungleiste verlinkt ${h}, das es nicht genau einmal gibt`);
        if (istBund) {
          const sollZ = sp.kartenZahl;
          if (!sp.zuerst || sp.zeilen !== sollZ || !sollZ) fehler.push(`${wo}: Übersicht vor den Karten mit ${sp.zeilen} Zeilen (soll: ${sollZ}, vor den Karten)`);
          for (const h of sp.zeilenOhneZiel) fehler.push(`${wo}: Die Übersicht verlinkt ${h}, das es nicht genau einmal gibt`);
        } else {
          // Kantonsseite: die sechs Pflichten sind Zeilen zum Aufklappen (zu beim Laden) mit Anker der Karte, Kurztext und Quelle;
          // die Sprungleiste ist fest (sticky), die ausführliche Kartenliste gibt es nicht mehr
          const soll6 = ['haftpflicht', 'kurs', 'anmeldung', 'hundesteuer', 'rassen', 'unterwegs'];
          if (sp.pflichten.map(x => x.id).join() !== soll6.join()) fehler.push(`${wo}: Pflichten als Zeilen: ${sp.pflichten.map(x => x.id).join()} statt ${soll6.join()}`);
          if (sp.pflichten.some(x => x.offen || !x.kurz || !x.quelle)) fehler.push(`${wo}: Eine Pflicht ist beim Laden offen, ohne Kurztext oder ohne Quelle`);
          if (sp.karten || sp.kartenZahl) fehler.push(`${wo}: Die ausführliche Kartenliste unter den Pflichten gibt es noch (${sp.kartenZahl} Karten)`);
          if (!sp.sticky || !sp.sticky.fest || sp.sticky.pos !== 'sticky') fehler.push(`${wo}: Die Sprungleiste der Kantonsseite ist nicht fest (position: ${sp.sticky && sp.sticky.pos})`);
        }
      } else if (sp.navs) fehler.push(`${wo}: Sprungleiste auf einer Seite, die keine haben soll`);
      const ohneH3 = await page.evaluate(() => [...document.querySelectorAll('.card')].filter(c => !c.querySelector(':scope > .card-top > h3.card-k')).length);
      if (ohneH3) fehler.push(`${wo}: ${ohneH3} Karten ohne Überschrift h3`);
      // Kantonsseite, nur schmal: Anker öffnen die Pflicht, alle Gemeindelinks stehen im HTML, ab 13 Gemeinden zeigt die Seite
      // zwölf und den Rest hinter «Alle N anzeigen», das Filterfeld erscheint mit Skript und blendet Tafeln aus, ohne Links zu entfernen.
      if (istKt && breite === 390) {
        const dirK = SPRACHEN.find(x => x[1] === (kt[1] || ''))[2];
        const bfsAlle = new Set();
        for (const [, , d2] of SPRACHEN) for (const f of ordner(...d2, 'gemeinden', kt[2])) if (f.endsWith('.json')) bfsAlle.add(lies(...d2, 'gemeinden', kt[2], f).bfs);
        const gm = await page.evaluate(() => {
          const sec = document.getElementById('gemeinden'), box = sec && sec.querySelector('[data-filter]');
          const gruppen = sec ? [...sec.querySelectorAll('[data-filter-gruppe]')] : [];
          const nach = document.getElementById('leine') && sec ? !!(document.getElementById('leine').compareDocumentPosition(sec) & Node.DOCUMENT_POSITION_FOLLOWING) : false;
          const vorPflichten = sec && document.getElementById('pflichten') ? !!(sec.compareDocumentPosition(document.getElementById('pflichten')) & Node.DOCUMENT_POSITION_FOLLOWING) : false;
          return { links: sec ? sec.querySelectorAll('a.dest').length : 0, filter: !!box, erste: gruppen.length ? gruppen[0].querySelectorAll('a.dest').length : 0,
                   rest: !!(box && box.querySelector('details[data-filter-rest]')), restOffen: !!(box && box.querySelector('details[data-filter-rest]').open),
                   feld: !!(box && box.querySelector('input[data-filter-feld]') && !box.querySelector('[data-filter-kopf]').hidden), nach, vorPflichten };
        });
        if (gm.links !== bfsAlle.size) fehler.push(`${wo}: ${gm.links} Gemeindelinks im HTML, die Daten haben ${bfsAlle.size} Gemeinden`);
        if (!gm.nach || !gm.vorPflichten) fehler.push(`${wo}: «Gemeinden im Kanton» steht nicht zwischen Leine und Pflichten`);
        if (bfsAlle.size > 12) {
          if (!gm.filter || gm.erste !== 12 || !gm.rest || gm.restOffen || !gm.feld) fehler.push(`${wo}: Gemeindeliste mit Filter: Filter ${gm.filter}, erste Gruppe ${gm.erste} (soll 12), Rest ${gm.rest}, Rest offen ${gm.restOffen}, Feld sichtbar ${gm.feld}`);
          else {
            const name = await page.evaluate(() => document.querySelector('#gemeinden [data-filter-rest] a.dest .dest-name').textContent);
            await page.fill('#gemeinden input[data-filter-feld]', name);
            const f1 = await page.evaluate(() => ({ sichtbar: [...document.querySelectorAll('#gemeinden a.dest')].filter(a => !a.hidden).length, offen: document.querySelector('#gemeinden [data-filter-rest]').open, alle: document.querySelectorAll('#gemeinden a.dest').length }));
            if (f1.sichtbar < 1 || f1.sichtbar >= f1.alle || !f1.offen || f1.alle !== gm.links) fehler.push(`${wo}: Filter «${name}»: ${f1.sichtbar} von ${f1.alle} sichtbar, Rest offen ${f1.offen}`);
            await page.fill('#gemeinden input[data-filter-feld]', 'qqqqzzzz');
            const f2 = await page.evaluate(() => ({ n: [...document.querySelectorAll('#gemeinden a.dest')].filter(a => !a.hidden).length, leer: document.querySelector('#gemeinden [data-filter-leer]').textContent.length > 0 }));
            if (f2.n !== 0 || !f2.leer) fehler.push(`${wo}: Filter ohne Treffer zeigt ${f2.n} Tafeln und ${f2.leer ? 'eine' : 'keine'} Meldung`);
            await page.fill('#gemeinden input[data-filter-feld]', '');
            const f3 = await page.evaluate(() => ({ n: [...document.querySelectorAll('#gemeinden a.dest')].filter(a => !a.hidden).length, offen: document.querySelector('#gemeinden [data-filter-rest]').open }));
            if (f3.n !== gm.links || f3.offen) fehler.push(`${wo}: Filter geleert: ${f3.n} von ${gm.links} sichtbar, Rest offen ${f3.offen} (soll zu)`);
          }
        }
        for (const id of ['haftpflicht', 'hundesteuer', 'unterwegs']) {
          await page.evaluate(i => { location.hash = '#' + i; }, id);
          await page.waitForTimeout(30);
          const o = await page.evaluate(i => { const d = document.getElementById(i); return !!d && d.tagName === 'DETAILS' && d.open; }, id);
          if (!o) fehler.push(`${wo}: Der Anker #${id} öffnet die Pflicht nicht`);
        }
      }
      // Gemeindeseite: «Auf einen Blick» mit einer Zeile je lokaler Karte (plus Freilaufzonen), jedes Ziel genau einmal.
      // Die sechs Karten des Kantons stehen in einem details, die sechs Kurzzeilen führen auf Anker der Kantonsseite.
      const gm = s.match(/^(\/fr-ch|\/it-ch|\/en)?\/([a-z]{2})\/([a-z0-9-]+)\/$/);
      if (gm) {
        const dir = SPRACHEN.find(x => x[1] === (gm[1] || ''))[2];
        const df = path.join(ROOT, ...dir, 'gemeinden', gm[2], gm[3] + '.json');
        if (fs.existsSync(df)) {
          const g = lies(...dir, 'gemeinden', gm[2], gm[3] + '.json');
          const soll = g.karten.length + (g.freilaufzonen && g.freilaufzonen.length ? 1 : 0);
          const b = await page.evaluate(() => {
            // Lokale Regeln: Zeilen zum Aufklappen (zu beim Laden), die Anker #lokal-N und #freilauf gibt es genau einmal und tragen die Zeile
            const l = document.querySelectorAll('[data-lokal] [data-folds]');
            const z = l.length ? [...l[0].querySelectorAll(':scope > details.fold')] : [];
            const kk = document.querySelectorAll('details[data-kanton-karten]');
            const kurz = kk.length ? [...kk[0].closest('section').querySelectorAll('[data-blick] li a')].map(x => x.getAttribute('href')) : [];
            return { listen: l.length, zeilen: z.length, offen: z.filter(d => d.open).length,
                     ohneZiel: z.map(d => d.id).filter(i => !i || document.querySelectorAll('[id="' + i + '"]').length !== 1),
                     ohneQuelle: z.filter(d => !d.querySelector('.src a')).length,
                     alteListe: document.querySelectorAll('.hero [data-blick]').length,
                     kk: kk.length, karten: kk.length ? kk[0].querySelectorAll('.card').length : 0, kurz };
          });
          if (b.listen !== 1 || b.zeilen !== soll) fehler.push(`${wo}: Lokale Regeln mit ${b.listen} Listen und ${b.zeilen} Zeilen (soll: 1, ${soll})`);
          if (b.offen) fehler.push(`${wo}: ${b.offen} lokale Regeln sind beim Laden offen`);
          if (b.alteListe) fehler.push(`${wo}: Die Kopfliste «Auf einen Blick» gibt es noch, sie ist mit den lokalen Regeln verschmolzen`);
          if (b.ohneQuelle) fehler.push(`${wo}: ${b.ohneQuelle} lokale Regeln ohne Quelle`);
          for (const h of b.ohneZiel) fehler.push(`${wo}: Lokale Regel ohne Anker oder Anker ${h} nicht genau einmal`);
          if (b.kk !== 1 || b.karten !== 6) fehler.push(`${wo}: Karten des Kantons: ${b.kk} details mit ${b.karten} Karten (soll: 1, 6)`);
          if (b.kurz.length !== 6) fehler.push(`${wo}: ${b.kurz.length} Kurzzeilen zum Kanton statt 6`);
          for (const h of b.kurz) {
            const [p, anker] = h.split('#'), f = datei(p);
            if (!f || !anker || !fs.readFileSync(f, 'utf8').includes(`id="${anker}"`)) fehler.push(`${wo}: Kurzzeile zum Kanton führt auf ${h}, den Anker gibt es dort nicht`);
          }
        }
      }
      // Gemeindeseite, nur schmal: der Anker #lokal-1 öffnet die Zeile, «Weitere Orte» sind zu und führen alle Links
      if (/^(\/fr-ch|\/it-ch|\/en)?\/[a-z]{2}\/[a-z0-9-]+\/$/.test(s) && breite === 390 && !istKt) {
        const o = await page.evaluate(() => { const d = document.getElementById('lokal-1'); if (!d) return null; return d.open; });
        if (o === false) {
          await page.evaluate(() => { location.hash = '#lokal-1'; });
          await page.waitForTimeout(30);
          if (!await page.evaluate(() => document.getElementById('lokal-1').open)) fehler.push(`${wo}: Der Anker #lokal-1 öffnet die lokale Regel nicht`);
        } else if (o === true) fehler.push(`${wo}: #lokal-1 ist beim Laden offen`);
        const w = await page.evaluate(() => { const d = document.querySelector('details[data-filter-rest]'); return d ? { offen: d.open, links: d.querySelectorAll('a.dest').length } : null; });
        if (w && (w.offen || !w.links)) fehler.push(`${wo}: «Weitere Orte» offen beim Laden (${w.offen}) oder ohne Links (${w.links})`);
      }
      const feldThema = sprache && FELDER.find(f => s.endsWith(`/thema/${f}/`));
      const bundThema = sprache && THEMEN_LISTE.find(t => t.bund && s.endsWith(`/thema/${t.id}/`));
      if (feldThema) {
        const soll = ordner(...sprache[2], 'kantone').filter(f => f.endsWith('.json') && lies(...sprache[2], 'kantone', f)[feldThema]).length;
        const t = await page.evaluate(f => ({ kantone: document.querySelectorAll(`details.kt-zeile[data-${f}]`).length, mitQuelle: [...document.querySelectorAll(`details.kt-zeile[data-${f}]`)].filter(x => x.querySelector('.kt-inhalt .src a') && x.querySelector('.kt-inhalt a.text-link')).length, bund: document.querySelectorAll('.card .src a').length, zuerst: !!document.querySelector('.card') && (!document.querySelector('.kt-zeile') || !!(document.querySelector('.card').compareDocumentPosition(document.querySelector('.kt-zeile')) & Node.DOCUMENT_POSITION_FOLLOWING)), tabellen: document.querySelectorAll('table').length }), feldThema);
        if (t.kantone !== soll || t.mitQuelle !== soll) fehler.push(`${wo}: ${t.kantone} Zeilen, davon ${t.mitQuelle} mit Quelle und Link, statt ${soll} (jeder Kanton mit dem Feld '${feldThema}')`);
        const sollBund = (bundVon(sprache[2]).karten || []).some(c => c.id === feldThema);
        if (sollBund && (!t.bund || !t.zuerst)) fehler.push(`${wo}: Karte des Bundes mit Quelle fehlt oder steht nicht zuoberst`);
        if (!sollBund && t.bund) fehler.push(`${wo}: zeigt eine Karte, schweiz.json hat keine mit "id": "${feldThema}"`);
        if (t.tabellen) fehler.push(`${wo}: Die Seite hat eine Tabelle`);
      } else if (bundThema) {
        // Thema nur des Bundes: so viele Karten wie der Block, jede mit Quelle, keine Zeile eines Kantons, und /schweiz/
        // derselben Sprache verlinkt die Seite
        const block = bundVon(sprache[2]).themen[bundThema.bund];
        const t = await page.evaluate(() => ({ karten: document.querySelectorAll('[data-thema-bund] .card').length, mitQuelle: [...document.querySelectorAll('[data-thema-bund] .card')].filter(c => c.querySelector('.src a')).length, zeilen: document.querySelectorAll('details.kt-zeile').length }));
        if (t.karten !== block.karten.length || t.mitQuelle !== t.karten || t.zeilen) fehler.push(`${wo}: ${t.karten} Karten, davon ${t.mitQuelle} mit Quelle, und ${t.zeilen} Zeilen von Kantonen (soll: ${block.karten.length}, alle, keine)`);
        const bundSeite = datei(sprache[1] + '/schweiz/');
        if (!bundSeite || !fs.readFileSync(bundSeite, 'utf8').includes(`href="${s}"`)) fehler.push(`${sprache[1]}/schweiz/: verlinkt ${s} nicht`);
      } else if (sprache) {
        const kantone = ordner(...sprache[2], 'kantone').filter(f => f.endsWith('.json')).map(f => f.slice(0, -5));
        const t = await page.evaluate(() => ({ zeilen: [...document.querySelectorAll('details.kt-zeile:not([data-gemeinden])')].map(x => x.id), mitQuelle: [...document.querySelectorAll('details.kt-zeile:not([data-gemeinden])')].filter(x => x.querySelector('.kt-inhalt .src a') && x.querySelector('.kt-inhalt a.text-link') && x.querySelector('summary .chip') && !x.querySelector('summary a')).length, karten: document.querySelectorAll('.card').length, tabellen: document.querySelectorAll('table').length }));
        const fehlt = kantone.filter(k => !t.zeilen.includes('kt-' + k));
        if (t.zeilen.length !== kantone.length || fehlt.length) fehler.push(`${wo}: ${t.zeilen.length} Zeilen statt ${kantone.length}, es fehlen: ${fehlt.join(', ')}`);
        if (t.mitQuelle !== kantone.length) fehler.push(`${wo}: ${kantone.length - t.mitQuelle} Zeilen ohne Quelle, Marke oder Link zur Kantonsseite, oder mit Link in der summary`);
        if (t.karten || t.tabellen) fehler.push(`${wo}: ${t.karten} Karten und ${t.tabellen} Tabellen (soll: keine)`);
      }
        // Hundesteuer nach Gemeinde (#gemeinden): ein Abschnitt, je Kanton ein Block, jeder Link auf eine bestehende Seite
        // derselben Sprache, zusammen mindestens 200 Gemeinden
        if (s.endsWith('/thema/hundesteuer/')) {
          const gs = await page.evaluate(() => ({ abschnitte: document.querySelectorAll('section#gemeinden').length, h2: (document.querySelector('section#gemeinden > .sec-head h2') || {}).textContent, bloecke: document.querySelectorAll('section#gemeinden details[data-gemeinden]').length, links: [...document.querySelectorAll('section#gemeinden details[data-gemeinden] li > a')].map(a => a.getAttribute('href')), ohneWert: [...document.querySelectorAll('section#gemeinden details[data-gemeinden] li')].filter(l => !(l.querySelector('.gem-wert') || {}).textContent).length }));
          const sollH2 = { '': 'Hundesteuer nach Gemeinde', '/fr-ch': 'Impôt sur les chiens par commune', '/it-ch': 'Imposta sui cani per Comune', '/en': 'Dog tax by municipality' }[sprache[1]];
          if (gs.abschnitte !== 1 || gs.h2 !== sollH2) fehler.push(`${wo}: ${gs.abschnitte} Abschnitte «Gemeinden», Titel «${gs.h2}» statt «${sollH2}»`);
          if (gs.links.length < 200) fehler.push(`${wo}: nur ${gs.links.length} Gemeinden in der Liste (soll: mindestens 200, in ${gs.bloecke} Blöcken)`);
          if (new Set(gs.links).size !== gs.links.length || gs.ohneWert) fehler.push(`${wo}: Gemeinden doppelt oder ohne Wert (ohne Wert: ${gs.ohneWert})`);
          for (const h of gs.links) if (!h.startsWith(sprache[1] + '/') || (!sprache[1] && /^\/(fr-ch|it-ch|en)\//.test(h)) || !seiten.includes(h)) fehler.push(`${wo}: Gemeindelink ${h} führt nicht auf eine Seite dieser Sprache`);
        }
      // Nur wo es die Zeile von Zürich gibt (eine Seite nach Feld führt nur Kantone mit dem Feld)
      if (sprache && breite === 390 && await page.$('#kt-zh')) {
        // Sprung auf einen Kanton: …/#kt-zh klappt genau diese Zeile auf
        await page.goto(basis + s + '#kt-zh', { waitUntil: 'load' });
        await page.waitForTimeout(100);
        const a = await page.evaluate(() => ({ zh: !!(document.getElementById('kt-zh') || {}).open, offen: document.querySelectorAll('details.kt-zeile[open]').length }));
        if (!a.zh || a.offen !== 1) fehler.push(`${wo}: #kt-zh klappt die Zeile von Zürich nicht auf (offen: ${a.offen})`);
      }
      if (s === fotoSeite && fotoDatei && breite === Number(fotoBreite || 390)) await page.screenshot({ path: fotoDatei, fullPage: true });
      await page.close();
    }
    await ctx.close();
  }

  // hreflang in beide Richtungen: Nennt Seite A die Seite B, muss B auch A nennen, mit der richtigen Sprache.
  for (const [s, alt] of Object.entries(alternativen)) {
    for (const [l, ziel] of alt) {
      if (l !== sollLang(ziel)) fehler.push(`${s}: hreflang ${l} zeigt auf ${ziel} (dort gilt ${sollLang(ziel)})`);
      if (ziel !== s && !(alternativen[ziel] || []).some(a => a[1] === s)) fehler.push(`${s}: hreflang nennt ${ziel}, aber nicht umgekehrt`);
    }
  }

  // Ortssuche: Die Erwartungen kommen aus den Daten, damit der Test mit jedem neuen Kanton weiter stimmt.
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });

  // Karte der Hundezonen
  const LEER = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP48OHDfwAJMQPcbdP1VQAAAABJRU5ErkJggg==', 'base64');
  const KACHELN = 'https://wmts.geo.admin.ch/';
  const ADRESSSUCHE = 'https://api3.geo.admin.ch/rest/services/api/SearchServer';
  const GASSIKARTE = /^(\/(fr-ch|it-ch|en))?\/karte\/$/;  // Gassi-Karte der Schweiz: eigene Prüfung weiter unten
  for (const s of seiten.filter(x => x.endsWith('/karte/') && !GASSIKARTE.test(x))) {
    const p = await ctx.newPage();
    const fremd = [];
    p.on('pageerror', err => fehler.push(`${s}: Skriptfehler in der Karte: ` + err.message));
    p.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremd.push(r.url()); });
    await p.route(KACHELN + '**', r => r.fulfill({ status: 200, contentType: 'image/png', body: LEER }));
    await p.goto(basis + s, { waitUntil: 'load' });
    if (fremd.length) fehler.push(`${s}: ruft vor dem Klick auf «Karte laden» fremde Adressen ab: ${fremd[0]}`);
    const quelle = await p.getAttribute('[data-karte]', 'data-daten');
    const zonen = datei(quelle) ? JSON.parse(fs.readFileSync(datei(quelle), 'utf8')).zonen : [];
    const soll = zonen.length || -1;
    if (soll < 1) fehler.push(`${s}: Die Flächen fehlen (${quelle})`);
    // Liste aller Flächen unter der Karte: ohne Karte benutzbar, nach Art gruppiert und zu, mit Suchfeld und Wahl der Art
    if (soll > 0) {
      const sichtbar = () => p.$$eval('[data-zl-liste] li[data-i]', xs => xs.filter(x => x.getClientRects().length).map(x => Number(x.getAttribute('data-i'))));
      const zl = await p.evaluate(() => {
        const gr = [...document.querySelectorAll('[data-zl-gruppe]')];
        return { eintraege: document.querySelectorAll('[data-zl-liste] li[data-i]').length, offen: gr.filter(d => d.open).length,
                 summe: gr.reduce((a, d) => a + Number((d.querySelector('summary').textContent.match(/\d+/) || [0])[0]), 0),
                 zeilen: gr.reduce((a, d) => a + d.querySelectorAll('li[data-i]').length, 0), status: document.getElementById('zl-status').textContent.trim(),
                 wahl: !document.querySelector('[data-zonenliste]').hidden, zeige: document.querySelectorAll('.zl-zeige').length };
      });
      if (zl.eintraege !== soll) fehler.push(`${s}: Die Liste der Flächen hat ${zl.eintraege} Einträge, die Geodatei ${soll}`);
      if (zl.summe !== soll || zl.zeilen !== soll) fehler.push(`${s}: Die Zahlen der Gruppen ergeben ${zl.summe} (Einträge ${zl.zeilen}), soll ${soll}`);
      if (zl.offen) fehler.push(`${s}: ${zl.offen} Gruppen der Liste sind beim Laden offen`);
      if (!zl.wahl || !zl.status) fehler.push(`${s}: Suchfeld oder Statuszeile der Liste fehlen`);
      if (zl.zeige) fehler.push(`${s}: Die Liste zeigt «Auf der Karte zeigen» vor dem Laden der Karte`);
      const freiSoll = zonen.map((z, i) => z.z === 7 ? i : -1).filter(i => i >= 0);
      await p.click('[data-zl-art="frei"]');
      const nurFrei = await sichtbar();
      if (nurFrei.join() !== freiSoll.join() || (await p.getAttribute('[data-zl-art="frei"]', 'aria-pressed')) !== 'true') fehler.push(`${s}: Die Wahl «Freilauf» zeigt ${nurFrei.length} Flächen, soll ${freiSoll.length}`);
      await p.click('[data-zl-art="frei"]');
      const zurueck = await p.evaluate(() => ({ offen: [...document.querySelectorAll('[data-zl-gruppe]')].filter(d => d.open || d.hidden).length, gedrueckt: document.querySelector('[data-zl-art="frei"]').getAttribute('aria-pressed') }));
      if (zurueck.offen || zurueck.gedrueckt !== 'false') fehler.push(`${s}: Der zweite Druck auf «Freilauf» führt nicht zurück`);
      const ziel = zonen.findIndex(z => z.z === 1 && z.n);
      await p.fill('#zonensuche', zonen[ziel].n);
      if (!(await sichtbar()).includes(ziel)) fehler.push(`${s}: Die Suche nach «${zonen[ziel].n}» findet ihren Eintrag nicht`);
      // Mit Suchwort nennen die sichtbaren Gruppenzeilen die Treffer: zusammen die Zahl der Statuszeile
      await p.fill('#zonensuche', 'park');
      const zz = await p.evaluate(() => ({ gruppen: [...document.querySelectorAll('[data-zl-gruppe]')].filter(d => !d.hidden).reduce((a, d) => a + Number((d.querySelector('summary').textContent.match(/\d+/) || [0])[0]), 0),
                                           status: Number((document.getElementById('zl-status').textContent.match(/\d+/) || [-1])[0]) }));
      if (zz.gruppen !== zz.status) fehler.push(`${s}: Mit Suchwort ergeben die Gruppenzeilen ${zz.gruppen}, die Statuszeile nennt ${zz.status}`);
      await p.fill('#zonensuche', 'qqqq');
      if ((await sichtbar()).length || !(await p.textContent('#zl-status')).trim()) fehler.push(`${s}: Die Suche nach «qqqq» findet Flächen oder sagt nichts`);
      await p.fill('#zonensuche', '');
      if (fremd.length) fehler.push(`${s}: ruft nach Suche und Wahl in der Liste fremde Adressen ab: ${fremd[0]}`);
      if (await p.$('.karte-blatt')) fehler.push(`${s}: Die Liste hat die Karte geladen`);
    }
    if (await p.isHidden('[data-karte-laden]')) fehler.push(`${s}: Der Knopf «Karte laden» ist nicht sichtbar`);
    else {
      await p.click('[data-karte-laden]');
      await p.waitForSelector('[data-karte][data-stand="bereit"]', { timeout: 15000 }).catch(() => {});
      const k = await p.evaluate(() => ({
        stand: document.querySelector('[data-karte]').getAttribute('data-stand'),
        flaechen: Number(document.querySelector('[data-karte]').getAttribute('data-flaechen')),
        blatt: !!document.querySelector('.karte-blatt.leaflet-container canvas'),
        startWeg: document.querySelector('[data-karte-start]').hidden,
        ort: !document.querySelector('[data-karte-ort]').parentNode.hidden,
        status: document.querySelector('[data-karte-status]').textContent.trim(),
        ueberlauf: document.documentElement.scrollWidth - window.innerWidth
      }));
      if (k.stand !== 'bereit' || !k.blatt || !k.startWeg || !k.ort || !k.status) fehler.push(`${s}: Die Karte wird nach dem Klick nicht fertig (Stand ${k.stand})`);
      if (k.flaechen !== soll) fehler.push(`${s}: ${k.flaechen} Flächen auf der Karte, zonen.json hat ${soll}`);
      if (k.ueberlauf > 0) fehler.push(`${s}: läuft mit geladener Karte seitlich über (${k.ueberlauf}px)`);
      const andere = fremd.filter(u => !u.startsWith(KACHELN));
      if (andere.length) fehler.push(`${s}: Die Karte ruft ausser den Kartenbildern von swisstopo noch ab: ${andere[0]}`);
      if (!fremd.some(u => u.startsWith(KACHELN))) fehler.push(`${s}: Die Karte hat keine Kartenbilder angefordert`);
      // Der Punkt einer Freilaufzone liegt über den Flächen: Ein Tipp darauf holt die Zone heran und nennt sie.
      const frei = zonen.find(z => z.z === 7);
      if (frei && k.stand === 'bereit') {
        await p.locator('.karte-blatt').scrollIntoViewIfNeeded();
        const wo = await p.evaluate(z => {
          let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
          for (const teil of z.g) for (const r of teil) {
            let x = r[0], y = r[1];
            for (let i = 0; i < r.length; i += 2) { if (i) { x += r[i]; y += r[i + 1]; } a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); }
          }
          const q = document.querySelector('[data-karte]')._karte.latLngToContainerPoint([(c + d) / 2e5, (a + b) / 2e5]);
          const f = document.querySelector('.karte-blatt').getBoundingClientRect();
          return { x: f.left + q.x, y: f.top + q.y };
        }, frei);
        await p.mouse.click(wo.x, wo.y);
        await p.waitForFunction(() => document.querySelector('[data-karte]')._karte.getZoom() >= 15, null, { timeout: 5000 }).catch(() => {});
        const nach = await p.evaluate(() => ({ zoom: document.querySelector('[data-karte]')._karte.getZoom(), info: document.querySelector('[data-karte-info]').hidden ? '' : document.querySelector('[data-karte-info]').textContent }));
        if (nach.zoom < 15 || !nach.info.includes(frei.n)) fehler.push(`${s}: Ein Tipp auf den Punkt der Freilaufzone «${frei.n}» holt sie nicht heran (Zoom ${nach.zoom})`);
      }
      // Überlappen sich Flächen, nennt ein Tipp die strengste: An beiden Punkten liegt eine Leinenpflicht über einem Hundeverbot
      if (k.stand === 'bereit' && s.endsWith('/zh/zuerich/karte/')) {
        const T = JSON.parse(await p.getAttribute('[data-karte]', 'data-texte'));
        for (const [lat, lng, name] of [[47.379713, 8.513575, 'Bullingerhof'], [47.402411, 8.592179, 'Heerenschürli Sportanlage Umgebung']]) {
          await p.locator('.karte-blatt').scrollIntoViewIfNeeded();
          const wo = await p.evaluate(([a, b]) => {
            const karte = document.querySelector('[data-karte]')._karte;
            karte.setView([a, b], 18, { animate: false });
            const q = karte.latLngToContainerPoint([a, b]), f = document.querySelector('.karte-blatt').getBoundingClientRect();
            return { x: f.left + q.x, y: f.top + q.y };
          }, [lat, lng]);
          await p.mouse.click(wo.x, wo.y);
          await p.waitForFunction(() => !document.querySelector('[data-karte-info]').hidden, null, { timeout: 5000 }).catch(() => {});
          const z = await p.evaluate(() => { const x = document.querySelector('[data-karte-info]'); return x.hidden ? null : [x.querySelector('h3').textContent, x.querySelector('p').textContent]; });
          if (!z || z[0] !== name || z[1] !== T.zone['1']) fehler.push(`${s}: Ein Tipp bei ${lat}, ${lng} zeigt «${z ? z.join(': ') : 'nichts'}» statt «${name}: ${T.zone['1']}»`);
        }
      }
      // Nach dem Laden hat jeder Eintrag der Liste «Auf der Karte zeigen»: Der Knopf zeigt die Fläche an
      const zlZeige = await p.$$eval('.zl-zeige', xs => xs.length);
      if (zlZeige !== soll) fehler.push(`${s}: ${zlZeige} Knöpfe «Auf der Karte zeigen» in der Liste, soll ${soll}`);
      const zlZiel = zonen.findIndex(z => z.z !== 7 && z.n);
      if (zlZeige && zlZiel >= 0) {
        await p.fill('#zonensuche', zonen[zlZiel].n);
        await p.click(`[data-zl-liste] li[data-i="${zlZiel}"] .zl-zeige`);
        await p.waitForFunction(n => { const x = document.querySelector('[data-karte-info]'); return !x.hidden && x.textContent.includes(n); }, zonen[zlZiel].n, { timeout: 5000 }).catch(() => {});
        const zlInfo = await p.$eval('[data-karte-info]', x => x.hidden ? '' : x.textContent);
        if (!zlInfo.includes(zonen[zlZiel].n)) fehler.push(`${s}: «Auf der Karte zeigen» bei «${zonen[zlZiel].n}» zeigt die Fläche nicht an`);
        await p.fill('#zonensuche', '');
      }
      const knoepfe = await p.$$('.plates [data-karte-zeige]');
      if (!knoepfe.length) fehler.push(`${s}: Die Liste der Freilaufzonen fehlt`);
      else {
        const zweite = knoepfe[Math.min(1, knoepfe.length - 1)];
        const name = (await zweite.textContent()).trim();
        await zweite.click();
        await p.waitForFunction(n => { const x = document.querySelector('[data-karte-info]'); return !x.hidden && x.textContent.includes(n); }, name, { timeout: 5000 }).catch(() => {});
        const info = await p.$eval('[data-karte-info]', x => x.hidden ? '' : x.textContent);
        if (!name || !info.includes(name)) fehler.push(`${s}: Ein Tipp auf «${name}» in der Liste zeigt die Zone nicht an`);
      }
    }
    await p.close();
  }
  // Gassi-Karte der Schweiz (/karte/ je Sprache): vor dem Klick nichts Fremdes, danach nur wmts.geo.admin.ch.
  // Die Suche nach Lyss setzt das Kreuz dorthin, und die Regeln darunter nennen Lyss und führen auf die Seite der Gemeinde.
  // «Meinen Standort zeigen» mit Standort in Lyss nennt «An deinem Standort».
  for (const s of seiten.filter(x => GASSIKARTE.test(x))) {
    const pre = s.replace(/\/karte\/$/, '');
    const gctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, geolocation: { latitude: 47.074, longitude: 7.306 }, permissions: ['geolocation'] });
    const p = await gctx.newPage();
    const fremd = [];
    p.on('pageerror', err => fehler.push(`${s}: Skriptfehler in der Gassi-Karte: ` + err.message));
    p.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremd.push(r.url()); });
    await p.route(KACHELN + '**', r => r.fulfill({ status: 200, contentType: 'image/png', body: LEER }));
    await p.goto(basis + s, { waitUntil: 'load' });
    if (fremd.length) fehler.push(`${s}: ruft vor dem Klick auf «Karte laden» fremde Adressen ab: ${fremd[0]}`);
    if (!(await p.$('[data-gk-panel]')) || await p.isHidden('[data-gk-laden]')) { fehler.push(`${s}: Gassi-Karte oder Knopf «Karte laden» fehlt`); await gctx.close(); continue; }
    await p.click('[data-gk-laden]');
    await p.waitForSelector('[data-gk][data-stand="bereit"]', { timeout: 15000 }).catch(() => {});
    const st = await p.evaluate(() => ({ stand: document.querySelector('[data-gk]').getAttribute('data-stand'), panel: !document.querySelector('[data-gk-panel]').hidden,
                                         ueberlauf: document.documentElement.scrollWidth - window.innerWidth }));
    if (st.stand !== 'bereit' || !st.panel) fehler.push(`${s}: Die Gassi-Karte wird nach dem Klick nicht fertig (Stand ${st.stand})`);
    if (st.ueberlauf > 0) fehler.push(`${s}: läuft mit geladener Karte seitlich über (${st.ueberlauf}px)`);
    await p.fill('#gk-ort', 'Lyss');
    await p.click('.gk-treffer-k');
    await p.waitForFunction(() => (document.querySelector('.gk-kopf h3') || {}).textContent === 'Lyss (BE)', null, { timeout: 8000 }).catch(() => {});
    const ly = await p.evaluate(() => ({ h: (document.querySelector('.gk-kopf h3') || {}).textContent, links: [...document.querySelectorAll('[data-gk-panel] a')].map(a => a.getAttribute('href')) }));
    if (ly.h !== 'Lyss (BE)') fehler.push(`${s}: Die Suche nach Lyss zeigt «${ly.h}»`);
    if (!ly.links.includes(`${pre}/be/lyss/`) || !ly.links.includes(`${pre}/be/`)) fehler.push(`${s}: Die Regeln bei Lyss führen nicht auf ${pre}/be/lyss/ und ${pre}/be/: ${ly.links.join(' ')}`);
    await p.click('[data-gk-ort]');
    await p.waitForFunction(() => /./.test((document.querySelector('.gk-wo') || {}).textContent) && document.querySelector('[data-gk-ort]').getAttribute('aria-pressed') === 'true', null, { timeout: 8000 }).catch(() => {});
    await p.waitForTimeout(800);
    const amOrt = await p.evaluate(() => [document.querySelector('.gk-wo').textContent, JSON.parse(document.querySelector('[data-gk]').getAttribute('data-texte')).hier_ort]);
    if (amOrt[0] !== amOrt[1]) fehler.push(`${s}: Mit Standort in Lyss steht «${amOrt[0]}» statt «${amOrt[1]}»`);
    // Gassi-Planer (nur mit wegnetz/index.json): Rundgang von 3 km bei Lyss, Ergebnis zwischen 2 und 5 km
    if (fs.existsSync(path.join(ROOT, 'wegnetz', 'index.json'))) {
      if (await p.isHidden('[data-gp]')) fehler.push(`${s}: Der Gassi-Planer erscheint nach dem Laden der Karte nicht`);
      else {
        await p.evaluate(() => { document.querySelector('[data-gk]')._karte.setView([47.074, 7.306], 15, { animate: false }); });
        await p.fill('#gp-distanz', '3');
        await p.click('[data-gp-planen]');
        await p.waitForFunction(() => document.querySelector('[data-gp]').hasAttribute('data-gp-km'), null, { timeout: 20000 }).catch(() => {});
        const m = Number(await p.getAttribute('[data-gp]', 'data-gp-km'));
        if (!(m >= 2000 && m <= 5000)) fehler.push(`${s}: Der Gassi-Planer plant bei Lyss für 3 km eine Route von ${m} m`);
        // Startadresse und gemerkter Start: Die Adresssuche von geo.admin.ch ist hier nachgestellt (eine Adresse in Lyss)
        await p.route(ADRESSSUCHE + '**', r => r.fulfill({ status: 200, contentType: 'application/json',
          body: JSON.stringify({ results: [{ attrs: { label: 'Bahnhofstrasse 1 <b>3250 Lyss</b>', lat: 47.0748, lon: 7.30628 } }] }) }));
        await p.evaluate(() => { document.querySelector('[data-gk]')._karte.setView([46.95, 7.44], 13, { animate: false }); });
        await p.fill('#gp-adresse', 'Bahnhofstrasse 1 Lyss');
        await p.click('[data-gp-adresse-form] button[type=submit]');
        await p.waitForSelector('[data-gp-adressen] button', { timeout: 5000 }).catch(() => {});
        const adr = await p.$$eval('[data-gp-adressen] button', xs => xs.map(x => x.textContent));
        if (adr[0] !== 'Bahnhofstrasse 1 3250 Lyss') fehler.push(`${s}: Die Adresssuche zeigt «${adr.join(' / ')}» statt «Bahnhofstrasse 1 3250 Lyss»`);
        else {
          await p.click('[data-gp-adressen] button');
          const mitte = await p.evaluate(() => { const c = document.querySelector('[data-gk]')._karte.getCenter(); return [c.lat, c.lng]; });
          if (Math.abs(mitte[0] - 47.0748) > 0.001 || Math.abs(mitte[1] - 7.30628) > 0.001) fehler.push(`${s}: Die gewählte Adresse setzt die Karte nicht auf die Adresse (${mitte})`);
          if (await p.isHidden('[data-gp-merken]')) fehler.push(`${s}: Nach der Adresse fehlt der Knopf «Start merken»`);
          else {
            await p.click('[data-gp-merken]');
            const fav = await p.evaluate(() => [JSON.parse(localStorage.getItem('gk-start') || '[]'), [...document.querySelectorAll('[data-gp-fav-liste] button')].map(x => x.textContent)]);
            if (!fav[0].length || fav[0][0].n !== 'Bahnhofstrasse 1 3250 Lyss' || fav[1][0] !== 'Bahnhofstrasse 1 3250 Lyss') fehler.push(`${s}: Der gemerkte Start fehlt im Browser oder in der Liste: ${JSON.stringify(fav)}`);
            await p.evaluate(() => localStorage.removeItem('gk-start'));
          }
        }
      }
    }
    // Hundezonen der Stadt Zürich: Liegt das Kreuz in zwei Flächen, nennt die Karte die strengste. An beiden Punkten
    // überlappt eine Leinenpflicht (Bullingerhof, GZ Hirzenbach) ein Hundeverbot, die Stadt führt das Verbot zuletzt.
    if (await p.$('[data-gk-ebene="zonen"]')) {
      await p.evaluate(() => { const k = document.querySelector('[data-gk-ebene="zonen"]'); if (!k.checked) k.click(); });
      const T = JSON.parse(await p.getAttribute('[data-gk]', 'data-texte'));
      for (const [lat, lng, name] of [[47.379713, 8.513575, 'Bullingerhof'], [47.402411, 8.592179, 'Heerenschürli Sportanlage Umgebung']]) {
        await p.evaluate(([a, b]) => { document.querySelector('[data-gk]')._karte.setView([a, b], 17, { animate: false }); }, [lat, lng]);
        await p.waitForFunction(([h, n]) => { const b = [...document.querySelectorAll('[data-gk-panel] .gk-block')].find(x => (x.querySelector('h4') || {}).textContent === h);
                                              return b && b.querySelector('.gk-gross').textContent === n; }, [T.zone_h, name], { timeout: 10000 }).catch(() => {});
        const z = await p.evaluate(h => { const b = [...document.querySelectorAll('[data-gk-panel] .gk-block')].find(x => (x.querySelector('h4') || {}).textContent === h);
                                          return b ? [b.querySelector('.gk-gross').textContent, b.querySelectorAll('p')[1].textContent] : null; }, T.zone_h);
        if (!z || z[0] !== name || z[1] !== T.zone['1']) fehler.push(`${s}: Bei ${lat}, ${lng} nennt die Karte «${z ? z.join(': ') : 'keine Zone'}» statt «${name}: ${T.zone['1']}»`);
      }
    } else fehler.push(`${s}: Die Ebene «Hundezonen der Stadt Zürich» fehlt`);
    const andere = fremd.filter(u => !u.startsWith(KACHELN) && !u.startsWith(ADRESSSUCHE));  // Adresssuche nur nach «Suchen», hier nachgestellt
    if (andere.length) fehler.push(`${s}: Die Gassi-Karte ruft ausser wmts.geo.admin.ch noch ab: ${andere[0]}`);
    if (!fremd.some(u => u.startsWith(KACHELN))) fehler.push(`${s}: Die Gassi-Karte hat keine Kartenbilder angefordert`);
    await gctx.close();
  }
  const orte = lies('data', 'orte.json');
  // Kantone und Gemeinden aller Sprachen. Die deutsche Startseite führt auf die deutsche Fassung, sonst auf die nächste.
  const kantonSeite = {}, eigene = [];
  for (const [l, pre, dir] of SPRACHEN) {
    for (const f of ordner(...dir, 'kantone')) if (f.endsWith('.json') && !kantonSeite[f.slice(0, -5)]) kantonSeite[f.slice(0, -5)] = `${pre}/${f.slice(0, -5)}/`;
    for (const kt of ordner(...dir, 'gemeinden')) {
      for (const f of ordner(...dir, 'gemeinden', kt)) if (f.endsWith('.json')) eigene.push({ ...lies(...dir, 'gemeinden', kt, f), l, pre });
    }
  }
  const erfasst = Object.keys(kantonSeite);
  const start = await ctx.newPage();
  start.on('pageerror', err => fehler.push('Suche: Skriptfehler: ' + err.message));
  const fremdSuche = [];
  start.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremdSuche.push(r.url()); });
  await start.goto(basis + '/');
  if (await start.isHidden('#ortssuche')) fehler.push('/: Das Suchfeld ist nicht sichtbar');
  async function such(text) {
    await start.fill('#ortssuche', String(text));
    await start.waitForSelector('[data-suche][data-stand="bereit"]', { timeout: 8000 }).catch(() => {});
    return start.$$eval('#treffer a', xs => xs.map(x => ({ text: x.textContent, href: x.getAttribute('href') })));
  }
  async function hinweis(adresse) {
    const p = await ctx.newPage();
    let dialog = false;
    p.on('dialog', d => { dialog = true; d.dismiss(); });
    await p.goto(basis + adresse);
    const h = await p.$eval('[data-ort-hinweis]', x => ({ sichtbar: !x.hidden, text: x.textContent, kinder: [...x.children].map(c => c.tagName).join(',') }));
    await p.close();
    return { ...h, dialog };
  }

  // 1. Gemeinde mit eigener Seite: über den Namen und über die Postleitzahl
  if (eigene.length) {
    const g = eigene[0], soll = `/${g.kanton}/${g.id}/`;
    const name = orte.gemeinden.find(x => x[0] === g.bfs)[1], plz = orte.orte.find(x => x[2] === g.bfs)[1];
    if (!(await such(name)).some(x => x.href === soll)) fehler.push(`Suche: «${name}» führt nicht auf ${soll}`);
    if (!(await such(plz)).some(x => x.href === soll)) fehler.push(`Suche: Postleitzahl ${plz} führt nicht auf ${soll}`);
    // Eingabetaste öffnet den ersten Treffer
    const erste = (await such(name))[0];
    await start.press('#ortssuche', 'Enter');
    await start.waitForURL(u => u.pathname !== '/', { timeout: 5000 }).catch(() => {});
    if (erste && new URL(start.url()).pathname !== erste.href.split('#')[0]) fehler.push(`Suche: Eingabetaste öffnet nicht den ersten Treffer (${erste.href})`);
    await start.goto(basis + '/');
  }
  // 2. Ort in einem erfassten Kanton ohne eigene Seite: Kantonsseite mit Hinweis zum Ort
  const mitSeite = new Set(eigene.map(g => g.bfs));
  const o2 = orte.gemeinden.find(x => erfasst.includes(x[2]) && !mitSeite.has(x[0]));
  if (o2) {
    const t = (await such(o2[1])).find(x => x.href.startsWith(`${kantonSeite[o2[2]]}#ort=`));
    if (!t) fehler.push(`Suche: «${o2[1]}» führt nicht auf die Seite des Kantons ${o2[2].toUpperCase()}`);
    else {
      const h = await hinweis(t.href);
      if (!h.sichtbar || !h.text.includes(o2[1])) fehler.push(`${t.href}: Hinweis zum Ort fehlt`);
    }
    // Ein Ortsname aus der Adresse darf nie als HTML ausgeführt werden
    const h = await hinweis(`${kantonSeite[o2[2]]}#ort=` + encodeURIComponent('<img src=x onerror=alert(1)>'));
    if (h.dialog || h.kinder !== 'STRONG') fehler.push(`${kantonSeite[o2[2]]}: Der Hinweis zum Ort setzt HTML aus der Adresse ein`);
    const ohne = await hinweis(kantonSeite[o2[2]]);
    if (ohne.sichtbar) fehler.push(`${kantonSeite[o2[2]]}: Hinweis zum Ort erscheint ohne Ort`);
  }
  // 3. Ort in einem Kanton, der noch nicht erfasst ist: Regeln des Bundes mit Hinweis
  const o3 = orte.gemeinden.find(x => !erfasst.includes(x[2]));
  if (o3) {
    const t = (await such(o3[1])).find(x => x.href.startsWith(`/schweiz/#kt=${o3[2]}`));
    if (!t) fehler.push(`Suche: «${o3[1]}» führt nicht auf /schweiz/ (Kanton ${o3[2].toUpperCase()} ist nicht erfasst)`);
    else if (!(await hinweis(t.href)).sichtbar) fehler.push(`${t.href}: Hinweis «Kanton noch nicht erfasst» fehlt`);
  }
  if (erfasst.length && (await hinweis(`/schweiz/#kt=${erfasst[0]}`)).sichtbar) fehler.push(`/schweiz/: meldet den erfassten Kanton ${erfasst[0].toUpperCase()} als nicht erfasst`);
  // 4. Kanton über das Kürzel, andere Schreibweise, kein Treffer
  if (erfasst.length && !(await such(erfasst[0])).some(x => x.href === kantonSeite[erfasst[0]])) fehler.push(`Suche: Kürzel «${erfasst[0]}» findet den Kanton nicht`);
  if (!(await such('Genf')).some(x => x.text.includes('Genève'))) fehler.push('Suche: «Genf» findet Genève nicht');
  if ((await such('qqqq')).length || !(await start.textContent('#such-status')).trim()) fehler.push('Suche: Bei «qqqq» fehlt die Meldung «Kein Ort gefunden»');
  const ueber = await start.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  await such('Sankt');
  if (ueber > 0 || await start.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) > 0) fehler.push('/: Die Trefferliste läuft seitlich über');

  const name = g => orte.gemeinden.find(x => x[0] === g.bfs)[1];
  // 4b. Suche auf den Seiten: Stichworte, Reihenfolge, Orte zuerst, nichts Fremdes
  async function seitenSuche(p, text) {
    await p.fill('#ortssuche', String(text));
    await p.waitForSelector('[data-suche][data-seiten]', { timeout: 8000 }).catch(() => {});
    if ((await p.getAttribute('[data-suche]', 'data-seiten')) !== 'bereit') fehler.push(`Suche: Verzeichnis der Seiten lädt nicht (${p.url()})`);
    return p.$$eval('#seitentreffer a', xs => xs.map(x => ({ href: x.getAttribute('href'), mark: x.querySelectorAll('mark').length })));
  }
  const maul = await seitenSuche(start, 'Maulkorb');
  if (!maul.length) fehler.push('Suche: «Maulkorb» findet keine Seite');
  else if (maul.length > 8) fehler.push('Suche: mehr als 8 Treffer auf den Seiten');
  else if (!maul.every(x => x.mark)) fehler.push('Suche: Ein Treffer für «Maulkorb» hebt das Wort nicht hervor');
  if (await start.isHidden('#seitentreffer')) fehler.push('Suche: Die Treffer auf den Seiten sind nicht sichtbar');
  for (const t of maul) {
    const [pfad, anker] = t.href.split('#');
    const datei = path.join(ROOT, pfad, 'index.html');
    if (!fs.existsSync(datei)) fehler.push(`Suche: Treffer führt auf ${t.href}, die Seite gibt es nicht`);
    else if (anker && !fs.readFileSync(datei, 'utf8').includes(`id="${anker}"`)) fehler.push(`Suche: Treffer führt auf ${t.href}, den Anker gibt es nicht`);
  }
  if (fs.existsSync(path.join(ROOT, 'be', 'lyss', 'index.html'))) {
    const lyss = await seitenSuche(start, 'Hundesteuer Lyss');
    if (!lyss.length || !lyss[0].href.startsWith('/be/lyss/')) fehler.push(`Suche: «Hundesteuer Lyss» nennt zuerst ${lyss[0] ? lyss[0].href : 'nichts'} statt /be/lyss/`);
  }
  // «Thema Ort» bei einem Ort ohne eigene Seite: der Ort und das Thema in seinem Kanton, nichts aus anderen Kantonen
  if (o2 && kantonSeite[o2[2]] === `/${o2[2]}/`) {
    const frage = `Hundesteuer ${o2[1]}`, t = await seitenSuche(start, frage);
    const ortsTreffer = await start.$$eval('#treffer a', xs => xs.map(x => x.getAttribute('href')));
    if (!ortsTreffer.some(h => h.startsWith(`/${o2[2]}/#ort=`))) fehler.push(`Suche: «${frage}» nennt den Ort nicht`);
    if (!t.some(x => x.href === `/${o2[2]}/#hundesteuer`)) fehler.push(`Suche: «${frage}» führt nicht auf /${o2[2]}/#hundesteuer`);
    if (t.some(x => x.href.split('#')[0] !== `/${o2[2]}/` && !x.href.endsWith(`#kt-${o2[2]}`))) fehler.push(`Suche: «${frage}» nennt Seiten ausserhalb des Kantons`);
    // Steht zum Thema nichts auf den Seiten, bleibt der Ort stehen, und die Statuszeile sagt es
    if ((await seitenSuche(start, `qqqq ${o2[1]}`)).length || !(await start.$$('#treffer a')).length) fehler.push(`Suche: «qqqq ${o2[1]}» zeigt nicht nur den Ort`);
  }
  // Ein Wort, das auf keiner Seite steht, führt über die Liste der gleichbedeutenden Wörter zu den Seiten
  if (!(await seitenSuche(start, 'Kampfhund')).some(x => x.href === '/thema/rassen/')) fehler.push('Suche: «Kampfhund» führt nicht auf /thema/rassen/');
  // Steht ein Wort auf einer Themenseite bei mehreren Kantonen, führt der Treffer an den Anfang der Seite
  if (maul.some(x => /^\/thema\/rassen\/#kt-/.test(x.href))) fehler.push('Suche: «Maulkorb» führt auf die Zeile eines Kantons statt auf /thema/rassen/');
  // Wörter, die nichts eingrenzen, fallen weg: Die Themenseite steht trotz «mein Hund» zuoberst
  const frei = await seitenSuche(start, 'mein Hund ist entlaufen');
  if (!frei.length || frei[0].href !== '/thema/vermisst/') fehler.push(`Suche: «mein Hund ist entlaufen» nennt zuerst ${frei[0] ? frei[0].href : 'nichts'} statt /thema/vermisst/`);
  const pension = await seitenSuche(start, 'Hundepension');
  if (!pension.some(x => x.href === '/thema/gewerbe/')) fehler.push(`Suche: «Hundepension» führt nicht auf /thema/gewerbe/ (Treffer: ${pension.map(x => x.href).join(', ') || 'keine'})`);
  const winti = eigene.find(g => g.l === 'de' && g.id === 'winterthur') ? 'Winterthur' : (eigene[0] && name(eigene[0]));
  if (winti) {
    await seitenSuche(start, winti);
    const erster = await start.$eval('#treffer, #seitentreffer', x => x.id).catch(() => '');
    if (!(await start.$$('#treffer a')).length || erster !== 'treffer') fehler.push(`Suche: «${winti}» zeigt nicht zuerst die Treffer für Orte`);
  }
  if ((await seitenSuche(start, 'qqqq')).length) fehler.push('Suche: «qqqq» findet Seiten');
  if (fremdSuche.length) fehler.push(`Suche: ruft fremde Adressen ab: ${fremdSuche[0]}`);
  if (await start.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) > 0) fehler.push('/: Die Treffer auf den Seiten laufen seitlich über');

  // 4c. Gemerkte Orte: «Ort merken» auf /be/lyss/, danach «Meine Orte» auf der Startseite, auch nach dem Neuladen und
  // auf Französisch mit der französischen Adresse, nach «Entfernen» nicht mehr. Ohne gemerkten Ort kein Abschnitt.
  // Eine Kennung ohne Seite erscheint nicht. Gespeichert wird nur unter dem Schlüssel gk-orte, nichts Fremdes.
  {
    const mctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
    const p = await mctx.newPage();
    const fremdM = [];
    p.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremdM.push(r.url()); });
    p.on('pageerror', err => fehler.push('Gemerkte Orte: Skriptfehler: ' + err.message));
    const meine = async () => p.$eval('[data-meine]', x => x.hidden ? null : [...x.querySelectorAll('a')].map(a => a.getAttribute('href')));
    await p.goto(basis + '/');
    if (await meine() !== null) fehler.push('/: «Meine Orte» erscheint ohne gemerkten Ort');
    await p.goto(basis + '/be/lyss/');
    await p.click('button[data-merken]');
    if (await p.getAttribute('button[data-merken]', 'aria-pressed') !== 'true') fehler.push('/be/lyss/: «Ort merken» setzt aria-pressed nicht');
    const gespeichert = await p.evaluate(() => [Object.keys(localStorage).join(','), localStorage.getItem('gk-orte')]);
    if (gespeichert[0] !== 'gk-orte' || gespeichert[1] !== '["be/lyss"]') fehler.push(`Gemerkte Orte: gespeichert ist ${gespeichert.join(' = ')} statt gk-orte = ["be/lyss"]`);
    await p.goto(basis + '/');
    if (JSON.stringify(await meine()) !== '["/be/lyss/"]') fehler.push(`/: «Meine Orte» zeigt ${JSON.stringify(await meine())} statt /be/lyss/`);
    await p.evaluate(() => localStorage.setItem('gk-orte', '["zz/nirgends","be/lyss","qq"]'));
    await p.reload();
    if (JSON.stringify(await meine()) !== '["/be/lyss/"]') fehler.push('/: «Meine Orte» nach dem Neuladen falsch (oder zeigt Kennungen ohne Seite)');
    if (!/Lyss/.test(await p.getAttribute('.meine-weg', 'aria-label') || '')) fehler.push('/: Der Knopf «Entfernen» nennt den Ort nicht');
    await p.goto(basis + '/fr-ch/');
    if (JSON.stringify(await meine()) !== '["/fr-ch/be/lyss/"]') fehler.push('/fr-ch/: «Mes lieux» führt nicht auf /fr-ch/be/lyss/');
    await p.goto(basis + '/');
    await p.click('.meine-weg');
    if (await meine() !== null) fehler.push('/: «Meine Orte» bleibt nach «Entfernen» stehen');
    await p.reload();
    if (await meine() !== null) fehler.push('/: «Meine Orte» erscheint nach «Entfernen» und Neuladen wieder');
    await p.goto(basis + '/be/lyss/');
    if (await p.getAttribute('button[data-merken]', 'aria-pressed') !== 'false') fehler.push('/be/lyss/: Der Knopf zeigt nach «Entfernen» noch «Gemerkt»');
    if (fremdM.length) fehler.push(`Gemerkte Orte: ruft fremde Adressen ab: ${fremdM[0]}`);
    await mctx.close();
  }

  // 4d. Standort verwenden: Lyss (47.074, 7.306) nennt zuerst /be/lyss/, fünf Orte aus fünf Gemeinden mit Entfernung;
  // Paris ergibt den Satz zum Ausland, eine verweigerte Freigabe ihren Satz. Die Koordinaten lädt erst der Knopf,
  // nichts Fremdes. Fremd wäre auch jeder Abruf ausserhalb von /assets/.
  for (const [ort, lage, erwartet] of [['Lyss', { latitude: 47.074, longitude: 7.306 }, null], ['Paris', { latitude: 48.8566, longitude: 2.3522 }, 'st-weit'], ['verweigert', null, 'st-nein']]) {
    const sctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, ...(lage ? { geolocation: lage, permissions: ['geolocation'] } : {}) });
    const p = await sctx.newPage();
    const abrufe = [];
    p.on('request', r => abrufe.push(r.url()));
    p.on('pageerror', err => fehler.push(`Standort (${ort}): Skriptfehler: ` + err.message));
    await p.goto(basis + '/');
    if (await p.isHidden('#standort')) { fehler.push('/: Der Knopf «Standort verwenden» ist nicht sichtbar'); await sctx.close(); continue; }
    if (abrufe.some(u => u.includes('orte-koord'))) fehler.push('/: Die Koordinaten laden vor dem Druck auf «Standort verwenden»');
    await p.click('#standort');
    await p.waitForFunction(() => { const s = document.getElementById('such-status').textContent; return s && s !== document.querySelector('[data-suche]').getAttribute('data-st-lade'); }, null, { timeout: 15000 }).catch(() => {});
    const r = await p.evaluate(() => ({ status: document.getElementById('such-status').textContent, naehe: !document.getElementById('naehe').hidden, orte: [...document.querySelectorAll('#naehe-orte a')].map(a => ({ href: a.getAttribute('href'), text: a.textContent })) }));
    const soll = erwartet && await p.getAttribute('[data-suche]', 'data-' + erwartet);
    if (erwartet) {
      if (r.status !== soll) fehler.push(`Standort (${ort}): Statuszeile «${r.status}» statt «${soll}»`);
      if (r.naehe) fehler.push(`Standort (${ort}): «In deiner Nähe» erscheint trotzdem`);
    } else {
      if (!r.naehe || r.orte.length !== 5) fehler.push(`Standort (${ort}): «In deiner Nähe» zeigt ${r.orte.length} statt 5 Orte`);
      else if (r.orte[0].href !== '/be/lyss/') fehler.push(`Standort (${ort}): Der erste Ort führt auf ${r.orte[0].href} statt /be/lyss/`);
      if (!r.orte.every(o => /\d km$/.test(o.text.replace(/\u00a0/g, ' ')))) fehler.push(`Standort (${ort}): Nicht jeder Ort nennt die Entfernung`);
      if (!abrufe.some(u => u.includes('/assets/orte-koord.json'))) fehler.push(`Standort (${ort}): Die Koordinaten wurden nicht geladen`);
      for (const o of r.orte) if (!datei(o.href)) fehler.push(`Standort (${ort}): Ziel ${o.href} gibt es nicht`);
    }
    const fremdS = abrufe.filter(u => !u.startsWith(basis + '/') || !(u === basis + '/' || u.startsWith(basis + '/assets/')));
    if (fremdS.length) fehler.push(`Standort (${ort}): ruft fremde Adressen ab: ${fremdS[0]}`);
    await sctx.close();
  }

  // 5. Sprachen: Die deutsche Startseite führt bei einer Gemeinde ohne deutsche Seite auf die Fassung in der
  // anderen Sprache und nennt die Sprache. Jede Startseite einer anderen Sprache führt auf ihre eigenen Seiten,
  // bei einem Kanton ohne Fassung in ihrer Sprache auf die deutsche Seite.
  const fremd = eigene.find(g => g.l !== 'de' && !eigene.some(x => x.l === 'de' && x.bfs === g.bfs));
  if (fremd) {
    const t = (await such(name(fremd))).find(x => x.href === `${fremd.pre}/${fremd.kanton}/${fremd.id}/`);
    if (!t) fehler.push(`Suche: «${name(fremd)}» führt auf der deutschen Startseite nicht auf ${fremd.pre}/${fremd.kanton}/${fremd.id}/`);
    else if (!/auf (Französisch|Italienisch)/.test(t.text)) fehler.push(`Suche: Treffer «${name(fremd)}» nennt die Sprache der Seite nicht`);
  }
  for (const [l, pre] of SPRACHEN.slice(1)) {
    if (!seiten.includes(pre + '/')) continue;
    const p = await ctx.newPage();
    p.on('pageerror', err => fehler.push(`${pre}/: Skriptfehler in der Suche: ` + err.message));
    await p.goto(basis + pre + '/');
    const suchHier = async text => {
      await p.fill('#ortssuche', String(text));
      await p.waitForSelector('[data-suche][data-stand="bereit"]', { timeout: 8000 }).catch(() => {});
      return p.$$eval('#treffer a', xs => xs.map(x => ({ text: x.textContent, href: x.getAttribute('href') })));
    };
    if (await p.isHidden('#ortssuche')) fehler.push(`${pre}/: Das Suchfeld ist nicht sichtbar`);
    const g = eigene.find(x => x.l === l);
    if (g && !(await suchHier(name(g))).some(x => x.href === `${pre}/${g.kanton}/${g.id}/`)) fehler.push(`${pre}/: Suche «${name(g)}» führt nicht auf ${pre}/${g.kanton}/${g.id}/`);
    const nurDe = erfasst.find(kt => kantonSeite[kt] === `/${kt}/` && !fs.existsSync(path.join(ROOT, pre.slice(1), kt, 'index.html')));
    const wort = { fr: 'muselière', it: 'museruola', en: 'muzzle' }[l];
    if (wort && !(await seitenSuche(p, wort)).length) fehler.push(`${pre}/: Suche «${wort}» findet keine Seite`);
    if (nurDe && !(await suchHier(nurDe)).some(x => x.href === `/${nurDe}/`)) fehler.push(`${pre}/: Kürzel «${nurDe}» führt nicht auf die deutsche Seite /${nurDe}/`);
    if (await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) > 0) fehler.push(`${pre}/: Die Trefferliste läuft seitlich über`);
    await p.close();
  }

  // 5b. Zwei Kantone vergleichen (/vergleich/): Es gibt die Seite in jeder Sprache mit Startseite und mindestens zwei
  // Kantonen. Ohne Wahl kein Ergebnis. Ein Paar zeigt sieben Zeilen mit je zwei Kurztexten, die Wort für Wort in den
  // Daten stehen, und zwei Links auf Anker der Kantonsseiten. Der Vermerk steht genau dort, wo sich ton (Haftpflicht,
  // Kurs, Rassen) oder die Leinenzeit im Wald unterscheiden, aus den Daten nachgerechnet für zwei Paare. Zweimal
  // derselbe Kanton zeigt einen Hinweis. Die Wahl schreibt die Adresse nach. Nichts Fremdes, kein Überlaufen bei 390 px.
  for (const [l, pre, dir] of SPRACHEN) {
    const vpfad = `${pre}/vergleich/`;
    const kts = ordner(...dir, 'kantone').filter(f => f.endsWith('.json')).map(f => f.slice(0, -5));
    if (!seiten.includes(vpfad)) {
      if (kts.length >= 2 && seiten.includes(pre + '/')) fehler.push(`${vpfad}: Die Seite fehlt`);
      continue;
    }
    if (kts.length < 2) { fehler.push(`${vpfad}: Seite mit weniger als zwei Kantonen`); continue; }
    const p = await ctx.newPage();
    const fremdV = [];
    p.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremdV.push(r.url()); });
    p.on('pageerror', err => fehler.push(`${vpfad}: Skriptfehler: ` + err.message));
    await p.goto(basis + vpfad);
    if (await p.isHidden('#vg-a') || await p.isHidden('#vg-b')) fehler.push(`${vpfad}: Die Auswahlfelder sind nicht sichtbar`);
    if (!(await p.isHidden('[data-vg-ergebnis]')) || await p.$$eval('[data-vg-zeile]', xs => xs.length)) fehler.push(`${vpfad}: Ohne Wahl steht ein Ergebnis da`);
    const daten = kt => lies(...dir, 'kantone', kt + '.json');
    const wald = w => [!!w.saison, !!w.ganzjaehrig, w.saison ? w.von : '', w.saison ? w.bis : ''].join('|');
    const paare = [['zh', 'be'], ['ge', 'ti']].filter(([a, b]) => kts.includes(a) && kts.includes(b));
    if (paare.length < 2) paare.push([kts[0], kts[kts.length - 1]]);
    for (const [a, b] of paare) {
      const wo = `${vpfad}#${a}-${b}`;
      await p.goto(basis + vpfad + '#' + a + '-' + b);
      await p.waitForTimeout(50);
      const z = await p.$$eval('[data-vg-zeile]', xs => xs.map(x => ({ diff: x.hasAttribute('data-unterschied'), kurz: [...x.querySelectorAll('.vg-kurz')].map(y => y.textContent), links: [...x.querySelectorAll('a.vg-link')].map(y => y.getAttribute('href')) })));
      if (z.length !== 7) { fehler.push(`${wo}: ${z.length} Zeilen statt 7`); continue; }
      const [da, db] = [daten(a), daten(b)];
      const kurz = d => [d.vergleich.wald, d.vergleich.haft, d.vergleich.kurs, d.vergleich.anm, d.vergleich.steuer, d.vergleich.rassen, d.karten[5].wert];
      const anders = [wald(da.wald) !== wald(db.wald), da.karten[0].ton !== db.karten[0].ton, da.karten[1].ton !== db.karten[1].ton, false, false, da.karten[4].ton !== db.karten[4].ton, false];
      z.forEach((r, i) => {
        if (r.kurz.length !== 2 || r.kurz[0] !== kurz(da)[i] || r.kurz[1] !== kurz(db)[i]) fehler.push(`${wo}: Zeile ${i + 1} zeigt «${r.kurz.join('» / «')}», die Daten sagen «${kurz(da)[i]}» / «${kurz(db)[i]}»`);
        if (r.diff !== anders[i]) fehler.push(`${wo}: Zeile ${i + 1} ${r.diff ? 'trägt den Vermerk, obwohl die Daten keinen Unterschied kennen' : 'trägt keinen Vermerk, obwohl sich die Daten unterscheiden'}`);
        if (r.links.length !== 2) fehler.push(`${wo}: Zeile ${i + 1} hat ${r.links.length} Links statt 2`);
        r.links.forEach((h, j) => {
          const [ziel, anker] = h.split('#'), f = datei(ziel);
          if (ziel !== `${pre}/${[a, b][j]}/` || !f || !anker || !fs.readFileSync(f, 'utf8').includes(`id="${anker}"`)) fehler.push(`${wo}: Zeile ${i + 1} verlinkt ${h}, das gibt es nicht`);
        });
      });
      // html hat overflow-x:clip, scrollWidth sieht darum nichts: jedes Element im Inhalt muss im Fenster enden
      if (await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth > 0 || [...document.querySelectorAll('main *')].some(x => x.getBoundingClientRect().right > window.innerWidth + 1))) fehler.push(`${wo}: läuft bei 390 px seitlich über`);
    }
    // Zweimal derselbe Kanton: Hinweis statt Vergleich
    await p.goto(basis + vpfad + '#' + kts[0] + '-' + kts[0]);
    await p.waitForTimeout(50);
    if (!(await p.isHidden('[data-vg-ergebnis]')) || !(await p.textContent('#vg-status')).trim()) fehler.push(`${vpfad}#${kts[0]}-${kts[0]}: zeigt keinen Hinweis oder doch einen Vergleich`);
    // Die Wahl schreibt die Adresse nach, #<kt> wählt nur den ersten Kanton
    await p.goto(basis + vpfad + '#' + kts[0]);
    await p.waitForTimeout(50);
    if ((await p.inputValue('#vg-a')) !== kts[0] || (await p.inputValue('#vg-b')) !== '') fehler.push(`${vpfad}#${kts[0]}: wählt nicht nur den ersten Kanton vor`);
    await p.selectOption('#vg-b', kts[1]);
    if ((await p.evaluate(() => location.hash)) !== `#${kts[0]}-${kts[1]}` || !(await p.$$eval('[data-vg-zeile]', xs => xs.length))) fehler.push(`${vpfad}: Die Wahl schreibt die Adresse nicht nach oder zeigt kein Ergebnis`);
    if (fremdV.length) fehler.push(`${vpfad}: ruft fremde Adressen ab: ${fremdV[0]}`);
    await p.close();
  }

  // 5c. Rasse nachschlagen (/thema/rassen/): Die Suche zeigt nur, was in den Karten «Rassen» steht. «rottweiler» zeigt
  // genau die Kantone, deren Karte mit ton must das Wort in text oder mehr.punkte hat (aus den Daten der Sprache
  // gerechnet), jeden mit Link auf #rassen seiner Kantonsseite, jeden Eintrag wörtlich aus den Daten, keinen Kanton mit
  // ton none oder note. «pitbull» findet auch «Pit Bull …». «xyzxyz» zeigt den Satz ohne Treffer, alle Kantone mit
  // Liste und alle ohne, je mit dem wert der Karte. Ohne Skript ein Satz mit Link. Nichts Fremdes, keine Meldung.
  const rsNorm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '');
  for (const [l, pre, dir] of SPRACHEN) {
    const rpfad = `${pre}/thema/rassen/`;
    if (!seiten.includes(rpfad)) continue;
    const alle = ordner(...dir, 'kantone').filter(f => f.endsWith('.json')).map(f => lies(...dir, 'kantone', f));
    const karte = d => d.karten[4];
    const mitListe = alle.filter(d => karte(d).ton === 'must'), ohneListe = alle.filter(d => karte(d).ton !== 'must');
    const eintraege = d => [...((karte(d).mehr || {}).punkte || []), karte(d).text];
    const p = await ctx.newPage();
    const fremdR = [], meldR = [];
    p.on('request', r => { if (!r.url().startsWith(basis) && !r.url().startsWith('data:')) fremdR.push(r.url()); });
    p.on('pageerror', err => meldR.push(err.message));
    p.on('console', m => { if (m.type() === 'error') meldR.push(m.text()); });
    await p.goto(basis + rpfad);
    if (await p.isHidden('#rassensuche')) fehler.push(`${rpfad}: Das Feld «Rasse nachschlagen» ist nicht sichtbar`);
    if (!(await p.isHidden('[data-rs-ergebnis]'))) fehler.push(`${rpfad}: Ohne Eingabe steht ein Ergebnis da`);
    const html = fs.readFileSync(datei(rpfad), 'utf8');
    if (!/<noscript><p[^>]*>[^<]+<a class="text-link" href="#kantone">/.test(html) || !html.includes('id="kantone"')) fehler.push(`${rpfad}: Ohne Skript fehlt der Satz mit Link auf die Kantone`);
    const lies5c = () => p.evaluate(() => ({
      status: document.getElementById('rs-status').textContent,
      treffer: [...document.querySelectorAll('[data-rs-kt]:not([hidden])')].map(k => ({ kt: k.getAttribute('data-rs-kt'), href: k.querySelector('a.rs-name').getAttribute('href'), e: [...k.querySelectorAll('[data-rs-e]:not([hidden])')].map(x => x.textContent) })),
      ohne: document.querySelector('[data-rs-ohne-block]').hidden ? [] : [...document.querySelectorAll('[data-rs-ohne]:not([hidden])')].map(x => x.getAttribute('data-rs-ohne')),
      frei: [...document.querySelectorAll('[data-rs-ergebnis] .blick-z:not([data-rs-ohne])')].map(x => x.querySelector('.blick-t').textContent)
    }));
    const pruefe5c = async (q, soll) => {
      await p.fill('#rassensuche', q);
      const r = await lies5c(), wo = `${rpfad} «${q}»`;
      const ist = r.treffer.map(t => t.kt).sort().join(' '), erwartet = soll.map(d => d.id).sort().join(' ');
      if (ist !== erwartet) fehler.push(`${wo}: zeigt ${ist || 'nichts'}, die Daten sagen ${erwartet || 'nichts'}`);
      for (const t of r.treffer) {
        const d = alle.find(x => x.id === t.kt), [ziel, anker] = t.href.split('#'), f = datei(ziel);
        if (!d || karte(d).ton !== 'must') fehler.push(`${wo}: ${t.kt} steht unter den Treffern, hat aber keine Liste`);
        if (ziel !== `${pre}/${t.kt}/` || anker !== 'rassen' || !f || !fs.readFileSync(f, 'utf8').includes('id="rassen"')) fehler.push(`${wo}: ${t.kt} verlinkt ${t.href}`);
        if (!t.e.length) fehler.push(`${wo}: ${t.kt} ohne Eintrag`);
        for (const x of t.e) if (!d || !eintraege(d).some(y => y === x || y.includes(x))) fehler.push(`${wo}: ${t.kt} zeigt «${x.slice(0, 60)}», das steht so nicht in den Daten`);
      }
      const ohneSoll = mitListe.filter(d => !soll.includes(d)).map(d => d.id).sort().join(' ');
      if (r.ohne.slice().sort().join(' ') !== ohneSoll) fehler.push(`${wo}: «kein Eintrag» nennt ${r.ohne.join(' ') || 'nichts'} statt ${ohneSoll || 'nichts'}`);
      if (r.frei.slice().sort().join('|') !== ohneListe.map(d => karte(d).wert).sort().join('|')) fehler.push(`${wo}: Die Kantone ohne Liste zeigen nicht den wert ihrer Karte`);
      if (!r.status.trim() || (soll.length && !r.status.includes(String(soll.length))) || (!soll.length && !r.status.includes(q))) fehler.push(`${wo}: Statuszeile «${r.status}»`);
      // nur der Abschnitt selbst: Den Inhalt geschlossener Zeilen der Kantone darunter misst der Browser in voller Breite
      if (await p.evaluate(() => [...document.querySelectorAll('#nachschlagen *')].some(x => x.getBoundingClientRect().right > window.innerWidth + 1))) fehler.push(`${wo}: läuft bei 390 px seitlich über`);
      return r;
    };
    await pruefe5c('rottweiler', mitListe.filter(d => eintraege(d).some(x => x.toLowerCase().includes('rottweiler'))));
    for (const t of (await lies5c()).treffer) for (const x of t.e) if (!x.toLowerCase().includes('rottweiler')) fehler.push(`${rpfad} «rottweiler»: ${t.kt} zeigt «${x.slice(0, 60)}» ohne das Wort`);
    if (l === 'de' || l === 'en') {
      const r = await pruefe5c('pitbull', mitListe.filter(d => eintraege(d).some(x => rsNorm(x).includes('pitbull'))));
      if (!r.treffer.some(t => t.e.some(x => x.includes('Pit Bull')))) fehler.push(`${rpfad} «pitbull»: findet keinen Eintrag «Pit Bull …»`);
    }
    await pruefe5c('xyzxyz', []);
    await p.fill('#rassensuche', '');
    if (!(await p.isHidden('[data-rs-ergebnis]')) || (await p.textContent('#rs-status')).trim()) fehler.push(`${rpfad}: Nach dem Leeren bleibt ein Ergebnis stehen`);
    if (fremdR.length) fehler.push(`${rpfad}: Die Suche ruft fremde Adressen ab: ${fremdR[0]}`);
    if (meldR.length) fehler.push(`${rpfad}: Meldung beim Nachschlagen: ${meldR[0]}`);
    await p.close();
  }

  // 6. Quellenverzeichnis: je Sprache genau die Quellen, die Seiten dieser Sprache zitieren (jeder Link mit
  // target="_blank" auf einer Seite ausser dem Verzeichnis selbst). Die Links unter «zitiert auf» prüft die
  // Linkprüfung oben wie jeden internen Link. Wahl «ZH», Suche «Hundegesetz», nichts Fremdes.
  const extern = html => new Set([...html.matchAll(/<a href="(https?:\/\/[^"]+)" target="_blank"/g)].map(m => m[1]));
  for (const [l, pre] of SPRACHEN) {
    const qpfad = `${pre}/quellen/`;
    if (!seiten.includes(qpfad)) { if (seiten.includes(pre + '/')) fehler.push(`${qpfad}: Das Quellenverzeichnis fehlt`); continue; }
    const soll = new Set();
    for (const s of seiten) {
      if (s === qpfad || s === '/404.html' || sollLang(s) !== SPRACHEN.find(x => x[0] === l)[3]) continue;
      for (const u of extern(fs.readFileSync(datei(s), 'utf8'))) soll.add(u);
    }
    const qhtml = fs.readFileSync(datei(qpfad), 'utf8');
    const ist = new Set([...qhtml.matchAll(/<p class="q-lang"><a href="([^"]+)"/g)].map(m => m[1]));
    for (const u of soll) if (!ist.has(u)) fehler.push(`${qpfad}: Quelle fehlt im Verzeichnis: ${u}`);
    for (const u of ist) if (!soll.has(u)) fehler.push(`${qpfad}: Quelle steht im Verzeichnis, aber auf keiner Seite: ${u}`);
    const p = await ctx.newPage();
    const fremdQ = [];
    p.on('request', r => { if (!r.url().startsWith(basis)) fremdQ.push(r.url()); });
    p.on('pageerror', err => fehler.push(`${qpfad}: Skriptfehler: ` + err.message));
    await p.goto(basis + qpfad);
    if (await p.isHidden('#quellensuche')) fehler.push(`${qpfad}: Das Suchfeld ist nicht sichtbar`);
    const sichtbar = () => p.$$eval('.q-liste > li.q', xs => xs.filter(x => !x.hidden).map(x => x.getAttribute('data-kt')));
    await p.click('.q-k[data-kt="zh"]');
    const zh = await sichtbar();
    if (!zh.length || zh.some(k => k !== 'zh')) fehler.push(`${qpfad}: Die Wahl «ZH» zeigt ${zh.length} Quellen, davon ${zh.filter(k => k !== 'zh').length} aus anderen Kantonen`);
    // «Alle» ohne Suchwort ist die Übersicht: je Kanton eine Zeile mit der Zahl seiner Quellen, keine Quelle offen.
    // Die Zahlen ergeben zusammen alle Quellen. Ein Tipp auf die Zeile wählt den Kanton, ein zweiter führt zurück.
    const alleQ = (qhtml.match(/<li class="q" /g) || []).length;
    await p.click('.q-k[data-kt=""]');
    if ((await sichtbar()).length) fehler.push(`${qpfad}: «Alle» zeigt ohne Suchwort Quellen statt der Übersicht`);
    const zeilen = await p.$$eval('.q-gruppe', xs => xs.filter(x => !x.hidden).map(x => parseInt(x.querySelector('.q-g-zahl').textContent, 10)));
    if (zeilen.reduce((a, b) => a + b, 0) !== alleQ) fehler.push(`${qpfad}: Die Übersicht zählt ${zeilen.reduce((a, b) => a + b, 0)} statt ${alleQ} Quellen`);
    await p.click('.q-gruppe[data-gruppe="zh"] button');
    const zh2 = await sichtbar();
    if (zh2.length !== zh.length || zh2.some(k => k !== 'zh')) fehler.push(`${qpfad}: Die Zeile «Zürich» der Übersicht zeigt nicht die Quellen des Kantons`);
    if ((await p.getAttribute('.q-k[data-kt="zh"]', 'aria-pressed')) !== 'true') fehler.push(`${qpfad}: Die Zeile «Zürich» drückt das Quadrat ZH nicht`);
    await p.click('.q-gruppe[data-gruppe="zh"] button');
    if ((await sichtbar()).length) fehler.push(`${qpfad}: Der zweite Tipp auf die Zeile führt nicht zur Übersicht zurück`);
    if (l === 'de') {
      await p.fill('#quellensuche', 'Hundegesetz');
      if (!(await sichtbar()).length) fehler.push(`${qpfad}: Die Suche nach «Hundegesetz» findet keine Quelle`);
      await p.fill('#quellensuche', 'qqqq');
      if ((await sichtbar()).length) fehler.push(`${qpfad}: Die Suche nach «qqqq» findet Quellen`);
      await p.fill('#quellensuche', '');
    }
    await p.click('[data-sort="name"]');
    const namen = await p.$$eval('.q-liste > li.q', xs => xs.map(x => +x.getAttribute('data-n')));
    if (namen.some((n, i) => i && n < namen[i - 1])) fehler.push(`${qpfad}: «Nach Name» sortiert nicht`);
    if ((await sichtbar()).length !== alleQ) fehler.push(`${qpfad}: «Nach Name» zeigt nicht alle Quellen`);
    if (!(await p.$$eval('.q-gruppe', xs => xs.every(x => x.hidden)))) fehler.push(`${qpfad}: «Nach Name» zeigt die Überschriften der Kantone`);
    if (await p.$eval('#q-status', x => !x.textContent)) fehler.push(`${qpfad}: Die Statuszeile ist leer`);
    if (fremdQ.length) fehler.push(`${qpfad}: ruft fremde Adressen ab: ${fremdQ[0]}`);
    await p.close();
  }


  // Partner-Einträge von Hundeschulen (Baustein vom 31.12.2026). Zwei Teile:
  // 1. Die gebauten Seiten zeigen den Abschnitt #partner genau dann, wenn data/partner.json einen gültigen Eintrag für den Kanton hat.
  // 2. Ein Probe-Eintrag (build.py --partner-probe, im Speicher, nie veröffentlicht) erscheint in allen vier Sprachen mit Kennzeichnung,
  //    rel="sponsored nofollow", https-Link und ohne zusätzliche Skripte. Ein abgelaufener Eintrag erscheint nicht.
  {
    const heuteTag = new Date().toISOString().slice(0, 10);
    const eintraege = lies('data', 'partner.json').filter(p => !p.bis || p.bis >= heuteTag);
    for (const kt of fs.readdirSync(path.join(ROOT, 'data', 'kantone')).map(f => f.replace('.json', ''))) {
      const html = fs.readFileSync(path.join(ROOT, kt, 'index.html'), 'utf8');
      const soll = eintraege.some(p => p.kanton === kt);
      if (html.includes('id="partner"') !== soll) fehler.push(`/${kt}/: Abschnitt #partner ${soll ? 'fehlt' : 'steht da, obwohl partner.json keinen Eintrag hat'}`);
    }
    let probe;
    try { probe = JSON.parse(execFileSync('python3', ['build.py', '--partner-probe'], { cwd: ROOT, maxBuffer: 1 << 28 }).toString()); }
    catch (x) { fehler.push('Probe der Partner-Einträge: ' + x.message.split('\n')[0]); }
    if (probe) {
      const skripte = h => (h.match(/<script[^>]*>/g) || []).join('|');
      const mitAdressen = Object.keys(probe.mit);
      if (mitAdressen.length < 8) fehler.push(`Probe der Partner-Einträge: nur ${mitAdressen.length} Seiten statt 8 (zwei in jeder Sprache)`);
      for (const adr of mitAdressen) {
        const m = probe.mit[adr], o = probe.ohne[adr] || '';
        const abschnitt = (m.match(/<section class="sec" id="partner">[\s\S]*?<\/section>/) || [''])[0];
        if (o.includes('id="partner"')) fehler.push(`${adr}: Ohne Einträge steht der Abschnitt #partner da`);
        if (!abschnitt) { fehler.push(`${adr}: Mit Probe-Eintrag fehlt der Abschnitt #partner`); continue; }
        if ((m.match(/id="partner"/g) || []).length !== 1) fehler.push(`${adr}: id="partner" kommt nicht genau einmal vor`);
        if (!abschnitt.includes('Probe Hundeschule')) fehler.push(`${adr}: Probe-Eintrag fehlt im Abschnitt`);
        if (abschnitt.includes('Abgelaufener Eintrag')) fehler.push(`${adr}: Ein Eintrag mit vergangenem «bis» erscheint noch`);
        const kennz = { '': 'Partner-Eintrag', '/fr-ch': 'Entrée partenaire', '/it-ch': 'Voce partner', '/en': 'Partner listing' };
        const pre = adr.startsWith('/fr-ch/') ? '/fr-ch' : adr.startsWith('/it-ch/') ? '/it-ch' : adr.startsWith('/en/') ? '/en' : '';
        if (!abschnitt.includes(kennz[pre])) fehler.push(`${adr}: Kennzeichnung «${kennz[pre]}» fehlt`);
        const links = abschnitt.match(/<a [^>]*>/g) || [];
        if (!links.length) fehler.push(`${adr}: Abschnitt ohne Link`);
        for (const a of links) {
          if (!/href="https:\/\//.test(a)) fehler.push(`${adr}: Link ohne https: ${a}`);
          if (!/rel="[^"]*sponsored[^"]*nofollow[^"]*"/.test(a)) fehler.push(`${adr}: Link ohne rel="sponsored nofollow": ${a}`);
        }
        if (/<script|<iframe|<img/.test(abschnitt)) fehler.push(`${adr}: Der Abschnitt enthält ein Skript, einen Rahmen oder ein Bild`);
        if (skripte(m) !== skripte(o)) fehler.push(`${adr}: Der Probe-Eintrag ändert die Skripte der Seite`);
        // getrennt von den amtlichen Angaben: eigener Abschnitt ausserhalb der Pflichten und der Quellen
        if (m.indexOf('id="partner"') < m.indexOf('id="pflichten"') && adr.split('/').length === 3 + (pre ? 1 : 0)) fehler.push(`${adr}: Der Abschnitt #partner steht vor den Pflichten`);
      }
      const gemeinde = mitAdressen.filter(a => /\/zuerich\/$/.test(a));
      for (const a of gemeinde) if (probe.mit[a].includes('Probe Verein')) fehler.push(`${a}: Ein Eintrag ohne Gemeinde erscheint auf der Gemeindeseite`);
    }
  }
  await browser.close();
  server.close();
  if (fehler.length) { console.log(`FEHLER (${fehler.length}):`); fehler.forEach(f => console.log('  - ' + f)); process.exit(1); }
  console.log(`In Ordnung: ${seiten.length} Seiten in 2 Breiten und die Suche geprüft.`);
})();
