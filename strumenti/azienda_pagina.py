"""La pagina che presenta «La mia azienda», la parte di Filo Verde per chi produce: site/filo-verde/app-agricoltura-gratis.html.

Dal 26/12/2026 è tutto gratis: si paga solo l'assistente (site/ia.php), se uno lo vuole. Quando si accende va tolta la frase «Non è ancora acceso».
Le schermate foto/azienda-*.jpg vengono dall'azienda di esempio: si rifanno quando cambia l'aspetto dell'app (docs/automazione.md).
"""
import piante

h = piante.h
PREZZO = ('4,99', '39')   # al mese e all'anno, IVA compresa: gli stessi di PREZZI in site/ia.php

# cosa produci -> icona (la stessa dell'app), cosa trovi
MESTIERI = [
    ('Uva e vino', 'M9 9.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M13.6 9.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M4.4 9.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M6.7 13.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M11.3 13.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M9 17.5a2.3 2.3 0 104.6 0 2.3 2.3 0 10-4.6 0M11.3 7V3.5M11.3 5c2-2 4-2 5.5-1.3',
     'Le ore giuste per trattare, i gradi del mosto, i lotti delle bottiglie, le date delle dichiarazioni.'),
    ('Olive e olio', 'M8 21c3 0 5-2.6 5-6s-2-6-5-6-5 2.6-5 6 2 6 5 6zM8 9c0-3 2-5 5.5-6M13.5 3c3.5-.5 6 1 7.5 4-3.5.8-6-.8-7.5-4zM12 8.5c3 .3 5 2 6 5-3.2-.2-5.2-1.8-6-5z',
     'Quando potare e trattare, la resa del frantoio, i lotti dell’olio e quanto ti costa un litro.'),
    ('Frutta', 'M12 8c-2.5-1.8-7.5-1-7.5 4.5C4.5 17 7.5 21 9.5 21c1 0 1.5-.6 2.5-.6s1.5.6 2.5.6c2 0 5-4 5-8.5C19.5 7 14.5 6.2 12 8zM12 8c0-2.5 1-4 3.5-5',
     'I lavori mese per mese, il gelo in arrivo, i giorni da aspettare prima di raccogliere.'),
    ('Agrumi', 'M12 3a9 9 0 100 18 9 9 0 000-18zM12 6v12M6.8 9l10.4 6M17.2 9L6.8 15',
     'I litri d’acqua per ogni pianta, gelo e vento forte, cocciniglia e mal secco.'),
    ('Ortaggi', 'M13.5 10.5c2 2 1.5 4-.5 5L4 20l4.5-9c1-2 3-2.5 5-.5zM13.5 10.5L16 8M16 8c-1.5-2-1-4 .5-5.5M16 8c2 1.5 4 1 5.5-.5M8.5 13l2 1.5M7 16l1.5 1',
     'Acqua, concime, lavori che si ripetono e la lista pronta da mandare ai clienti ogni settimana.'),
    ('Cereali e legumi', 'M12 21V9M12 13c-3 0-4.5-1.8-4.5-4.5C10.5 8.5 12 10 12 13zM12 13c3 0 4.5-1.8 4.5-4.5C13.5 8.5 12 10 12 13zM12 18c-3 0-4.5-1.8-4.5-4.5 3 0 4.5 1.5 4.5 4.5zM12 18c3 0 4.5-1.8 4.5-4.5-3 0-4.5 1.5-4.5 4.5zM12 8.5c-1.8-1.8-1.8-3.7 0-5.5 1.8 1.8 1.8 3.7 0 5.5z',
     'Quanto seme e quanto concime per ettaro, il meteo e quanto ti costa un quintale.'),
    ('Foraggio', 'M8 5h9c2.2 0 4 3 4 7s-1.8 7-4 7H8M8 5c-2.8 0-5 3-5 7s2.2 7 5 7 5-3 5-7-2.2-7-5-7zM8 9c-1.2 0-2 1.3-2 3s.8 3 2 3 2-1.3 2-3-.8-3-2-3z',
     'I giorni asciutti di fila per tagliare il fieno e quante balle servono per l’inverno.'),
    ('Latte e formaggi', 'M3 12L15 5c3.5 0 6 3 6 7v7H3zM3 12h18M8 16h.01M13 15h.01M17 16.5h.01',
     'Il latte di ogni giorno, le attese dopo una cura, i parti, la resa del formaggio, i frigoriferi.'),
    ('Carne e salumi', 'M4.5 16C2 11 5 5 11.5 4 17 3.2 21 6.5 20 11c-1.2 5-6 4-8.2 6.3C9.5 19.6 6.3 19.5 4.5 16zM14.5 8a2.2 2.2 0 100 4.4 2.2 2.2 0 000-4.4z',
     'Cure e attese, i nati da marcare in tempo, il fieno, i lotti e le temperature.'),
    ('Uova', 'M12 3c4 0 7 6 7 11a7 7 0 01-14 0c0-5 3-11 7-11z',
     'Le uova di ogni giorno, se calano te ne accorgi subito. E il mangime che sta finendo.'),
    ('Miele', 'M12 8c3 0 4 3 4 6s-2 7-4 7-4-4-4-7 1-6 4-6zM8.5 13h7M8.5 17h7M10 8c-3-5-8-3-7 0s4 3 5 3M14 8c3-5 8-3 7 0s-4 3-5 3',
     'Il censimento di fine anno, quanti vasetti riempi, i lotti e l’etichetta.'),
    ('Conserve e farine', 'M7 3h10v4H7zM7.5 7C6 8 5.5 9 5.5 11v7c0 2 1 3 3 3h7c2 0 3-1 3-3v-7c0-2-.5-3-2-4M5.5 12h13M5.5 17h13',
     'L’etichetta con gli allergeni in evidenza, il lotto, la salamoia e quanto ti costa un vasetto.'),
    ('Erbe, fiori e vivaio', 'M12 11.5a2 2 0 100-4 2 2 0 000 4zM12 7.5c-2.5-2-2-5 0-5s2.5 3 0 5zM12 11.5c-1 2.5-4 3-4.5 1.2S9 10 10.2 10.3M12 11.5c1 2.5 4 3 4.5 1.2S15 10 13.8 10.3M10.2 8.7C7.5 9 5.5 6.8 7 5.5s4 .5 4 2M13.8 8.7c2.7.3 4.7-1.9 3.2-3.2s-4 .5-4 2M12 13v8M12 19c1.500-2.500 3.500-3 6-2.500',
     'Quante piante per ettaro, quanto tenere aperta l’acqua, i lavori fissi e le vendite.')]

