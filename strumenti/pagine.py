# Filo Corto – le pagine principali del sito. Questo file scrive src/pagine/*.html; lo esegue build.py.
# Per cambiare un testo: modificare qui, poi `python3 build.py`.
# Le pagine scheda.html e privacy.html sono scritte a mano in src/pagine/ e non passano da qui.
import pathlib, json, sys
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import qr  # noqa: E402

P = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'pagine'
SITO = 'https://ilfilocorto.it/'


def cerchio(x, y, R, cls=''):  # proporzioni identiche al cerchio del marchio (178/56/52)
    w = round(R * 56 / 178, 2)
    return (f'<g class="{cls}"><circle cx="{x}" cy="{y}" r="{round(R - w / 2, 2)}" fill="#F2F4F0" stroke="#E8692C" stroke-width="{w}"/>'
            f'<circle cx="{x}" cy="{y}" r="{round(R * 52 / 178, 2)}" fill="#12302B"/></g>')


ARTE = ('<svg class="arte" viewBox="0 0 440 440" role="img" aria-label="Dal campo alla cucina">'
        '<rect width="440" height="440" fill="#2f5d3a"/>'
        '<path class="onda" d="M-40 360 C 60 340, 150 380, 250 362 S 400 340, 480 352" stroke="#477a52" stroke-width="10" fill="none"/>'
        '<path class="onda o2" d="M-40 396 C 70 380, 170 410, 270 396 S 400 384, 480 390" stroke="#477a52" stroke-width="10" fill="none"/>'
        '<path d="M188 92 C 250 92, 300 140, 312 236" stroke="#e9b565" stroke-width="11" stroke-linecap="round" stroke-dasharray="0.1 24" fill="none"/>'
        '<g class="foglia"><path d="M44 196 C 44 120, 92 70, 176 66 C 176 146, 126 196, 44 196 Z" fill="#8fc49a" stroke="#1f2420" stroke-width="4"/>'
        '<path d="M58 184 L 160 84" stroke="#1f2420" stroke-width="4" stroke-linecap="round"/></g>'
        '<g transform="rotate(6 344 76)"><rect x="276" y="56" width="140" height="44" fill="#e9b565" stroke="#1f2420" stroke-width="4"/>'
        '<text x="346" y="86" text-anchor="middle" class="et">ITALIA</text></g>'
        + cerchio(330, 318, 74, 'bersaglio') +
        '<text x="44" y="246" class="lab">DAL CAMPO</text><text x="408" y="424" text-anchor="end" class="lab">ALLA CUCINA</text></svg>')

CERCHIONE = ('<svg class="cerchione" viewBox="0 0 200 200" aria-hidden="true"><path d="M100 62 C 100 30, 122 10, 158 10 C 158 42, 136 62, 100 62 Z" fill="#2f5d3a"/>'
             + cerchio(100, 128, 62) + '</svg>')


# Icone a linea (64x64), tratto inchiostro, accento arancione
def ico(corpo):
    return f'<svg class="ico" viewBox="0 0 64 64" fill="none" stroke="#1f2420" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{corpo}</svg>'


I = {
 'olio': ico('<path d="M27 8h10v8l4 6v30a4 4 0 0 1-4 4H27a4 4 0 0 1-4-4V22l4-6z"/><path d="M23 34h18" stroke="#E8692C"/><path d="M32 40c-3 4-3 7 0 8 3-1 3-4 0-8z" fill="#E8692C" stroke="#E8692C"/>'),
 'formaggio': ico('<path d="M8 40l28-22 20 12v14H8z"/><path d="M8 40h48"/><circle cx="22" cy="48" r="3" stroke="#E8692C"/><circle cx="40" cy="36" r="3" stroke="#E8692C"/>'),
 'conserve': ico('<rect x="16" y="20" width="32" height="36" rx="4"/><path d="M18 12h28v8H18z"/><path d="M22 36h20M22 44h14" stroke="#E8692C"/>'),
 'legumi': ico('<ellipse cx="22" cy="26" rx="8" ry="6"/><ellipse cx="42" cy="24" rx="8" ry="6"/><ellipse cx="32" cy="42" rx="8" ry="6"/><path d="M19 26h6M39 24h6M29 42h6" stroke="#E8692C"/>'),
 'miele': ico('<path d="M18 22h28l-2 32H20z"/><path d="M22 14h20v8H22z"/><path d="M32 30v10m-5-5h10" stroke="#E8692C"/>'),
 'vino': ico('<path d="M22 8h20v14a10 10 0 0 1-20 0z"/><path d="M32 32v18M24 56h16"/><path d="M23 16h18" stroke="#E8692C"/>'),
 'farine': ico('<path d="M32 56V14"/><path d="M32 22c-6-2-8-7-8-10 5 1 8 4 8 10zM32 22c6-2 8-7 8-10-5 1-8 4-8 10zM32 34c-6-2-8-7-8-10 5 1 8 4 8 10zM32 34c6-2 8-7 8-10-5 1-8 4-8 10zM32 46c-6-2-8-7-8-10 5 1 8 4 8 10zM32 46c6-2 8-7 8-10-5 1-8 4-8 10z" stroke="#E8692C"/>'),
 'salumi': ico('<path d="M14 40c0-14 12-26 26-26 6 0 10 4 10 10 0 14-12 26-26 26-6 0-10-4-10-10z"/><circle cx="28" cy="34" r="2.5" stroke="#E8692C"/><circle cx="38" cy="26" r="2.5" stroke="#E8692C"/><circle cx="34" cy="40" r="2.5" stroke="#E8692C"/>'),
 'occhio': ico('<path d="M6 32s10-16 26-16 26 16 26 16-10 16-26 16S6 32 6 32z"/><circle cx="32" cy="32" r="7" stroke="#E8692C"/>'),
 'bandiera': ico('<path d="M14 56V10"/><path d="M14 12h34l-6 9 6 9H14" /><path d="M14 30h34" stroke="#E8692C"/>'),
 'casa': ico('<path d="M10 30L32 12l22 18"/><path d="M16 26v28h32V26"/><path d="M27 54V40h10v14" stroke="#E8692C"/>'),
}

# Foto: i nomi e i formati sono quelli di site/foto.php. I file stanno in site/foto/<nome>-<formato>.jpg;
# dove il file manca, foto.php mostra un disegno del sito.
FORMATI = {'banda': (1600, 640), 'alto': (900, 1000), 'largo': (900, 600)}


def foto_presenti():
    """Le foto disponibili: quelle nella cartella site/foto/ più quelle elencate in strumenti/foto-sul-server.txt."""
    radice = P.parent.parent
    nomi = {p.stem for p in (radice / 'site' / 'foto').glob('*.jpg')}
    elenco = radice / 'strumenti' / 'foto-sul-server.txt'
    if elenco.exists():
        for riga in elenco.read_text(encoding='utf-8').splitlines():
            if riga.strip() and not riga.startswith('#'):
                nomi.add(riga.split()[0].removesuffix('.jpg'))
    return nomi


FOTO_PRESENTI = foto_presenti()


def foto(f, alt, v='banda', cls='', testo='', r=''):
    w, h = FORMATI[v]
    if f'{f}-{v}' not in FOTO_PRESENTI:
        alt = ''   # finché la foto non c'è esce un disegno decorativo: nessuna descrizione
    t = f'<figcaption>{testo}</figcaption>' if testo else ''
    return f'<figure class="foto {cls}"><img src="{r}foto.php?f={f}&amp;v={v}" alt="{alt}" width="{w}" height="{h}" decoding="async">{t}</figure>'


def fascia_foto(f, alt, v='banda'):
    return '<div class="sotto-capo"><div class="wrap">' + foto(f, alt, v, 'larga') + '</div></div>'


MOSAICO = ('<div class="mosaico">' + foto('ulivo', 'Olive sul ramo dopo la pioggia', 'alto', 'a', 'La terra')
           + foto('mani', 'Mani di un contadino con patate appena raccolte', 'largo', 'b', 'Le mani')
           + foto('chef', 'Uno chef che impiatta', 'largo', 'c', 'La cucina') + '</div>')


def scrivi(slug, titolo, desc, corpo, menu='', extra=''):
    testa = f'titolo: {titolo}\ndesc: {desc}\n' + (f'menu: {menu}\n' if menu else '') + extra + '---\n'
    (P / f'{slug}.html').write_text(testa + corpo.strip() + '\n', encoding='utf-8')


def capo(briciola, h1, grande, bottoni=''):
    return (f'<div class="wrap"><div class="capo"><p class="briciole"><a href="./">Filo Corto</a> / {briciola}</p>'
            f'<h1>{h1}</h1><p class="grande">{grande}</p>{bottoni}</div></div>')


