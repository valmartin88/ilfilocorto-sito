#!/usr/bin/env python3
"""Filo Corto – genera il sito.

Uso: python3 build.py
Prima riscrive le pagine principali (strumenti/pagine.py -> src/pagine/), poi costruisce site/:
- src/pagine/<nome>.html      -> site/<nome>.html
- src/guide/<slug>.html       -> site/guide/<slug>.html          guide per i produttori
- src/territori/<slug>.html   -> site/territori/<slug>.html      le zone d'Italia
- src/cucine/<slug>.html      -> site/per-le-cucine/<slug>.html  i prodotti italiani, per chi cucina
- strumenti/tipici.py         -> site/prodotti-tipici/          «L'Italia da assaggiare»: la mappa e le schede dei prodotti
- strumenti/piante.py         -> site/filo-verde/                «Filo Verde»: sintomi, cause, rimedi e potature
- src/produttori/<slug>.html  -> site/produttori/<slug>.html     i produttori della rete, ognuno con il suo QR
  Si pubblica un produttore SOLO con il consenso scritto (vedi README). I prodotti compaiono solo dopo l'assaggio (campo assaggi).
  La visita in azienda serve per il filo d'oro.
Ogni file in src/ comincia con righe "chiave: valore", poi una riga "---", poi il corpo HTML.
Alla fine controlla collegamenti e parole vietate: se trova un errore si ferma (e non si pubblica).
La cartella site/ viene copiata sopra public_html dal server (vedi README). Servono solo le librerie standard di Python.
"""
import json, pathlib, datetime, re, runpy, sys

RADICE = pathlib.Path(__file__).parent
sys.path.insert(0, str(RADICE / 'strumenti'))
import qr  # noqa: E402
import tipici  # noqa: E402
import sicurezza  # noqa: E402
import piante  # noqa: E402
import semine  # noqa: E402
import domande_verdi  # noqa: E402
import calcolatori  # noqa: E402
import conti_pagine  # noqa: E402
import azienda_pagina  # noqa: E402

URL = 'https://ilfilocorto.it/'
CSS_V = '43'
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
AUTORE = {'@type': 'Person', 'name': 'Valerio Semeraro', 'jobTitle': 'Food Specialist e consulente HACCP'}
EDITORE = {'@type': 'Organization', 'name': 'Filo Corto', 'logo': {'@type': 'ImageObject', 'url': URL + 'icona.png'}}

# Guide pubblicate prima di questo sistema: i file restano sul server, qui servono per indice e sitemap.
STORICHE = []   # le 5 guide del 25/11 stavano solo sul server: dal 28/11 sono in src/guide come le altre
# File che stanno solo sul server (non nel repository): il controllo dei collegamenti li considera presenti.
SOLO_SERVER = {'guide/' + s + '.html' for s, _, _ in STORICHE} | {'fonts/archivo.woff2', 'fonts/manrope.woff2'}
PAGINE_FISSE = ['', 'produttori.html', 'cucine.html', 'come-funziona.html', 'check-up.html', 'prova.html', 'riga-menu.html', 'guide/', 'domande.html', 'chi-siamo.html', 'filo-doro.html', 'enti.html', 'privacy.html']

LOGO = '<svg width="46" height="46" viewBox="0 0 60 60" fill="none" aria-hidden="true"><circle cx="30" cy="38" r="16.85" fill="#F2F4F0" stroke="#E8692C" stroke-width="6.3"/><circle cx="30" cy="38" r="5.85" fill="#12302B"/><path d="M30 21 C 30 11, 37 5, 48 5 C 48 15, 41 21, 30 21 Z" fill="#2f5d3a"/></svg>'
ORG = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Filo Corto', 'url': URL, 'logo': URL + 'icona.png', 'email': 'info@ilfilocorto.it', 'areaServed': 'Italia',
       'slogan': 'Dal produttore alla cucina',
       'description': 'Filo Corto dà visibilità ai piccoli produttori e porta il prodotto vero delle nostre terre in ristoranti, bar e hotel. Solo materie prime italiane.',
       'founder': {'@type': 'Person', 'name': 'Valerio Semeraro'}}
# Comparsa allo scorrimento e menu a scomparsa sui telefoni.
SCRIPT = ('<script>(function(){var t=document.querySelector(".t2"),b=t&&t.querySelector(".apri");if(b){var chiudi=function(){t.classList.remove("aperto");b.setAttribute("aria-expanded","false")};'
          'b.addEventListener("click",function(){b.setAttribute("aria-expanded",t.classList.toggle("aperto")?"true":"false")});'
          't.querySelectorAll(".menu a").forEach(function(a){a.addEventListener("click",chiudi)});document.addEventListener("keydown",function(e){if(e.key==="Escape")chiudi()})}'
          'if(!("IntersectionObserver"in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;'
          'var el=document.querySelectorAll(".porta2,.tessera,ol.passi li,.fili>div,.elenco-guide a,.modulo,.riquadro,.manifesto p,.tappe,.gettoni,.testa,.pilastri>div,.carta-s,.passi-h>div,.cat,.foto,.diverso,.passaporto,.carta-menu,.carta-p,.copertina,.foto-p img,.oro");'
          'var o=new IntersectionObserver(function(v){v.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");o.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"});'
          'el.forEach(function(x){if(x.getBoundingClientRect().top>innerHeight){x.classList.add("rv");o.observe(x)}})})();'
          # clic che interessano (candidati, richiesta delle cucine, WhatsApp): solo un numero al mese, vedi conta.php
          'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.getAttribute("href"),v=/#candidati$/.test(h)?"candidati":/#richiesta$/.test(h)?"cucina":/^https:\\/\\/wa\\.me\\//.test(h)?"whatsapp":"";'
          'if(v)try{navigator.sendBeacon(RADICE_SITO+"conta.php?p=clic-"+v)}catch(x){}});</script>')
MENU = [('produttori.html', 'Produttori'), ('cucine.html', 'Per chi compra'), ('prodotti-tipici/', 'Prodotti tipici'), ('filo-doro.html', 'Il filo d’oro'), ('guide/', 'Guide'), ('chi-siamo.html', 'Chi siamo')]   # Come funziona e Check-up stanno nel piede
STATO = {'rete': False, 'cucine': False}   # cosa esiste già: decide alcune voci di menu e piede


def leggi(percorso):
    testo = percorso.read_text(encoding='utf-8')
    testa, corpo = testo.split('\n---\n', 1)
    dati = {}
    for riga in testa.splitlines():
        if ':' in riga:
            k, v = riga.split(':', 1)
            dati[k.strip()] = v.strip()
    dati['corpo'] = corpo.strip()
    dati['slug'] = percorso.stem
    return dati


def carica(cartella, chiave):
    c = RADICE / 'src' / cartella
    return sorted((leggi(p) for p in c.glob('*.html')), key=chiave) if c.exists() else []


def mese(data):
    return MESI[int(data[5:7]) - 1] + ' ' + data[:4]


def titolo_corto(t):
    """Oltre 65 caratteri Google taglia il titolo: si toglie il nome del sito."""
    return t if len(t) <= 65 else t.removesuffix(' | Filo Corto')


def cta(r):
    return ('<section class="sez verde-b"><div class="wrap fascia"><h2>Produci in Italia? Fatti trovare.</h2>'
            f'<a class="btn miele" href="{r}produttori.html#candidati">Candidati in 2 minuti →</a></div></section>')


def cta_cucine(r):
    return ('<section class="sez miele-b"><div class="wrap fascia"><h2>Lo vuoi nella tua cucina?</h2>'
            f'<a class="btn" href="{r}cucine.html#richiesta">Chiedi un campione →</a></div></section>')


def foto_presenti():
    """Le foto disponibili: quelle nella cartella site/foto/ più quelle elencate in strumenti/foto-sul-server.txt."""
    radice = RADICE
    nomi = {p.stem for p in (radice / 'site' / 'foto').glob('*.jpg')}
    elenco = radice / 'strumenti' / 'foto-sul-server.txt'
    if elenco.exists():
        for riga in elenco.read_text(encoding='utf-8').splitlines():
            if riga.strip() and not riga.startswith('#'):
                nomi.add(riga.split()[0].removesuffix('.jpg'))
    return nomi


