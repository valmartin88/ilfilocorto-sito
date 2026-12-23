"""«Filo Verde»: la parte gratis dell'app, come pagine del sito in site/filo-verde/.

- piante.json: piante, sintomi, cause, calendario e fonti (una causa = [cosa vedi, cosa può essere, cosa fare]).
- FOTO: foto vere da Wikimedia Commons, in site/filo-verde/foto/ (e mini/). Un sintomo senza foto giusta usa quella della pianta, e lo dice.
- POTATURA: le pagine «Quando potare…», più complete, con fonti proprie.
- app.json e sw.js permettono di installarla sul telefono e di riaprire senza rete le pagine già viste.
"""
import html, json, pathlib
from urllib.parse import quote

CARTELLA = 'filo-verde/'
NOME = 'Filo Verde'
USCITA = '2026-12-23'      # prima pubblicazione
AGGIORNATA = '2026-12-23'  # ultima revisione dei testi: la leggono Google (dateModified) e la mappa del sito
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']
_D = json.loads((pathlib.Path(__file__).parent / 'piante.json').read_text(encoding='utf-8'))
PIANTE = _D['piante']
FONTI = _D['fonti'] | {
    'tic': ['Servizio fitosanitario del Canton Ticino, potatura della vite', 'https://www4.ti.ch/fileadmin/DFE/DE-SA/comunicati/fito/2019/Bof4519.pdf'],
}
# la risposta alla domanda del titolo
GRADO = {'': ('Di solito sì', ''), 'g': ('Sì, se fai presto', ' sv-g'), 'r': ('Prima avvisa la Regione', ' sv-r')}
GRADO_CARTA = {'': 'Di solito si salva', 'g': 'Si salva se fai presto', 'r': 'Va segnalata'}   # sotto le foto non c'è la domanda: la risposta si spiega da sola
DEL = {'limone': 'del limone', 'basilico': 'del basilico', 'pomodoro': 'del pomodoro', 'olivo': 'dell’olivo', 'vite': 'della vite', 'zucchina': 'della zucchina', 'rosmarino': 'del rosmarino'}
SUL = {k: v.replace('del', 'sul', 1) for k, v in DEL.items()}

