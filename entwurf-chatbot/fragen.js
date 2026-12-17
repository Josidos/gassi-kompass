// Prüft «Frage stellen» (/frage/) mit Beispielfragen in vier Sprachen und schreibt das Ergebnis nach
// entwurf-chatbot/ergebnis.md, dazu Seitenbilder (390 px) nach entwurf-chatbot/bilder/.
//   NODE_PATH=<node_modules mit playwright> node entwurf-chatbot/fragen.js
// Erwartet: «seite» ist die Adresse, auf die der Link «Zur Seite …» zuerst führt (ohne Anker), «hat» ein Wort,
// das in der Antwort stehen muss. Eine Frage nach der anderen auf derselben Seite, damit auch Anschlussfragen zählen.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const TYP = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };

const FRAGEN = [
  // [Sprache, Frage, erwartete Seite oder null, Wort in der Antwort]
  ['de', 'WAS KOSTET DIE HUNDESTEUER? SO TEUER', null, 'Ort'],
  ['de', 'Muss mein Hund in Worben an die Leine?', '/be/worben/', 'Leine'],
  ['de', 'Muss mein Hund in Worben im Wald an die Leine?', '/be/worben/', 'Leine im Wald'],
  ['de', 'Hundesteuer 2025 Bern', '/be/bern/', 'Hundetaxe'],
  ['de', 'Wetter in Bern?', '/be/bern/', 'Frag nach einem Thema'],
  ['de', 'Hund im Zug mitnehmen', null, ''],
  ['de', 'Darf mein Hund in Winterthur frei laufen?', '/zh/winterthur/', 'Immer an die Leine'],
  ['de', 'Mein Hund zieht an der Leine', null, ''],
  ['de', 'Was kostet die Hundesteuer in Vezia?', '/ti/vezia/', 'CHF 100'],
  ['de', 'Hundekot Winterthur', '/zh/winterthur/', 'Kot'],
  ['de', 'Brauche ich im Kanton Zürich einen Hundekurs?', '/zh/', 'Kurs'],
  ['de', 'Und in Bern?', '/be/bern/', ''],
  ['de', 'Hundesteuer 3013', '/be/bern/', 'Hundetaxe'],
  ['de', 'Muss mein Hund im Wald an die Leine?', null, 'Ort'],
  ['de', 'Leinenpflicht im Wald Aargau', '/ag/', 'Wald'],
  ['de', 'Wie hoch ist die Busse in Luzern, wenn ich den Kot nicht aufnehme?', '/lu/luzern/', 'Busse'],
  ['de', 'Darf mein Hund auf den Friedhof in Biel?', '/be/biel-bienne/', ''],
  ['de', 'Ist ein Pitbull im Kanton Genf erlaubt?', '/ge/', 'Rassen'],
  ['de', 'Haftpflicht Thurgau', '/tg/', 'Haftpflicht'],
  ['de', 'Hund entlaufen in St. Gallen, wo melden?', '/sg/st-gallen/', ''],
  ['de', 'Was gilt in Riehen?', '/bs/riehen/', 'Riehen'],
  ['de', 'Leinenpflicht 8050', '/zh/zuerich/', 'Leine'],
  ['de', 'Was gilt in Oerlikon?', null, ''],
  ['de', 'Mit dem Hund in die Ferien ins Ausland', null, 'Reisen'],
  ['de', 'Wie ist das Wetter morgen?', null, 'nichts'],
  ['de', 'Hundesteuer in Wald ZH', null, ''],
  ['fr', 'Mon chien doit-il être en laisse à Lausanne ?', '/fr-ch/vd/lausanne/', 'laisse'],
  ['fr', "Combien coûte l'impôt sur les chiens à Genève ?", '/fr-ch/ge/geneve/', 'CHF'],
  ['fr', 'Crottes de chien Neuchâtel', '/fr-ch/ne/neuchatel/', ''],
  ['fr', 'Faut-il une assurance dans le canton de Vaud ?', '/fr-ch/vd/', 'assurance'],
  ['fr', 'Et à Fribourg ?', '/fr-ch/fr/fribourg/', ''],
  ['fr', 'Muselière obligatoire dans le canton du Valais ?', '/fr-ch/vs/', ''],
  ['fr', 'Amende Sion', '/fr-ch/vs/sion/', ''],
  ['fr', 'Chien perdu à Delémont', '/fr-ch/ju/delemont/', ''],
  ['fr', "Chien à l'école", null, ''],
  ['fr', 'Impôt sur les chiens 1216', null, 'Plusieurs communes'],
  ['it', 'Il mio cane deve stare al guinzaglio a Lugano?', '/it-ch/ti/lugano/', 'guinzaglio'],
  ['it', "Quanto costa l'imposta sui cani a Vezia?", '/it-ch/ti/vezia/', 'CHF 100'],
  ['it', 'Escrementi Bellinzona', '/it-ch/ti/bellinzona/', ''],
  ['it', 'Serve un corso nel Cantone Ticino?', '/it-ch/ti/', 'Corso'],
  ['it', 'Multe a Locarno', '/it-ch/ti/locarno/', ''],
  ['it', 'Cani pericolosi in Ticino', '/it-ch/ti/', 'Razze'],
  ['it', 'Notifica del cane a Coira', '/it-ch/gr/chur/', ''],
  ['en', 'Does my dog need a leash in Zurich?', '/en/zh/zuerich/', 'Leash'],
  ['en', 'How much is the dog tax in Bern?', '/en/be/bern/', 'CHF'],
  ['en', 'Dog mess Basel', '/en/bs/basel/', ''],
  ['en', 'Do I need insurance in Geneva?', '/en/ge/geneve/', ''],
  ['en', 'What about Lucerne?', '/en/lu/luzern/', ''],
  ['en', 'Is a dog training course mandatory in canton Thurgau?', '/en/tg/', 'Course'],
  ['en', 'Fines for no leash in Winterthur', '/en/zh/winterthur/', ''],
];
const PRAEFIX = { de: '', fr: '/fr-ch', it: '/it-ch', en: '/en' };