def foto_banda(r, nome, alt):
    if nome + '-banda' not in foto_presenti():
        alt = ''   # finché la foto non c'è esce un disegno decorativo: nessuna descrizione
    return (f'<div class="sotto-capo"><div class="wrap"><figure class="foto larga"><img src="{r}foto.php?f={nome}&amp;v=banda" alt="{alt}" width="1600" height="640" decoding="async"></figure></div></div>')


def voce(href, titolo, breve):
    return f'<a href="{href}"><b>{titolo}</b><span>{breve}</span><i>→</i></a>'


def foto_di(d):
    """Le foto di un produttore: «file | testo alternativo», separate da ; (i file stanno in site/produttori/foto/). La prima è la copertina."""
    foto = []
    for x in d.get('foto', '').split(';'):
        n, _, a = x.partition('|')
        if n.strip():
            foto.append((n.strip(), a.strip() or f'{d["nome"]}: foto {len(foto) + 1}'))
    return foto


def carta_p(d, base=''):
    """La scheda di un produttore, in home e nell'indice della rete: copertina (se c'è), zona, nome, prodotti."""
    cat, lista = d.get('categoria', ''), lista_prodotti(d)
    foto = foto_di(d)
    im = f'<img src="{base}foto/{foto[0][0]}" alt="{foto[0][1]}" loading="lazy">' if foto else ''
    return (f'<a class="carta-p{" foto" if im else ""}" href="{base}{d["slug"]}.html">{im}<div class="t"><p class="occhiello">{cat} · {d.get("zona", "")}</p>'
            f'<b>{d["nome"]}</b><span>{d["breve"]}</span>'
            + ('<ul>' + ''.join(f'<li>{x}</li>' for x in lista) + '</ul>' if lista else '') + '<i>Vai alla pagina →</i></div></a>')


def regione_di(d):
    return d.get('zona', '').split(',')[-1].strip()


def lista_prodotti(d):
    cat = d.get('categoria', '')
    lista = [x.split(',')[0].strip() for x in d.get('prodotti', '').split(';') if x.strip()][:5]
    lista = [re.sub(r'^' + re.escape(cat) + r'\s+', '', x, flags=re.I) for x in lista] if cat else lista   # «Riso Baldo bianco» nella categoria Riso diventa «Baldo bianco»
    return [x[:1].upper() + x[1:] for x in lista if x]


def fascia_p(d, i):
    """In home: una fascia intera per ogni produttore, con la foto grande. «pacco: si» = la copertina è la foto di una confezione su bianco."""
    foto = foto_di(d)
    cls = 'fascia-p' + (' r' if i % 2 else '') + (' pacco' if d.get('pacco') == 'si' else '')
    return (f'<section class="{cls}">' + (f'<img src="produttori/foto/{foto[0][0]}" alt="{foto[0][1]}" loading="lazy">' if foto else '')
            + f'<div><small>{d.get("zona", "")}</small><h2>{d["nome"]}</h2><p>{d["breve"]}</p>'
            + '<ul>' + ''.join(f'<li>{x}</li>' for x in lista_prodotti(d)) + f'</ul><a href="produttori/{d["slug"]}.html">Vai alla pagina →</a></div></section>')


def copertina_home(rete):
    """La copertina della home: la mappa con un cerchio arancione per ogni produttore (campo «punto: latitudine, longitudine»)."""
    segnati = [(d, tipici.punto_di(d['punto'])) for d in rete if d.get('punto')]
    nomi = ''
    if len(segnati) <= 4:   # con più produttori le etichette si coprirebbero: restano i cerchi e la regione accesa
        for d, (x, y) in segnati:
            foto = foto_di(d)
            nomi += (f'<a class="et-h {"sx" if x < 250 else "dx"}" style="left:{x / 6:.1f}%;top:{y / tipici.ALTO_H * 100:.1f}%" href="produttori/{d["slug"]}.html">'
                     + (f'<img src="produttori/foto/{foto[0][0]}" alt="">' if foto else '') + f'{d.get("corto") or d["nome"]}</a>')
    return ('<section class="cop-h"><div class="wrap"><div class="ti"><p class="mt">Solo materie prime italiane</p><h1>Produttori italiani, scelti da esperti del gusto.</h1>'
            '<div class="btns"><a class="btn verde" href="produttori.html#candidati">Candida il tuo prodotto</a><a class="btn" href="cucine.html">Cerco produttori</a></div></div>'
            f'<div class="mw">{tipici.mappa_home([regione_di(d) for d in rete], [p for _, p in segnati])}{nomi}</div>'
            '<div class="tx"><p>Assaggiamo i loro prodotti uno per uno e li presentiamo a ristoranti, hotel e aziende del food. Ordini direttamente a chi produce.</p>'
            '<p class="va"><span>Adesione gratuita</span><span>Già assaggiati da noi</span><span>Fattura diretta del produttore</span></p>'
            '<p class="lg"><span><i></i>Produttori della rete</span><span><i class="pt-h"></i>Prodotti tipici da scoprire</span></p></div></div></section>')


def briciole_schema(*passi):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(passi)]}


