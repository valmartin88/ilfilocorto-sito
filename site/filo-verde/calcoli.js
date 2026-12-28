// Filo Verde: i calcolatori gratuiti (data del parto, ore per trattare, campo dal satellite, caldo in stalla).
// Tutto si calcola nel telefono. Meteo di MET Norway (zona arrotondata), immagini Sentinel-2 dall'archivio pubblico su AWS.
(() => {
  const box = document.querySelector('.sv-conto'); if (!box) return;
  const $ = q => box.querySelector(q), es = $('.sv-esito'), tasto = $('[data-pos]');
  const dire = (t, k = '') => { es.className = 'sv-esito ' + k; es.innerHTML = t };
  const nu = x => parseFloat(String(x).replace(/[^\d.,-]/g, '').replace(',', '.'));
  const giorno = d => d.toLocaleDateString('it-IT', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  const posizione = (f, fine) => {
    if (!navigator.geolocation) return dire('<p>Questo telefono non dà la posizione.</p>');
    tasto.disabled = true; dire('<p>Cerco la posizione…</p>');
    navigator.geolocation.getCurrentPosition(async p => { try { await f(p.coords.latitude, p.coords.longitude) } catch (e) { dire('<p>Non riesco a scaricare i dati. Riprova tra poco, con più rete.</p>') } tasto.disabled = false },
      () => { tasto.disabled = false; dire('<p>Non ho la posizione: controlla il permesso del telefono per questo sito.</p>') }, { timeout: 20000, maximumAge: 6e5, enableHighAccuracy: !!fine });
  };
  const meteo = async (la, lo) => {
    const r = await fetch(`https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${la.toFixed(2)}&lon=${lo.toFixed(2)}`); if (!r.ok) throw 0;
    return (await r.json()).properties.timeseries.filter(x => x.data.next_1_hours && new Date(x.time) > Date.now() - 36e5).slice(0, 48).map(x => {
      const d = x.data.instant.details; return { t: +new Date(x.time), c: d.air_temperature, v: (d.wind_speed || 0) * 3.6, u: d.relative_humidity, p: x.data.next_1_hours.details?.precipitation_amount || 0 }
    });
  };
  const fonte = (n = '') => `<p class="piccolo">Previsione di <a href="https://www.met.no/en" rel="noopener">MET Norway</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>, rielaborata.${n}</p>`;
  // l'8, l'11 e l'80% vogliono l'apostrofo
  const art = (p, s) => /^(8|11|8\d)\b/.test(s) ? p.replace(/l$/, 'll’').replace(/^ill’$/, 'l’') + s : p + ' ' + s, quanti = n => n + (n === 1 ? ' giorno' : ' giorni'), dalle = h => h === 1 ? 'dall’una' : 'dalle ' + h;
  const chiave = t => new Date(t).toDateString(), quale = t => { const n = Math.round((new Date(chiave(t)) - new Date(new Date().toDateString())) / 864e5); return ['oggi', 'domani', 'dopodomani'][n] || '' };

  const C = {
    parto() {
      const a = $('#cp-a'), d = $('#cp-d');
      const conta = () => {
        if (!d.value) return; const [y, m, g] = d.value.split('-').map(Number), n = +a.value, q = new Date(y, m - 1, g + n), o = new Date(); o.setHours(0, 0, 0, 0);
        const m1 = Math.round((q - o) / 864e5), nome = a.options[a.selectedIndex].text.toLowerCase(), f = x => x.toLocaleDateString('it-IT', { day: 'numeric', month: 'long' }), da = new Date(q), al = new Date(q), s = n < 60 ? 2 : 7;
        da.setDate(q.getDate() - s); al.setDate(q.getDate() + s);
        if (m1 < -60) return dire('<p>Con questa data il parto è già passato da tempo. Controlla il giorno della monta.</p>');
        dire(`<p>Nasce verso</p><b class="sv-gr">${giorno(q)}</b><p>${m1 > 0 ? `${m1 === 1 ? 'Manca' : 'Mancano'} ${quanti(m1)}. ` : m1 === 0 ? 'È oggi. ' : `${m1 === -1 ? 'È passato' : 'Sono passati'} ${quanti(-m1)}. `}È una media: tieniti pronto tra ${art('il', f(da))} e ${art('il', f(al))}.</p>${m1 > 0 ? '<p><button class="btn" type="button" id="cp-i">Mettilo nel calendario</button></p>' : ''}`, 'si');
        const b = $('#cp-i'); if (b) b.onclick = () => {
          const k = x => `${x.getFullYear()}${String(x.getMonth() + 1).padStart(2, '0')}${String(x.getDate()).padStart(2, '0')}`, l = document.createElement('a');
          l.href = URL.createObjectURL(new Blob([['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Filo Corto//Filo Verde//IT', 'BEGIN:VEVENT', `UID:parto-${k(q)}-${n}@ilfilocorto.it`, `DTSTAMP:${k(new Date())}T080000Z`, `DTSTART;VALUE=DATE:${k(q)}`, `SUMMARY:Parto previsto: ${nome}`, 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Parto previsto', `TRIGGER:-P${s}D`, 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR', ''].join('\r\n')], { type: 'text/calendar' }));
          l.download = 'parto.ics'; l.click()
        }
      };
      a.onchange = d.onchange = conta
    },
    trattare() {
      let qui = [42, 12.5]; // al buio non si tratta: il sole deve essere sopra l'orizzonte all'inizio e alla fine dell'ora
      const sole = (t, la, lo) => {const q=new Date(t),g=(q-new Date(q.getFullYear(),0,0))/864e5,B=2*Math.PI*(g-81)/364,d=.409*Math.sin(2*Math.PI*g/365-1.39),H=((q.getUTCHours()+q.getUTCMinutes()/60+lo/15+(9.87*Math.sin(2*B)-7.53*Math.cos(B)-1.5*Math.sin(B))/60)-12)*Math.PI/12,f=la*Math.PI/180;return Math.sin(f)*Math.sin(d)+Math.cos(f)*Math.cos(d)*Math.cos(H)>-.0145}, luce = t => sole(t, ...qui) && sole(t + 36e5, ...qui);
      const ok = (l, i) => { const x = l[i], q = new Date(x.t).getHours(); return q >= 5 && q < 20 && luce(x.t) && x.v < 12 && x.c >= 5 && x.c <= 28 && l.slice(i, i + 5).reduce((a, y) => a + y.p, 0) < .2 };
      tasto.onclick = () => posizione(async (la, lo) => {
        qui = [la, lo]; const l = await meteo(la, lo), f = []; if (l.length < 6) throw 0;
        l.forEach((x, i) => { if (!ok(l, i)) return; const u = f[f.length - 1]; u && u.b === x.t ? u.b = x.t + 36e5 : f.push({ a: x.t, b: x.t + 36e5 }) });
        const F = f.filter(x => x.b - x.a >= 72e5 && x.b > Date.now() + 36e5), o = t => new Date(t).getHours() || 24, dico = x => x.a <= Date.now() ? `Adesso, fino alle ${o(x.b)}` : `${quale(x.a).replace(/^./, y => y.toUpperCase())}, dalle ${o(x.a)} alle ${o(x.b)}`;
        // una riga per ogni giorno che ha ancora ore di luce: la sera si parte da domani. Il terzo giorno compare se la prima ora buona è lì
        const T = [...new Set(l.filter(x => luce(x.t)).map(x => chiave(x.t)))], G = T.slice(0, F.length && chiave(F[0].a) === T[2] ? 3 : 2), c = (g, h) => l.findIndex(x => chiave(x.t) === g && new Date(x.t).getHours() === h);
        const passate = G[0] === chiave(Date.now()) && c(G[0], 5) < 0, manca = c(G.at(-1), 19) < 0 && G.at(-1) !== chiave(Date.now()), W = G.some(g => quale(l.find(x => chiave(x.t) === g).t).length > 6) ? ' style="grid-template-columns:6.3em repeat(15,minmax(0,1fr))"' : '';
        const nota = passate && manca ? ' In grigio le ore già passate e quelle ancora senza previsione.' : passate ? ' Le ore di oggi già passate sono grigie.' : manca ? ' In grigio le ore ancora senza previsione.' : '';
        const st = `<div class="sv-ore" aria-hidden="true">${G.map(g => `<div${W}><b>${quale(l.find(x => chiave(x.t) === g).t).replace(/^./, y => y.toUpperCase())}</b>${[...Array(15)].map((_, k) => { const i = c(g, k + 5); return `<i class="${i < 0 ? '' : ok(l, i) ? 'si' : 'no'}"></i>` }).join('')}</div>`).join('')}<div${W}><b></b>${[...Array(15)].map((_, k) => `<span>${k % 3 === 1 ? k + 5 : ''}</span>`).join('')}</div></div>`;
        const P = l.reduce((a, x) => a + x.p, 0);
        dire((F.length ? `<b class="sv-gr">${dico(F[0])}</b><p>${F.length > 1 ? `Poi ${dico(F[1]).toLowerCase()}. ` : ''}Con la luce, poco vento e niente pioggia nelle 4 ore dopo.${P >= 5 ? ` In due giorni sono però previsti ${Math.round(P)} mm: guarda in etichetta quanto il prodotto resiste alla pioggia.` : ''}</p>` : '<b class="sv-gr">Nei prossimi due giorni no</b><p>Troppo vento, pioggia o temperatura fuori misura. Riguarda domani.</p>') + st + fonte(nota), F.length ? 'si' : 'no')
      })
    },
    caldo() {
      const thi = (c, u) => { const f = 1.8 * c + 32; return f - (.55 - .0055 * u) * (f - 58) }, T = v => v < 68 ? ['si', 'Stanno bene'] : v < 72 ? ['si', 'Comincia il fastidio'] : v < 80 ? ['no', 'Soffrono: il latte può calare'] : ['no', 'Caldo grave: raffrescale subito'];
      const conta = () => { const c = nu($('#ct-c').value), u = nu($('#ct-u').value); if (!(c > -30 && c < 60 && u >= 0 && u <= 100)) return dire('<p>Scrivi temperatura e umidità, da 0 a 100.</p>'); const v = Math.round(thi(c, u)), [k, t] = T(v); dire(`<p>THI</p><b class="sv-gr">${v}</b><p>${t}.</p>`, k) };
      $('#ct-c').oninput = $('#ct-u').oninput = () => $('#ct-c').value && $('#ct-u').value && conta();
      tasto.onclick = () => posizione(async (la, lo) => {
        const l = (await meteo(la, lo)).slice(0, 24).filter(x => x.u != null).map(x => ({ ...x, i: Math.round(thi(x.c, x.u)) })); if (!l.length) throw 0;
        const m = l.reduce((a, b) => b.i > a.i ? b : a), n = l.filter(x => x.i >= 72), [k, t] = T(m.i);
        dire(`<p>THI più alto nelle prossime 24 ore</p><b class="sv-gr">${m.i}</b><p>${t}. ${n.length ? `Sarà sopra 72 per ${n.length} ${n.length > 1 ? 'ore' : 'ora'}, a partire ${dalle(new Date(n[0].t).getHours())}. In stalla può fare più caldo che fuori.` : `Verso le ${new Date(m.t).getHours()}.`}</p>` + fonte(), k)
      })
    },
    satellite() {
      const S2 = 'https://sentinel-cogs.s3.us-west-2.amazonaws.com/', R = Math.PI / 180, L = 250;
      const utm = (la, lo) => {
        const z = Math.floor((lo + 180) / 6) + 1, a = 6378137, e = .00669438, k = .9996, f = la * R, l = (lo - (z * 6 - 183)) * R, q = e / (1 - e), N = a / Math.sqrt(1 - e * Math.sin(f) ** 2), T = Math.tan(f) ** 2, C = q * Math.cos(f) ** 2, A = l * Math.cos(f),
          M = a * ((1 - e / 4 - 3 * e * e / 64 - 5 * e ** 3 / 256) * f - (3 * e / 8 + 3 * e * e / 32 + 45 * e ** 3 / 1024) * Math.sin(2 * f) + (15 * e * e / 256 + 45 * e ** 3 / 1024) * Math.sin(4 * f) - 35 * e ** 3 / 3072 * Math.sin(6 * f));
        return { z, E: k * N * (A + (1 - T + C) * A ** 3 / 6 + (5 - 18 * T + T * T + 72 * C - 58 * q) * A ** 5 / 120) + 5e5, N: k * (M + N * Math.tan(f) * (A * A / 2 + (5 - T + 9 * C + 4 * C * C) * A ** 4 / 24 + (61 - 58 * T + T * T + 600 * C - 330 * q) * A ** 6 / 720)) }
      };
      const griglia = (la, u) => `${u.z}/${'CDEFGHJKLMNPQRSTUVWX'[Math.floor((la + 80) / 8)]}/${['ABCDEFGH', 'JKLMNPQR', 'STUVWXYZ'][(u.z - 1) % 3][Math.floor(u.E / 1e5) - 1]}${(u.z % 2 ? 'ABCDEFGHJKLMNPQRSTUV' : 'FGHJKLMNPQRSTUVABCDE')[Math.floor(u.N / 1e5) % 20]}`;
      let lib; const geotiff = () => lib || (lib = new Promise((s, n) => { const e = document.createElement('script'); e.src = 'geotiff.js'; e.onload = () => s(window.GeoTIFF); e.onerror = () => { lib = null; n() }; document.head.append(e) }));
      const leggi = async (p, b, u) => { const G = await geotiff(), i = await (await G.fromUrl(S2 + p + b + '.tif')).getImage(), [X, Y] = i.getOrigin(), m = Math.abs(i.getResolution()[0]), x = Math.round((u.E - L - X) / m), y = Math.round((Y - u.N - L) / m), n = Math.round(2 * L / m); return { r: await i.readRasters({ window: [x, y, x + n, y + n] }), n } };
      const mese = async (t, k) => { const d = new Date(); d.setDate(1); d.setMonth(d.getMonth() - k); const x = await (await fetch(`${S2}?list-type=2&delimiter=/&prefix=sentinel-s2-l2a-cogs/${t}/${d.getFullYear()}/${d.getMonth() + 1}/`)).text(); return [...x.matchAll(/<Prefix>([^<]*_(\d{4})(\d\d)(\d\d)_\d_L2A\/)<\/Prefix>/g)].map(q => ({ p: q[1], d: new Date(+q[2], q[3] - 1, +q[4]) })) };
      const tela = (n, f) => { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'), d = x.createImageData(n, n); for (let i = 0; i < n * n; i++) { const q = f(i); d.data.set([q[0], q[1], q[2], 255], i * 4) } x.putImageData(d, 0, 0); return c.toDataURL() };
      const colore = v => { const P = [[0, [150, 105, 70]], [.2, [214, 170, 100]], [.4, [243, 214, 120]], [.6, [110, 165, 80]], [.85, [20, 80, 45]]]; let i = 0; while (i < 3 && v > P[i + 1][0]) i++; const f = Math.max(0, Math.min(1, (v - P[i][0]) / (P[i + 1][0] - P[i][0]))); return P[i][1].map((x, j) => x + (P[i + 1][1][j] - x) * f) };
      const guarda = async (la, lo) => {
        if (!(la > 27 && la < 72 && lo > -32 && lo < 45)) return dire('<p>Funziona in Europa. Controlla le coordinate: prima la latitudine, poi la longitudine.</p>');
        dire('<p>Cerco un giorno senza nuvole…</p>'); const u = utm(la, lo), t = griglia(la, u), v = [];
        for (let k = 0; k < 3; k++) { v.push(...await mese(t, k)); if (k && v.length > 14) break } v.sort((a, b) => b.d - a.d); let q;
        for (const x of v.slice(0, 15)) { const s = (await leggi(x.p, 'SCL', u)).r[0]; if ([...s].filter(z => [0, 1, 3, 8, 9, 10].includes(z)).length / s.length < .08) { q = x; break } }
        if (!q) return dire('<p>Negli ultimi due mesi qui ci sono sempre state nuvole. Riprova tra qualche giorno.</p>');
        dire('<p>Trovata. Scarico le immagini…</p>'); const [T, r, n] = await Promise.all(['TCI', 'B04', 'B08'].map(b => leggi(q.p, b, u))), nd = i => { const s = n.r[0][i] + r.r[0][i]; return s ? (n.r[0][i] - r.r[0][i]) / s : 0 };
        const lu = Math.max(1, Math.min(4, 215 / ([...T.r[0], ...T.r[1], ...T.r[2]].sort((x, y) => x - y)[Math.floor(T.n * T.n * 3 * .97)] || 215))), foto = tela(T.n, i => [0, 1, 2].map(j => Math.min(255, T.r[j][i] * lu))), vig = tela(n.n, i => colore(nd(i))), c = (n.n - 1) / 2; let so = 0, k = 0; for (let i = 0; i < n.n * n.n; i++) if (Math.hypot(i % n.n - c, Math.floor(i / n.n) - c) < 2.6) { so += nd(i); k++ }
        const g = Math.floor((Date.now() - q.d) / 864e5), V = Math.max(0, Math.round(so / k * 100));
        dire(`<p>${giorno(q.d).replace(/^./, y => y.toUpperCase())}${g > 1 ? `, ${g} giorni fa` : ''}</p><b class="sv-gr">Vigore ${V} su 100</b><p>Nel punto al centro. ${V < 25 ? 'Quasi solo terra, oppure piante a riposo.' : V < 45 ? 'Poche foglie, o piante distanti tra loro.' : V < 65 ? 'Vegetazione media.' : 'Vegetazione fitta.'}</p>
<div class="sv-sat"><figure><div><img src="${foto}" alt="Foto dal satellite, mezzo chilometro per lato"><i></i></div><figcaption>La foto</figcaption></figure><figure><div><img src="${vig}" alt="Mappa del vigore: verde dove le piante sono più fitte"><i></i></div><figcaption>Il vigore: marrone poco, verde scuro tanto</figcaption></figure></div>
<p>Tocca una delle due immagini per spostarti.</p><p class="piccolo">Contiene dati Copernicus Sentinel ${q.d.getFullYear()} modificati.</p>`, 'si');
        es.querySelectorAll('.sv-sat img').forEach(m => m.onclick = e => { const b = m.getBoundingClientRect(), x = ((e.clientX - b.left) / b.width - .5) * 2 * L, y = ((e.clientY - b.top) / b.height - .5) * 2 * L; vai(la - y / 110540, lo + x / (111320 * Math.cos(la * R))) })
      };
      const vai = async (la, lo) => { $('#cs-c').value = la.toFixed(5) + ', ' + lo.toFixed(5); try { await guarda(la, lo) } catch (e) { dire('<p>Non riesco a scaricare le immagini. Riprova con più rete.</p>') } };
      tasto.onclick = () => posizione(vai, 1);
      $('#cs-f').onsubmit = e => { e.preventDefault(); const m = $('#cs-c').value.match(/(-?\d{1,2}[.,]\d+)\s*[,; ]\s*(-?\d{1,3}[.,]\d+)/); if (!m) return dire('<p>Scrivi due numeri, per esempio 41.0935, 14.7502.</p>'); vai(nu(m[1]), nu(m[2])) }
    }
  };
  C[box.dataset.c]()
})();
