#!/usr/bin/env python3
"""«È italiano davvero?»: scrive src/pagine/e-italiano-davvero.html (lo chiama build.py, come pagine.py).

Per ogni prodotto: le frasi che si leggono in etichetta e cosa vogliono dire sull'origine. Si spiega l'etichetta, non si giudicano
le marche: nessun nome di azienda tra le frasi. Tutto il testo sta nell'HTML (si legge anche senza JavaScript).
Ogni regola va ricontrollata sulle fonti quando si cambia CONTROLLATA. Attenzione: i decreti su riso, pasta e derivati del pomodoro
hanno una scadenza (31/12/2026, prorogata più volte): se cambia, aggiornare SCADENZA.
"""
import pathlib
from urllib.parse import quote

CONTROLLATA = '22 dicembre 2026'
SCADENZA = ('Per riso, pasta e derivati del pomodoro l\'obbligo italiano di indicare l\'origine è fissato fino al 31 dicembre 2026. '
            'Finora è stato prorogato più volte.')
INDIRIZZO = 'https://ilfilocorto.it/e-italiano-davvero.html'

SI, PARTE, NONDICE, NO = ('si', 'Sì.'), ('parte', 'In parte.'), ('boh', 'Non te lo dice.'), ('no', 'No.')
CANDIDATI = 'produttori.html#candidati'


def disegno(tratti):
    return f'<svg viewBox="0 0 48 48" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{tratti}</svg>'