def pagina(percorso, titolo, desc, corpo, r='', menu=None, schemi=(), articolo=False, noindex=False, og=None):
    url = URL + percorso.replace('index.html', '')
    h = ['<!doctype html>', '<html lang="it">', '<head>', '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f'<title>{titolo}</title>', f'<meta name="description" content="{desc}">']
    h.append('<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">')
    h += [f'<meta property="og:type" content="{"article" if articolo else "website"}">', '<meta property="og:site_name" content="Filo Corto">',
          f'<meta property="og:title" content="{titolo}">', f'<meta property="og:description" content="{desc}">', f'<meta property="og:url" content="{url}">',
          *([f'<meta property="og:image" content="{og}">'] if og else
            [f'<meta property="og:image" content="{URL}og.png">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">']),
          '<meta property="og:locale" content="it_IT">', f'<meta name="twitter:card" content="{"summary" if og else "summary_large_image"}">',
          '<meta name="theme-color" content="#e8f0ea">', f'<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">', f'<link rel="apple-touch-icon" href="{r}icona.png">',
          f'<link rel="preload" href="{r}fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>',
          '<script>document.documentElement.className="js"</script>', f'<link rel="stylesheet" href="{r}style.css?v={CSS_V}">']
    for s in (ORG, *schemi):
        h.append('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>')
    voci = list(MENU)
    if STATO['rete']:
        voci.insert(2, ('produttori/', 'La rete'))
    h += ['</head>', '<body>', '<a class="salta" href="#contenuto">Vai al contenuto</a>',
          '<header class="testata t2"><div class="wrap">',
          f'<a class="marchio" href="{r or "./"}" aria-label="Filo Corto, pagina iniziale">{LOGO}<span><b>filo corto</b><small>Dal produttore alla cucina</small></span></a>',
          f'<div class="azioni"><a class="btn verde" href="{r}produttori.html#candidati">Candidati</a>'
          '<button class="apri" type="button" aria-expanded="false" aria-controls="menu">Menu<i></i></button></div>',
          '<nav class="menu" id="menu" aria-label="Menu principale">']
    for href, nome in voci:
        h.append(f'<a href="{r}{href}"' + (' aria-current="page"' if menu == href else '') + f'>{nome}</a>')
    rete = f'<a href="{r}produttori/">I produttori della rete</a>' if STATO['rete'] else ''
    cucine = f'<a href="{r}per-le-cucine/">Per le cucine</a>' if STATO['cucine'] else ''
    h += [f'<a class="btn verde" href="{r}produttori.html#candidati">Candidati</a>', '</nav>', '</div></header>', '<main id="contenuto">', corpo, '</main>',
          '<footer class="piede"><div class="wrap">', '<div class="col">',
          '<div><b class="w">filo corto</b><p>Dal produttore alla cucina.<br>Solo materie prime italiane.</p></div>',
          f'<div><h3>Produttori</h3><a href="{r}produttori.html">Entra nella rete</a>{rete}<a href="{r}check-up.html">Il check-up</a><a href="{r}filo-doro.html">Il filo d’oro</a><a href="{r}prova.html">Sei pronto? Fai la prova</a><a href="{r}guide/">Guide per vendere ai ristoranti</a><a href="{r}territori/">Territori</a></div>',
          f'<div><h3>Per chi compra</h3><a href="{r}cucine.html">Ristoranti, hotel e aziende</a>{cucine}<a href="{r}prodotti-tipici/">Prodotti tipici, regione per regione</a><a href="{r}come-funziona.html">Come funziona</a><a href="{r}riga-menu.html">La riga per il menu</a></div>',
          f'<div><h3>Filo Corto</h3><a href="{r}chi-siamo.html">Chi siamo</a><a href="{r}domande.html">Domande frequenti</a><a href="{r}filo-verde/">Filo Verde, cura le piante</a><a href="{r}enti.html">Per consorzi e territori</a><a href="mailto:info@ilfilocorto.it">info@ilfilocorto.it</a><a href="{r}privacy.html">Informativa privacy</a><a href="{r}crediti.html">Crediti delle immagini</a></div>', '</div>',
          f'<div class="fine"><span>Un progetto <a href="https://sicurofood.com" rel="noopener">SicuroFood</a></span><span>© {datetime.date.today().year} Filo Corto</span></div>',
          '</div></footer>', SCRIPT.replace('RADICE_SITO', json.dumps(r)) + '</body>', '</html>', '']
    return '\n'.join(h)


def articolo(d, nome_sezione, url_sezione, nota, coda, occhiello='', menu=None, luogo=None):
    """Pagina di lettura (guida, territorio, prodotto per le cucine): stessa forma per tutte."""
    percorso = url_sezione + d['slug'] + '.html'
    url = URL + percorso
    art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['h1'], 'description': d['desc'], 'inLanguage': 'it', 'datePublished': d['data'], 'dateModified': d.get('aggiornata') or d['data'],
           'mainEntityOfPage': url, 'image': URL + 'og.png', 'author': AUTORE, 'publisher': EDITORE}
    if luogo:
        art['about'] = {'@type': 'Place', 'name': luogo, 'containedInPlace': {'@type': 'Country', 'name': 'Italia'}}
    schemi = [art, briciole_schema(('Filo Corto', URL), (nome_sezione, URL + url_sezione), (d['h1'], url))]
    banda = foto_banda('../', d['foto'], d.get('foto_alt', '')) if d.get('foto') else ''
    corpo = ('<div class="wrap"><div class="capo"><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">' + nome_sezione + '</a></p>'
             + (f'<p class="occhiello">{occhiello}</p>' if occhiello else '')
             + f'<h1>{d["h1"]}</h1><p class="grande">{d["intro"]}</p>'
             f'<p class="piccolo">A cura di Valerio Semeraro, Food Specialist e consulente HACCP · Aggiornata a {mese(d.get("aggiornata") or d["data"])}<br>'
             'Scritta con l\'aiuto dell\'intelligenza artificiale, su fonti ufficiali.</p></div></div>'
             + (banda + '<section class="sez bianca">' if banda else '<div class="filo"></div><section class="sez bianca" style="border-top:0">')
             + f'<div class="wrap"><article class="prosa">{tipici.collega(d["corpo"])}<div class="nota"><p><strong>Nota.</strong> {nota}</p></div></article></div></section>' + coda)
    (RADICE / 'site' / url_sezione).mkdir(parents=True, exist_ok=True)
    (RADICE / 'site' / percorso).write_text(pagina(percorso, d['titolo'], d['desc'], corpo, r='../', menu=menu, schemi=schemi, articolo=True), encoding='utf-8')


def indice(url_sezione, nome, titolo, desc, h1, intro, voci, coda, menu=None, banda='', dopo='', griglia=''):
    corpo = (f'<div class="wrap"><div class="capo"><p class="briciole"><a href="../">Filo Corto</a> / {nome}</p><h1>{h1}</h1><p class="grande">{intro}</p></div></div>' + banda
             + f'<section class="sez bianca"><div class="wrap">' + (griglia or f'<div class="elenco-guide">{voci}</div>') + f'{dopo}</div></section>' + coda)
    (RADICE / 'site' / url_sezione).mkdir(parents=True, exist_ok=True)
    (RADICE / 'site' / url_sezione / 'index.html').write_text(pagina(url_sezione + 'index.html', titolo, desc, corpo, r='../', menu=menu), encoding='utf-8')


def altre(titolo_occhiello, titolo, voci):
    return f'<section class="sez"><div class="wrap"><div class="testa"><p class="occhiello">{titolo_occhiello}</p><h2>{titolo}</h2></div><div class="elenco-guide">{voci}</div></div></section>' if voci else ''


# ---------- Guide per i produttori ----------
# Intestazione di src/guide/<slug>.html: titolo, h1, desc, breve, intro, data (AAAA-MM-GG); facoltativi: foto, foto_alt,
# nota (a chi chiedere, se non è la ASL), aggiornata (AAAA-MM-GG: data dell'ultima revisione, per «Aggiornata a», dateModified e sitemap).
# vicine (tre slug separati da virgola: le «Altre guide» in fondo), evidenza (un numero: in home passa davanti alle altre uscite dello stesso giorno).

# «Altre guide» in fondo a ogni guida: quelle che servono subito dopo, scelte per argomento. Così ogni guida riceve collegamenti e Google la trova importante.
# Le guide nuove che non sono in elenco mostrano le tre più recenti; si possono scegliere scrivendo «vicine: slug, slug, slug» nell'intestazione.
VICINE = {
    'quaderno-di-campagna-digitale': 'patentino-fitosanitario, partita-iva-agricola, documenti-per-vendere-ai-ristoranti',
    'patentino-fitosanitario': 'quaderno-di-campagna-digitale, partita-iva-agricola, quante-olive-per-un-litro-di-olio',
    'partita-iva-agricola': 'vendere-prodotti-agricoli-senza-partita-iva, quaderno-di-campagna-digitale, listino-per-ristoranti',
    'vendere-prodotti-agricoli-senza-partita-iva': 'partita-iva-agricola, vendere-uova, quaderno-di-campagna-digitale',
    'vendere-uova': 'vendere-prodotti-agricoli-senza-partita-iva, partita-iva-agricola, etichetta-prodotti-alimentari-piccoli-produttori',
    'quante-olive-per-un-litro-di-olio': 'vendere-olio-ai-ristoranti, quaderno-di-campagna-digitale, partita-iva-agricola',
    'vendere-olio-ai-ristoranti': 'quante-olive-per-un-litro-di-olio, listino-per-ristoranti, etichetta-prodotti-alimentari-piccoli-produttori',
    'documenti-per-vendere-ai-ristoranti': 'haccp-piccoli-produttori, etichetta-prodotti-alimentari-piccoli-produttori, quaderno-di-campagna-digitale',
    'haccp-piccoli-produttori': 'lotto-e-rintracciabilita, documenti-per-vendere-ai-ristoranti, etichetta-prodotti-alimentari-piccoli-produttori',
    'etichetta-prodotti-alimentari-piccoli-produttori': 'lotto-e-rintracciabilita, documenti-per-vendere-ai-ristoranti, haccp-piccoli-produttori',
    'listino-per-ristoranti': 'cosa-chiede-uno-chef, vendere-ai-ristoranti, partita-iva-agricola',
    'cosa-chiede-uno-chef': 'vendere-ai-ristoranti, listino-per-ristoranti, documenti-per-vendere-ai-ristoranti',
    'vendere-ai-ristoranti': 'cosa-chiede-uno-chef, documenti-per-vendere-ai-ristoranti, partita-iva-agricola',
    'vendere-prodotti-tipici-hotel-b2b': 'vendere-ai-ristoranti, cerchiamo-produttori-di-miele, partita-iva-agricola',
    'vendere-formaggi-ai-ristoranti': 'cerchiamo-produttori-di-formaggi-stagionati, haccp-piccoli-produttori, etichetta-prodotti-alimentari-piccoli-produttori',
    'cerchiamo-produttori-di-formaggi-stagionati': 'vendere-formaggi-ai-ristoranti, haccp-piccoli-produttori, cerchiamo-produttori-di-miele',
    'vendere-miele-a-ristoranti-e-hotel': 'cerchiamo-produttori-di-miele, vendere-prodotti-agricoli-senza-partita-iva, etichetta-prodotti-alimentari-piccoli-produttori',
    'cerchiamo-produttori-di-miele': 'vendere-miele-a-ristoranti-e-hotel, partita-iva-agricola, vendere-prodotti-tipici-hotel-b2b',
    'filiera-corta-km-0': 'vendere-ai-ristoranti, presidi-slow-food-ristorazione, cerchiamo-produttori-di-miele',
    'presidi-slow-food-ristorazione': 'filiera-corta-km-0, vendere-prodotti-tipici-hotel-b2b, cosa-chiede-uno-chef',
}


