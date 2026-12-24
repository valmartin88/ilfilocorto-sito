// Filo Verde – cosa scrivere nell'avviso della mattina e della sera.
// Lo stesso conto serve all'app, che lo mostra in anteprima, e a sw.js, che lo fa ad app chiusa. Qui niente rete e niente memoria: entrano i dati, esce il testo.
// Dati: {pos:[lat,lon], colt:[[nome,coltura]], stalla:1 animali da latte, capi:1 animali, tratta:1, piano:[{d:'2027-01-08', t:'testo, {g} diventa oggi o domani', k:0 importante | 1 lavoro da fare | 2 promemoria}], ore:[...], immagine:1 se il satellite ha un'immagine nuova}
// Ore del meteo: {t inizio, c gradi, v vento km/h, p pioggia nell'ora, u umidità}

// al buio non si tratta: il sole deve essere sopra l'orizzonte all'inizio e alla fine dell'ora
const fvSole = (t, la, lo) => {
  const q = new Date(t), g = (q - new Date(q.getFullYear(), 0, 0)) / 864e5, B = 2 * Math.PI * (g - 81) / 364, d = .409 * Math.sin(2 * Math.PI * g / 365 - 1.39),
    H = ((q.getUTCHours() + q.getUTCMinutes() / 60 + lo / 15 + (9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B)) / 60) - 12) * Math.PI / 12, f = la * Math.PI / 180;
  return Math.sin(f) * Math.sin(d) + Math.cos(f) * Math.cos(d) * Math.cos(H) > -.0145;
};
// un'ora va bene per trattare se è giorno, il vento è sotto i 12 km/h, non piove in quell'ora e nelle 4 dopo, e ci sono tra 5 e 28 gradi
const fvOk = (l, i, luce) => { const x = l[i], q = new Date(x.t).getHours(); return q >= 5 && q < 20 && luce(x.t) && x.v < 12 && x.c >= 5 && x.c <= 28 && l.slice(i, i + 5).reduce((a, y) => a + y.p, 0) < .2 };
// almeno due ore di fila
const fvFinestre = (l, luce) => { const f = []; l.forEach((x, i) => { if (!fvOk(l, i, luce)) return; const u = f[f.length - 1]; u && u.b === x.t ? u.b = x.t + 36e5 : f.push({ a: x.t, b: x.t + 36e5 }) }); return f.filter(x => x.b - x.a >= 72e5) };
// la risposta di MET Norway, ora per ora
const fvOre = (j, adesso) => j.properties.timeseries.map(x => ({ t: Date.parse(x.time), ...x.data })).filter(x => x.next_1_hours && x.t > adesso - 36e5 && x.t < adesso + 1728e5)
  .map(x => ({ t: x.t, c: x.instant.details.air_temperature, v: Math.round((x.instant.details.wind_speed || 0) * 3.6), p: (x.next_1_hours.details || {}).precipitation_amount || 0, u: Math.round(x.instant.details.relative_humidity == null ? 60 : x.instant.details.relative_humidity) }));

const fvIso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const fvN = n => (Math.round(n) === 0 ? 0 : Math.round(n)).toString().replace('-', '−');
const fvE = l => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' e ' + l[l.length - 1];
const fvAlle = o => o === 1 ? 'all’una' : o === 0 ? 'a mezzanotte' : 'alle ' + o;
const fvDalle = (a, b) => (a === 1 ? 'dall’una' : 'dalle ' + a) + ' ' + fvAlle(b);

// Sotto quanti gradi una notte fa danni, per coltura e per mese (0 = gennaio). Le stesse soglie degli avvisi dentro l'app; per le altre colture il gelo conta quando le piante sono in vegetazione.
const fvGelo = (col, m) => col === 'limone' ? 2 : col === 'vite' ? (m > 1 && m < 5 ? 1 : null) : col === 'pomodoro' ? (m === 3 || m === 4 || m === 9 ? 1 : null) : m > 1 && m < 5 || m === 9 ? 0 : null;

