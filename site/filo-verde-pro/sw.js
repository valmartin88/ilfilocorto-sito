// La Pro adesso sta dentro Filo Verde: questo vecchio servizio si toglie da solo.
self.addEventListener('install', function () { self.skipWaiting() });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x.indexOf('pro-') === 0 }).map(function (x) { return caches.delete(x) })) }).then(function () { return self.registration.unregister() }));
});