def guide(nuove):
    tutte = [(g['slug'], g['h1'], g['breve']) for g in nuove] + STORICHE
    for g in nuove:
        scelte = [t for s in (g.get('vicine') or VICINE.get(g['slug'], '')).split(',') for t in tutte if t[0] == s.strip()]
        scelte += [t for t in tutte if t[0] != g['slug'] and t not in scelte]
        vicine = ''.join(voce(s + '.html', t, b) for s, t, b in scelte[:3])
        articolo(g, 'Guide', 'guide/', g.get('nota') or 'Questa guida è informativa e riassume le regole generali. Per i casi particolari fa fede la norma, e l\'ufficio a cui chiedere è la ASL del tuo territorio.',
                 altre('Continua a leggere', 'Altre guide', vicine) + cta('../'), menu='guide/')
    dopo = '<div class="etichette"><a href="../territori/">Territori →</a><a href="../prova.html">Sei pronto? Fai la prova →</a>' + ('<a href="../per-le-cucine/">Per chi cucina →</a>' if STATO['cucine'] else '') + '</div>'
    indice('guide/', 'Guide', 'Guide per produttori: vendere a ristoranti e hotel | Filo Corto',
           'Guide pratiche per piccoli produttori che vogliono vendere alla ristorazione: come proporsi, documenti, listino, cosa chiede uno chef.',
           'Vendere alla ristorazione, <em>senza giri di parole.</em>', 'Guide gratuite per i piccoli produttori, scritte da chi sta in cucina. Cosa serve, in che ordine.',
           ''.join(voce(s + '.html', t, b) for s, t, b in tutte), cta('../'), menu='guide/', banda=foto_banda('../', 'legumi', 'Legumi secchi al mercato'), dopo=dopo)


# ---------- Pagine di territorio ----------
# Intestazione di src/territori/<slug>.html: titolo, h1, desc, breve, intro, zona (es. Provincia di Viterbo), data; facoltativi: foto, foto_alt.

REGIONE_DI = {'produttori-cilento-vallo-di-diano': 'campania', 'produttori-vesuvio': 'campania', 'produttori-garfagnana': 'toscana', 'produttori-tuscia': 'lazio'}   # una riga per ogni territorio nuovo


def territori(elenco):
    if not elenco:
        return
    utili = altre('Prima di proporti', 'Le guide utili',
                  voce('../guide/vendere-ai-ristoranti.html', 'Come vendere ai ristoranti', 'I passi concreti, dal prodotto al pagamento.')
                  + voce('../guide/documenti-per-vendere-ai-ristoranti.html', 'Documenti e requisiti', 'Cosa serve per vendere a ristoranti e hotel.')
                  + voce('../guide/listino-per-ristoranti.html', 'Il listino per ristoranti', 'Cosa scriverci e in quale forma.'))
    for d in elenco:
        vicini = ''.join(voce(t['slug'] + '.html', t['h1'], t['breve']) for t in elenco if t['slug'] != d['slug'])
        articolo(d, 'Territori', 'territori/', 'DOP, IGP e DOC si possono scrivere su etichetta, listino e menu solo per il prodotto certificato secondo il disciplinare. In caso di dubbio fa fede il consorzio di tutela o l\'organismo di controllo.',
                 utili.replace('<div class="elenco-guide">', '<div class="elenco-guide">' + (voce(f'../prodotti-tipici/{REGIONE_DI[d["slug"]]}.html', 'I prodotti tipici della regione', 'L\'elenco completo, con DOP e IGP.') if d['slug'] in REGIONE_DI else ''), 1) + altre('Altri territori', 'Le altre zone d’Italia', vicini) + cta('../'), occhiello=d.get('zona', ''), luogo=d.get('zona', ''))
    indice('territori/', 'Territori', 'Produttori italiani per territorio | Filo Corto',
           'Le zone d’Italia dei produttori della rete: cosa si produce in ogni territorio e come proporsi a ristoranti, bar e hotel.',
           'I territori <em>d’Italia.</em>', 'Cosa si produce zona per zona, e cosa cerca la ristorazione. Per i piccoli produttori che vogliono arrivare nelle cucine.',
           ''.join(voce(d['slug'] + '.html', d['h1'], d['breve']) for d in elenco), cta('../'), banda=foto_banda('../', 'civita', 'Civita di Bagnoregio, in provincia di Viterbo'))


# ---------- Prodotti del Lazio, per chi cucina ----------
# Intestazione di src/cucine/<slug>.html: titolo, h1, desc, breve, intro, data; facoltativi: foto, foto_alt.
# Nessun nome di azienda e nessun prezzo: cosa esiste, come riconoscerlo, cosa chiedere a chi lo vende.

def per_le_cucine(elenco):
    if not elenco:
        return
    for d in elenco:
        vicini = ''.join(voce(t['slug'] + '.html', t['h1'], t['breve']) for t in elenco if t['slug'] != d['slug'])
        articolo(d, 'Per le cucine', 'per-le-cucine/', 'DOP, IGP e biologico si scrivono nel menu solo per il prodotto certificato. Le informazioni di questa pagina sono generali: per ogni prodotto fanno fede il disciplinare e l\'etichetta.',
                 altre('Sul menu', 'Racconta chi c\'è dietro il piatto', voce('../riga-menu.html', 'La riga per il menu', 'Nome e luogo del produttore, pronti da copiare.'))
                 + altre('Altri prodotti', 'Per la tua cucina', voce('../prodotti-tipici/', 'L\'Italia da assaggiare', 'Tutti i prodotti tipici, regione per regione.') + vicini) + cta_cucine('../'), menu='cucine.html')
    indice('per-le-cucine/', 'Per le cucine', 'Prodotti italiani per ristoranti: cosa chiedere | Filo Corto',
           'I prodotti italiani visti da chi cucina: denominazioni, stagioni, formati, cosa chiedere a chi li vende. Per ristoranti, bar e hotel.',
           'L\'Italia, <em>prodotto per prodotto.</em>', 'Cosa c\'è, quando c\'è, come riconoscerlo e cosa chiedere a chi lo vende. Scritto per chi cucina.',
           ''.join(voce(d['slug'] + '.html', d['h1'], d['breve']) for d in elenco), cta_cucine('../'), menu='cucine.html')


# ---------- Pagine dei produttori della rete ----------
# Intestazione di src/produttori/<slug>.html (vedi esempi/produttore-modello.html):
# nome, categoria (es. Olio extravergine), zona (es. Sabina, provincia di Rieti), comune,
# prodotti (separati da ;), stagione, consegne, certificazioni (solo con certificato, altrimenti vuoto),
# foto (file in site/produttori/foto/, separati da ; ognuno può avere «| testo alternativo»: la prima è la copertina, accanto al titolo
# e nella scheda in home; le altre vanno sotto il testo, mai tagliate), breve, desc, consenso (data del consenso scritto);
# facoltativo: titolo (il titolo per Google; senza, «<nome> – <categoria> per ristoranti | Filo Corto»).
# assaggi (dal 15/12/2026: il produttore entra, il prodotto si sceglie con l'assaggio): solo i prodotti che hanno CONVINTO, separati da «;;».
#   Ognuno: Prodotto | AAAA-MM-GG (o solo AAAA, o «senza data»: esce solo «Assaggiato») | voti medi aspetto, profumo, gusto, fatto bene, in cucina (es. 4 4,5 4 4 5) | quanti assaggiatori (solo per noi: dal 15/12 non esce sulla pagina) | due righe d'uso in cucina
#   I voti si possono lasciare vuoti. Mai nomi di assaggiatori, mai la scheda scansionata. Senza assaggi la pagina dice «Prodotti in assaggio».

