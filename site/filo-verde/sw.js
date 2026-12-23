// Tiene da parte le pagine già viste: senza rete si riaprono. Con la rete si legge sempre la versione nuova.
var CASSA = 'salva-7';
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(caches.open(CASSA).then(function (c) { return Promise.all(['./', 'app.js?v=6', 'quando-potare.html', 'cosa-piantare.html', 'foglie-gialle.html', 'calcolo-parto-animali.html', 'calcoli.js?v=1', '../style.css?v=39'].map(function (u) { return c.add(u).catch(function () { }) })) })) });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x.indexOf('salva-') === 0 && x !== CASSA }).map(function (x) { return caches.delete(x) })) }).then(function () { return self.clients.claim() }));
});
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(function (r) {
    if (r.ok) { var copia = r.clone(); caches.open(CASSA).then(function (c) { c.put(e.request, copia) }) }
    return r;
  }).catch(function () {
    return caches.match(e.request).then(function (r) { return r || (e.request.mode === 'navigate' ? caches.match('./') : Response.error()) });
  }));
});
