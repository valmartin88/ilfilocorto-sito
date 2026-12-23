// Un solo servizio per tutta l'app, «Piante» e «La mia azienda». Tiene da parte le pagine già viste: senza rete si riaprono. Con la rete si legge sempre la versione nuova.
var CASSA = 'salva-8';
function tieni(l) { return caches.open(CASSA).then(function (c) { return Promise.all(l.map(function (u) { return c.match(u).then(function (r) { return r || c.add(u) }).catch(function () { }) })) }) }
function pulisci() { return caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return /^(salva|pro)-/.test(x) && x !== CASSA }).map(function (x) { return caches.delete(x) })) }) }
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(tieni(['./', 'app.js?v=6', 'quando-potare.html', 'cosa-piantare.html', 'foglie-gialle.html', 'calcolo-parto-animali.html', 'calcoli.js?v=1', '../style.css?v=39'])) });
self.addEventListener('activate', function (e) { e.waitUntil(pulisci().then(function () { return self.clients.claim() })) });
// «La mia azienda» chiede di tenere da parte sé stessa, i caratteri e le foto: così si apre anche nei campi senza rete
self.addEventListener('message', function (e) { var l = e.data && e.data.tieni; if (Array.isArray(l)) e.waitUntil(pulisci().then(function () { return tieni(l) })) });
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  var pagina = e.request.mode === 'navigate';
  function prendi() {
    return fetch(e.request).then(function (r) {
      if (r.ok) { var copia = r.clone(); caches.open(CASSA).then(function (c) { c.put(e.request, copia) }) }
      return r;
    });
  }
  e.respondWith(prendi().catch(function () {
    return caches.open(CASSA).then(function (c) {
      return c.match(e.request, { ignoreSearch: pagina }).then(function (r) {
        if (r) return r;
        // in campagna la rete va e viene: prima di arrendersi si riprova una volta
        return (navigator.onLine === false ? Promise.reject() : new Promise(function (ok) { setTimeout(ok, 800) }).then(prendi)).catch(function () { return pagina ? c.match('./') : Response.error() });
      });
    });
  }));
});