VOCI_ASSAGGIO = ('Aspetto', 'Profumo', 'Gusto', 'Fatto bene', 'In cucina')


def assaggi_di(d):
    fuori = []
    for pezzo in [x.strip() for x in d.get('assaggi', '').split(';;') if x.strip()]:
        c = [x.strip() for x in pezzo.split('|')] + [''] * 5
        if not re.match(r'(\d{4}(-\d{2}-\d{2})?|senza data)$', c[1]):
            raise SystemExit(f'Assaggio senza data per {d["slug"]}: «{c[0]}»')
        voti = [float(v.replace(',', '.')) for v in c[2].split()] if c[2] else []
        if voti and (len(voti) != 5 or not all(1 <= v <= 5 for v in voti)):
            raise SystemExit(f'Voti dell\'assaggio da 1 a 5, cinque numeri, per {d["slug"]}: «{c[0]}»')
        fuori.append({'prodotto': c[0], 'data': c[1], 'voti': voti, 'quanti': c[3], 'uso': c[4]})
    return fuori


def riquadro_assaggi(d):
    elenco = assaggi_di(d)
    if not elenco:
        return ('<section class="assaggi"><h2>Il nostro assaggio</h2><p class="piccolo">Prodotti in assaggio: qui compaiono, uno per uno, '
                'i prodotti che ci hanno convinto, con la data e il giudizio di chi li ha assaggiati.</p></section>')
    carte = ''
    for a in elenco:
        quando = (f"il {a['data'][8:10].lstrip('0')} {MESI[int(a['data'][5:7]) - 1]} {a['data'][:4]}" if re.match(r'\d{4}-\d{2}-\d{2}$', a['data']) else f"nel {a['data']}" if re.match(r'\d{4}$', a['data']) else '')
        chi = ''   # dal 15/12 (Val): niente numero di assaggiatori sulla pagina, sempre un gruppo di professionisti del settore
        voti = ''.join(f'<li><span>{v}</span><b>{str(round(x, 1)).replace(".", ",").replace(",0", "")}</b><i style="--v:{x / 5:.2f}"></i></li>'
                       for v, x in zip(VOCI_ASSAGGIO, a['voti']))
        carte += (f'<div class="assaggio"><p class="occhiello">{('Assaggiato ' + quando) if quando else 'Assaggiato'}{chi}</p><h3>{a["prodotto"]}</h3>'
                  + (f'<ul class="voti">{voti}</ul>' if voti else '') + (f'<p>{a["uso"]}</p>' if a['uso'] else '') + '</div>')
    return ('<section class="assaggi"><h2>Il nostro assaggio</h2><p class="piccolo">Su questa pagina vanno solo i prodotti che ci hanno convinto. '
            'Voti medi da 1 a 5, dati da un gruppo di professionisti del settore.</p>' + carte + '</section>')

def consigli_chef(d):
    """chef (facoltativo): «Prodotto | numero | a cosa si riferisce | consiglio», separati da «;;». Dosi e cotture: con fonte, e le approva Val. Niente prezzi."""
    voci = [[y.strip() for y in x.split('|', 3)] for x in d.get('chef', '').split(';;') if x.strip()]
    if not voci:
        return ''
    def cifra(n):
        valore, _, unita = n.rpartition(' ')
        return f'{valore.replace("-", "–")}<small>{unita}</small>'
    carte = ''.join(f'<li><h3>{nome}</h3><p class="cifra-c">{cifra(n)}</p><p class="per-c">{per}</p><p class="come-c">{come}</p></li>' for nome, n, per, come in voci)
    return ('<section class="sez chef-p"><div class="wrap"><div class="testa"><p class="occhiello">In cucina</p><h2>I consigli dello chef</h2></div>'
            f'<ul class="dosi n{len(voci)}">{carte}</ul></div></section>')


def produttori(elenco):
    if not elenco:
        return
    cartella = RADICE / 'site/produttori'
    (cartella / 'qr').mkdir(parents=True, exist_ok=True)
    for d in elenco:
        url = URL + 'produttori/' + d['slug'] + '.html'
        lista = [x.strip() for x in d.get('prodotti', '').split(';') if x.strip()]
        foto = foto_di(d)
        schemi = [{'@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': d['nome'], 'description': d['desc'], 'url': url,
                   'address': {'@type': 'PostalAddress', 'addressLocality': d.get('comune', ''), 'addressRegion': (d.get('zona', '').split(',')[-1].strip() if ',' in d.get('zona', '') else ''), 'addressCountry': 'IT'},
                   'areaServed': 'Italia', 'knowsAbout': lista,   # niente Product/Offer: senza prezzo Google li segna come «Snippet prodotto» non validi (19/12)
                   **({'image': [URL + 'produttori/foto/' + f for f, _ in foto]} if foto else {})},
                  briciole_schema(('Filo Corto', URL), ('I produttori della rete', URL + 'produttori/'), (d['nome'], url))]
        fatti = [('Zona', d.get('zona', '')), ('Prodotti', ', '.join(lista)), ('Stagione', d.get('stagione', '')), ('Consegne', d.get('consegne', '')), ('Certificazioni', d.get('certificazioni', ''))]
        scheda = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in fatti if v)
        copertina = f'<img class="copertina" src="foto/{foto[0][0]}" alt="{foto[0][1]}">' if foto else ''   # la prima foto sta accanto al titolo
        galleria = ('<div class="foto-p">' + ''.join(f'<img src="foto/{f}" alt="{a}" loading="lazy">' for f, a in foto[1:]) + '</div>') if len(foto) > 1 else ''
        (cartella / 'qr' / (d['slug'] + '.svg')).write_text(qr.svg(url), encoding='utf-8')   # il QR porta a questa pagina
        codice = (f'<div class="qr-p"><img src="qr/{d["slug"]}.svg" alt="Codice QR della pagina di {d["nome"]}" width="112" height="112">'
                  f'<p><b>Il QR di questa pagina</b>Per etichette, cassette e menu: chi inquadra arriva qui. <a href="qr/{d["slug"]}.svg" download>Scarica il QR</a></p></div>')
        testa = (f'<p class="briciole"><a href="../">Filo Corto</a> / <a href="./">I produttori della rete</a></p>'
                 f'<p class="occhiello">{d.get("categoria", "")} · {d.get("zona", "")}</p><h1>{d["nome"]}</h1><p class="grande">{d["breve"]}</p>')
        conta = f'<script>try{{navigator.sendBeacon("../conta.php?p={d["slug"]}")}}catch(e){{}}</script>'   # visite: senza cookie né dati personali
        corpo = (conta + '<div class="wrap">' + (f'<div class="capo con-foto"><div class="capo-t">{testa}</div>{copertina}</div>' if foto else f'<div class="capo">{testa}</div>') + '</div><div class="filo"></div>'
                 f'<section class="sez bianca" style="border-top:0"><div class="wrap due"><div><article class="prosa">{d["corpo"]}</article>{riquadro_assaggi(d)}{galleria}</div>'
                 f'<aside><dl class="scheda-p">{scheda}</dl>'
                 '<p class="piccolo">I prezzi per la ristorazione si chiedono con il modulo: rispondiamo per email con listino, ordine minimo e giorni di consegna.</p>'
                 f'<a class="btn verde" href="../cucine.html#richiesta">Chiedi un campione →</a>{codice}</aside></div>'
                 '<div class="wrap"><div class="nota"><p><strong>Nota.</strong> Le informazioni su questa pagina sono fornite dal produttore e pubblicate con il suo consenso. '
                 'Filo Corto non vende al posto del produttore: mette in contatto, e il produttore fattura direttamente alla cucina.</p></div></div></section>' + consigli_chef(d) + cta('../'))
        (cartella / (d['slug'] + '.html')).write_text(pagina('produttori/' + d['slug'] + '.html', d.get('titolo') or f'{d["nome"]} – {d.get("categoria", "")} per ristoranti | Filo Corto', d['desc'], corpo, r='../', schemi=schemi,
                                                               og=(URL + 'produttori/foto/' + foto[0][0]) if foto else None), encoding='utf-8')
    indice('produttori/', 'I produttori della rete', 'Produttori italiani per ristoranti: la rete | Filo Corto',
           'I produttori italiani che hanno aderito a Filo Corto: chi sono, cosa producono, dove si trovano. Per ristoranti, bar e hotel.',
           'I produttori <em>della rete.</em>', 'Produttori italiani che hanno aderito a Filo Corto. Ogni pagina è scritta con il produttore e pubblicata con il suo consenso.',
           '', cta('../'), menu='produttori/', griglia=f'<div class="carte-p n{min(len(elenco), 3)}">' + ''.join(carta_p(d) for d in elenco) + '</div>')


