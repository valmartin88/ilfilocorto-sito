# Bozze delle vetrine (non pubblicate)

Qui ci sono le pagine dei candidati pronte a metà. Stanno fuori da `src/`, quindi `build.py` non le vede e non vanno online.
Tutto ciò che non è confermato è scritto tra `[DA COMPLETARE: …]`. Il campo `fonti_bozza` dice da dove viene ogni dato (non compare sulla pagina).
I fatti presi da Slow Food o dai siti vanno comunque fatti confermare al produttore insieme al testo.

## Dal campione alla pagina in un giorno

1. Val assaggia il campione e lo approva: data nel campo `campione`, note d'assaggio al posto dei segnaposti.
2. Si completano i segnaposti con la scheda di adesione o la risposta del produttore; biologico, DOP e IGP solo con il certificato.
3. Si mandano al produttore il testo e le foto da approvare; la data della sua risposta scritta va nel campo `consenso`.
4. Foto JPG (max 1600 px) in `site/produttori/foto/`, file in `src/produttori/`, poi `python3 build.py`.
   Se è rimasto un solo `[DA COMPLETARE`, il build si ferma e la pagina non esce.

## Cosa manca, produttore per produttore (al 12/12/2026)

| Bozza | Campione | Cosa manca oltre a campione, foto e consenso |
|---|---|---|
| podere-dell-arco | atteso | Nessuna scheda di adesione: formati, consegne, varietà, storia. Biologico e DOP Tuscia solo con certificati |
| peluso | atteso | Formati di maracuoccio e fichi, zone servite col mezzo proprio, storia |
| paesa-terra-e-tradizione | atteso | Quali trasformati e formati, ordine minimo, storia |
| nanometro-zero | atteso | Elenco prodotti dai 2 cataloghi PDF (non letti), telefonata con Lina Gargiulo, consegne, certificato bio |
| le-logge | in arrivo («Ok» il 10/12) | Riportare i dati della scheda di adesione (formati, stagione, storia) dalla mail del 09/12 |
| il-giardino-segreto | non ancora pronto (11/12) | Lavorazioni e formati, consegne, storia |
| san-felice | atteso | Altri legumi, formati, consegne, certificato bio; leggere aziendaagricolasanfelice.it |
| norcineria-bianculli | atteso | Formati, altri salumi, consegna (catena del freddo), storia |
