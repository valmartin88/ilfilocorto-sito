"""«Cosa ha la mia pianta?»: la parte gratis dell'app, come pagine del sito in site/cosa-ha-la-mia-pianta/.

- piante.json: piante, sintomi, cause, calendario, disegni e fonti (una causa = [cosa vedi, cosa può essere, cosa fare]).
- POTATURA (qui sotto): le pagine «Quando potare…», più complete, con fonti proprie.
- Una pagina per la ricerca, una per ogni pianta, una per ogni sintomo, una per ogni potatura.
- app.json e sw.js permettono di installarla sul telefono e di riaprire senza rete le pagine già viste.
"""
import html, json, pathlib

CARTELLA = 'cosa-ha-la-mia-pianta/'
NOME = 'Cosa ha la mia pianta?'
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
_D = json.loads((pathlib.Path(__file__).parent / 'piante.json').read_text(encoding='utf-8'))
PIANTE = _D['piante']
FONTI = _D['fonti'] | {
    'tic': ['Servizio fitosanitario del Canton Ticino, potatura della vite', 'https://www4.ti.ch/fileadmin/DFE/DE-SA/comunicati/fito/2019/Bof4519.pdf'],
}
GRADO = {'': ('Si risolve', ''), 'g': ('Agisci presto', ' pt-g'), 'r': ('Da segnalare', ' pt-r')}
DEL = {'limone': 'del limone', 'basilico': 'del basilico', 'pomodoro': 'del pomodoro', 'olivo': 'dell’olivo', 'vite': 'della vite', 'zucchina': 'della zucchina', 'rosmarino': 'del rosmarino'}
SUL = {k: v.replace('del', 'sul', 1).replace('sull’', 'sull’') for k, v in DEL.items()}

