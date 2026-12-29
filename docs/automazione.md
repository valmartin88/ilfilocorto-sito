# Come lavora da solo il sito

Il sito di Filo Corto cresce con tre lavori pianificati. Ognuno parte da zero: la memoria è in questa cartella
(`scaletta.md`, `registro.md`) e nel `README.md`.

## I tre lavori

1. **Una pagina nuova** – ogni martedì. **Una guida già online, migliorata** – ogni giovedì (dal 31/12/2026, vedi `guide-da-rinforzare.md`). **Tre schede della mappa rinforzate** – ogni venerdì (dal 23/12/2026, vedi `mappa-da-rinforzare.md`).
   Queste uscite programmate vanno online da sole (scelta di Val del 29/12/2026): tutto il resto aspetta il suo sì.
   Prende la prima riga `da fare` di `scaletta.md`, controlla i fatti sulle fonti, scrive la pagina, costruisce il sito,
   aggiorna scaletta e registro, pubblica. In coda fa il controllo di salute (sotto).
2. **Contatti da proporre** – ogni mercoledì. Cerca nuovi produttori e «moltiplicatori» (consorzi, GAL, biodistretti,
   mercati contadini) e prepara le righe nel foglio privato dei contatti. **Non invia niente.**
3. **Resoconto** – il primo del mese: salute del sito, pagine uscite, stato della scaletta, bandi aperti da tenere d'occhio.

## Cosa non succede mai senza Val

- Nessuna email e nessun messaggio parte da solo: i contatti si preparano, li approva Val, si inviano uno per volta.
- Nessuna pagina di un produttore esce senza campione assaggiato e testo approvato per iscritto dal produttore (vedi README).
  Dal 29/11/2026 la visita in azienda (il check-up) non serve più per la pagina: serve per il filo d'oro. Sul sito non si scrive più «li visitiamo»
  né «esce dopo campione e check-up».
- Nessuna spesa, nessuna iscrizione, nessuna domanda a bandi.
- Elenchi di contatti e bozze di email non stanno in questo archivio, che è pubblico.

## Come si pubblica una pagina

1. Aggiungere il file nella cartella giusta di `src/` (formato: righe `chiave: valore`, una riga `---`, il corpo HTML).
   - guida: `titolo` (meno di 60 caratteri), `h1`, `desc` (120–160 caratteri), `breve`, `intro`, `data` (AAAA-MM-GG);
   - territorio: gli stessi campi più `zona`;
   - cucine: gli stessi campi della guida;
   - facoltativi per tutte: `foto` (uno dei nomi in `site/foto.php`) e `foto_alt`.
2. `python3 build.py`. Deve finire con «Controlli: collegamenti a posto, nessuna parola vietata».
   Se elenca errori, si correggono prima di pubblicare.
3. Commit su `main` e push. Il server scarica l'archivio al minuto 17 di ogni ora e copia `site/` sul sito.

## Come lo sanno i motori di ricerca

