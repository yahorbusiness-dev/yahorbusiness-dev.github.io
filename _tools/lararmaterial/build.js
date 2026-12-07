// Builds the teacher file for the class package (bildspel + handledning + elevblad)
// into one PDF: node _tools/lararmaterial/build.js
// Upload the result in the admin panel (Lektionspaket) so teachers can download it.
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const dir = __dirname;
const out = path.join(dir, '..', '..', '_lektionsmaterial');

(async () => {
  require('fs').mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const parts = [];
  for (const name of ['bildspel', 'handledning']) {
    await page.goto('file://' + path.join(dir, name + '.html'));
    await page.evaluate(() => document.fonts.ready);
    const file = path.join(out, `.${name}.pdf`);
    const footer = name === 'handledning' ? {
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="width:100%;padding:0 20mm;font-family:Arial,sans-serif;font-size:7pt;color:#64748B;display:flex;justify-content:space-between"><span>ungekonom.se · hej@ungekonom.se</span><span>© 2026 UngEkonom · <span class="pageNumber"></span>/<span class="totalPages"></span></span></div>',
    } : {};
    await page.pdf({ path: file, preferCSSPageSize: true, printBackground: true, ...footer });
    parts.push(file);
  }
  await browser.close();
  execFileSync('python3', ['-I', '-c', `
import sys
from pypdf import PdfWriter
w = PdfWriter()
for f in sys.argv[2:]: w.append(f)
w.add_metadata({'/Title': 'Planera din vardagsekonomi – lärarmaterial', '/Author': 'UngEkonom'})
w.write(sys.argv[1])
`, path.join(out, 'kom-igang-med-privatekonomi.pdf'), ...parts]);
  for (const f of parts) require('fs').unlinkSync(f);
  console.log('Wrote _lektionsmaterial/kom-igang-med-privatekonomi.pdf');
})();
