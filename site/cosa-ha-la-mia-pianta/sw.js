// Tiene da parte le pagine già viste: senza rete si riaprono. Con la rete si legge sempre la versione nuova.
var CASSA = 'piante-1';
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(caches.open(CASSA).then(function (c) { return c.add('./') })) });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x.indexOf('piante-') === 0 && x !== CASSA }).map(function (x) { return caches.delete(x) })) }).then(function () { return self.clients.claim() }));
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