def btn(href, testo, cls='verde'):
    return f'<a class="btn {cls}" href="{href}">{testo} →</a>'


def sez(contenuto, cls='', occhiello='', h2='', ident=''):
    t = f'<div class="testa">' + (f'<p class="occhiello">{occhiello}</p>' if occhiello else '') + f'<h2>{h2}</h2></div>' if h2 else ''
    i = f' id="{ident}"' if ident else ''
    return f'<section class="sez {cls}"{i}><div class="wrap">{t}{contenuto}</div></section>'


def passi(*voci):
    return '<ol class="passi">' + ''.join(f'<li><b>{t}</b><span>{s}</span></li>' for t, s in voci) + '</ol>'


def punti(*voci):
    return '<ul class="punti">' + ''.join(f'<li>{v}</li>' for v in voci) + '</ul>'


def tessere(*voci, cls=''):
    return f'<div class="tessere {cls}">' + ''.join(f'<div class="tessera{" m" if m else ""}"><p class="domanda">{t}</p><p>{s}</p></div>' for t, s, m in voci) + '</div>'


def faq(*voci):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in voci) + '</div>'


def gettoni(*voci):
    return '<ul class="gettoni">' + ''.join(f'<li>{v}</li>' for v in voci) + '</ul>'


def testa_modulo(titolo, testo):
    return f'<div class="testa-m"><b>{titolo}</b><span>{testo}</span></div>'


def scelte(nome, titolo, voci, scelta=None):
    """Scelta a tasti: voci = [(valore inviato, testo)]."""
    return (f'<fieldset class="full scelte"><legend>{titolo}</legend><div>'
            + ''.join(f'<label><input type="radio" name="{nome}" value="{v}" required{" checked" if v == scelta else ""}><span>{t}</span></label>' for v, t in voci) + '</div></fieldset>')


PATTI = gettoni('Adesione gratuita', 'Fatturi tu, incassi tu', 'Margine solo con accordo scritto', 'Nessuna vendita promessa', 'Solo materie prime italiane')

# Chi arriva da una scheda di «L'Italia da assaggiare» (?prodotto=Nome&da=slug) trova il prodotto già scritto nel modulo.
DAL_PRODOTTO = ('<script>(function(){var q=new URLSearchParams(location.search),n=(q.get("prodotto")||"").slice(0,80),d=q.get("da")||"",f=document.querySelector("form.form");'
                'if(!f)return;if(n&&!f.prodotti.value)f.prodotti.value=n;if(/^[a-z0-9-]{1,80}$/.test(d))f.arrivo.value=d})();</script>')

CTA = ('<section class="sez verde-b"><div class="wrap fascia"><h2>Produci o compri? Inizia da qui.</h2>'
       '<div class="btns">' + btn('produttori.html#candidati', 'Candidati', 'miele') + btn('cucine.html#richiesta', 'Cerca produttori', '') + '</div></div></section>')

NASTRO = ('<div class="nastro" aria-hidden="true"><div>' + ''.join(f'<span>{x}</span><i></i>' for x in
          ['Formaggi', 'Olio extravergine', 'Conserve', 'Legumi', 'Miele', 'Vino', 'Birra artigianale', 'Farine', 'Pasta secca', 'Salumi'] * 2) + '</div></div>')

FILI = ('<div class="fili"><div class="lungo"><h3>Filo lungo</h3><ol class="catena">'
        '<li class="f"><span>Produttore</span></li><li><span>Grossista</span></li><li><span>Piattaforma</span></li><li><span>Distributore</span></li><li class="f"><span>Cucina</span></li></ol></div>'
        '<div class="corto"><h3>Filo corto</h3><ol class="catena"><li><span>Produttore</span></li><li><span>Cucina</span></li></ol></div></div>')

# La pagina del produttore con il suo QR: qui un esempio dichiarato (il QR porta alla pagina «Produttori»).
PASSAPORTO = ('<div class="passaporto"><span class="es">Esempio</span><div class="sx"><p class="occhiello">Olio extravergine · Umbria</p><b>Azienda agricola Esempio</b>'
              '<dl><dt>Dove</dt><dd>Un paese dell’Umbria (PG)</dd><dt>Cosa</dt><dd>Olio extravergine, in latta e in bottiglia</dd>'
              '<dt>Quando</dt><dd>Olio nuovo da novembre</dd><dt>Consegne</dt><dd>Martedì e venerdì</dd></dl></div>'
              '<div class="dx">' + qr.svg(SITO + 'produttori.html') + '<span>Inquadra: ecco chi lo fa</span></div></div>')

DIVERSI = ('<div class="diversi">'
           '<div class="diverso"><h3>Entriamo in azienda</h3><p>Un check-up vero: una visita, una lista uguale per tutti, un rapporto scritto.</p><a class="et" href="check-up.html">Il check-up →</a></div>'
           '<div class="diverso"><h3>Il prodotto ha un nome</h3><p>Ogni produttore ha la sua pagina e il suo QR. Dal campo al menu.</p><a class="et" href="#nome">La pagina del produttore →</a></div>'
           '<div class="diverso"><h3>Parliamo da cucina</h3><p>Listino, lotti, allergeni, giorni di consegna: scritti come servono a chi ordina ogni giorno.</p><a class="et" href="cucine.html">Per le cucine →</a></div></div>')

STAGIONI = [
 ('12,1,2', 'Inverno', [('Puntarelle', 'Il simbolo dell\'inverno romano.'), ('Broccolo romanesco', 'Cime verdi, sapore deciso.'), ('Olio nuovo', 'L\'olio dell\'ultima raccolta.'), ('Legumi secchi', 'Lenticchie, ceci, fagioli.')]),
 ('3,4,5', 'Primavera', [('Carciofo romanesco', 'IGP del Lazio.'), ('Fave', 'Con il pecorino, a maggio.'), ('Asparagi', 'Verdi e selvatici.'), ('Abbacchio', 'Abbacchio Romano IGP.')]),
 ('6,7,8', 'Estate', [('Pomodori', 'Da sugo e da insalata.'), ('Zucchine romanesche', 'Con il fiore.'), ('Miele', 'Millefiori e di castagno.'), ('Peperoni', 'Per conserve e forno.')]),
 ('9,10,11', 'Autunno', [('Olio nuovo', 'Il frantoio riparte.'), ('Castagne', 'Dai Cimini e dalla Ciociaria.'), ('Nocciole', 'Tonda gentile romana.'), ('Broccolo romanesco', 'Arriva con il freddo.')]),
]


def stagione():
    blocchi = ''
    for mesi, nome, voci in STAGIONI:
        carte = ''.join(f'<div class="carta-s"><span class="pallino"></span><b>{t}</b><span>{d}</span></div>' for t, d in voci)
        blocchi += f'<div class="stag" data-mesi="{mesi}" hidden><p class="nome-s">{nome} nel Lazio</p><div class="carte-s">{carte}</div></div>'
    js = ('<script>(function(){var m=new Date().getMonth()+1;document.querySelectorAll(".stag").forEach(function(b){'
          'if(b.dataset.mesi.split(",").indexOf(String(m))>-1)b.hidden=false})})();</script>')
    return blocchi + js


# ---------------- IL FILO D'ORO ----------------
# La guida dei produttori della rete: un giudizio firmato, non una certificazione. Due livelli, contati in fili.
def fili_oro(n, grande=False):
    """Il segno del filo d'oro (scelto da Val il 28/11): un filo d'oro con un nodo (un filo) o due nodi (due fili)."""
    g = f'go{n}{"g" if grande else ""}'
    if n == 1:
        d = 'M10 62 C 50 62, 70 62, 92 62 C 128 62, 132 18, 104 18 C 76 18, 84 62, 118 62 C 150 62, 170 62, 210 62'
    else:
        d = ('M6 62 C 30 62, 42 62, 58 62 C 90 62, 94 22, 70 22 C 46 22, 54 62, 84 62 C 110 62, 122 62, 138 62 '
             'C 170 62, 174 22, 150 22 C 126 22, 134 62, 164 62 C 184 62, 196 62, 214 62')
    cls = 'segno grande' if grande else 'segno'
    return (f'<svg class="{cls}" viewBox="0 0 220 90" role="img" aria-label="{"Un filo" if n == 1 else "Due fili"} d\'oro">'
            f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7de94"/>'
            '<stop offset=".5" stop-color="#d9a441"/><stop offset="1" stop-color="#a8721c"/></linearGradient></defs>'
            f'<path d="{d}" fill="none" stroke="#7a5414" stroke-width="9" stroke-linecap="round" opacity=".3"/>'
            f'<path d="{d}" fill="none" stroke="url(#{g})" stroke-width="6" stroke-linecap="round"/></svg>')


