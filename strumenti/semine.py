"""«Cosa seminare»: il calendario delle semine di Filo Verde, una pagina per l'anno e una per ogni mese.

ORTO: ortaggio -> (al riparo, in terra, da trapiantare, consiglio). Mesi da 0 a 11, scelti dove almeno una fonte li indica
e le altre non la smentiscono. Al nord si va verso la fine del periodo, al sud verso l'inizio.
"""
import html

import piante

FONTI = [('Regione Emilia-Romagna, schede dell’orto', piante.FONTI['ort'][1]),
         ('Coltivazione Biologica, calendario 2024', 'https://www.coltivazionebiologica.it/wp-content/uploads/2023/12/definitivo-calendario-2024-pdf.pdf'),
         ('GreenStyle, l’orto mese per mese', 'https://www.greenstyle.it/?p=342905')]
ORTO = {
    'Aglio': ([], [0, 9, 10, 11], [], 'Pianta gli spicchi con la punta in alto.'),
    'Basilico': ([1], [2, 3, 4], [3, 4], 'Aspetta che non geli più, poi dirada le piantine.'),
    'Bietola': ([0], [1, 2, 3], [7, 8], 'Si comincia al riparo già a gennaio. Per averla in inverno si trapianta a fine estate.'),
    'Carota': ([], [1, 2, 3, 4, 5], [], 'Sempre in terra, mai trapiantata. A un centimetro di profondità.'),
    'Cavoli e broccoli': ([3, 4, 5, 6, 7], [], [6, 7, 8], 'Una pianta ogni 40 centimetri, file a 60.'),
    'Ceci': ([], [2, 3, 10], [], 'Chiedono poca acqua.'),
    'Cetriolo': ([2], [3, 4], [3, 4, 5], 'Vuole almeno 12–15 °C. Una pianta ogni 45–50 centimetri.'),
    'Cime di rapa': ([7], [8, 9], [], 'Si raccolgono in autunno e in inverno.'),
    'Cipolla': ([], [2, 3, 4], [5, 6], 'I bulbilli sono il modo più facile per cominciare.'),
    'Fagioli e fagiolini': ([], [3, 4, 5], [], 'In terra, quando il freddo è passato.'),
    'Fave': ([], [0, 9, 10, 11], [], 'Seminate in autunno si raccolgono in primavera.'),
    'Finocchio': ([6], [6, 7], [7, 8], 'Una pianta ogni 20 centimetri, file a 40.'),
    'Lattuga': ([0, 1], [2, 3, 4, 5, 6, 7, 8], [2, 3, 4, 5, 6, 7, 8], 'Poca ogni due o tre settimane, così non matura tutta insieme.'),
    'Melanzana': ([2, 3], [], [4, 5], 'Una pianta ogni 50 centimetri. In terra solo quando è caldo.'),
    'Patata': ([], [2, 3], [], 'Usa patate da seme con i germogli corti.'),
    'Peperone': ([2, 3], [], [4, 5], 'Stessi tempi della melanzana.'),
    'Piselli': ([], [0, 1, 9, 10, 11], [], 'I rampicanti hanno bisogno di un sostegno.'),
    'Pomodoro': ([1, 2, 3], [], [4, 5], 'Una pianta ogni 50 centimetri, file a 80.'),
    'Porro': ([], [2, 3, 4], [5, 6, 8], 'Sta in terra a lungo: scegli un angolo che resta libero.'),
    'Prezzemolo': ([0, 1], [2, 3], [3], 'È lento a nascere, non preoccuparti.'),
    'Ravanello': ([], [1, 2, 3, 4, 5, 6, 7, 8], [], 'Pronto in 4–6 settimane: perfetto per iniziare.'),
    'Rucola': ([0], [1, 2, 3, 5], [], 'Cresce bene anche in un vaso sul balcone.'),
    'Spinaci': ([0], [1, 2, 8], [], 'Amano il fresco: evita l’estate.'),
    'Zucca': ([], [4, 5], [], 'Vuole spazio: circa due metri tra le piante.'),
    'Zucchina': ([2], [3, 4, 5], [3, 4, 5, 6], 'Un metro tra le piante, quando di notte non fa più freddo.'),
}
APRE = {   # una frase per il mese
    0: 'Fuori fa freddo, ma aglio, fave e piselli non aspettano. In casa puoi già cominciare con le insalate.', 1: 'Le giornate si allungano. È il mese per seminare al riparo e per le prime semine all’aperto.',
    2: 'Riparte tutto. In casa nascono le piante dell’estate, in terra vanno patate e cipolle.', 3: 'Il mese più pieno dell’orto. Tieni d’occhio le notti fredde.',
    4: 'È il momento di mettere in terra pomodori, melanzane e peperoni.', 5: 'Ultima chiamata per i trapianti dell’estate.',
    6: 'Si raccoglie, ma chi vuole i cavoli in inverno comincia adesso.', 7: 'Fa caldo e si pensa già all’autunno: cavoli, finocchi e insalate.',
    8: 'Il secondo inizio dell’orto. La terra è ancora calda e le piantine attecchiscono bene.', 9: 'Tornano aglio, fave e piselli, che passano l’inverno in terra.',
    10: 'Poche semine, ma buone: quello che metti adesso lo mangi in primavera.', 11: 'L’orto riposa. Aglio, fave e piselli si possono ancora seminare dove la terra non gela.'}
