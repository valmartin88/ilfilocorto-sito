"""«L'Italia da assaggiare»: la mappa dei prodotti tipici e una scheda per ogni prodotto, in site/prodotti-tipici/ (la chiama build.py).

Per aggiungere un prodotto basta una voce in PRODOTTI. Regole:
- i fatti solo da fonti ufficiali (disciplinare, consorzio, Slow Food, Regione), in «fonti»; gli usi in cucina li approva Val prima di uscire;
- «chi»: lo slug di un produttore GIÀ in vetrina che fa quel prodotto; senza, la scheda chiude con «Lo produci tu? Candidati»;
- «pagina»: se il sito ha già una pagina più lunga sullo stesso prodotto, la scheda rimanda lì (e per Google vale quella).
Confini delle regioni in strumenti/regioni.json: dati ISTAT (CC BY 4.0) elaborati da openpolis, semplificati.
"""
import json, pathlib

QUI = pathlib.Path(__file__).resolve().parent
CARTELLA = 'prodotti-tipici/'
NOME = 'L\'Italia da assaggiare'
MESI = ['gen', 'feb', 'mar', 'apr', 'mag', 'giu', 'lug', 'ago', 'set', 'ott', 'nov', 'dic']

# xy: il punto sulla mappa (600 x 788) · mesi: quelli in evidenza nella striscia dell'anno · quando: cosa vuol dire
PRODOTTI = [
    {'slug': 'monte-veronese', 'nome': 'Monte Veronese', 'regione': 'Veneto', 'luogo': 'Lessinia e Monte Baldo, Verona', 'xy': (225, 103),
     'titolo': 'Monte Veronese DOP: cos\'è e come si usa', 'breve': 'Il formaggio di montagna di Verona, fresco o stagionato.',
     'desc': 'Monte Veronese DOP: cos\'è, che differenza c\'è tra latte intero e d\'allevo, quando si trova quello di malga e come usarlo in cucina.',
     'foto': ('monte-veronese.jpg', 'Forme e spicchi di formaggio Monte Veronese', 'La Casara Caseificio dal 1920', 'CC BY 2.0', 'Formaggio_Monte_Veronese.jpg'),
     'cose': ['È un formaggio DOP di latte di vacca, fatto nella parte nord della provincia di Verona. Le forme pesano da 6 a 10 chili.',
              'Ce ne sono due. Il <strong>latte intero</strong> è giovane, si vende dal 25° giorno: dolce e delicato. Il <strong>d\'allevo</strong> è di latte in parte scremato e stagiona almeno 90 giorni: più saporito, un po\' piccante con il tempo.'],
     'mesi': [5, 6, 7, 8, 9, 10], 'quando': 'Si trova tutto l\'anno. Da maggio a ottobre le vacche sono al pascolo in alta montagna: con quel latte si fa il Monte Veronese di malga.',
     'cucina': [('Latte intero', 'Sciolto sulla polenta, in una torta salata, sulla pizza.'), ('D\'allevo giovane', 'A tavola, con noci e pere.'), ('D\'allevo vecchio', 'Grattugiato su risotto e pasta.')],
     'riconosci': 'Chiedi sempre quale dei due è e quanti mesi ha: cambiano sapore e uso.',
     'fonti': [('Consorzio Monte Veronese', 'https://www.monteveronese.it/monte-veronese-dop'), ('ONAF', 'https://www.onaf.it/uploads/public/11778_monte-veronese.pdf')]},
    {'slug': 'farina-di-neccio', 'nome': 'Farina di neccio', 'regione': 'Toscana', 'luogo': 'Garfagnana, Lucca', 'xy': (193, 204),
     'titolo': 'Farina di neccio della Garfagnana: cos\'è e come si usa', 'breve': 'La farina dolce di castagne, seccate per 40 giorni sul fuoco lento.',
     'desc': 'Farina di neccio della Garfagnana DOP: cos\'è, perché è diversa dalle altre farine di castagne, quando arriva quella nuova e come si usa.',
     'foto': ('farina-di-neccio.jpg', 'Necci, le cialde di farina di castagne, su un piatto', 'fugzu', 'CC BY 2.0', 'Necci_di_farina_di_castagne.jpg'),
     'cose': ['È farina di castagne. In Garfagnana il castagno si chiama «neccio», e la farina ha una sua DOP.',
              'Le castagne seccano per almeno 40 giorni nel <strong>metato</strong>, una casetta con un fuoco lento di legna di castagno. Poi si macinano a pietra. La farina è finissima, dolce, con un leggero amaro in fondo.'],
     'mesi': [12], 'quando': 'La farina nuova si vende dal 1° dicembre. Dura per mesi, ma è più buona fresca: chiedi l\'annata.',
     'cucina': [('Necci', 'Cialde sottili cotte tra due piastre, con la ricotta.'), ('Castagnaccio', 'Con olio, pinoli e rosmarino.'), ('Pasta fresca', 'Una parte insieme alla farina di grano: per condimenti saporiti, come salsiccia o funghi.')],
     'riconosci': 'Va dal bianco all\'avorio scuro e profuma di castagna. Se sa di vecchio, è rimasta troppo sullo scaffale.',
     'fonti': [('Disciplinare della DOP', 'https://www.disciplinare.it/farina-di-neccio-della-garfagnana-dop-disciplinare.html')],
     'zona': ('produttori-garfagnana', 'I produttori della Garfagnana')},
    {'slug': 'pisello-centogiorni', 'nome': 'Pisello centogiorni', 'regione': 'Campania', 'luogo': 'Vesuvio, Napoli', 'xy': (395, 426),
     'titolo': 'Pisello centogiorni del Vesuvio: cos\'è e dove trovarlo', 'breve': 'Piccolo e dolcissimo, cresce sulla terra del vulcano.',
     'desc': 'Pisello centogiorni del Vesuvio: cos\'è, perché si chiama così, quando si trova fresco, come si cucina e chi lo produce.',
     'foto': ('../produttori/foto/le-logge-pisello.jpg', 'Vasetto di pisello centogiorni del Vesuvio al naturale', 'Le Logge del Vesuvio', '', ''),
     'cose': ['È un pisello antico dell\'area del Vesuvio. Si chiama così perché dalla semina al raccolto passano circa cento giorni.',
              'È molto dolce e ha la buccia tenera, anche da secco. Si coltiva a mano e senza irrigare, spesso tra gli albicocchi. Ne restano circa dieci ettari. È un Presidio Slow Food.'],
     'mesi': [3, 4, 5], 'quando': 'Fresco si raccoglie da marzo ai primi di maggio. Secco o in vasetto si trova tutto l\'anno.',
     'cucina': [('Pasta e piselli', 'Alla napoletana, con cipolla e pancetta.'), ('Con il baccalà', 'L\'abbinamento della tradizione.'), ('In padella', 'Pochi minuti con il cipollotto: la dolcezza basta da sola.')],
     'riconosci': 'Da secco è beige, non verde. Sull\'etichetta cerca il nome «centogiorni» e il comune dove è coltivato.',
     'fonti': [('Fondazione Slow Food', 'https://www.fondazioneslowfood.com/it/presidi-slow-food/pisello-centogiorni/')], 'chi': 'le-logge',
     'zona': ('produttori-vesuvio', 'I produttori del Vesuvio')},
    {'slug': 'maracuoccio', 'nome': 'Maracuoccio', 'regione': 'Campania', 'luogo': 'Lentiscosa, Cilento', 'xy': (440, 479),
     'titolo': 'Maracuoccio: cos\'è e come si usa', 'breve': 'Un legume antico, un po\' amaro, che diventa polenta.',
     'desc': 'Maracuoccio di Lentiscosa: cos\'è, quando si raccoglie e come si usa la sua farina nella maracucciata.',
     'foto': ('../foto/articoli/maracuoccio-baccello-lathyrus-cicera.jpg', 'Baccello verde di Lathyrus cicera, la specie del maracuoccio', 'Daniel Villafruela', 'CC BY-SA 4.0', 'Lathyrus_cicera-Gesse_chiche-Graines-20160427.jpg'),
     'cose': ['È un piccolo legume squadrato, parente della cicerchia. Cresce a Lentiscosa, una frazione di Camerota, nel sud del Cilento.',
              'Il sapore è leggermente amaro. Se ne fanno pochi quintali l\'anno e si trova soprattutto come farina. È un Presidio Slow Food.'],
     'mesi': [6, 7], 'quando': 'Si raccoglie da fine giugno. La farina si trova tutto l\'anno, finché ce n\'è.',
     'cucina': [('Maracucciata', 'Una polenta metà maracuoccio e metà grano, con olio, cipolla, aglio e peperoncino.'), ('Il giorno dopo', 'Tagliata a fette e ripassata in padella.')],
     'riconosci': 'La farina ha un colore uniforme e nessun odore di vecchio. Chiedi al produttore come va preparata e cotta.',
     'fonti': [('Fondazione Slow Food', 'https://www.fondazioneslowfood.com/it/presidi-slow-food/maracuoccio-di-lentiscosa/')], 'pagina': ('per-le-cucine/maracuoccio.html', 'Tutto sul maracuoccio'),
     'zona': ('produttori-cilento-vallo-di-diano', 'I produttori del Cilento')},
    {'slug': 'peperone-crusco', 'nome': 'Peperone crusco', 'regione': 'Basilicata', 'luogo': 'Senise, Potenza', 'xy': (487, 471),
     'titolo': 'Peperone crusco: cos\'è, come si fa croccante', 'breve': 'Dolce, secco al sole, croccante come una patatina.',
     'desc': 'Peperone crusco di Senise: cosa vuol dire crusco, come si secca, come si fa diventare croccante e in quali piatti si usa.',
     'foto': ('peperone-crusco.jpg', 'Peperoni di Senise rossi e verdi appena raccolti', 'Francesco Cirigliano', 'CC BY 2.0', 'Peperoni_di_Senise.jpg'),
     'cose': ['È un peperone dolce, secco e croccante. In Basilicata «crusco» vuol dire proprio croccante. Il più noto è il Peperone di Senise IGP.',
              'Dopo la raccolta a mano si infila con lo spago in lunghe collane, le <strong>serte</strong>, e si secca al sole.'],
     'mesi': [8], 'quando': 'La raccolta comincia ad agosto. Secco si trova tutto l\'anno.',
     'cucina': [('Come farlo croccante', 'Togli i semi, passalo pochi secondi nell\'olio caldo e lascialo raffreddare. Se scurisce, diventa amaro.'), ('Sulla pasta', 'Con gli strascinati, sbriciolato sopra.'), ('Con il baccalà', 'Il piatto lucano più conosciuto.')],
     'riconosci': 'Il rosso è scuro e uniforme, la pelle sottile. «Senise IGP» si scrive solo sul prodotto certificato.',
     'fonti': [('Disciplinare dell\'IGP', 'https://www.basilicatanet.com/public/web/documenti/disciplinare_peperonidisenise_IGP.pdf'), ('Italia.it', 'https://www.italia.it/it/basilicata/cosa-fare/peperoni-cruschi-di-senise-igp')]},
]