# ---------------- HOME ----------------
# Poche cose, nell'ordine in cui servono: cosa facciamo, per chi, perché, come, cosa ci distingue.
home = (
 '<!--COPERTINA--><!--RETE-->'
 '<section class="prossimo"><div class="wrap"><i class="cer-g" aria-hidden="true"></i><div><h2>Il prossimo cerchio può essere il tuo.</h2>'
 '<p>Mandaci un campione: se convince, i tuoi prodotti entrano in vetrina. La vetrina è gratuita.</p></div>'
 + btn('produttori.html#candidati', 'Candida il tuo prodotto') + '</div></section><!--TIPICI-->'
 + '<section class="oro-f">' + foto('chef', 'Uno chef che impiatta', 'largo').replace('<figure class="foto ">', '').replace('</figure>', '')
 + '<div>' + fili_oro(2, True) + '<h2>Il filo d\'oro.</h2>'
   '<p>La nostra guida, riservata a chi supera l\'assaggio e la visita. A giudicare sono chef e professionisti della ristorazione.</p>'
   '<a href="filo-doro.html">Come si entra →</a></div></section>'
 + sez('<div class="elenco-guide"><!--ULTIME--></div>', cls='bianca', h2='Da leggere')
 + CTA)
scrivi('index', 'Filo Corto | Produttori italiani scelti da esperti del gusto',
       'Filo Corto dà visibilità ai piccoli produttori e porta il prodotto vero delle nostre terre in ristoranti, bar e hotel. Solo materie prime italiane.', home,
       extra='schema: ' + json.dumps({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Filo Corto', 'url': SITO, 'inLanguage': 'it'}, ensure_ascii=False) + '\n')

# ---------------- PRODUTTORI ----------------
prod = (capo('Produttori', 'Produci un prodotto vero? <em>Fatti trovare.</em>',
             'Chef, ristoratori e hotel cercano prodotti come il tuo. Assaggiamo i tuoi prodotti e ti diamo una pagina in vetrina. Gratis.',
             '<div class="btns" style="margin-top:8px">' + btn('#candidati', 'Candidati') + btn('prova.html', 'Sei pronto? Fai la prova', '') + '</div>')
 + fascia_foto('olive', 'Olive verdi sul ramo')
 + sez('<div class="due"><div class="riquadro"><h3>Ti diamo</h3>' + punti('Una pagina tutta tua, visibile a tutti', 'Il tuo listino davanti a chi compra', 'Il check-up gratis (per i primi)', 'Una persona di riferimento') +
       '</div><div class="riquadro m"><h3>Ti chiediamo</h3>' + punti('Materie prime italiane', 'Giorni di consegna fissi', 'Prezzi e quantità per iscritto', 'Documenti e lotti in ordine') + '</div></div>' + PATTI, cls='bianca')
 + sez('<div class="due" style="align-items:center"><div class="testa" style="margin:0"><p class="occhiello">La tua vetrina</p><h2>Una pagina tua. Un QR tuo.</h2>'
       '<p class="grande">Chi sei, cosa fai, dove sei. E un QR da mettere su etichette, cassette e menu.</p>'
       + gettoni('La scriviamo insieme', 'Prodotti assaggiati uno per uno', 'Solo se la approvi', 'La togli quando vuoi')
       + '<p style="margin-top:28px"><a href="produttori/la-libellula.html">Guarda una vetrina vera: La Libellula – Chicche di riso →</a></p>' + '</div>' + PASSAPORTO + '</div>')
 + sez('<div class="due"><div>' + passi(('Ti candidi', 'Con questo modulo, in due minuti.'), ('Ci mandi un campione', 'Lo assaggiamo e guardiamo etichetta e lotto. Prima non ti chiediamo altro.'), ('Esce la tua pagina', 'Se ci convince, ci dai listino e consegne e la scriviamo insieme, con il tuo QR. Esce solo se la approvi.')) + '<p class="piccolo" style="margin-top:14px">Per <a href="filo-doro.html">il filo d\'oro</a> la visita in azienda viene dopo: è gratuita e la proponiamo noi.</p><p style="margin-top:18px">Oppure scrivi a <a href="mailto:info@ilfilocorto.it">info@ilfilocorto.it</a></p></div>'
   '<div class="modulo ricco">' + testa_modulo('La tua candidatura', 'Due minuti. Gratis e senza impegno.') + '<form class="form" action="invia.php" method="post"><input type="hidden" name="tipo" value="produttore"><input type="hidden" name="arrivo" value="">'
   '<div class="hp" aria-hidden="true"><label>Lascia vuoto<input type="text" name="sito_web" tabindex="-1" autocomplete="off"></label></div>'
   '<label class="full">Cosa produci<textarea name="prodotti" rows="2" required maxlength="2000" placeholder="Es. pecorino stagionato, ricotta"></textarea></label>'
   '<label>Azienda<input type="text" name="azienda" required maxlength="120" autocomplete="organization"></label>'
   '<label>Comune<input type="text" name="comune" required maxlength="120"></label>'
   + scelte('consegna', 'Come consegni oggi', [('Consegno io, con mezzo mio', 'Con mezzo mio'), ('Uso un corriere', 'Con corriere'), ('Vendo solo in azienda o al mercato', 'Solo in azienda o al mercato')]) +
   '<div class="full riga-m"></div>'
   '<label class="full">Il tuo nome<input type="text" name="referente" required maxlength="120" autocomplete="name"></label>'
   '<label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>'
   '<label><span>Telefono <i>facoltativo</i></span><input type="tel" name="telefono" maxlength="40" autocomplete="tel"></label>'
   '<label class="full check"><input type="checkbox" name="consenso" value="si" required><span>Aderire è gratuito, non mi impegna e non promette vendite. Ho letto l\'<a href="privacy.html">informativa privacy</a>.</span></label>'
   '<button class="btn verde full" type="submit">Invia la candidatura →</button></form></div></div>' + DAL_PRODOTTO, cls='verde-b', occhiello='Candidatura', h2='Candidati alla rete', ident='candidati')
 + sez(faq(('Quanto costa?', 'Niente. E puoi uscire quando vuoi.'),
           ('Mi garantite vendite?', 'No. Scelgono le cucine: noi ti presentiamo bene.'),
           ('Come guadagnate?', 'Oggi niente: la vetrina è gratuita. Un eventuale margine sugli ordini, solo con un accordo scritto con te.'),
           ('Il check-up è una certificazione?', 'No. È una valutazione per la rete. Non sostituisce i controlli ufficiali.')) +
       '<div class="etichette"><a href="filo-doro.html">Il filo d\'oro →</a><a href="domande.html">Tutte le domande →</a><a href="guide/">Le guide →</a></div>', occhiello='Domande', h2='In breve'))
scrivi('produttori', 'Vendere ai ristoranti: rete di piccoli produttori | Filo Corto',
       'Sei un piccolo produttore? Con Filo Corto ti fai trovare da ristoranti, bar e hotel: una pagina tua con il tuo QR, check-up gratuito per i primi.', prod, menu='produttori.html')

# ---------------- CUCINE ----------------
cuc = (capo('Per chi compra', 'Prodotti veri, <em>già assaggiati da noi.</em>',
            'Per chef, F&amp;B manager, direttori e buyer di ristoranti, hotel, catering e aziende del food. Piccoli produttori, materie prime italiane, regole chiare.'
            '<br><br>Soprattutto prodotti di dispensa: olio, riso, pasta, conserve, legumi. Si ordinano una volta e durano. Il fresco di ogni mattina resta al tuo fornitore.',
            '<div class="btns" style="margin-top:8px">' + btn('#richiesta', 'Chiedi un campione') + '</div>')
 + fascia_foto('chef', 'Uno chef che impiatta')
 + sez(tessere(('Quando arriva?', 'Giorni di consegna e orari d\'ordine, per iscritto.', False),
               ('Quanto costa?', 'Listino scritto del produttore, al kg o al pezzo.', True),
               ('Ci sarà sempre?', 'Quantità e giorni di consegna scritti nel listino di ogni produttore.', False), cls='tre')
       + gettoni('Solo materie prime italiane', 'Già assaggiati da noi', 'Fattura diretta del produttore', 'Accanto al tuo distributore'),
       cls='bianca', occhiello='Le tue tre domande', h2='Tre risposte scritte')
 + '<!--RETE-->'
 + sez('<div class="loghi-rete"><a class="logo-rete" href="https://www.axyhotels.com/" target="_blank" rel="noopener">'
       '<img src="loghi/axyhotels.png" alt="Axy Hotels" width="997" height="202" loading="lazy"></a></div>'
       '<p class="piccolo" style="margin-top:18px">Seguono la rete e conoscono i suoi produttori per primi.</p>',
       cls='bianca', occhiello='Ospitalità', h2='Alberghi e cucine in rete.', ident='in-rete')
 + sez('<div class="due" style="align-items:center"><div class="testa" style="margin:0"><p class="occhiello">Sul menu</p><h2>Racconta chi c\'è dietro il piatto.</h2>'
       '<p class="grande">Una riga con nome e luogo del produttore. Per i produttori della rete, anche il QR della loro pagina.</p>'
       '<p style="margin-top:22px">' + btn('riga-menu.html', 'Scrivi la riga per il menu', '') + '</p></div>'
       '<div class="carta-menu"><b>Sul menu</b><p>Tonnarelli cacio e pepe</p><small>Pecorino: Azienda agricola Esempio, Pienza (SI)</small></div></div>')
 + sez('<div class="due"><div>' + passi(('Scrivi cosa cerchi', 'Con il modulo qui accanto.'), ('Provi, se vuoi', 'Sono già assaggiati da noi. Se vuoi provarli nella tua cucina, chiedi: ci accordiamo con il produttore.'), ('Ordini', 'Il produttore consegna e fattura.')) + '<p class="piccolo" style="margin-top:18px">Si ordina direttamente al produttore. Se quello che cerchi non è ancora in rete, ti scriviamo quando arriva.</p></div>'
   '<div class="modulo ricco">' + testa_modulo('La tua richiesta', 'Rispondiamo per email.') + '<form class="form" action="invia.php" method="post"><input type="hidden" name="arrivo" value="">'
   '<div class="hp" aria-hidden="true"><label>Lascia vuoto<input type="text" name="sito_web" tabindex="-1" autocomplete="off"></label></div>'
   + scelte('tipo', 'Vorrei', [('campione', 'Un campione'), ('ordine', 'Ordinare')], 'campione') +
   '<label class="full">Prodotti che cerchi<textarea name="prodotti" rows="3" required maxlength="2000" placeholder="Es. olio in latta, pecorino, legumi"></textarea></label>'
   '<label class="full">Zona di consegna<input type="text" name="zona" required maxlength="160" placeholder="Es. Roma, Trastevere"></label>'
   '<div class="full riga-m"></div>'
   '<label>Azienda o locale<input type="text" name="nome_locale" required maxlength="120"></label>'
   '<label>Tipo<select name="tipo_locale"><option>Ristorante</option><option>Hotel</option><option>Catering</option><option>Bar</option><option>Azienda alimentare</option><option>Altro</option></select></label>'
   '<label>Referente<input type="text" name="referente" required maxlength="120" autocomplete="name"></label>'
   '<label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>'
   '<label class="full check"><input type="checkbox" name="consenso" value="si" required><span>Ho letto l\'<a href="privacy.html">informativa privacy</a>.</span></label>'
   '<button class="btn verde full" type="submit">Invia la richiesta →</button></form></div></div>' + DAL_PRODOTTO, cls='verde-b', occhiello='Richiesta', h2='Dicci cosa ti serve', ident='richiesta')
 + sez(faq(('Posso già ordinare?', 'Sì, dai produttori già in rete: ordini direttamente a loro. Se prima vuoi provare un prodotto nella tua cucina, chiedi: ci accordiamo con il produttore. Per gli altri prodotti ti scriviamo quando arrivano.'),
           ('Devo lasciare il mio distributore?', 'No. Ti diamo quello che lui non ha.'),
           ('Come si paga?', 'A fattura, al produttore.'),
           ('Vendete ai privati?', 'La vetrina dei produttori è aperta a tutti. Gli ordini sono per chi compra per mestiere: ristoranti, hotel, catering, bar e aziende del food.'))
       + '<div class="etichette"><a href="riga-menu.html">La riga per il menu →</a><!--CUCINE--></div>', occhiello='Domande', h2='In breve'))
scrivi('cucine', 'Prodotti italiani per ristoranti, hotel e aziende | Filo Corto',
       'Formaggi, olio, conserve, legumi e miele di piccoli produttori italiani per ristoranti, hotel e aziende. Già assaggiati da noi, prezzi e consegne per iscritto.', cuc, menu='cucine.html')

# ---------------- CHECK-UP ----------------
chk = (capo('Check-up', 'Sei pronto <em>per le cucine?</em>',
            'Una visita, una lista uguale per tutti, un rapporto scritto. Gratis per i primi produttori.',
            '<div class="btns" style="margin-top:8px">' + btn('produttori.html#candidati', 'Candidati') + btn('prova.html', 'Intanto, fai la prova', '') + '</div>')
 + fascia_foto('barattoli', 'Barattoli di conserve su uno scaffale')
 + sez(tessere(('Documenti', 'Registrazione, autocontrollo, registri, formazione.', False),
               ('Prodotto', 'Origine delle materie prime, lotti, etichette, allergeni.', True),
               ('Consegne e prezzi', 'Trasporto, tempi, listino, quantità.', False), cls='tre'),
       cls='bianca', occhiello='Cosa guardiamo', h2='Tre aree, 14 punti')
 + sez(passi(('La visita', 'In azienda, con la lista.'), ('La prova del lotto', 'Da un prodotto venduto, carte alla mano, fino alle materie prime.'), ('Il rapporto', 'Esito: pronto, quasi pronto, da preparare.'), ('Cosa sistemare', 'Ti diciamo cosa mettere a posto, in ordine.')), cls='scura', occhiello='Come funziona', h2='Quattro passi')
 + sez('<p class="grande">Ristoranti e hotel devono qualificare i fornitori nel loro piano HACCP: il check-up ti prepara a questo. Lo fa Valerio Semeraro, Food Specialist e consulente HACCP.</p>'
       '<p style="margin:14px 0 18px">Per la pagina in vetrina e per l\'assaggio dei prodotti non serve. E non conta per il primo <a href="filo-doro.html">filo d\'oro</a>, che ha una sua visita, gratuita. È invece il primo passo del percorso con SicuroFood che porta al secondo filo.</p>'
       + gettoni('Non è una certificazione', 'Non sostituisce i controlli ufficiali', 'Non conta per il primo filo d\'oro', 'Non garantisce vendite'), occhiello='Perché serve', h2='Patti chiari')
 + CTA)
scrivi('check-up', 'Check-up: sei pronto per vendere ai ristoranti? | Filo Corto',
       'Visita in azienda, lista uguale per tutti, rapporto scritto: documenti, origine, lotti, etichette, consegne. Gratis per i primi produttori.', chk, menu='check-up.html')

# ---------------- COME FUNZIONA ----------------
cf = (capo('Come funziona', 'Chi produce, chi compra. <em>Un filo solo.</em>',
           'Niente magazzino, niente rivendita. Mettiamo in contatto chi produce e chi compra per mestiere, con le stesse regole per tutti.')
 + fascia_foto('mercato', 'Il banco di un mercato rionale')
 + sez('<div class="due"><div class="riquadro"><h3>Se produci</h3>' + passi(('Ti candidi', '2 minuti.'), ('Mandi i campioni', 'Li assaggiamo uno per uno.'), ('Esce la tua pagina', 'In vetrina, con il tuo QR e i prodotti che ci hanno convinto.')) +
       '</div><div class="riquadro m"><h3>Se compri</h3>' + passi(('Scegli', 'Tra i prodotti assaggiati.'), ('Provi, se vuoi', 'Ci accordiamo con il produttore.'), ('Ordini', 'Fattura diretta.')) + '</div></div>' + PATTI
       + '<p class="piccolo" style="margin-top:18px">Consegne: le fa il produttore, nei giorni scritti nel suo listino. Non siamo un e-commerce per privati, né un grossista, né un ente di certificazione.</p>', cls='bianca')
 + sez(passi(('Prima di tutto, l\'assaggio.', 'Ogni prodotto, ogni volta, senza eccezioni.'),
             ('A giudicare sono chef veri.', 'Più palati, mai uno solo: gente che cucina ogni giorno.'),
             ('Un giudizio pulito.', 'Conta solo quello che c\'è nel piatto.'),
             ('Buono, italiano, in regola.', 'Gusto pieno, materia prima italiana, etichetta e lotto a posto.'),
             ('Qui trovi solo chi ci ha convinto.', 'Una selezione vera, non un elenco.'))
       + '<p style="margin-top:26px;max-width:62ch;opacity:.85">Il <a href="filo-doro.html">filo d\'oro</a> va oltre: il produttore apre le porte della sua azienda e ci mostra come lavora.</p>',
       cls='scura', occhiello='Il metodo', h2='Come scegliamo', ident='come-scegliamo')
 + sez(FILI, occhiello='La differenza', h2='Meno passaggi, più valore')
 + CTA)
scrivi('come-funziona', 'Come funziona Filo Corto | Filo Corto',
       'Il produttore ha la sua pagina, i prodotti li assaggiamo uno per uno. Chi compra ordina, il produttore consegna e fattura. Solo materie prime italiane.', cf, menu='come-funziona.html')

# ---------------- CHI SIAMO ----------------
cs = (capo('Chi siamo', 'Appassionati <em>di cibo vero.</em>',
           'Veniamo dalle cucine. Vogliamo che il prodotto delle nostre terre torni nei piatti.')
 + fascia_foto('mani', 'Mani di un contadino con patate appena raccolte', 'largo')
 + sez('<div class="manifesto"><p>Da una parte ottimi piccoli produttori. Dall\'altra cucine che comprano solo dai grandi distributori.<br><em>Filo Corto accorcia questa distanza.</em></p>'
       '<p style="margin-bottom:28px">Tra chi produce e chi cucina, oggi, ci sono troppi passaggi. Noi ne lasciamo uno.</p></div>'
       + tessere(('Si sa chi lo fa', 'Nome e indirizzo.', False), ('È italiano', 'Materie prime italiane.', True),
                 ('Si racconta', 'Una storia vera, per il menu.', False), ('È in regola', 'Documenti e lotti.', True)), cls='scura', occhiello='Cibo vero', h2='Cosa intendiamo')
 + sez('<p class="grande">Valerio Semeraro, Food Specialist e consulente HACCP, segue le adesioni e fa i check-up.</p><p style="margin-top:14px"><a href="mailto:info@ilfilocorto.it">info@ilfilocorto.it</a></p>', cls='bianca', occhiello='Chi cura il progetto', h2='Valerio Semeraro')
 + CTA)
scrivi('chi-siamo', 'Chi siamo: appassionati del cibo vero | Filo Corto',
       'Filo Corto nasce dalle cucine: appassionati del cibo vero che vogliono riportare il prodotto delle nostre terre in ristoranti, bar e hotel.', cs, menu='chi-siamo.html')

# ---------------- PER CONSORZI E TERRITORI ----------------
enti = (capo('Per i territori', 'Portiamo i vostri produttori <em>nelle cucine.</em>',
             'Consorzi, GAL, biodistretti, Comuni, Pro Loco, mercati contadini, gruppi di acquisto: se conoscete piccoli produttori, possiamo lavorare insieme. Senza costi.',
             '<div class="btns" style="margin-top:8px"><a class="btn verde" href="mailto:info@ilfilocorto.it?subject=Filo%20Corto%20e%20il%20nostro%20territorio">Scriveteci →</a></div>')
 + fascia_foto('civita', 'Civita di Bagnoregio, in provincia di Viterbo')
 + sez('<div class="due"><div class="riquadro"><h3>Cosa mettiamo noi</h3>' + punti('Una pagina per ogni produttore, con il suo QR', 'Il check-up in azienda, gratuito per i primi produttori', '<a href="territori/">Una pagina dedicata al territorio</a>', '<a href="prodotti-tipici/">I prodotti tipici della vostra regione</a>, da collegare al vostro sito', '<a href="guide/">Guide gratuite</a> per vendere alla ristorazione') +
       '</div><div class="riquadro m"><h3>Cosa chiediamo</h3>' + punti('Far conoscere la rete ai vostri produttori', 'Dirci quali prodotti raccontano il territorio', 'Nessun contributo economico') + '</div></div>'
       + gettoni('Nessun costo', 'Fattura diretta del produttore', 'Nessuna vendita promessa', 'Solo materie prime italiane'), cls='bianca')
 + sez('<div class="tappe"><div class="ora"><b>Oggi</b><span>I primi produttori e i primi territori sono online</span></div><div><b>Cerchiamo</b><span>Il prossimo territorio: può essere il vostro</span></div><div><b>Insieme</b><span>Assaggi, pagine dei produttori, cucine</span></div></div>'
       , occhiello='A che punto siamo', h2='Il prossimo territorio')
 + sez('<div class="fascia"><h2>Lavoriamo insieme?</h2><a class="btn miele" href="mailto:info@ilfilocorto.it?subject=Filo%20Corto%20e%20il%20nostro%20territorio">info@ilfilocorto.it →</a></div>', cls='verde-b'))
scrivi('enti', 'Per consorzi, GAL e territori | Filo Corto',
       'Consorzi, GAL, Comuni, Pro Loco e gruppi di acquisto: portiamo i piccoli produttori del territorio nelle cucine di ristoranti e hotel. Senza costi.', enti)

# ---------------- DOMANDE ----------------
FP = [('Aderire costa?', 'No. Gratis, senza impegno. Esci quando vuoi.'),
      ('Mi garantite vendite?', 'No. Scelgono le cucine: noi ti presentiamo bene.'),
      ('Quanto guadagna Filo Corto?', 'Oggi niente: la vetrina è gratuita. Un eventuale margine sugli ordini, solo con un accordo scritto con il produttore.'),
      ('Chi fattura?', 'Tu, il produttore. La cucina paga te.'),
      ('Devo consegnare io?', 'Sì: le consegne le fa il produttore, nei giorni scritti nel suo listino.'),
      ('Entrano tutti?', 'Tutti i piccoli produttori italiani che lavorano materie prime italiane possono avere la loro pagina. I prodotti invece si scelgono: ci mandi un campione, lo assaggiamo e guardiamo etichetta e lotto. La pagina esce dopo l\'assaggio, solo con i prodotti che ci hanno convinto e il riquadro del nostro assaggio. Dove mandare il campione te lo diciamo noi per email; la spedizione è a tuo carico. Se un prodotto non convince te lo diciamo in privato, e puoi rimandarlo. La visita in azienda per il filo d\'oro viene dopo: è gratuita e la proponiamo noi.'),
      ('Cos\'è il check-up?', 'Una visita con una lista uguale per tutti: documenti, origine, lotti, etichette, consegne. Gratis per i primi. Non serve per avere la pagina e non conta per il primo filo d\'oro: è il primo passo del percorso con SicuroFood per il secondo. Non è una certificazione.'),
      ('Il filo d\'oro si paga?', 'Il primo filo no: la visita è gratuita e la proponiamo noi ai produttori già in vetrina. Il secondo filo premia il produttore che cresce con noi: sicurezza alimentare, etichette, confezioni e comunicazione, con la consulenza di SicuroFood, il progetto da cui nasce Filo Corto, a un prezzo riservato ai produttori della rete. Per noi questa crescita conta quanto il gusto. L\'assaggio e la vetrina non dipendono mai da servizi a pagamento. Non è una certificazione.'),
      ('Cos\'è la pagina con il QR?', 'Ogni produttore della rete può avere una pagina sul sito e un QR che porta lì: si mette su etichette, cassette e menu. Esce solo se la approvi; i prodotti compaiono man mano che li assaggiamo.'),
      ('Materie prime estere?', 'No. Solo materie prime coltivate o allevate in Italia, niente importazioni, né dall\'Europa né da fuori. Lo guardiamo sull\'etichetta del campione e, per il filo d\'oro, nella visita in azienda.'),
      ('Quali prodotti cercate?', 'Per iniziare, quelli che si conservano: formaggi stagionati, olio, conserve, legumi, miele, vino e birra, farine, pasta, salumi.')]
FC = [('Posso già ordinare?', 'Sì, dai produttori già in rete: ordini direttamente a loro. Se prima vuoi provare un prodotto nella tua cucina, chiedi: ci accordiamo con il produttore. Per gli altri prodotti ti scriviamo quando arrivano.'),
      ('Da dove vengono i prodotti?', 'Da piccoli produttori, con materie prime italiane. Su ogni prodotto: chi e dove.'),
      ('Devo lasciare il distributore?', 'No. Ti diamo quello che lui non ha.'),
      ('Come si paga?', 'A fattura, al produttore.'),
      ('Posso scrivere il nome del produttore nel menu?', 'Sì: c\'è uno strumento gratuito per la riga del menu. Per i produttori della rete puoi aggiungere il QR della loro pagina.'),
      ('Vendete ai privati?', 'La vetrina dei produttori è aperta a tutti. Gli ordini sono per chi compra per mestiere: ristoranti, hotel, catering, bar e aziende del food.')]
dom = (capo('Domande', 'Domande <em>frequenti.</em>', 'Risposte brevi.')
 + sez(faq(*FP), cls='bianca', occhiello='Se produci', h2='Produttori')
 + sez(faq(*FC), occhiello='Se compri', h2='Per chi compra') + CTA)
faqjson = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FP + FC]}, ensure_ascii=False)
scrivi('domande', 'Domande frequenti: produttori e cucine | Filo Corto',
       'Quanto costa aderire, chi fattura, cos\'è il check-up, materie prime italiane, si può già ordinare: le risposte brevi per produttori e cucine.', dom, extra=f'schema: {faqjson}\n')