# ---------- «L'Italia da assaggiare»: la mappa dei prodotti tipici (dati e testi in strumenti/tipici.py) ----------

def prodotti_tipici(rete):
    base = tipici.CARTELLA
    cartella = RADICE / 'site' / base
    cartella.mkdir(parents=True, exist_ok=True)
    (cartella / 'index.html').write_text(pagina(base + 'index.html', 'Prodotti tipici italiani: la mappa per regione | Filo Corto',
        'Tutti i prodotti tipici italiani, regione per regione: l\'elenco completo 2026 con DOP, IGP e prodotti tradizionali, la ricerca e le schede.', tipici.pagina_mappa(), r='../', menu='prodotti-tipici/',
        schemi=[briciole_schema(('Filo Corto', URL), (tipici.NOME, URL + base))]), encoding='utf-8')
    (cartella / 'elenco.json').write_text(tipici.dati_ricerca(), encoding='utf-8')
    for regione, (slug, di, _) in tipici.REGIONI.items():
        percorso = base + slug + '.html'
        n, d = tipici.quanti(regione), len(tipici.ELENCO[regione]['dop'])
        (cartella / (slug + '.html')).write_text(pagina(percorso, titolo_corto(f'Prodotti tipici {di}: elenco completo {tipici.ANNO} | Filo Corto'),
            f'Tutti i prodotti tipici {di}: {n} prodotti tradizionali e {d} tra DOP e IGP, divisi per tipo. Formaggi, salumi, pane, dolci, verdure e altro.', tipici.pagina_regione(regione), r='../',
            schemi=[briciole_schema(('Filo Corto', URL), (tipici.NOME, URL + base), (regione, URL + percorso))]), encoding='utf-8')
    for p in tipici.PRODOTTI:
        percorso = base + p['slug'] + '.html'
        testo = pagina(percorso, titolo_corto(p['titolo'] + ' | Filo Corto'), p['desc'], tipici.pagina_prodotto(p, rete), r='../', articolo=True, og=re.sub(r'^\.\./', URL, p['foto'][0]) if p['foto'][0].startswith('../') else URL + base + p['foto'][0],
                       schemi=[briciole_schema(('Filo Corto', URL), (tipici.NOME, URL + base), (p['regione'], URL + base + tipici.REGIONI[p['regione']][0] + '.html'), (p['nome'], URL + percorso))])
        if p.get('pagina'):   # c'è già una pagina più completa: per Google vale quella
            testo = testo.replace(f'<link rel="canonical" href="{URL}{percorso}">', f'<link rel="canonical" href="{URL}{p["pagina"][0]}">')
        (cartella / (p['slug'] + '.html')).write_text(testo, encoding='utf-8')


# ---------- «Filo Verde» ----------

STRUMENTI = calcolatori.PAGINE | conti_pagine.PAGINE   # le pagine con un conto o un calendario, per chi coltiva e alleva


def date_verdi(nome):
    """Prima uscita e ultima revisione di una pagina di Filo Verde"""
    if nome[:-5] in conti_pagine.PAGINE:
        return conti_pagine.USCITA, conti_pagine.AGGIORNATA
    return ('2026-12-26' if nome == piante.PRO else piante.USCITA), piante.RIVISTE.get(nome, piante.AGGIORNATA)