# pianta: titolo, desc, risposta breve, mesi (0-11), sezioni [titolo, testo o elenco], fonti
POTATURA = {
    'limone': {
        'h1': 'Quando potare il limone', 'desc': 'Il limone si pota dalla fine dell’inverno all’estate, con tempo asciutto. Quali rami togliere, come tagliare e perché fermarsi a metà settembre.',
        'breve': 'Dalla fine dell’inverno all’estate, passato il gelo e con tempo asciutto. Da metà settembre fermati.', 'mesi': [2, 3, 4, 5, 6, 7],
        'sez': [
            ('Il momento giusto', 'Se la pianta è sana, va bene la fine dell’inverno, prima che fiorisca. Se nella tua zona c’è il mal secco, la malattia che fa seccare i rami, aspetta la tarda primavera o l’estate: il fungo entra dalle ferite e ha bisogno di pioggia.'),
            ('Cosa togliere', ['I rami secchi o malati.', 'I polloni, cioè i getti che partono dalla base.', 'I succhioni, i rami dritti e molto vigorosi. Se non danno fastidio basta accorciarli.', 'Qualche ramo interno, per far entrare aria e luce.']),
            ('Come tagliare', ['Scegli una giornata di sole, senza pioggia in arrivo.', 'Usa forbici affilate e disinfettale prima e dopo ogni pianta.', 'Sui tagli grossi metti il mastice per potatura.', 'I rami malati vanno portati via, non lasciati a terra.']),
            ('Gli errori più comuni', ['Potare in autunno: le ferite restano aperte per almeno 30 giorni, proprio quando piove.', 'Togliere troppo in una volta sola: meglio poco ogni anno.'])],
        'fonti': ['sic'], 'vedi': ['rami-secchi', 'foglie-che-cadono']},
    'olivo': {
        'h1': 'Quando potare l’olivo', 'desc': 'L’olivo si pota tra febbraio e metà aprile, prima che riparta la vegetazione. Quali rami tagliare, quanto togliere e cosa fare se c’è la rogna.',
        'breve': 'Tra febbraio e metà aprile, prima che riparta la vegetazione e quando non gela più.', 'mesi': [1, 2, 3],
        'sez': [
            ('Il momento giusto', 'Dove l’inverno è mite puoi cominciare prima. Dove gela tardi aspetta: il freddo rovina le gemme nuove e i tagli freschi. Mai durante la raccolta.'),
            ('Ogni quanto', 'Meglio tutti gli anni, poco per volta. I tagli restano piccoli, si chiudono prima e la pianta alterna meno tra annate piene e vuote.'),
            ('Cosa togliere', ['I rami secchi e quelli con la rogna.', 'I polloni alla base del tronco.', 'I rami troppo fitti all’interno, soprattutto se c’è l’occhio di pavone o la cocciniglia.']),
            ('Come tagliare', ['Lavora da terra, con forbici e seghetto su prolunga. Eviti la scala.', 'Lascia 4 o 5 rami principali aperti verso l’esterno, come un vaso.', 'Non tagliare la cima dei rami principali: la pianta risponde con getti inutili.', 'Non tagliare a filo del tronco e non lasciare monconi lunghi: guariscono male.']),
            ('Se c’è la rogna', 'Pota le piante malate per ultime, con tempo asciutto, e disinfetta le forbici a ogni pianta.')],
        'fonti': ['mop'], 'vedi': ['noduli', 'macchie-foglie', 'rami-secchi']},
    'vite': {
        'h1': 'Quando potare la vite', 'desc': 'La vite si pota in inverno, da gennaio a marzo, quando non ha più foglie. Come tagliare, quanto legno lasciare e come evitare le malattie del legno.',
        'breve': 'In inverno, da gennaio a marzo, quando la pianta ha perso tutte le foglie.', 'mesi': [0, 1, 2],
        'sez': [
            ('Il momento giusto', 'Aspetta che le foglie siano cadute tutte. Se puoi, pota verso la fine dell’inverno, vicino a quando la vite comincia a «piangere»: i tagli restano esposti alle malattie per meno tempo. Dove gela tardi, finire a fine marzo aiuta anche contro le gelate, perché la pianta riparte dopo.'),
            ('Come tagliare', ['Lascia 2 o 3 centimetri di legno sopra il punto di taglio. Non tagliare a filo.', 'Evita i tagli grossi sul legno vecchio.', 'Lascia solo le gemme che servono: troppi tralci fanno una chioma fitta e uva peggiore.', 'Non far sovrapporre i tralci che porteranno l’uva.']),
            ('Contro il mal dell’esca', 'È una malattia del legno causata da funghi che entrano dai tagli. In estate segna le viti con le foglie a strisce. In inverno potale per ultime, disinfetta le forbici e porta via il legno tagliato.'),
            ('E in primavera', 'Quando i germogli arrivano a 20 o 30 centimetri, togli quelli che nascono sul tronco. Da piccoli si staccano senza lasciare ferite grandi.')],
        'fonti': ['tic', 'tar'], 'vedi': ['macchie-gialle', 'foglie-arrotolate']},
    'rosmarino': {
        'h1': 'Quando potare il rosmarino', 'desc': 'Il rosmarino si pota dopo la fioritura, di solito in tarda primavera. Dove tagliare, perché non toccare il legno vecchio e come raccoglierlo.',
        'breve': 'Dopo la fioritura, di solito in tarda primavera, quando non gela più.', 'mesi': [4, 5],
        'sez': [
            ('Il momento giusto', 'Dipende da dove vivi. Vicino al mare il rosmarino può fiorire in pieno inverno, all’interno fiorisce tra marzo e luglio. Aspetta la fine dei fiori e delle gelate.'),
            ('Dove tagliare', ['Taglia le cime verdi e tenere, da tutti i lati.', 'Fermati sopra la parte legnosa: il legno vecchio ributta pochissimo e il cespuglio resta vuoto.', 'Togli i rametti secchi o malati.']),
            ('Come tagliare', ['Usa forbici affilate e pulite.', 'Non strappare i rametti con le mani: la ferita si sfilaccia e guarisce male.']),
            ('Se ti serve in cucina', 'Puoi raccoglierlo tutto l’anno. Taglia la mattina, solo quello che usi.')],
        'fonti': ['ros'], 'vedi': ['secca', 'polvere-bianca']},
}
# domande del gioco: pianta, sintomo, domanda, risposte, giusta, spiegazione
GIOCO = [
    ['limone', 'foglie-gialle', 'Limone: foglie gialle, nervature verdi. Che fai?', ['Più acqua', 'Ferro chelato', 'Lo poto subito'], 1],
    ['basilico', 'foglie-gialle', 'Basilico giallo, con la terra sempre bagnata.', ['Lo bagno ancora', 'Concime', 'Lascio asciugare'], 2],
    ['pomodoro', 'culo-nero', 'Pomodori con il fondo nero.', ['Fungicida', 'Acqua poca e regolare', 'Li raccolgo verdi'], 1],
    ['zucchina', 'marciscono', 'Le zucchine marciscono appena nate.', ['Impollino io i fiori', 'Tolgo tutte le foglie', 'Aspetto l’autunno'], 0],
    ['rosmarino', 'secca', 'Rosmarino con le punte marroni e la terra umida.', ['Lo bagno di più', 'Lo bagno molto meno', 'Lo metto in casa'], 1]]

