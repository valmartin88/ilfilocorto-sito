// Filo Verde Pro: con la rete la versione nuova, senza rete l'ultima salvata. I dati di chi la usa non passano mai da qui.
var CASSA = 'pro-1';
self.addEventListener('install', function (e) { self.skipWaiting(); e.waitUntil(caches.open(CASSA).then(function (c) { return Promise.all(['./', '../fonts/archivo.woff2', '../fonts/manrope.woff2'].map(function (u) { return c.add(u).catch(function () { }) })) })) });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x.indexOf('pro-') === 0 && x !== CASSA }).map(function (x) { return caches.delete(x) })) }).then(function () { return self.clients.claim() }));
});
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(function (r) {
    if (r.ok) { var copia = r.clone(); caches.open(CASSA).then(function (c) { c.put(e.request, copia) }) }
    return r;
  }).catch(function () { return caches.match(e.request).then(function (r) { return r || (e.request.mode === 'navigate' ? caches.match('./') : Response.error()) }) }));
});
