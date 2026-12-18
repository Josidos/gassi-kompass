// Prüft die Tippflächen auf dem Telefon (Emulation eines iPhone 13, Zeiger «Finger»).
//   node tests/tippflaechen.js                 prüft je eine Seite jeder Seitenart in den drei Sprachen (gemessen werden die ersten 30000 Pixel)
//   Das Quellenverzeichnis zeigt beim Laden nur eine Zeile je Kanton. «/quellen/|be» wählt vor dem Messen den Kanton BE,
//   damit auch die Einträge der Quellen gemessen werden.
//   Die Karte der Hundezonen zeigt ihre Liste der Flächen zugeklappt: «|gruppe:leine» öffnet die Gruppe
//   Leinenpflicht, «|suche:park» tippt ein Suchwort, damit die Einträge gemessen werden.
//   «/|menue» öffnet das Menü der Kopfzeile, «/gemeinden/|filter» wählt im Verzeichnis den Kanton AG.
//   «/|merken» misst die Startseite mit zwei gemerkten Orten (Abschnitt «Meine Orte»), «/|standort» nach «Standort
//   verwenden» mit einem Standort in Lyss (Abschnitt «In deiner Nähe»).
//   «/thema/hundesteuer/|gemeinden» öffnet alle Kantone im Abschnitt «Hundesteuer nach Gemeinde», damit die Links gemessen werden.
//   «/thema/rassen/|rasse:rottweiler» tippt einen Namen in «Rasse nachschlagen», damit die Treffer gemessen werden.
//   «/frage/|frage:Hundesteuer Bern» stellt auf «Frage stellen» eine Frage, damit die Antwort gemessen wird.
//   node tests/tippflaechen.js /zh/ /ueber/    prüft nur diese Seiten
// Gemessen wird durch die Mitte jedes Ziels (Link, Knopf, Feld, summary): wie viele Pixel nach oben und unten
// ein Tipp noch dieses Ziel trifft. Das ist die wirkliche Tippfläche, auch wenn sie unsichtbar über das Ziel
// hinausreicht oder ein Nachbar einen Teil davon nimmt. Links mitten im Lauftext zählen getrennt.
// Fehler: ein freies Ziel unter 28 Pixeln Tipphöhe, oder die Seite läuft seitlich über. Hinweis: unter 40 Pixeln.
// Laufen lassen nach jeder Änderung an assets/site.css oder an den Bausteinen in build.py, siehe
// «Telefon und Berührung» in handbuch/generator.md. Der tägliche Lauf braucht ihn nicht.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const TYP = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const MUSTER = ['/', '/|menue', '/gemeinden/', '/gemeinden/|filter', '/thema/', '/fr-ch/gemeinden/', '/it-ch/thema/', '/en/gemeinden/', '/|merken', '/|standort', '/zh/', '/zh/zuerich/', '/zh/zuerich/karte/|gruppe:leine', '/zh/zuerich/karte/|suche:park', '/lu/luzern/', '/thema/hundesteuer/', '/thema/hundesteuer/|gemeinden', '/fr-ch/thema/hundesteuer/|gemeinden', '/it-ch/thema/hundesteuer/|gemeinden', '/en/thema/hundesteuer/|gemeinden', '/thema/rassen/|rasse:rottweiler', '/thema/vermisst/', '/thema/reisen/', '/vergleich/#zh-be', '/schweiz/', '/ueber/', '/quellen/', '/quellen/|be', '/fr-ch/', '/fr-ch/ge/', '/fr-ch/ge/geneve/', '/fr-ch/thema/hundesteuer/', '/fr-ch/quellen/|vd', '/it-ch/', '/it-ch/ti/', '/it-ch/ti/lugano/', '/it-ch/schweiz/', '/en/zh/zuerich/', '/frage/', '/frage/|frage:Hundesteuer Bern', '/fr-ch/frage/|frage:laisse Lausanne', '/karte/|gk', '/fr-ch/karte/|gk'];
const FEHLER_UNTER = 28, HINWEIS_UNTER = 40;

