/* Filo Verde: i conti da campo. Gli stessi nell'app e nelle pagine pubbliche: qui la matematica, in strumenti/conti.json le domande.
   Solo aritmetica: dosi, razioni e concimazioni le decidono etichetta, tecnico e veterinario. Ogni conto torna {g: numero grande, s: cosa vuol dire, l: righe} oppure null se manca un dato */
const CONTI_F = (() => {
  const n = (x, d = 0) => Number(x).toLocaleString('it-IT', { maximumFractionDigits: d, useGrouping: 'always' });
  // pesi e volumi nella misura più comoda: 0,4 kg diventa 400 g
  const kg = x => x >= 1 ? n(x, x < 100 ? 2 : 0) + ' kg' : n(x * 1000, x < .01 ? 1 : 0) + ' g', lt = x => x >= 1 ? un(n(x, x < 100 ? 2 : 0), 'litro', 'litri') : n(x * 1000, x < .01 ? 1 : 0) + ' ml';
  // una sola cosa al singolare: 1 litro, 2 litri
  const un = (t, s, p) => t + ' ' + (t === '1' ? s : p);
  const eu = x => n(x) === n(x, 2) ? n(x) + ' €' : Number(x).toLocaleString('it-IT', { minimumFractionDigits: 2, maximumFractionDigits: 2, useGrouping: 'always' }) + ' €';
  const ore = h => { const m = Math.round(h * 60), a = Math.floor(m / 60), b = m % 60; return a ? `${a} ${a === 1 ? 'ora' : 'ore'}${b ? ` e ${un(b + '', 'minuto', 'minuti')}` : ''}` : un(b + '', 'minuto', 'minuti') };
  const area = m => m >= 1e4 ? un(n(m / 1e4, 4), 'ettaro', 'ettari') : n(m) + ' m²', pos = (...x) => x.every(y => y > 0);
  // tabella Laffort (gradi Brix, Oechsle, grammi di zucchero in un litro) e passaggio da Babo a Oechsle della Klosterneuburger Mostwaage
  const T = [[10, 40, 84.9], [12, 48.4, 106.8], [13, 52.6, 117.6], [14, 56.8, 129], [15, 61.1, 138.9], [16, 65.4, 150.5], [17, 69.8, 162.2], [18, 74.1, 172.2], [19, 78.5, 183.5], [20, 83, 195.3], [21, 87.5, 206.7], [22, 92, 217.6], [23, 96.5, 228.5], [24, 101.1, 240.1], [25, 105.7, 253], [26, 110.3, 263], [27, 115, 274.8], [28, 119.7, 287.3], [29, 124.4, 297.5], [30, 129.2, 310.1], [32, 138.9, 334.5]];
  const lin = (v, da, a) => { const i = T.findIndex(r => r[da] >= v); if (i < 1) return v === T[0][da] ? T[0][a] : NaN; const p = T[i - 1], q = T[i]; return p[a] + (q[a] - p[a]) * (v - p[da]) / (q[da] - p[da]) };
  const F = {
    botte(v) {
      if (!pos(v.ha, v.acqua, v.botte, v.dose)) return null;
      const A = v.ha * v.acqua, liq = v.mis[0] === 'l' || v.mis[0] === 'm', mille = /^(gha|ghl|mlha|mlhl)$/.test(v.mis) ? 1000 : 1;
      const tot = (/hl$/.test(v.mis) ? v.dose * A / 100 : v.dose * v.ha) / mille, q = liq ? lt : kg, N = Math.floor(A / v.botte + 1e-9), R = A - N * v.botte;
      const altro = [['Acqua in tutto', n(A) + ' litri'], ['Prodotto in tutto', q(tot)]];
      if (N < 1 || N === 1 && R < 1) return { g: q(tot), s: `di prodotto in ${n(A)} litri d’acqua. Basta un pieno${N < 1 ? ', non completo' : ''}`, l: [['Dose per ettaro', q(tot / v.ha)]] };
      return { g: q(tot / A * v.botte), s: `di prodotto a ogni pieno da ${n(v.botte)} litri`, l: [['Pieni completi', n(N)], ...(R >= 1 ? [['Ultimo pieno', `${n(R)} litri e ${q(tot / A * R)}`]] : []), ...altro] }
    },
    taratura(v) {
      if (!pos(v.q, v.n, v.s, v.l)) return null; const k = 360 / v.s, V = 600 * v.q * v.n / (k * v.l);
      return { g: n(V) + ' litri', s: 'per ettaro', l: [['Velocità', n(k, 1) + ' km/h'], ['Tempo per un ettaro', ore(10 / (k * v.l)) + ', senza le svolte'], ['Tutti gli ugelli insieme', n(v.q * v.n, 1) + ' litri al minuto']] }
    },
    concime(v) {
      if (!pos(v.u, v.t, v.ha, v.s) || v.t > 100) return null; const a = v.u / v.t * 100, t = a * v.ha;
      return { g: n(t) + ' kg', s: v.ha === 1 ? 'di concime per il tuo ettaro' : `di concime per ${n(v.ha, 2)} ettari`, l: [['Per ettaro', n(a) + ' kg'], ['Sacchi da ' + n(v.s, 1) + ' kg', n(Math.ceil(t / v.s - 1e-9))]] }
    },
    piante(v) {
      if (!pos(v.f, v.p, v.ha)) return null; const a = 1e4 / (v.f * v.p);
      return { g: n(a * v.ha), s: v.ha === 1 ? 'piante in un ettaro' : `piante in ${n(v.ha, 2)} ettari`, l: [...(v.ha === 1 ? [] : [['Per ettaro', n(a)]]), ['Spazio di ogni pianta', n(v.f * v.p, 2) + ' m²'], ['Metri di fila per ettaro', n(1e4 / v.f)]] }
    },
    semina(v) {
      if (!pos(v.pm, v.mille, v.g, v.ha) || v.g > 100) return null; const a = v.pm * v.mille / v.g;
      return { g: n(a * v.ha, a * v.ha < 100 ? 1 : 0) + ' kg', s: v.ha === 1 ? 'di semente per ettaro' : `di semente per ${n(v.ha, 2)} ettari`, l: [...(v.ha === 1 ? [] : [['Per ettaro', n(a, a < 100 ? 1 : 0) + ' kg']]), ['Semi da mettere, per metro quadrato', n(v.pm / v.g * 100)]] }
    },
    irriga(v) {
      if (!pos(v.l, v.n, v.p)) return null; const h = v.l / (v.n * v.p);
      return { g: ore(h), s: 'di acqua aperta', l: [['Ogni ora, a pianta', n(v.n * v.p, 1) + ' litri'], ...(v.pt > 0 ? [['Acqua in tutto', v.pt * v.l >= 1000 ? n(v.pt * v.l / 1000, 1) + ' metri cubi' : n(v.pt * v.l) + ' litri'], ['Portata che serve', n(v.pt * v.n * v.p / 60, 1) + ' litri al minuto']] : [])] }
    },
    mosto(v) {
      if (!pos(v.g)) return null; const oe = v.s === 'oe' ? v.g : v.s === 'brix' ? lin(v.g, 0, 1) : v.g * (4.54 + .022 * v.g), z = lin(oe, 1, 2); if (!(z > 0)) return { g: 'Fuori scala', s: 'Il conto vale per mosti da 9 a 26 gradi Babo, da 10 a 32 Brix, da 40 a 139 Oechsle', l: [] };
      const ba = (Math.sqrt(4.54 ** 2 + .088 * oe) - 4.54) / .044;
      return { g: `${n(z / 18, 1)}–${n(z / 16.83, 1)}%`, s: 'di alcol, se fermenta tutto lo zucchero', l: [['Zuccheri', n(z) + ' grammi al litro'], ...[['babo', 'Gradi Babo', ba], ['brix', 'Gradi Brix', lin(oe, 1, 0)], ['oe', 'Gradi Oechsle', oe]].filter(r => r[0] !== v.s).map(r => [r[1], n(r[2], r[0] === 'oe' ? 0 : 1)])] }
    },
    resa(v) {
      if (!pos(v.kg, v.o)) return null; const k = v.u === 'l' ? v.o * .916 : v.o, L = k / .916, r = k / v.kg * 100; if (r > 40) return null;
      return { g: n(r, 1) + '%', s: 'di resa', l: [['Olio', `${n(k, 1)} kg, circa ${un(n(L, 1), 'litro', 'litri')}`], ['Olive per un litro', n(v.kg / L, 1) + ' kg'], ...(v.f > 0 ? [['Ogni litro ti costa', eu(v.f / L)]] : [])] }
    },
    cala(v) {
      if (!pos(v.a, v.b)) return null; const t = (v.c || 0) * v.a + (v.x || 0);
      return { g: n(v.b / v.a * 100, 1) + '%', s: 'di resa', l: [['Per un chilo finito servono', n(v.a / v.b, 1) + ' kg o litri'], ...(t > 0 ? [['Un chilo finito ti costa', eu(t / v.b)], ['Spesa in tutto', eu(t)]] : [])] }
    },
    vasetti(v) {
      if (!pos(v.kg, v.g)) return null; const N = Math.floor(v.kg * 1000 / v.g + 1e-9), c = (v.cp || 0) * v.g / 1000 + (v.cv || 0), R = v.kg * 1000 - N * v.g;
      return { g: n(N), s: N === 1 ? 'vasetto pieno' : 'vasetti pieni', l: [...(R >= 1 ? [['Avanzano', n(R) + ' grammi']] : []), ...(c > 0 ? [['Ogni vasetto ti costa', eu(c)], ['Tutti insieme', eu(c * N)]] : [])] }
    },
    salamoia(v) {
      if (!pos(v.l, v.p) || v.p >= 27) return v.p >= 27 ? { g: 'Troppo', s: 'L’acqua fredda non scioglie più di circa 26 grammi di sale ogni 100 di salamoia', l: [] } : null; const a = 1000 * v.p / (100 - v.p);
      return { g: kg(a * v.l / 1000), s: `di sale in ${un(n(v.l, 1), 'litro', 'litri')} d’acqua`, l: [['In ogni litro', n(a) + ' grammi']] }
    },
    prezzo(v) {
      if (!pos(v.c) || !(v.r >= 0)) return null; const s = v.c * (1 + v.r / 100), i = parseFloat(v.i) || 0;
      return { g: eu(s * (1 + i / 100)), s: i ? 'IVA compresa' : 'prezzo di vendita', l: [...(i ? [['Senza IVA', eu(s)], ['IVA', eu(s * i / 100)]] : []), ['Ti restano', `${eu(s - v.c)}, il ${n((s - v.c) / s * 100, 1)}% del prezzo${i ? ' senza IVA' : ''}`]] }
    },
    fieno(v) {
      if (!pos(v.n, v.k, v.g, v.b) || v.s >= 100) return null; const t = v.n * v.k * v.g / (1 - (v.s || 0) / 100);
      return { g: n(Math.ceil(t / v.b - 1e-9)), s: t / v.b <= 1 ? 'balla' : 'balle', l: [['Fieno in tutto', n(t / 100) + ' quintali'], ['Ogni giorno', n(v.n * v.k) + ' kg mangiati']] }
    },
    trattore(v) {
      if (!pos(v.g, v.e, v.o) || !(v.a >= 0)) return null; const c = v.g * v.e, f = v.a / v.o, m = v.m || 0;
      return { g: eu(c + f + m), s: 'all’ora', l: [['Gasolio', eu(c)], ['Spese dell’anno', eu(f)], ...(m ? [['Chi guida', eu(m)]] : [])] }
    },
    pioggia(v) {
      if (!pos(v.mm, v.ha)) return null; const m3 = v.mm * (v.u === 'mq' ? v.ha / 1e4 : v.ha) * 10;
      return { g: m3 >= 1 ? un(n(m3), 'metro cubo', 'metri cubi') : un(n(m3 * 1000), 'litro', 'litri'), s: 'd’acqua su tutto il terreno', l: [['Per metro quadrato', n(v.mm, 1) + (v.mm === 1 ? ' litro' : ' litri')], ['In litri', n(m3 * 1000)]] }
    },
    lati(v) {
      const er = (a, b, c) => { const p = (a + b + c) / 2, x = p * (p - a) * (p - b) * (p - c); return x > 0 ? Math.sqrt(x) : NaN }; let m;
      if (v.f === 'ret') { if (!pos(v.a, v.b)) return null; m = v.a * v.b } else if (v.f === 'tri') { if (!pos(v.a, v.b, v.c)) return null; m = er(v.a, v.b, v.c) } else { if (!pos(v.a, v.b, v.c, v.d, v.e)) return null; m = er(v.a, v.b, v.e) + er(v.c, v.d, v.e) }
      if (!(m > 0)) return { g: 'Non si chiude', s: 'Con queste misure la figura non si può disegnare: ricontrolla i lati', l: [] };
      return { g: area(m), s: 'di terreno', m, l: [m >= 1e4 ? ['In metri quadrati', n(m)] : ['In ettari', n(m / 1e4, 4)], ['Giro completo', n(v.f === 'ret' ? 2 * (v.a + v.b) : v.a + v.b + v.c + (v.f === 'qua' ? v.d : 0)) + ' metri']] }
    }
  };
  // 1.500 è millecinquecento, 1,5 è uno e mezzo, 0.5 è mezzo
  F.numero = t => { t = String(t ?? '').replace(/[^\d.,-]/g, ''); if (!t) return NaN; if (t.includes(',')) t = t.replace(/\./g, '').replace(',', '.'); else if (/^\d{1,3}(\.\d{3})+$/.test(t)) t = t.replace(/\./g, ''); return parseFloat(t) };
  F.fai = (k, campi, v) => { const x = {}; for (const c of campi) { if (c.se && !Object.entries(c.se).every(([a, b]) => b.includes(v[a]))) continue; const t = String(v[c.k] ?? '').trim(); if (c.o) x[c.k] = t || Object.keys(c.o)[0]; else { x[c.k] = F.numero(t); if (!t && !c.f) return null } } return F[k](x) };
  return F
})();
/* --- fin qui anche nell'app --- */
(() => {
  document.querySelectorAll('form[data-conto]').forEach(f => {
    const D = JSON.parse(f.querySelector('script[type="application/json"]').textContent), R = f.querySelector('.ct-r'), h = s => String(s).replace(/[&<>]/g, c => '&#' + c.charCodeAt(0) + ';');
    const conta = () => {
      const v = Object.fromEntries(new FormData(f)); for (const c of D) if (c.se) f.querySelector(`[data-se="${c.k}"]`).hidden = !Object.entries(c.se).every(([a, b]) => b.includes(v[a]));
      const r = CONTI_F.fai(f.dataset.conto, D, v); R.className = 'ct-r sv-esito' + (r ? ' si' : ''); R.innerHTML = r ? `<b class="sv-gr">${h(r.g)}</b><p>${h(r.s)}</p>${r.l.map(x => `<div class="ct-l"><span>${h(x[0])}</span><b>${h(x[1])}</b></div>`).join('')}` : '<p>Scrivi i tuoi numeri: il conto si fa da solo.</p>'
    };
    f.addEventListener('input', conta); f.addEventListener('submit', e => e.preventDefault()); conta()
  })
})();
