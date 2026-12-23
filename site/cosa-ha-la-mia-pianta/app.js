// «Cosa ha la mia pianta?»: ricerca, consigli del mese, gioco e installazione. I dati li scrive strumenti/piante.py nella pagina.
(function () {
  var D = JSON.parse(document.getElementById('pt-dati').textContent), $ = function (q) { return document.querySelector(q) };
  var MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'], mese = new Date().getMonth(), poi = (mese + 1) % 12;
  function el(t, testo, cl) { var e = document.createElement(t); if (testo) e.textContent = testo; if (cl) e.className = cl; return e }
  function semplice(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '') }
  function disegno(k) { return $('.pt-piante a[href="' + k + '.html"] svg').cloneNode(true) }

  // ricerca
  var VUOTE = ['con', 'che', 'per', 'mio', 'mia', 'del', 'della', 'cosa', 'come', 'sono', 'quando', 'perche', 'delle', 'degli'];
  function cerca(t) {
    var w = semplice(t).split(/[^a-z]+/).filter(function (x) { return x.length > 2 && VUOTE.indexOf(x) < 0 }).map(function (x) { return x.length > 4 ? x.slice(0, -1) : x });
    if (!w.length) return null;
    return D.voci.map(function (v) {
      var a = semplice(v[1] + ' ' + D.nomi[v[3]] + ' ' + v[0]), b = semplice(v[2]);
      return { v: v, n: w.reduce(function (s, x) { return s + (a.indexOf(x) >= 0 ? 3 : b.indexOf(x) >= 0 ? 1 : 0) }, 0) };
    }).filter(function (x) { return x.n }).sort(function (a, b) { return b.n - a.n }).slice(0, 6);
  }
  var campo = $('#pt-cerca'), lista = $('.trovati-t'), nota = $('.ricerca-t p');
  campo.addEventListener('input', function () {
    var r = cerca(campo.value); lista.textContent = ''; nota.textContent = r && !r.length ? 'Non c’è ancora. Prova con la pianta, per esempio «limone».' : '';
    (r || []).forEach(function (x) { var li = el('li'), a = el('a', x.v[1]); a.href = x.v[0]; li.appendChild(a); lista.appendChild(li) });
  });
  campo.addEventListener('keydown', function (e) { var a = lista.querySelector('a'); if (e.key === 'Enter' && a) location.href = a.href });

  // cosa fare questo mese, per tutte le piante o solo per le proprie
  var mie = []; try { mie = JSON.parse(localStorage.getItem('filocorto-piante') || '[]').filter(function (k) { return D.nomi[k] }) } catch (e) { mie = [] }
  function delMese() {
    var box = $('#pt-mese'), v = []; box.hidden = false; box.querySelector('h2').textContent = 'A ' + MESI[mese] + ' nell’orto';
    var scelte = box.querySelector('.pt-mie'), righe = box.querySelector('.pt-righe'); scelte.textContent = 'Le mie piante: '; righe.textContent = '';
    Object.keys(D.nomi).forEach(function (k) {
      var b = el('button', D.nomi[k]); b.type = 'button'; b.setAttribute('aria-pressed', mie.indexOf(k) >= 0);
      b.addEventListener('click', function () {
        mie = mie.indexOf(k) >= 0 ? mie.filter(function (x) { return x !== k }) : mie.concat(k);
        try { localStorage.setItem('filocorto-piante', JSON.stringify(mie)) } catch (e) { /* senza memoria funziona lo stesso */ }
        delMese(); [].forEach.call(document.querySelectorAll('.pt-mie button'), function (x) { if (x.textContent === D.nomi[k]) x.focus() });
      }); scelte.appendChild(b);
    });
    if ((mese > 9 || mese < 3) && (!mie.length || mie.indexOf('limone') >= 0)) v.push(['limone-foglie-che-cadono.html', 'Limone in vaso: riparalo dal freddo', 'limone', 'Adesso']);
    [[mese, 'Adesso'], [poi, 'Da ' + MESI[poi]]].forEach(function (m) {
      D.voci.forEach(function (x) {
        if ((!mie.length || mie.indexOf(x[3]) >= 0) && x[4].indexOf(m[0]) >= 0 && (m[0] === mese || x[4].indexOf(mese) < 0)) v.push([x[0], x[1], x[3], m[1]]);
      });
    });
    v.slice(0, 6).forEach(function (x) { var a = el('a'), s = el('span'); a.href = x[0]; a.appendChild(disegno(x[2])); s.appendChild(el('b', x[1])); s.appendChild(el('small', x[3])); a.appendChild(s); righe.appendChild(a) });
    if (!v.length) righe.appendChild(el('p', 'Per questo mese niente: si riposa.'));
  }
  delMese();

  // gioco
  var G = $('#pt-gioco'), i = 0, salvate = 0;
  function bottone(t, f, cl) { var b = el('button', t, cl || 'btn'); b.type = 'button'; b.addEventListener('click', f); return b }
  function domanda() {
    G.textContent = '';
    if (i >= D.gioco.length) {
      G.appendChild(el('h2', 'Ne hai salvate ' + salvate + ' su ' + D.gioco.length));
      G.appendChild(el('p', salvate === 5 ? 'Pollice verdissimo.' : salvate > 2 ? 'Buon pollice. Qualcuna ringrazia, qualcuna meno.' : 'Le piante ti perdonano. Leggi le schede e riprova.'));
      var r = el('div', '', 'btns'), a = el('a', 'Sfida un amico', 'btn verde');
      a.href = 'https://wa.me/?text=' + encodeURIComponent('Ho salvato ' + salvate + ' piante su ' + D.gioco.length + '. E tu? https://ilfilocorto.it/cosa-ha-la-mia-pianta/'); a.target = '_blank'; a.rel = 'noopener nofollow';
      r.appendChild(a); r.appendChild(bottone('Rigioca', inizia)); G.appendChild(r); return;
    }
    var q = D.gioco[i], d = el('div', '', 'pt-dis'); d.innerHTML = q[1];   // disegni nostri, scritti da piante.py
    G.appendChild(el('p', 'Pianta ' + (i + 1) + ' di ' + D.gioco.length, 'occhiello')); G.appendChild(el('h2', q[2])); G.appendChild(d);
    var o = el('div', '', 'pt-op'); G.appendChild(o);
    q[3].forEach(function (t, n) {
      o.appendChild(bottone(t, function () {
        [].forEach.call(o.children, function (b, j) { b.disabled = true; if (j === q[4]) b.className += ' si'; else if (j === n) b.className += ' no' });
        if (n === q[4]) salvate++;
        var e = el('p'); e.setAttribute('role', 'status'); e.appendChild(el('b', n === q[4] ? 'Salvata. ' : 'Questa volta no. ')); e.appendChild(document.createTextNode(q[5])); G.appendChild(e);
        var c = el('div', '', 'btns'), b = bottone(i < D.gioco.length - 1 ? 'Prossima pianta' : 'Vedi il risultato', function () { i++; domanda() }, 'btn verde'); c.appendChild(b); G.appendChild(c); b.focus();
      }));
    });
  }
  function inizia() { i = salvate = 0; domanda() }
  G.querySelector('button').addEventListener('click', inizia);

  // installazione sul telefono
  var I = $('#pt-installa'), invito, iphone = /iphone|ipad/i.test(navigator.userAgent), aperta = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () { });
  if (iphone && !aperta) I.hidden = false;
  addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); invito = e; I.hidden = false });
  addEventListener('appinstalled', function () { I.hidden = true });
  I.querySelector('button').addEventListener('click', function () { if (invito) { invito.prompt(); invito = null; I.hidden = true } else I.querySelector('span').textContent = 'Tocca Condividi, poi «Aggiungi alla schermata Home».' });
})();