- **Google**: legge `sitemap.xml` (per Filo Verde c'è anche la data e le foto della pagina). Le pagine importanti si segnalano a mano
  da Search Console, dal computer di Val.
- **Bing** (e chi usa il suo archivio, come DuckDuckGo): ci pensa `site/avvisa.php` con IndexNow. Parte da solo alla prima visita dopo che il
  sito è cambiato e manda solo le pagine nuove o cambiate. Se il servizio rifiuta, riprova da solo dopo 10 minuti, un'ora, sei ore e un giorno.
  Per vedere com'è andata, e il motivo se è andata male, si apre `https://ilfilocorto.it/avvisa.php`.
- **Filo Verde**: le pagine senza una foto loro hanno un cartello con il titolo, fatto da `strumenti/condividi.cjs`. Se cambia un titolo va
  rilanciato, poi di nuovo `python3 build.py`. Se cambiano i testi si aggiorna `AGGIORNATA` in `strumenti/piante.py`.

## Regole dei testi

- Italiano semplice, frasi brevi. Nessuna data del piano.
- La rete è aperta ai produttori di tutta Italia (deciso da Val il 28/11/2026): non si scrive più «si parte dal Lazio» né «rete in costruzione».
  «Lazio» si usa solo quando è l'argomento della pagina (territori e prodotti del Lazio).
- I primi produttori sono in rete: non si scrive più «nessun prodotto è ancora in vendita». Si ordina direttamente al produttore.
- Frase del sito: «Produttori italiani, scelti da esperti del gusto». Filo Corto li assaggia, li visita e li presenta a chi compra per mestiere.
- Nessuna vendita promessa. Del margine si dice solo: «un eventuale margine sugli ordini, solo con un accordo scritto», senza percentuali.
- Check-up gratuito solo «per i primi produttori». Non è una certificazione.
- Solo materie prime italiane: è una regola della rete, non una certificazione.
- Mai la parola «verificato». Nessun numero di telefono. Nei testi nessun riferimento ad altri progetti
  (l'unico legame è nel piede del sito: «Un progetto SicuroFood», deciso da Val il 28/11/2026).
- L'intelligenza artificiale si nomina per quello che fa: scrive le guide su fonti ufficiali, prepara bozze, tiene in ordine
  ricerche e resoconti. Le visite e le scelte sulla rete restano a una persona: mai scrivere che l'IA controlla, certifica o decide.
- Si nomina solo la tecnologia che usiamo davvero (il QR dei produttori, l'IA per il lavoro d'ufficio).
- Dal 29/11/2026 (Val): niente sezioni o frasi che raccontano «l'IA lavora in ufficio» o «cosa fa l'IA». L'IA resta dichiarata solo
  nella riga sotto il titolo delle guide («Scritta con l'aiuto dell'intelligenza artificiale, su fonti ufficiali»), in una domanda frequente e nell'informativa privacy.
- Nessun nome di azienda privata nelle guide, nei territori e nelle pagine per le cucine.
- Ogni norma, numero, obbligo e ogni DOP/IGP/DOC/PAT si scrive solo dopo averlo trovato su una fonte ufficiale o affidabile
  (Regione Lazio, ARSIAL, disciplinari, Gazzetta Ufficiale, ministeri, ISTAT). Se la conferma non c'è, non si scrive.
- Le fonti usate vanno nel `registro.md`.

## Controllo di salute (a ogni giro)

Prima parte, sempre (non serve nessun permesso, si fa sui file del repository):
- `python3 build.py` finisce con «Controlli: collegamenti a posto, nessuna parola vietata».
- La pagina uscita nel giro precedente esiste in `site/` ed è nella `site/sitemap.xml`; `git push` è riuscito
  (il server copia `site/` online al minuto :17 di ogni ora, quindi una pagina spinta su GitHub va online da sola).
- Nel registro si scrive «controllo di salute fatto sui file». Non è un'anomalia se la parte online non si può fare.

Seconda parte, solo se la lettura delle pagine web è permessa in quel giro (se non lo è, si salta senza segnalarlo):
- La pagina uscita nel giro precedente è online? (indirizzo nel registro)
- `https://ilfilocorto.it/` risponde e mostra le ultime uscite?
- `https://ilfilocorto.it/versione.txt` dice la stessa ora di `site/versione.txt` nel repository (o una più recente)?
  Se è più vecchia di due ore, la copia automatica non sta portando online le modifiche: è un'anomalia vera.
  Attenzione: il lettore web può mostrare copie vecchie delle pagine già lette; versione.txt serve proprio a evitarlo.
- `https://ilfilocorto.it/foto.php?stato=1` deve dire «ok» per le dieci foto elencate in `strumenti/foto-sul-server.txt`.
  Se una risulta «manca», il sito mostra un disegno al suo posto: annotarlo nel registro e dirlo a Val (va rimessa a mano).
- Anomalie che durano due giri di fila: scriverle a Val in una riga.

## Lavori che richiedono il computer di Val (browser con accesso già fatto)

- Leggere Search Console e annotare le ricerche nel registro.
- Inviare le email approvate dalla casella di Filo Corto.
- Accorciare l'intervallo con cui il server scarica l'archivio.

## Avvisi sul telefono di Filo Verde (dal 24/12/2026)

- `site/avvisi.php` manda un segnale **vuoto** all'ora scelta (tra 0 e 9 minuti dopo, al massimo tre ore in ritardo, una volta al giorno). Il testo lo scrive
  il telefono: `sw.js` legge i dati lasciati dall'app e chiede il meteo. Sul server ci sono solo l'indirizzo tecnico, le ore e due date: `filocorto-dati/avvisi-telefono.json`.
- **Chi lo fa partire**: un'operazione pianificata nel cPanel di Serverplan («Processi Cron»), ogni 5 minuti, aggiunta il 24/12/2026:
  `/usr/local/bin/php …/public_html/avvisi.php`. L'esito dell'ultimo giro è in `filocorto-avvisi.log`, nella cartella principale del server.
  Senza, parte solo quando qualcuno visita il sito (da `conta.php`): di notte non basta.
- Aprirlo tante volte non fa danni: ogni avviso parte una volta sola. Le chiavi le crea da solo la prima volta, nello stesso file: se il file si perde, l'app si iscrive di nuovo da sola quando la si apre.
- La logica del testo è in `site/filo-verde/avvisi.js`, copiata dentro «La mia azienda» quando la si monta. Se cambia: rimontare la pagina e alzare di uno `avvisi.js?v=` in `sw.js`.
- iPhone: solo dall'app messa sulla schermata Home (iOS 16.4 o più nuovo). iPhone toglie il permesso a chi riceve un segnale e non mostra niente: per questo l'avviso si mostra sempre, senza suono se non c'è niente di urgente.

## Copia al sicuro di Filo Verde

- `site/copia.php` conserva in `filocorto-dati/copie` i dati che il telefono ha già chiuso (AES-GCM, chiave ricavata dal codice con PBKDF2). Il codice non arriva mai al
  server: chi lo perde non recupera i dati, e noi non possiamo aiutarlo. Il nome del file non basta per leggere o cancellare una copia.
- Si aggiorna da sola 20 secondi dopo l'ultimo cambiamento. Non scrive sopra se un altro telefono ha cambiato la copia o se qui c'è meno della metà delle cose: chiede.
- Le foto del registro non ci sono: per quelle c'è la copia su file in «I tuoi dati». Le copie ferme da un anno si cancellano da sole.
- Se cambia il modo di chiudere i dati (`chiaveC`, `chiudiC`), le copie già fatte vanno ancora aperte: aggiungere il modo nuovo, non sostituire il vecchio.

## Calendario, satellite e vendite di Filo Verde

- **Di stagione**: i lavori di 14 colture sono in `CAL`, le fonti in `CALF`. Ogni riga è `chiave|lavoro|dal|al|tipo|perché|quanto spesso`. Niente dosi e niente prodotti. I periodi
  valgono per pianura e collina: prima della primavera vanno riletti da un agronomo. `S.cal['campo|chiave']` è l'ultimo anno chiuso (9999 = non serve mai).
- **Satellite da solo**: ad app aperta, al massimo una volta al giorno e solo se l'ultima immagine ha almeno 5 giorni, cerca un'immagine senza nuvole (circa 5 MB). `peggioS` confronta ogni
  punto con circa un mese prima: avvisa solo se una zona perde almeno 8 punti e almeno 8 più del resto del campo. Non parte con il risparmio dati o la rete lenta.
  Ad app chiusa `sw.js` guarda solo se l'elenco delle immagini ne ha una nuova, e lo scrive nell'avviso.
- **Vendite**: la pagina legge le vendite già nel registro. `r.fat` = fattura fatta, `S.cli[cliente]` = con questo cliente non serve, `S.nof` = le fatture le fa chi compra. Il promemoria esce in
  «Oggi» nei primi 10 giorni del mese e nell'avviso del giorno 1. Non è un documento fiscale e non dà consigli fiscali: tenerlo scritto nella pagina.

## Visite, clic e moduli (dal 23/12/2026)

`conta.php` conta anche le pagine della mappa, i clic verso candidatura, richiesta e WhatsApp; `invia.php` conta i moduli arrivati e quali prodotti chiedono le cucine.
Tutto in https://ilfilocorto.it/conta.php?stato=1 : il resoconto mensile riporta a Val anche questi numeri. «Prodotti chiesti dalle cucine» serve per gli inviti ai produttori.

Ingresso dei produttori: candidatura, campione, assaggio, POI la scheda di adesione (`scheda.html`). Prima dell'assaggio non si chiede la scheda.

## Visite alle pagine dei produttori

Ogni pagina in `produttori/` chiama `conta.php` all'apertura (senza cookie né IP). I numeri per mese sono in
https://ilfilocorto.it/conta.php?stato=1 : il resoconto mensile li legge e li riporta a Val, che può girarli ai produttori.
- Dal 29/11/2026 (Val): sul sito non si scrive che gli assaggiatori sono anonimi né si fa il paragone con gli ispettori delle guide.

## Pagine «Cerchiamo produttori di…» (decise da Val il 30/11/2026)

Sono pagine di richiamo per i produttori (cartella src/guide/). Dicono in modo concreto:
- che cosa cerchiamo in quella categoria (prodotti che si conservano e viaggiano, materie prime italiane, formati per la ristorazione);
- che cosa chiede chi compra per mestiere in quella categoria (schede, lotti, formati, continuità), verificato su fonti ufficiali;
- come si entra: candidatura gratuita, campione da assaggiare, pagina in vetrina solo se approvata dal produttore.
Chiudono con l'invito a candidarsi (../produttori.html#candidati). Nessuna vendita promessa, nessun nome di azienda, nessun numero di produttori.

## Mail di benvenuto ai produttori che entrano in vetrina (decisa da Val il 30/11/2026)

Quando la pagina di un produttore esce, la mail che la annuncia chiude con una richiesta: «Se conoscete un altro produttore
che stimate e che fa le cose come voi, segnalatecelo: gli scriviamo dicendo che ci avete parlato voi.» La segnalazione si
annota nel foglio dei contatti (colonna Note: «segnalato da …»); l'invito al produttore segnalato lo approva Val.

Nella stessa mail, prima della richiesta di segnalazione (deciso da Val il 01/12/2026): «Se volete, mettete sul vostro sito
un collegamento alla vostra pagina su Filo Corto: chi vi trova lì può vedere come vi presentiamo.» con l'indirizzo della pagina.
Serve anche a Google: un link da un'azienda vera pesa più di un articolo in più. Nessun obbligo e nessun sollecito.


## Inviti ai produttori: frase di chiusura e auguri di Natale (decisi da Val il 02/12/2026)

- Dagli inviti del 02/12/2026 in poi la chiusura è: «Se la proposta non vi interessa, basta rispondere «no»: non vi scriveremo più.»
- I 47 contattati fino al 01/12 hanno ricevuto «non serve rispondere: non vi scriveremo più»: a loro NON si scrive più, nemmeno per gli auguri.
- Auguri di Natale: una sola mail, tra il 15 e il 18 dicembre, solo a chi è stato invitato dal 02/12 in poi e non ha risposto.
  Contenuto: auguri + un consiglio pratico vero (es. le 3 cose che uno chef guarda in un campione o in un'etichetta) con link a una guida;
  l'invito resta in una riga in fondo. Testo da far approvare a Val prima dell'invio. Chi non risponde nemmeno a quella non si ricontatta mai più.
- Chi non risponde a un invito per due settimane: nel foglio contatti stato «Nessuna risposta» (nota con la data).

## Collegamenti tra le guide (23/12/2026)
Google mette da parte le pagine nuove che ricevono pochi collegamenti: il 23/12 aveva letto ma non ancora messo tra i risultati il quaderno di campagna (6 collegamenti) e la partita IVA agricola (3), mentre le guide con più di 20 c'erano già. Da allora le «Altre guide» in fondo a ogni guida sono scelte per argomento (elenco VICINE in build.py, oppure campo «vicine» nell'intestazione della guida).
Per ogni guida nuova: scrivere «vicine» e aggiungere la guida nuova alle «vicine» di almeno due guide dello stesso argomento.

## Filo Verde tutta gratis (26/12/2026)

Regola di Val (26/12): l'app è tutta gratis, si paga solo l'assistente. Sostituisce la vecchia regola della Pro a pagamento.

**Sorgenti dell'app.** Non si modifica `site/filo-verde/azienda/index.html`. Si modificano `src.html` e i pezzi in `pezzi/`, poi `./fai.sh` senza argomenti monta l'app e ricostruisce il sito. Copia in `/mnt/project-files/filo-verde-2612/sorgenti/`. Le cartelle vecchie e gli script in `passi/` sono già serviti: non rilanciarli.

**Pagine.**
- `strumenti/azienda_pagina.py`: la presentazione, `app-agricoltura-gratis.html`. Il vecchio indirizzo `filo-verde-pro.html` ci rimanda.
- `strumenti/conti_pagine.py`: calcoli, calendario lunare, scadenze, codici EPPO. I conti sono in `strumenti/conti.json` e `site/filo-verde/conti.js`, gli stessi dell'app.
- `strumenti/colture.json`: esce da `pezzi/colture.js`.
- Titolo cambiato o pagina nuova: `build.py`, poi `node strumenti/condividi.cjs CARATTERI`, poi di nuovo `build.py`.

**Ogni anno, a dicembre.** In `conti_pagine.py` cambiare `ANNO`, `AGGIORNATA` e `CONTROLLO`, ricontrollare le scadenze sulle fonti (anche in `pezzi/scadenze.js`), poi `build.py`, `node strumenti/luna_pdf.cjs CARATTERI` per il foglio da stampare e di nuovo `build.py`.

**Per accendere l'assistente** (`site/ia.php`, oggi spento). Chiavi e conti li crea e li inserisce solo Val.
1. Chiave Anthropic con tetto di spesa mensile.
2. Stripe: due link di pagamento (4,99 € al mese, 39 € l'anno), portale clienti, chiave limitata alla sola lettura di sessioni e abbonamenti. Dopo il pagamento il link torna a `https://ilfilocorto.it/filo-verde/azienda/?sessione={CHECKOUT_SESSION_ID}#assistente`.
3. Sul server il file `../filocorto-dati/ia.php`, fuori dal sito: `<?php return ['chiave'=>'','tetto_mese'=>20,'stripe'=>'','link'=>['mese'=>'','anno'=>'','gestisci'=>''],'rete'=>[],'tetto_prove'=>8];`
4. Prima: IVA, condizioni di vendita e recesso con il commercialista; privacy aggiornata (domande e foto vanno ad Anthropic, che le conserva fino a 30 giorni; i pagamenti li gestisce Stripe).
5. Togliere «Non è ancora acceso» da `azienda_pagina.py`.

## Protezioni di Filo Verde (27/12/2026)

- `strumenti/sicurezza.py`, chiamato da `build.py`, scrive in ogni pagina di `site/filo-verde/` e `site/filo-verde-pro/` l'elenco di ciò che la pagina può eseguire e contattare (meta Content-Security-Policy). I codici in pagina sono riconosciuti dalla loro impronta: dopo ogni modifica va sempre rilanciato `build.py`, altrimenti il codice nuovo resta bloccato.
- Servizi esterni ammessi: `api.met.no` (meteo) e l'archivio delle immagini Sentinel (satellite). Per aggiungerne uno va scritto lì a mano.
- `site/conta-lib.php`: intestazioni di sicurezza e limite orario per indirizzo su copie nuove (8) e iscrizioni agli avvisi (12). Dell'indirizzo si tiene solo un'impronta, per un'ora.
- «La mia azienda» non si apre dentro la pagina di un altro sito.
