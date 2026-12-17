// Erzeugt favicon.ico an der Wurzel aus assets/icon.svg (16, 32 und 48 Pixel, als PNG in einer ICO-Datei).
// Aufruf: node tools/favicon.js   Nur nötig, wenn sich assets/icon.svg ändert.
// Die Seiten verlinken weiter assets/icon.svg. Die Datei an der Wurzel beantwortet nur Abrufe von /favicon.ico:
// Suchmaschinen und manche Programme fragen diese Adresse ab, ohne den Kopf der Seite zu lesen
// (Search Console, 17. Dezember 2026: Googlebot bekam dort 404).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');
const GROESSEN = [16, 32, 48];

(async () => {
  const svg = fs.readFileSync(path.join(ROOT, 'assets', 'icon.svg'), 'utf8');
  const browser = await chromium.launch();
  const bilder = [];
  for (const g of GROESSEN) {
    const page = await browser.newPage({ viewport: { width: g, height: g }, deviceScaleFactor: 1 });
    await page.setContent(`<!doctype html><html><head><style>html,body{margin:0;background:transparent}svg{display:block;width:${g}px;height:${g}px}</style></head><body>${svg}</body></html>`);
    bilder.push(await page.screenshot({ omitBackground: true, clip: { x: 0, y: 0, width: g, height: g } }));
    await page.close();
  }
  await browser.close();
  // ICO: Kopf (6 Byte), je Bild ein Eintrag (16 Byte), dann die PNG-Daten
  const kopf = Buffer.alloc(6 + 16 * bilder.length);
  kopf.writeUInt16LE(0, 0); kopf.writeUInt16LE(1, 2); kopf.writeUInt16LE(bilder.length, 4);
  let ab = kopf.length;
  bilder.forEach((b, i) => {
    const o = 6 + 16 * i, g = GROESSEN[i];
    kopf.writeUInt8(g, o); kopf.writeUInt8(g, o + 1); kopf.writeUInt8(0, o + 2); kopf.writeUInt8(0, o + 3);
    kopf.writeUInt16LE(1, o + 4); kopf.writeUInt16LE(32, o + 6); kopf.writeUInt32LE(b.length, o + 8); kopf.writeUInt32LE(ab, o + 12);
    ab += b.length;
  });
  fs.writeFileSync(path.join(ROOT, 'favicon.ico'), Buffer.concat([kopf, ...bilder]));
  console.log('favicon.ico: ' + GROESSEN.join(', ') + ' Pixel, ' + ab + ' Byte');
})();