# ---------------- LA PROVA (dieci domande) ----------------
# Ogni voce: domanda, titolo della cosa da sistemare, cosa fare, guida da leggere (facoltativa).
PROVA = [
 ('La tua attività è registrata presso l\'autorità sanitaria?', 'Registrazione sanitaria', 'È il primo documento che una cucina può chiederti. Si chiede con una notifica allo sportello unico (SUAP) del tuo Comune.', 'guide/documenti-per-vendere-ai-ristoranti.html'),
 ('Hai un piano di autocontrollo scritto e aggiornato?', 'Autocontrollo', 'Se trasformi, serve un piano scritto basato sui principi HACCP. Se fai solo produzione primaria, tieni in ordine registri e buone pratiche.', 'guide/haccp-piccoli-produttori.html'),
 ('Ogni confezione ha un lotto, e sai a chi l\'hai venduta?', 'Lotti e rintracciabilità', 'Un numero di lotto su ogni confezione e un registro delle vendite: se c\'è un problema, ritiri solo quello.', ''),
 ('Le tue etichette sono complete, con gli allergeni in evidenza?', 'Etichette', 'Le voci principali: nome del prodotto, ingredienti con allergeni evidenziati, quantità, scadenza, lotto, il tuo nome e indirizzo.', 'guide/documenti-per-vendere-ai-ristoranti.html'),
 ('Le tue materie prime sono coltivate o allevate in Italia?', 'Origine italiana', 'Nella rete entrano solo prodotti fatti con materie prime italiane. Tieni fatture e documenti dei tuoi fornitori.', ''),
 ('Hai un listino per la ristorazione, con prezzi senza IVA?', 'Listino', 'Una pagina: prodotto, formato da cucina, prezzo senza IVA, ordine minimo, fino a quando vale.', 'guide/listino-per-ristoranti.html'),
 ('Puoi consegnare in giorni fissi, ogni settimana?', 'Consegne', 'Scegli uno o due giorni fissi e un orario limite per gli ordini. Per una cucina la puntualità vale quanto il prodotto.', 'guide/cosa-chiede-uno-chef.html'),
 ('Sai quanta merce puoi garantire ogni settimana?', 'Quantità', 'Scrivi una quantità settimanale che puoi mantenere. Meglio poca e sicura.', ''),
 ('Puoi lasciare un campione gratuito a una cucina?', 'Campione', 'Lo chef decide assaggiando. Prepara un formato piccolo da lasciare, con la scheda del prodotto.', ''),
 ('Hai deciso come farti pagare: fattura e tempi?', 'Pagamenti', 'Scrivi nel listino i tempi di pagamento e le coordinate. Patti chiari dal primo ordine.', 'guide/vendere-ai-ristoranti.html'),
]
FRASI = ['Hai le carte in regola per presentarti. Candidati: il prossimo passo è il campione.',
         'Ti manca poco. Sistema i punti qui sotto e candidati: il check-up serve anche a questo.',
         'C\'è da lavorare, ed è normale. Parti dai punti qui sotto: sono in ordine di importanza.']