# id, nome, domanda, dove guardare, disegno, frasi [(in etichetta, esito, spiegazione)], occhio a, (testo, collegamento, bottone)
PRODOTTI = [
    ('olio', 'Olio', 'Olio extravergine', 'Sul davanti, vicino al nome «olio extravergine di oliva». Qui l\'origine è obbligatoria.',
     '<path d="M20 5h8v7c0 3 6 5 6 11v17a3 3 0 0 1-3 3H17a3 3 0 0 1-3-3V23c0-6 6-8 6-11z"/><path d="M14 27h20M14 37h20"/>',
     [('«Italiano», «100% italiano» o «Origine Italia»', SI, 'Le olive sono state raccolte in Italia e anche il frantoio è in Italia.'),
      ('DOP con il nome di una zona italiana', SI, 'Olive e frantoio sono in quella zona. Cerca il bollo rosso e giallo della DOP.'),
      ('«Miscela di oli di oliva originari dell\'Unione europea»', NONDICE, 'Sono oli di più Paesi europei messi insieme. Quali Paesi, e quanto di ognuno, la frase non lo dice.'),
      ('«Miscela di oli di oliva originari e non originari dell\'Unione»', NONDICE, 'Dentro ci sono anche oli di Paesi fuori dall\'Unione europea. Quali, la frase non lo dice.'),
      ('«Ottenuto in Italia da olive raccolte in…» un altro Paese', NO, 'Il frantoio è in Italia, le olive no.')],
     '«Imbottigliato in Italia» dice solo dove è stata riempita la bottiglia.',
     ('Fai olio con le tue olive, in Italia?', CANDIDATI, 'Candidati')),
    ('passata', 'Passata', 'Passata di pomodoro', 'Spesso sul retro. Cerca la parola «pomodoro» seguita dal nome di un Paese o di una regione.',
     '<path d="M16 5h16v6H16z"/><path d="M17 11c0 4-4 5-4 10v19a3 3 0 0 0 3 3h16a3 3 0 0 0 3-3V21c0-5-4-6-4-10"/><circle cx="24" cy="29" r="6"/><path d="M24 23v-2.500M21.500 21.500 24 23l2.500-1.500"/>',
     [('«Origine del pomodoro: Italia»', SI, 'Il pomodoro è stato coltivato e trasformato in Italia.'),
      ('Zona di coltivazione: una regione italiana', SI, 'Il pomodoro fresco viene da quella regione.'),
      ('«Paese di coltivazione del pomodoro: UE» o «UE e non UE»', NONDICE, 'Il Paese preciso non c\'è. Se invece leggi solo «non UE», il pomodoro non è italiano.'),
      ('«Paese di trasformazione: Italia», ma coltivazione in un altro Paese', NO, 'In Italia c\'è la fabbrica. Il pomodoro è cresciuto altrove.'),
      ('Solo «Prodotto in Italia»', NONDICE, 'Parla della lavorazione, non del campo. Cerca la riga con «coltivazione» o «origine del pomodoro».')],
     'Il disegno di un pomodoro al sole non è un\'indicazione di origine.',
     ('Una passata fatta dove cresce il pomodoro, a Terzigno, sul Vesuvio.', 'produttori/le-logge.html', 'Conosci Le Logge')),
    ('riso', 'Riso', 'Riso', 'Spesso sul retro o sul fianco. La parola da cercare è «coltivazione».',
     '<path d="M24 44V20"/><path d="M24 20c-4-3-4-9 0-14 4 5 4 11 0 14zM24 29c-6 0-9-3-10-9 6 0 10 3 10 9zM24 29c6 0 9-3 10-9-6 0-10 3-10 9zM24 38c-6 0-9-3-10-9 6 0 10 3 10 9zM24 38c6 0 9-3 10-9-6 0-10 3-10 9z"/>',
     [('«Origine del riso: Italia»', SI, 'È stato coltivato, lavorato e confezionato in Italia.'),
      ('«Paese di coltivazione del riso: Italia»', SI, 'Il riso è cresciuto in Italia. Le righe accanto ti dicono dove è stato lavorato e confezionato.'),
      ('«Paese di coltivazione del riso: UE» o «UE e non UE»', NONDICE, 'Il Paese preciso non c\'è. Se invece leggi solo «non UE», il riso non è italiano.'),
      ('«Paese di confezionamento: Italia», ma coltivazione in un altro Paese', NO, 'In Italia è stato messo nel pacco. È cresciuto altrove.'),
      ('Solo «Carnaroli» o «Arborio»', NONDICE, 'È il nome della varietà, non del posto. Cerca la riga con «coltivazione» o «origine del riso».')],
     'Una risaia disegnata sul pacco non dice dov\'è il campo.',
     ('Riso coltivato nel Vercellese, da una rete di agricoltori.', 'produttori/la-libellula.html', 'Conosci La Libellula')),
    ('pasta', 'Pasta', 'Pasta di semola', 'Spesso sul retro o sul fianco. La parola da cercare è «grano».',
     '<path d="M15 5v38M21 5v38M27 5v38M33 5v38"/><path d="M11 20h26v8H11z" fill="#fff"/>',
     [('«Paese di coltivazione del grano: Italia»', SI, 'Il grano è cresciuto in Italia. La riga «Paese di molitura» ti dice dove è diventato semola.'),
      ('«Italia e altri Paesi UE» o «e altri Paesi non UE»', PARTE, 'Almeno metà del grano è italiano. Il resto viene da fuori.'),
      ('«Paese di coltivazione del grano: UE» o «UE e non UE»', NONDICE, 'Il Paese preciso non c\'è. Se invece leggi solo «non UE», il grano non è italiano.'),
      ('«Paese di molitura: Italia», ma coltivazione in un altro Paese', NO, 'In Italia c\'è il mulino. Il grano è cresciuto altrove.'),
      ('Solo il bollo IGP', NONDICE, 'IGP vuol dire che almeno una fase si fa in quella zona. Il grano può venire da un altro posto: guarda «Paese di coltivazione».')],
     '«Trafilata al bronzo» ed «essiccata lentamente» dicono come è fatta, non da dove viene il grano.',
     ('Fai pasta con grano italiano?', CANDIDATI, 'Candidati')),
    ('miele', 'Miele', 'Miele', 'Sull\'etichetta del vasetto cerca «Paese d\'origine» o l\'elenco dei Paesi.',
     '<path d="M13 6h22v6H13z"/><path d="M15 12c-3 2-5 5-5 9v17a5 5 0 0 0 5 5h18a5 5 0 0 0 5-5V21c0-4-2-7-5-9"/><path d="m24 20 6 3.500v7L24 34l-6-3.500v-7z"/>',
     [('«Paese d\'origine: Italia» o «Miele italiano»', SI, 'Le api lo hanno raccolto in Italia.'),
      ('Più Paesi con le percentuali, e c\'è l\'Italia', PARTE, 'I Paesi sono in ordine, dal più presente al meno presente. La percentuale accanto a «Italia» ti dice quanto è italiano.'),
      ('Uno o più Paesi, e l\'Italia non c\'è', NO, 'È stato raccolto altrove, anche se il vasetto è stato riempito in Italia.'),
      ('«Miscela di mieli originari e non originari dell\'Unione europea»', NONDICE, 'È la formula vecchia. Dal 14 giugno 2026 servono i nomi dei Paesi, ma i vasetti etichettati prima si possono vendere fino a esaurimento.'),
      ('Solo «Confezionato in Italia»', NONDICE, 'Dice dove è stato riempito il vasetto. Cerca il Paese di raccolta.')],
     'Sulle bustine sotto i 30 grammi, come quelle della colazione in hotel, può esserci solo una sigla: IT vuol dire Italia.',
     ('Hai le tue api, in Italia?', CANDIDATI, 'Candidati')),
]

FONTI = [
    ('Olio', 'Regolamento delegato (UE) 2022/2104', 'https://eur-lex.europa.eu/eli/reg_del/2022/2104/oj?locale=it'),
    ('Passata', 'D.M. 17 febbraio 2006 e D.M. 16 novembre 2017', ''),
    ('Riso e pasta', 'due D.M. del 26 luglio 2017', ''),
    ('Proroga al 31 dicembre 2026', 'Camera di commercio di Torino', 'https://portale-etichettatura.lab-to.camcom.it/news/2026/2/12/decreti-origine-nuova-proroga-al-31-dicembre-2026/'),
    ('Miele', 'D.Lgs. 179/2004, modificato dal D.Lgs. 207/2025', 'https://www.normattiva.it/eli/id/2026/01/05/26G00001/CONSOLIDATED'),
    ('DOP e IGP', 'Commissione europea', 'https://agriculture.ec.europa.eu/farming/geographical-indications-and-quality-schemes/geographical-indications-and-quality-schemes-explained_it'),
    ('Richiami all\'Italia', 'Regolamento (UE) 1169/2011, art. 26, e Regolamento (UE) 2018/775', ''),
    ('Codice a barre', 'GS1 Italy, guida pratica 2024', 'https://gs1it.org/content/public/59/21/5921c86f-fed0-4de8-9836-172e1ec8092e/guida_pratica_uso_codici_a_barre_2024.pdf'),
]


