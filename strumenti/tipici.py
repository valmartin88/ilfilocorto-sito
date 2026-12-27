"""«L'Italia da assaggiare»: la mappa dei prodotti tipici e una scheda per ogni prodotto, in site/prodotti-tipici/ (la chiama build.py).

I testi delle schede sono in tipici_schede.py: una voce per prodotto. Per ogni regione c'è anche una pagina con l'elenco completo (tipici_elenco.json):
i prodotti agroalimentari tradizionali del Ministero (26ª revisione, febbraio 2026) e le DOP e IGP del cibo. Si aggiorna una volta l'anno. Regole:
- i fatti solo da fonti ufficiali (disciplinare, consorzio, Slow Food, Regione), in «fonti»; gli usi in cucina li approva Val prima di uscire;
- «chi»: lo slug di un produttore GIÀ in vetrina che fa quel prodotto; senza, la scheda chiude con «Lo produci tu? Candidati»;
- «pagina»: se il sito ha già una pagina più lunga sullo stesso prodotto, la scheda rimanda lì (e per Google vale quella).
Confini delle regioni in strumenti/regioni.json: dati ISTAT (CC BY 4.0) elaborati da openpolis, semplificati.
"""
import json, pathlib, re
from html import escape
from urllib.parse import quote

from tipici_schede import PRODOTTI, punto

MINI = pathlib.Path(__file__).resolve().parent.parent / 'site/prodotti-tipici/mini'

QUI = pathlib.Path(__file__).resolve().parent
CARTELLA = 'prodotti-tipici/'
NOME = 'L\'Italia da assaggiare'
MESI = ['gen', 'feb', 'mar', 'apr', 'mag', 'giu', 'lug', 'ago', 'set', 'ott', 'nov', 'dic']

ELENCO = json.loads((QUI / 'tipici_elenco.json').read_text(encoding='utf-8'))   # regione -> dop: [[D o I, nome]], pat: {categoria: [nomi]}
ANNO = '2026'
MASAF = 'https://www.masaf.gov.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/24151'
REGIONI = {   # nome: (indirizzo della pagina, «del Piemonte», «in Piemonte»)
    'Abruzzo': ('abruzzo', "dell'Abruzzo", 'in Abruzzo'), 'Basilicata': ('basilicata', 'della Basilicata', 'in Basilicata'), 'Calabria': ('calabria', 'della Calabria', 'in Calabria'),
    'Campania': ('campania', 'della Campania', 'in Campania'), 'Emilia-Romagna': ('emilia-romagna', "dell'Emilia-Romagna", 'in Emilia-Romagna'),
    'Friuli-Venezia Giulia': ('friuli-venezia-giulia', 'del Friuli-Venezia Giulia', 'in Friuli-Venezia Giulia'), 'Lazio': ('lazio', 'del Lazio', 'nel Lazio'), 'Liguria': ('liguria', 'della Liguria', 'in Liguria'),
    'Lombardia': ('lombardia', 'della Lombardia', 'in Lombardia'), 'Marche': ('marche', 'delle Marche', 'nelle Marche'), 'Molise': ('molise', 'del Molise', 'in Molise'), 'Piemonte': ('piemonte', 'del Piemonte', 'in Piemonte'),
    'Puglia': ('puglia', 'della Puglia', 'in Puglia'), 'Sardegna': ('sardegna', 'della Sardegna', 'in Sardegna'), 'Sicilia': ('sicilia', 'della Sicilia', 'in Sicilia'), 'Toscana': ('toscana', 'della Toscana', 'in Toscana'),
    'Trentino-Alto Adige': ('trentino-alto-adige', 'del Trentino-Alto Adige', 'in Trentino-Alto Adige'), 'Umbria': ('umbria', "dell'Umbria", 'in Umbria'), "Valle d'Aosta": ('valle-d-aosta', "della Valle d'Aosta", "in Valle d'Aosta"),
    'Veneto': ('veneto', 'del Veneto', 'in Veneto')}
assert set(REGIONI) == set(ELENCO)


def quanti(regione):
    return sum(len(v) for v in ELENCO[regione]['pat'].values())


TOTALE = sum(quanti(r) for r in ELENCO)
migliaia = lambda n: f'{n:,}'.replace(',', '.')