# file: (descrizione, autore, licenza, nome su Wikimedia Commons)
FOTO = {
    'limone': ('Limoni sfusati di Amalfi sulla pianta', 'SabineWanner', 'CC BY-SA 3.0', 'Sfusato Amalfitano 20070320.JPG'),
    'basilico': ('Basilico genovese in vaso', 'Goldlocki', 'CC BY-SA 3.0', 'BasilikumGenovesergroßblättriger.jpg'),
    'pomodoro': ('Pomodori sulla pianta', 'Shixart1985', 'CC BY 2.0', 'Ripe and unripe tomatoes in line on one plant.jpg'),
    'olivo': ('Olive verdi sul ramo', 'Emőke Dénes', 'CC BY-SA 4.0', 'Lamiales - Olea europaea 1.jpg'),
    'vite': ('Grappoli di uva nera', 'Anna Massini', 'CC BY 4.0', 'Uva nera da vino - grappoli 1.jpg'),
    'zucchina': ('Zucchina sulla pianta', 'Pollinator', 'CC BY 2.5', 'Zuchinni 1107.JPG'),
    'rosmarino': ('Rametti di rosmarino', 'T137', 'CC BY-SA 3.0', 'Rosmarinus officinalis (1).jpg'),
    'limone-foglie-gialle': ('Foglia gialla con le nervature verdi: manca il ferro. Qui su un arancio amaro', 'Eiku en exil', 'CC BY-SA 4.0', 'Chlorose ferrique sur Citrus aurantium.jpg'),
    'limone-foglie-che-cadono': ('Limone in vaso', 'Dacia 1410 Sport', 'CC BY-SA 4.0', 'Coup de pot.jpg'),
    'limone-scudetti': ('Scudetti rossi della cocciniglia su una foglia di agrume', 'VictorCegarra', 'CC BY-SA 4.0', 'Aonidiella aurantii.JPG'),
    'limone-foglie-accartocciate': ('Scie argentate della minatrice. Qui su un arancio', 'Eiku', 'CC BY 4.0', 'Citrus leaf miner - underside of an orange tree leaf with galleries.jpg'),
    'basilico-foglie-gialle': ('Basilico ingiallito dalla peronospora', 'Forest e Kim Starr', 'CC BY 3.0 US', 'Starr-110822-8253-Ocimum basilicum-leaves with basil downy mildew Peronospora belbahrii-Hawea Pl Olinda-Maui (25010109901).jpg'),
    'basilico-foglie-nere': ('Macchie scure di un fungo su una foglia di basilico', 'Scot Nelson', 'CC0', 'Sweet basil - Ocimum basilicum - Pseudocercospora leaf spot.jpg'),
    'basilico-appassisce': ('Un fusto di basilico appassito per la fusariosi', 'Josef Schlaghecken', 'CC BY-SA 4.0', 'Basilikum Fusarium-Schlaghecken.jpg'),
    'pomodoro-fondo-nero': ('Marciume apicale su un pomodoro', 'A13ean', 'CC BY-SA 3.0', 'Blossom end rot.JPG'),
    'pomodoro-macchie-foglie': ('Peronospora su una foglia di pomodoro', 'Scot Nelson', 'CC0', 'Tomato late blight leaf sporulating lesions 1 (5816170621).jpg'),
    'pomodoro-frutti-spaccati': ('Pomodoro spaccato sulla pianta', 'Josef Schlaghecken', 'CC BY-SA 4.0', 'Tomaten Platzer-1.jpg'),
    'olivo-macchie-foglie': ('Foglie di olivo con l’occhio di pavone', 'Eric Coffinet', 'pubblico dominio', 'Spilocaea oleagina.jpg'),
    'olivo-rami-secchi': ('Olivi colpiti dalla Xylella vicino a Gallipoli', 'G.steph.rocket', 'CC BY-SA 4.0', "Alberi di olivo attaccati da xylella nell'agro di Gallipoli.jpg"),
    'olivo-noduli': ('Un nodulo di rogna su un ramo di olivo', 'Giancarlo Dessì', 'CC BY-SA 3.0', 'Pseudomonas savastanoi g1.jpg'),
    'vite-macchie-gialle': ('Peronospora su una foglia di vite', 'Jerzy Opioła', 'CC BY-SA 4.0', 'Plasmopara viticola a1 (4).jpg'),
    'vite-polvere-bianca': ('Oidio sugli acini', 'Maccheek', 'CC BY-SA 3.0', 'UncinulaNecatorOnGrapes.jpg'),
    'vite-foglie-arrotolate': ('Una vite colpita dalla flavescenza dorata', 'Josef Klement', 'CC BY 2.0 AT', 'Flavescence dorée 1.jpg'),
    'vite-uva-marcia': ('Grappoli colpiti dalla botrite', 'davitydave', 'CC BY 2.0', 'Grapes infected with botrytis.jpg'),
    'zucchina-foglie-bianche': ('Foglia coperta di mal bianco', 'Dmitry Brant', 'CC BY-SA 4.0', 'Powdery mildew 9.jpg'),
    'zucchina-marciscono': ('Zucchina che marcisce dalla punta', 'Josef Schlaghecken', 'CC BY-SA 4.0', 'Zucchini Frucht Weichfäule-4-JS.jpg'),
    'zucchina-foglie-appiccicose': ('Afidi su una foglia di zucchina', 'RoRo', 'CC0', 'Cucurbita pepo \'Zucchini Grey\' (semillería Florensa) - aphids ("pulgones") on the adaxial side of the leaf.jpg'),
    'rosmarino-insetti-lucidi': ('Crisolina su un rametto di rosmarino', 'Максим Шумских', 'CC BY 4.0', 'Chrysolina americana 86010591.jpg'),
}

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


def nome_sintomo(k, s):
    return NOMI_FILE.get((k, s['id']), f'{k}-{s["id"]}')


def file_sintomo(k, s):
    return nome_sintomo(k, s) + '.html'


