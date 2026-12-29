# Scaletta delle uscite

È la memoria del lavoro automatico sui contenuti: ogni giro parte da zero e legge questo file.

**Ritmo (scelto da Val il 29/12/2026).** Un articolo nuovo a settimana, il martedì. Il giovedì si migliora una guida già online (`docs/guide-da-rinforzare.md`). Il venerdì si rinforzano 3 schede della mappa (`docs/mappa-da-rinforzare.md`).
Le date nella colonna «uscita prevista» valgono solo come ordine: si prende sempre la prima riga `da fare`.

**Regola.** Prendi la PRIMA riga con stato `da fare`, scrivi e pubblica quella pagina, poi cambia lo stato in `fatta AAAA-MM-GG`.
Non saltare righe e non cambiare l'ordine, salvo indicazione di Val. La colonna «uscita prevista» è il calendario deciso con Val il 28/11/2026
(martedì e venerdì fino a fine gennaio 2027): se un giro salta, si recupera al giro dopo senza saltare la riga. Quando restano meno di 6 righe `da fare`, aggiungine 6 in fondo
(vedi «Come scegliere le nuove»), mantenendo l'alternanza dei tipi.

Tipi di pagina:
- **guida** → `src/guide/<slug>.html` – per i piccoli produttori che vogliono vendere alla ristorazione;
- **territorio** → `src/territori/<slug>.html` – una zona d'Italia (prima quelle dei produttori già invitati): cosa si produce, cosa cerca la ristorazione;
- **cucine** → `src/cucine/<slug>.html` – un prodotto italiano visto da chi compra: denominazioni, stagione, formati, cosa chiedere.

I titoli sono di lavoro. Denominazioni, norme e numeri si scrivono solo dopo averli controllati sulle fonti (vedi `automazione.md`).