h = lambda t: html.escape(t, quote=False)
NOMI_FILE = {('pomodoro', 'culo-nero'): 'pomodoro-fondo-nero'}


def file_sintomo(k, s):
    return NOMI_FILE.get((k, s['id']), f'{k}-{s["id"]}') + '.html'


def file_potatura(k):
    return f'{k}-quando-potare.html'


def dove_domanda(k, q):
    return file_potatura(k) if q['id'] == 'potare' and k in POTATURA else f'{k}.html#{q["id"]}'


def trova(k, ids):
    return next(s for s in PIANTE[k]['sintomi'] if s['id'] == ids)


def mesi(m):
    return (f'<p class="pt-solo">Mesi: {", ".join(MESI[i] for i in m)}.</p>'
            '<ol class="anno-t" aria-hidden="true">' + ''.join(f'<li{" class=si" if i in m else ""}>{x[0].upper()}</li>' for i, x in enumerate(MESI)) + '</ol>')


def fonti(chiavi):
    return ('<p class="piccolo crediti-t">Fonti: ' + ', '.join(f'<a href="{FONTI[f][1]}" rel="noopener">{FONTI[f][0]}</a>' for f in chiavi)
            + '. Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti. È un aiuto per capire, non una diagnosi: per i trattamenti usa solo prodotti autorizzati per quella pianta e leggi l’etichetta.</p>')


def righe(voci):
    """voci: (indirizzo, disegno, titolo, sotto)"""
    return '<div class="pt-righe">' + ''.join(f'<a href="{u}">{d}<span><b>{h(t)}</b>{f"<small>{h(s)}</small>" if s else ""}</span></a>' for u, d, t, s in voci) + '</div>'


def testa(briciole, titolo, sotto, disegno):
    return (f'<div class="capo capo-s"><p class="briciole"><a href="../">Filo Corto</a> / {briciole}</p>'
            f'<div class="pt-alto"><div><h1>{h(titolo)}</h1>{sotto}</div>{disegno}</div></div>')


INVITO = ('<section class="chi-t"><p class="occhiello">Per chi produce</p><h2>Coltivi per vendere?</h2><p>Filo Corto cerca piccoli produttori italiani per le cucine dei ristoranti. Mandaci un campione: se ci convince, entri nella rete.</p>'
          '<div class="btns"><a class="btn verde" href="../produttori.html#candidati">Candidati →</a></div></section>')
PONTI = {   # pianta -> (occhiello, titolo, testo, indirizzo, bottone): dal vaso al prodotto
    'pomodoro': ('Dal campo', 'Pomodoro del Vesuvio', 'Passate e pomodori di Le Logge del Vesuvio, assaggiati da noi.', '../produttori/le-logge.html', 'Conosci il produttore →'),
}


def ponte(k):
    if k not in PONTI:
        return INVITO
    o, t, x, u, b = PONTI[k]
    return f'<section class="chi-t"><p class="occhiello">{o}</p><h2>{t}</h2><p>{x}</p><div class="btns"><a class="btn verde" href="{u}">{b}</a></div></section>'