def file_potatura(k):
    return f'{k}-quando-potare.html'


def dove_domanda(k, q):
    return file_potatura(k) if q['id'] == 'potare' and k in POTATURA else f'{k}.html#{q["id"]}'


def trova(k, ids):
    return next(s for s in PIANTE[k]['sintomi'] if s['id'] == ids)


def mini(f, alt=''):
    return f'<img src="foto/mini/{f}.jpg" alt="{html.escape(alt)}" width="480" height="480" loading="lazy">'


def crediti(f):
    d, autore, licenza, nome = FOTO[f]
    return f'{h(autore)}, <a href="https://commons.wikimedia.org/wiki/File:{quote(nome)}" rel="noopener">{licenza}</a>'


def foto_grande(f, k):
    """La foto del sintomo; se manca, quella della pianta sana, dichiarata."""
    c = f if f in FOTO else k
    testo = FOTO[c][0] if c == f else f'{PIANTE[k]["nome"]}, pianta sana'
    return f'<figure class="sv-foto"><img src="foto/{c}.jpg" alt="{html.escape(testo)}"><figcaption>{h(testo)}. <span>Foto: {crediti(c)}, Wikimedia Commons, ridimensionata</span></figcaption></figure>'


def mesi(m):
    return (f'<p class="sv-solo">Mesi: {", ".join(MESI[i] for i in m)}.</p>'
            '<ol class="sv-mesi" aria-hidden="true">' + ''.join(f'<li{" class=si" if i in m else ""}>{x[:3]}</li>' for i, x in enumerate(MESI)) + '</ol>')


def fonti(chiavi):
    return ('<p class="piccolo crediti-t">Fonti: ' + '; '.join(f'<a href="{FONTI[f][1]}" rel="noopener">{FONTI[f][0]}</a>' for f in chiavi)
            + '. Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti. È un aiuto per capire, non una diagnosi: per i trattamenti usa solo prodotti autorizzati per quella pianta e leggi l’etichetta.</p>')


def risposta(s, dove=''):
    t, cl = GRADO[s['grado']]
    t = t if dove else GRADO_CARTA[s['grado']]
    return f'<{dove or "span"} class="sv-si{cl}">{t}</{dove or "span"}>'


def carta(k, s, breve=False):
    f = nome_sintomo(k, s)
    return f'<a class="sv-carta" data-k="{k}" href="{f}.html">{mini(f if f in FOTO else k)}<b>{h(s["breve"] if breve else s["titolo"])}</b>{risposta(s)}</a>'


def griglia(k, sintomi, breve=True):
    """Le foto di chi ha il problema; dove la foto manca, il nome in un elenco: una pianta sana lì confonde."""
    con = [s for s in sintomi if nome_sintomo(k, s) in FOTO]
    senza = [s for s in sintomi if s not in con]
    return ((f'<div class="sv-carte">{"".join(carta(k, s, breve) for s in con)}</div>' if con else '')
            + ('<div class="sv-pota">' + ''.join(f'<a href="{file_sintomo(k, s)}"><b>{h(s["titolo"])}</b><span>{GRADO_CARTA[s["grado"]]}</span></a>' for s in senza) + '</div>' if senza else ''))


def testa(briciole, titolo, sotto, foto):
    return (f'<div class="sv-testa"><div class="sv-t"><p class="briciole"><a href="../">Filo Corto</a> / {briciole}</p><h1>{h(titolo)}</h1>{sotto}</div>{foto}</div>')


PRO = 'filo-verde-pro.html'
INVITO = ('<section class="sv-invito"><div><h2>Coltivi per lavoro?</h2><p>Con Filo Verde Pro tieni sul telefono campi, trattamenti, acqua e conti. E se il tuo prodotto ci convince, entri nella rete di Filo Corto.</p></div>'
          f'<div class="sv-due-b"><a class="btn" href="{PRO}">Guarda gli strumenti →</a><a href="../produttori.html#candidati">Candida il tuo prodotto</a></div></section>')