prova_js = ('<script>(function(){var D=' + json.dumps([list(v) for v in PROVA], ensure_ascii=False) + ',F=' + json.dumps(FRASI, ensure_ascii=False) + ';'
 'var n=0,r=[],el=function(i){return document.getElementById(i)},P=el("prova"),E=el("esito");'
 'function disegna(){var h="";for(var i=0;i<D.length;i++)h+=\'<i class="\'+(i<n?"f":i===n?"o":"")+\'"></i>\';'
 'el("pallini").innerHTML=h+"<span>"+(n+1)+" di "+D.length+"</span>";el("q").textContent=D[n][0];el("indietro").hidden=n===0}'
 'function fine(){var tot=0,h="",i;for(i=0;i<r.length;i++)tot+=r[i];var liv=tot>=16?0:tot>=10?1:2;'
 'el("punti").textContent=tot;el("livello").textContent=["Pronto","Quasi pronto","Da preparare"][liv];el("frase").textContent=F[liv];'
 'for(i=0;i<D.length;i++)if(r[i]<2)h+="<li><b>"+D[i][1]+"</b><span>"+D[i][2]+(D[i][3]?\' <a href="\'+D[i][3]+\'">Leggi la guida →</a>\':"")+"</span></li>";'
 'el("fare").innerHTML=h;el("blocco-fare").hidden=!h;P.hidden=true;E.hidden=false;setTimeout(function(){el("barra").style.width=(tot*5)+"%"},80);E.focus()}'
 'P.querySelectorAll(".risposte button").forEach(function(b){b.addEventListener("click",function(){r[n]=+b.getAttribute("data-p");n++;if(n<D.length)disegna();else fine()})});'
 'el("indietro").addEventListener("click",function(){if(n>0){n--;disegna()}});'
 'el("rifai").addEventListener("click",function(){n=0;r=[];E.hidden=true;P.hidden=false;el("barra").style.width="0";disegna();P.scrollIntoView({block:"center"})});'
 'P.hidden=false;disegna()})();</script>')
