// «Filo Verde»: ricerca, consigli del mese, gioco e installazione. I dati li scrive strumenti/piante.py nella pagina.
(function () {
  var D = JSON.parse(document.getElementById('sv-dati').textContent), $ = function (q) { return document.querySelector(q) };
  var MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'], mese = new Date().getMonth(), poi = (mese + 1) % 12;
  function el(t, testo, cl) { var e = document.createElement(t); if (testo) e.textContent = testo; if (cl) e.className = cl; return e }
  function semplice(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '') }

  // ricerca
  var VUOTE = ['con', 'che', 'per', 'mio', 'mia', 'del', 'della', 'cosa', 'come', 'sono', 'quando', 'perche', 'delle', 'degli'];
  function cerca(t) {
    var w = semplice(t).split(/[^a-z]+/).filter(function (x) { return x.length > 2 && VUOTE.indexOf(x) < 0 }).map(function (x) { return x.length > 4 ? x.slice(0, -1) : x });
    if (!w.length) return null;
    return D.voci.map(function (v) {
      var a = semplice(v[1] + ' ' + (D.nomi[v[3]] || '') + ' ' + v[0]), b = semplice(v[2]);
      return { v: v, n: (/^cosa-piantare/.test(v[0]) && !/semin|orto|piantar/.test(semplice(t)) ? 0.5 : MESI.some(function (m) { return semplice(t).indexOf(m) >= 0 && v[0].indexOf(m) > 0 }) ? 3 : 1) * w.reduce(function (s, x) { return s + (a.indexOf(x) >= 0 ? 3 : b.indexOf(x) >= 0 ? 1 : 0) }, 0) };
    }).filter(function (x) { return x.n }).sort(function (a, b) { var q = semplice(t).trim(); return b.n - a.n || (semplice(b.v[1]).indexOf(q + ',') === 0) - (semplice(a.v[1]).indexOf(q + ',') === 0) }).slice(0, 6);
  }
  var campo = $('#sv-cerca'), lista = $('.sv-trovati'), nota = $('.sv-nota');
  campo.addEventListener('input', function () {
    var r = cerca(campo.value); lista.textContent = ''; nota.textContent = r && !r.length ? 'Non c’è ancora. Prova con una parola sola, per esempio «limone» o «afidi».' : '';
    (r || []).forEach(function (x) { var li = el('li'), a = el('a', x.v[1]); a.href = x.v[0]; li.appendChild(a); lista.appendChild(li) });
  });
  campo.addEventListener('keydown', function (e) { var a = lista.querySelector('a'); if (e.key === 'Enter' && a) location.href = a.href });

  // il tasto delle semine porta al mese in corso
  var S = $('#sv-semina'); S.href = 'cosa-piantare-a-' + MESI[mese] + '.html'; S.querySelector('b').textContent = 'Cosa piantare ' + D.a[mese];

  // filtro per pianta
  var filtri = $('.sv-filtri'); filtri.hidden = false;
  filtri.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    [].forEach.call(filtri.children, function (x) { x.setAttribute('aria-pressed', x === b) });
    [].forEach.call(document.querySelectorAll('#sv-tutte .sv-carta'), function (c) { c.hidden = !!b.dataset.k && c.dataset.k !== b.dataset.k });
  });

  // cosa fare questo mese, per tutte le piante o solo per le proprie
  var mie = []; try { mie = JSON.parse(localStorage.getItem('filocorto-piante') || '[]').filter(function (k) { return D.nomi[k] }) } catch (e) { mie = [] }
  function delMese(fuoco) {
    var v = [], scelte = $('#sv-mie'), righe = $('#sv-fare'); $('#sv-adesso').textContent = 'Da fare ' + D.a[mese];
    scelte.hidden = false; scelte.textContent = ''; scelte.appendChild(el('small', 'Scegli le tue piante')); righe.textContent = '';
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
  var I = $('#sv-installa'), invito, iphone = /iphone|ipad/i.test(navigator.userAgent), aperta = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () { });
  if (iphone && !aperta) I.hidden = false;
  addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); invito = e; I.hidden = false });
  addEventListener('appinstalled', function () { I.hidden = true });
  I.querySelector('button').addEventListener('click', function () { if (invito) { invito.prompt(); invito = null; I.hidden = true } else I.querySelector('span').textContent = 'Tocca Condividi, poi «Aggiungi alla schermata Home».' });
})();