PONTI = {   # pianta -> dal vaso al prodotto
    'pomodoro': '<section class="sv-invito"><div><h2>Il pomodoro del Vesuvio</h2><p>Passate e pomodori di Le Logge del Vesuvio, assaggiati da noi.</p></div><a class="btn" href="../produttori/le-logge.html">Conosci il produttore →</a></section>',
}


def ponte(k):
    return PONTI.get(k, '') + INVITO


# in fondo a ogni pagina: chi arriva da Google scopre che può tenere Filo Verde sul telefono
PORTALA = '<a class="sv-porta" href="./#sv-telefono"><img src="icona-192.png?v=2" alt="" width="56" height="56" loading="lazy"><span><b>Metti Filo Verde sul telefono</b>È gratis e senza registrazione</span></a>'


def conta(voce):
    return (PORTALA if voce != 'index' else '') + f'<script>try{{navigator.sendBeacon("../conta.php?p=salva-{voce}")}}catch(e){{}}</script>'


def strisce(salta=''):
    return '<nav class="sv-piante" aria-label="Le piante">' + ''.join(f'<a href="{k}.html"><img src="foto/{k}.jpg" alt=""><b>{p["nome"]}</b></a>' for k, p in PIANTE.items() if k != salta) + '</nav>'


def invia(titolo, percorso):
    return f'<p class="condividi-t"><a class="btn" href="https://wa.me/?text={quote(titolo + ". " + NOME + " https://ilfilocorto.it/" + CARTELLA + percorso)}" target="_blank" rel="noopener nofollow">Manda su WhatsApp</a></p>'


def pagina_pianta(k):
    p = PIANTE[k]
    cal = ''.join(f'<section id="{q["id"]}"><h3>{h(q["titolo"])}</h3><p>{h(q["testo"])}</p>{mesi(q["mesi"])}'
                  + (f'<p><a href="{file_potatura(k)}">Come si fa, passo per passo →</a></p>' if q['id'] == 'potare' and k in POTATURA else '') + '</section>' for q in p['domande'])
    return (testa(f'<a href="./">{NOME}</a> / {p["nome"]}', p['nome'], '<p class="grande">Tocca la foto che somiglia alla tua pianta.</p>', foto_grande(k, k))
            + f'<div class="wrap sv-c"><section><h2>Cosa vedi?</h2>{griglia(k, p["sintomi"])}</section>'
            + f'<section><h2>Il calendario {DEL[k]}</h2><p class="sv-chiave"><i></i>In verde i mesi giusti. Per l’acqua, i mesi in cui ne serve di più.</p><div class="sv-cal">{cal}</div></section>' + ponte(k)
            + fonti(sorted({f for s in p['sintomi'] for f in s['fonti']} | set(POTATURA.get(k, {}).get('fonti', [])))) + '</div>' + strisce(k) + conta(k))


SPIEGA = '<p class="grande">Cerca la frase che descrive la tua pianta: sotto trovi la causa e cosa fare.</p>'


def testo_o_elenco(x):
    return f'<p>{h(x)}</p>' if isinstance(x, str) else '<ul>' + ''.join(f'<li>{h(y)}</li>' for y in x) + '</ul>'


def pagina_sintomo(k, s):
    p, n, f = PIANTE[k], len(s['cause']), nome_sintomo(k, s)
    sotto = '<p class="sv-dom">Si può salvare?</p>' + risposta(s, 'p')
    cause = ''.join(f'<article><p class="sv-se">{h(a)}</p><div><h3>{h(b)}</h3><p>{h(c)}</p></div></article>' for a, b, c in s['cause'])
    altri = griglia(k, [x for x in p['sintomi'] if x is not s])
    if k == 'limone':
        cause = cause.replace('«Rami che seccano»', '<a href="limone-rami-secchi.html">Limone con i rami che seccano</a>')
    piu = ''.join(f'<article><h3>{h(t)}</h3><div class="prosa">{testo_o_elenco(x)}</div></article>' for t, x in s.get('piu', []))
    if s.get('vedi'):
        piu += '<article><h3>Leggi anche</h3><div class="prosa">' + ''.join(f'<p><a href="{f}">{h(t)}</a></p>' for f, t in s['vedi']) + '</div></article>'
    piu = f'<section class="sv-cause" id="da-sapere"><h2>Da sapere</h2>{piu}</section>' if piu else ''
    return (testa(f'<a href="./">{NOME}</a> / <a href="{k}.html">{p["nome"]}</a>', s['titolo'], sotto, foto_grande(f, k))
            + f'<div class="wrap sv-c"><section class="sv-cause"><h2>{"Quale somiglia alla tua?" if n > 1 else "Cosa è successo"}</h2>{SPIEGA if n > 1 else ""}{cause}</section>' + piu + invia(s['titolo'], f + '.html')
            + f'<section><h2>Altri problemi {DEL[k]}</h2>{altri}</section>' + ponte(k) + fonti(s['fonti']) + '</div>' + strisce(k) + conta(f))


