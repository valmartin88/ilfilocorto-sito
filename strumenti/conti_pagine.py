"""Filo Verde per chi produce, pagine nate per la ricerca (dal 26/12/2026): conti, misure, luna e scadenze.

- I conti sono gli stessi di «La mia azienda»: le domande in conti.json, la matematica in site/filo-verde/conti.js. Qui ci sono testi, tabelle e fonti.
- LUNA: le fasi si calcolano qui (formule di Meeus, capitolo 49, le stesse di pezzi/luna.js dell'app). A dicembre si cambia ANNO e si rifà il PDF (strumenti/luna_pdf.cjs).
- SCADENZE: le stesse di pezzi/scadenze.js dell'app. Se ne cambia una va corretta in tutti e due i posti, con la fonte.
"""
import datetime as dt
import html
import json
import math
import pathlib
import re
from zoneinfo import ZoneInfo

import calcolatori
import piante
import semine
from domande_verdi import capo

ANNO = 2027
USCITA = AGGIORNATA = '2026-12-26'   # date per Google e per la mappa del sito: AGGIORNATA cambia quando si rileggono i testi
CONTROLLO = '26 dicembre 2026'   # ultimo controllo delle scadenze
QUI = pathlib.Path(__file__).parent
CONTI = json.loads((QUI / 'conti.json').read_text(encoding='utf-8'))
MISURE = json.loads((QUI / 'misure.json').read_text(encoding='utf-8'))
MESI = piante.MESI
ROMA = ZoneInfo('Europe/Rome')
h, tabella = piante.h, calcolatori.tabella
APP = 'azienda/'