| n | uscita prevista | tipo | slug | titolo di lavoro | chi la cerca | stato |
|---|---|------|------|------------------|--------------|-------|
| 1 | mar 01/12/2026 | guida | vendere-formaggi-ai-ristoranti | Vendere formaggi a ristoranti e hotel | caseifici e allevatori: «vendere formaggi ai ristoranti», «fornitore formaggi ristoranti» | fatta 2026-12-01 |
| 2 | ven 04/12/2026 | cucine | riso-italiano-per-la-ristorazione | Riso italiano per la ristorazione: Carnaroli, Baldo e gli altri | chef e F&B: «riso per risotti ristorante», «Carnaroli o Arborio»; rimanda a «I produttori della rete» | fatta 2026-12-04 |
| 3 | mar 08/12/2026 | guida | cerchiamo-produttori-di-formaggi-stagionati | Cerchiamo produttori di formaggi stagionati | caseifici e pastori: «vendere formaggio stagionato», «come farsi conoscere dai ristoranti»; pagina di richiamo, chiude con la candidatura | fatta 2026-12-08 |
| 4 | ven 11/12/2026 | territorio | produttori-garfagnana | Produttori della Garfagnana: farro, castagne, formaggi | produttori della zona; chef che cercano «farro della Garfagnana», «farina di castagne» | fatta 2026-12-11 |
| 5 | mar 15/12/2026 | guida | etichetta-prodotti-alimentari-piccoli-produttori | L'etichetta dei prodotti alimentari per i piccoli produttori | «etichetta prodotti alimentari cosa scrivere», «etichetta allergeni» | fatta 2026-12-15 |
| 6 | ven 18/12/2026 | cucine | fichi-secchi-italiani | Fichi secchi italiani per pasticceria e cucina: Fico bianco del Cilento DOP e Fichi di Cosenza DOP | pasticceri e chef: «fichi secchi italiani», «fichi secchi turchi o italiani»; niente prodotti importati; dati su micotossine e importazioni solo da fonti controllate | fatta 2026-12-14 (anticipata, ok di Val) |
| 7 | mar 22/12/2026 | guida | cerchiamo-produttori-di-miele | Cerchiamo produttori di miele | apicoltori: «vendere miele agli hotel», «miele per colazioni hotel»; pagina di richiamo, chiude con la candidatura | fatta 2026-12-18 (anticipata) |
| 8 | ven 25/12/2026 | territorio | produttori-cilento-vallo-di-diano | Produttori del Cilento e del Vallo di Diano: fico bianco, maracuoccio, cece di Cicerale, soppressata di Gioi | produttori della zona; chef: «prodotti tipici del Cilento», «prodotti tipici Vallo di Diano»; se si citano i Presìdi, dire che Filo Corto non fa parte di Slow Food | fatta 2026-12-19 (anticipata, ok di Val) |
| 9 | mar 29/12/2026 | cucine | formaggi-stagionati-italiani | Formaggi stagionati italiani per la ristorazione | chef e F&B: «formaggi stagionati per ristoranti», «pecorino per ristoranti» | fatta 2026-12-22 |
| 10 | ven 01/01/2027 | cucine | maracuoccio | Maracuoccio: il legume antico del Cilento che torna nei menu | chef: «maracuoccio cos'è», «maracucciata», «dove comprare il maracuoccio»; legare alla vetrina di Peluso quando sarà online | fatta 2026-12-19 (anticipata, ok di Val) |
| 11 | mar 05/01/2027 | guida | lotto-e-rintracciabilita | Lotto e rintracciabilità, spiegati semplice | «numero di lotto obbligatorio», «rintracciabilità alimenti piccoli produttori» | fatta 2026-12-29 |
| 12 | ven 08/01/2027 | territorio | produttori-vesuvio | Produttori del Vesuvio: Piennolo DOP, albicocca vesuviana e gli altri | produttori della zona; chef e pizzerie: «pomodorino del piennolo dove comprarlo», «prodotti tipici del Vesuvio»; non ripetere la pagina sul pomodoro, rimandarci | fatta 2026-12-15 (anticipata, ok di Val) |
| 13 | mar 12/01/2027 | guida | cerchiamo-produttori-di-salumi | Cerchiamo produttori di salumi | norcini e salumifici artigiani: «vendere salumi ai ristoranti»; pagina di richiamo, chiude con la candidatura | da fare |
| 14 | ven 15/01/2027 | cucine | olive-da-tavola-italiane | Olive da tavola italiane per ristoranti: Caiazzana, Nocellara, Bella di Cerignola, Taggiasca | chef e F&B: «olive da tavola per ristoranti», «migliori olive in salamoia»; formati, salamoia, cosa chiedere | da fare |
| 15 | mar 19/01/2027 | territorio | produttori-etna-e-bronte | Produttori dell'Etna e di Bronte: pistacchio, olio, miele | produttori della zona; pasticceri e chef: «pistacchio di Bronte DOP» | da fare |
| 16 | ven 22/01/2027 | guida | vendere-vino-e-birra-ai-ristoranti | Vendere vino e birra artigianale ai ristoranti | cantine e birrifici: «vendere vino ai ristoranti», «birra artigianale ristoranti» | da fare |
| 17 | mar 26/01/2027 | guida | cerchiamo-produttori-di-legumi-e-cereali | Cerchiamo produttori di legumi e cereali | agricoltori: «vendere legumi ai ristoranti», «grani antichi ristorazione»; pagina di richiamo, chiude con la candidatura | da fare |
| 18 | ven 29/01/2027 | cucine | legumi-italiani-per-la-ristorazione | Legumi italiani per la ristorazione: lenticchie, ceci, fagioli | «legumi per ristoranti», «lenticchie IGP», «fornitore legumi»; dentro il cece di Cicerale | da fare |
| 19 | da febbraio (martedì) | guida | campionatura-come-presentarsi-a-uno-chef | Il campione: come presentarsi a uno chef | «come proporre un prodotto a un ristorante» | da fare |
| 20 | da febbraio (martedì) | territorio | produttori-barbagia | Produttori della Barbagia: Fiore Sardo, miele, pane carasau | produttori della zona; chef che cercano «Fiore Sardo DOP» | da fare |
| 21 | da febbraio (martedì) | guida | trasporto-alimenti-piccoli-produttori | Trasporto degli alimenti per i piccoli produttori | «trasporto alimenti furgone requisiti», «consegnare ai ristoranti» | da fare |
| 22 | da febbraio (martedì) | cucine | frutta-secca-italiana | Frutta secca italiana per cucina e pasticceria: nocciole, mandorle, pistacchi | pasticceri e chef: «nocciole italiane per pasticceria», «mandorle italiane» | da fare |
| 23 | da febbraio (martedì) | guida | prezzo-per-la-ristorazione | Il prezzo per la ristorazione: come calcolarlo | «prezzo ingrosso ristoranti come calcolare» | da fare |
| 24 | da febbraio (martedì) | territorio | produttori-abruzzo-interno | Produttori dell'Abruzzo interno: zafferano e legumi di montagna | produttori della zona; «zafferano dell'Aquila DOP», «lenticchie di Santo Stefano» | da fare |
| 25 | da febbraio (martedì) | guida | vendere-conserve-e-sottoli-ai-ristoranti | Vendere conserve e sottoli alla ristorazione | «vendere conserve ai ristoranti», «laboratorio conserve requisiti» | da fare |
| 26 | da febbraio (martedì) | cucine | zafferano-italiano | Zafferano italiano per la ristorazione | chef: «zafferano in stimmi per ristoranti», «zafferano DOP» | da fare |
| 27 | da febbraio (martedì) | guida | fornire-gli-hotel-colazioni-e-buffet | Fornire gli hotel: colazioni e buffet | «fornitore hotel colazioni», «prodotti locali colazione hotel» | da fare |
| 28 | da febbraio (martedì) | territorio | produttori-langhe-e-roero | Produttori delle Langhe e del Roero | produttori della zona; chef che cercano «nocciola Piemonte IGP», «formaggi delle Langhe» | da fare |
| 29 | da febbraio (martedì) | cucine | miele-italiano-per-hotel | Miele italiano per hotel e colazioni | «miele per hotel colazioni», «miele monoporzione italiano» | da fare |
| 30 | da febbraio (martedì) | guida | vendere-pasta-e-farine-artigianali | Vendere pasta e farine artigianali alla ristorazione | pastifici e mulini: «farine per ristoranti», «pasta artigianale ristoranti» | da fare |
| 31 | da febbraio (martedì) | territorio | produttori-sila | Produttori della Sila | produttori della zona; chef che cercano «patata della Sila IGP», «caciocavallo silano DOP» | da fare |
| 32 | da febbraio (martedì) | guida | stagionalita-e-continuita-di-fornitura | Stagionalità e continuità di fornitura | «fornitura stagionale ristoranti» | da fare |
| 33 | da febbraio (martedì) | cucine | aceto-balsamico-in-cucina | Aceto balsamico DOP e IGP in cucina | chef e F&B: «aceto balsamico per ristoranti», «balsamico DOP o IGP» | da fare |
| 34 | da febbraio (martedì) | territorio | produttori-marche-interne | Produttori delle Marche interne (Fabriano e Sibillini) | produttori della zona; chef che cercano «prodotti dei Sibillini» | da fare |
| 35 | da febbraio (martedì) | guida | qr-su-etichetta-e-menu | Il QR su etichetta e menu: a cosa serve | «QR code etichetta alimentare», «QR menu produttore» | da fare |