def filo_verde():
    base = piante.CARTELLA
    cartella = RADICE / 'site' / base
    cartella.mkdir(parents=True, exist_ok=True)
    radice = [('Filo Corto', URL), (piante.NOME, URL + base)]

    def scrivi(nome, titolo, desc, corpo, passi, foto=None):
        # L'immagine per Google e per chi condivide: la foto vera del problema o della pianta. Le pagine che non ne hanno una
        # usano il cartello con il loro titolo, fatto da strumenti/condividi.cjs (da rilanciare se cambia un titolo).
        cartello = None if foto else nome[:-5] if (cartella / f'foto/condividi/{nome[:-5]}.jpg').exists() else 'index'
        img = f'{URL}{base}foto/' + (f'condividi/{cartello}.jpg' if cartello else f'{foto}.jpg')
        lavoro = nome == piante.PRO or nome[:-5] in STRUMENTI   # le pagine di «La mia azienda»; quelle da leggere (luna, scadenze) per Google restano articoli
        programma = lavoro and not STRUMENTI.get(nome[:-5], {}).get('art')
        scheda = {'@context': 'https://schema.org', 'url': URL + base + nome.replace('index.html', ''), 'description': desc, 'image': img, 'inLanguage': 'it', 'publisher': EDITORE}
        if nome == 'index.html' or programma:
            scheda |= {'@type': 'WebApplication', 'name': {'index.html': piante.NOME, piante.PRO: 'Filo Verde, La mia azienda'}.get(nome) or titolo, 'operatingSystem': 'Android, iOS, Windows, macOS',
                       'applicationCategory': 'BusinessApplication' if lavoro else 'LifestyleApplication', 'browserRequirements': 'Si apre nel browser, senza registrazione'}
            scheda |= {'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'}}
            if nome != 'index.html':
                scheda['isPartOf'] = {'@type': 'WebApplication', 'name': piante.NOME, 'url': URL + base}
        else:
            scheda |= {'@type': 'Article', 'headline': re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', corpo, re.S)[1]), 'datePublished': date_verdi(nome)[0], 'dateModified': date_verdi(nome)[1],
                       'mainEntityOfPage': URL + base + nome, 'author': {'@type': 'Organization', 'name': 'Filo Corto', 'url': URL}}
        testo = pagina(base + nome, titolo_corto(titolo + ' | Filo Corto'), desc, corpo, r='../', schemi=[scheda, briciole_schema(*radice, *passi)], articolo=nome != 'index.html' and not programma, og=img)
        testo = testo.replace('<meta property="og:type"', '<meta name="robots" content="max-image-preview:large">\n<meta property="og:type"', 1)
        if cartello:
            testo = testo.replace(f'<meta property="og:image" content="{img}">', f'<meta property="og:image" content="{img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', 1).replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">', 1)
        # Filo Verde è una sola app: stessa testata in «Piante» (queste pagine) e in «La mia azienda» (azienda/, montata a parte).
        # Il tasto in alto riporta alla ricerca, «Candidati» resta nel menu e in fondo.
        due = ''.join(f'<a href="{u}"{" aria-current=true" if qui else ""}>{n}</a>' for u, n, qui in (('./', 'Piante', not lavoro), ('azienda/', 'La mia azienda', lavoro)))
        due = '<div class="fv-due {}" role="navigation" aria-label="Le due parti di Filo Verde">' + due + '</div>'
        for prima, dopo in (
                ('<a class="btn verde" href="../produttori.html#candidati">Candidati</a>', '<a class="btn verde" href="./#sv-cerca" aria-label="Cerca una pianta"><span class="fv-l">Cerca una pianta</span><span class="fv-c">Cerca</span></a>'),
                ('<header class="testata t2">', '<header class="testata t2 fv">'),
                ('<a class="marchio" href="../" aria-label="Filo Corto, pagina iniziale">', '<a class="marchio" href="./" aria-label="Filo Verde, pagina iniziale">'),
                ('<b>filo corto</b><small>Dal produttore alla cucina</small></span></a>', '<b>filo verde</b><small>di Filo Corto</small></span></a>' + due.format('su')),
                ('</header>', '</header>' + due.format('giu')),
                # con la rete debole una foto può non arrivare: si riprova una volta invece di lasciare il riquadro rotto
                ('</head>', '<style>@view-transition{navigation:auto}</style>\n<script>addEventListener("error",function(e){var i=e.target;if(i.tagName==="IMG"&&!i.gia){i.gia=1;setTimeout(function(){i.src=i.src},1200)}},true)</script>\n</head>')):
            assert prima in testo, prima
            testo = testo.replace(prima, dopo, 1)
        if nome == 'index.html':   # si installa da qui; chi ha già la sua azienda ci torna dritto quando apre l'icona
            testo = testo.replace('</head>', '<link rel="manifest" href="app.json">\n<script>if(location.search==="?app")try{var a=JSON.parse(localStorage.getItem("filocorto-campo-1"));if(localStorage.getItem("fv-parte")==="azienda"||a&&!a.es&&(a.campi.length||(a.all||[]).length))location.replace("azienda/")}catch(e){}</script>\n</head>', 1).replace('../icona.png"', 'icona-192.png?v=2"', 1).replace('<body>', '<body>\n' + piante.apertura(), 1)
            testo = testo.replace('<link rel="manifest"', '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Filo Verde">\n<link rel="manifest"', 1)
        else:
            testo = piante.porta_su(testo)
            testo = testo.replace('</head>', '<link rel="manifest" href="app.json">\n</head>', 1)
        (cartella / nome).write_text(testo, encoding='utf-8')

    def corta(inizio, lunga, breve):   # Google taglia le descrizioni oltre i 160 caratteri circa
        return inizio + (lunga if len(inizio + lunga) <= 160 else breve)

    scrivi('index.html', 'Filo Verde: app gratis per piante, orto e campi', 'Scrivi la pianta e cosa le succede: ti diciamo perché e come curarla, quando potare e cosa piantare. App gratis, senza registrazione, anche per chi coltiva.', piante.pagina_ricerca(), [])
    for k, p in piante.PIANTE.items():
        qui = (p['nome'], URL + base + k + '.html')
        scrivi(k + '.html', f'{p["nome"]}: malattie, cura e calendario', corta(f'{p["nome"]}: ' + ', '.join(s['breve'].lower() for s in p['sintomi']) + '. ', 'Cosa può essere, cosa fare e il calendario dei lavori mese per mese.', 'Cosa fare e il calendario dei lavori.'), piante.pagina_pianta(k), [qui], k)
        for s in p['sintomi']:
            f = piante.file_sintomo(k, s)
            quali = ', '.join(('oppure ' + c if c.startswith('è ') else c.replace('può essere', 'forse', 1)) for c in dict.fromkeys(c[1][:1].lower() + c[1][1:] for c in s['cause']))
            scrivi(f, s['titolo'] + ': cause e rimedi', corta(f'{s["titolo"]}: {quali}. ', 'Come capire quale causa è la tua e cosa fare, in parole semplici.', 'Come capire quale causa è la tua e cosa fare.'), piante.pagina_sintomo(k, s), [qui, (s['titolo'], URL + base + f)], f[:-5] if f[:-5] in piante.FOTO else k)
        if k in piante.POTATURA:
            d, f = piante.POTATURA[k], piante.file_potatura(k)
            scrivi(f, d['h1'] + ' e come si fa', d['desc'], piante.pagina_potatura(k), [qui, (d['h1'], URL + base + f)], k)
    anno = ('Cosa piantare', URL + base + 'cosa-piantare.html')
    scrivi('cosa-piantare.html', 'Cosa piantare e seminare nell’orto, mese per mese', 'Il calendario delle semine per 25 ortaggi: cosa seminare in terra, cosa tenere al riparo e cosa trapiantare, da gennaio a dicembre.', semine.pagina_anno(), [anno])
    for m, a in enumerate(semine.A):
        in_terra = ', '.join(x.lower() for x in (semine.quali(m, 1) or semine.quali(m, 0))[:5])
        scrivi(semine.file_mese(m), f'Cosa piantare e seminare {a} nell’orto', corta(f'Cosa piantare {a}: {in_terra} e altro. ', 'In terra, al riparo o da trapiantare, con le distanze e i consigli per ogni ortaggio.', 'In terra, al riparo o da trapiantare, con le distanze.'),
               semine.pagina_mese(m), [anno, (f'Cosa piantare {a}', URL + base + semine.file_mese(m))])
    scrivi('quando-potare.html', 'Quando potare: calendario pianta per pianta', 'Quando potare rose, ortensie, limone, olivo, melograno, fico, vite, rosmarino e lavanda. La tabella dei mesi e, per ogni pianta, dove tagliare.', domande_verdi.pagina_potare(), [('Quando potare', URL + base + 'quando-potare.html')])
    scrivi('foglie-gialle.html', 'Foglie gialle: perché succede e cosa fare', 'Troppa acqua, poco ferro, poco nutrimento o un insetto: come capire perché le foglie diventano gialle, su limone, basilico, vite, orchidea e altre piante.', domande_verdi.pagina_gialle(), [('Foglie gialle', URL + base + 'foglie-gialle.html')], 'limone-foglie-gialle')
    for f, g in domande_verdi.GUIDE.items():
        prima = [('Quando potare', URL + base + 'quando-potare.html')] if g['gruppo'] == 'potature' else []
        scrivi(f + '.html', g['title'], g['desc'], domande_verdi.pagina(f), [*prima, (g['h1'], URL + base + f + '.html')])
    for m in (calcolatori, conti_pagine):
        for f, g in m.PAGINE.items():
            tutti = [(STRUMENTI[conti_pagine.TUTTI]['nome'], URL + base + conti_pagine.TUTTI + '.html')] if f != conti_pagine.TUTTI else []
            scrivi(f + '.html', g['title'], g['desc'], m.pagina(f), [*tutti, (g['h1'], URL + base + f + '.html')])
    (cartella / 'calendari').mkdir(exist_ok=True)
    for f, testo in conti_pagine.file_da_scaricare().items():
        (cartella / 'calendari' / f).write_bytes(testo.encode())
    scrivi(piante.PRO, 'App agricoltura gratis: registro, meteo e misura campi', 'App gratis per agricoltori e allevatori: registro dei trattamenti, misura del terreno, meteo, conti, animali, lotti, etichette e scadenze. Senza registrazione.', azienda_pagina.pagina(), [('L’app per la tua azienda agricola', URL + base + piante.PRO)])
    # il vecchio indirizzo della presentazione: sul server non si possono fare rinvii, quindi una pagina che porta a quella nuova
    (cartella / 'filo-verde-pro.html').write_text(f'<!DOCTYPE html>\n<html lang="it"><head><meta charset="utf-8"><title>Filo Verde per chi produce</title><link rel="canonical" href="{URL}{base}{piante.PRO}"><meta http-equiv="refresh" content="0; url={piante.PRO}"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body><p><a href="{piante.PRO}">L’app gratis per la tua azienda agricola</a></p></body></html>\n', encoding='utf-8')
    (cartella / 'app.json').write_text(piante.app_json(), encoding='utf-8')
    return [''] + sorted({f.split('#')[0] for f, *_ in piante.tutte()} | {k + '.html' for k in piante.PIANTE} | {'cosa-piantare.html', piante.PRO} | {f + '.html' for f in STRUMENTI} | set(domande_verdi.file_tutti()) | {semine.file_mese(m) for m in range(12)})


# ---------- Controlli prima di pubblicare ----------