def pagina_potatura(k):
    p, d = PIANTE[k], POTATURA[k]
    sez = ''.join(f'<h2>{h(t)}</h2>' + testo_o_elenco(x) for t, x in d['sez'])
    return (testa(f'<a href="./">{NOME}</a> / <a href="{k}.html">{p["nome"]}</a>', d['h1'], f'<p class="grande">{h(d["breve"])}</p>', foto_grande(k, k))
            + f'<div class="wrap sv-c"><section>{mesi(d["mesi"])}</section><section class="prosa">{sez}</section>' + invia(d['h1'], file_potatura(k))
            + f'<section><h2>Se qualcosa non va</h2>{griglia(k, [trova(k, i) for i in d["vedi"]])}</section>'
            + f'<section><h2>Le altre potature</h2><div class="sv-pota">{potature(k)}</div></section>' + ponte(k) + fonti(d['fonti']) + '</div>' + conta(file_potatura(k)[:-5]))


def potature(salta=''):
    return ''.join(f'<a href="{file_potatura(k)}"><b>{h(d["h1"])}</b><span>{h(d["breve"].split(",")[0].rstrip("."))}</span></a>' for k, d in POTATURA.items() if k != salta)


def nota_semine():
    """Le semine dell'orto nella ricerca: «quando seminare le carote» porta al mese giusto."""
    import semine
    return [('cosa-piantare.html', 'Cosa piantare e seminare, mese per mese', ' '.join(semine.ORTO), '', [])] + [(semine.file_mese(m), f'Cosa piantare {a}', 'semina seminare orto ' + ' '.join(n for n, v in semine.ORTO.items() if m in v[1]), '', []) for m, a in enumerate(semine.A)]


def tutte():
    """(file, titolo, parole in più per la ricerca, pianta, mesi)"""
    v = []
    for k, p in PIANTE.items():
        v += [(file_sintomo(k, s), s['titolo'], ' '.join(c[0] + ' ' + c[1] for c in s['cause']), k, []) for s in p['sintomi']]
        v += [(dove_domanda(k, q), q['titolo'], '', k, q['mesi'] if q['id'] != 'innaffiare' and len(q['mesi']) < 12 else []) for q in p['domande']]
    return v


def telefono(f, testo, pigra=True):
    return f'<img class="sv-schermo" src="foto/{f}.jpg" alt="{h(testo)}" width="585" height="1140"{" loading=lazy" if pigra else ""}>'


def fascia_pro():
    return ('<section class="sv-pro"><div class="wrap"><div><h2>Se coltivi per lavoro, c’è molto di più</h2><p class="grande">Filo Verde Pro guarda i campi dal satellite, ti dà le ore per trattare e ti dice quanto ti resta in tasca.</p>'
            f'<p><a class="btn" href="{PRO}">Guarda gli strumenti</a></p></div>' + telefono('pro-domande', 'Filo Verde Pro sul telefono: si può trattare, raccogliere, dare acqua?') + '</div></section>')


