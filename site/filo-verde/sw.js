// Un solo servizio per tutta l'app, «Piante» e «La mia azienda». Tiene da parte le pagine già viste: senza rete si riaprono.
// Nei campi la rete va e viene, quindi:
// - caratteri, stile e programmi con la versione nel nome non cambiano mai: si prendono da qui, senza rete;
// - foto e altri file: si mostrano quelli tenuti da parte e, se hanno più di una settimana, si aggiornano per la volta dopo;
// - pagine: si legge sempre la versione nuova, ma se in tre secondi e mezzo non arriva si apre quella tenuta da parte;
// - quello che non c'è ancora e non arriva si richiede una seconda volta.
var CASSA = 'salva-10', ATTESA = 3500, SETTIMANA = 6048e5;
function tieni(l) { return caches.open(CASSA).then(function (c) { return Promise.all(l.map(function (u) { return c.match(u).then(function (r) { return r || c.add(u) }).catch(function () { }) })) }) }
function pulisci() { return caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return /^(salva|pro)-/.test(x) && x !== CASSA }).map(function (x) { return caches.delete(x) })) }) }
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(tieni(['./', 'app.js?v=6', 'quando-potare.html', 'cosa-piantare.html', 'foglie-gialle.html', 'calcolo-parto-animali.html', 'calcoli.js?v=2', '../style.css?v=39', '../fonts/archivo.woff2', '../fonts/manrope.woff2'])) });
self.addEventListener('activate', function (e) { e.waitUntil(pulisci().then(function () { return self.clients.claim() })) });
// «La mia azienda» chiede di tenere da parte sé stessa, i caratteri e le foto: così si apre anche nei campi senza rete
self.addEventListener('message', function (e) { var l = e.data && e.data.tieni; if (Array.isArray(l)) e.waitUntil(pulisci().then(function () { return tieni(l) })) });
function pausa(ms) { return new Promise(function (ok) { setTimeout(ok, ms) }) }
self.addEventListener('fetch', function (e) {
  var u = new URL(e.request.url), pagina = e.request.mode === 'navigate';
  if (e.request.method !== 'GET' || u.origin !== location.origin || /\.php$/.test(u.pathname)) return;
  var messa;
  function rete() {
    return fetch(e.request).then(function (r) {
      if (r.status === 200) { var copia = r.clone(); messa = caches.open(CASSA).then(function (c) { return c.put(pagina ? u.origin + u.pathname : e.request, copia) }) }
      return r;
    });
  }
  function daParte() { return caches.open(CASSA).then(function (c) { return c.match(e.request, { ignoreSearch: pagina }) }) }
  function ancora() { return navigator.onLine === false ? Promise.reject() : pausa(800).then(rete) }
  function niente() { return pagina ? caches.open(CASSA).then(function (c) { return c.match('./') }).then(function (r) { return r || Response.error() }) : Response.error() }
  var fisso = /\.woff2$/.test(u.pathname) || /[?&]v=\d/.test(u.search), file = /\.(js|css|jpe?g|png|svg|webp)$/.test(u.pathname), risposta;
  if (fisso || file) {
    risposta = daParte().then(function (r) {
      if (!r) return rete().catch(ancora).catch(niente);
      if (!fisso && !(Date.parse(r.headers.get('date')) > Date.now() - SETTIMANA)) messa = rete().then(function () { return messa }, function () { });
      return r;
    });
  } else {
    var arriva = rete();
    risposta = Promise.race([arriva, pausa(pagina ? ATTESA : 60000).then(function () { return Promise.reject() })]).catch(function () {
      return daParte().then(function (r) { return r || arriva.catch(ancora).catch(niente) });
    });
    e.waitUntil(arriva.then(function () { return messa }, function () { }));
  }
  e.respondWith(risposta);
  e.waitUntil(risposta.then(function () { return messa }).catch(function () { }));
});