prova = (capo('<a href="produttori.html">Produttori</a> / La prova', 'Dieci domande, <em>due minuti.</em>',
              'Scopri se sei pronto per vendere a ristoranti e hotel. Nessuna registrazione: le risposte restano sul tuo dispositivo.')
 + '<section class="sez bianca stretta"><div class="wrap">'
   '<div class="prova" id="prova" hidden><div class="pallini" id="pallini" aria-hidden="true"></div><p class="q" id="q" aria-live="polite"></p>'
   '<div class="risposte"><button type="button" class="si" data-p="2">Sì</button><button type="button" data-p="1">In parte</button><button type="button" data-p="0">No</button></div>'
   '<button type="button" class="indietro" id="indietro" hidden>← Domanda precedente</button></div>'
   '<div class="esito" id="esito" hidden tabindex="-1"><p class="occhiello" style="margin:0">Il tuo risultato</p>'
   '<div class="punteggio"><span class="cifra-g"><span id="punti">0</span><small>/20</small></span><span class="livello" id="livello"></span></div>'
   '<div class="barra-p"><i id="barra"></i></div><p class="grande" id="frase"></p>'
   '<div id="blocco-fare"><h3 style="margin-bottom:14px">Da sistemare, in ordine</h3><ul class="da-fare" id="fare"></ul></div>'
   '<div class="btns">' + btn('produttori.html#candidati', 'Candidati alla rete') + '<button type="button" class="btn" id="rifai">Rifai la prova</button></div>'
   '<p class="piccolo">Questa prova è un orientamento: non è il check-up e non è una certificazione. Le risposte non vengono inviate a nessuno.</p></div>'
   '<noscript><p class="grande">Per fare la prova serve JavaScript. In alternativa leggi la guida <a href="guide/documenti-per-vendere-ai-ristoranti.html">Documenti e requisiti</a>.</p></noscript>'
   '</div></section>' + prova_js
 + sez(tessere(('Documenti', 'Registrazione, autocontrollo, lotti, etichette.', False), ('Prodotto', 'Origine italiana, listino, campione.', True), ('Servizio', 'Consegne, quantità, pagamenti.', False), cls='tre')
       + '<div class="etichette"><a href="check-up.html">Il check-up in azienda →</a><a href="guide/">Le guide →</a></div>', occhiello='Cosa misura', h2='Le stesse cose che guarda una cucina')
 + CTA)
scrivi('prova', 'Pronto per i ristoranti? La prova in 10 domande | Filo Corto',
       'Dieci domande per i piccoli produttori: documenti, lotti, etichette, listino, consegne. In due minuti sai cosa ti manca per vendere a ristoranti e hotel.', prova, menu='produttori.html')