## Già pubblicate

- guide: vendere-ai-ristoranti, documenti-per-vendere-ai-ristoranti, cosa-chiede-uno-chef, listino-per-ristoranti, filiera-corta-km-0 (25/11/2026); vendere-olio-ai-ristoranti, vendere-miele-a-ristoranti-e-hotel, haccp-piccoli-produttori (26/11/2026);
- territori: produttori-tuscia (27/11/2026);
- cucine: olio-extravergine-del-lazio (28/11/2026); come-trovare-piccoli-produttori, formaggi-dop-nel-menu, pomodoro-per-ristoranti-e-pizzerie, pasta-di-grano-duro-per-ristoranti (03/12/2026, fuori scaletta, ok di Val).
- guide fuori scaletta (08/12/2026, ok di Val): vendere-prodotti-tipici-hotel-b2b, presidi-slow-food-ristorazione (e vendere-ai-ristoranti rafforzata). La riga sugli hotel (colazioni e buffet) resta stretta sulle colazioni per non fare un doppione.

- 12/12/2026 (ok di Val): inserite 5 pagine legate ai produttori in arrivo (fichi secchi italiani, Cilento e Vallo di Diano, maracuoccio, Vesuvio, olive da tavola), alternate alle righe già previste; tolta la riga «vendere legumi e cereali ai ristoranti», doppione di «cerchiamo produttori di legumi e cereali». Il ritmo di 2 uscite a settimana vale fino al 22/12/2026.

## Come scegliere le nuove

1. Parti da cosa cerca la gente: le ricerche annotate nel `registro.md` dopo il resoconto mensile (Search Console) e una ricerca sul web delle domande più frequenti di produttori e chef.
2. Una pagina, una ricerca principale. Niente doppioni: controlla le cartelle `src/`.
3. Preferisci gli argomenti dove possiamo dire qualcosa di utile e controllabile: prodotti che viaggiano bene, obblighi veri, zone e prodotti di tutta Italia. Niente pagine sul Lazio come zona del progetto (decisione di Val del 04/12/2026).
4. Scrivi la riga con: tipo, slug, titolo di lavoro, chi la cerca.

## Zone per i contatti

Il lavoro di preparazione dei contatti segue le pagine di territorio, in tutta Italia: Garfagnana, Cilento e Vallo di Diano, Vesuvio, Etna e Bronte, Barbagia,
Abruzzo interno, Langhe e Roero, Sila, Marche interne. Si passa alla zona successiva quando la sua pagina è online.