def scheda(p):
    chiave, _, nome, dove, _, frasi, occhio, (testo, link, bottone) = p
    righe = ''.join(f'<details name="{chiave}"><summary>{frase}</summary><div class="esito-i {e[0]}"><b>{e[1]}</b><p>{perche}</p></div></details>'
                    for frase, e, perche in frasi)
    messaggio = quote(f'{nome}: è italiano davvero? Guarda cosa dice l\'etichetta: {INDIRIZZO}#{chiave}')
    return (f'<section class="scheda-i" id="{chiave}" aria-labelledby="t-{chiave}"><h2 id="t-{chiave}">{nome}</h2><p class="dove"><b>Dove guardare.</b> {dove}</p>'
            f'<h3>Cosa c\'è scritto sulla tua etichetta?</h3><div class="frasi">{righe}</div>'
            f'<p class="occhio"><b>Occhio.</b> {occhio}</p>'
            f'<p class="dopo-i"><a class="btn" href="https://wa.me/?text={messaggio}" rel="noopener">Manda su WhatsApp</a></p>'
            f'<p class="rete-i">{testo} <a href="{link}">{bottone} →</a></p></section>')


SCRIPT = ('<script>(function(){var s=[].slice.call(document.querySelectorAll(".scheda-i")),t=document.querySelectorAll(".scelta-i a");'
          'function mostra(scorri){var h=location.hash.slice(1),c=s.filter(function(x){return x.id===h})[0];if(!c&&scorri)return;c=c||s[0];'
          's.forEach(function(x){x.hidden=x!==c});t.forEach(function(a){if(a.hash==="#"+c.id)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});'
          'if(scorri)c.scrollIntoView()}'
          'addEventListener("hashchange",function(){mostra(true)});mostra(false);if(location.hash)mostra(true)})();</script>')


def corpo():
    scelte = ''.join(f'<a href="#{p[0]}">{disegno(p[4])}<span>{p[1]}</span></a>' for p in PRODOTTI)
    fonti = ''.join(f'<li>{cosa}: ' + (f'<a href="{u}" rel="noopener">{nome}</a>' if u else nome) + '</li>' for cosa, nome, u in FONTI)
    return ('<div class="wrap"><div class="capo capo-i"><h1>È italiano davvero?</h1>'
            '<p class="grande">Scegli il prodotto e tocca la frase che leggi in etichetta.</p>'
            f'<nav class="scelta-i" aria-label="Scegli il prodotto">{scelte}</nav></div></div>'
            '<div class="wrap"><div class="schede-i">' + ''.join(scheda(p) for p in PRODOTTI) + '</div></div>'
            '<section class="sez"><div class="wrap"><div class="testa"><h2>Tre indizi che non bastano</h2></div><div class="indizi">'
            '<div><h3>Il tricolore</h3><p>Se la confezione richiama l\'Italia e l\'ingrediente principale viene da un altro Paese, di regola l\'etichetta deve dirlo. '
            'Cerca quella frase. Per i marchi registrati e per DOP e IGP questa regola non vale.</p></div>'
            '<div><h3>Il codice a barre che comincia con 80</h3><p>Non indica da dove viene il prodotto.</p></div>'
            '<div><h3>«Prodotto in Italia»</h3><p>Può parlare solo della lavorazione. Per la materia prima cerca «origine», «coltivazione» o «raccolta».</p></div>'
            '</div></div></section>'
            '<section class="sez bianca"><div class="wrap"><div class="prosa piccola-i"><p>Qui spieghiamo l\'etichetta, non giudichiamo le marche. '
            'Un prodotto che viene da un altro Paese può essere buono: conta saperlo.</p>'
            f'<details><summary>Regole e fonti</summary><p>Controllate il {CONTROLLATA}. {SCADENZA} Questi decreti non valgono per i prodotti fabbricati '
            f'in altri Paesi: per questo su qualche confezione la riga può mancare.</p><ul>{fonti}</ul></details></div></div></section>' + SCRIPT)


def scrivi():
    testa = ('titolo: È italiano davvero? Come leggere l\'origine in etichetta\n'
             'desc: Olio, passata, riso, pasta e miele: tocca la frase che leggi in etichetta e scopri da dove viene la materia prima. Gratis, dal telefono, senza registrarsi.\n'
             '---\n')
    (pathlib.Path(__file__).resolve().parent.parent / 'src/pagine/e-italiano-davvero.html').write_text(testa + corpo() + '\n', encoding='utf-8')


if __name__ == '__main__':
    scrivi()
