"""Le domande più cercate su Google che non riguardano le sette piante con le foto: potature, insetti, piante di casa.

Scelte il 23/12/2026 con i suggerimenti di ricerca di Google e Google Trends (Italia, 12 mesi). Numeri in docs/registro.md.
GUIDE: file -> h1, title, desc, risposta breve, mesi in cui si fa (0-11), sezioni [titolo, testo o elenco], fonti, gruppo.
"""
import html

import piante

h = piante.h
C = 'https://www.cosedicasa.com/casa-in-fiore/'
F = {
    'ars': ('Arredamento.it, potatura delle rose', 'https://www.arredamento.it/potatura-rose.asp'),
    'mtr': ('Meteo.it, potatura delle rose', 'https://www.meteo.it/notizie/potatura-invernale-rose-3-consigli-per-fioriture-rigogliose-a-primavera-162b82c5'),
    'umd': ('Università del Maryland, potatura delle ortensie', 'https://extension.umd.edu/resource/pruning-hydrangeas'),
    'ort': ('Cose di Casa, ortensie', C + 'giardino/come-potare-le-ortensie-per-farle-rifiorire-periodo-tecniche-e-immagini-passo-dopo-passo-21577'),
    'mel': ('Cose di Casa, melograno', C + 'come-piantare-melograno-cure-potatura-e-irrigazione-43281'),
    'fic': ('Idealista, il fico in giardino', 'https://www.idealista.it/news/node/269946'),
    'tic': ('Servizio fitosanitario del Canton Ticino, bollettino 7/2024', 'https://www4.ti.ch/fileadmin/DFE/DE-SA/comunicati/fito/2024/Bolfito7-2024.pdf'),
    'lav': ('Wikifarmer, potatura della lavanda', 'https://wikifarmer.com/library/it/article/potatura-della-lavanda'),
    'coc': ('Cose di Casa, cocciniglie', C + 'giardino/come-eliminare-le-cocciniglie-dalle-piante-in-casa-e-in-giardino-69389'),
    'agb': ('Regione Emilia-Romagna, agenda del giardino biologico', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/pubblicazioni-podcast/pubblicazioni/2008-agenda-del-giardino-biologico.pdf/@@download/file'),
    'gia': ('Regione Emilia-Romagna, giardini in fiore', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/temi/avversita/schede/avversita-per-nome/immagini-e-documenti/giardini-in-fiore-evitiamo-trattamenti-dannosi.pdf'),
    'rag': ('Cose di Casa, ragnetto rosso', C + 'balcone-terrazzo/ragnetto-rosso-come-riconoscerlo-e-affrontarlo-per-salvare-le-piante-41369'),
    'mos': ('Università di Washington, moscerini nei vasi', 'https://depts.washington.edu/hortlib/pal/managing-fungus-gnats-indoors'),
    'orc': ('Cose di Casa, orchidee', C + 'fiori-in-casa/come-curare-e-far-rifiorire-lorchidea-ogni-anno-la-guida-definitiva-68163'),
    'orp': ('Cose di Casa, problemi delle orchidee', C + 'orchidee-le-risposte-ai-problemi-di-coltivazione-32808'),
    'fib': ('Cose di Casa, ficus che perde le foglie', C + 'fiori-in-casa/ficus-benjamin-che-cosa-fare-se-perde-le-foglie-25254'),
    'fin': ('Cose di Casa, ficus da interni', C + 'fiori-in-casa/ficus-da-interni-esigenze-di-coltivazione-33827'),
    'fig': ('GreenMe, ficus benjamina', 'https://www.greenme.it/casa-e-giardino/coltivare/ficus-benjamina/'),
    'oid': ('Idealista, il mal bianco', 'https://www.idealista.it/news/node/301504'),
    'oie': ('Regione Emilia-Romagna, oidio delle cucurbitacee', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/temi/avversita/schede/orticole/file/melone/cucurbitacee-come-difenderle-dalloidio'),
    'tir': ('Servizio fitosanitario del Canton Ticino, bollettino 41/2024', 'https://www4.ti.ch/fileadmin/DFE/DE-SA/comunicati/fito/2024/Bolfito41-2024.pdf'),
    'tig': ('GreenMe, macchia nera delle rose', 'https://www.greenme.it/?p=787404'),
    'ger': ('Cose di Casa, la farfallina del geranio', C + 'geranio-attenzione-alla-farfallina-74576'),
    'gec': ('Cose di Casa, gerani d’estate', C + 'balcone-terrazzo/geranei-rigogliosi-le-cure-destate-81022'),
    'rhs': ('Royal Horticultural Society, foglie rovinate', 'https://www.rhs.org.uk/prevention-protection/leaf-damage-on-houseplants'),
    'dip': ('Cose di Casa, foglie gialle della dipladenia', C + 'balcone-terrazzo/foglie-gialle-dipladenia-cosa-fare-97002'),
    'ill': ('Università dell’Illinois, foglie gialle', 'https://extension.illinois.edu/blogs/extensions-greatest-hits/2007-08-28-yellow-leaves-can-indicate-plant-problems'),
    'ste': ('Cose di Casa, stella di Natale', C + 'fiori-in-casa/come-curare-la-stella-di-natale-guida-completa-per-farla-durare-tutto-l-anno-e-rifiorire-85813'),
    'min': ('Ministero della Salute, rame senza patentino fino al 2029', 'https://www.salute.gov.it/new/it/highlight/estensione-del-termine-di-commercializzazionevendita-e-di-utilizzo-dei-prodotti/'),
    'dm21': ('Decreto 20 novembre 2021, prodotti per uso non professionale', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/difesa-sostenibile/uso-sostenibile/patentino/norme-e-atti/decreto-20-novembre-2021.pdf/@@download/file'),
    'rme': ('Regione Emilia-Romagna, il rame', 'https://agricoltura.regione.emilia-romagna.it/fitosanitario/difesa-sostenibile/uso-sostenibile/prodotti-fitosanitari/Manuale-basso-impatto/documenti/9-2-1-rame-14_03_24.pdf/@@download/file'),
    'rma': ('Regione Marche, notiziario dell’8 aprile 2026', 'https://meteo.regione.marche.it/assets/notiziario/no_mc_13_2026-04-08.pdf'),
    'oab': ('Regione Abruzzo, bollettino del 18 marzo 2026', 'https://agroambiente.regione.abruzzo.it/node/740'),
    'ove': ('Regione Veneto, bollettini dell’olivo 2026', 'https://www.regione.veneto.it/web/fitosanitario/bollettini-olivicoli'),
    'bol': ('Servizio fitosanitario del Canton Ticino, bollettino 2/2024', 'https://www4.ti.ch/fileadmin/DFE/DE-SA/comunicati/fito/2024/Bolfito2-2024.pdf'),
    'msc': ('Regione Siciliana, mal secco del limone', 'https://terra.regione.sicilia.it//wp-content/uploads/2021/04/Linee-guida-per-la-lotta-al-mal-secco.pdf'),
}
GUIDE = {
    'verderame': dict(parole='rame ramato acqua ramata poltiglia bordolese solfato peronospora olivo vite pomodori limone pesco patentino', gruppo='giardino', h1='Verderame: quando darlo e su quali piante', title='Verderame: quando darlo su vite, olivo e pomodori', nome='Verderame', desc='Quando dare il verderame: prima della pioggia, mai in fioritura. Cosa cambia per vite, olivo, pomodori, limone e pesco, e chi può comprarlo senza patentino.',
        breve='Prima della pioggia e mai in fioritura. Il rame protegge le foglie sane, non cura quelle già malate.', mesi=[],
        sez=[('Quando darlo', ['Prima di una pioggia o di più giorni umidi: è lì che i funghi entrano nelle foglie.', 'Senza vento e senza pioggia, nelle ore fresche.', 'Mai quando la pianta è in fiore. Se sotto ci sono erbe fiorite, tagliale prima.', 'Se piove molto, la pioggia lo porta via. Per ripeterlo guarda l’etichetta: dice ogni quanti giorni e quante volte.']),
             ('Posso comprarlo senza patentino?', ['Sì, ma solo per la vite e per l’olivo. Sulla confezione deve esserci scritto «PFnPE»: vuol dire uso non professionale, su piante da mangiare.', 'Questa possibilità scadeva alla fine del 2025. Il Ministero della Salute ha annunciato che la allunga fino al 30 giugno 2029.', 'Per tutte le altre piante serve il patentino, e quella pianta deve essere scritta in etichetta.']),
             ('Vite', 'Serve contro la peronospora, quella delle macchie gialle che sembrano d’olio. Si comincia in primavera, quando si vedono i primi grappolini e sta per piovere. Il giorno giusto lo dice il bollettino della tua regione, che è gratuito.'),
             ('Olivo', ['Dopo la potatura, per proteggere i tagli dalla rogna.', 'A fine inverno, prima che riparta, contro l’occhio di pavone. Le foglie già malate cadono: è normale.', 'Quando ha già i rametti nuovi, chiedi al tecnico: il rame può rallentarli.']),
             ('Pomodori', 'È una delle domande più comuni. Nell’orto di casa, senza patentino, il rame sui pomodori non si può usare. Puoi fare molto lo stesso: bagna solo la terra, togli le foglie basse malate, lascia spazio tra le piante e coprile quando piove a lungo.'),
             ('Limone', 'Con il patentino si usa tra autunno e inverno, per prevenire il mal secco. Non cura i rami già colpiti: quelli si tagliano.'),
             ('Pesco', 'Con il patentino si dà contro la bolla, quella che arriccia le foglie: a fine autunno, quando sono cadute, e a fine inverno, appena si gonfiano le gemme. Con le foglie aperte può bruciarle.'),
             ('Gli errori più comuni', ['Darlo quando la malattia si vede già: arriva tardi.', 'Metterne di più: non funziona meglio, e il rame resta nella terra per anni e fa male ai lombrichi.', 'Mescolarlo con altri prodotti senza chiedere.', 'Lavare la pompa vicino a un fosso o a un tombino: per i pesci e per la vita nell’acqua è molto tossico.', 'Raccogliere troppo presto: i giorni di attesa sono in etichetta.']),
             ('Se coltivi per lavoro', 'Il limite è 28 chili di rame per ettaro in sette anni. Dal 2026 si contano gli ultimi sette anni, compreso quello in corso, e contano anche i concimi fogliari con il rame.')],
        fonti=['min', 'dm21', 'rme', 'rma', 'oab', 'ove', 'bol', 'msc'], vedi=[('vite', 'macchie-gialle'), ('olivo', 'macchie-foglie'), ('olivo', 'noduli'), ('pomodoro', 'macchie-foglie')],
        utili=[('quando-trattare-vento-pioggia.html', 'Quando trattare: le ore giuste', 'Vento e pioggia, ora per ora, dove sei tu'), ('../guide/patentino-fitosanitario.html', 'Patentino fitosanitario', 'A chi serve e come si prende')]),

    'cocciniglia': dict(parole='insetti bianchi insetto bianco piccoli cotone batuffoli formiche', gruppo='insetti', h1='Cocciniglia: come eliminarla', title='Cocciniglia: come riconoscerla ed eliminarla', nome='Cocciniglia', desc='Batuffoli bianchi, scudetti marroni, foglie appiccicose: è cocciniglia. Come toglierla a mano, quando usare sapone o olio e come non farla tornare.',
        breve='Toglila a mano, taglia le parti più colpite e lava la pianta. Se torna, usa un olio minerale per piante.', mesi=[],
        sez=[('Come si riconosce', ['Batuffoli bianchi, come cotone, sotto le foglie e alla base dei rami.', 'Scudetti marroni o rossi, attaccati a foglie, rami e frutti.', 'Foglie gialle e appiccicose, a volte coperte da una polvere nera.']),
             ('Cosa fare subito', ['Allontana la pianta dalle altre.', 'Togli gli insetti con un panno o uno spazzolino. Taglia i rametti più colpiti e buttali.', 'Lava le foglie con acqua e sapone di Marsiglia, poi sciacqua.', 'Dopo una settimana ricontrolla, soprattutto all’interno della chioma.']),
             ('Se torna', 'Un olio minerale per piante soffoca gli insetti e funziona meglio su quelli giovani, di solito a maggio. Segui la dose sulla confezione e provalo prima su poche foglie. Non spruzzare sulle piante in fiore: ci lavorano le api.'),
             ('Per non rivederla', ['Controlla le piante nuove prima di metterle vicino alle altre.', 'Tieni lontane le formiche: proteggono la cocciniglia per la sua melata.', 'Pulisci le forbici con l’alcol tra una pianta e l’altra.'])], fonti=['coc', 'agb'], vedi=[('limone', 'scudetti')]),
    'afidi': dict(parole='insetti piccoli verdi neri formiche', gruppo='insetti', h1='Afidi: come eliminarli', title='Afidi neri, verdi e bianchi: come eliminarli', nome='Afidi', desc='Gli afidi, o pidocchi delle piante, arrivano in primavera sui germogli. Come toglierli con acqua e sapone e perché conviene lasciar lavorare le coccinelle.',
        breve='Lavali via con acqua e sapone molle (quello per piante), dal basso verso l’alto, e ripeti. Se vedi coccinelle, lasciale fare.', mesi=[],
        sez=[('Come si riconoscono', ['Insetti piccoli e molli, verdi, neri, gialli o bianchi, tutti vicini sui germogli e sui boccioli.', 'Foglie nuove arricciate e appiccicose.', 'Il periodo peggiore va da aprile a giugno, con il tempo caldo e asciutto.']),
             ('Cosa fare subito', ['Bagna i germogli con un getto d’acqua, soprattutto sotto le foglie.', 'Usa un sapone molle per piante, con la dose della confezione. Ripeti dopo qualche giorno.', 'Taglia le punte più piene.']),
             ('Prima di usare un insetticida', 'Nei giardini gli afidi di solito restano pochi, perché coccinelle, sirfidi e crisope li mangiano. L’insetticida uccide anche loro e può colpire le api. Se vedi coccinelle o le loro larve, aspetta.'),
             ('Per non rivederli', ['Non esagerare con il concime: i germogli molto teneri li attirano.', 'Controlla le piante ogni settimana in primavera.'])], fonti=['agb', 'gia'], vedi=[('zucchina', 'foglie-appiccicose')]),
    'ragnetto-rosso': dict(parole='insetti rossi puntini', gruppo='insetti', h1='Ragnetto rosso: come eliminarlo', title='Ragnetto rosso sulle piante: come riconoscerlo', nome='Ragnetto rosso', desc='Foglie a puntini chiari e ragnatele sottili: è il ragnetto rosso. Arriva con il caldo secco e in casa vicino al termosifone. Come mandarlo via.',
        breve='Ama l’aria calda e secca. Bagna bene le foglie, anche sotto, e allontana la pianta dal termosifone.', mesi=[],
        sez=[('Come si riconosce', ['Foglie con tanti puntini chiari, poi color bronzo.', 'Ragnatele sottili tra foglie e rametti.', 'Scuoti una foglia su un foglio bianco: se vedi puntini che si muovono piano, è lui.']),
             ('Cosa fare subito', ['Isola la pianta.', 'Lava le foglie con acqua, soprattutto sotto. Ripeti spesso.', 'In casa allontanala dal termosifone e pulisci le foglie con un panno umido.', 'Se non basta, usa un sapone di potassio per piante, la sera.']),
             ('Non è lui se', 'I ragnetti rosso vivo che corrono sui muri e sui davanzali al sole sono un’altra specie: alle piante non fanno niente.'),
             ('Per non rivederlo', ['In estate bagna con regolarità e copri la terra con la pacciamatura.', 'D’inverno tieni un po’ di umidità vicino alle piante di casa.'])], fonti=['rag', 'agb'], vedi=[]),
    'moscerini-nelle-piante': dict(parole='insetti piccoli neri volano mosche terra', gruppo='insetti', h1='Moscerini nelle piante di casa', title='Moscerini nelle piante in casa: come eliminarli', nome='Moscerini nei vasi', desc='I moscerini che escono dai vasi nascono nel terriccio troppo bagnato. Come farli sparire: meno acqua, trappole gialle e terriccio nuovo.',
        breve='Nascono nel terriccio sempre bagnato. Lascialo asciugare tra un’annaffiatura e l’altra.', mesi=[],
        sez=[('Da dove vengono', 'Le larve vivono nel terriccio umido. A volte arrivano già con il sacco di terra. Gli adulti danno fastidio, ma il problema è sotto.'),
             ('Cosa fare', ['Aspetta che la terra sia asciutta in superficie prima di bagnare, senza far appassire la pianta.', 'Svuota sempre il sottovaso.', 'Metti le trappole gialle adesive in un punto luminoso: prendono gli adulti.', 'Se continuano, cambia il terriccio.']),
             ('Un aiuto naturale', 'Si comprano i nematodi Steinernema feltiae, vermi minuscoli che attaccano le larve nel vaso. Si danno con l’acqua.'),
             ('La sabbia serve?', 'È un consiglio molto diffuso, ma c’è chi lo sconsiglia: può fare una crosta e far scolare male l’acqua.')], fonti=['mos'], vedi=[]),
    'oidio-mal-bianco': dict(parole='muffa polvere bianca bianche malattia', gruppo='insetti', h1='Oidio, il mal bianco: come eliminarlo', title='Oidio o mal bianco sulle piante: come eliminarlo', nome='Oidio', desc='Polvere bianca sulle foglie di zucchine, rose e vite: è l’oidio, o mal bianco. Come riconoscerlo, cosa togliere e cosa fare perché non si allarghi.',
        breve='Togli subito le foglie colpite, dai aria alla pianta e bagna solo la terra.', mesi=[],
        sez=[('Come si riconosce', ['Polvere bianca sulle foglie, come farina. Se passi un dito viene via.', 'Parte dalle foglie giovani, poi arriva a rametti, boccioli e frutti.', 'Le foglie si arricciano, ingialliscono e seccano.']),
             ('Quando arriva', 'Con temperature miti o calde e umidità nell’aria, anche solo la rugiada della notte. Sulle zucchine di solito tra giugno e luglio.'),
             ('Cosa fare subito', ['Taglia le foglie più colpite e buttale nei rifiuti, non nel compost.', 'Pulisci le forbici prima di passare a un’altra pianta.', 'Se si allarga, usa un prodotto a base di zolfo autorizzato per quella pianta. Alcune, come il cetriolo, lo sopportano male: provalo prima su poche foglie e mai nelle ore calde.']),
             ('Per non rivederlo', ['Lascia spazio tra le piante e togli i rami che chiudono la chioma.', 'Bagna la terra e non le foglie.', 'Poco concime: le foglie molto tenere si ammalano prima.'])], fonti=['oid', 'oie'], vedi=[('zucchina', 'foglie-bianche'), ('vite', 'polvere-bianca')]),
    'farfallina-dei-gerani': dict(gruppo='insetti', h1='Gerani con i fusti bucati: la farfallina', title='Farfallina dei gerani: come eliminarla', nome='Farfallina dei gerani', desc='Fusti bucati, boccioli vuoti e rametti che appassiscono: è la farfallina dei gerani. Come accorgersene presto, cosa tagliare e come bagnare.',
        breve='Taglia e butta i fusti con i fori, poi controlla boccioli e foglie ogni settimana.', mesi=[],
        sez=[('Come si riconosce', ['Un piccolo foro tondo nel fusto: da lì esce il bruco.', 'Boccioli mangiati o vuoti.', 'Rametti che appassiscono e diventano neri, anche se la terra è bagnata.', 'Una farfallina color bronzo che vola intorno ai vasi nelle ore di sole.']),
             ('Cosa fare subito', ['Taglia i fusti bucati fino alla parte sana e buttali.', 'Togli a mano uova e bruchi da boccioli e foglie.', 'Contro i bruchi giovani c’è il Bacillus thuringiensis, ammesso anche in agricoltura biologica. Segui l’etichetta.']),
             ('Se le foglie sono gialle ma i fusti sono sani', 'Quasi sempre è l’acqua. Lascia asciugare la terra tra un’annaffiatura e l’altra e svuota il sottovaso.'),
             ('Per non rivederla', ['Controlla fusti e boccioli prima di comprare la pianta.', 'Togli spesso fiori e foglie appassiti.', 'I gerani profumati sono colpiti molto meno.'])], fonti=['ger', 'gec'], vedi=[]),
    'ficus-perde-le-foglie': dict(gruppo='casa', h1='Ficus che perde le foglie', title='Ficus che perde le foglie: perché e cosa fare', nome='Ficus', desc='Il ficus perde le foglie quando lo sposti, quando prende correnti d’aria o quando ha troppa acqua. Come capire la causa e farlo riprendere.',
        breve='Di solito è uno spostamento, l’aria secca del termosifone o troppa acqua. Trovagli un posto luminoso e lascialo lì.', mesi=[],
        sez=[('Cosa può essere', ['L’hai appena spostato: qualche foglia cade mentre si abitua. Non spostarlo di nuovo.', 'È vicino a un termosifone, a un condizionatore o a una finestra che si apre: soffre l’aria secca e le correnti.', 'La terra è sempre bagnata: troppa acqua.', 'È in un angolo buio: gli serve più luce.', 'Sotto le foglie ci sono scudetti, batuffoli bianchi o ragnatele: sono insetti.']),
             ('Come bagnarlo', ['Aspetta che la terra sia asciutta in superficie.', 'In autunno e in inverno dai circa la metà dell’acqua.', 'Svuota il sottovaso. Se l’aria è secca, spruzza le foglie con acqua poco calcarea.']),
             ('Dove metterlo', 'Tanta luce, ma niente sole diretto, nemmeno dietro il vetro. Sta bene intorno ai 20 °C e non deve scendere sotto i 10.'),
             ('Quando si riprende', 'Lascia stare i rami vivi, anche se sono spogli: togli solo quelli secchi. In primavera ricomincia con il concime per piante verdi.')], fonti=['fib', 'fin', 'fig'], vedi=[], anche=['cocciniglia', 'ragnetto-rosso']),
    'rose-macchie-nere': dict(gruppo='giardino', h1='Rose con le macchie nere sulle foglie', title='Rose con macchie nere sulle foglie: cosa fare', nome='Rose con le macchie nere', desc='Macchie nere, foglie che ingialliscono e cadono: è la macchia nera delle rose, o ticchiolatura. Cosa togliere, come bagnare e quando prevenirla.',
        breve='È un fungo. Raccogli tutte le foglie malate, anche quelle a terra, e bagna solo la terra.', mesi=[],
        sez=[('Come si riconosce', ['Macchie tonde, marrone scuro o nere, sulla parte alta della foglia.', 'Intorno la foglia diventa gialla e poi cade.', 'Nei casi gravi la rosa resta senza foglie già in estate.']),
             ('Cosa fare subito', ['Togli le foglie macchiate.', 'Raccogli quelle cadute e buttale: il fungo passa l’inverno lì.', 'Bagna la terra, di mattina, senza toccare le foglie.', 'Se sono poche macchie, la pianta le sopporta senza problemi.']),
             ('Tra autunno e inverno', 'Quando le foglie sono cadute pulisci bene sotto la pianta. Il verderame per chi non ha il patentino è ammesso solo su vite e olivo, non sulle rose.'),
             ('Per non rivederla', ['Pianta le rose al sole e dove passa l’aria.', 'Apri il centro del cespuglio quando poti.', 'Se la compri nuova, chiedi una varietà resistente.'])], fonti=['tir', 'tig', 'dm21'], vedi=[], anche=['quando-potare-le-rose', 'afidi', 'oidio-mal-bianco']),
    'orchidea-foglie-gialle': dict(gruppo='casa', h1='Orchidea con le foglie gialle', title='Orchidea con le foglie gialle o molli: cosa fare', nome='Orchidea con le foglie gialle', desc='Foglie gialle, molli o rugose sull’orchidea: guarda le radici. Verdi, grigie o marroni ti dicono se manca acqua, se è troppa o se c’è troppo sole.',
        breve='Guarda le radici: grigie vuol dire sete, marroni e molli vuol dire troppa acqua.', mesi=[],
        sez=[('Cosa può essere', ['Foglie molli e radici marroni: troppa acqua, le radici stanno marcendo.', 'Foglie rugose e radici grigie: ha sete.', 'Foglie gialle dalla parte della finestra: troppo sole.', 'Batuffoli bianchi o scudetti: è cocciniglia.']),
             ('Come bagnarla', ['Aspetta che la corteccia nel vaso sia quasi asciutta.', 'Immergi il vaso nell’acqua per circa 15 minuti, poi fallo scolare bene.', 'Mai acqua ferma nel sottovaso.']),
             ('Dove metterla', 'Luce forte ma non sole diretto, vicino a una finestra a est o a ovest. Di giorno sta bene tra 18 e 25 °C, di notte non sotto i 15.'),
             ('Il vaso', 'Trasparente, così vedi le radici. Si cambia dopo la fioritura, con corteccia per orchidee e non con il terriccio normale.')], fonti=['orc', 'orp'], vedi=[], anche=['cocciniglia']),
    'stella-di-natale-cura': dict(gruppo='casa', h1='Stella di Natale: come curarla', title='Stella di Natale: come curarla e farla durare', nome='Stella di Natale', desc='Quanta acqua, dove metterla e perché perde le foglie. Come tenere viva la stella di Natale dopo le feste e farla tornare rossa l’anno dopo.',
        breve='Luce senza sole diretto, tra 15 e 24 °C, terra umida ma mai zuppa. Lontana da termosifoni e correnti.', mesi=[11, 0],
        sez=[('Quanta acqua', 'Tocca la terra con un dito ogni due o tre giorni e bagna quando è quasi asciutta. Dopo dieci minuti svuota il sottovaso.'),
             ('Perché perde le foglie', ['Troppo caldo e aria secca: spostala in un posto più fresco e luminoso.', 'Foglie flosce: ha preso freddo. Portala in una stanza più calda.', 'Foglie secche: ha sete. Immergi il vaso in acqua non fredda e poi fallo scolare.']),
             ('Dopo le feste', ['A marzo accorcia i rami di circa un terzo, sopra una foglia. Usa i guanti, perché il lattice irrita la pelle.', 'Portala fuori solo quando di notte ci sono almeno 15 °C.', 'A ottobre torna in casa.']),
             ('Per farla tornare rossa', 'Da settembre, per otto settimane, falle avere solo dieci ore di luce al giorno. Il resto del tempo sta al buio completo.'),
             ('Se hai un cane o un gatto', 'La pianta è tossica per loro: tienila dove non arrivano.')], fonti=['ste'], vedi=[]),
    'quando-potare-le-rose': dict(gruppo='potature', h1='Quando potare le rose', title='Quando potare le rose e come si fa', nome='Rose', desc='Le rose si potano tra febbraio e marzo, prima che partano le gemme. Quante gemme lasciare, come tagliare e cosa fare con le rampicanti.',
        breve='Tra febbraio e marzo, prima che si aprano le gemme. Dove gela tardi aspetta marzo.', mesi=[1, 2],
        sez=[('Come tagliare', ['Taglia in obliquo, mezzo centimetro sopra una gemma (il rigonfiamento da cui nasce il ramo nuovo), dalla parte opposta alla gemma.', 'Lascia 2 o 3 gemme per ramo. Nelle rampicanti 5 o 6.', 'Usa forbici affilate e pulite.']),
             ('Cosa togliere', ['I rami secchi, rovinati dal gelo o molto vecchi, fino alla base.', 'I rami deboli.', 'Quelli che si incrociano al centro: la rosa vuole aria e luce.']),
             ('In estate', 'Dopo la prima fioritura, verso fine giugno, togli i fiori appassiti: ne arrivano altri.'),
             ('Gli errori più comuni', ['Potare troppo presto: il gelo rovina i tagli e le gemme.', 'Tagliare molto nei primi due anni: la pianta deve ancora riempirsi.'])], fonti=['ars', 'mtr'], vedi=[], anche=['rose-macchie-nere', 'afidi']),
    'quando-potare-le-ortensie': dict(gruppo='potature', h1='Quando potare le ortensie', title='Quando potare le ortensie senza perdere i fiori', nome='Ortensie', desc='L’ortensia classica fiorisce sui rami dell’anno prima: se tagli troppo non fa fiori. Quando potarla, dove tagliare e cosa cambia per la paniculata.',
        breve='Tra febbraio e inizio marzo, poco. L’ortensia classica fiorisce sui rami dell’anno prima.', mesi=[1, 2],
        sez=[('Prima guarda quale hai', ['Fiori a palla rosa o blu, foglie larghe: è la classica, macrophylla. Si pota poco.', 'Fiori a pannocchia: è la paniculata. Fiorisce sui rami nuovi e si può tagliare molto.']),
             ('L’ortensia classica', ['Accorcia i rami che hanno già fiorito, sopra 2 o 3 gemme.', 'Non toccare i rami di un anno, quelli che finiscono con una gemma a punta: lì nascono i fiori.', 'Togli alla base i rami secchi, sottili o molto vecchi.']),
             ('La paniculata', 'A fine inverno taglia tutti i rami a pochi centimetri da una gemma. I fiori arrivano sui rami di primavera.'),
             ('Se hai dubbi', 'Per la classica si può potare anche subito dopo la fioritura, appena i fiori sfioriscono. Se tagli tutto a fine inverno, quell’anno rischi di non vedere fiori.')], fonti=['ort', 'umd'], vedi=[]),
    'quando-potare-il-melograno': dict(gruppo='potature', h1='Quando potare il melograno', title='Quando potare il melograno e come si fa', nome='Melograno', desc='Il melograno si pota in autunno, dopo la raccolta, oppure a fine inverno. Come togliere i polloni e scegliere tra cespuglio e alberello.',
        breve='Dopo la raccolta, in autunno, oppure a fine inverno, quando non gela più.', mesi=[1, 2, 10],
        sez=[('Cosa togliere', ['I polloni, i getti che nascono alla base: tolgono forza alla pianta.', 'I rami secchi o malati.', 'Qualche ramo interno, per far entrare la luce.']),
             ('Cespuglio o alberello', ['Cespuglio: tieni 3 o 4 rami principali che partono da terra.', 'Alberello: tieni un solo tronco, con i rami che partono a circa mezzo metro.']),
             ('Dove fa freddo', 'Meglio aspettare fine febbraio o l’inizio di marzo: gelo e umidità rovinano i tagli freschi. Pulisci e disinfetta le lame prima di cominciare.')], fonti=['mel', 'tic'], vedi=[]),
    'quando-potare-il-fico': dict(gruppo='potature', h1='Quando potare il fico', title='Quando potare il fico e come si fa', nome='Fico', desc='Il fico si pota tra gennaio e febbraio, quando è a riposo, e si taglia poco: i frutti nascono soprattutto sui rami dell’anno prima.',
        breve='Tra gennaio e febbraio, quando è a riposo. Dove gela aspetta fine febbraio o inizio marzo.', mesi=[0, 1],
        sez=[('Quanto tagliare', 'Poco. Il fico fa i frutti soprattutto sui rami dell’anno prima: se tagli molto, ne raccogli meno.'),
             ('Cosa togliere', ['I rami secchi o malati.', 'I rami che si incrociano o vanno verso il centro.', 'Quello che serve per dare una forma equilibrata.']),
             ('Se è giovane', 'Nei primi anni scegli 3 o 4 rami principali: saranno la struttura della pianta.'),
             ('In vaso', 'Va potato più spesso, per tenerlo piccolo.')], fonti=['fic', 'tic'], vedi=[]),
    'quando-potare-la-lavanda': dict(gruppo='potature', h1='Quando potare la lavanda', title='Quando potare la lavanda e come si fa', nome='Lavanda', desc='La lavanda si pota una volta all’anno, a fine estate, dopo la fioritura. Quanto tagliare e perché non toccare la parte legnosa.',
        breve='Una volta all’anno, a fine estate, quando i fiori sono finiti.', mesi=[7, 8],
        sez=[('Come tagliare', ['Accorcia la pianta fino a circa metà della sua altezza.', 'Resta sempre sulla parte verde: lascia circa un terzo della crescita dell’anno.', 'Non tagliare il legno vecchio.']),
             ('Se è appena piantata', 'Il primo anno taglia gli steli quando si aprono i primi fiori: la pianta fa più radici e diventa più folta.'),
             ('Se hai saltato l’estate', 'C’è chi la pota in primavera. La regola resta la stessa: solo la parte verde.')], fonti=['lav'], vedi=[]),
}
NOMI = {'giardino': 'Da leggere anche', 'insetti': 'Insetti e malattie', 'casa': 'Piante di casa', 'potature': 'Potature'}


def fonti(chiavi):
    return ('<p class="piccolo crediti-t">Fonti: ' + '; '.join(f'<a href="{html.escape(F[k][1])}" rel="noopener">{F[k][0]}</a>' for k in chiavi)
            + '. Scritta con l’aiuto dell’intelligenza artificiale, su queste fonti. Usa solo prodotti autorizzati per quella pianta e leggi l’etichetta.</p>')


def righe(gruppo, salta=''):
    return ''.join(f'<a href="{f}.html"><b>{h(g["h1"])}</b><span>{h(g["breve"].split(". ")[0].rstrip("."))}</span></a>' for f, g in GUIDE.items() if g['gruppo'] == gruppo and f != salta)


def capo(briciole, titolo, sotto):
    return f'<div class="sv-capo"><div class="wrap"><p class="briciole"><a href="../">Filo Corto</a> / <a href="./">{piante.NOME}</a> / {briciole}</p><h1>{h(titolo)}</h1><p class="grande">{h(sotto)}</p></div></div>'


def pagina(f):
    g = GUIDE[f]
    sez = ''.join(f'<h2>{h(t)}</h2>' + (f'<p>{h(x)}</p>' if isinstance(x, str) else '<ul>' + ''.join(f'<li>{h(y)}</li>' for y in x) + '</ul>') for t, x in g['sez'])
    foto = f'<section><h2>Guarda le foto</h2><div class="sv-carte">{"".join(piante.carta(k, piante.trova(k, i)) for k, i in g["vedi"])}</div></section>' if g['vedi'] else ''
    anche = ''.join(f'<a href="{x}.html"><b>{h(GUIDE[x]["h1"])}</b><span>{h(GUIDE[x]["breve"].split(". ")[0].rstrip("."))}</span></a>' for x in g.get('anche', ()))
    anche += ''.join(f'<a href="{u}"><b>{h(t)}</b><span>{h(y)}</span></a>' for u, t, y in g.get('utili', ()))
    altre = righe(g['gruppo'], f) + (piante.potature() if g['gruppo'] == 'potature' else '')
    return (capo(f'<a href="quando-potare.html">Quando potare</a> / {g["nome"]}' if g['gruppo'] == 'potature' else g['nome'], g['h1'], g['breve']) + '<div class="wrap sv-c">'
            + (f'<section>{piante.mesi(g["mesi"])}</section>' if g['mesi'] and g['gruppo'] == 'potature' else '') + f'<section class="prosa">{sez}</section>' + piante.invia(g['h1'], f + '.html') + foto
            + (f'<section><h2>Ti può servire</h2><div class="sv-pota">{anche}</div></section>' if anche else '') + (f'<section><h2>{NOMI[g["gruppo"]] if g["gruppo"] != "potature" else "Le altre potature"}</h2><div class="sv-pota">{altre}</div></section>' if altre else '') + piante.INVITO + fonti(g['fonti']) + '</div>' + piante.strisce() + piante.conta(f))


def pagina_potare():
    """«Quando potare» è la ricerca più grande: una tabella con tutte le piante, e da lì le pagine."""
    v = [(piante.PIANTE[k]['nome'], piante.file_potatura(k), d['mesi']) for k, d in piante.POTATURA.items()] + [(g['nome'], f + '.html', g['mesi']) for f, g in GUIDE.items() if g['gruppo'] == 'potature']
    righe_t = ''.join(f'<tr><th scope="row"><a href="{f}">{n}</a></th>' + ''.join(f'<td{" class=sv-1" if m in mm else ""}><span class="sv-solo">{"sì" if m in mm else "no"}</span></td>' for m in range(12)) + '</tr>' for n, f, mm in sorted(v))
    ora = ''.join(f'<h3>{x.capitalize()}</h3><p>{", ".join(f"<a href={f}>{n.lower()}</a>" for n, f, mm in sorted(v) if m in mm) or "niente"}</p>' for m, x in enumerate(piante.MESI))
    return (capo('Quando potare', 'Quando potare', 'In verde i mesi giusti per tagliare. Tocca il nome della pianta e leggi come si fa.')
            + '<div class="wrap sv-c"><section><h2>Tutto l’anno in una tabella</h2><div class="sv-tab" style="margin-top:22px"><table><thead><tr><td></td>' + ''.join(f'<th scope="col"><abbr title="{x}">{x[0].upper()}</abbr></th>' for x in piante.MESI) + f'</tr></thead><tbody>{righe_t}</tbody></table></div></section>'
            '<section class="prosa"><h2>Tre regole che valgono sempre</h2><ul><li>Taglia quando non gela e non piove.</li><li>Usa forbici affilate e disinfettale tra una pianta e l’altra.</li><li>Meglio poco ogni anno che tanto in una volta.</li></ul><h2>E la luna?</h2><p>Per tradizione gli alberi vigorosi si potano con la luna calante, quelli deboli con la crescente. I giorni sono nel <a href="calendario-lunare.html">calendario lunare</a>. Prima della luna, però, conta il mese giusto.</p></section>'
            f'<section><h2>Cosa potare, mese per mese</h2><div class="sv-mm">{ora}</div></section>' + piante.INVITO + fonti(['tic', 'ars', 'ort', 'mel', 'fic', 'lav']) + '</div>' + piante.strisce() + piante.conta('quando-potare'))


def pagina_gialle():
    carte = ''.join(piante.carta(p, s) for p, d in piante.PIANTE.items() for s in d['sintomi'] if 'giall' in s['titolo'].lower())
    segni = [('La terra è sempre bagnata', 'Troppa acqua', 'È la causa più comune. Lascia asciugare e svuota il sottovaso. Se le radici sono marroni e molli toglile, e cambia la terra.'),
             ('La terra è dura e asciutta', 'Sete', 'Bagna a fondo. Poi bagna di nuovo quando la terra è asciutta in superficie.'),
             ('Le foglie nuove sono gialle, ma le nervature restano verdi', 'Manca il ferro', 'Succede con acqua o terra calcarea. Dai del ferro per piante (sulla confezione c’è scritto «ferro chelato») e bagna con acqua piovana, se puoi.'),
             ('Ingialliscono solo le foglie vecchie, in basso', 'Manca nutrimento, o è normale', 'Una foglia ogni tanto, su una pianta grande, è normale. Se sono tante, in primavera dai un concime.'),
             ('Hanno puntini chiari e ragnatele sottili', 'Ragnetto rosso', 'Arriva con il caldo e l’aria secca: <a href="ragnetto-rosso.html">come eliminarlo</a>.'),
             ('Sono anche appiccicose', 'Cocciniglia o afidi', 'Guarda sotto le foglie, poi leggi come togliere la <a href="cocciniglia.html">cocciniglia</a> o gli <a href="afidi.html">afidi</a>.'),
             ('La pianta è vicino a una porta, a un vetro freddo o al termosifone', 'Freddo, correnti o sbalzi', 'Spostala in un posto luminoso e riparato.'),
             ('Sta in un angolo buio, oppure al sole forte', 'Poca luce, o troppa', 'Mettila vicino a una finestra, ma non al sole diretto nelle ore calde.')]
    sapere = [('Vanno tolte?', 'Quelle tutte gialle sì. Staccale o tagliale con forbici pulite: la pianta userà le forze per le foglie nuove.'),
              ('E d’inverno?', 'Bagna molto meno e non dare concime. In casa le piante stanno meglio vicino a una finestra luminosa, lontano dal termosifone.'),
              ('Quando preoccuparsi', 'Se in pochi giorni ingialliscono anche le foglie nuove, togli la pianta dal vaso e guarda le radici. Marroni e molli vuol dire che sono marce: troppa acqua.')]
    return (capo('Foglie gialle', 'Perché le foglie diventano gialle', 'Quasi sempre è l’acqua: troppa o troppo poca. Guarda quali foglie ingialliscono e come.')
            + '<div class="wrap sv-c"><section class="sv-cause"><h2>Quale somiglia alla tua?</h2>' + piante.SPIEGA + ''.join(f'<article><p class="sv-se">{x}</p><div><h3>{y}</h3><p>{z}</p></div></article>' for x, y, z in segni) + '</section>'
            '<section class="sv-cause" id="da-sapere"><h2>Da sapere</h2>' + ''.join(f'<article><h3>{x}</h3><div class="prosa"><p>{y}</p></div></article>' for x, y in sapere) + '</section>'
            + piante.invia('Perché le foglie diventano gialle', 'foglie-gialle.html') + f'<section><h2>Cerca la tua pianta</h2><div class="sv-carte">{carte}</div><div class="sv-pota"><a href="orchidea-foglie-gialle.html"><b>Orchidea con le foglie gialle</b><span>Guarda le radici</span></a><a href="ficus-perde-le-foglie.html"><b>Ficus che perde le foglie</b><span>Spostamenti, aria secca, troppa acqua</span></a></div></section>'
            + piante.INVITO + fonti(['agb', 'rhs', 'dip', 'ill', 'coc', 'rag']) + '</div>' + piante.strisce() + piante.conta('foglie-gialle'))


def voci():
    """Per la ricerca e per il calendario, nello stesso formato di piante.tutte()."""
    return ([('quando-potare.html', 'Quando potare, pianta per pianta', 'potatura potare ' + ' '.join(g['nome'] for g in GUIDE.values() if g['gruppo'] == 'potature'), '', []), ('foglie-gialle.html', 'Perché le foglie diventano gialle', 'ingialliscono giallo', '', [])]
            + [(f + '.html', g['h1'], g['nome'] + ' ' + g['desc'] + ' ' + g.get('parole', ''), '', g['mesi']) for f, g in GUIDE.items()])


def file_tutti():
    return ['quando-potare.html', 'foglie-gialle.html'] + [f + '.html' for f in GUIDE]