# ---------------- LA RIGA PER IL MENU ----------------
riga_js = ('<script>(function(){var el=function(i){return document.getElementById(i)},c=["rp","rn","rl","rd"].map(el),es=["Pecorino stagionato","Azienda agricola Rossi","Pienza (SI)",""];'
 'function testo(){var v=c.map(function(x){return x.value.trim()}),vuoto=!(v[0]||v[1]||v[2]);if(vuoto)v=es.slice(0,3).concat(c[3].value.trim());'
 'var t=v[0]+(v[1]?(v[0]?" – ":"")+v[1]:"")+(v[2]?", "+v[2]:"");if(t)t+=".";return{riga:t,det:v[3],vuoto:vuoto}}'
 'function disegna(){var t=testo();el("riga").textContent=t.riga;el("riga").style.opacity=t.vuoto?".45":"1";el("det").textContent=t.det;el("copiato").textContent=""}'
 'c.forEach(function(x){x.addEventListener("input",disegna)});'
 'el("copia").addEventListener("click",function(){var t=testo(),s=t.riga+(t.det?" "+t.det.charAt(0).toUpperCase()+t.det.slice(1)+".":"");'
 'function fatto(){el("copiato").textContent="Copiata. Incollala nel tuo menu."}'
 'if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(s).then(fatto,vecchio)}else vecchio();'
 'function vecchio(){var a=document.createElement("textarea");a.value=s;a.style.position="fixed";a.style.opacity="0";document.body.appendChild(a);a.select();try{document.execCommand("copy");fatto()}catch(e){el("copiato").textContent="Seleziona la riga e copiala a mano."}document.body.removeChild(a)}});'
 'disegna()})();</script>')
riga = (capo('<a href="cucine.html">Per chi compra</a> / La riga per il menu', 'Il produttore, <em>nel tuo menu.</em>',
             'Scrivi prodotto, produttore e luogo: la riga è pronta da copiare. Gratis, per qualsiasi fornitore.')
 + '<section class="sez bianca stretta"><div class="wrap due" style="align-items:center">'
   '<div class="modulo"><div class="form">'
   '<label class="full">Prodotto<input id="rp" type="text" maxlength="80" placeholder="Es. Pecorino stagionato" autocomplete="off"></label>'
   '<label class="full">Produttore<input id="rn" type="text" maxlength="80" placeholder="Es. Azienda agricola Rossi" autocomplete="off"></label>'
   '<label>Luogo<input id="rl" type="text" maxlength="60" placeholder="Es. Pienza (SI)" autocomplete="off"></label>'
   '<label>Dettaglio (facoltativo)<input id="rd" type="text" maxlength="80" placeholder="Es. latte crudo, 12 mesi" autocomplete="off"></label></div></div>'
   '<div><div class="carta-menu"><b>Sul menu</b><p id="riga">Pecorino stagionato – Azienda agricola Rossi, Pienza (SI).</p><small id="det"></small></div>'
   '<div class="btns" style="margin-top:24px"><button type="button" class="btn verde" id="copia">Copia la riga</button></div><p class="copiato" id="copiato" aria-live="polite"></p></div>'
   '</div></section>' + riga_js
 + sez(tessere(('Solo cose vere', 'Scrivi ciò che il produttore conferma.', False), ('DOP, IGP, bio', 'Solo per il prodotto certificato.', True), ('Tienila aggiornata', 'Cambi fornitore? Cambia la riga.', False), cls='tre'),
       occhiello='Tre regole', h2='Il menu è un\'informazione al cliente')
 + '<section class="sez verde-b"><div class="wrap fascia"><h2>Cerchi produttori da raccontare?</h2>' + btn('cucine.html#richiesta', 'Chiedi un campione', 'miele') + '</div></section>')
scrivi('riga-menu', 'La riga per il menu: scrivi il nome del produttore | Filo Corto',
       'Strumento gratuito per ristoranti, bar e hotel: scrivi prodotto, produttore e luogo e copia la riga pronta per il menu.', riga, menu='cucine.html')


# ---------------- GRAZIE, ERRORE, PAGINA NON TROVATA ----------------
def avviso(h1, grande, bottoni):
    return f'<div class="wrap"><div class="avviso">{CERCHIONE}<h1>{h1}</h1><p class="grande">{grande}</p><div class="btns">{bottoni}</div></div></div>'


scrivi('grazie', 'Ricevuto, grazie | Filo Corto', 'Abbiamo ricevuto il tuo messaggio.',
       avviso('Ricevuto. <em>Grazie.</em>', 'Ti abbiamo mandato un\'email di conferma con i prossimi passi. Se non la vedi, guarda nella posta indesiderata.',
              btn('./', 'Torna alla pagina iniziale') + btn('guide/', 'Leggi le guide', '')), extra='noindex: si\n')
scrivi('errore', 'Il messaggio non è partito | Filo Corto', 'Il messaggio non è partito: riprova o scrivici per email.',
       avviso('Qualcosa non ha <em>funzionato.</em>', 'Il messaggio non è partito. Controlla di aver compilato tutti i campi e riprova, oppure scrivi a <a href="mailto:info@ilfilocorto.it">info@ilfilocorto.it</a>.',
              '<a class="btn verde" href="javascript:history.back()">← Torna al modulo</a>' + btn('./', 'Pagina iniziale', '')), extra='noindex: si\n')
scrivi('404', 'Pagina non trovata | Filo Corto', 'Questa pagina non c\'è.',
       avviso('Questa pagina <em>non c\'è.</em>', 'Forse l\'indirizzo è cambiato. Riparti da qui.',
              btn('/', 'Pagina iniziale') + btn('/produttori.html', 'Sono un produttore', '') + btn('/cucine.html', 'Cerco produttori', '') + btn('/guide/', 'Le guide', '')), extra='noindex: si\nradice: /\n')

# ---------------- CREDITI DELLE FOTO ----------------
# Le foto scelte (licenza Unsplash, uso libero): nome del file, soggetto, autore, codice della pagina su Unsplash.
# La pagina dei crediti elenca solo quelle che sono davvero nel sito (file presenti in site/foto/).
FOTO_CREDITI = [('ulivo', 'Olive sul ramo dopo la pioggia', 'The Now Time', 'hnkdeJJoY-A'), ('olive', 'Olive verdi sul ramo', 'Janine Joles', '-8nbY8W2YEE'),
                ('mani', 'Mani con patate appena raccolte', 'JESHOOTS.COM', 'fp1x-X7DwDs'), ('chef', 'Chef che impiatta', 'Urban Gyllström', 'MaWMfm-HCqQ'),
                ('barattoli', 'Barattoli su uno scaffale', 'Artem Kostelnyuk', 'NrqKwJ1KPo8'), ('cassette', 'Verdure in cassette di legno', 'Noah Buisson', 'XPltBlxfChk'),
                ('mercato', 'Banco di un mercato rionale', 'Ágatha Depiné', 'sgQTbIU43Mg'), ('civita', 'Civita di Bagnoregio', 'Pablo Allendes', 'aVWzRGYLjZI'),
                ('legumi', 'Legumi secchi al mercato', 'Shelley Pauls', 't4X660oKiYs')]
FOTO_COMMONS = [('Costa del Cilento', 'NPVF', 'CC BY 3.0', 'Cilento-Coast.JPG'),
                ('Fichi del Cilento al sole', 'Bodulinek', 'CC BY-SA 2.0', 'Figs_of_Cilento_(Italy).jpg'),
                ('Soppressata di Gioi', 'Giuseppe Cucco', 'CC BY-SA 2.0', 'Soppressata_di_Gioi_(Cilento).jpg'),
                ('Cicerale', 'BreilD', 'CC BY-SA 3.0', 'Cicerale.JPG'),
                ('Ulivi secolari nel Parco del Cilento', 'Pyxous', 'CC BY-SA 4.0', 'Ancient_olive_trees.jpg'),
                ('Padula, nel Vallo di Diano', 'Bernard Gagnon', 'CC BY 4.0', 'View_of_Padula_01.jpg'),
                ('Il Cilento visto dall\'alto', 'Ottantafame', 'CC BY-SA 4.0', 'Cilento_(aerial_view).jpg'),
                ('Baccello di Lathyrus cicera', 'Daniel Villafruela', 'CC BY-SA 4.0', 'Lathyrus_cicera-Gesse_chiche-Graines-20160427.jpg'),
                ('Pecorini su un banco', 'Marco Varisco', 'CC BY-SA 2.0', 'Pecorini.jpg')]