def pagina_pro():
    prova = 'mailto:info@ilfilocorto.it?subject=' + quote('Vorrei provare Filo Verde Pro')
    fa = [('«A che ora posso trattare?»', 'Guarda vento e pioggia ora per ora, dove sei tu, e ti dà le ore giuste di oggi e domani.'),
          ('«Come stanno le piante?»', 'Guarda il campo dal satellite, lo confronta con un mese prima e ti porta davanti alla zona più debole.'),
          ('«Quando posso raccogliere?»', 'Conta al posto tuo i giorni di carenza dopo ogni trattamento.'),
          ('«Posso vendere il latte?»', 'Dopo una cura conta i giorni di attesa di latte, uova e carne. Ti avvisa anche se la produzione cala e quando nasce un vitello.'),
          ('«Quanto guadagno?»', 'Calcola quanto ti costa un chilo e ti avvisa se hai venduto sotto costo.'),
          ('«Quanta acqua serve?»', 'Ti dà i litri per ogni campo, con il caldo e la pioggia degli ultimi giorni. Per vite, limone, olivo e pomodoro.'),
          ('Il registro si scrive in una frase', '«Ieri ho raccolto 80 chili di limoni»: lo scrivi o lo dici, e finisce nel registro. Poi lo stampi o lo apri con Excel.'),
          ('Le scadenze non scappano', 'Patentino, irroratrice, assicurazione: ti avvisa due mesi prima.')]
    dom = [('Devo scaricare un’altra app?', 'No, è sempre Filo Verde. In alto passi da «Piante» a «La mia azienda».'),
           ('Quanto costa?', 'La prova è gratuita per un mese. Alla fine l’app ti mostra cosa hai raccolto, venduto e guadagnato, e decidi tu se continuare. Il prezzo te lo diciamo prima, e niente si rinnova da solo. Per i primi produttori che entrano nella rete di Filo Corto resta gratis.'),
           ('Dove finiscono i miei dati?', 'Restano sul tuo telefono. Puoi scaricarli quando vuoi e portarli su un altro.'),
           ('Funziona nei campi senza rete?', 'Sì. Senza rete mancano solo il meteo nuovo e le immagini dal satellite.'),
           ('Manda il registro agli enti?', 'No. Ti prepara i dati in ordine, da stampare o da dare al tuo CAA, che ti dice come trasmetterli.'),
           ('Sostituisce il tecnico?', 'No. Ti aiuta a riconoscere un problema in tempo. Per i trattamenti contano l’etichetta e il tuo tecnico, per gli animali la ricetta e il veterinario.')]
    return ('<div class="sv-pro sv-pro-t"><div class="wrap"><div><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">' + NOME + '</a> / Pro</p><h1>Filo Verde Pro</h1><p class="grande">L’app per agricoltori e allevatori: campi, animali, satellite, registro e conti.</p>'
            f'<p class="sv-due-b"><a class="btn" href="{prova}">Chiedi la prova gratuita</a><a href="azienda/">Aprila con un’azienda di esempio</a></p></div>' + telefono('pro-domande', 'La pagina Oggi: si può trattare, raccogliere, dare acqua?', False) + '</div></div>'
            '<div class="wrap sv-c"><section class="sv-cause"><h2>Tu chiedi, lei risponde</h2>' + ''.join(f'<article><p class="sv-se">{a}</p><div><p>{b}</p></div></article>' for a, b in fa) + '</section>'
            '<section class="sv-schermi"><figure>' + telefono('pro-campi', 'I campi e gli animali con il loro stato: tutto bene o da guardare') + '<figcaption><b>Campi e animali</b>A colpo d’occhio, visti dal satellite.</figcaption></figure><figure>'
            + telefono('pro-riepilogo', 'Il riepilogo di 12 mesi: incassato, costi e guadagno') + '<figcaption><b>Il riepilogo</b>Raccolto, venduto, guadagnato. I numeri qui sono di esempio.</figcaption></figure></section>'
            '<section><h2>Prima di provarla</h2>' + ''.join(f'<details class="sv-dd"><summary>{a}</summary><p>{b}</p></details>' for a, b in dom) + '</section>'
            f'<section class="sv-invito"><div><h2>Un mese gratis, poi decidi</h2><p>Scrivici cosa coltivi o allevi, e dove. Ti mandiamo il link che accende la tua azienda dentro Filo Verde.</p></div><a class="btn" href="{prova}">Chiedi la prova gratuita</a></section></div>' + conta(PRO[:-5]))


