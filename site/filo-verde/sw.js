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

// ---------- avvisi sul telefono, anche ad app chiusa ----------
// Il nostro server manda solo un colpo, vuoto, all'ora scelta. È il telefono a leggere qui i dati lasciati dall'app, a chiedere il meteo e a scrivere l'avviso:
// campi, animali e lavori non escono mai dal telefono.
// il numero cresce di uno quando cambia avvisi.js (e si rimonta «La mia azienda», che ha dentro lo stesso testo)
importScripts('avvisi.js?v=1');
var DATI = new URL('avvisi-dati.json', self.registration.scope).href;
function leggiDati() { return caches.open('avvisi').then(function (c) { return c.match(DATI) }).then(function (r) { return r ? r.json() : null }).catch(function () { return null }) }
function meteoOre(D) {
  if (!D || !D.pos) return Promise.resolve(null);
  var vecchie = D.ore && D.ore.length ? D.ore : null, stop = pausa(8000).then(function () { return vecchie });
  return Promise.race([stop, fetch('https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=' + D.pos[0] + '&lon=' + D.pos[1]).then(function (r) { return r.json() }).then(function (j) { return fvOre(j, Date.now()) }).catch(function () { return vecchie })]);
}
function mostra(a) {
  return self.registration.showNotification(a.titolo, { body: a.testo, icon: 'icona-192.png?v=2', badge: 'avviso.png', tag: 'giornata', renotify: true, silent: !a.forte, lang: 'it' });
}
// un avviso si deve vedere sempre: iPhone toglie il permesso a chi riceve il colpo e non mostra niente
self.addEventListener('push', function (e) {
  e.waitUntil(leggiDati().then(function (D) { return meteoOre(D).then(function (ore) { return fvAvviso(D || {}, ore, new Date(), new Date().getHours() >= 15) }) })
    .catch(function () { return { titolo: 'Filo Verde', testo: 'Apri l’app per vedere la giornata.', forte: true } }).then(mostra));
});
self.addEventListener('notificationclick', function (e) {
  e.notification.close();
  var dove = new URL('azienda/#oggi', self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(function (l) {
    var f = l.filter(function (c) { return c.url.indexOf('/filo-verde/azienda/') > 0 })[0];
    return f ? f.focus() : self.clients.openWindow(dove);
  }).catch(function () { return self.clients.openWindow(dove) }));
});
// il browser ha cambiato l'indirizzo degli avvisi: si dice al server quello nuovo
self.addEventListener('pushsubscriptionchange', function (e) {
  e.waitUntil(leggiDati().then(function (D) {
    if (!D || !D.chiave) return;
    var b = atob(D.chiave.replace(/-/g, '+').replace(/_/g, '/')), k = new Uint8Array(b.length);
    for (var i = 0; i < b.length; i++) k[i] = b.charCodeAt(i);
    return self.registration.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: k }).then(function (n) {
      return fetch('../avvisi.php', { method: 'POST', body: JSON.stringify({ indirizzo: n.endpoint, prima: e.oldSubscription ? e.oldSubscription.endpoint : '', mattina: D.mattina || '', sera: D.sera || '' }) });
    });
  }));
});