def scheda_di(nome, regione):
    """La scheda di un nome dell'elenco, se c'è: vale solo quando il nome (o uno dei suoi sinonimi) è proprio quello."""
    chiave = lambda x: ''.join(c for c in x.lower().replace('fagioli', 'fagiolo') if c.isalnum())
    nomi = {chiave(x) for x in [nome, *nome.split(',')]}
    for p in PRODOTTI:
        if p['regione'] == regione and ({chiave(x) for x in [p['nome'], *p.get('alias', [])]} & nomi):
            return p
    return None


def mappa(solo=None, regione=None, base=''):
    """La mappa: ogni regione porta alla sua pagina. Con «solo» (un prodotto) o «regione» diventa la mappina in alto alla pagina."""
    dati = json.loads((QUI / 'regioni.json').read_text(encoding='utf-8'))
    piccola = solo or regione
    accesa = solo['regione'] if solo else regione
    parti = ''
    for nome, forma in dati['regioni'].items():
        if piccola:
            parti += f'<path d="{forma}"' + (' class="si"' if nome == accesa else '') + '/>'
        else:
            parti += f'<a href="{base}{REGIONI[nome][0]}.html" aria-label="{nome}: {quanti(nome)} prodotti"><path class="si" d="{forma}"><title>{nome}</title></path></a>'
    punti = ''.join(f'<circle cx="{p["xy"][0]}" cy="{p["xy"][1]}" r="{20 if solo else 5}"/>' for p in ([solo] if solo else [] if regione else PRODOTTI))
    aria = 'aria-hidden="true"' if piccola else 'role="group" aria-label="Mappa dell\'Italia: scegli una regione"'
    return f'<svg class="mappa-t{"" if piccola else " grande-t"}" viewBox="0 0 {dati["w"]} {dati["h"]}" {aria}>{parti}<g class="punti-t">{punti}</g></svg>'


def commons(nome):
    return 'https://commons.wikimedia.org/wiki/File:' + quote(nome)


def crediti(f):
    if not f[4]:
        return f'Foto: {f[2]}'
    return f'Foto: {escape(f[2])}, <a href="{commons(f[4])}" rel="noopener">{f[3]}</a>, Wikimedia Commons, ridimensionata'


def dove(p, corto=False):
    """«Calabria · Spilinga», senza ripetere la regione quando il luogo è tutta la regione."""
    luogo = p['luogo'].split(',')[0] if corto else p['luogo']
    return luogo if p['regione'] in luogo else f'{p["regione"]} · {luogo}'


def mini(p):
    """La foto piccola per i riquadri (mini/<slug>.jpg), così l'indice si apre in fretta. Senza il file si usa quella grande."""
    return f'mini/{p["slug"]}.jpg' if (MINI / f'{p["slug"]}.jpg').exists() else p['foto'][0]


def carta(p, base=''):
    foto = f'<img src="{mini(p)}" alt="" width="104" height="104" loading="lazy">' if p.get('foto') else f'<i class="senza-t" aria-hidden="true">{p["nome"].strip("\'")[0].upper()}</i>'
    mesi = f' data-m="{" ".join(map(str, p["mesi"]))}"' if 0 < len(p['mesi'] or []) < 12 else ''
    return (f'<a class="carta-t" href="{base}{p["slug"]}.html"{mesi}>{foto}'
            f'<span><small>{dove(p, corto=True)}</small><b>{p["nome"]}</b>{p["breve"]}</span></a>')