function datei(url) {
  let p = decodeURIComponent(url.split('#')[0].split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const voll = path.join(ROOT, p);
  return voll.startsWith(ROOT) && fs.existsSync(voll) && fs.statSync(voll).isFile() ? voll : null;
}

(async () => {
  const server = http.createServer((req, res) => {
    const f = datei(req.url);
    if (!f) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' });
    res.end(fs.readFileSync(f));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const basis = 'http://127.0.0.1:' + server.address().port;
  const gewuenscht = process.argv.slice(2).filter(a => a.startsWith('/'));
  const seiten = (gewuenscht.length ? gewuenscht : MUSTER).filter(s => { if (datei(s.split('|')[0])) return true; console.log(`Übersprungen, Seite fehlt: ${s}`); return false; });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ ...devices['iPhone 13'] });
  const fehler = [], hinweise = [];
  let ziele = 0, knapp = 0;
  for (const s of seiten) {
    const page = await ctx.newPage();
    const [pfad, kanton] = s.split('|');
    await page.goto(basis + pfad, { waitUntil: 'networkidle' });
    if (kanton === 'merken') {
      await page.evaluate(() => localStorage.setItem('gk-orte', '["be/lyss","zh"]'));
      await page.reload({ waitUntil: 'networkidle' });
      if (await page.$eval('[data-meine]', x => x.hidden)) fehler.push(`${s}: «Meine Orte» erscheint nicht.`);
    } else if (kanton === 'standort') {
      await ctx.grantPermissions(['geolocation']);
      await ctx.setGeolocation({ latitude: 47.074, longitude: 7.306 });
      await page.tap('#standort');
      await page.waitForSelector('#naehe:not([hidden])', { timeout: 15000 }).catch(() => fehler.push(`${s}: «In deiner Nähe» erscheint nicht.`));
    } else if (kanton === 'gk') {  // Gassi-Karte: laden (Kartenbilder leer), Lyss suchen, Regeln darunter
      await page.route('https://wmts.geo.admin.ch/**', r => r.fulfill({ status: 200, contentType: 'image/png', body: Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP48OHDfwAJMQPcbdP1VQAAAABJRU5ErkJggg==', 'base64') }));
      await page.tap('[data-gk-laden]');
      await page.waitForSelector('[data-gk][data-stand="bereit"]', { timeout: 15000 }).catch(() => fehler.push(`${s}: Die Gassi-Karte lädt nicht.`));
      await page.fill('#gk-ort', 'Lys');
      await page.waitForTimeout(200);
      if (!(await page.$('.gk-treffer-k'))) fehler.push(`${s}: Die Suche der Gassi-Karte findet nichts.`);
      await page.evaluate(() => window.scrollTo(0, 0));
    } else if (kanton === 'menue') {  // Kopfzeile: Menü auf dem Telefon geöffnet, damit die Punkte gemessen werden
      await page.tap('.kopf-knopf');
      await page.waitForTimeout(80);
      if (await page.$eval('.menue', x => getComputedStyle(x).display === 'none')) fehler.push(`${s}: Das Menü öffnet sich nicht.`);
    } else if (kanton === 'filter') {  // Verzeichnis /gemeinden/: ein Kanton gewählt
      await page.tap('.gm-kt[data-kt="ag"]');
      await page.waitForTimeout(80);
    } else if (kanton === 'gemeinden') {
      await page.evaluate(() => document.querySelectorAll('details[data-gemeinden]').forEach(d => { d.open = true; }));
      if (!(await page.$('section#gemeinden'))) fehler.push(`${s}: Der Abschnitt «Gemeinden» fehlt.`);
    } else if (kanton && kanton.startsWith('gruppe:')) {
      const summary = await page.$(`[data-zl-gruppe="${kanton.slice(7)}"] > summary`);
      if (!summary) fehler.push(`${s}: Die Gruppe ${kanton.slice(7)} der Liste fehlt.`);
      else { await summary.tap(); await page.waitForTimeout(80); }
    } else if (kanton && kanton.startsWith('suche:')) {
      await page.fill('#zonensuche', kanton.slice(6));
      await page.waitForTimeout(80);
    } else if (kanton && kanton.startsWith('frage:')) {
      await page.fill('#frage-feld', kanton.slice(6));
      await page.press('#frage-feld', 'Enter');
      try { await page.waitForSelector('.fr-antwort', { timeout: 15000 }); } catch (e) { fehler.push(`${s}: «Frage stellen» zeigt keine Antwort.`); }
    } else if (kanton && kanton.startsWith('rasse:')) {
      await page.fill('#rassensuche', kanton.slice(6));
      await page.waitForTimeout(80);
      if (await page.$eval('[data-rs-ergebnis]', x => x.hidden)) fehler.push(`${s}: «Rasse nachschlagen» zeigt kein Ergebnis.`);
    } else if (kanton) {
      const knopf = await page.$(`[data-quellen] button[data-kt="${kanton}"]`);
      if (!knopf) fehler.push(`${s}: Das Quadrat des Kantons ${kanton.toUpperCase()} fehlt.`);
      else { await knopf.tap(); await page.waitForTimeout(80); }
    }
    const grob = await page.evaluate(() => matchMedia('(pointer:coarse)').matches);
    if (!grob) fehler.push(`${s}: Die Emulation meldet keinen Finger als Zeiger, die Messung gilt nicht.`);
    const hoehe = await page.evaluate(() => document.documentElement.scrollHeight);
    await page.setViewportSize({ width: 390, height: Math.min(hoehe + 20, 30000) });
    await page.waitForTimeout(120);
    // Was mit der Höhe des Fensters wächst (Kartenfeld in vh), macht die Seite länger: dann noch einmal anpassen
    const hoehe2 = await page.evaluate(() => document.documentElement.scrollHeight);
    if (hoehe2 > hoehe) { await page.setViewportSize({ width: 390, height: Math.min(hoehe2 + 20, 30000) }); await page.waitForTimeout(120); }
    const r = await page.evaluate(() => {
      // Inhalt eines geschlossenen details ist nicht zu sehen und nicht zu treffen, nur seine summary
      const zu = el => { for (let d = el.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) { if (!d.open && !(el.tagName === 'SUMMARY' && el.parentElement === d)) return true; } return false; };
      const sichtbar = el => { const st = getComputedStyle(el), q = el.getBoundingClientRect(); return st.display !== 'none' && st.visibility !== 'hidden' && q.width > 0 && q.height > 0 && !zu(el); };
      const vw = document.documentElement.clientWidth;
      const trifft = (el, x, y) => { const t = document.elementFromPoint(x, y); return !!t && (t === el || el.contains(t) || (t.tagName === 'LABEL' && t.control === el)); };
      const liste = [];
      for (const el of [...document.querySelectorAll('a[href], button, input, select, textarea, summary')].filter(sichtbar)) {
        if (el.classList.contains('skip')) continue;
        let q = el.getBoundingClientRect();
        // Ziele in einer waagrecht wischbaren Leiste (A-Z auf /gemeinden/) liegen ausserhalb des Bildes: erst ins Bild wischen, dann messen
        if (el.getAttribute('aria-disabled') === 'true') continue;  // abgeblendet und nicht antippbar (Buchstabe ohne Gemeinde)
        const wischt = (() => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const st = getComputedStyle(p); if (/auto|scroll/.test(st.overflowX) && p.scrollWidth > p.clientWidth) return true; } return false; })();
        if (wischt || q.left >= vw || q.right <= 0) { el.scrollIntoView({ block: 'nearest', inline: 'center' }); q = el.getBoundingClientRect(); }
        if (q.top > 29900) continue;
        const cx = Math.min(vw - 1, Math.max(0, q.left + Math.min(q.width / 2, 40))), cy = q.top + q.height / 2;
        let oben = 0, unten = 0;
        const mitte = trifft(el, cx, cy);
        if (mitte) { while (oben < 60 && trifft(el, cx, cy - oben - 1)) oben++; while (unten < 60 && trifft(el, cx, cy + unten + 1)) unten++; }
        const eltern = el.parentElement;
        const imText = !!eltern && getComputedStyle(el).display.startsWith('inline') && !['inline-flex', 'inline-block', 'inline-grid'].includes(getComputedStyle(el).display) && [...eltern.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
        liste.push({ t: (el.innerText || el.value || el.getAttribute('aria-label') || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 40), wo: (el.className || (eltern && (eltern.className || eltern.tagName)) || '').toString().slice(0, 24), th: mitte ? oben + unten + 1 : 0, imText });
      }
      return { liste, ueberlauf: document.documentElement.scrollWidth > vw };
    });
    if (r.ueberlauf) fehler.push(`${s}: Die Seite läuft bei 390 Pixeln seitlich über.`);
    for (const z of r.liste) {
      if (z.imText) continue;
      ziele++;
      if (z.th < FEHLER_UNTER) fehler.push(`${s}: Tippfläche von «${z.t}» (${z.wo}) ist nur ${z.th} Pixel hoch.`);
      else if (z.th < HINWEIS_UNTER) { knapp++; hinweise.push(`${s}: «${z.t}» (${z.wo}) ${z.th} Pixel`); }
    }
    await page.close();
  }
  await browser.close();
  server.close();
  if (hinweise.length) { console.log(`Hinweis, ${knapp} Ziele unter ${HINWEIS_UNTER} Pixeln:`); for (const h of hinweise.slice(0, 12)) console.log('  ' + h); if (hinweise.length > 12) console.log(`  und ${hinweise.length - 12} weitere`); }
  if (fehler.length) { console.log(`FEHLER (${fehler.length}):`); for (const f of fehler.slice(0, 40)) console.log('  ' + f); process.exit(1); }
  console.log(`In Ordnung: ${seiten.length} Seiten, ${ziele} freie Ziele, keines unter ${FEHLER_UNTER} Pixeln Tipphöhe, ${knapp} unter ${HINWEIS_UNTER}.`);
})();