def pagina_ricerca():
    # prima quelli con la foto del problema, una pianta alla volta
    con = [[(k, s) for s in p['sintomi'] if nome_sintomo(k, s) in FOTO] for k, p in PIANTE.items()]
    giro = [c[i] for i in range(max(map(len, con))) for c in con if i < len(c)]
    senza = ''.join(f'<li><a href="{file_sintomo(k, s)}">{h(s["titolo"])}</a></li>' for k, p in PIANTE.items() for s in p['sintomi'] if nome_sintomo(k, s) not in FOTO)
    filtri = '<div class="sv-filtri" hidden><button type="button" aria-pressed="true" data-k="">Tutte</button>' + ''.join(f'<button type="button" aria-pressed="false" data-k="{k}">{p["nome"]}</button>' for k, p in PIANTE.items()) + '</div>'
    dati = {'voci': [list(v) for v in tutte() + __import__('domande_verdi').voci() + __import__('calcolatori').voci() + nota_semine() + [(PRO, 'Filo Verde Pro, per chi coltiva per lavoro', 'azienda agricola campo campi registro trattamenti trattamento quaderno campagna app allevatore allevamento stalla satellite agricoltore produttore vigneto oliveto limoneto irrigazione costi guadagno raccolto vendere', '', [])]], 'a': __import__('semine').A, 'nomi': {k: p['nome'] for k, p in PIANTE.items()},
            'gioco': [[nome_sintomo(k, trova(k, i)) if nome_sintomo(k, trova(k, i)) in FOTO else k, d, r, g, trova(k, i)['cause'][0][2]] for k, i, d, r, g in GIOCO]}
    blocco = json.dumps(dati, ensure_ascii=False).replace('<', '\\u003c')
    return ('<div class="sv-cop"><div class="wrap"><div><p class="briciole"><a href="../">Filo Corto</a> / ' + NOME + f'</p><h1>Cura le tue piante</h1></div>'
            '<div class="sv-cerca"><p class="grande">Scrivi la pianta e cosa le succede. Ti diciamo perché e cosa fare.</p>'
            '<label class="sv-solo" for="sv-cerca">Cerca pianta e problema</label><input id="sv-cerca" type="search" autocomplete="off" placeholder="Es. limone foglie gialle"><p class="sv-nota" aria-live="polite"></p><ul class="sv-trovati"></ul>'
            '<p id="sv-installa" hidden><button class="btn" type="button">Installa sul telefono</button></p></div></div></div>'
            '<nav class="sv-tre" aria-label="Cosa ti serve"><a href="#sv-male"><b>La pianta sta male</b><span>Confronta le foto</span></a><a href="quando-potare.html"><b>Quando potare</b><span>Pianta per pianta</span></a><a id="sv-semina" href="cosa-piantare.html"><b>Cosa piantare</b><span>Nell’orto</span></a>' + f'<a href="{PRO}"><b>Coltivi o allevi?</b><span>Meteo, satellite, animali</span></a></nav>'
            + '<div class="wrap sv-titolo"><h2>Che pianta hai?</h2></div>' + strisce() +
            f'<div class="wrap sv-c"><section id="sv-male"><h2>Cosa le succede?</h2><p class="grande">Tocca la foto che somiglia di più alla tua pianta.</p>{filtri}<div class="sv-carte" id="sv-tutte">{"".join(carta(k, s) for k, s in giro)}</div><p id="sv-piu" hidden><button class="btn" type="button">Mostra tutte le foto</button></p><p class="sv-altri">Altri problemi, senza foto</p><ul class="sv-elenco">{senza}</ul></section>'
            f'<section><h2>Le domande più cercate</h2><div class="sv-pota sv-due"><a href="foglie-gialle.html"><b>Perché le foglie diventano gialle</b><span>Quasi sempre è l’acqua</span></a>{__import__("domande_verdi").righe("casa")}{__import__("domande_verdi").righe("insetti")}{__import__("domande_verdi").righe("giardino")}</div></section></div>'
            '<section class="sv-mese"><div class="wrap"><div><h2 id="sv-adesso">Quando si pota</h2><p id="sv-mie" hidden></p><button class="btn" id="sv-ics" type="button" hidden>Mettili nel calendario del telefono</button></div><div class="sv-pota" id="sv-fare">' + potature() + '</div></div></section>'
            + '<div class="wrap sv-c"><section><h2>Per chi coltiva e alleva</h2><div class="sv-pota sv-due">' + __import__('calcolatori').righe() + '</div></section></div>'
            + fascia_pro() +
            '<section class="sv-gioco" id="sv-gioco"><img src="foto/pomodoro-fondo-nero.jpg" alt=""><div><h2>Tu la salveresti?</h2><p>Un gioco da un minuto: cinque piante che stanno male, scegli tu cosa fare.</p><button class="btn" type="button">Gioca</button></div></section>'
            '<section class="sv-tel" id="sv-telefono"><div class="wrap"><div><img src="icona-192.png?v=2" alt="" width="88" height="88" loading="lazy"><h2>Metti Filo Verde sul telefono</h2><p>È gratis e senza registrazione. Le pagine che hai già aperto si leggono anche senza rete.</p><p id="sv-metti" hidden><button class="btn" type="button">Installa</button></p></div>'
            '<div class="sv-passi"><div><h3>Android</h3><ol><li>Apri questa pagina con Chrome.</li><li>Tocca i tre puntini in alto a destra.</li><li>Scegli «Aggiungi a schermata Home» o «Installa app».</li></ol></div>'
            '<div id="sv-ios"><h3>iPhone e iPad</h3><ol><li>Apri questa pagina con Safari.</li><li>Tocca Condividi, il quadrato con la freccia in su.</li><li>Scegli «Aggiungi alla schermata Home».</li></ol></div></div></div></section>'
            '<div class="wrap sv-c">' + INVITO + '<details class="sv-cred"><summary>Fonti e autori delle foto</summary><p>Un aiuto per capire, non una diagnosi. Le fonti dei testi sono in fondo a ogni scheda. Foto da Wikimedia Commons, ridimensionate:</p><ul>'
            + ''.join(f'<li>{h(v[0])}: {crediti(f)}</li>' for f, v in FOTO.items()) + '</ul></details></div>'
            f'<script type="application/json" id="sv-dati">{blocco}</script><script src="app.js?v=6" defer></script>' + conta('index'))