# La ricerca: nella mappa cerca in tutta Italia (elenco.json), nella pagina di una regione filtra l'elenco già scritto.
PULISCI = 'function P(s){return s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").replace(/[^a-z0-9]+/g," ").trim()}'
SCRIPT_MAPPA = ('<script>(function(){' + PULISCI + r'''
var c=document.getElementById("cerca-t"),l=document.getElementById("trovati-t"),st=document.getElementById("stato-t"),dati=null,chiesti=null;
function carica(){return chiesti||(chiesti=fetch("elenco.json").then(function(r){return r.json()}).then(function(j){dati=[];j.forEach(function(r){r[2].forEach(function(n){dati.push([P(n[0]),n[0],r[0],r[1],n[1]||""])})})}))}
function mostra(){var q=P(c.value);l.textContent="";if(q.length<2||!dati){st.textContent="";return}
var t=dati.filter(function(d){return(" "+d[0]).indexOf(" "+q)>=0});if(!t.length)t=dati.filter(function(d){return d[0].indexOf(q)>=0});
t.sort(function(a,b){return(b[4]?1:0)-(a[4]?1:0)||(b[0].indexOf(q)===0)-(a[0].indexOf(q)===0)});
st.textContent=t.length?t.length+(t.length===1?" prodotto trovato":" prodotti trovati")+(t.length>30?", ecco i primi 30":""):"Non lo troviamo. Prova con un nome più corto.";
t.slice(0,30).forEach(function(d){var li=document.createElement("li"),a=document.createElement("a"),s=document.createElement("small");a.href=d[4]?d[4]+".html":d[3]+".html?q="+encodeURIComponent(c.value.trim())+"#elenco-t";a.textContent=d[1];s.textContent=d[2]+(d[4]?" · scheda":"");a.appendChild(s);li.appendChild(a);l.appendChild(li)})}
c.addEventListener("focus",carica);c.addEventListener("input",function(){carica().then(mostra).catch(function(){chiesti=null;st.textContent="La ricerca non risponde. Riprova tra poco."})})})();</script>''')
SCRIPT_REGIONE = ('<script>(function(){' + PULISCI + r'''
var c=document.getElementById("cerca-t"),st=document.getElementById("stato-t"),g=[].slice.call(document.querySelectorAll(".gruppo-t")).map(function(e){return{e:e,li:[].slice.call(e.querySelectorAll("li")).map(function(x){return[x,P(x.textContent)]})}});
function filtra(){var q=P(c.value),n=0;g.forEach(function(x){var k=0;x.li.forEach(function(r){var si=!q||r[1].indexOf(q)>=0;r[0].hidden=!si;k+=si});x.e.hidden=!k;if(x.e.tagName==="DETAILS")x.e.open=!!q&&k>0;n+=k});
st.textContent=!q?"":n?n+(n===1?" prodotto trovato":" prodotti trovati"):"Qui non c'è. Prova con un nome più corto."}
c.addEventListener("input",filtra);var v=new URLSearchParams(location.search).get("q");if(v){c.value=v;filtra()}})();</script>''')


# «Di stagione»: copia in cima i riquadri del mese in corso, così la fascia cambia da sola.
SCRIPT_STAGIONE = '''<script>(function(){var m=new Date().getMonth(),s=document.getElementById("stagione-t"),g=s.querySelector(".griglia-t"),
n=["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"][m],
c=[].slice.call(document.querySelectorAll(".schede-t [data-m]")).filter(function(x){return x.dataset.m.split(" ").indexOf(String(m+1))>=0});
if(c.length<2)return;s.querySelector("h2").textContent="Di stagione a"+(/^a/.test(n)?"d ":" ")+n;
c.sort(function(a,b){return a.dataset.m.length-b.dataset.m.length}).slice(0,9).forEach(function(x){g.appendChild(x.cloneNode(true))});s.hidden=false})();</script>'''


def condividi(testo, percorso):
    """Il pulsante apre WhatsApp con il testo e il link già pronti: nessun codice di altri sul sito."""
    return f'<p class="condividi-t"><a class="btn" href="https://wa.me/?text={quote(testo + " https://ilfilocorto.it/" + CARTELLA + percorso)}" target="_blank" rel="noopener nofollow">Manda su WhatsApp</a></p>'


# Negli articoli il primo accenno a un prodotto porta alla sua scheda (mai nei titoli, mai dentro un altro link).
ACCENNI = {'farina di neccio': 'farina-di-neccio', 'pisello centogiorni': 'pisello-centogiorni', 'carciofo romanesco': 'carciofo-romanesco', 'pecorino romano': 'pecorino-romano',
           'maracuoccio': 'maracuoccio', **{p['nome'].lower().strip("'"): p['slug'] for p in PRODOTTI}}


def collega(corpo):
    for nome, slug in ACCENNI.items():
        if f'prodotti-tipici/{slug}.html' in corpo:
            continue
        pezzi, dentro = re.split(r'(<[^>]+>)', corpo), []
        for i, x in enumerate(pezzi):
            if x.startswith('<'):
                tag = re.match(r'</?(\w+)', x)
                if tag and tag[1] in ('a', 'p', 'li', 'h1', 'h2', 'h3', 'h4', 'table', 'figure', 'figcaption'):
                    dentro.pop() if x.startswith('</') and dentro else dentro.append(tag[1])
                continue
            m = re.search(r'\b' + re.escape(nome) + r'\b', x, re.I)
            if m and dentro and dentro[-1] in ('p', 'li') and not {'a', 'table', 'figure'} & set(dentro):
                pezzi[i] = f'{x[:m.start()]}<a href="../{CARTELLA}{slug}.html">{m[0]}</a>{x[m.end():]}'
                corpo = ''.join(pezzi)
                break
    return corpo