FONTI_MESE = {
    0: [('Cose di Casa, l’orto a gennaio', 'https://www.cosedicasa.com/casa-in-fiore/orto/cosa-piantare-seminare-e-raccogliere-nellorto-a-gennaio-26813')],
    1: [('GreenMe, le semine di febbraio', 'https://www.greenme.it/casa-e-giardino/coltivare/semina-febbraio-cosa-piantare-nellorto-sul-davanzale/')],
    11: [('Cose di Casa, l’orto a dicembre', 'https://www.cosedicasa.com/casa-in-fiore/orto/cosa-fare-nell-orto-a-dicembre-il-calendario-dei-lavori-e-degli-ortaggi-invernali-40244')]}
SEMI = [('Cose di Casa, fave e piselli', 'https://www.cosedicasa.com/casa-in-fiore/orto/seminare-fave-e-piselli-da-raccogliere-a-primavera-52037'),
        ('GreenMe, l’aglio', 'https://www.greenme.it/spazi-verdi/come-quando-e-perche-piantare-l-aglio-in-giardino/')]
QUANTO = ('Quanto in profondità', ['Aglio: a 2-3 centimetri, uno spicchio ogni 10 centimetri.', 'Piselli: a 4 centimetri, una buca ogni 15-30 centimetri.', 'Fave: a circa 6 centimetri, una buca ogni 15-30 centimetri.'])
SAPERE = {   # le risposte in più, per i mesi in cui la semina dipende dal gelo
    0: [('Cosa si raccoglie a gennaio', 'Verze, cavoli, bietole, spinaci, finocchi, radicchio e carciofi. E poi arance, limoni e mandarini.'), QUANTO,
        ('Come proteggere l’orto dal gelo', ['Copri insalate e piantine con un telo per piante (tessuto non tessuto), soprattutto di notte.', 'Se la terra è gelata o zuppa non lavorarla: aspetta che asciughi.', 'Dove va spesso sotto zero, rimanda le semine alla primavera.']),
        ('Se hai solo un balcone', 'Usa vasi profondi almeno 25-30 centimetri, con i buchi sul fondo, e non lasciare acqua nel sottovaso. Comincia con insalate, rucola e prezzemolo.')],
    1: [('Come seminare in casa', ['Vanno bene anche i vasetti dello yogurt o i cartoni delle uova, con un buco sul fondo.', 'Copri con la pellicola trasparente finché spuntano le piantine.', 'Tienili nel posto più luminoso e caldo che hai.', 'Bagna la terra con uno spruzzino, senza bagnare le foglie.']),
        ('Quanto caldo serve', 'Circa 20 °C per quasi tutte le semine in casa. Melanzane e peperoni ne vogliono di più, tra 22 e 28 °C: per questo di solito si aspetta marzo.'),
        ('Se gela ancora', 'Per seminare in terra aspetta giorni più miti. Le piantine già nate coprile con un telo per piante.')],
    11: [('Cosa si raccoglie a dicembre', 'Cavolo nero e verza, più buoni dopo la prima gelata. E poi broccoli, cavolfiori, bietole, spinaci, finocchi, cicorie e carciofi.'), QUANTO,
         ('Come proteggere l’orto dal gelo', ['Copri la terra tra le piante con paglia o foglie secche, in uno strato leggero.', 'Aggiungine quando si consuma.', 'Se la terra è gelata non seminare: aspetta la primavera.']),
         ('Gli altri lavori', 'Se la terra non è gelata, girala e mescola un po’ di compost o di letame maturo. In primavera sarà più morbida.')]}
A = ['a gennaio', 'a febbraio', 'a marzo', 'ad aprile', 'a maggio', 'a giugno', 'a luglio', 'ad agosto', 'a settembre', 'a ottobre', 'a novembre', 'a dicembre']
TITOLI = (('Da seminare in terra', 1), ('Da seminare al riparo', 0), ('Da trapiantare', 2))
h = piante.h


def file_mese(m):
    return f'cosa-piantare-a-{piante.MESI[m]}.html'


def quali(m, modo):
    return [n for n, v in ORTO.items() if m in v[modo]]


def anno(ora=None):
    return '<nav class="sv-anno" aria-label="I mesi">' + ''.join(f'<a href="{file_mese(m)}"{" aria-current=page" if m == ora else ""}>{x}</a>' for m, x in enumerate(piante.MESI)) + '</nav>'


def capo(briciole, titolo, sotto, m=None):
    return f'<div class="sv-capo"><div class="wrap"><p class="briciole"><a href="../">Filo Corto</a> / {briciole}</p><h1>{titolo}</h1><p class="grande">{sotto}</p>{anno(m)}</div></div>'