F = {
    'cdc': ('Cose di Casa, seminare con la luna', 'https://www.cosedicasa.com/casa-in-fiore/orto/seminare-nellorto-dipende-dalla-luna-37140'),
    'vda': ('Regione Valle d’Aosta, la luna e i lavori agricoli', 'https://www.regione.vda.it/allegato.aspx?pk=40455'),
    'cbi': ('Coltivazione Biologica, calendario lunare', 'https://www.coltivazionebiologica.it/wp-content/uploads/2017/12/Calendario-lunare-2018-di-coltivazione-biologica.pdf'),
    'grv': ('greenMe, il vino e la luna', 'https://www.greenme.it/?p=539661'),
    'may': ('Mayoral e altri, la luna e le piante, Agronomy 2020', 'https://doaj.org/article/865bf963d45b4482af270fe7f6bdba0d'),
    'tav': ('Tavole ufficiali di pesi e misure, 1877', 'https://math-diism.univpm.it/1877_Pesi_e_misure/'),
    'bak': ('BioAksxter, misure agrarie dal passato al presente', 'https://www.bioaksxter.com/it/misure-agrarie-dal-passato-al-presente'),
    'wmi': ('Wikipedia, antiche unità di misura', 'https://it.wikipedia.org/wiki/Antiche_unit%C3%A0_di_misura_italiane'),
    'erv': ('Regione Emilia-Romagna, volumi di distribuzione e dosi', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/difesa-sostenibile/uso-sostenibile/prodotti-fitosanitari/Manuale-basso-impatto/documenti/16-1-volumi-di-distribuzione-e-dosi-di-impiego-14_03_24.pdf/@@download/file'),
    'jka': ('Julius Kühn-Institut, taratura delle irroratrici per colture arboree', 'https://wissen.julius-kuehn.de/mediaPublic/spise/TM/Knowledge-spraying-including-nozzle-choice-advising/01_Italy_1_calibration_sprayer_for_tree_crops.pdf'),
    'jkb': ('Julius Kühn-Institut, taratura delle barre', 'https://wissen.julius-kuehn.de/mediaPublic/spise/TM/Knowledge-spraying-including-nozzle-choice-advising/03_Italy_3_calibration_field_crop_sprayers.pdf'),
    'laf': ('Laffort, tabella di conversione dei gradi zuccherini', 'https://laffort.com/wp-content/uploads/Protocols/IT_Table_Convertisseur.pdf'),
    'wei': ('wein.plus, la scala di Klosterneuburg', 'https://glossary.wein.plus/klosterneuburger-mostwaage-2'),
    'rzu': ('Rivista di Agraria, il contenuto zuccherino dei mosti', 'https://www.rivistadiagraria.org/articoli/anno-2018/la-determinazione-del-contenuto-zuccherino-delle-uve-dei-mosti/?print=pdf'),
    'rvi': ('Rivista di Agraria, tecnica colturale della vite', 'https://www.rivistadiagraria.org/articoli/anno-2009/cenni-sulla-tecnica-colturale-della-vite/?print=pdf'),
    'aol': ('Accademia dell’Olivo e dell’Olio, progettazione e impianto', 'https://iris.unipa.it/retrieve/handle/10447/79137/79538/Famiani%20F%2c%20Proietti%20P%2c%20Inglese%20Paolo%20-%20Progettazione%20e%20impianto%20-%20Collana%20Divulgativa%20dell%27Accademia%20-%202011.pdf'),
    'sic': ('Regione Siciliana, costi semplificati degli arboreti', 'https://www.regione.sicilia.it/system/files/2023-08/Costi%20Semplificati%20arboreti%20da%20frutto%202023_0.pdf'),
    'raz': ('Rivista di Agraria, concimi azotati', 'https://www.rivistadiagraria.org/articoli/anno-2009/concimi-azotati/?print=pdf'),
    'rfp': ('Rivista di Agraria, concimi fosfatici e potassici', 'https://www.rivistadiagraria.org/articoli/anno-2009/concimi-fosfatici-e-potassici/?print=pdf'),
    'toa': ('Regione Toscana, dosi per le colture arboree', 'https://agroambiente.info.regione.toscana.it/agro18/sites/default/files/Colture_Arboree_Frutticole.pdf'),
    'toe': ('Regione Toscana, dosi per le colture erbacee', 'https://agroambiente.info.regione.toscana.it/agro18/sites/default/files/Colture_Erbacee.pdf'),
    'nit': ('Direttiva nitrati, sintesi', 'https://eur-lex.europa.eu/IT/legal-content/summary/fighting-water-pollution-from-agricultural-nitrates.html'),
    'mdu': ('Regione Marche, frumento duro', 'https://meteo.regione.marche.it/assets/pi/colture/erbacee/frumento-duro_tecniche.pdf'),
    'mte': ('Regione Marche, frumento tenero', 'https://meteo.regione.marche.it/assets/pi/colture/erbacee/frumento-tenero_tecniche.pdf'),
    'mor': ('Regione Marche, orzo', 'https://meteo.regione.marche.it/assets/pi/colture/erbacee/orzo_tecniche.pdf'),
    'mtr': ('Regione Marche, triticale e avena', 'https://meteo.regione.marche.it/assets/pi/colture/erbacee/triticale_tecniche.pdf'),
    'fat': ('Il Fatto Alimentare, le regole per le conserve', 'https://ilfattoalimentare.it/conserve-sicurezza-seconda-parte.html'),
    'acz': ('ASP Catanzaro, il botulino nelle conserve', 'https://www.asp.cz.it/files/Dipartimento%20di%20prevenzione%20L.S/botulino.pdf'),
    'coi': ('Consiglio oleicolo internazionale, norma sulle olive da tavola', 'https://www.internationaloliveoil.org/wp-content/uploads/2019/11/COI-OT-NC1-2004-It.pdf'),
    'imm': ('ilmeteo.net, cosa sono i millimetri di pioggia', 'https://www.ilmeteo.net/notizie/divulgazione/cosa-sono-millimetri-pioggia.html'),
    'ven': ('VenetoNews, vendemmia e produzione', 'https://www.venetonews.it/2026/12/vendemmia-e-produzione-vinicola-dichiarazioni-prorogate-al-15-gennaio/'),
    'agr': ('VenetoNews, denunce AgriCat', 'https://www.venetonews.it/2026/10/fondo-mutualistico-nazionale-agricat-proroga-scadenze-denuncia-sinistri-2026/'),
    'ina': ('Informazione Fiscale, contributi dei coltivatori diretti', 'https://www.informazionefiscale.it/Contributi-INPS-2026-coltivatori-diretti-iap-importo-scadenza'),
    'ino': ('Confagricoltura FVG, contributi degli operai agricoli', 'https://confagricolturafvg.it/contributi-inps-operai-agricoli-scadenza-il-16-settembre/'),
    'pac': ('Confagricoltura L’Aquila, PAC 2027', 'https://confagricolturalaquila.it/pac-2027-poche-novita-e-tante-conferme/'),
    'uma': ('ARSIAM, gasolio agricolo', 'https://arsiam.it/gasolio-agricolo/'),
    'gia': ('Confagricoltura Siena, giacenza dei vini', 'https://www.confagricolturasiena.it/2026/08/11/dichiarazioni-di-giacenza-vini-e-mosti-2025-2026-scadenza-10-settembre/'),
    'pro': ('produttori.it, vendemmia, produzione e giacenza', 'https://produttori.it/guide/dichiarazioni-vendemmia-produzione-giacenza'),
    'alv': ('Confagricoltura Siena, denuncia degli alveari', 'https://www.confagricolturasiena.it/2026/11/12/denuncia-annuale-degli-alveari-2026-obblighi-scadenze-e-come-presentarla/'),
    'rev': ('Comisag, revisione delle macchine agricole', 'https://comisag.it/it/circolari/dal-milleproroghe--proroga-revisione-macchine-agricole'),
    'bdn': ('ASL Cagliari, obblighi in Banca dati nazionale', 'https://www.asl8cagliari.it/vademecum-sugli-obblighi-degli-operatori-relativamente-alla-gestione-della-bdn/'),
    'epp': ('EPPO, banca dati delle piante e delle avversità', 'https://gd.eppo.int/'),
    'epu': ('EPPO, le colture nell’uso dei prodotti fitosanitari', 'https://gd.eppo.int/PPPUse/3CRGK'),
    'r25': ('Regolamento UE 2025/2203, il rinvio del registro elettronico al 2027', 'https://eur-lex.europa.eu/eli/reg_impl/2025/2203/oj'),
    'uvi': ('Regione Calabria, decreto del Ministero', 'https://www.regione.calabria.it/ocm-vino-dichiarazioni-vitivinicole-proroga-dei-termini-per-la-campagna-2026-2027/'),
    'ugi': ('Regione Emilia-Romagna, decreto 25 luglio 2018', 'https://agricoltura.regione.emilia-romagna.it/ocm/vitivinicolo/normativa-vitivinicolo/normativa-nazionale/decreto-25-luglio-2018'),
    'upa': ('Provincia di Trento, domanda unica 2026', 'https://www.provincia.tn.it/Servizi/Domanda-Unica-Campagna-2026'),
    'uin': ('INPS, contributi agricoli 2026', 'https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.06.lavoratori-agricoli-i-contributi-obbligatori-per-il-2026.html'),
    'uol': ('Gazzetta Ufficiale, decreto 28 ottobre 2026', 'https://www.gazzettaufficiale.it/eli/id/2026/11/26/26A06142/sg'),
    'ual': ('Gazzetta Ufficiale, anagrafe delle api', 'https://www.izs.it/bollettino_segn_legislative/bollettini_2014/dicembre_14/2_g.u._291_api.pdf'),
    'r23': ('Regolamento UE 2023/564, cosa deve contenere il registro', 'https://eur-lex.europa.eu/legal-content/IT/TXT/HTML/?uri=CELEX:32023R0564'),
    'oli': ('CIA Savona, registro dell’olio', 'https://ciasavona.it/blog/post/327007/olio-extravergine-scattano-le-nuove-regole-per-olivicoltori-e-frantoi-arriva-il-dao-e-il-registro-sian-passa-a-tre-giorni'),
}

# g: gruppo nell'elenco di tutti gli strumenti. art: pagina da leggere, per i motori di ricerca un articolo e non un programma
# le colture con la sigla: escono da pezzi/colture.js dell'app, controllate sulla banca dati EPPO
COLTURE = json.loads((pathlib.Path(__file__).parent / 'colture.json').read_text(encoding='utf-8'))
PAGINE = {
    'calendario-lunare': dict(g='Calendari', art=1, nome='Calendario lunare', h1=f'Calendario lunare {ANNO}', title=f'Calendario lunare {ANNO}: luna calante e crescente',
        desc=f'Tutte le lune del {ANNO} con giorno e ora, mese per mese: quando cresce, quando cala, cosa si semina e quando si pota per tradizione. Con il PDF da stampare.',
        breve='Quando cresce, quando cala e cosa si fa nell’orto e nei campi.', parole='luna calante crescente piena nuova fasi lunari semina potatura orto imbottigliare vino innesti'),
    'scadenze-agricole': dict(g='Calendari', art=1, nome='Scadenze agricole', h1=f'Scadenze agricole {ANNO}', title=f'Scadenze agricole {ANNO}: il calendario mese per mese',
        desc=f'Le date del {ANNO} per chi coltiva e alleva: registro dei trattamenti, vendemmia, PAC, INPS, gasolio agricolo, alveari, revisione dei trattori. Con le fonti.',
        breve='Registro, PAC, INPS, vino, alveari, trattori: le date di tutto l’anno.', parole='scadenze adempimenti pac inps uma alveari vendemmia giacenza revisione trattore registro calendario agricolo'),
    'ettari-metri-quadri': dict(g='Terreno', nome='Ettari e metri quadri', h1='Quanto è un ettaro', title='Ettari in metri quadri: calcolo e misure antiche',
        desc='Un ettaro sono 10.000 metri quadrati. Converti ettari, are e centiare, e le misure di una volta: pertica, giornata, tornatura, moggio, tomolo, salma.',
        breve='10.000 metri quadrati. Converti ettari, are e le misure di una volta.', parole='ettaro ettari metri quadri quadrati are centiare pertica giornata biolca tornatura moggio tomolo salma tumulo campo stioro rubbio versura acro conversione'),
    'misurare-un-terreno': dict(g='Terreno', nome='Misurare un terreno', h1='Come misurare un terreno', title='Misurare un terreno: calcolo dell’area dai lati',
        desc='Scrivi i lati e hai i metri quadri, anche se il terreno ha quattro lati diversi. Oppure cammini lungo i bordi con il telefono. Gratis.',
        breve='Dai lati, contando i passi o camminando con il telefono in mano.', parole='area superficie terreno campo lati misura calcolo metri quadri triangolo gps perimetro'),
    'quanto-prodotto-nella-botte': dict(g='Campo', nome='Dose nella botte', h1='Quanto prodotto nella botte', title='Quanto prodotto nella botte: calcolo della dose',
        desc='Scrivi ettari, acqua per ettaro e dose dell’etichetta: ti diciamo quanto prodotto mettere a ogni pieno. Con la taratura dell’irroratrice, litri per ettaro.',
        breve='Quanto metterne a ogni pieno, e quanti litri per ettaro dà la tua macchina.', parole='dose botte atomizzatore irroratrice taratura litri per ettaro ettolitro ugelli barra trattamento diluizione'),
    'quanto-concime-per-ettaro': dict(g='Campo', nome='Quanto concime', h1='Quanto concime per ettaro', title='Quanto concime per ettaro: dalle unità ai chili',
        desc='Trasforma le unità di azoto, fosforo e potassio in chili di concime e in sacchi. Con i titoli di urea, nitrato, perfosfato e le dosi di riferimento.',
        breve='Dalle unità di azoto, fosforo e potassio ai chili e ai sacchi.', parole='concime concimazione azoto fosforo potassio unità titolo urea nitrato perfosfato npk sacchi fertilizzante'),
    'quanto-seme-per-ettaro': dict(g='Campo', nome='Quanto seme', h1='Quanto seme per ettaro', title='Quanto grano si semina per ettaro: calcolo del seme',
        desc='Grano duro, grano tenero, orzo, avena: quanti semi per metro quadrato e quanti chili per ettaro. Il conto con il peso di mille semi.',
        breve='Grano, orzo, avena: i chili giusti con il peso di mille semi.', parole='semina seme semente grano frumento orzo avena quintali ettaro peso mille semi germinabilità'),
    'codici-eppo-colture': dict(g='Campo', art=1, nome='Codici EPPO', h1='Codici EPPO delle colture', title='Codici EPPO delle colture: elenco per il registro',
        desc='Il codice EPPO di oltre 100 colture, da scrivere nel registro dei trattamenti: vite VITVI, olivo OLVEU, pomodoro LYPES, grano, frutta, agrumi, ortaggi.',
        breve='Le sigle da scrivere nel registro dei trattamenti, coltura per coltura.', parole='codice codici eppo sigla coltura colture registro trattamenti quaderno campagna vitvi olveu elenco'),
    'piante-per-ettaro': dict(g='Campo', nome='Piante per ettaro', h1='Quante piante in un ettaro', title='Piante per ettaro: calcolo del sesto d’impianto',
        desc='Scrivi la distanza tra le file e tra le piante: ti diciamo quante ne stanno in un ettaro. Con i sesti di olivo, vite, nocciolo, agrumi e frutteto.',
        breve='Con la distanza tra le file e tra le piante. Olivo, vite, nocciolo, agrumi.', parole='sesto impianto distanza file piante ettaro olivo vite nocciolo mandorlo agrumi pistacchio melograno densità'),
    'millimetri-di-pioggia-in-litri': dict(g='Campo', nome='Millimetri di pioggia', h1='Quanti litri in un millimetro di pioggia', title='1 mm di pioggia quanti litri sono? Calcolo e tabella',
        desc='Un millimetro di pioggia è un litro d’acqua per ogni metro quadrato. Calcola quanta ne è caduta sul campo, sull’orto o sul tetto, in litri e metri cubi.',
        breve='Un litro per ogni metro quadrato. Calcola quanta ne è caduta da te.', parole='mm millimetri pioggia litri metri cubi pluviometro acqua piovana tetto cisterna irrigazione'),
    'gradi-babo-alcol': dict(g='Cantina e dispensa', nome='Gradi Babo e alcol', h1='Gradi Babo: quanto alcol avrà il vino', title='Gradi Babo e alcol: calcolo e tabella Brix e Oechsle',
        desc='Scrivi i gradi del mosto in Babo, Brix o Oechsle: ti diciamo zuccheri e alcol probabile. Con la tabella da 14 a 24 gradi Babo e come misurare bene.',
        breve='Da Babo, Brix e Oechsle agli zuccheri e all’alcol del vino.', parole='babo brix oechsle mosto vino alcol gradi zuccheri mostimetro vendemmia uva gradazione'),
    'salamoia-quanto-sale': dict(g='Cantina e dispensa', nome='Salamoia', h1='Quanto sale per la salamoia', title='Salamoia: quanto sale per litro d’acqua',
        desc='Quanto sale mettere in ogni litro d’acqua, per ogni percentuale. La regola per le verdure e per le olive, contro il botulino, e la tabella da 5 a 20%.',
        breve='I grammi per ogni litro d’acqua, e la soglia sicura per olive e verdure.', parole='salamoia sale olive litro acqua percentuale botulino verdure conserve formaggio'),
}
TUTTI = 'calcoli-agricoltura'
PAGINE[TUTTI] = dict(g='', nome='Calcoli e calendari', h1='Calcoli e calendari per chi produce', title='Calcoli per l’agricoltura gratis: tutti gli strumenti',
    desc='Dose nella botte, ettari, concime, semina, piante per ettaro, gradi Babo, salamoia, parto, luna e scadenze: i conti di chi coltiva e alleva, gratis.',
    breve='Scrivi due numeri, il conto è fatto. Gratis e senza registrazione.', parole='calcolo calcoli calcolatore strumenti agricoltura agricoltori allevatori conti')


def fonti(chiavi, altro=''):
    return ('<p class="piccolo crediti-t">Fonti: ' + '; '.join(f'<a href="{html.escape(F[k][1])}" rel="noopener">{F[k][0]}</a>' for k in chiavi) + f'. {altro}Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti.</p>')


def nu(x, d=0):
    """I numeri all'italiana: 1.234,5"""
    t = f'{x:,.{d}f}'.replace(',', '@').replace('.', ',').replace('@', '.')
    return t.rstrip('0').rstrip(',') if ',' in t else t


def conto(k, titolo=''):
    """Lo stesso conto dell'app. Parte da numeri di esempio, così si vede subito che cosa risponde."""
    campi = ''
    for c in CONTI[k]['c']:
        sotto = ', '.join(x for x in (c.get('u'), 'se vuoi' if c.get('f') else '') if x)
        nome = f'{h(c["l"])}' + (f' <small>{h(sotto)}</small>' if sotto else '') + (f'<small class="ct-a">{h(c["a"])}</small>' if c.get('a') else '')
        se = f' data-se="{c["k"]}"' + ('' if 'se' not in c else ' hidden') if 'se' in c else ''
        if 'o' in c:
            campi += f'<label{se}>{nome}<select name="{c["k"]}">' + ''.join(f'<option value="{html.escape(a)}">{h(b)}</option>' for a, b in c['o'].items()) + '</select></label>'
        else:
            campi += f'<label{se}>{nome}<input name="{c["k"]}" inputmode="decimal" autocomplete="off" value="{html.escape(c.get("p", ""))}"></label>'
    dati = json.dumps(CONTI[k]['c'], ensure_ascii=False).replace('<', '\\u003c')
    return (f'<form class="sv-conto" data-conto="{k}">' + (f'<h2>{titolo}</h2>' if titolo else '') + f'<p class="ct-es">I numeri scritti qui sono un esempio: metti i tuoi.</p><div class="sv-campi">{campi}</div>'
            f'<div class="ct-r sv-esito" aria-live="polite"><p>Scrivi i tuoi numeri: il conto si fa da solo.</p></div><script type="application/json">{dati}</script></form>')


def nota(k):
    return f'<p class="sv-dopo">{h(CONTI[k]["n"])}</p>' if CONTI[k]['n'] else ''


def prosa(*pezzi):
    """Titolo e testo, oppure titolo ed elenco. I collegamenti si scrivono in HTML."""
    return '<section class="prosa">' + ''.join(f'<h2>{t}</h2>' + (f'<p>{x}</p>' if isinstance(x, str) else '<ul>' + ''.join(f'<li>{y}</li>' for y in x) + '</ul>') for t, x in pezzi) + '</section>'


def app(titolo, testo, dove='', tasto='Aprilo gratis'):
    return f'<section class="sv-invito"><div><h2>{titolo}</h2><p>{testo}</p></div><a class="btn" href="{APP}{dove}">{tasto}</a></section>'


def tab(titolo, testa, righe, dopo='', id_=''):
    return f'<section{f" id={id_}" if id_ else ""}><h2>{titolo}</h2>' + tabella(testa, righe) + (f'<p class="sv-dopo">{dopo}</p>' if dopo else '') + '</section>'


# ---------- La luna ----------
def fase(n, f):
    """Il momento della fase f (0 nuova, 1 primo quarto, 2 piena, 3 ultimo quarto) della lunazione n, in ora italiana."""
    R, s, c = math.pi / 180, math.sin, math.cos
    k = n + f / 4; T = k / 1236.85; E = 1 - .002516 * T
    M = (2.5534 + 29.1053567 * k) * R; P = (201.5643 + 385.81693528 * k + .0107582 * T * T) * R; G = (160.7108 + 390.67050284 * k - .0016118 * T * T) * R; O = (124.7746 - 1.56375588 * k) * R
    if f % 2:
        x = (-.62801 * s(P) + .17172 * E * s(M) - .01183 * E * s(P + M) + .00862 * s(2 * P) + .00804 * s(2 * G) + .00454 * E * s(P - M) + .00204 * s(2 * M) - .0018 * s(P - 2 * G) - .0007 * s(P + 2 * G) - .0004 * s(3 * P)
             - .00034 * s(2 * P - M) + .00032 * s(M + 2 * G) + .00032 * s(M - 2 * G) - .00028 * s(P + 2 * M) + .00027 * s(2 * P + M) + (1 if f == 1 else -1) * (.00306 - .00038 * c(M) + .00026 * c(P)))
    else:
        a = (-.40614, .17302, .01614, .01043, .00734, -.00515) if f else (-.4072, .17241, .01608, .01039, .00739, -.00514)
        x = (sum(p * q for p, q in zip(a, (s(P), E * s(M), s(2 * P), s(2 * G), E * s(P - M), E * s(P + M)))) + .00208 * s(2 * M) - .00111 * s(P - 2 * G) - .00057 * s(P + 2 * G) + .00056 * s(2 * P + M)
             - .00042 * s(3 * P) + .00042 * s(M + 2 * G) + .00038 * s(M - 2 * G) - .00024 * s(2 * P - M))
    x -= .00017 * s(O)
    for a, b, z in ((299.77, .107408, 325), (251.88, .016321, 165), (251.83, 26.651886, 164), (349.42, 36.412478, 126), (84.66, 18.206239, 110), (141.74, 53.303771, 62), (207.14, 2.453732, 60), (154.84, 7.30686, 56),
                    (34.52, 27.261239, 47), (207.19, .121824, 42), (291.34, 1.844379, 40), (161.72, 24.198154, 37), (239.56, 25.513099, 35), (331.55, 3.592518, 23)):
        x += z / 1e6 * s((a + b * k) * R)
    giorni = 2451550.09766 + 29.530588861 * k + .00015437 * T * T + x - 2440587.5
    # 70 secondi: la differenza tra il tempo degli astronomi e quello degli orologi. Più 30 per arrotondare al minuto
    return dt.datetime.fromtimestamp((giorni * 86400 - 70 + 30) // 60 * 60, dt.timezone.utc).astimezone(ROMA)


def lune(da, a):
    n = int((da.timestamp() / 86400 + 2440587.5 - 2451550.1) / 29.530588861) - 1
    return [(t, f) for n in range(n, n + 20) for f in range(4) if da <= (t := fase(n, f)) < a]


LUNE = lune(dt.datetime(ANNO - 1, 12, 1, tzinfo=ROMA), dt.datetime(ANNO + 1, 2, 1, tzinfo=ROMA))
NOMI_LUNA = ('Luna nuova', 'Primo quarto', 'Luna piena', 'Ultimo quarto')
# come le mettono i calendari contadini: quello che si mangia sopra la terra con la crescente, radici e bulbi con la calante
CALANTE = {'Aglio', 'Carota', 'Cipolla', 'Finocchio', 'Patata', 'Porro', 'Ravanello'}
INCERTE = {'Lattuga', 'Bietola', 'Spinaci'}


def cresce(giorno):
    """A mezzogiorno la luna sta crescendo?"""
    m = dt.datetime(giorno.year, giorno.month, giorno.day, 12, tzinfo=ROMA)
    return [f for t, f in LUNE if t <= m][-1] < 2


def tratti(m):
    """Il mese diviso in pezzi: [cresce o cala, primo giorno, ultimo giorno]"""
    v, g = [], dt.date(ANNO, m + 1, 1)
    while g.month == m + 1:
        c = cresce(g)
        if v and v[-1][0] == c:
            v[-1][2] = g.day
        else:
            v.append([c, g.day, g.day])
        g += dt.timedelta(days=1)
    return v


def il(g):
    return {1: 'l’1', 8: 'l’8', 11: 'l’11'}.get(g, f'il {g}')


def ora(t):
    return f'alle {t:%H:%M}'.replace('alle 00:', 'a mezzanotte e ') if t.hour else f'alle 00:{t:%M}'


def giorno_l(t):
    return f'{["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"][t.weekday()]} {t.day}{"º" if t.day == 1 else ""} {MESI[t.month - 1]}'


def dal_al(a, b, fine):
    """a, b: primo e ultimo giorno; fine: ultimo giorno del mese"""
    da = {1: 'dal 1º', 8: 'dall’8', 11: 'dall’11'}.get(a, f'dal {a}'); al = {8: 'all’8', 11: 'all’11'}.get(b, f'al {b}')
    return (f'fino {al}' if a == 1 else da if b == fine else f'{da} {al}') if a != b else f'{il(a)}'


def luna():
    def riga(m):
        def c(f):
            return '<br>'.join(f'<b>{t.day}</b> {t:%H:%M}' for t, x in LUNE if x == f and t.year == ANNO and t.month == m + 1) or '–'
        return (f'<a href="#{MESI[m]}">{MESI[m].capitalize()}</a>', c(0), c(1), c(2), c(3))

    def mese(m):
        T = tratti(m); fine = T[-1][2]
        barra = '<div class="ln-b" aria-hidden="true">' + ''.join(f'<i class="{"cr" if c else "ca"}" style="flex:{b - a + 1}">{("cresce" if c else "cala") + f"<small>{a}–{b}</small>" if b - a > 3 else ""}</i>' for c, a, b in T) + '</div>'
        quando = lambda v: ' e '.join(dal_al(a, b, fine) for c, a, b in T if c == v)
        semi = sorted(set(semine.quali(m, 0) + semine.quali(m, 1)))
        gruppo = lambda g: ', '.join(x.lower() for x in semi if (x in CALANTE) == g and x not in INCERTE)
        nuove = ', '.join(f'{NOMI_LUNA[f].lower()} {il(t.day)} {ora(t)}' for t, f in LUNE if f % 2 == 0 and t.year == ANNO and t.month == m + 1)
        cr, ca, inc = gruppo(False), gruppo(True), ', '.join(x.lower() for x in semi if x in INCERTE)
        return (f'<article id="{MESI[m]}"><h3>{MESI[m].capitalize()}</h3>{barra}<p>{nuove[0].upper() + nuove[1:]}.</p><dl><div><dt>Cresce {quando(True)}</dt><dd>{cr.capitalize() if cr else "Nessuna semina di stagione"}</dd></div>'
                f'<div><dt>Cala {quando(False)}</dt><dd>{ca.capitalize() if ca else "Nessuna semina di stagione"}</dd></div></dl>' + (f'<p class="piccolo">Come preferisci: {inc}.</p>' if inc else '') + f'<p><a href="{semine.file_mese(m)}">Cosa piantare {semine.A[m]}</a></p></article>')

    dati = json.dumps([[int(t.timestamp() // 60), f] for t, f in LUNE], separators=(',', ':'))
    pr = next((t, f) for t, f in LUNE if f == 0 and t.year == ANNO)
    piene = [t for t, f in LUNE if f == 2 and t.year == ANNO]; nuove = [t for t, f in LUNE if f == 0 and t.year == ANNO]
    testa = (f'<div class="sv-capo ct-capo ln-capo"><div class="wrap"><div><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">{piante.NOME}</a> / Calendario lunare</p><h1>Calendario lunare {ANNO}</h1><p class="grande">{h(PAGINE["calendario-lunare"]["breve"])}</p>'
             f'<p class="sv-due-b"><a class="btn" href="calendari/luna-{ANNO}.pdf" download>Scarica il PDF da stampare</a><a href="calendari/luna-{ANNO}.ics" download>Mettilo nel calendario del telefono</a></p></div>'
             f'<div class="ln-oggi" id="ln-oggi"><svg viewBox="0 0 100 100" width="190" height="190" aria-hidden="true"><circle cx="50" cy="50" r="46" fill="#24483f"/></svg><p><b>Il {ANNO} comincia con la luna {"crescente" if cresce(dt.date(ANNO, 1, 1)) else "calante"}</b><span>La prima luna nuova è {giorno_l(pr[0])} {ora(pr[0])}</span></p></div></div></div>')
    js = ('<script>(function(){var L=' + dati + ',t=Date.now()/6e4,i=-1,b=document.getElementById("ln-oggi");while(i+1<L.length&&L[i+1][0]<=t)i++;if(i<0||i>L.length-4||!b)return;'
          'var q=(L[i][1]+(t-L[i][0])/(L[i+1][0]-L[i][0]))/4,r=46,a=q<.5,x=Math.cos(2*Math.PI*q)*r,N=["Luna nuova","","Luna piena",""],v=L.filter(function(y){return Math.abs(y[0]-t)<720&&y[1]%2===0})[0],D=function(f){var y=L.filter(function(z){return z[0]>t&&z[1]===f})[0],d=new Date(y[0]*6e4);return d.toLocaleDateString("it-IT",{weekday:"long",day:"numeric",month:"long",timeZone:"Europe/Rome"})+" alle "+d.toLocaleTimeString("it-IT",{hour:"2-digit",minute:"2-digit",timeZone:"Europe/Rome"})},p=Math.round((1-Math.cos(2*Math.PI*q))*50);'
          'b.querySelector("svg").innerHTML=\'<circle cx="50" cy="50" r="46" fill="#24483f"/><path d="M50 4A46 46 0 0 \'+(a?1:0)+\' 50 96A\'+Math.abs(x).toFixed(2)+\' 46 0 0 \'+(a?(x>0?0:1):(x>0?1:0))+\' 50 4Z" fill="#f4ecd2"/>\';'
          'b.querySelector("b").textContent="Oggi: "+(v?N[v[1]].toLowerCase():a?"luna crescente":"luna calante")+", illuminata "+(/^8[0-9]?$/.test(p)||p==11?"all’":"al ")+p+"%";var n=D(0),m=D(2),e=L.slice(i+1).filter(function(y){return y[1]%2===0})[0][1];b.querySelector("span").innerHTML=(e?"Luna piena "+m+"<br>Luna nuova "+n:"Luna nuova "+n+"<br>Luna piena "+m)})()</script>')
    corpo = (tab(f'Tutte le lune del {ANNO}', ['Mese', 'Luna nuova', 'Primo quarto', 'Luna piena', 'Ultimo quarto'], [riga(m) for m in range(12)], f'Giorno e ora italiana, già con l’ora legale. Nel {ANNO} ci sono {len(nuove)} lune nuove e {len(piene)} lune piene. Dalla nuova alla piena la luna cresce, dalla piena alla nuova cala.', 'lune').replace('class="sv-num"', 'class="sv-num ln-t"')
             + f'<section class="ln-m"><h2>Mese per mese, con le semine</h2><p class="sv-dopo">Accanto a ogni luna trovi gli ortaggi che si seminano in quel mese, in terra o al riparo, divisi come fa la tradizione.</p><div class="ln-g">{"".join(mese(m) for m in range(12))}</div></section>'
             '<section class="ln-due"><h2>Cosa si fa, per tradizione</h2><div class="sv-due"><div><h3>Con la luna crescente</h3><ul><li>Si semina quello che dà frutto sopra la terra: pomodori, zucchine, peperoni, fagioli, piselli.</li><li>Si seminano cereali e fiori.</li><li>Si potano gli alberi deboli, per farli ripartire.</li><li>Si fanno gli innesti a spacco.</li><li>Al primo quarto si imbottiglia il vino frizzante.</li></ul></div>'
             '<div><h3>Con la luna calante</h3><ul><li>Si seminano radici e bulbi: carote, cipolle, aglio, patate.</li><li>Si potano gli alberi vigorosi, per calmarli.</li><li>Si raccolgono la frutta e le verdure da conservare.</li><li>Si vendemmia e si miete.</li><li>All’ultimo quarto si imbottiglia il vino da invecchiare.</li></ul></div></div></section>'
             + prosa(('Dove la tradizione non è d’accordo', ['<strong>Lattuga, bietola e spinaci.</strong> C’è chi li semina con la luna calante, perché vadano in fiore più tardi, e chi con la crescente.', '<strong>La legna da ardere.</strong> Per alcuni si taglia con la crescente, per altri con la calante.']),
                     ('Funziona davvero?', 'Gli studi non hanno trovato prove che la luna cambi la crescita delle piante. Contano molto di più la terra, la temperatura, l’acqua e la stagione. Se segui la luna fallo per abitudine, ma non rimandare una semina quando il terreno è pronto e il tempo è giusto.'),
                     ('E per potare?', 'Prima della luna viene la stagione: guarda <a href="quando-potare.html">quando si pota ogni pianta</a>. Poi scegli una giornata asciutta, senza gelo.'))
             + app('La luna di oggi, sul telefono', 'In Filo Verde trovi luna, meteo dei prossimi 7 giorni e lavori di stagione dei tuoi campi. Gratis, senza registrazione.', '#luna', 'Apri la luna'))
    return testa, corpo + js, ['cdc', 'vda', 'cbi', 'grv', 'may'], 'Le ore delle lune sono calcolate con le formule astronomiche di Jean Meeus. '


# ---------- Terreno ----------
def ettari():
    opz = ''.join(f'<option value="{v}">{n}</option>' for v, n in ((10000, 'ettari'), (1, 'metri quadrati'), (100, 'are'), (1000000, 'chilometri quadrati')))
    opz += '<optgroup label="Misure di una volta">' + ''.join(f'<option value="{m}">{h(n)}{"" if z.split(",")[0] in n else f" ({h(z)})"}</option>' for n, z, m in MISURE) + '</optgroup>'
    zone = [('Nord-ovest', 0, 8), ('Emilia-Romagna', 8, 16), ('Nord-est', 16, 22), ('Centro', 22, 26), ('Sud', 26, 34), ('Isole', 34, 41)]
    righe = [(f'{h(n)}<small>{h(z)}</small>', nu(m), nu(m / 1e4, 4), nu(1e4 / m, 2)) for n, z, m in MISURE]
    antiche = ''.join(f'<div><h3>{t}</h3>' + tabella(['Misura', 'Metri quadrati', 'Ettari', 'Quante in un ettaro'], righe[a:b]) + '</div>' for t, a, b in zone)
    return ('<form class="sv-conto" id="em"><p class="ct-es">Scrivi quanto è grande il terreno e in che misura.</p><div class="sv-campi"><label>Quanto?<input name="q" inputmode="decimal" autocomplete="off" value="1"></label><label>In che misura?<select name="u">' + opz + '</select></label></div>'
            '<div class="sv-esito si" aria-live="polite"><b class="sv-gr">10.000 m²</b></div></form>'
            '<script>document.addEventListener("DOMContentLoaded",function(){var f=document.getElementById("em"),r=f.querySelector(".sv-esito"),n=function(x,d){return x.toLocaleString("it-IT",{maximumFractionDigits:d,useGrouping:"always"})},l=function(a,b){return\'<div class="ct-l"><span>\'+a+"</span><b>"+b+"</b></div>"};'
            'function c(){var m=CONTI_F.numero(f.q.value)*f.u.value;if(!(m>0)){r.className="sv-esito";r.innerHTML="<p>Scrivi un numero, per esempio 2,5.</p>";return}r.className="sv-esito si";var h=Math.floor(m/1e4),a=Math.floor(m%1e4/100),z=Math.round(m%100);if(z>99){z=0;a++}'
            'r.innerHTML=\'<b class="sv-gr">\'+(+f.u.value===1?n(m/1e4,4)+" ettari":n(m,m<100?2:0)+" m²")+"</b>"+l("Ettari",n(m/1e4,4))+l("Metri quadrati",n(m,m<100?2:0))+l("Are",n(m/100,2))+l("Come sulla visura, ettari are centiare",h+"."+String(a).padStart(2,"0")+"."+String(z).padStart(2,"0"))}'
            'f.addEventListener("input",c);f.addEventListener("submit",function(e){e.preventDefault()});c()})</script>'
            + tab('Da ettari a metri quadrati', ['Ettari', 'Metri quadrati', 'Un quadrato con il lato di'], [(nu(x, 2), nu(x * 1e4), f'{nu(math.sqrt(x * 1e4))} metri') for x in (.1, .25, .5, 1, 2, 5, 10)], 'Per farti un’idea: un campo da calcio di 105 metri per 68 è circa 0,7 ettari. In un ettaro ce ne sta uno e avanza spazio.')
            + prosa(('Ettari, are e centiare', ['Un <strong>ettaro</strong> (ha) sono 10.000 metri quadrati: un quadrato di 100 metri per lato.', 'Un’<strong>ara</strong> (a) sono 100 metri quadrati. In un ettaro ce ne sono 100.', 'Una <strong>centiara</strong> (ca) è 1 metro quadrato.']),
                    ('Come si legge la visura catastale', 'Sulla visura la superficie è scritta in tre numeri: ettari, are e centiare. Per esempio 0.45.30 vuol dire 0 ettari, 45 are e 30 centiare: 4.530 metri quadrati.'))
            + f'<section id="misure-antiche"><h2>Le misure di una volta</h2><p class="sv-dopo">Prima del metro ogni città aveva la sua. In tanti paesi si usano ancora per parlare di terra. Qui ci sono quelle dei capoluoghi: poco lontano potevano essere diverse, quindi chiedi sempre a chi vende quanti metri quadrati sono.</p><div class="em-a">{antiche}</div></section>'
            + app('Non sai quanto è grande?', 'Cammina lungo i bordi con il telefono in mano: Filo Verde ti dice ettari, metri quadrati e la tua misura di una volta. Gratis.', '#misura', 'Misura camminando')
            + prosa(('Per atti, contratti e confini', 'Valgono solo il catasto e il rilievo di un tecnico. Questi conti servono per farsi un’idea, seminare, concimare e trattare.')), ['tav', 'wmi', 'bak'])


def eron(a, b, c):
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))


def terreno():
    es = eron(80, 45, 92) + eron(78, 50, 92)
    return (conto('lati', 'Hai le misure dei lati?') + nota('lati')
            + app('Non hai le misure?', 'Vai al primo angolo del campo, apri Filo Verde e fai il giro a piedi. L’area compare mentre cammini. Gratis, senza registrazione.', '#misura', 'Misura camminando')
            + prosa(('Come si fa con i passi', ['Segna 20 metri a terra con un metro o con una corda.', 'Percorrili al tuo passo normale e conta i passi. Dividi 20 per il numero di passi: è la lunghezza del tuo passo.', 'Cammina lungo ogni lato, conta i passi e moltiplica.']),
                    ('I conti, forma per forma', ['<strong>Rettangolo:</strong> lunghezza per larghezza. 80 metri per 45 fanno 3.600 metri quadrati.', '<strong>Triangolo:</strong> bastano i tre lati, non serve l’altezza. Il conto lo fa la formula di Erone.', f'<strong>Quattro lati diversi:</strong> misura anche una diagonale, cioè la linea da un angolo a quello opposto. Il terreno diventa due triangoli e si sommano. Con lati di 80, 45, 78 e 50 metri e diagonale di 92 sono {nu(es)} metri quadrati.', '<strong>Tanti angoli:</strong> dividilo in triangoli e somma.']),
                    ('Quanto è preciso il telefono', 'All’aperto un telefono sbaglia di qualche metro. Su un ettaro conta poco. Su un orto di 20 metri per 25 conta molto: tre metri in più per lato bastano per sbagliare di oltre un quarto. Per i pezzi piccoli usa il metro.'),
                    ('Se il terreno è in pendenza', f'Il catasto misura il terreno come se fosse piano, visto dall’alto. I metri che percorri in salita sono di più: con una pendenza del 20% circa {nu((math.sqrt(1.04) - 1) * 100)} in più ogni 100, con il 40% quasi {nu((math.sqrt(1.16) - 1) * 100)}. Per seme e concime conta quello che lavori davvero, per le domande conta il catasto.'),
                    ('Poi ti serve in ettari', 'Dividi i metri quadrati per 10.000. Oppure usa la <a href="ettari-metri-quadri.html">conversione tra ettari, are e misure di una volta</a>.')), ['tav'])


# ---------- Campo ----------
def botte():
    return (conto('botte') + nota('botte') + '' + conto('taratura', 'Non sai quanti litri dà la tua macchina?') + nota('taratura')
            + prosa(('Come si misura in campo', ['Metti acqua pulita e porta la pompa alla pressione che usi di solito.', '<strong>L’ugello:</strong> raccogli l’acqua di un ugello per un minuto in una brocca graduata. Ripeti per tutti.', '<strong>La velocità:</strong> segna 100 metri nel campo, con la botte mezza piena e la marcia di lavoro, e conta i secondi.', '<strong>La larghezza:</strong> in vigna e nel frutteto è la distanza tra le file. Con la barra è la larghezza che copri a ogni passata.']),
                    ('L’errore più comune', 'Ridurre l’acqua e lasciare la stessa quantità di prodotto ogni 100 litri. Un esempio: 200 grammi ogni 100 litri, pensati per 1.000 litri per ettaro, sono 2 chili per ettaro. Se passi a 400 litri e lasci 200 grammi ogni 100, ne dai solo 800 grammi. Quando l’etichetta scrive anche la dose per ettaro, con poca acqua conta quella.'))
            + tab('Quanta acqua per ettaro', ['Coltura', 'Volume massimo, litri per ettaro'], [('Vite a parete', '1.200–1.500'), ('Olivo fino a 12 anni', '800'), ('Olivo oltre 12 anni', '1.000–1.400'), ('Melo, pero e pesco a palmetta', '1.200–1.800'), ('Ciliegio, albicocco e susino', '1.200–2.000'), ('Kiwi', '1.000–1.500'), ('Noce', '1.500')],
                  'Sono i limiti della produzione integrata in Emilia-Romagna, con la pianta piena di foglie. A inizio stagione si scende almeno del 30%. Con macchine ben regolate se ne usa spesso molta meno: per gli alberi sotto i 500 litri si parla di volume basso.')
            + prosa(('Prima di riempire', ['Leggi l’etichetta: coltura, dose, numero massimo di trattamenti, giorni prima della raccolta.', 'Guarda <a href="quando-trattare-vento-pioggia.html">vento e pioggia delle prossime ore</a>.', 'Prepara solo quello che serve: il conto dell’ultimo pieno qui sopra serve a non avanzare niente.', 'Per i prodotti professionali serve il <a href="../guide/patentino-fitosanitario.html">patentino</a>.', 'Poi segna il trattamento: dal 1º gennaio 2027 il <a href="../guide/quaderno-di-campagna-digitale.html">registro è elettronico</a>.']))
            + app('Trattamento fatto? Si segna in dieci secondi', 'Filo Verde scrive il registro con tutti i campi della legge, conta i giorni prima della raccolta e scala il prodotto dal magazzino. Gratis.', '', 'Apri Filo Verde'), ['erv', 'jka', 'jkb'])


def eppo():
    gruppi = [('Vite e olivo', 'vite'), ('Frutta', 'frutta'), ('Agrumi', 'agrumi'), ('Orto', 'orto'), ('Cereali, legumi e altre colture da campo', 'cereali'), ('Foraggio', 'fieno'), ('Erbe e altre', 'fiori')]
    blocco = lambda t, g: (f'<div><h3>{t}</h3><div class="sv-num"><table><thead><tr><th scope="col">Coltura</th><th scope="col">Codice EPPO</th></tr></thead><tbody>'
                           + ''.join(f'<tr data-r="{html.escape(x)}"><td>{h(n)}</td><td><b>{e}</b></td></tr>' for n, e, c, x in sorted(COLTURE, key=lambda v: v[0].lower()) if c == g) + '</tbody></table></div></div>')
    return ('<form class="sv-conto" id="ep"><p class="ct-es">Scrivi il nome, come lo chiami tu.</p><div class="sv-campi"><label>Quale coltura?<input name="q" autocomplete="off" autocapitalize="off" value="vigna"></label></div><div class="sv-esito si" aria-live="polite"><b class="sv-gr">VITVI</b></div></form>'
            '<script>document.addEventListener("DOMContentLoaded",function(){var f=document.getElementById("ep"),r=f.querySelector(".sv-esito"),T=[].map.call(document.querySelectorAll("#elenco-eppo tr[data-r]"),function(x){return{n:x.cells[0].textContent,e:x.cells[1].textContent,r:new RegExp(x.dataset.r)}}),'
            'p=function(t){return t.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").trim()};'
            'function c(){var q=p(f.q.value),v=q.length<2?[]:T.filter(function(x){return x.r.test(q)||p(x.n).indexOf(q)===0}).slice(0,6);r.className="sv-esito"+(v.length?" si":"");'
            'r.innerHTML=v.length?(v.length===1?\'<b class="sv-gr">\'+v[0].e+"</b><p>"+v[0].n+"</p>":v.map(function(x){return\'<div class="ct-l"><span>\'+x.n+"</span><b>"+x.e+"</b></div>"}).join("")):"<p>"+(q.length<2?"Scrivi una coltura, per esempio pesco o grano duro.":"Qui non c’è. Cercala con il nome latino nella banca dati EPPO.")+"</p>"}'
            'f.addEventListener("input",c);f.addEventListener("submit",function(e){e.preventDefault()});c()})</script>'
            + app('In Filo Verde la sigla si mette da sola', 'Scrivi «pesche» o «grano duro» e il registro dei trattamenti ha già il codice giusto. Ti dice anche se manca un altro dato. Gratis.', '#controllo', 'Apri il registro')
            + f'<section id="elenco-eppo"><h2>L’elenco, dalla vite al grano</h2><p class="sv-dopo">Sono {len(COLTURE)} colture. I cereali e la colza hanno il codice di quelli seminati in autunno, i più comuni in Italia: per una semina di primavera il codice cambia.</p><div class="em-a">' + ''.join(blocco(t, g) for t, g in gruppi) + '</div></section>'
            + prosa(('Cos’è un codice EPPO', 'È una sigla uguale in tutta Europa. Mais, granturco e granone sono la stessa pianta, ma un programma non lo sa: legge ZEAMX e non sbaglia. Le sigle le assegna l’EPPO, l’organizzazione che si occupa della protezione delle piante in Europa e nel Mediterraneo.'),
                    ('Quando serve', 'Dal 1° gennaio 2027 il registro dei trattamenti va tenuto in formato elettronico. Per ogni trattamento la coltura si scrive con il suo codice EPPO, quando esiste. Cosa serve ancora lo spiega la guida al <a href="../guide/quaderno-di-campagna-digitale.html">quaderno di campagna digitale</a>.'),
                    ('Serve anche il codice della malattia?', 'No. Il regolamento chiede il codice per la coltura. L’avversità, per esempio peronospora o mosca dell’olivo, si scrive con il suo nome.'),
                    ('La mia coltura non c’è', 'Cercala nella <a href="https://gd.eppo.int/" rel="noopener">banca dati EPPO</a> con il nome latino. Se hai un dubbio chiedi al CAA quale codice usano per il tuo fascicolo aziendale.')), ['epp', 'epu', 'r23'])


def concime():
    T = [('Urea', 'Azoto', '45–46', 46), ('Nitrato ammonico', 'Azoto', '20–35', 26), ('Solfato ammonico', 'Azoto', '20–21', 21), ('Nitrato di calcio', 'Azoto', '15', 15), ('Perfosfato semplice', 'Fosforo', '18–20', 19), ('Perfosfato triplo', 'Fosforo', '46–48', 46), ('Solfato di potassio', 'Potassio', '50–52', 50)]
    return (conto('concime') + nota('concime')
            + tab('Quanti chili per dare 10 unità', ['Concime', 'Cosa porta', 'Titolo, %', 'Chili per 10 unità'], [(n, c, t, f'{nu(1000 / x)}{" (con titolo 26)" if x == 26 else ""}') for n, c, t, x in T], 'Il titolo è il numero scritto sul sacco. Cambia da un prodotto all’altro: guarda il tuo.')
            + prosa(('Cosa sono le unità', 'Una unità è un chilo di azoto, di fosforo (P₂O₅) o di potassio (K₂O). Il piano di concimazione parla in unità perché i concimi sono diversi: 60 unità di azoto sono 130 chili di urea oppure 231 di nitrato ammonico al 26%.'),
                    ('Il conto a mano', 'Dividi le unità per il titolo e moltiplica per 100. Esempio: 60 unità con un concime al 26% fanno 60 diviso 26 per 100, cioè 231 chili per ettaro.'),
                    ('I tre numeri sul sacco', 'In un concime 15-5-20 il primo è l’azoto, il secondo il fosforo, il terzo il potassio. Cento chili portano 15, 5 e 20 unità. Fai il conto su quello che ti serve di più, poi guarda quanto dai degli altri due.'))
            + tab('Quanto azoto per ettaro', ['Coltura', 'Unità di azoto', 'Con una resa di'], [('Olivo', '70', '30–50 quintali'), ('Vite da vino', '50', '80–120 quintali'), ('Uva da tavola', '90', '200–300 quintali'), ('Pesco', '100', '200–300 quintali'), ('Melo', '80', '320–480 quintali'), ('Albicocco', '75', '100–160 quintali'), ('Ciliegio', '70', '70–110 quintali'), ('Nocciolo', '75', '15–20 quintali'), ('Noce', '110', '30–45 quintali'), ('Kiwi', '120', '200–300 quintali'),
                  ('Grano duro', '110', ''), ('Grano tenero', '140–160', ''), ('Orzo', '125', ''), ('Mais', '150', ''), ('Avena', '60', ''), ('Farro', '40', '')],
                  'Sono le dosi di riferimento della produzione integrata in Toscana, per una resa normale. Si alzano o si abbassano con l’analisi del terreno, la resa e il letame dato: decide il tecnico.')
            + prosa(('Per non buttare via soldi', ['Fai analizzare il terreno ogni quattro o cinque anni: fosforo e potassio spesso ci sono già.', 'Dividi l’azoto in due o tre volte. La pioggia lo porta via.', 'Non darlo prima di un temporale e non darlo a terreno gelato.', 'Conta anche il letame. Nelle zone vulnerabili ai nitrati quello degli animali non può superare 170 chili di azoto per ettaro in un anno.']))
            + app('Segna quanto ne dai', 'Filo Verde tiene il conto di ogni campo, scala i sacchi dal magazzino e ti dice quanto ti costa un chilo di raccolto. Gratis.', '', 'Apri Filo Verde'), ['raz', 'rfp', 'toa', 'toe', 'nit'])


def seme():
    D, P = (300, 350, 400, 450), (35, 40, 45, 50, 55)
    return (conto('semina') + nota('semina')
            + tab('Quanti semi per metro quadrato', ['Cereale', 'Semi per m²', 'Chili per ettaro, con semi da 45 grammi per mille'], [(n, f'{a}–{b}', f'{nu(a * 45 / 90)}–{nu(b * 45 / 90)}') for n, a, b in (('Grano duro', 350, 400), ('Grano tenero', 400, 450), ('Orzo', 350, 400), ('Avena', 250, 300))], 'I semi per metro quadrato sono quelli consigliati dalla Regione Marche. I chili sono calcolati con 90 semi su 100 che nascono.')
            + tab('La tabella dei chili per ettaro', ['Mille semi pesano'] + [f'{d} al m²' for d in D], [(f'{p} grammi', *(nu(d * p / 90) for d in D)) for p in P], 'Con 90 semi su 100 che nascono. Con 80 su 100 aggiungi un ottavo.')
            + prosa(('Perché non basta dire «due quintali»', 'Perché i semi non sono tutti uguali. Con lo stesso numero di piante, un grano con i semi piccoli ne chiede 150 chili per ettaro e uno con i semi grossi più di 200. Seminare troppo costa e fa piante fitte, che si allettano e si ammalano di più.'),
                    ('Dove trovo il peso di mille semi', 'È scritto sul cartellino del sacco. Se usi seme tuo, conta 500 semi, pesali con una bilancia da cucina precisa e moltiplica per due.'),
                    ('Quanti ne nascono', 'Sul cartellino trovi la germinabilità. Con il seme tuo prova prima: metti 100 semi su carta bagnata, al caldo, e conta quelli germogliati dopo una settimana.'),
                    ('La formula', 'Semi per metro quadrato per peso di mille semi, diviso per la percentuale che nasce. Esempio: 350 per 45, diviso 90, fa 175 chili per ettaro.'),
                    ('Quando seminarne di più', ['Se semini tardi: la pianta ha meno tempo per accestire, cioè per fare più spighe.', 'Se la terra è a zolle o molto secca.', 'Se semini a spaglio invece che in file.']))
            + app('Tieni la storia di ogni campo', 'Filo Verde ricorda cosa hai seminato, quando, quanto hai raccolto e quanto hai speso. Gratis, senza registrazione.', '', 'Apri Filo Verde'), ['mdu', 'mte', 'mor', 'mtr'])


def sesti():
    S = [('Olivo, sesto largo', '5×5 – 7×7', '200–400'), ('Olivo in zone aride, senza acqua', '8×8 – 10×10', '100–150'), ('Olivo a siepe', '3,5–4,5 × 1,2–2', '1.100–2.500'), ('Vite a Guyot', '1,2–2 × 1–1,5', '2.800–8.000'), ('Vite a cordone speronato', '2–3 × 1,5–2', '1.600–3.000'), ('Uva da tavola', 'circa 2,8×2,8', '1.100–1.500'),
         ('Nocciolo', '5×5 – 5×3', '400–660'), ('Mandorlo', '6×6 – 5×5', '250–450'), ('Pistacchio', '6×6 – 8×9', '140–280'), ('Arancio e limone', 'secondo la varietà', '400–625'), ('Pesco', '5×3 – 5×2,5', '670–800'), ('Melograno', '6×3,5', 'circa 480'), ('Avocado', '10×10 – 6×4', '100–420'), ('Mango', '5×5 – 4×2,5', '400–1.000')]
    return (conto('piante') + nota('piante')
            + tab('I sesti più usati', ['Coltura', 'Distanze in metri', 'Piante per ettaro'], S, 'Prima la distanza tra le file, poi quella sulla fila. Sono intervalli indicativi: contano portinnesto, terra, acqua e macchine.')
            + prosa(('Il conto a mano', 'Moltiplica le due distanze e dividi 10.000 per il risultato. Esempio: 5 metri per 4 fanno 20 metri quadrati per pianta. 10.000 diviso 20 fa 500 piante.'),
                    ('Quadrato, rettangolo o quinconce', ['<strong>Quadrato:</strong> stessa distanza in ogni verso. Si passa con il trattore da tutte le parti.', '<strong>Rettangolo:</strong> file larghe per le macchine, piante più vicine sulla fila. È il più usato oggi.', '<strong>Quinconce o settonce:</strong> ogni pianta sta alla stessa distanza da tutte quelle vicine, come in un triangolo. A parità di distanza ne entrano circa 15 in più ogni 100.']),
                    ('Prima di comprare le piante', ['Togli le capezzagne: per girare con il trattore servono di solito alcuni metri in testa a ogni fila.', 'Misura il trattore con l’attrezzo più largo e aggiungi lo spazio della chioma adulta.', 'Pensa all’acqua: più piante vuol dire più acqua, soprattutto i primi anni.', 'Compra qualche pianta in più, per sostituire quelle che non attecchiscono.', 'Per vite e alcune altre colture servono autorizzazioni: chiedi al CAA prima di ordinare.']))
            + app('Hai già le piante in terra?', 'Scrivi il campo in Filo Verde: ti dice quanta acqua serve, quando si pota e quando puoi raccogliere. Gratis.', '', 'Apri Filo Verde')
            + prosa(('Non sai quanto è grande il terreno?', 'Qui trovi come <a href="misurare-un-terreno.html">misurarlo dai lati o camminando</a>.')), ['aol', 'rvi', 'sic'])


def pioggia():
    return (conto('pioggia') + nota('pioggia')
            + tab('La tabella', ['Pioggia', 'Su 1 m²', 'Su un orto di 100 m²', 'Su un ettaro'], [(f'{x} mm', f'{x} {"litro" if x == 1 else "litri"}', f'{nu(x * 100)} litri', f'{nu(x * 10)} metri cubi') for x in (1, 5, 10, 15, 20, 30, 50, 100)], 'Un metro cubo sono 1.000 litri.')
            + prosa(('Perché proprio un litro', 'Un millimetro d’acqua su un metro quadrato riempie un velo alto un millimetro. Il suo volume è un litro esatto. Per questo la pioggia si misura in millimetri: lo stesso numero va bene per un vaso e per un campo.'),
                    ('Come si misura da soli', ['Usa un pluviometro o un barattolo con le pareti dritte, non a imbuto.', 'Mettilo all’aperto, lontano da muri e alberi, a circa un metro da terra.', 'Dopo la pioggia infila un righello: i millimetri d’acqua sono i millimetri di pioggia.', 'Svuotalo ogni volta, prima che l’acqua evapori.']),
                    ('Quanta acqua raccogli dal tetto', 'Moltiplica i millimetri per i metri quadrati del tetto, visti in pianta. Con 20 millimetri su 80 metri quadrati arrivano fino a 1.600 litri. Una parte si perde nelle grondaie e con i primi minuti di pioggia, che è meglio non raccogliere.'),
                    ('Dopo la pioggia devo ancora irrigare?', 'Una pioggia leggera bagna solo la superficie e in estate evapora in poche ore. Scava con le mani a dieci centimetri: se lì la terra è asciutta, la pioggia non è bastata.'))
            + app('Quanta acqua manca al tuo campo?', 'Filo Verde guarda caldo e pioggia degli ultimi giorni e ti dice i litri per ogni pianta. Poi calcola quanto tenere aperto l’impianto. Gratis.', '', 'Apri Filo Verde'), ['imm'])


# ---------- Cantina e dispensa ----------
SCALA = [(10, 40, 84.9), (12, 48.4, 106.8), (13, 52.6, 117.6), (14, 56.8, 129), (15, 61.1, 138.9), (16, 65.4, 150.5), (17, 69.8, 162.2), (18, 74.1, 172.2), (19, 78.5, 183.5), (20, 83, 195.3), (21, 87.5, 206.7), (22, 92, 217.6), (23, 96.5, 228.5), (24, 101.1, 240.1),
         (25, 105.7, 253), (26, 110.3, 263), (27, 115, 274.8), (28, 119.7, 287.3), (29, 124.4, 297.5), (30, 129.2, 310.1), (32, 138.9, 334.5)]   # la stessa tabella di conti.js


def mosto_da(babo):
    oe = babo * (4.54 + .022 * babo)
    i = next(i for i, r in enumerate(SCALA) if r[1] >= oe)
    p, q = SCALA[i - 1], SCALA[i]
    k = (oe - p[1]) / (q[1] - p[1])
    z = p[2] + (q[2] - p[2]) * k
    return p[0] + (q[0] - p[0]) * k, oe, z, z / 18, z / 16.83


def babo():
    righe = [(str(b), nu(x, 1), nu(oe), nu(z), f'{nu(a, 1)}–{nu(c, 1)}%') for b in range(14, 25) for x, oe, z, a, c in (mosto_da(b),)]
    return (conto('mosto') + nota('mosto')
            + tab('Da Babo ad alcol', ['Babo', 'Brix', 'Oechsle', 'Zuccheri, g/l', 'Alcol probabile'], righe, 'L’alcol è un intervallo perché i lieviti non lavorano tutti allo stesso modo: per ogni grado servono tra 16,8 e 18 grammi di zucchero al litro.')
            + prosa(('Cosa sono i gradi Babo', 'Dicono quanti chili di zucchero ci sono in 100 chili di mosto. È la scala usata nelle cantine italiane. Diciotto gradi Babo sono circa 18 chili di zucchero ogni 100 di mosto.'),
                    ('Babo, Brix e Oechsle', ['<strong>Brix:</strong> lo segna il rifrattometro, quello con una goccia di succo. Conta tutto quello che è sciolto, non solo lo zucchero, quindi il numero è più alto.', '<strong>Oechsle:</strong> dice quanto il mosto pesa più dell’acqua. Ottanta gradi vuol dire 1,080 chili per litro. È usato in Germania, in Svizzera e in Alto Adige.']),
                    ('Come misurare bene', ['Prendi acini da tante viti: al sole e all’ombra, in alto e in basso, da tutti e due i lati della fila.', 'Schiacciali tutti insieme e filtra il succo.', 'Guarda la temperatura scritta sullo strumento, di solito 15 o 17,5 gradi. Se il mosto è più caldo il mostimetro segna meno: a 20 gradi circa mezzo grado Babo in meno.', 'Rifai la misura ogni pochi giorni, sempre alla stessa ora. Conta come sale, più del numero di oggi.']),
                    ('Basta lo zucchero per vendemmiare?', 'No. Guarda anche l’acidità, il colore dei semi e il sapore della buccia. E la salute dell’uva: se i grappoli cominciano a marcire, due gradi in più non valgono l’attesa.'))
            + app('Dall’uva alla bottiglia', 'In Filo Verde segni la vendemmia, i lotti e le bottiglie, e sai sempre da quale vigna arriva ogni vino. Gratis.', '#laboratorio', 'Apri il laboratorio'), ['laf', 'wei', 'rzu'])


def salamoia():
    return (conto('salamoia') + nota('salamoia')
            + tab('Quanto sale per ogni litro d’acqua', ['Salamoia al', 'Sale per litro d’acqua', 'Per 5 litri'], [(f'{p}%', f'{nu(1000 * p / (100 - p))} grammi', f'{nu(5 * p / (100 - p), 2)} kg') for p in (5, 6, 8, 10, 12, 15, 18, 20)], 'La percentuale è calcolata sul peso della salamoia finita, acqua e sale insieme. Per questo al 10% servono 111 grammi per litro e non 100.')
            + '<section class="sv-cause"><h2>Quanto deve essere salata</h2><article><p class="sv-se">Verdure in salamoia, fatte in casa</p><div><h3>Almeno 100 grammi per litro</h3><p>È la quantità indicata nelle regole sulle conserve domestiche per evitare il botulino. Sotto questa soglia non sei al sicuro.</p></div></article>'
            '<article><p class="sv-se">Olive in salamoia, da vendere</p><div><h3>Almeno il 6% di sale, e acide</h3><p>È la norma internazionale per le olive al naturale: sale non sotto il 6% e pH non sopra 4,3. Per quelle trattate con la soda sale non sotto il 5% e pH non sopra 4,0. L’acidità la fa la fermentazione: il sale da solo non basta, e il pH va misurato.</p></div></article>'
            '<article><p class="sv-se">Olive nere in acqua, senza sale</p><div><h3>Da non fare</h3><p>In Italia sono tra le conserve di casa che hanno causato più casi di botulino.</p></div></article></section>'
            + prosa(('Come si prepara', ['Pesa il sale con la bilancia. I cucchiai ingannano: il sale fino e quello grosso non pesano uguale.', 'Scioglilo nell’acqua e porta a bollore. Lascia raffreddare prima di versarla.', 'Copri tutto: quello che resta fuori dall’acqua si rovina.', 'Usa contenitori puliti di vetro o adatti agli alimenti, mai metallo.', 'Controlla dopo qualche giorno: le verdure rilasciano acqua e la salamoia diventa più debole.']),
                    ('Quando buttare tutto', 'Se il coperchio è gonfio, se il liquido schizza o l’odore è strano non assaggiare: getta tutto. Il botulino a volte non si vede e non si sente.'),
                    ('Se le vendi', 'Sale e pH vanno scritti nel piano di autocontrollo e controllati a ogni lotto. Da dove cominciare lo spiegano le guide <a href="../guide/haccp-piccoli-produttori.html">HACCP per piccoli produttori</a> ed <a href="../guide/etichetta-prodotti-alimentari-piccoli-produttori.html">etichetta dei prodotti alimentari</a>.'))
            + app('Il lotto e l’etichetta, già pronti', 'Filo Verde scrive il lotto, segna pH e temperature dei frigoriferi e prepara l’etichetta con gli allergeni in evidenza. Gratis.', '#laboratorio', 'Apri il laboratorio'), ['fat', 'acz', 'coi'])


# ---------- Scadenze ----------
CHI = {'c': 'Campi', 'v': 'Vino', 'o': 'Olio', 's': 'Stalla', 'a': 'Api', 'd': 'Dipendenti', 't': 'Trattori'}
# giorno, giorno di fine se dura, titolo, testo, chi riguarda, fonte
SCADENZE = [
    ('2027-01-01', '', 'Registro dei trattamenti in formato elettronico', 'I trattamenti si segnano in un file, non più solo sulla carta. Chi li scrive prima su un quaderno ha 30 giorni per ricopiarli. <a href="../guide/quaderno-di-campagna-digitale.html">Cosa cambia e per chi</a>.', 'cv o', ''),
    ('2027-01-15', '', 'Dichiarazioni di vendemmia e di produzione 2026', 'Tutte e due, dopo il rinvio di quest’anno. Con meno di 1.000 metri quadrati di vigna e vino solo per casa di solito non serve: chiedi al CAA.', 'v', 'ven'),
    ('2027-01-15', '', 'Danni del 2026 da gelo, brina e siccità', 'Ultimo giorno per la denuncia al fondo AgriCat. Per le alluvioni hai 60 giorni dal danno, e comunque non oltre questa data.', 'cvo', 'agr'),
    ('2027-01-18', '', 'Contributi INPS, quarta rata del 2026', 'Per coltivatori diretti e imprenditori agricoli professionali.', '', 'ina'),
    ('2027-03-16', '', 'Contributi INPS degli operai, da luglio a settembre 2026', 'Il terzo trimestre di chi ha avuto operai agricoli.', 'd', 'ino'),
    ('2027-05-15', '', 'Domanda PAC', 'Si fa con il CAA, salvo rinvii. Prima aggiorna il fascicolo: affitti, colture, animali.', 'cvos', 'pac'),
    ('2027-06-16', '', 'Contributi INPS degli operai, da ottobre a dicembre 2026', 'Il quarto trimestre di chi ha avuto operai agricoli.', 'd', 'ino'),
    ('2027-06-30', '', 'Gasolio agricolo: quanto ne hai usato', 'Solo se hai l’assegnazione UMA. In qualche regione la data è diversa.', 'cvost', 'uma'),
    ('2027-07-16', '', 'Contributi INPS, prima rata del 2027', 'Coltivatori diretti e imprenditori agricoli professionali. La data segue quella degli anni scorsi: l’INPS la conferma prima dell’estate.', '', 'ina'),
    ('2027-09-10', '', 'Giacenza di vino e mosto', 'Quanto ne avevi in cantina il 31 luglio.', 'v', 'gia'),
    ('2027-09-16', '', 'Contributi INPS, seconda rata del 2027', 'Coltivatori diretti e imprenditori agricoli professionali. Nello stesso giorno si paga il primo trimestre degli operai.', 'd', 'ino'),
    ('2027-11-01', '2027-12-31', 'Censimento degli alveari', 'Si fa ogni anno in Banca dati nazionale, anche con un solo alveare. Chi non lo fa rischia una multa fino a 4.000 euro.', 'a', 'alv'),
    ('2027-11-16', '', 'Contributi INPS, terza rata del 2027', 'Coltivatori diretti e imprenditori agricoli professionali.', '', 'ina'),
    ('2027-11-30', '', 'Dichiarazione di vendemmia 2027', 'È la data normale. Negli ultimi anni è stata spesso rinviata.', 'v', 'pro'),
    ('2027-12-15', '', 'Dichiarazione di produzione del vino 2027', 'Quanto vino e mosto hai fatto con l’ultima vendemmia.', 'v', 'pro'),
    ('2027-12-16', '', 'Contributi INPS degli operai, da aprile a giugno 2027', 'Il secondo trimestre di chi ha avuto operai agricoli.', 'd', 'ino'),
    ('2027-12-31', '', 'Revisione di trattori e macchine del 1984–1996', 'Per quelle fino al 1983 il termine è il 31 dicembre 2026, dal 1997 al 2023 il 31 dicembre 2028. È già stata rinviata molte volte: chiedi conferma prima di muoverti.', 't', 'rev')]


def scadenze():
    voci, mese = '', -1
    for g, fine, t, x, chi, fo in SCADENZE:
        d = dt.date.fromisoformat(g)
        chi = ''.join(chi.split())
        if d.month != mese:
            voci += ('</div></section>' if voci else '') + f'<section class="sc-m"><h2>{MESI[d.month - 1].capitalize()}</h2><div>'
            mese = d.month
        quando = f'<b>{d.day}</b><span>{MESI[d.month - 1][:3]}</span>' if not fine else f'<b>{d.day}</b><span>{MESI[d.month - 1][:3]} – {int(fine[8:])} {MESI[int(fine[5:7]) - 1][:3]}</span>'
        voci += (f'<article data-m="{chi or "*"}"><p class="sc-g"><time datetime="{g}">{quando}</time></p><div><h3>{t}</h3><p>{x}</p><p class="sc-c">' + ' '.join(f'<span>{CHI[c]}</span>' for c in chi)
                 + ('<span>Tutti</span>' if not chi else '') + (f' <a href="{html.escape(F[fo][1])}" rel="noopener">Fonte</a>' if fo else '') + '</p></div></article>')
    voci += '</div></section>'
    filtri = '<div class="sv-filtri" id="sc-f" role="group" aria-label="Cosa produci?"><button type="button" aria-pressed="true" data-k="">Tutte</button>' + ''.join(f'<button type="button" aria-pressed="false" data-k="{k}">{n}</button>' for k, n in CHI.items()) + '</div>'
    js = ('<script>(function(){var f=document.getElementById("sc-f");f.onclick=function(e){var b=e.target.closest("button");if(!b)return;f.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});'
          'document.querySelectorAll("#sc article").forEach(function(a){var m=a.dataset.m;a.hidden=!(!b.dataset.k||m==="*"||m.indexOf(b.dataset.k)>-1)});document.querySelectorAll("#sc .sc-m").forEach(function(s){s.hidden=!s.querySelector("article:not([hidden])")})};'
          'var o=new Date(),k=o.getFullYear()+"-"+String(o.getMonth()+1).padStart(2,"0")+"-"+String(o.getDate()).padStart(2,"0");document.querySelectorAll("#sc article").forEach(function(a){var t=a.querySelectorAll("time")[0].getAttribute("datetime");if(t<k&&a.dataset.m!=="a")a.classList.add("sc-p")})})()</script>')
    return (f'<section><p class="sv-due-b"><a class="btn" href="calendari/scadenze-{ANNO}.ics" download>Mettile nel calendario del telefono</a><a href="{APP}#scadenze">Fattele ricordare da Filo Verde</a></p>{filtri}</section><div id="sc">{voci}</div>' + js
            + '<section class="sv-cause"><h2>Quelle che partono da quando fai qualcosa</h2>'
            + ''.join(f'<article><p class="sv-se">{a}</p><div><h3>{b}</h3><p>{c}</p></div></article>' for a, b, c in (
                ('Hai fatto un trattamento', 'Entro 30 giorni nel registro', 'E comunque prima di raccogliere. Meglio lo stesso giorno: dopo una settimana ci si dimentica la dose.'),
                ('È nato un vitello', 'Marca entro 20 giorni', 'Agnelli e capretti entro sei mesi, suinetti entro 70 giorni, e sempre prima che lascino l’azienda. La marca si registra in Banca dati nazionale entro 7 giorni. Anche morti e spostamenti si comunicano entro 7 giorni, un furto entro 48 ore.'),
                ('Hai ritirato l’olio sfuso', 'Tre giorni lavorativi', 'Entrate e uscite si scrivono nel registro SIAN. Chi fa meno di 700 chili d’olio in una campagna ha tempo fino al 10 del mese dopo.'),
                ('Hai preso il patentino', 'Vale 5 anni', 'Il rinnovo si prepara qualche mese prima. <a href="../guide/patentino-fitosanitario.html">Come si prende e come si rinnova</a>.'),
                ('Hai fatto controllare l’irroratrice', 'Vale 3 anni', 'Conserva l’attestato con il registro dei trattamenti.'))) + '</section>'
            + app('Non tenerle a mente', 'In Filo Verde scegli cosa produci e vedi solo le scadenze che ti riguardano, insieme a patentino, assicurazione e revisione. Ti avvisa prima, sul telefono. Gratis.', '#scadenze', 'Apri le scadenze')
            + prosa(('Prima di fidarti di una data', f'Le abbiamo controllate il {CONTROLLO}. Proroghe e regole regionali possono cambiarle: chiedi conferma al CAA o al consulente. Le scadenze fiscali non sono qui: le segue il commercialista. Filo Verde è un progetto privato di Filo Corto: non rappresenta nessun ente pubblico.')), ['r23', 'r25', 'uvi', 'ugi', 'upa', 'uin', 'ual', 'uol', 'ven', 'agr', 'ina', 'ino', 'pac', 'uma', 'gia', 'pro', 'alv', 'rev', 'bdn', 'oli'])


# ---------- Tutti gli strumenti ----------
ALTRI = {   # pagine di altri moduli, nello stesso elenco
    'Campo': [('quando-trattare-vento-pioggia.html', 'Posso trattare oggi?', 'Vento e pioggia ora per ora, dove sei'), ('campo-dal-satellite.html', 'Il campo dal satellite', 'Una foto di pochi giorni fa e la mappa del vigore')],
    'Cantina e dispensa': [('../guide/quante-olive-per-un-litro-di-olio.html', 'Quante olive per un litro di olio', 'La resa e il calcolo del frantoio')],
    'Stalla': [('calcolo-parto-animali.html', 'Quando partorisce?', 'Mucca, pecora, capra, scrofa, coniglia, cavalla'), ('caldo-in-stalla-thi.html', 'Fa troppo caldo in stalla?', 'Il THI, con temperatura e umidità')],
    'Calendari': [('cosa-piantare.html', 'Cosa piantare', 'Venticinque ortaggi, mese per mese'), ('quando-potare.html', 'Quando potare', 'La tabella, pianta per pianta')]}
GRUPPI = ('Campo', 'Terreno', 'Cantina e dispensa', 'Stalla', 'Calendari')


def elenco(g, salta=''):
    return [(f + '.html', p['h1'], p['breve'].rstrip('.')) for f, p in PAGINE.items() if p['g'] == g and f != salta] + ALTRI.get(g, [])


def righe(l):
    return ''.join(f'<a href="{u}"><b>{h(t)}</b><span>{h(s)}</span></a>' for u, t, s in l)


def vicino(*f):
    """Collegamenti a queste pagine da mettere altrove"""
    return righe([(x + '.html', PAGINE[x]['h1'], PAGINE[x]['breve'].rstrip('.')) for x in f])


def scelti():
    """Gli strumenti da mettere in vista nella pagina iniziale e in quella dell'app: i più cercati, più due guide"""
    v = [ALTRI['Campo'][0], ALTRI['Stalla'][0], ('../guide/quaderno-di-campagna-digitale.html', 'Quaderno di campagna digitale', 'Chi è obbligato dal 1° gennaio 2027'), ALTRI['Campo'][1]]
    return vicino('calendario-lunare', 'scadenze-agricole', 'ettari-metri-quadri', 'quanto-prodotto-nella-botte', 'codici-eppo-colture') + righe(v) + f'<a href="{TUTTI}.html"><b>Tutti i calcoli e i calendari</b><span>Concime, semina, piante per ettaro, gradi del mosto, salamoia, pioggia</span></a>'


def strumenti():
    return (''.join(f'<section><h2>{g}</h2><div class="sv-pota sv-due">{righe(elenco(g))}</div></section>' for g in GRUPPI)
            + app('Tutto questo, dentro una sola app', 'Filo Verde tiene insieme campi, animali, laboratorio, conti e scadenze, e la mattina ti dice cosa fare. Gratis, senza registrazione.', '', 'Comincia gratis'), [])


CORPI = {'calendario-lunare': luna, 'scadenze-agricole': scadenze, 'ettari-metri-quadri': ettari, 'misurare-un-terreno': terreno, 'quanto-prodotto-nella-botte': botte, 'quanto-concime-per-ettaro': concime, 'quanto-seme-per-ettaro': seme, 'codici-eppo-colture': eppo,
         'piante-per-ettaro': sesti, 'millimetri-di-pioggia-in-litri': pioggia, 'gradi-babo-alcol': babo, 'salamoia-quanto-sale': salamoia, TUTTI: strumenti}


def pagina(f):
    p, r = PAGINE[f], CORPI[f]()
    testa, corpo, fo, altro = r if len(r) == 4 else (capo(p['nome'], p['h1'], p['breve']).replace('sv-capo"', 'sv-capo ct-capo"', 1), *r, '')
    vicini = '' if f == TUTTI else f'<section><h2>Altri strumenti gratuiti</h2><div class="sv-pota sv-due">{righe(elenco(p["g"], f)[:5])}<a href="{TUTTI}.html"><b>Tutti i calcoli e i calendari</b><span>Campo, terreno, cantina, stalla</span></a></div></section>'
    # i numeri con il trattino in mezzo (350–400) restano su una riga
    corpo = re.sub(r'(?<=<td>)[^<]*', lambda m: re.sub(r'(?<=\d)–(?=\d)', '\u2060–\u2060', re.sub(r'^(\d+) (?=mm|litr)', '\\1\u00a0', m[0])), corpo)
    return (testa.replace(f'{piante.NOME}</a> / ', f'{piante.NOME}</a> / ' + ('' if f == TUTTI else f'<a href="{TUTTI}.html">{"Calendari" if p["g"] == "Calendari" else "Calcoli"}</a> / '), 1) + '<div class="wrap sv-c">' + corpo + vicini + piante.invia(p['h1'], f + '.html') + (fonti(fo, altro) if fo else '') + '</div><script src="conti.js?v=2" defer></script>' + piante.conta(f))


def voci():
    return [(f + '.html', p['h1'], p['parole'], '', []) for f, p in PAGINE.items()]


def ics(nome, eventi):
    """Un calendario da aprire con il telefono. eventi: (giorno, giorno di fine compreso, titolo, testo, giorni di avviso)"""
    def riga(t):   # le righe oltre 75 byte vanno spezzate
        b, v = t.encode(), []
        while len(b) > 73:
            n = 73
            while b[n] & 0xC0 == 0x80:
                n -= 1
            v.append(b[:n]); b = b[n:]
        return b'\r\n '.join([*v, b]).decode()
    esc = lambda t: html.unescape(t).replace('\\', '\\\\').replace(',', '\\,').replace(';', '\\;')
    r = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Filo Corto//Filo Verde//IT', 'CALSCALE:GREGORIAN', f'X-WR-CALNAME:{esc(nome)}']
    for i, (a, b, t, x, av) in enumerate(eventi):
        r += ['BEGIN:VEVENT', f'UID:{nome.lower().replace(" ", "-")}-{i}@ilfilocorto.it', 'DTSTAMP:20261226T080000Z', f'DTSTART;VALUE=DATE:{a:%Y%m%d}', f'DTEND;VALUE=DATE:{b + dt.timedelta(days=1):%Y%m%d}', f'SUMMARY:{esc(t)}', f'DESCRIPTION:{esc(x)}', 'TRANSP:TRANSPARENT']
        r += ['BEGIN:VALARM', 'ACTION:DISPLAY', f'DESCRIPTION:{esc(t)}', f'TRIGGER:-P{av}D', 'END:VALARM'] if av else []
        r += ['END:VEVENT']
    return '\r\n'.join(riga(x) for x in [*r, 'END:VCALENDAR', ''])


STILE_LUNA = ('/*CARATTERI*/@page{size:A4 landscape;margin:9mm}*{box-sizing:border-box;margin:0}body{font:9pt/1.35 A,sans-serif;color:#191d1a;-webkit-print-color-adjust:exact;print-color-adjust:exact}'
              'header{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:4mm}h1{font-size:27pt;line-height:1;letter-spacing:-.04em;font-weight:750}header span{font:800 14pt/1 M;letter-spacing:-.02em}'
              'table{width:100%;border-collapse:separate;border-spacing:.35mm;table-layout:fixed}th{width:21mm;text-align:left;font-size:10.5pt;font-weight:650;letter-spacing:-.01em}thead th{font-size:8pt;font-weight:500;width:auto}thead th:first-child{width:21mm}thead .o{width:20mm;text-align:right}'
              'td{height:12.3mm;padding:0;border:.25mm solid #b9cabd;border-radius:.8mm;text-align:center;vertical-align:middle;line-height:1.05}td.ca{background:#d8e6db}td.no,td.o{border:0}td b{display:block;font-size:9.5pt;font-weight:650}td i{font-style:normal;font-size:6.5pt;color:#4d5a52}'
              'td.do b{color:#b8440f}td svg{display:block;width:3.3mm;height:3.3mm;margin:.4mm auto 0}td.o{font-size:8.5pt;text-align:right}'
              'footer{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9mm;margin-top:3.5mm;font-size:8.6pt}footer b{display:flex;align-items:center;gap:2mm;font-size:10.5pt;margin-bottom:.6mm}footer i{display:inline-block;width:6mm;height:3.6mm;border:.25mm solid #b9cabd;border-radius:.8mm}'
              'footer i.ca{background:#d8e6db}footer svg{width:3.4mm;height:3.4mm}')


def foglio_luna():
    """L'anno intero su un foglio A4, da appendere: lo stampa strumenti/luna_pdf.cjs. Poco colore, per non finire l'inchiostro."""
    def tondo(f):
        return f'<svg viewBox="0 0 20 20"><circle cx="10" cy="10" r="8" fill="{"#fff" if f else "#12302b"}" stroke="#12302b" stroke-width="2"/></svg>'

    def giorno(m, g):
        try:
            d = dt.date(ANNO, m + 1, g)
        except ValueError:
            return '<td class="no"></td>'
        f = next((f for t, f in LUNE if t.date() == d and f % 2 == 0), None)
        return f'<td class="{"" if cresce(d) else "ca"}{" do" if d.weekday() == 6 else ""}"><b>{g}</b>{tondo(f) if f is not None else "<i>" + "LMMGVSD"[d.weekday()] + "</i>"}</td>'

    def ore(m, q):
        return '<br>'.join(f'{t.day} alle {t:%H:%M}' for t, f in LUNE if f == q and t.year == ANNO and t.month == m + 1)
    corpo = ''.join(f'<tr><th>{MESI[m].capitalize()}</th>{"".join(giorno(m, g) for g in range(1, 32))}<td class="o">{ore(m, 0)}</td><td class="o">{ore(m, 2)}</td></tr>' for m in range(12))
    return (f'<!DOCTYPE html><html lang="it"><meta charset="utf-8"><title>Calendario lunare {ANNO}</title><style>{STILE_LUNA}</style><header><h1>Calendario lunare {ANNO}</h1><span>filo verde</span></header>'
            f'<table><thead><tr><th></th>{"<th></th>" * 31}<th class="o">Luna nuova</th><th class="o">Luna piena</th></tr></thead><tbody>{corpo}</tbody></table>'
            f'<footer><div><b><i></i>Luna crescente, dopo {tondo(0)}</b>Si semina quello che dà frutto sopra la terra: pomodori, zucchine, fagioli, cereali. Si potano gli alberi deboli, si fanno gli innesti a spacco.</div>'
            f'<div><b><i class="ca"></i>Luna calante, dopo {tondo(2)}</b>Si seminano radici e bulbi: carote, cipolle, aglio, patate. Si potano gli alberi vigorosi, si vendemmia, si raccoglie quello da conservare.</div>'
            '<div><b>È una tradizione</b>La scienza non ha trovato prove. Contano di più la stagione, la terra e il tempo che fa. Ore italiane. La luna di oggi e gli altri strumenti gratuiti: ilfilocorto.it/filo-verde</div></footer></html>')


def file_da_scaricare():
    """nome -> contenuto, in site/filo-verde/calendari/"""
    puro = lambda t: re.sub('<[^>]+>', '', t)
    lune_ = [(t.date(), t.date(), f'{NOMI_LUNA[f]} {ora(t)}', 'Da qui la luna ' + ('cala' if f else 'cresce') + '. Filo Verde, ilfilocorto.it', 0) for t, f in LUNE if f % 2 == 0 and t.year == ANNO]
    scad = [(dt.date.fromisoformat(g), dt.date.fromisoformat(fine or g), t, puro(x).replace(' Cosa cambia e per chi.', '') + ' Chiedi conferma al CAA. Filo Verde, ilfilocorto.it', 7) for g, fine, t, x, _, _ in SCADENZE]
    return {f'luna-{ANNO}.ics': ics(f'Lune {ANNO}', lune_), f'scadenze-{ANNO}.ics': ics(f'Scadenze agricole {ANNO}', scad)}