def ricerca(etichetta, esempio):
    return (f'<div class="ricerca-t"><label for="cerca-t">{etichetta}</label><input id="cerca-t" type="search" placeholder="{esempio}" autocomplete="off" spellcheck="false">'
            '<p id="stato-t" role="status"></p></div>')


def dati_ricerca():
    """site/prodotti-tipici/elenco.json: [[regione, pagina, [[nome, scheda o niente]]]]"""
    tutto = []
    for r, (slug, _, _) in REGIONI.items():
        nomi = {}
        for p in PRODOTTI:
            if p['regione'] == r:
                nomi[p['nome']] = [p['nome'], p['slug']]
        for n in [n for _, n in ELENCO[r]['dop']] + [n for v in ELENCO[r]['pat'].values() for n in v]:
            if not scheda_di(n, r):
                nomi.setdefault(n, [n])
        tutto.append([r, slug, list(nomi.values())])
    return json.dumps(tutto, ensure_ascii=False, separators=(',', ':'))


CANDIDATI_T = ('<section class="sez verde-b"><div class="wrap fascia"><h2>{}</h2><a class="btn miele" href="../produttori.html#candidati">Candidati in 2 minuti →</a></div></section>')


def pagina_mappa():
    regioni = ''.join(f'<li><a href="{REGIONI[r][0]}.html">{r}<small>{quanti(r)}</small></a></li>' for r in sorted(REGIONI))
    schede = ''.join(f'<h3>{r}</h3><div class="griglia-t">{"".join(carta(p) for p in PRODOTTI if p["regione"] == r)}</div>' for r in sorted(REGIONI))
    return ('<div class="wrap mappa-pagina"><div class="capo"><h1>L\'Italia <em>da assaggiare</em></h1>'
            f'<p class="grande">Tutti i prodotti tipici, regione per regione: {migliaia(TOTALE)} prodotti tradizionali, più le DOP e le IGP.</p>'
            f'{ricerca("Cerca un prodotto", "Nduja, fagioli, pecorino…")}<ul id="trovati-t" class="trovati-t"></ul></div>'
            f'<div class="campo-t"><div>{mappa()}</div><div><h2>Scegli una regione</h2><ul class="regioni-t">{regioni}</ul></div></div>'
            '<section id="stagione-t" class="stagione-t" hidden><h2>Di stagione</h2><div class="griglia-t"></div></section>'
            f'<section class="schede-t"><h2>{len(PRODOTTI)} prodotti da conoscere</h2><p>Cosa sono, quando si trovano, come si riconoscono e come si usano.</p>{schede}</section>'
            f'<p class="piccolo crediti-t">Elenco: <a href="{MASAF}" rel="noopener">Ministero dell\'agricoltura, prodotti agroalimentari tradizionali {ANNO}</a>. Confini delle regioni: ISTAT, <a href="https://creativecommons.org/licenses/by/4.0/deed.it" rel="noopener">CC BY 4.0</a>, da openpolis, semplificati.</p></div>'
            + CANDIDATI_T.format('Ne fai uno tu?') + SCRIPT_MAPPA + SCRIPT_STAGIONE + conta('index'))


ALTO_H = 712   # in home la mappa finisce sotto Lampedusa: il resto della tela è vuoto


def punto_di(testo):
    """«45.23, 8.45» -> punto sulla mappa."""
    lat, lon = (float(x) for x in testo.split(','))
    return punto(lat, lon)


def mappa_home(regioni, punti):
    """La mappa della copertina: accese le regioni con un produttore, un cerchio arancione per ognuno."""
    m = mappa(base=CARTELLA)
    m = re.sub(r'(viewBox="0 0 \d+) \d+"', rf'\1 {ALTO_H}"', m).replace('r="5"', 'r="3.6"')
    for r in regioni:
        if r in REGIONI:
            m = m.replace(f'<a href="{CARTELLA}{REGIONI[r][0]}.html"', f'<a class="acc" href="{CARTELLA}{REGIONI[r][0]}.html"')
    return m.replace('</svg>', '<g class="rete-t">' + ''.join(f'<circle cx="{x}" cy="{y}" r="12"/>' for x, y in punti) + '</g></svg>')