def controlla():
    sito = RADICE / 'site'
    esistono = {str(p.relative_to(sito)).replace('\\', '/') for p in sito.rglob('*') if p.is_file()} | SOLO_SERVER
    errori = []
    for f in sorted(sito.rglob('*.html')):
        testo = f.read_text(encoding='utf-8')
        qui = str(f.relative_to(sito)).replace('\\', '/')
        if re.search(r'\bverificat[oaie]\b', testo, re.I):
            errori.append(f'{qui}: contiene la parola «verificato» (vietata)')
        if re.search(r'(?<![\d/.-])(?:\+39[ .]?)?3\d{2}[ .]?\d{3}[ .]?\d{3,4}(?![\d/.-])', re.sub(r'<script.*?</script>|<svg.*?</svg>', '', testo, flags=re.S)):
            errori.append(f'{qui}: sembra contenere un numero di telefono (vietato)')
        for m in re.finditer(r'(?:href|src|action)="([^"]+)"', re.sub(r'<script.*?</script>', '', testo, flags=re.S)):
            u = m.group(1)
            if re.match(r'(https?:|mailto:|tel:|data:|#|javascript:)', u):
                continue
            u = u.split('#')[0].split('?')[0]
            if not u:
                continue
            parti = []
            for p in (u if u.startswith('/') else str(pathlib.PurePosixPath(qui).parent / u)).split('/'):
                if p == '..':
                    if parti:
                        parti.pop()
                elif p not in ('', '.'):
                    parti.append(p)
            dest = '/'.join(parti)
            if u.endswith('/') or u in ('.', '..') or dest == '':
                dest = (dest + '/' if dest else '') + 'index.html'
            if dest not in esistono:
                errori.append(f'{qui}: collegamento rotto verso «{m.group(1)}»')
    return errori


def costruisci():
    runpy.run_path(str(RADICE / 'strumenti/pagine.py'))   # riscrive src/pagine/ dalle pagine principali
    nuove = carica('guide', lambda g: (g.get('data', ''), g['slug']))[::-1]   # stessa data: ordine fisso
    zone = carica('territori', lambda d: d['h1'])
    piatti = carica('cucine', lambda d: d['h1'])
    rete = carica('produttori', lambda d: d['nome'].lower())
    for d in rete:
        if not re.match(r'\d{4}-\d{2}-\d{2}$', d.get('consenso', '')):
            raise SystemExit(f'Manca la data del consenso scritto per {d["slug"]}: la pagina non si pubblica.')
        assaggi_di(d)   # si ferma se un assaggio è scritto male
    STATO['rete'], STATO['cucine'] = bool(rete), bool(piatti)

    guide(nuove)
    territori(zone)
    per_le_cucine(piatti)
    produttori(rete)
    prodotti_tipici(rete)
    schede_piante = filo_verde()

    # In home: le ultime uscite (si aggiornano da sole) e, quando ci sono, i produttori della rete.
    uscite = sorted([('guide/', g) for g in nuove] + [('territori/', d) for d in zone] + [('per-le-cucine/', d) for d in piatti], key=lambda t: (t[1].get('data', ''), t[1].get('evidenza', '')), reverse=True)   # «evidenza: 2» nell'intestazione: prima delle altre uscite lo stesso giorno
    uscite = [u for u in uscite if u[1]['slug'] != 'vendere-ai-ristoranti'][:3]
    ultime = (voce('guide/vendere-ai-ristoranti.html', 'Come vendere ai ristoranti', 'La guida da cui partire.')
              + ''.join(voce(base + d['slug'] + '.html', d['h1'], d['breve']) for base, d in uscite))
    in_rete = ''
    if rete:
        ultimi = sorted(rete, key=lambda d: d['consenso'], reverse=True)[:4]   # gli ultimi entrati per primi
        in_rete = ('<div class="wrap titolo-r"><h2>I primi produttori della rete</h2><a href="produttori/">Vedi tutti →</a></div>'
                   + ''.join(fascia_p(d, i) for i, d in enumerate(ultimi)))
    for p in (RADICE / 'src/pagine').glob('*.html'):
        d = leggi(p)
        schemi = [json.loads(d['schema'])] if d.get('schema') else []
        corpo = d['corpo'].replace('<!--ULTIME-->', ultime).replace('<!--COPERTINA-->', copertina_home(rete)).replace('<!--RETE-->', in_rete).replace('<!--TIPICI-->', tipici.in_home()).replace('<!--CUCINE-->', '<a href="per-le-cucine/">L\'Italia, prodotto per prodotto →</a>' if piatti else '')
        (RADICE / 'site' / (d['slug'] + '.html')).write_text(pagina(d['slug'] + '.html', d['titolo'], d['desc'], corpo, r=d.get('radice', ''), menu=d.get('menu') or None, noindex=d.get('noindex') == 'si', schemi=schemi), encoding='utf-8')

    righe = [f'<url><loc>{URL}{u}</loc></url>' for u in PAGINE_FISSE] + [f'<url><loc>{URL}guide/{s}.html</loc></url>' for s, _, _ in STORICHE] + [f'<url><loc>{URL}guide/{g["slug"]}.html</loc><lastmod>{g.get("aggiornata") or g["data"]}</lastmod></url>' for g in nuove]
    if zone:
        righe += [f'<url><loc>{URL}territori/</loc></url>'] + [f'<url><loc>{URL}territori/{d["slug"]}.html</loc><lastmod>{d["data"]}</lastmod></url>' for d in zone]
    if piatti:
        righe += [f'<url><loc>{URL}per-le-cucine/</loc></url>'] + [f'<url><loc>{URL}per-le-cucine/{d["slug"]}.html</loc><lastmod>{d["data"]}</lastmod></url>' for d in piatti]
    if rete:
        righe += [f'<url><loc>{URL}produttori/</loc></url>'] + [f'<url><loc>{URL}produttori/{d["slug"]}.html</loc></url>' for d in rete]
    righe += [f'<url><loc>{URL}{tipici.CARTELLA}</loc></url>'] + [f'<url><loc>{URL}{tipici.CARTELLA}{s}.html</loc></url>' for s, _, _ in tipici.REGIONI.values()] + [f'<url><loc>{URL}{tipici.CARTELLA}{p["slug"]}.html</loc></url>' for p in tipici.PRODOTTI if not p.get('pagina')]
    for f in schede_piante:   # Filo Verde: con le foto grandi della pagina, che Google Immagini mostra a chi cerca un sintomo
        testo = (RADICE / 'site' / piante.CARTELLA / (f or 'index.html')).read_text(encoding='utf-8')
        foto = dict.fromkeys(re.findall(r'<img [^>]*src="(foto/[\w-]+\.jpg)"', testo.split('<main id="contenuto">')[1].split('</main>')[0])) if f and f != piante.PRO else {}
        foto = [x for x in foto if x[5:-4] in f or x[5:-4] == f.split('-')[0].removesuffix('.html')]
        righe.append(f'<url><loc>{URL}{piante.CARTELLA}{f}</loc><lastmod>{date_verdi(f or "index.html")[1]}</lastmod>' + ''.join(f'<image:image><image:loc>{URL}{piante.CARTELLA}{x}</image:loc></image:image>' for x in foto) + '</url>')
    (RADICE / 'site/sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(righe) + '\n</urlset>\n', encoding='utf-8')

    # Data dell'ultima costruzione: il controllo di salute la confronta con https://ilfilocorto.it/versione.txt
    # per sapere se la copia automatica (minuto :17) ha portato online l'ultima versione.
    # Filo Verde senza rete: la copia di scorta deve chiedere lo stesso foglio di stile delle pagine
    sw = RADICE / 'site/filo-verde/sw.js'
    sw.write_text(re.sub(r'style\.css\?v=\d+', f'style.css?v={CSS_V}', sw.read_text(encoding='utf-8')), encoding='utf-8')
    adesso = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    (RADICE / 'site/versione.txt').write_text(f'costruito {adesso}\n', encoding='utf-8')

    # protezione delle pagine dell'app: sempre per ultima, perché tiene l'impronta degli script
    sicurezza.proteggi_cartella(RADICE / 'site' / piante.CARTELLA)
    sicurezza.proteggi_cartella(RADICE / 'site/filo-verde-pro')

    errori = controlla()
    print(f'Costruite {len(nuove)} guide nuove ({len(nuove) + len(STORICHE)} in indice), {len(zone)} territori, {len(piatti)} pagine per le cucine, {len(rete)} produttori ({datetime.date.today().isoformat()}).')
    if errori:
        print('\nERRORI: non pubblicare finché non sono corretti.\n- ' + '\n- '.join(errori))
        raise SystemExit(1)
    print('Controlli: collegamenti a posto, nessuna parola vietata.')


if __name__ == '__main__':
    costruisci()