def fonti(altre=()):
    return ('<p class="piccolo crediti-t">Fonti: ' + '; '.join(f'<a href="{html.escape(u)}" rel="noopener">{n}</a>' for n, u in [*FONTI, *altre])
            + '. Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti. Le date cambiano con il clima: al nord e in collina aspetta la fine del periodo, al sud puoi anticipare.</p>')


def pagina_mese(m):
    colonne = ''
    for t, i in TITOLI:
        q = quali(m, i)
        if q:
            colonne += f'<section><h2>{t}</h2>' + ''.join(f'<div class="sv-seme"><b>{n}</b><span>{h(ORTO[n][3])}</span></div>' for n in q) + '</section>'
    lavori = ''.join(f'<a href="{piante.dove_domanda(k, d)}"><b>{h(d["titolo"])}</b><span>{h(d["testo"].split(". ")[0].rstrip("."))}</span></a>'
                     for k, p in piante.PIANTE.items() for d in p['domande'] if m in d['mesi'] and d['id'] not in ('innaffiare', 'seminare') and len(d['mesi']) < 12)
    import conti_pagine
    import domande_verdi
    luna = f'<a href="calendario-lunare.html#{piante.MESI[m]}"><b>La luna di {piante.MESI[m]} {conti_pagine.ANNO}</b><span>Quando cresce e quando cala, con le semine</span></a>'
    lavori += ''.join(f'<a href="{f}.html"><b>{h(g["h1"])}</b><span>{h(g["breve"].split(". ")[0].rstrip("."))}</span></a>' for f, g in domande_verdi.GUIDE.items() if m in g['mesi'])
    sapere = ''.join(f'<article><h3>{h(t)}</h3><div class="prosa">{piante.testo_o_elenco(x)}</div></article>' for t, x in SAPERE.get(m, []))
    sapere = f'<section class="sv-cause" id="da-sapere"><h2>Da sapere</h2>{sapere}</section>' if sapere else ''
    altre = FONTI_MESE.get(m, []) + (SEMI if QUANTO in SAPERE.get(m, []) else [])
    dopo = (m + 1) % 12
    return (capo(f'<a href="./">{piante.NOME}</a> / <a href="cosa-piantare.html">Cosa piantare</a> / {piante.MESI[m].capitalize()}', f'Cosa piantare {A[m]}', APRE[m], m)
            + f'<div class="wrap sv-c"><div class="sv-semi">{colonne}</div>' + sapere + piante.invia(f'Cosa piantare {A[m]}', file_mese(m))
            + f'<section><h2>Gli altri lavori di {piante.MESI[m]}</h2><div class="sv-pota">{luna}{lavori}</div></section>'
            + f'<section class="sv-dopo"><a href="{file_mese(dopo)}"><span>Il mese dopo</span><b>Cosa piantare {A[dopo]} →</b></a></section>' + piante.INVITO + fonti(altre) + '</div>' + piante.conta(file_mese(m)[:-5]))


def pagina_anno():
    righe = ''
    for n, v in ORTO.items():
        celle = ''
        for m in range(12):
            modi = [t for t, i in (('al riparo', 0), ('in terra', 1), ('trapianto', 2)) if m in v[i]]
            cl = 'sv-1' if m in v[1] else 'sv-2' if m in v[2] else 'sv-0' if m in v[0] else ''
            celle += f'<td{f" class={cl}" if cl else ""}><span class="sv-solo">{", ".join(modi) or "no"}</span></td>'
        righe += f'<tr><th scope="row">{n}</th>{celle}</tr>'
    return (capo(f'<a href="./">{piante.NOME}</a> / Cosa piantare', 'Cosa piantare', 'Venticinque ortaggi, mese per mese. Scegli il mese e trovi cosa seminare in terra, cosa tenere al riparo e cosa trapiantare.')
            + '<div class="wrap sv-c"><section><h2>Tutto l’anno in una tabella</h2><p class="sv-leg"><span class="sv-1">in terra</span><span class="sv-0">al riparo</span><span class="sv-2">trapianto</span></p><p>In terra: semini direttamente nell’orto. Al riparo: semini in un vasetto, in casa o in serra. Trapianto: sposti la piantina nell’orto.</p>'
            '<div class="sv-tab"><table><thead><tr><td></td>' + ''.join(f'<th scope="col"><abbr title="{x}">{x[0].upper()}</abbr></th>' for x in piante.MESI) + f'</tr></thead><tbody>{righe}</tbody></table></div></section>'
            + '<section><h2>Da tenere vicino</h2><div class="sv-pota">' + __import__('conti_pagine').vicino('calendario-lunare', 'millimetri-di-pioggia-in-litri', 'salamoia-quanto-sale') + '<a href="quando-potare.html"><b>Quando potare</b><span>La tabella, pianta per pianta</span></a></div></section>'
            + piante.INVITO + fonti() + '</div>' + piante.strisce() + piante.conta('cosa-piantare'))