def in_home():
    """La fascia nella pagina iniziale, al posto di <!--TIPICI-->."""
    return (f'<section class="numero-t"><div class="wrap"><div><h2>L\'Italia da assaggiare</h2>'
            f'<p><b>{migliaia(TOTALE)}</b> prodotti tipici, regione per regione: cosa sono, quando si trovano, come si usano.</p></div>'
            f'<a class="btn verde" href="{CARTELLA}">Apri la mappa →</a></div></section>')


def pagina_regione(r):
    slug, di, in_ = REGIONI[r]
    dop, pat = ELENCO[r]['dop'], ELENCO[r]['pat']

    def riga(n, segno=''):
        p = scheda_di(n, r)
        n = escape(n, quote=False)
        return f'<li>{segno}' + (f'<a href="{p["slug"]}.html">{n}</a>' if p else n) + '</li>'
    marchi = ''.join(riga(n, f'<b class="marchio-t">{"DOP" if t == "D" else "IGP"}</b>') for t, n in dop)
    gruppi = ''.join(f'<details class="gruppo-t"><summary><h3>{c}</h3><small>{len(v)}</small></summary><ul class="nomi-t">{"".join(riga(n) for n in v)}</ul></details>' for c, v in pat.items())
    nota = ' Alcuni nomi sono scritti in dialetto, come nell\'elenco ufficiale.'
    if r == 'Piemonte':  # è un vino aromatizzato, ma Qualivita lo conta tra i cibi IGP
        nota = ' Il Vermut di Torino è un vino aromatizzato: c\'è perché la banca dati Qualigeo lo mette tra i cibi.' + nota
    return (f'<div class="wrap scheda-t"><div class="capo capo-s"><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">{NOME}</a></p>'
            f'<div class="alto-t"><div><h1>Prodotti tipici {di}</h1><p class="grande">{quanti(r)} prodotti tradizionali e {len(dop)} tra DOP e IGP.</p></div>{mappa(regione=r)}</div></div>'
            f'<section class="prima-t"><h2>Da conoscere</h2><div class="griglia-t">{"".join(carta(p) for p in PRODOTTI if p["regione"] == r)}</div></section>'
            f'<section id="elenco-t"><h2>L\'elenco completo</h2>{ricerca("Cerca " + in_, "Scrivi un nome")}'
            f'<div class="gruppo-t dop-t"><h3>DOP e IGP</h3><ul class="nomi-t">{marchi}</ul></div>'
            f'<h3 class="trad-t">Prodotti tradizionali</h3>{gruppi}</section>'
            f'<section class="chi-t"><p class="occhiello">Chi li fa</p><h2>Ne produci uno tu?</h2><p>Mandaci un campione: se ci convince, entri nella rete e i ristoranti ti trovano.</p>'
            '<div class="btns"><a class="btn verde" href="../produttori.html#candidati">Candidati →</a></div></section>'
            '<p class="cerchi-t">Cerchi un prodotto per la tua cucina? <a href="../cucine.html#richiesta">Dicci cosa ti serve →</a></p>'
            f'<p class="piccolo crediti-t">Fonti: <a href="{MASAF}" rel="noopener">Ministero dell\'agricoltura, elenco dei prodotti agroalimentari tradizionali, 26ª revisione, febbraio {ANNO}</a>; registro delle DOP e IGP, solo cibo (senza vini e distillati), dicembre {ANNO}. Alcune DOP e IGP valgono per più regioni.{nota}</p></div>' + SCRIPT_REGIONE + conta(slug))


def chi_lo_fa(p, rete):
    if p.get('chi'):
        d = next(x for x in rete if x['slug'] == p['chi'])   # si ferma se il produttore non è in vetrina
        return (f'<section class="chi-t"><p class="occhiello">Chi lo fa</p><h2>{d["nome"]}</h2><p>{d["comune"]}. Assaggiato da noi.</p>'
                f'<div class="btns"><a class="btn verde" href="../produttori/{d["slug"]}.html">Conosci il produttore →</a></div></section>')
    return ('<section class="chi-t"><p class="occhiello">Chi lo fa</p><h2>Lo produci tu?</h2><p>Questo posto è per un piccolo produttore. Mandaci un campione: se ci convince, qui ci sarà il tuo nome.</p>'
            f'<div class="btns"><a class="btn verde" href="{modulo("produttori", p)}#candidati">Candidati →</a></div></section>')