FA = [('«Arriva un controllo»', 'Il registro dei trattamenti è già scritto, con tutti i campi della legge e la sigla ufficiale della coltura. Lo mandi in un file o lo stampi. Se manca un dato te lo dice prima.'),
      ('«A che ora posso trattare?»', 'Guarda vento e pioggia ora per ora, dove sei tu, e ti dà le ore giuste. Poi conta i giorni prima della raccolta.'),
      ('«Quanto è grande quel pezzo?»', 'Cammini lungo i bordi con il telefono in mano e hai ettari, metri quadrati e la misura di una volta della tua zona.'),
      ('«Quanto ne metto nella botte?»', 'Sedici conti già pronti: dose, taratura, concime, seme, gradi del mosto, resa, salamoia, prezzo di vendita.'),
      ('«Posso vendere il latte?»', 'Dopo una cura conta i giorni di attesa di latte, uova e carne. Ti avvisa se la produzione cala e quando nasce un vitello.'),
      ('«Che lotto era?»', 'Scrivi un lotto in pochi tocchi: da dove viene, quanto ne hai fatto, a chi l’hai dato. E prepara l’etichetta con gli allergeni in evidenza.'),
      ('«Come stanno le piante?»', 'Guarda i campi dal satellite circa una volta a settimana. Se una parte peggiora te lo dice e ti ci porta con il telefono.'),
      ('«Quanto ci guadagno?»', 'Calcola quanto ti costa un chilo, ti avvisa se hai venduto sotto costo e mette in ordine le vendite senza fattura.'),
      ('«Me ne sono dimenticato»', 'Scadenze di legge, patentino, frigoriferi, lavori fissi, scorte che finiscono: ti scrive la mattina, anche ad app chiusa.'),
      ('«Ho le mani sporche»', 'Tocchi un tasto e parli: «Ho raccolto 80 chili di limoni». Finisce nel registro. E la giornata te la legge ad alta voce.')]

DOMANDE = [
    ('Perché è gratis?', f'Perché vogliamo che la usino in tanti, soprattutto le aziende piccole. Filo Corto cerca produttori italiani da far conoscere alle cucine. A pagamento c’è solo l’assistente, perché ogni sua risposta ha un costo.'),
    ('Devo registrarmi?', 'No. Apri «La mia azienda», tocchi cosa produci e cominci. Niente email, niente password.'),
    ('Va bene per il registro elettronico del 2027?', 'Scrive tutti i dati chiesti dalla legge e li mette in un file che si apre con Excel. Non li manda agli enti: se la tua Regione o il tuo CAA chiedono un altro formato, passi il file a loro. Cosa cambia lo spiega la guida al <a href="../guide/quaderno-di-campagna-digitale.html">quaderno di campagna digitale</a>.'),
    ('Non sono pratico di telefoni: ce la faccio?', 'Sì. I tasti sono grandi, le parole sono le tue e puoi parlare invece di scrivere. Per vedere come si usa c’è la <a href="azienda/#demo">demo di un minuto</a>.'),
    ('Funziona nei campi senza rete?', 'Sì. Senza rete mancano solo il meteo nuovo e le immagini dal satellite.'),
    ('Dove finiscono i miei dati?', 'Restano sul tuo telefono. Se accendi gli avvisi, al nostro server arrivano solo un indirizzo tecnico e l’ora. Se accendi la copia al sicuro, arriva un pacchetto chiuso che noi non possiamo leggere.'),
    ('E se perdo il telefono?', 'Accendi la copia al sicuro: si aggiorna da sola e la riapri su un altro telefono con il tuo codice. Il codice ce l’hai solo tu, quindi scrivilo su un foglio.'),
    ('Devo scaricarla dal negozio delle app?', 'No. La apri dal browser e, se vuoi, la metti sulla schermata del telefono: <a href="./#sv-telefono">ecco come si fa</a>. Va bene anche dal computer.'),
    ('Sostituisce il tecnico?', 'No. Ti aiuta a non dimenticare e a vedere un problema in tempo. Per i trattamenti contano l’etichetta e il tuo tecnico, per gli animali la ricetta e il veterinario.')]