def conta(voce):
    return f'<script>try{{navigator.sendBeacon("../conta.php?p=piante-{voce}")}}catch(e){{}}</script>'


def pagina_pianta(k):
    p = PIANTE[k]
    sintomi = ''.join(f'<a href="{file_sintomo(k, s)}">{s["disegno"]}<b>{h(s["breve"])}</b></a>' for s in p['sintomi'])
    cal = ''.join(f'<section id="{q["id"]}"><h3>{h(q["titolo"])}</h3><p>{h(q["testo"])}</p>{mesi(q["mesi"])}'
                  + (f'<p><a href="{file_potatura(k)}">Come si fa, passo per passo →</a></p>' if q['id'] == 'potare' and k in POTATURA else '') + '</section>' for q in p['domande'])
    return ('<div class="wrap scheda-t">' + testa(f'<a href="./">{NOME}</a> / {p["nome"]}', f'{p["nome"]}: cosa vedi?', '<p class="grande">Scegli il sintomo che somiglia al tuo.</p>', p['disegno'])
            + f'<section><div class="pt-sintomi">{sintomi}</div></section><section><h2>Il calendario {DEL[k]}</h2><div class="pt-cal">{cal}</div></section>' + ponte(k)
            + '<section><h2>Le altre piante</h2><div class="pt-piante">' + ''.join(f'<a href="{x}.html">{y["disegno"]}{y["nome"]}</a>' for x, y in PIANTE.items() if x != k) + '</div></section>'
            + fonti(sorted({f for s in p['sintomi'] for f in s['fonti']} | set(POTATURA.get(k, {}).get('fonti', [])))) + '</div>' + conta(k))


def pagina_sintomo(k, s):
    p, (grado, cl), n = PIANTE[k], GRADO[s['grado']], len(s['cause'])
    sotto = f'<p class="pt-grado{cl}"><i></i>{grado}</p>' + (f'<p class="grande">Le cause possibili sono {n}. Guarda quale somiglia alla tua.</p>' if n > 1 else '')
    cause = ''.join(f'<article><p class="pt-se">{h(a)}</p><div><h2>{h(b)}</h2><p>{h(c)}</p></div></article>' for a, b, c in s['cause'])
    altri = [(file_sintomo(k, x), x['disegno'], x['titolo'], '') for x in p['sintomi'] if x is not s] + [(dove_domanda(k, q), p['disegno'], q['titolo'], '') for q in p['domande'][:2]]
    return ('<div class="wrap scheda-t">' + testa(f'<a href="./">{NOME}</a> / <a href="{k}.html">{p["nome"]}</a>', s['titolo'], sotto, s['disegno'])
            + f'<section class="pt-cause">{cause}</section>' + invia(s['titolo'], file_sintomo(k, s))
            + f'<section><h2>Altro {SUL[k]}</h2>{righe(altri)}</section>' + ponte(k) + fonti(s['fonti']) + '</div>' + conta(file_sintomo(k, s)[:-5]))


def pagina_potatura(k):
    p, d = PIANTE[k], POTATURA[k]
    sez = ''.join(f'<h2>{h(t)}</h2>' + (f'<p>{h(x)}</p>' if isinstance(x, str) else '<ul>' + ''.join(f'<li>{h(y)}</li>' for y in x) + '</ul>') for t, x in d['sez'])
    altri = ([(file_sintomo(k, trova(k, i)), trova(k, i)['disegno'], trova(k, i)['titolo'], '') for i in d['vedi']]
             + [(file_potatura(x), PIANTE[x]['disegno'], POTATURA[x]['h1'], '') for x in POTATURA if x != k])
    return ('<div class="wrap scheda-t">' + testa(f'<a href="./">{NOME}</a> / <a href="{k}.html">{p["nome"]}</a>', d['h1'], f'<p class="grande">{h(d["breve"])}</p>', p['disegno'])
            + f'<section>{mesi(d["mesi"])}</section><section class="prosa">{sez}</section>' + invia(d['h1'], file_potatura(k))
            + f'<section><h2>Guarda anche</h2>{righe(altri)}</section>' + ponte(k) + fonti(d['fonti']) + '</div>' + conta(file_potatura(k)[:-5]))