def mappa(solo=None, r=''):
    """La mappa: le regioni con almeno un prodotto sono verdi. Con «solo» diventa la mappina della scheda."""
    dati = json.loads((QUI / 'regioni.json').read_text(encoding='utf-8'))
    piene = {p['regione'] for p in PRODOTTI}
    parti = ''
    for nome, forma in dati['regioni'].items():
        n = sum(p['regione'] == nome for p in PRODOTTI)
        if solo:
            parti += f'<path d="{forma}"' + (' class="si"' if nome == solo['regione'] else '') + '/>'
        else:
            parti += (f'<a href="#elenco-t" data-r="{nome}" aria-label="{nome}: {"nessun prodotto, per ora" if not n else "1 prodotto" if n == 1 else f"{n} prodotti"}">'
                      f'<path d="{forma}"' + (' class="si"' if nome in piene else '') + f'><title>{nome}</title></path></a>')
    punti = ''.join(f'<circle cx="{p["xy"][0]}" cy="{p["xy"][1]}" r="{20 if solo else 9}"/>' for p in ([solo] if solo else PRODOTTI))
    aria = 'aria-hidden="true"' if solo else 'role="group" aria-label="Mappa dell\'Italia: scegli una regione"'
    return f'<svg class="mappa-t" viewBox="0 0 {dati["w"]} {dati["h"]}" {aria}>{parti}<g class="punti-t">{punti}</g></svg>'


