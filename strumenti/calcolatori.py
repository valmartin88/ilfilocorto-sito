"""Calcolatori gratuiti di Filo Verde per chi produce: pagine nate per la ricerca, utili anche da sole.

Ogni pagina ha un conto che funziona nel telefono (site/filo-verde/calcoli.js), una spiegazione che si legge senza JavaScript e il passaggio a «La mia azienda».
Scelti il 23/12/2026. I numeri di ricerca non sono ancora stati controllati su Google Trends: farlo prima di aggiungerne altri.
"""
import datetime

import piante
from domande_verdi import capo

h = piante.h
F = {
    'ter': ('Università di Teramo, categorie zootecniche', 'https://elearning.unite.it/pluginfile.php/341885/mod_resource/content/5/02.00.CategorieZootecniche.pdf'),
    'wik': ('Wikipedia, durate della gestazione', 'https://en.wikipedia.org/wiki/List_of_mammalian_gestation_durations'),
    'top': ('Università di Torino, linee guida TOPPS sulla deriva', 'https://topps.unito.it/docs_deriva_puntiforme/Brochure_deriva.pdf'),
    'thi': ('Studio su caldo e latte in quattro stalle, 2021', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8614418/'),
    'khl': ('Khaliq e altri, vigneti dal satellite e dal drone, 2019', 'https://www.mdpi.com/2072-4292/11/4/436'),
}
# nome, articolo e nome, giorni medi, da quanto a quanto si sente dire
PARTO = [('vacca', 'Mucca', 283, 'circa 9 mesi e 10 giorni'), ('bufala', 'Bufala', 315, 'circa 10 mesi e mezzo'), ('pecora', 'Pecora', 150, '5 mesi'), ('capra', 'Capra', 150, '5 mesi'),
         ('scrofa', 'Scrofa', 114, '3 mesi, 3 settimane e 3 giorni'), ('coniglia', 'Coniglia', 31, 'un mese'), ('cavalla', 'Cavalla', 336, '11 mesi'), ('asina', 'Asina', 365, 'circa un anno')]
PAGINE = {
    'calcolo-parto-animali': dict(nome='Data del parto', h1='Quando partorisce?', title='Calcolo parto di mucca, pecora, capra, scrofa e coniglia', desc='Scegli l’animale e il giorno della monta: ti diciamo quando nasce. Con la durata della gravidanza di mucca, bufala, pecora, capra, scrofa, coniglia e cavalla.',
        breve='Scegli l’animale e il giorno della monta o della fecondazione.', parole='gravidanza gestazione mucca vacca bufala pecora capra scrofa maiale coniglia cavalla asina parto nascita vitello agnello'),
    'quando-trattare-vento-pioggia': dict(nome='Ore per trattare', h1='Posso trattare oggi?', title='Quando trattare: ore migliori, vento e pioggia', desc='Le ore giuste per trattare vite, olivo e frutteto nei prossimi due giorni, con il vento e la pioggia previsti dove sei. Gratis, senza registrazione.',
        breve='Le ore con poco vento e senza pioggia, nei prossimi due giorni, dove sei tu.', parole='trattamento trattare spruzzare rame zolfo verderame vento pioggia vigneto oliveto frutteto irrorazione'),
    'campo-dal-satellite': dict(nome='Campo dal satellite', h1='Guarda il tuo campo dal satellite', title='Campo dal satellite, gratis: vigore e mappa NDVI', desc='La foto dal satellite del tuo terreno, di pochi giorni fa, e la mappa di dove le piante sono più deboli. Gratis e senza registrazione.',
        breve='Una foto di pochi giorni fa e la mappa di dove le piante sono più deboli.', parole='satellite ndvi vigore mappa terreno vigneto oliveto campo dall’alto immagini'),
    'caldo-in-stalla-thi': dict(nome='Caldo in stalla', h1='Fa troppo caldo in stalla?', title='Calcolo THI: stress da caldo delle vacche da latte', desc='Scrivi temperatura e umidità: calcoliamo il THI e ti diciamo se le vacche soffrono il caldo. Con la tabella delle soglie e cosa fare in stalla.',
        breve='Scrivi temperatura e umidità: ti diciamo se le vacche stanno soffrendo.', parole='thi vacche mucche bovini latte stress caldo umidità temperatura stalla estate'),
}
MESI = piante.MESI


def fonti(chiavi):
    return ('<p class="piccolo crediti-t">Fonti: ' + '; '.join(f'<a href="{h(F[k][1])}" rel="noopener">{F[k][0]}</a>' for k in chiavi) + '. Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti.</p>')


def tabella(testa, righe):
    return '<div class="sv-num" tabindex="0" role="region" aria-label="Tabella"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in testa) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in righe) + '</tbody></table></div>'


def pro(titolo, testo):
    return f'<section class="sv-invito"><div><h2>{titolo}</h2><p>{testo}</p></div><a class="btn" href="{piante.PRO}">Guarda l’app gratuita</a></section>'


def righe(salta=''):
    return ''.join(f'<a href="{f}.html"><b>{h(p["h1"])}</b><span>{h(p["breve"].rstrip("."))}</span></a>' for f, p in PAGINE.items() if f != salta)


def parto():
    # stesso conto del telefono, per chi legge senza JavaScript e per i motori di ricerca
    def nasce(m, g):
        d = datetime.date(2027, m, 1) + datetime.timedelta(days=g)
        return f'{d.day}{"º" if d.day == 1 else ""} {MESI[d.month - 1]}'
    sp = {k: g for k, _, g, _ in PARTO}
    opz = ''.join(f'<option value="{g}">{n}</option>' for _, n, g, _ in PARTO)
    return (f'<section class="sv-conto" data-c="parto"><div class="sv-campi"><label>Animale<select id="cp-a">{opz}</select></label><label>Giorno della monta<input type="date" id="cp-d"></label></div>'
            '<div class="sv-esito" aria-live="polite"><p>Scegli il giorno per vedere la data.</p></div></section>'
            '<section><h2>Quanto dura la gravidanza</h2>' + tabella(['Animale', 'Giorni in media', 'Cioè'], [(n, g, t) for _, n, g, t in PARTO])
            + '<p class="sv-dopo">Sono medie. Tra una razza e l’altra, e tra un capo e l’altro, può cambiare di una settimana o più: nelle vacche la Bruna di solito va più lunga della Frisona.</p></section>'
            '<section><h2>Se la monta è il primo del mese</h2>' + tabella(['Monta', 'Mucca', 'Pecora e capra', 'Scrofa'], [(f'1º {MESI[m - 1]}', nasce(m, sp['vacca']), nasce(m, sp['pecora']), nasce(m, sp['scrofa'])) for m in range(1, 13)]) + '</section>'
            '<section class="prosa"><h2>Quando si avvicina il giorno</h2><ul><li>Prepara un posto pulito, asciutto e tranquillo, dove puoi arrivare in fretta.</li><li>Tieni a portata di mano il numero del veterinario.</li><li>Se la data è passata da più di una settimana, sentilo anche se l’animale sta bene.</li></ul>'
            '<h2>Mucca da latte: l’asciutta</h2><p>Di solito si smette di mungere circa due mesi prima del parto. Il momento giusto per ogni capo si decide con il veterinario.</p></section>'
            + pro('Hai più di un capo?', 'Filo Verde tiene le date di tutta la stalla, ti avvisa prima di ogni nascita e segna latte, cure e giorni di attesa.'), ['ter', 'wik'])


def trattare():
    return ('<section class="sv-conto" data-c="trattare"><p class="sv-due-b"><button class="btn" type="button" data-pos>Usa la mia posizione</button></p>'
            '<div class="sv-esito" aria-live="polite"><p>Ti serve solo il permesso per la posizione. Il meteo arriva da MET Norway, l’istituto meteorologico norvegese: gli mandiamo solo la zona, arrotondata a circa un chilometro.</p></div></section>'
            '<section><h2>Quando un’ora va bene</h2>' + tabella(['Cosa guardare', 'Va bene', 'Meglio di no'], [('Vento', 'sotto i 12 km/h', 'sopra i 18 km/h'), ('Pioggia', 'niente per 4 ore', 'prevista subito dopo'), ('Temperatura', 'tra 5 e 28 °C', 'nelle ore più calde')])
            + '<p class="sv-dopo">Con più di 18 km/h di vento non si tratta. Tra 12 e 18 sei al limite: una parte del prodotto finisce fuori dal campo. Le 4 ore senza pioggia e le temperature sono una nostra regola prudente: se l’etichetta dice altro, vale l’etichetta.</p></section>'
            '<section class="prosa"><h2>Prima di partire</h2><ul><li>Leggi l’etichetta: dose, distanza dall’acqua, giorni di attesa prima della raccolta.</li><li>Guarda se le piante o l’erba sotto sono in fiore: in fioritura le api sono al lavoro.</li><li>Controlla da che parte va il vento e chi c’è vicino: case, strade, campi di altri.</li><li>Per i prodotti professionali serve il <a href="../guide/patentino-fitosanitario.html">patentino</a>.</li><li>Se lo fai per lavoro, segna il trattamento: dal 1° gennaio 2027 il <a href="../guide/quaderno-di-campagna-digitale.html">quaderno di campagna è digitale</a>.</li></ul>'
            '<h2>Mattina o sera?</h2><p>Di solito la mattina presto: c’è meno vento e fa più fresco. La sera va bene se le foglie fanno in tempo ad asciugarsi. Nelle ore calde le gocce evaporano prima di arrivare e lo zolfo può bruciare le foglie.</p><p>Usi il rame? Leggi <a href="verderame.html">quando dare il verderame</a>, pianta per pianta.</p></section>'
            + pro('Poi quando posso raccogliere?', 'Filo Verde segna il trattamento, conta i giorni di carenza e ti avvisa se è presto. Tiene anche il registro.'), ['top'])


def satellite():
    return ('<section class="sv-conto" data-c="satellite"><p class="sv-due-b"><button class="btn" type="button" data-pos>Sono nel campo</button></p><form class="sv-campi" id="cs-f"><label>Oppure incolla le coordinate<input id="cs-c" inputmode="text" autocomplete="off" placeholder="41.0935, 14.7502"></label><button class="btn" type="submit">Guarda</button></form>'
            '<div class="sv-esito" aria-live="polite"><p>Le coordinate le trovi su Google Maps: tieni premuto sul campo e copiale. Scarichiamo circa 5 MB: meglio con il wifi.</p></div></section>'
            '<section class="prosa"><h2>Cosa vedi</h2><p>Due immagini di mezzo chilometro per lato. La prima è la foto a colori. La seconda mostra il vigore, che i tecnici chiamano indice NDVI: verde scuro dove le foglie sono tante e sane, giallo e marrone dove sono poche o mancano.</p>'
            '<h2>A cosa serve</h2><ul><li>Trovare la parte del campo più debole, prima di farlo tutto a piedi.</li><li>Capire dove manca acqua, dove il terreno è diverso o dove mancano piante.</li><li>Vedere se una zona peggiora da un mese all’altro.</li></ul>'
            '<h2>Cosa non può dirti</h2><ul><li>Non vede la singola pianta: ogni quadratino è largo 10 metri.</li><li>Non riconosce le malattie. Ti dice dove andare a guardare.</li><li>Nei vigneti e nei frutteti conta anche l’erba tra le file.</li><li>D’inverno le piante senza foglie sembrano deboli, ma stanno riposando.</li><li>Non vede sotto le serre e sotto le nuvole.</li></ul>'
            '<h2>Da dove arrivano le immagini</h2><p>Dai satelliti europei Sentinel-2, che ripassano sull’Italia ogni pochi giorni. Le immagini sono pubbliche e gratuite.</p></section>'
            + pro('Vuoi sapere se sta peggiorando?', 'Dentro l’app Filo Verde usa i confini veri del tuo campo, lo confronta con un mese prima e con l’anno scorso e ti porta davanti alla zona più debole. Gratis.'), ['khl'])


def thi(c, u):
    f = 1.8 * c + 32
    return round(f - (.55 - .0055 * u) * (f - 58))


def caldo():
    def cella(c, u):
        v = thi(c, u)
        return f'<span class="t{0 if v < 68 else 1 if v < 72 else 2 if v < 80 else 3}">{v}</span>'
    U = (30, 45, 60, 75, 90)
    return ('<section class="sv-conto" data-c="caldo"><div class="sv-campi"><label>Temperatura, in gradi<input id="ct-c" inputmode="decimal" placeholder="30"></label><label>Umidità, in %<input id="ct-u" inputmode="numeric" placeholder="60"></label></div>'
            '<div class="sv-esito" aria-live="polite"><p>Misura in stalla, all’altezza degli animali.</p></div><p class="sv-due-b"><button class="btn" type="button" data-pos>Guarda le prossime 24 ore dove sono</button></p></section>'
            '<section><h2>La tabella del THI</h2><p class="sv-dopo">A sinistra la temperatura, in alto l’umidità.</p>' + tabella(['Umidità'] + [f'{u}%' for u in U], [(f'{c} °C', *(cella(c, u) for u in U)) for c in range(20, 41, 2)])
            + '<p class="sv-dopo">Sotto 68 stanno bene. Da 68 comincia il fastidio, da 72 il latte cala, da 80 il caldo è grave.</p></section>'
            '<section class="prosa"><h2>Cos’è il THI</h2><p>È un numero che mette insieme temperatura e umidità. Con l’aria umida la vacca non riesce a raffreddarsi: 28 gradi umidi possono pesare più di 32 asciutti.</p>'
            '<h2>Da cosa si capisce</h2><ul><li>Respirano in fretta, con la bocca aperta.</li><li>Stanno in piedi invece di sdraiarsi.</li><li>Mangiano meno e si affollano all’abbeveratoio.</li><li>Il latte cala dopo uno o due giorni.</li></ul>'
            '<h2>Cosa fare</h2><ul><li>Acqua fresca e pulita, sempre, in più punti.</li><li>Ombra e aria: aperture libere, ventilatori sulla corsia e sulle cuccette.</li><li>Acqua sul dorso insieme ai ventilatori: solo acqua, senza aria, aumenta l’umidità.</li><li>Mangime la sera e la mattina presto.</li><li>Se una vacca è a terra o respira a fatica chiama subito il veterinario.</li></ul></section>'
            + pro('Te lo diciamo prima', 'Filo Verde guarda il meteo della tua stalla, ti avvisa quando arriva il caldo e si accorge se il latte sta calando.'), ['thi'])


CORPI = {'calcolo-parto-animali': parto, 'quando-trattare-vento-pioggia': trattare, 'campo-dal-satellite': satellite, 'caldo-in-stalla-thi': caldo}


def pagina(f):
    p, (corpo, fo) = PAGINE[f], CORPI[f]()
    return (capo(p['nome'], p['h1'], p['breve']) + '<div class="wrap sv-c">' + corpo + f'<section><h2>Altri strumenti gratuiti</h2><div class="sv-pota sv-due">{righe(f)}<a href="calcoli-agricoltura.html"><b>Tutti i calcoli e i calendari</b><span>Dose, concime, semina, luna, scadenze</span></a></div></section>' + piante.invia(p['h1'], f + '.html') + fonti(fo)
            + '</div><script src="calcoli.js?v=3" defer></script>' + piante.conta(f))


def voci():
    return [(f + '.html', p['h1'], p['parole'], '', []) for f, p in PAGINE.items()]