from tipici_schede import PRODOTTI as TIPICI  # noqa: E402
FOTO_COMMONS += [(p['foto'][1], p['foto'][2].replace('&', '&amp;'), p['foto'][3], quote(p['foto'][4])) for p in TIPICI if p.get('foto') and p['foto'][4] and not p['foto'][0].startswith('../')]   # le foto dei prodotti tipici
presenti = [c for c in FOTO_CREDITI if any(n.split('-')[0] == c[0] for n in FOTO_PRESENTI)]
if presenti:
    elenco_foto = ('<div class="scorri-x"><table><thead><tr><th>Foto</th><th>Autore</th><th>Fonte</th></tr></thead><tbody>'
                   + ''.join(f'<tr><td>{t}</td><td>{a}</td><td><a href="https://unsplash.com/photos/{c}" rel="noopener">Unsplash</a></td></tr>' for _, t, a, c in presenti)
                   + '</tbody></table></div><p>Le foto hanno licenza libera (licenza Unsplash) e sono salvate sul nostro server: chi visita il sito non si collega a servizi esterni.</p>'
                   + '<h2>Foto degli articoli e dei prodotti tipici</h2><div class="scorri-x"><table><thead><tr><th>Foto</th><th>Autore</th><th>Licenza e fonte</th></tr></thead><tbody>'
                   + ''.join(f'<tr><td>{t}</td><td>{a}</td><td><a href="https://commons.wikimedia.org/wiki/File:{f}" rel="noopener">{l}, Wikimedia Commons</a></td></tr>' for t, a, l, f in FOTO_COMMONS)
                   + '</tbody></table></div><p>Queste foto vengono da Wikimedia Commons, con licenza libera (Creative Commons o pubblico dominio): le abbiamo ridimensionate e ritagliate. Anche queste sono salvate sul nostro server.</p>')
    sotto = 'Grazie a chi ha scattato le foto di questo sito.'
else:
    elenco_foto = '<p>Per ora il sito usa solo disegni nostri. Quando aggiungeremo delle fotografie, qui troverai i nomi di chi le ha scattate.</p>'
    sotto = 'Chi ha fatto le immagini di questo sito.'
cred = (capo('Crediti', 'Crediti <em>delle immagini.</em>', sotto)
 + '<section class="sez bianca"><div class="wrap prosa">' + elenco_foto
 + '<p>Disegni e icone: Filo Corto. Caratteri: Archivo e Manrope (licenza SIL Open Font).</p>'
   '<p>Le foto delle pagine dei produttori sono dei produttori, pubblicate con il loro permesso.</p></div></section>')
scrivi('crediti', 'Crediti delle immagini | Filo Corto', 'Gli autori delle immagini usate sul sito di Filo Corto.', cred, extra='noindex: si\n')

# ---------------- IL FILO D'ORO ----------------
filo = (capo('Il filo d\'oro', 'Il filo <em>d\'oro.</em>',
             'La nostra guida dei piccoli produttori. Riservata ai produttori già in vetrina che superano la visita. A giudicare sono esperti del gusto: chef e professionisti della ristorazione.')
 + sez('<div class="due"><div class="riquadro">' + fili_oro(1, True) + '<h3>Un filo d\'oro</h3><p>Selezionato. Un prodotto vero, fatto bene, pronto per la ristorazione. Lo raccomandiamo.</p></div>'
       '<div class="riquadro m">' + fili_oro(2, True) + '<h3>Due fili d\'oro</h3><p>Eccellenza. Il meglio della rete: un prodotto da mettere in carta con il suo nome, e un produttore che è cresciuto con noi: sicurezza alimentare, confezioni, etichette e il modo di raccontarsi.</p></div></div>',
       cls='bianca', occhiello='Due livelli', h2='Uno o due fili')
 + sez(passi(('Il campione', 'Il produttore ce lo manda: lo assaggiamo e guardiamo etichetta e lotto.'),
             ('La visita', 'Gratuita. La proponiamo noi ai produttori già in vetrina, con la stessa lista per tutti.'),
             ('Il giudizio', 'Il primo filo d\'oro arriva con la visita. Il secondo, con il percorso di crescita insieme a SicuroFood. Si rivede ogni anno.'))
       + '<p style="margin-top:26px;max-width:62ch;opacity:.85">Ogni campione è giudicato da più persone, mai da una sola. Chi conosce un produttore non ne giudica i prodotti. L\'assaggio, la vetrina e il primo filo non si pagano.</p><p style="margin-top:14px;max-width:62ch;opacity:.85"><b>Il secondo filo: crescere insieme.</b> Scegliere un piccolo produttore è solo l\'inizio: per noi conta accompagnarlo. Prima di ordinare, una cucina guarda la sicurezza alimentare, la chiarezza delle etichette, la confezione giusta per il servizio. E un buon prodotto vale di più quando sa raccontarsi. Su tutto questo i produttori della rete possono contare su SicuroFood, il progetto da cui nasce Filo Corto, con una consulenza dedicata a un prezzo riservato. Il secondo filo d\'oro va a chi completa questo percorso: è il segno di un\'azienda pronta per le cucine più esigenti.</p>',
       cls='scura', occhiello='Come si entra', h2='Assaggio, visita, giudizio')
 + sez(tessere(('Il gusto', 'Il prodotto si assaggia, sempre.', False),
               ('La materia prima', 'Solo materie prime italiane.', True),
               ('La serietà', 'Etichetta, lotto e documenti in ordine.', False),
               ('La parola data', 'Consegne puntuali, quantità garantite.', True))
       + gettoni('Uguali per tutti', 'Il primo filo è gratuito', 'Chi non entra non compare', 'Si rivede ogni anno', 'Non è una certificazione'),
       occhiello='Cosa valutiamo', h2='Quattro cose, uguali per tutti')
 + '<section class="sez verde-b"><div class="wrap fascia"><h2>Produci un prodotto vero? Mandaci il campione.</h2>' + btn('produttori.html#candidati', 'Candidati', 'miele') + '</div></section>')
scrivi('filo-doro', 'Il filo d\'oro: la guida dei piccoli produttori | Filo Corto',
       'Il filo d\'oro è la guida di Filo Corto ai piccoli produttori italiani: assaggio, visita in azienda, uno o due fili d\'oro.', filo, menu='filo-doro.html')

# La lista delle cose pronte: arriva dall'app Filo Verde (pronto.php) e si vede solo dopo il sì di Filo Corto.
DISPONIBILE_JS = """<script>(function(){var L=document.getElementById('lista'),E=function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
function data(s){var p=s.split('-');return new Date(p[0],p[1]-1,p[2]).toLocaleDateString('it-IT',{day:'numeric',month:'long'})}
function mostra(v){L.textContent='';if(!v.length){var d=E('div','disp-v');d.append(E('h2','','Oggi la lista è vuota.'),E('p','','Dicci cosa cerchi: lo chiediamo noi ai produttori.'));var a=E('a','btn','Scrivi cosa cerchi');a.href='cucine.html#richiesta';d.append(a);L.append(d);return}
v.forEach(function(x){var s=E('article','disp-c'),a=E('a','btn','Lo voglio in cucina');s.append(E('p','piccolo',x.azienda+(x.comune?', '+x.comune:'')),E('h2','',x.nome),E('p','disp-q',x.q));s.append(E('p','','Fino al '+data(x.fino)+(x.nota?'. '+x.nota:'')));a.href='cucine.html?prodotto='+encodeURIComponent(x.nome+' ('+x.azienda+')')+'#richiesta';s.append(a);L.append(s)})}
fetch('pronto.php?lista=1').then(function(r){return r.json()}).then(function(j){mostra(j.voci||[])}).catch(function(){mostra([])})})();</script>"""
scrivi('disponibile', 'Disponibile oggi dai produttori | Filo Corto', 'Quello che i produttori di Filo Corto hanno pronto adesso, per la tua cucina.',
       '<style>.disp{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:18px}.disp-c{background:var(--alba);border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:6px;align-items:flex-start}'
       '.disp-c h2{font-size:28px;margin:0}.disp-c p{margin:0}.disp-q{font-size:22px;font-weight:650;color:var(--ink)}.disp-c .btn{margin-top:14px}.disp-v{grid-column:1/-1}.disp-v p{margin:8px 0 20px}</style>'
       + capo('Disponibile oggi', 'Disponibile <em>oggi.</em>', 'Quello che i nostri produttori hanno pronto adesso. Chiedi con un tocco, ti rispondiamo noi.')
       + '<section class="sez bianca"><div class="wrap"><div class="disp" id="lista"><p>Un attimo…</p></div><p class="piccolo" style="margin-top:28px">Sono prodotti che abbiamo già assaggiato. Quantità e date le scrive il produttore: prezzo e consegna si concordano con lui.</p></div></section>'
       + DISPONIBILE_JS, menu='cucine.html', extra='noindex: si\n')

print('pagine scritte')
