# Bozze delle vetrine (non pubblicate)

Qui ci sono le pagine dei candidati pronte a metà. Stanno fuori da `src/`, quindi `build.py` non le vede e non vanno online.
Tutto ciò che non è confermato è scritto tra `[DA COMPLETARE: …]`. Il campo `fonti_bozza` dice da dove viene ogni dato (non compare sulla pagina).
I fatti presi da Slow Food o dai siti vanno comunque fatti confermare al produttore insieme al testo.

## Regola del 15/12/2026: produttore e prodotto separati

- La pagina racconta il **produttore**. I singoli **prodotti** compaiono nel riquadro «Il nostro assaggio» solo se hanno convinto all'assaggio (campo `assaggi`: data, voti medi, due righe d'uso; mai nomi di assaggiatori, mai il loro numero).
- Scelta di Val (19/12/2026): la pagina esce SOLO dopo l'assaggio, con almeno un prodotto nel campo `assaggi`. Nessun «bocciato» pubblico: un prodotto che non convince semplicemente non compare.
- Le note d'assaggio non vanno nel testo della pagina, solo nel riquadro.
- Biologico, DOP, IGP solo con il certificato. Mai «verificato», mai vendite promesse, mai «Lazio» come zona del progetto.

## Dalla bozza alla pagina

1. Si completano i segnaposti con la scheda di adesione o la risposta del produttore.
2. Si mandano al produttore il testo e le foto da approvare (foto stile legno: tavolo nitido, sfondo sfocato, 4:5); la data della sua risposta va nel campo `consenso`.
3. Dopo l'assaggio si riempie il campo `assaggi` con i prodotti che hanno convinto.
4. Val decide quando pubblicare. Foto JPG in `site/produttori/foto/`, file in `src/produttori/`, poi `python3 build.py`.
   Se è rimasto un solo `[DA COMPLETARE`, il build si ferma e la pagina non esce.

## Cosa manca, produttore per produttore (al 18/12/2026)

Le Logge del Vesuvio è in vetrina dal 16/12: la sua bozza è stata tolta.

| Bozza | Campione | Cosa manca oltre a foto e consenso |
|---|---|---|
| podere-dell-arco | atteso | Nessuna scheda di adesione: formati, consegne, varietà, storia. Biologico e DOP Tuscia solo con certificati |
| peluso | atteso | Formati di maracuoccio e fichi, zone servite col mezzo proprio, storia |
| paesa-terra-e-tradizione | atteso | Quali trasformati e formati, ordine minimo, storia |
| nanometro-zero | atteso | Elenco prodotti dai 2 cataloghi PDF, telefonata con Lina Gargiulo, consegne, certificato bio |
| il-giardino-segreto | non ancora pronto (11/12) | Lavorazioni e formati, consegne, storia |
| san-felice | atteso | Altri legumi, formati, consegne, certificato bio |
| norcineria-bianculli | atteso | Formati, altri salumi, consegna (catena del freddo), storia |