def crediti(f):
    if not f[4]:
        return f'Foto: {f[2]}'
    return f'Foto: {f[2]}, <a href="https://commons.wikimedia.org/wiki/File:{f[4]}" rel="noopener">{f[3]}</a>, Wikimedia Commons, ridimensionata'


def carta(p, base=''):
    return (f'<a class="carta-t" href="{base}{p["slug"]}.html" data-r="{p["regione"]}"><img src="{p["foto"][0]}" alt="" width="104" height="104" loading="lazy">'
            f'<span><small>{p["regione"]} · {p["luogo"].split(",")[0]}</small><b>{p["nome"]}</b>{p["breve"]}</span></a>')


SCRIPT = r'''<script>(function(){
var q=function(s){return [].slice.call(document.querySelectorAll(s))},reg=q(".mappa-t a[data-r]"),carte=q(".carta-t[data-r]"),tit=document.getElementById("titolo-t"),tutte=document.getElementById("tutte-t"),vuoto=document.getElementById("vuoto-t");
function scegli(r,scorri){var n=0;carte.forEach(function(c){var si=!r||c.dataset.r===r;c.hidden=!si;n+=si});
reg.forEach(function(a){if(a.dataset.r===r)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});
tit.textContent=r||"Tutta Italia";tutte.hidden=!r;vuoto.hidden=n>0;
if(scorri&&matchMedia("(max-width:860px)").matches)document.getElementById("elenco-t").scrollIntoView()}
reg.forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();scegli(a.getAttribute("aria-current")?"":a.dataset.r,true)})});
tutte.addEventListener("click",function(){scegli("")})})();</script>'''