def app_json():
    # id fisso: chi l'ha già installata resta con la stessa app anche se cambia la pagina di partenza
    return json.dumps({'id': '/filo-verde/', 'name': 'Filo Verde', 'short_name': 'Filo Verde', 'lang': 'it', 'start_url': './?app', 'scope': './', 'display': 'standalone', 'background_color': '#e8f0ea', 'theme_color': '#e8f0ea',
                       'description': 'Cura le piante di casa e dell’orto, e tieni sul telefono campi e animali della tua azienda.',
                       'shortcuts': [{'name': 'La mia azienda', 'url': 'azienda/'}, {'name': 'Cerca una pianta', 'url': './#sv-cerca'}],
                       'icons': [{'src': 'icona-192.png?v=2', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icona-512.png?v=2', 'sizes': '512x512', 'type': 'image/png'},
                                 {'src': 'icona-piena-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
                       # le vede chi tocca «Installa» su Android, come nella scheda di un negozio di app
                       'categories': ['lifestyle', 'productivity', 'business'],
                       'screenshots': [{'src': f'foto/{f}.jpg', 'sizes': '585x1140', 'type': 'image/jpeg', 'form_factor': 'narrow', 'label': n} for f, n in (
                           ('app-piante', 'Scrivi la pianta e cosa le succede'), ('app-sintomo', 'Leggi perché e cosa fare'), ('pro-domande', 'La mia azienda: cosa fare oggi'), ('pro-campi', 'Campi e animali, visti dal satellite'))]}, ensure_ascii=False, indent=1) + '\n'
