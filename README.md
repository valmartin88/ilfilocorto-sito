# Sito di Filo Corto (ilfilocorto.it)

Rete di piccoli produttori per ristoranti, bar e hotel. Solo materie prime italiane.

## Come è fatto

- `strumenti/pagine.py` – i testi delle pagine principali (home, produttori, cucine, check-up, come funziona, chi siamo,
  domande, prova, riga per il menu, pagina per consorzi e territori, grazie, errore, 404, crediti).
- `src/pagine/` – le pagine principali in forma di sorgente (le scrive `pagine.py`); `scheda.html` e `privacy.html` sono scritte a mano.
- `src/guide/` – guide per i produttori. `src/territori/` – le zone del Lazio. `src/cucine/` – i prodotti del Lazio per chi cucina.
- `src/produttori/` – le pagine dei produttori della rete (vedi sotto).
- `build.py` – un solo comando: riscrive le pagine principali, costruisce `site/`, la sitemap, i QR, e controlla collegamenti e parole vietate.
- `strumenti/piante.py` e `piante.json` – «Filo Verde» (/filo-verde/), l'app gratis sulle piante: 64 pagine, foto in `site/filo-verde/foto/`
- `strumenti/semine.py` – «Cosa piantare» di Filo Verde: 25 ortaggi, una pagina per l'anno e una per ogni mese
- `strumenti/domande_verdi.py` – le altre domande più cercate di Filo Verde: potature, insetti, piante di casa
  (autori nella tabella `FOTO`), ricerca e gioco in `app.js`, uso senza rete in `sw.js`. Collegata solo dal piede (scelta di Val).
- `strumenti/qr.py` – genera i codici QR senza librerie esterne.
- `site/` – i file che il server copia sopra `public_html`. `site/foto.php` serve le foto della cartella `site/foto/` (o un disegno, dove la foto manca);
  `site/invia.php` riceve i moduli.
- `docs/` – come lavora da solo il sito (`automazione.md`), cosa scrivere (`scaletta.md`), cosa è uscito (`registro.md`).

Sul server restano alcuni file che non sono in questo archivio: i caratteri (`fonts/`), `.htaccess`, `robots.txt`.
Le cinque guide del 25/11, che prima stavano solo sul server, dal 28/11 sono in `src/guide/` come le altre.

Stile (dal 22/12/2026, «la mappa», scelta da Val): testata e apertura di ogni pagina su verde chiarissimo (`--alba`), bottoni
principali arancioni in testata e apertura, verde scuro del cerchio (`--bosco`) solo in alcune fasce, titoli in minuscolo, niente scritte tutte maiuscole. In home: la mappa con i produttori della rete,
una fascia intera per gli ultimi quattro, l'invito a candidarsi, i prodotti tipici, il filo d'oro. Le regole nuove sono nella sezione 15 di `style.css`.

Anteprima per Val: `python3 strumenti/anteprima.py apri <cartella site di un ramo di prova>` mette la versione nuova in
/anteprima/ (noindex); dopo l'ok si unisce il ramo e `python3 strumenti/anteprima.py chiudi` trasforma l'anteprima in rimandi.

## Per pubblicare

    python3 build.py        # deve finire con «Controlli: collegamenti a posto, nessuna parola vietata»
    git add -A && git commit -m "…" && git push

Il server scarica l'archivio al minuto 17 di ogni ora e copia `site/` in `public_html` (non cancella mai file dal server).
Servono solo Python 3 e le sue librerie standard.

## Regole dei testi

Italiano semplice, nessuna data del piano, nessuna vendita promessa, mai la parola «verificato»,
nessun telefono, nessun riferimento ad altri progetti, norme e denominazioni controllate sulle fonti.
Il dettaglio è in `docs/automazione.md`.

## Pagine dei produttori della rete

Dal 15/12/2026 (decisione di Val) si separano produttore e prodotto: **il produttore entra, il prodotto si sceglie con l'assaggio.**
La pagina di un produttore si pubblica quando ci sono queste due cose (la visita in azienda serve solo per il filo d'oro):
1. dati della pagina dati o confermati dal produttore (scheda di adesione, oppure una risposta scritta), piccolo produttore italiano con materie prime italiane;
2. testo approvato per iscritto dal produttore (anche una risposta email «va bene»): la data va nel campo `consenso`.

I prodotti compaiono nel riquadro «Il nostro assaggio» solo dopo l'assaggio (almeno 2 assaggiatori, scheda in `docs/stampa/`) e solo se hanno
convinto: vanno nel campo `assaggi` con data, voti medi e due righe d'uso (formato in `build.py`). Mai la scheda scansionata, mai i nomi
degli assaggiatori. Chi non convince riceve il riscontro in privato e può rimandare il campione. Senza assaggi la pagina dice «Prodotti in assaggio».

Come si fa: copiare `esempi/produttore-modello.html` in `src/produttori/<nome-azienda>.html`, compilarlo,
mettere le foto (JPG, larghe al massimo 1600 px) in `site/produttori/foto/`, eseguire `python3 build.py`, commit e push.
Il generatore crea la pagina, il suo QR (`site/produttori/qr/<nome>.svg`, da mettere su etichette, cassette e menu),
l'elenco «I produttori della rete» (/produttori/), la voce «La rete» nel menu, il riquadro in home e aggiorna la sitemap.
Senza la data del consenso il generatore si ferma.

Per la mappa in home: `punto` (latitudine, longitudine, es. `45.23, 8.45`) accende il cerchio; `corto` è il nome breve dell'etichetta (con più di
quattro produttori le etichette spariscono e restano i cerchi); `pacco: si` se la copertina è una confezione su fondo bianco.

Regole: solo cose dichiarate e dimostrabili dal produttore; biologico, DOP, IGP solo con il certificato;
nessuna proprietà salutistica; niente prezzi e niente telefono sulla pagina; mai «verificato»; nessuna vendita promessa.
Per togliere una pagina: cancellare il file in `src/produttori/`, ricostruire, e cancellare i file dal server.

## Foto

Le pagine chiedono le foto a `site/foto.php`, che le prende dalla cartella `foto/` del sito (file `<nome>-<formato>.jpg`;
nomi e formati sono in `$IN_USO`: `banda` 1600×640, `alto` 900×1000, `largo` 900×600). Dove il file manca esce un disegno del sito.
Il sito non scarica niente da fuori. Le dieci foto attuali (licenza Unsplash, autori in `FOTO_CREDITI` dentro `strumenti/pagine.py`)
stanno solo sul server: le ha scaricate il browser di Val il 28/11/2026 e sono elencate, con la loro impronta, in
`strumenti/foto-sul-server.txt`. Una foto nuova si può mettere in `site/foto/` (finisce sul server con il deploy).
La pagina `crediti.html` elenca da sola gli autori delle foto presenti. Controllo: `https://ilfilocorto.it/foto.php?stato=1`.
Le foto dei produttori sono dei produttori.

## Missione e regola sull'origine (decisa da Val il 27/11/2026)

Filo Corto dà visibilità ai piccoli produttori e tutela il prodotto vero delle nostre terre: nella rete entrano solo
prodotti fatti con materie prime coltivate o allevate in Italia, niente prodotti importati (né UE né extra UE).
Rete aperta ai produttori di tutta Italia. È una regola della rete, guardata sull'etichetta del campione e, per il filo d'oro, nella visita: non presentarla come certificazione.
La vetrina dei produttori è aperta a tutti; gli ordini, per ora, sono per ristoranti, bar e hotel.