function datei(url) {
  let p = decodeURIComponent(url.split('#')[0].split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const voll = path.join(ROOT, p);
  return voll.startsWith(ROOT) && fs.existsSync(voll) && fs.statSync(voll).isFile() ? voll : null;
}

(async () => {
  const server = http.createServer((req, res) => {
    const f = datei(req.url);
    if (!f) { res.writeHead(404); res.end('404'); return; }
    res.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' });
    res.end(fs.readFileSync(f));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const basis = 'http://127.0.0.1:' + server.address().port;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
  const bilder = path.join(__dirname, 'bilder');
  fs.mkdirSync(bilder, { recursive: true });
  const zeilen = [], texte = [], fremd = [], fehlerJs = [];
  let ok = 0, seite = null, lang = null, nr = 0;
  for (const [l, frage, soll, wort] of FRAGEN) {
    nr++;
    if (l !== lang) {
      lang = l;
      if (seite) await seite.close();
      seite = await ctx.newPage();
      seite.on('pageerror', e => fehlerJs.push(`${l}: ${e.message}`));
      seite.on('request', r => { if (!r.url().startsWith(basis)) fremd.push(r.url()); });
      await seite.goto(`${basis}${PRAEFIX[l]}/frage/`);
      if (nr === 1) await seite.screenshot({ path: path.join(bilder, 'leer-de.png'), fullPage: true });
    }
    const vorher = await seite.locator('.fr-antwort').count();
    await seite.fill('#frage-feld', frage);
    await seite.press('#frage-feld', 'Enter');
    await seite.waitForFunction(n => document.querySelectorAll('.fr-antwort').length > n, vorher, { timeout: 15000 });
    const a = seite.locator('.fr-antwort').last();
    const info = await a.evaluate(el => ({
      kopf: el.querySelector('.fr-kopf').textContent,
      text: el.innerText.replace(/\s+/g, ' '),
      karten: [...el.querySelectorAll('.card-k')].map(x => x.textContent),
      zuerst: (el.querySelector('.fr-links a') || {}).getAttribute ? el.querySelector('.fr-links a').getAttribute('href') : '',
      quellen: el.querySelectorAll('.src a').length,
    }));
    const ziel = (info.zuerst || '').split('#')[0];
    const passt = (soll === null || ziel === soll) &&
      (!wort || info.text.toLowerCase().includes(wort.toLowerCase()));
    if (passt) ok++;
    texte.push(`### ${nr}. ${frage}\n\n${info.text}\n`);
    zeilen.push(`| ${nr} | ${l} | ${frage.replace(/\|/g, '/')} | ${info.kopf} | ${info.karten.join('; ') || '–'} | ${ziel || '–'} | ${info.quellen} | ${passt ? 'ok' : 'PRÜFEN'} |`);
    if ([2, 3, 9, 24, 26, 34, 42].includes(nr)) await a.screenshot({ path: path.join(bilder, `antwort-${String(nr).padStart(2, '0')}-${l}.png`) });
  }
  // Mikrofon: Hinweis vor dem ersten Einsatz (Chromium im Test kennt webkitSpeechRecognition)
  const p = await ctx.newPage();
  await p.goto(`${basis}/frage/`);
  const micDa = await p.locator('[data-frage-mic]').isVisible();
  if (micDa) {
    await p.click('[data-frage-mic]');
    await p.screenshot({ path: path.join(bilder, 'mikrofon-hinweis-de.png'), fullPage: false });
  }
  await browser.close();
  server.close();
  const kopf = `# Beispielfragen an «Frage stellen» (Stufe 1)\n\nStand: ${new Date().toISOString().slice(0, 10)}, Telefonbreite 390 px, Chromium. ` +
    `${ok} von ${FRAGEN.length} Antworten wie erwartet. Mikrofon-Knopf sichtbar: ${micDa ? 'ja' : 'nein'}. ` +
    `Fremde Abrufe: ${fremd.length}. Skriptfehler: ${fehlerJs.length}.\n\n` +
    `Spalten: Nr., Sprache, Frage, Kopf der Antwort, gezeigte Karten, erster Link, Zahl der Quellenlinks, Ergebnis.\n\n` +
    `| Nr. | Spr. | Frage | Kopf | Karten | Link | Quellen | Ergebnis |\n|---|---|---|---|---|---|---|---|\n`;
  fs.writeFileSync(path.join(__dirname, 'ergebnis.md'), kopf + zeilen.join('\n') + '\n\n## Antworten im Wortlaut\n\n' + texte.join('\n') + (fehlerJs.length ? '\nSkriptfehler:\n' + fehlerJs.join('\n') + '\n' : '') + (fremd.length ? '\nFremde Abrufe:\n' + fremd.join('\n') + '\n' : ''));
  console.log(`${ok}/${FRAGEN.length} ok, fremd ${fremd.length}, Fehler ${fehlerJs.length}`);
  console.log(zeilen.join('\n'));
})().catch(e => { console.error(e); process.exit(1); });
