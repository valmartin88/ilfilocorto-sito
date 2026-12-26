// Il calendario lunare su un foglio A4, da stampare: site/filo-verde/calendari/luna-ANNO.pdf. Da rifare a dicembre, dopo aver cambiato ANNO in conti_pagine.py.
// Uso: node strumenti/luna_pdf.cjs CARTELLA_CARATTERI   (dentro: archivo.woff2 e manrope.woff2, che nel repository non ci sono)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const F = process.argv[2], font = n => `data:font/woff2;base64,${fs.readFileSync(path.join(F, n + '.woff2')).toString('base64')}`;
const py = c => execFileSync('python3', ['-B', '-c', 'import conti_pagine as c; print(' + c + ')'], { cwd: __dirname, encoding: 'utf8' });
(async () => {
  const fuori = path.join(__dirname, `../site/filo-verde/calendari/luna-${py('c.ANNO').trim()}.pdf`), b = await chromium.launch(), p = await b.newPage();
  await p.setContent(py('c.foglio_luna()').replace('/*CARATTERI*/', `@font-face{font-family:A;src:url(${font('archivo')});font-weight:100 900}@font-face{font-family:M;src:url(${font('manrope')});font-weight:200 800}`));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: fuori, preferCSSPageSize: true, printBackground: true, tagged: false });
  await b.close(); console.log(fuori, fs.statSync(fuori).size);
})();