// L'avviso: {titolo, testo, forte}. Con `sera` parla di domani e della notte in mezzo.
const fvAvviso = (D, ore, adesso, sera) => {
  const g = new Date(adesso); if (sera) g.setDate(g.getDate() + 1);
  const d = fvIso(g), dopo = new Date(g.getFullYear(), g.getMonth(), g.getDate() + 1), Oggi = sera ? 'Domani' : 'Oggi', forti = [], righe = [];
  const l = (ore || []).filter(x => x.t > +adesso - 36e5), di = l.filter(x => fvIso(new Date(x.t)) === d);
  let testa = '';
  if (l.length > 5) {
    // la notte che viene: da adesso alle 9 della mattina dopo
    const fine = sera ? new Date(g.getFullYear(), g.getMonth(), g.getDate(), 10) : new Date(dopo.getFullYear(), dopo.getMonth(), dopo.getDate(), 9);
    const f = l.filter(x => x.t < +fine).reduce((a, x) => !a || x.c < a.c ? x : a, null), h = f && new Date(f.t).getHours(), m = f && new Date(f.t).getMonth();
    const quando = f && (sera || +new Date(f.t) >= +dopo - 108e5 ? 'Stanotte' : 'Stamattina');
    const chi = f ? (D.colt || []).filter(c => { const s = fvGelo(c[1], m); return s != null && f.c <= s }).map(c => c[0]) : [];
    if (chi.length) forti.push(`${quando} ${f.c < .5 ? 'gela' : 'vicino allo zero'}: ${fvN(f.c)}° ${fvAlle(h)}. Proteggi le piante: ${fvE(chi.slice(0, 3))}`);
    else if (D.capi && f && f.c <= -3) forti.push(`${quando} ${fvN(f.c)}° ${fvAlle(h)}: può gelare l’acqua degli animali`);
    if (di.length) {
      const T = di.map(x => x.c), v = Math.max(...di.map(x => x.v)), p = di.reduce((a, x) => a + x.p, 0);
      testa = `${Oggi} da ${fvN(Math.min(...T))}° a ${fvN(Math.max(...T))}°${v >= 50 ? '' : v >= 18 ? ', c’è vento' : ', poco vento'}${p >= 5 ? '' : p >= .5 ? ', qualche goccia' : ''}`;
      if (v >= 50) forti.push(`${Oggi} vento forte, fino a ${v} km/h`);
      if (p >= 5) { const w = di.findIndex(x => x.p >= .2); righe.push(`${Oggi} pioggia${w > 1 ? ' ' + fvAlle(new Date(di[w].t).getHours()).replace(/^a/, 'da') : ''}, circa ${Math.round(p)} mm`) }
      if (D.stalla) { const q = di.filter(x => { const F = 1.8 * x.c + 32; return F - (.55 - .0055 * x.u) * (F - 58) >= 72 }); if (q.length > 1) forti.push(`${Oggi} caldo in stalla ${fvDalle(new Date(q[0].t).getHours(), new Date(q[q.length - 1].t + 36e5).getHours() || 24)}: acqua fresca e ombra`) }
      if (D.tratta && D.pos) { const w = fvFinestre(l, t => fvSole(t, D.pos[0], D.pos[1]) && fvSole(t + 36e5, D.pos[0], D.pos[1])).filter(x => fvIso(new Date(x.a)) === d); righe.push(w.length ? `Per trattare: ${w.slice(0, 2).map(x => fvDalle(new Date(x.a).getHours(), new Date(x.b).getHours() || 24)).join(' e ')}` : `${Oggi} meglio non trattare`) }
    }
  }
  const P = (D.piano || []).map(x => ({ ...x, t: String(x.t).replace('{g}', sera ? 'domani' : 'oggi').replace(/^./, c => c.toUpperCase()) })), sue = P.filter(x => x.d === d), fare = sue.filter(x => x.k === 1), tardi = P.filter(x => x.k === 1 && x.d < d);
  sue.filter(x => !x.k).forEach(x => forti.push(x.t)); // le cose che cambiano la giornata: attese finite, parti, scadenze vicine
  if (fare.length) righe.unshift(`Da fare: ${fare.slice(0, 3).map(x => x.t).join('; ')}${fare.length > 3 ? `; e altri ${fare.length - 3}` : ''}`);
  sue.filter(x => x.k === 2).forEach(x => righe.push(x.t));
  if (D.immagine) righe.push('C’è un’immagine nuova dal satellite: apri l’app e guardo se una parte del campo peggiora');
  if (tardi.length) righe.push(tardi.length === 1 ? `In ritardo: ${tardi[0].t}` : `${tardi.length} lavori in ritardo`);
  const tutto = [...forti, ...righe], forte = forti.length > 0 || fare.length > 0;
  // il titolo è la prima cosa, tagliata alla prima frase; il resto va sotto
  let titolo = tutto.shift() || (testa ? `${Oggi} niente di urgente` : `${Oggi} niente in programma`); const k = titolo.indexOf('. ');
  if (k > 0) { tutto.unshift(titolo.slice(k + 2)); titolo = titolo.slice(0, k) }
  if (testa) tutto.push(testa); else if (D.pos) tutto.push('Il meteo non è arrivato: apri l’app per vederlo'); // mai far credere che non geli
  return { titolo, testo: tutto.map(x => x + '.').join('\n') || 'Apri l’app per vedere la giornata.', forte };
};
