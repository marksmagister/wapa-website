// Rendert die Beitrittserklärung nach PDF. Chromium bettet die Schriften ein.
// Danach setzt werkzeug/pdf_felder.py die ausfüllbaren Formularfelder:
//   python3 -m http.server 8899 &   node werkzeug/pdf.mjs
import { chromium } from 'playwright';
import { writeFileSync } from 'fs';
import { execFileSync } from 'child_process';
const ZIEL = 'assets/dokumente/Wapa-Beitrittserklaerung-2026.pdf';
const b = await chromium.launch();
const p = await b.newPage();
await p.goto('http://localhost:8899/werkzeug/beitrittserklaerung.html', { waitUntil: 'networkidle' });
await p.waitForTimeout(700);
await p.emulateMedia({ media: 'print' });
// Lage der Felder in CSS-Pixeln (96 dpi); pdf_felder.py rechnet in Punkt um.
const felder = await p.$$eval('[data-feld],[data-wahl]', els => els.map(e => {
  const r = e.getBoundingClientRect();
  return { feld: e.dataset.feld || null, wahl: e.dataset.wahl || null,
           x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height };
}));
await p.pdf({ path: ZIEL, format: 'A4', printBackground: true,
              margin: { top: '0', right: '0', bottom: '0', left: '0' } });
await b.close();
writeFileSync('/tmp/beitritt-felder.json', JSON.stringify(felder));
execFileSync('python3', ['werkzeug/pdf_felder.py', ZIEL, '/tmp/beitritt-felder.json'], { stdio: 'inherit' });
console.log('PDF geschrieben');