def pagina():
    tel = piante.telefono
    mest = ''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg><div><h3>{n}</h3><p>{t}</p></div></li>' for n, d, t in MESTIERI)
    fa = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in FA)
    schermi = ''.join(f'<figure>{tel("azienda-" + f, alt)}<figcaption><b>{t}</b>{x}</figcaption></figure>' for f, alt, t, x in (
        ('campi', 'I campi, ognuno con attesa, acqua e vigore dal satellite', 'I tuoi campi', 'Puoi raccogliere? Serve acqua? Come sta?'),
        ('registro', 'Il registro dei trattamenti con quello che manca', 'Il registro', 'Ti dice cosa manca e quanti giorni hai.'),
        ('animali', 'La stalla: latte di ogni giorno, attese e nascite', 'La stalla', 'Latte, cure, attese e nascite.'),
        ('laboratorio', 'Il laboratorio: lotti, frigoriferi, pulizie, etichetta', 'Il laboratorio', 'Lotti, frigoriferi, pulizie, etichetta.')))
    return ('<div class="sv-pro sv-pro-t"><div class="wrap"><div><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">' + piante.NOME + '</a> / Per chi coltiva e alleva</p><h1>L’app gratis per la tua azienda agricola</h1>'
            '<p class="grande">Registro, meteo, misure, conti, animali, lotti e scadenze. La apri la mattina e ti dice cosa fare.</p>'
            '<p class="sv-due-b"><a class="btn" href="azienda/">Comincia gratis</a><a href="azienda/#demo">Guarda la demo, un minuto</a></p></div>' + tel('azienda-oggi', 'La pagina Oggi: la cosa più importante e il tasto per dire cosa hai fatto', False) + '</div></div>'
            '<div class="wrap sv-c"><section><h2>Cosa produci?</h2><p class="sv-dopo">Lo tocchi la prima volta e l’app mette davanti solo quello che ti serve.</p><ul class="az-m">' + mest + '</ul></section></div>'
            '<section class="az-fa"><div class="wrap"><h2>Ti risolve la giornata</h2><div>' + fa + '</div></div></section>'
            '<div class="wrap sv-c"><section class="sv-schermi az-s">' + schermi + '</section><p class="piccolo">Schermate dell’azienda di esempio. La trovi anche dentro l’app, per provare senza scrivere niente.</p>'
            '<section class="az-p"><h2>Quanto costa</h2><div><article><b>0 €</b><h3>Tutta l’app</h3><p>Nessun limite di ettari, campi o animali. Nessuna registrazione, nessuna pubblicità. Non è una prova: dopo un mese non si chiude niente.</p><a class="btn" href="azienda/">Comincia gratis</a></article>'
            f'<article><b>{PREZZO[0]} €<small> al mese</small></b><h3>L’assistente, solo se lo vuoi</h3><p>Gli fai una domanda o gli mandi una foto, e risponde guardando i tuoi campi. Le prime 5 risposte sono gratis, senza carta. Con {PREZZO[1]} € prendi tutto l’anno. IVA compresa, smetti quando vuoi.</p>'
            '<p><strong>Non è ancora acceso:</strong> quando parte te lo scriviamo dentro l’app. Per i primi produttori della rete di Filo Corto è gratis.</p></article></div></section>'
            '<section><h2>Prima di cominciare</h2>' + ''.join(f'<details class="sv-dd"><summary>{a}</summary><p>{b}</p></details>' for a, b in DOMANDE) + '</section>'
            '<section><h2>Usa subito un pezzo dell’app</h2><p class="sv-dopo">Questi strumenti funzionano anche da soli, qui sul sito.</p><div class="sv-pota sv-due">' + __import__('conti_pagine').scelti() + '</div></section>'
            '<section class="sv-invito"><div><h2>Comincia con un campo</h2><p>Scrivi il nome e cosa ci coltivi. Bastano due minuti.</p></div><a class="btn" href="azienda/">Comincia gratis</a></section>' + piante.invia('L’app gratis per la tua azienda agricola', piante.PRO) + '</div>' + piante.conta(piante.PRO[:-5]))