def invia(titolo, percorso):
    from urllib.parse import quote
    return f'<p class="condividi-t"><a class="btn" href="https://wa.me/?text={quote(titolo + " https://ilfilocorto.it/" + CARTELLA + percorso)}" target="_blank" rel="noopener nofollow">Manda su WhatsApp</a></p>'


def tutte():
    """(file, titolo, parole in più per la ricerca, pianta, disegno, mesi)"""
    v = []
    for k, p in PIANTE.items():
        v += [(file_sintomo(k, s), s['titolo'], ' '.join(c[0] + ' ' + c[1] for c in s['cause']), k, s['disegno'], []) for s in p['sintomi']]
        v += [(dove_domanda(k, q), q['titolo'], '', k, p['disegno'], q['mesi'] if q['id'] != 'innaffiare' and len(q['mesi']) < 12 else []) for q in p['domande']]
    return v


def pagina_ricerca():
    piante = ''.join(f'<a href="{k}.html">{p["disegno"]}{p["nome"]}</a>' for k, p in PIANTE.items())
    elenco = ''.join(f'<li><a href="{file_sintomo(k, s)}">{h(s["titolo"])}</a></li>' for k, p in PIANTE.items() for s in p['sintomi'])
    pota = righe([(file_potatura(k), PIANTE[k]['disegno'], d['h1'], d['breve'].split(',')[0].rstrip('.')) for k, d in POTATURA.items()])
    dati = {'voci': [[f, t, x, k, m] for f, t, x, k, _, m in tutte()], 'nomi': {k: p['nome'] for k, p in PIANTE.items()},
            'gioco': [[k, trova(k, i)['disegno'], d, r, g, trova(k, i)['cause'][0][2]] for k, i, d, r, g in GIOCO]}
    blocco = json.dumps(dati, ensure_ascii=False).replace('<', '\\u003c')
    return ('<div class="wrap scheda-t pt-app"><div class="capo capo-s"><p class="briciole"><a href="../">Filo Corto</a> / ' + NOME + f'</p><h1>{NOME}</h1><p class="grande">Scegli la pianta, guarda il sintomo, leggi cosa fare. Gratis, senza registrarti.</p>'
            '<div class="ricerca-t"><label for="pt-cerca">Cerca</label><input id="pt-cerca" type="search" autocomplete="off" placeholder="limone foglie gialle"><p aria-live="polite"></p></div><ul class="trovati-t"></ul>'
            f'<div class="pt-piante">{piante}</div><p id="pt-installa" hidden><button class="btn" type="button">Installa l’app sul telefono</button><span></span></p></div>'
            '<section id="pt-mese" hidden><h2></h2><p class="pt-mie"></p><div class="pt-righe"></div></section>'
            f'<section><h2>Quando si pota</h2>{pota}</section>'
            '<section class="chi-t" id="pt-gioco"><h2>La salveresti?</h2><p>Cinque piante in difficoltà, un minuto. Vediamo quante ne salvi.</p><div class="btns"><button class="btn verde" type="button">Gioca</button></div></section>'
            f'<section><h2>Tutti i sintomi</h2><ul class="nomi-t">{elenco}</ul></section>' + INVITO
            + '<p class="piccolo crediti-t">Un aiuto per capire, non una diagnosi. Le fonti sono in fondo a ogni scheda.</p></div>'
            f'<script type="application/json" id="pt-dati">{blocco}</script><script src="app.js?v=1" defer></script>' + conta('index'))


def app_json():
    return json.dumps({'name': NOME, 'short_name': 'La mia pianta', 'lang': 'it', 'start_url': './', 'scope': './', 'display': 'standalone', 'background_color': '#e8f0ea', 'theme_color': '#e8f0ea',
                       'description': 'Sintomi, cause e rimedi per le piante di casa e dell’orto.',
                       'icons': [{'src': 'icona-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icona-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False, indent=1) + '\n'
