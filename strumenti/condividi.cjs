// Cartelli 1200x630 delle pagine di Filo Verde che non hanno una foto loro: li mostrano Google e WhatsApp quando si manda il link.
// Da rilanciare dopo build.py se cambia un titolo (poi di nuovo build.py).
// Uso: node strumenti/condividi.cjs CARTELLA_CARATTERI   (dentro: archivo.woff2 e manrope.woff2, che nel repository non ci sono)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const V = path.join(__dirname, '../site/filo-verde'), C = path.join(V, 'foto/condividi'), F = process.argv[2];
const b64 = f => fs.readFileSync(f).toString('base64'), font = n => `data:font/woff2;base64,${b64(path.join(F, n + '.woff2'))}`;
const LAVORO = ['filo-verde-pro', 'calcolo-parto-animali', 'quando-trattare-vento-pioggia', 'campo-dal-satellite', 'caldo-in-stalla-thi'];
const TITOLI = { index: 'L’app per piante, orto e campi', 'filo-verde-pro': 'L’app per agricoltori e allevatori' };
(async () => {
  fs.mkdirSync(C, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const segno = fs.readFileSync(path.join(V, 'index.html'), 'utf8').match(/<a class="marchio"[^>]*>(<svg.*?<\/svg>)/s)[1];
  for (const f of fs.readdirSync(V).filter(f => f.endsWith('.html'))) {
    const n = f.slice(0, -5), t = fs.readFileSync(path.join(V, f), 'utf8');
    if (!/og:image" content="[^"]*\/condividi\//.test(t)) continue;
    const h1 = TITOLI[n] || t.match(/<h1[^>]*>(.*?)<\/h1>/s)[1].replace(/<[^>]+>/g, '');
    const tinta = LAVORO.includes(n) ? '#e8692b' : /^cosa-piantare/.test(n) ? '#f3b531' : /potare/.test(n) ? '#2f5d3a' : '#12302b';
    await p.setContent(`<style>@font-face{font-family:A;src:url(${font('archivo')});font-weight:100 900}@font-face{font-family:M;src:url(${font('manrope')});font-weight:200 800}
      *{box-sizing:border-box;margin:0}body{width:1200px;height:630px;display:grid;grid-template-columns:1fr 330px;background:#e8f0ea;color:#191d1a;font-family:A}
      main{padding:64px 40px 60px 72px;display:flex;flex-direction:column}.m{font:800 38px/1 M;letter-spacing:-.02em}h1{margin:auto 0;font-size:${h1.length > 34 ? 82 : h1.length > 24 ? 94 : 110}px;line-height:.98;letter-spacing:-.045em;font-weight:760;text-wrap:balance}
      p{font-size:28px;font-weight:550}aside{background:${tinta};display:grid;place-items:center}aside div{width:230px;height:230px;border-radius:50%;background:#e8f0ea;display:grid;place-items:center}aside svg{width:170px;height:170px}</style>
      <main><div class="m">filo verde</div><h1>${h1}</h1><p>Gratis su ilfilocorto.it</p></main><aside><div>${segno}</div></aside>`.replace('Gratis su', n === 'filo-verde-pro' ? 'Un mese di prova su' : 'Gratis su'));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(C, n + '.jpg'), type: 'jpeg', quality: 86 });
  }
  await b.close(); console.log(fs.readdirSync(C).length + ' cartelli');
})();
