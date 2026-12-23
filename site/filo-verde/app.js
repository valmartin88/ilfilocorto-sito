// «Filo Verde»: ricerca, consigli del mese, gioco e installazione. I dati li scrive strumenti/piante.py nella pagina.
(function () {
  var D = JSON.parse(document.getElementById('sv-dati').textContent), $ = function (q) { return document.querySelector(q) };
  var MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'], mese = new Date().getMonth(), poi = (mese + 1) % 12;
  function el(t, testo, cl) { var e = document.createElement(t); if (testo) e.textContent = testo; if (cl) e.className = cl; return e }
  function semplice(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '') }

  // ricerca: parola per parola, con i sinonimi che la gente usa davvero e un errore di battitura perdonato
  var VUOTE = 'con che per mio mia miei mie del della delle dei degli cosa come sono quando perche fare fanno hanno mie nel nella sul sulla dal alla una uno gli non piu mese quale pianta piante'.split(' ');
  var UGUALI = { ulivo: 'olivo', uliv: 'olivo', vigna: 'vite', vigneto: 'vite', uva: 'vite uva', limoni: 'limone', arancio: 'limone', mandarino: 'limone', agrumi: 'limone', zucchino: 'zucchina', zucchini: 'zucchina', pidocchi: 'afidi', pidocchio: 'afidi', ragnatele: 'ragnetto', ragnatela: 'ragnetto', acari: 'ragnetto',
    moscerino: 'moscerini', moschine: 'moscerini', mosche: 'moscerini', mosca: 'olive bucate', poinsettia: 'stella natale', phalaenopsis: 'orchidea', benjamin: 'ficus', benjamina: 'ficus', geranio: 'gerani geranio', gerani: 'gerani geranio', rosaio: 'rose', rosa: 'rose', potatura: 'potare', pota: 'potare', potano: 'potare', tagliare: 'potare',
    semina: 'seminare', semine: 'seminare', semino: 'seminare', trapianto: 'seminare', muffa: 'polvere marcisce', farina: 'polvere bianca', biancastre: 'bianche', marroni: 'secca macchie', marrone: 'secca macchie', bruciate: 'secca', secche: 'secca seccano', secco: 'secca seccano', secchi: 'seccano secca',
    arricciate: 'arricciate accartocciate', accartocciate: 'arricciate accartocciate', arrotolate: 'arrotolate accartocciate', cadono: 'perde cadono', perdono: 'perde', cade: 'perde', cadute: 'perde', marci: 'marcisce marciscono fondo', marce: 'marcisce marciscono', marcia: 'marcisce', marcio: 'marcisce', ingialliscono: 'gialle', ingiallite: 'gialle', gialli: 'gialle', giallo: 'gialle', giallastre: 'gialle',
    appassite: 'appassisce', appassito: 'appassisce', moscio: 'appassisce', mosce: 'appassisce', nero: 'nere nero', neri: 'nere nero', bucate: 'bucate bucati', bucati: 'bucate bucati', buchi: 'bucate bucati', bruco: 'bucati', bruchi: 'bucati', bozzi: 'noduli', ruggine: 'macchie', ticchiolatura: 'macchie nere rose', concime: 'nutrimento concime', orto: 'orto seminare' };
  function parole(t) { return semplice(t).split(/[^a-z]+/).filter(function (x) { return x.length > 2 }) }
  function vicine(a, b) { // una lettera sbagliata, in più o in meno
    if (Math.abs(a.length - b.length) > 1) return false;
    for (var i = 0; i < a.length && a[i] === b[i];) i++;
    return (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2)) || a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
  }
  function uguali(x, y) { // singolare e plurale contano uguale
    if (x === y) return 1;
    var n = Math.min(x.length, y.length);
    if (n > 3 && x.slice(0, -1) === y.slice(0, -1)) return 1;
    if (y.length > x.length && x.length > 3 && y.indexOf(x) === 0) return 0.9;
    return n > 4 && vicine(x, y) ? 0.7 : 0;
  }
  var INDICE = D.voci.map(function (v) { return { v: v, a: parole(v[1] + ' ' + (D.nomi[v[3]] || '') + ' ' + v[0].replace('.html', '')), b: parole(v[2]) } }), OGGETTI = {};
  Object.keys(D.nomi).forEach(function (k) { OGGETTI[semplice(D.nomi[k])] = 1 });
  'ficus geranio gerani orchidea rose ortensie lavanda fico melograno stella'.split(' ').forEach(function (x) { OGGETTI[x] = 1 });
  function meglio(x, l) { return l.reduce(function (m, y) { return Math.max(m, uguali(x, y)) }, 0) }
  function cerca(t) {
    var w = parole(t).filter(function (x) { return VUOTE.indexOf(x) < 0 }), mesi = MESI.filter(function (m) { return semplice(t).indexOf(m) >= 0 });
    if (!w.length) return null;
    var g = w.map(function (x) { return (UGUALI[x] || x).split(' ') });
    // se la pianta è scritta, le altre piante non servono
    var pianta = g.filter(function (l) { return l.some(function (x) { return Object.keys(OGGETTI).some(function (o) { return uguali(x, o) === 1 }) }) });
    // una parola che c'è dappertutto («foglie») vale meno di una rara («bucate»)
    var peso = g.map(function (l) { var k = INDICE.filter(function (q) { return l.some(function (x) { return meglio(x, q.a) || meglio(x, q.b) }) }).length; return k ? Math.log(1 + INDICE.length / k) : 0 });
    return INDICE.map(function (q) {
      var n = g.reduce(function (s, l, i) { return s + peso[i] * l.reduce(function (m, x) { return Math.max(m, 3 * meglio(x, q.a), meglio(x, q.b)) }, 0) }, 0);
      if (pianta.length && !pianta.some(function (l) { return l.some(function (x) { return meglio(x, q.a) === 1 || (/^(cosa-piantare|quando-potare|foglie-gialle)\.html/.test(q.v[0]) && meglio(x, q.b) === 1) }) })) n = 0;
      if (/^cosa-piantare-a/.test(q.v[0])) n *= mesi.length ? (mesi.some(function (m) { return q.v[0].indexOf(m) > 0 }) ? 3 : 0) : q.v[0].indexOf(MESI[mese]) > 0 && n ? 1.2 : 0.4;
      if (q.v[0] === 'quando-potare.html' && !pianta.length) n *= 1.3;
      return { v: q.v, n: n };
    }).filter(function (x) { return x.n >= 0.7 }).sort(function (a, b) { return b.n - a.n }).filter(function (x, i, l) { return x.n > l[0].n * 0.45 }).slice(0, 6);
  }
  // parole che non troviamo in nessuna pagina: si dice, invece di proporre altro come se fosse la risposta
  function ignote(t) {
    return parole(t).filter(function (x) { return VUOTE.indexOf(x) < 0 && !MESI.some(function (m) { return m === x }) && !UGUALI[x] && !INDICE.some(function (q) { return meglio(x, q.a) || meglio(x, q.b) }) });
  }
  var campo = $('#sv-cerca'), lista = $('.sv-trovati'), nota = $('.sv-nota');
  campo.addEventListener('input', function () {
    var r = cerca(campo.value); lista.textContent = ''; nota.textContent = r && !r.length ? 'Questa non c’è ancora. Prova con quello che vedi, per esempio «foglie gialle» o «insetti».' : r && r.length && ignote(campo.value).length ? 'Su «' + ignote(campo.value)[0] + '» non abbiamo ancora una pagina. Forse ti serve:' : '';
    (r || []).forEach(function (x) { var li = el('li'), a = el('a', x.v[1]); a.href = x.v[0]; li.appendChild(a); lista.appendChild(li) });
  });
  campo.addEventListener('keydown', function (e) { var a = lista.querySelector('a'); if (e.key === 'Enter' && a) location.href = a.href });

  // il tasto delle semine porta al mese in corso
  var S = $('#sv-semina'); S.href = 'cosa-piantare-a-' + MESI[mese] + '.html'; S.querySelector('b').textContent = 'Cosa piantare ' + D.a[mese];

  // filtro per pianta
  // all'inizio 8 foto, le altre a richiesta; scelta una pianta si vedono tutte le sue
  var scelta = '', piu = $('#sv-piu'), aperte = false;
  function foto8() {
    [].forEach.call(document.querySelectorAll('#sv-tutte .sv-carta'), function (c, i) { c.hidden = scelta ? c.dataset.k !== scelta : !aperte && i > 7 });
    piu.hidden = !!scelta || aperte;
  }
  piu.querySelector('button').addEventListener('click', function () { aperte = true; foto8(); document.querySelectorAll('#sv-tutte .sv-carta')[8].focus() });
  foto8();
  function alCampo() { if (location.hash === '#sv-cerca') campo.focus() }
  addEventListener('hashchange', alCampo); alCampo();
  var filtri = $('.sv-filtri'); filtri.hidden = false;
  filtri.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    [].forEach.call(filtri.children, function (x) { x.setAttribute('aria-pressed', x === b) });
    scelta = b.dataset.k; foto8();
  });

  // cosa fare questo mese, per tutte le piante o solo per le proprie
  var mie = []; try { mie = JSON.parse(localStorage.getItem('filocorto-piante') || '[]').filter(function (k) { return D.nomi[k] }) } catch (e) { mie = [] }
  function delMese(fuoco) {
    var v = [], scelte = $('#sv-mie'), righe = $('#sv-fare'); $('#sv-adesso').textContent = 'Da fare ' + D.a[mese];
    scelte.hidden = false; scelte.textContent = ''; scelte.appendChild(el('small', 'Tocca le piante che hai: vedi solo i loro lavori')); righe.textContent = '';
    Object.keys(D.nomi).forEach(function (k) {
      var b = el('button', D.nomi[k]); b.type = 'button'; b.setAttribute('aria-pressed', mie.indexOf(k) >= 0);
      b.addEventListener('click', function () {
        mie = mie.indexOf(k) >= 0 ? mie.filter(function (x) { return x !== k }) : mie.concat(k);
        try { localStorage.setItem('filocorto-piante', JSON.stringify(mie)) } catch (e) { /* senza memoria funziona lo stesso */ }
        delMese(k);
      }); scelte.appendChild(b); if (fuoco === k) b.focus();
    });
    if ((mese > 9 || mese < 3) && (!mie.length || mie.indexOf('limone') >= 0)) v.push(['limone-foglie-che-cadono.html', 'Riparare il limone in vaso dal freddo', 'Adesso']);
    [[mese, 'Adesso'], [poi, 'Da ' + MESI[poi]]].forEach(function (m) {
      D.voci.forEach(function (x) {
        if ((!mie.length || mie.indexOf(x[3]) >= 0) && x[4].indexOf(m[0]) >= 0 && (m[0] === mese || x[4].indexOf(mese) < 0)) v.push([x[0], x[1], m[1]]);
      });
    });
    v.slice(0, 5).forEach(function (x) { var l = el('a'); l.href = x[0]; l.appendChild(el('b', x[1])); l.appendChild(el('span', x[2])); righe.appendChild(l) });
    if (!v.length) righe.appendChild(el('p', 'Per questo mese niente: si riposa.'));
  }
  delMese();

  // promemoria: un file .ics con i lavori delle piante scelte, che tornano ogni anno. Lo legge il calendario del telefono, noi non salviamo niente.
  var P = $('#sv-ics'); P.hidden = false;
  P.addEventListener('click', function () {
    var anno = new Date().getFullYear(), oggi = new Date().toISOString().slice(0, 10).replace(/-/g, ''), r = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Filo Corto//Filo Verde//IT', 'CALSCALE:GREGORIAN'];
    D.voci.filter(function (v) { return v[4].length && (!mie.length || mie.indexOf(v[3]) >= 0) }).forEach(function (v) {
      var inizio = v[4].filter(function (m) { return v[4].indexOf((m + 11) % 12) < 0 })[0]; if (inizio === undefined) inizio = v[4][0];
      var g = (anno + (inizio < mese ? 1 : 0)) + ('0' + (inizio + 1)).slice(-2) + '01';
      r.push('BEGIN:VEVENT', 'UID:' + v[0].replace(/[^a-z]/g, '-') + '@ilfilocorto.it', 'DTSTAMP:' + oggi + 'T080000Z', 'DTSTART;VALUE=DATE:' + g, 'RRULE:FREQ=YEARLY', 'SUMMARY:' + v[1].replace(/,/g, '\\,'),
        'URL:https://ilfilocorto.it/filo-verde/' + v[0], 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Filo Verde', 'TRIGGER:PT9H', 'END:VALARM', 'END:VEVENT');
    });
    r.push('END:VCALENDAR');
    var a = el('a'); a.href = URL.createObjectURL(new Blob([r.join('\r\n') + '\r\n'], { type: 'text/calendar' })); a.download = 'filo-verde.ics'; document.body.appendChild(a); a.click(); a.remove();
  });

  // gioco
  var G = $('#sv-gioco'), foto = G.querySelector('img'), testo = G.querySelector('div'), i = 0, salvate = 0;
  function bottone(t, f) { var b = el('button', t, 'btn'); b.type = 'button'; b.addEventListener('click', f); return b }
  function domanda() {
    testo.textContent = '';
    if (i >= D.gioco.length) {
      testo.appendChild(el('h2', 'Ne hai salvate ' + salvate + ' su ' + D.gioco.length));
      testo.appendChild(el('p', salvate === 5 ? 'Pollice verdissimo.' : salvate > 2 ? 'Buon pollice. Qualcuna ringrazia, qualcuna meno.' : 'Le piante ti perdonano. Guarda le schede e riprova.'));
      var r = el('div', '', 'btns'), a = el('a', 'Sfida un amico', 'btn');
      a.href = 'https://wa.me/?text=' + encodeURIComponent('Ho salvato ' + salvate + ' piante su ' + D.gioco.length + '. E tu? https://ilfilocorto.it/filo-verde/'); a.target = '_blank'; a.rel = 'noopener nofollow';
      r.appendChild(a); r.appendChild(bottone('Rigioca', inizia)); testo.appendChild(r); return;
    }
    var q = D.gioco[i]; foto.src = 'foto/' + q[0] + '.jpg';
    testo.appendChild(el('p', 'Pianta ' + (i + 1) + ' di ' + D.gioco.length)); testo.appendChild(el('h2', q[1]));
    var o = el('div', '', 'sv-op'); testo.appendChild(o);
    q[2].forEach(function (t, n) {
      o.appendChild(bottone(t, function () {
        [].forEach.call(o.children, function (b, j) { b.disabled = true; if (j === q[3]) b.className += ' si'; else if (j === n) b.className += ' no' });
        if (n === q[3]) salvate++;
        var e = el('p'); e.setAttribute('role', 'status'); e.appendChild(el('b', n === q[3] ? 'Salvata. ' : 'Questa volta no. ')); e.appendChild(document.createTextNode(q[4])); testo.appendChild(e);
        var b = bottone(i < D.gioco.length - 1 ? 'Prossima pianta' : 'Vedi il risultato', function () { i++; domanda() }); testo.appendChild(b); b.focus();
      }));
    });
  }
  function inizia() { i = salvate = 0; domanda() }
  testo.querySelector('button').addEventListener('click', inizia);

  // installazione sul telefono
  var I = $('#sv-installa'), invito, iphone = (/iphone|ipad/i.test(navigator.userAgent) || (/macintosh/i.test(navigator.userAgent) && navigator.maxTouchPoints > 1)), aperta = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () { });
  var metti = $('#sv-metti'), dove = $('#sv-telefono');
  // sul telefono il tasto c'è sempre: installa se il browser lo permette, altrimenti porta alle istruzioni
  function mostra() { metti.hidden = !invito; I.hidden = !(invito || iphone || /android/i.test(navigator.userAgent)) }
  function installa() { if (!invito) { dove.scrollIntoView({ behavior: 'smooth' }); return } invito.prompt(); invito = null; mostra() }
  if (aperta) dove.hidden = true; else mostra();
  if (iphone) dove.querySelector('.sv-passi').insertBefore($('#sv-ios'), dove.querySelector('.sv-passi').firstChild);
  addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); invito = e; mostra() });
  addEventListener('appinstalled', function () { I.hidden = dove.hidden = true });
  I.querySelector('button').addEventListener('click', installa);
  metti.querySelector('button').addEventListener('click', installa);
})();