def modulo(pagina, p):
    """L'indirizzo del modulo con il prodotto già scritto (lo legge DAL_PRODOTTO in pagine.py)."""
    return f'../{pagina}.html?prodotto={quote(p["nome"])}&amp;da={p["slug"]}'


def conta(voce):
    """Visite senza cookie né dati personali: conta.php somma un numero al mese."""
    return f'<script>try{{navigator.sendBeacon("../conta.php?p=tipici-{voce}")}}catch(e){{}}</script>'


def cosa_chiedere(p):
    """«chiedi» (facoltativo): le domande da fare a chi lo vende, per chi compra per una cucina."""
    return f'<section><h2>Se lo compri per la cucina</h2><ul class="usi-t">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in p["chiedi"])}</ul></section>' if p.get('chiedi') else ''


def pagina_prodotto(p, rete):
    anno = ''.join(f'<li{" class=si" if i in p["mesi"] else ""}>{m}</li>' for i, m in enumerate(MESI, 1))
    anno = f'<ol class="anno-t" aria-hidden="true">{anno}</ol>' if p['mesi'] else ''
    regione, di, _ = REGIONI[p['regione']]
    cose_e, trova, riconosce, _ = p.get('verbi', ("cos'è", 'si trova', 'si riconosce', 'si usa'))
    usi = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in p['cucina'])
    altri = [x for x in PRODOTTI if x is not p]
    altri = sorted(altri, key=lambda x: (x['regione'] != p['regione'], abs(x['xy'][1] - p['xy'][1])))[:3]   # prima la stessa regione, poi i più vicini
    legami = ''.join(f'<p><a href="../{u}">{t} →</a></p>' for u, t in
                     ([p['pagina']] if p.get('pagina') else []) + ([('territori/' + p['zona'][0] + '.html', p['zona'][1])] if p.get('zona') else []))
    fonti = ', '.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in p['fonti'])
    slow = ' Filo Corto non fa parte di Slow Food.' if 'Slow Food' in ''.join(p['cose']) + str(p['fonti']) else ''
    return (f'<div class="wrap scheda-t"><div class="capo capo-s"><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">{NOME}</a> / <a href="{regione}.html">{p["regione"]}</a></p>'
            f'<div class="alto-t"><div><p class="occhiello">{dove(p)}</p><h1>{p["nome"]}</h1><p class="grande">{p["breve"]}</p>{condividi(p["nome"] + ": " + p["breve"][:1].lower() + p["breve"][1:], p["slug"] + ".html")}</div>{mappa(p)}</div></div>'
            + (f'<div class="due-t"><figure><img src="{p["foto"][0]}" alt="{p["foto"][1]}"><figcaption>{p["foto"][1]}. {crediti(p["foto"])}</figcaption></figure>' if p.get('foto') else '<div class="due-t sola-t">')
            + f'<div><h2>{cose_e.capitalize()}</h2>{"".join(f"<p>{x}</p>" for x in p["cose"])}</div></div>'
            f'<section><h2>Quando {trova}</h2>{anno}<p>{p["quando"]}</p></section>'
            f'<section><h2>In cucina</h2><ul class="usi-t">{usi}</ul></section>'
            f'<section><h2>Come {riconosce}</h2><p>{p["riconosci"]}</p>{legami}</section>'
            f'{cosa_chiedere(p)}{chi_lo_fa(p, rete)}'
            f'<section class="voglio-t"><h2>Hai un ristorante o un hotel?</h2><p>Diccelo: {"ti mettiamo in contatto con chi lo fa." if p.get("chi") else "cerchiamo il produttore giusto e ti scriviamo quando arriva."}</p>'
            f'<div class="btns"><a class="btn" href="{modulo("cucine", p)}#richiesta">Lo voglio in cucina →</a></div></section>'
            f'<section><h2>Assaggia anche</h2><div class="altri-t">{"".join(carta(x) for x in altri)}</div><p class="tutti-t"><a href="{regione}.html">Tutti i prodotti tipici {di} →</a></p></section>'
            f'<p class="piccolo crediti-t">Fonti: {fonti}. Scritta con l\'aiuto dell\'intelligenza artificiale, su queste fonti.{slow}</p></div>' + conta(p['slug']))