def pagina_mappa():
    return ('<div class="wrap mappa-pagina"><div class="capo"><h1>L\'Italia <em>da assaggiare</em></h1>'
            '<p class="grande">I prodotti tipici, regione per regione. Tocca la mappa e scopri cosa sono, quando si trovano e come si usano.</p></div>'
            f'<div class="campo-t"><div>{mappa()}</div><div id="elenco-t"><div class="testa-t"><h2 id="titolo-t" aria-live="polite">Tutta Italia</h2><button type="button" id="tutte-t" hidden>Vedi tutti</button></div>'
            + ''.join(carta(p) for p in PRODOTTI)
            + '<p id="vuoto-t" hidden>Qui non c\'è ancora un prodotto. Ne fai uno tu? <a href="../produttori.html#candidati">Raccontacelo →</a></p></div></div>'
            '<p class="piccolo crediti-t">Confini delle regioni: ISTAT, <a href="https://creativecommons.org/licenses/by/4.0/deed.it" rel="noopener">CC BY 4.0</a>, da openpolis, semplificati.</p></div>'
            '<section class="sez verde-b"><div class="wrap fascia"><h2>Il tuo prodotto non c\'è?</h2><a class="btn miele" href="../produttori.html#candidati">Candidati in 2 minuti →</a></div></section>' + SCRIPT)


def chi_lo_fa(p, rete):
    if p.get('chi'):
        d = next(x for x in rete if x['slug'] == p['chi'])   # si ferma se il produttore non è in vetrina
        return (f'<section class="chi-t"><p class="occhiello">Chi lo fa</p><h2>{d["nome"]}</h2><p>{d["comune"]}. Assaggiato da noi.</p>'
                f'<div class="btns"><a class="btn verde" href="../produttori/{d["slug"]}.html">Conosci il produttore →</a></div></section>')
    return ('<section class="chi-t"><p class="occhiello">Chi lo fa</p><h2>Lo produci tu?</h2><p>Questo posto è per un piccolo produttore. Mandaci un campione: se ci convince, qui ci sarà il tuo nome.</p>'
            '<div class="btns"><a class="btn verde" href="../produttori.html#candidati">Candidati →</a></div></section>')


def pagina_prodotto(p, rete):
    anno = ''.join(f'<li{" class=si" if i in p["mesi"] else ""}>{m}</li>' for i, m in enumerate(MESI, 1))
    usi = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in p['cucina'])
    altri = [x for x in PRODOTTI if x is not p]
    altri = sorted(altri, key=lambda x: (x['regione'] != p['regione'], abs(x['xy'][1] - p['xy'][1])))[:3]   # prima la stessa regione, poi i più vicini
    legami = ''.join(f'<p><a href="../{u}">{t} →</a></p>' for u, t in
                     ([p['pagina']] if p.get('pagina') else []) + ([('territori/' + p['zona'][0] + '.html', p['zona'][1])] if p.get('zona') else []))
    fonti = ', '.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in p['fonti'])
    slow = ' Filo Corto non fa parte di Slow Food.' if 'Slow Food' in ''.join(p['cose']) else ''
    return (f'<div class="wrap scheda-t"><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">{NOME}</a></p>'
            f'<div class="alto-t"><div><p class="occhiello">{p["regione"]} · {p["luogo"]}</p><h1>{p["nome"]}</h1><p class="grande">{p["breve"]}</p></div>{mappa(p)}</div>'
            f'<div class="due-t"><figure><img src="{p["foto"][0]}" alt="{p["foto"][1]}"><figcaption>{crediti(p["foto"])}</figcaption></figure>'
            f'<div><h2>Cos\'è</h2>{"".join(f"<p>{x}</p>" for x in p["cose"])}</div></div>'
            f'<section><h2>Quando si trova</h2><ol class="anno-t" aria-hidden="true">{anno}</ol><p>{p["quando"]}</p></section>'
            f'<section><h2>In cucina</h2><ul class="usi-t">{usi}</ul></section>'
            f'<section><h2>Come riconoscerlo</h2><p>{p["riconosci"]}</p>{legami}</section>'
            f'{chi_lo_fa(p, rete)}'
            f'<p class="cerchi-t">Lo vuoi nella tua cucina? <a href="../cucine.html#richiesta">Dicci cosa ti serve →</a></p>'
            f'<section><h2>Assaggia anche</h2><div class="altri-t">{"".join(carta(x) for x in altri)}</div></section>'
            f'<p class="piccolo crediti-t">Fonti: {fonti}. Scritta con l\'aiuto dell\'intelligenza artificiale, su queste fonti.{slow}</p></div>')
