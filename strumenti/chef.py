#!/usr/bin/env python3
"""«Chiedilo allo chef»: scrive src/pagine/chiedilo-allo-chef.html (lo chiama build.py).

Un cibo, quattro risposte: quanto cuoce, quanto ne serve, quale usare, che differenza c'è. Per aggiungere un cibo basta una voce in CIBI.
Tutto il testo sta nell'HTML: senza JavaScript si leggono tutte le schede. Tempi, quantità e usi li approva Val prima di uscire.
"""
import pathlib

DOMANDE = [('cuoce', 'Quanto cuoce?'), ('serve', 'Quanto ne serve?'), ('quale', 'Quale usare?'), ('differenza', 'Che differenza c\'è?')]


def d(tratti):
    return f'<svg viewBox="0 0 48 48" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{tratti}</svg>'


# cuoce: (cosa, tempo, unità o nota) · serve: (cosa, grammi a persona, 'g' o 'ml') · quale: (per cosa, quale) · differenza: (domanda, risposta)
CIBI = [
    {'id': 'riso', 'nome': 'Riso', 'parole': 'risotto carnaroli arborio vialone nano baldo roma integrale arancini insalata di riso',
     'svg': '<path d="M6 25h36c0 9-7 16-18 16S6 34 6 25z"/><path d="M12 25c1-7 6-11 12-11s11 4 12 11"/><path d="M20 20l2-2M27 21l2 1M24 8v1"/>',
     'cuoce': [('Vialone Nano', '13–15', 'min'), ('Arborio', '14–16', 'min'), ('Baldo', '15–16', 'min'), ('Carnaroli', '16–18', 'min'), ('Integrale', '40–45', 'min'),
               ('Risotto in pentola a pressione', '5–8', 'min da quando metti il brodo')],
     'pronto': 'Assaggialo: deve essere morbido fuori e appena sodo al centro. Il risotto toglilo un minuto prima, finisce di cuocere mentre lo mantechi.',
     'serve': [('Risotto o riso asciutto', 80, 'g'), ('Insalata di riso', 70, 'g'), ('Minestra o riso in brodo', 40, 'g')], 'peso': 'Peso a crudo.',
     'quale': [('Risotto', 'Carnaroli o Vialone Nano'), ('Insalata di riso', 'Carnaroli, Baldo o parboiled'), ('Arancini', 'Arborio, Roma o Padano'), ('Minestra', 'Originario, Padano o Sant\'Andrea'), ('Timballo', 'Arborio, Roma o Baldo'), ('Dolci di riso', 'Originario')],
     'differenza': [('Carnaroli o Arborio?', 'Il Carnaroli tiene meglio la cottura e perdona qualche minuto in più. L\'Arborio ha il chicco più grande e cede più facilmente amido: viene cremoso, ma scuoce prima.'),
                    ('Carnaroli o Vialone Nano?', 'Il Vialone Nano ha il chicco più piccolo e tondo, cuoce prima e assorbe bene il condimento. Il Carnaroli resta più sgranato.'),
                    ('Parboiled o normale?', 'Il parboiled non scuoce e resta sgranato: bene per le insalate, non per il risotto.')],
     'rete': ('Carnaroli coltivato nel Vercellese, da una rete di agricoltori.', 'produttori/la-libellula.html', 'Conosci La Libellula')},
    {'id': 'pasta', 'nome': 'Pasta', 'parole': 'spaghetti penne rigatoni tagliatelle ravioli tortellini gnocchi lasagne carbonara pesto ragù pasta fresca',
     'svg': '<path d="M15 5v38M21 5v38M27 5v38M33 5v38"/><path d="M11 20h26v8H11z" fill="#fff"/>',
     'cuoce': [('Pasta secca', 'Sul pacco', 'assaggia 2 minuti prima'), ('Tagliatelle fresche', '2–4', 'min'), ('Ravioli e tortellini freschi', '3–5', 'min'), ('Gnocchi di patate', '1–2', 'min, appena salgono a galla'), ('Lasagne in forno a 180 °C', '25–30', 'min')],
     'pronto': 'Se la finisci in padella con il sugo, scolala 2 minuti prima. Per 100 grammi di pasta ci vuole circa un litro d\'acqua.',
     'serve': [('Pasta secca', 80, 'g'), ('Pasta fresca all\'uovo', 100, 'g'), ('Ravioli e tortellini', 125, 'g'), ('Gnocchi di patate', 200, 'g'), ('Pastina in brodo', 40, 'g')], 'peso': 'Peso a crudo.',
     'quale': [('Carbonara', 'Spaghetti, rigatoni o mezze maniche'), ('Pesto', 'Trofie, trenette o linguine'), ('Ragù', 'Tagliatelle o rigatoni'), ('Vongole', 'Spaghetti o linguine'), ('Al forno', 'Ziti, rigatoni o conchiglioni'), ('Pasta e fagioli', 'Ditali o pasta mista')],
     'differenza': [('Al bronzo o al teflon?', 'La trafila è lo stampo da cui esce la pasta. Al bronzo la superficie resta ruvida e trattiene il sugo. Al teflon viene liscia e più gialla.'),
                    ('Secca o fresca?', 'La secca di solito è semola di grano duro e acqua, e tiene la cottura. La fresca spesso è con l\'uovo: è più morbida e assorbe di più il sugo.'),
                    ('Rigata o liscia?', 'La rigata raccoglie i sughi a pezzi. La liscia di buona qualità va bene con quelli cremosi.')],
     'rete': ('Fai pasta con grano italiano?', 'produttori.html#candidati', 'Candidati')},
    {'id': 'lenticchie', 'nome': 'Lenticchie', 'parole': 'legumi castelluccio lenticchie rosse decorticate ammollo zuppa',
     'svg': '<ellipse cx="17" cy="18" rx="10" ry="7"/><ellipse cx="33" cy="25" rx="9" ry="6.500"/><ellipse cx="18" cy="35" rx="10" ry="7"/><path d="M12 17c2-2 5-3 8-2M29 24c2-1.500 4-2 6-1.500M13 34c2-2 5-3 8-2"/>',
     'cuoce': [('Rosse decorticate', '10–15', 'min'), ('Piccole, senza ammollo', '20–40', 'min'), ('Grandi, dopo l\'ammollo', '30–45', 'min'), ('In pentola a pressione, senza ammollo', '15–20', 'min dal fischio')],
     'pronto': 'Partono da acqua fredda e si salano alla fine. Sono pronte quando si schiacciano tra le dita senza sfarsi.',
     'serve': [('Contorno, anche con il cotechino', 50, 'g'), ('Zuppa o piatto unico', 80, 'g')], 'peso': 'Peso da secche.',
     'quale': [('Con il cotechino', 'Piccole, a buccia sottile'), ('Insalata', 'Piccole: restano intere'), ('Zuppa', 'Grandi, verdi o marroni'), ('Crema o vellutata', 'Rosse decorticate')],
     'differenza': [('Con o senza ammollo?', 'Le piccole e le decorticate non ne hanno bisogno. Per le grandi bastano alcune ore, o una notte: il tempo di cottura si dimezza circa.'),
                    ('Intere o decorticate?', 'Le decorticate non hanno la buccia: cuociono in pochi minuti e si disfano. Le intere tengono la forma.'),
                    ('Piccole o grandi?', 'Le piccole hanno la buccia sottile e restano sode. Le grandi sono più farinose e addensano la zuppa.')],
     'rete': ('Coltivi legumi in Italia?', 'produttori.html#candidati', 'Candidati')},
    {'id': 'cotechino', 'nome': 'Cotechino', 'parole': 'zampone precotto fresco capodanno cenone',
     'svg': '<path d="M11 32c-4-4-2-10 3-12l16-7c5-2 9 0 10 4s-1 8-5 10l-15 7c-4 1.500-7 .5-9-2z"/><path d="M41 14l3-4M10 33l-4 4M20 19l5 11M28 15.500l5 11"/>',
     'cuoce': [('Fresco, in pentola', '2–3', 'ore, a fuoco dolce'), ('Fresco, in pentola a pressione', '30–35', 'min dal fischio'), ('Precotto, nella sua busta', '20–30', 'min')],
     'pronto': 'Quello fresco si bucherella con uno stecchino, si avvolge in un telo e si mette in acqua fredda. L\'acqua deve sobbollire, mai bollire forte. Tempi per un pezzo da 500 grammi circa. Per il precotto fa fede la confezione.',
     'serve': [('Cotechino', 125, 'g'), ('Lenticchie secche', 50, 'g'), ('Patate per il purè', 200, 'g')], 'peso': 'Peso a crudo.',
     'quale': [('Se hai poco tempo', 'Precotto'), ('Per il bollito misto', 'Fresco'), ('In crosta', 'Precotto, ben asciugato'), ('Per tante persone', 'Zampone: è più grande e fa scena')],
     'differenza': [('Cotechino o zampone?', 'L\'impasto è quasi lo stesso. Il cotechino è nel budello, lo zampone nella zampa anteriore del maiale.'),
                    ('Fresco o precotto?', 'Il fresco è più saporito, ma vuole ore di cottura. Il precotto è già cotto: si scalda e basta.')],
     'rete': ('Fai salumi con carni italiane?', 'produttori.html#candidati', 'Candidati')},
    {'id': 'polenta', 'nome': 'Polenta', 'parole': 'farina di mais bramata fioretto taragna istantanea bianca',
     'svg': '<path d="M5 37h38"/><path d="M9 37c0-12 6-20 15-20s15 8 15 20"/><path d="M24 17v20M19 11c-2-2 0-3 0-5M28 11c-2-2 0-3 0-5"/>',
     'cuoce': [('Farina fine (fioretto)', '40', 'min circa'), ('Farina grossa (bramata)', '45–60', 'min'), ('In pentola a pressione', '20', 'min'), ('Istantanea', '5', 'min circa, guarda il pacco')],
     'pronto': 'È pronta quando si stacca dai bordi della pentola. Se diventa troppo dura, aggiungi acqua calda, mai fredda.',
     'serve': [('Farina', 80, 'g'), ('Acqua, per farla soda', 320, 'ml'), ('Acqua, per farla morbida', 400, 'ml')], 'peso': 'Quantità per un piatto. Come contorno ne basta poco più di metà.',
     'quale': [('Con lo spezzatino', 'Bramata gialla'), ('Con il pesce', 'Bianca'), ('Da grigliare o friggere', 'Bramata, fatta soda'), ('Taragna', 'Mais e grano saraceno'), ('Morbida, da cucchiaio', 'Fioretto')],
     'differenza': [('Bramata o fioretto?', 'È la grana. La bramata è grossa: polenta rustica, che si sente sotto i denti. Il fioretto è fine: polenta liscia e morbida.'),
                    ('Gialla o bianca?', 'Cambia il mais. La bianca è più delicata, tipica del Nordest, e sta bene con il pesce.'),
                    ('Istantanea o classica?', 'La farina istantanea è già stata precotta: fa prima, ma ha meno sapore.')],
     'rete': ('Coltivi mais da polenta?', 'produttori.html#candidati', 'Candidati')},
    {'id': 'patate', 'nome': 'Patate', 'parole': 'purè gnocchi patate lesse forno fritte friggitrice ad aria novelle',
     'svg': '<path d="M10 30C6 21 13 9 25 9c10 0 16 7 15 16S32 40 22 40c-6 0-10-4-12-10z"/><path d="M19 20l2 1M29 17l1 2M26 29l2-1M17 31l1 1M33 27v1"/>',
     'cuoce': [('Lesse, intere e medie', '30–40', 'min'), ('Lesse, a pezzi', '15–20', 'min'), ('In pentola a pressione, intere', '12–15', 'min dal fischio'), ('Al forno, a spicchi, a 200 °C', '40–45', 'min'), ('In friggitrice ad aria, a spicchi', '20–25', 'min')],
     'pronto': 'Infila uno stecchino: se entra senza fatica sono cotte. Quelle intere partono da acqua fredda.',
     'serve': [('Contorno: forno, lesse o purè', 200, 'g'), ('Per fare gli gnocchi', 200, 'g')], 'peso': 'Peso delle patate sbucciate.',
     'quale': [('Purè', 'Pasta bianca, farinose'), ('Gnocchi', 'Pasta bianca, non novelle'), ('Al forno', 'Pasta gialla'), ('Fritte', 'Pasta gialla'), ('Insalata', 'Pasta gialla o a buccia rossa'), ('Al cartoccio', 'Buccia rossa')],
     'differenza': [('Pasta bianca o gialla?', 'La bianca è farinosa e si schiaccia bene. La gialla è compatta e tiene la forma.'),
                    ('Novelle o normali?', 'Le novelle si raccolgono prima: sono piccole, sode, con la buccia sottile che si mangia. Per gnocchi e purè non vanno bene.')],
     'rete': ('Coltivi patate in Italia?', 'produttori.html#candidati', 'Candidati')},
]


def risposta(c, k):
    if k == 'cuoce':
        righe = ''.join(f'<li><span>{a}</span><b class="{"n" if t[0].isdigit() else ""}">{t}<small>{u}</small></b></li>' for a, t, u in c['cuoce'])
        return f'<ul class="righe-c tempi">{righe}</ul><p class="nota-c">{c["pronto"]}</p>'
    if k == 'serve':
        righe = ''.join(f'<li><span>{a}</span><b class="n" data-g="{g}" data-u="{u}">{g} {u}<small>a persona</small></b></li>' for a, g, u in c['serve'])
        return ('<div class="persone" hidden><span>Per quante persone?</span><div><button type="button" data-p="-1" aria-label="Una persona in meno">−</button>'
                '<output>4</output><button type="button" data-p="1" aria-label="Una persona in più">+</button></div>'
                '<p>' + ''.join(f'<button type="button" data-v="{n}">{n}</button>' for n in (2, 4, 8, 20, 50)) + '</p></div>'
                f'<ul class="righe-c">{righe}</ul><p class="nota-c">{c["peso"]}</p>')
    if k == 'quale':
        return '<ul class="righe-c quali">' + ''.join(f'<li><span>{a}</span><b>{q}</b></li>' for a, q in c['quale']) + '</ul>'
    return '<div class="coppie">' + ''.join(f'<div><h4>{q}</h4><p>{r}</p></div>' for q, r in c['differenza']) + '</div>'


def scheda(c):
    schede = ''.join(f'<a href="#{c["id"]}-{k}">{t}</a>' for k, t in DOMANDE)
    parti = ''.join(f'<section class="parte-c" id="{c["id"]}-{k}"><h3>{t}</h3>{risposta(c, k)}</section>' for k, t in DOMANDE)
    testo, link, bottone = c['rete']
    return (f'<article class="cibo" id="{c["id"]}"><h2>{c["nome"]}</h2><nav class="domande-c" aria-label="{c["nome"]}: scegli la domanda">{schede}</nav>{parti}'
            f'<p class="rete-c">{testo} <a href="{link}">{bottone} →</a></p></article>')


SCRIPT = r'''<script>(function(){
var q=function(s,r){return [].slice.call((r||document).querySelectorAll(s))},cibi=q(".cibo"),scelte=q(".scelta-c a"),cerca=document.getElementById("cerca-c"),n=4,parte="cuoce";
function peso(g,u){var l=u==="ml";return g>=1000?(Math.round(g/10)/100).toLocaleString("it-IT")+(l?" l":" kg"):g+" "+u}
function conta(){q(".persone output").forEach(function(o){o.textContent=n});q("[data-g]").forEach(function(b){b.textContent=peso(b.dataset.g*n,b.dataset.u)});
q(".persone [data-v]").forEach(function(b){b.setAttribute("aria-pressed",+b.dataset.v===n)})}
function mostra(scorri){var h=location.hash.slice(1).split("-"),c=cibi.filter(function(x){return x.id===h[0]})[0];if(!c&&scorri)return;c=c||cibi[0];
if(h[1]&&document.getElementById(c.id+"-"+h[1]))parte=h[1];
cibi.forEach(function(x){x.hidden=x!==c});scelte.forEach(function(a){attuale(a,a.hash==="#"+c.id)});
q(".parte-c",c).forEach(function(p){p.hidden=p.id!==c.id+"-"+parte});q(".domande-c a",c).forEach(function(a){attuale(a,a.hash==="#"+c.id+"-"+parte)});
if(scorri)c.scrollIntoView()}
function attuale(a,si){if(si)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")}
function pulito(t){return t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim()}
q(".persone").forEach(function(p){p.hidden=false;p.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;n=b.dataset.v?+b.dataset.v:Math.min(500,Math.max(1,n+ +b.dataset.p));conta()})});
document.querySelector(".cerca-c").hidden=false;
cerca.addEventListener("input",function(){var t=pulito(cerca.value),v=0;scelte.forEach(function(a){var ok=!t||pulito(a.dataset.parole).indexOf(t)>-1;a.hidden=!ok;v+=ok});document.getElementById("vuoto-c").hidden=v>0});
document.querySelector(".cerca-c").addEventListener("submit",function(e){e.preventDefault();var a=scelte.filter(function(x){return !x.hidden})[0];if(a&&cerca.value.trim()){cerca.blur();if(location.hash===a.hash)mostra(true);else location.hash=a.hash}});
addEventListener("hashchange",function(){mostra(true)});conta();mostra(false);if(location.hash)mostra(true)})();</script>'''


def corpo():
    scelte = ''.join(f'<a href="#{c["id"]}" data-parole="{c["nome"]} {c["parole"]}">{d(c["svg"])}<span>{c["nome"]}</span></a>' for c in CIBI)
    return ('<div class="wrap"><div class="capo capo-c"><h1>Chiedilo allo chef</h1>'
            '<p class="grande">Quanto cuoce, quanto ne serve, quale usare. Scegli il cibo e leggi la risposta.</p>'
            '<form class="cerca-c" role="search" hidden><label class="salta" for="cerca-c">Cerca un cibo</label><input id="cerca-c" type="search" placeholder="Cerca: riso, carnaroli, purè…" autocomplete="off" enterkeyhint="search"></form>'
            f'<nav class="scelta-c" aria-label="Scegli il cibo">{scelte}</nav><p id="vuoto-c" hidden>Questo cibo non c\'è ancora.</p></div>'
            '<div class="cibi">' + ''.join(scheda(c) for c in CIBI) + '</div></div>' + SCRIPT)


def scrivi():
    testa = ('titolo: Chiedilo allo chef: quanto cuoce e quanto ne serve\n'
             'desc: Riso, pasta, lenticchie, cotechino, polenta, patate: tempi di cottura, quantità a persona, quale usare e che differenza c\'è. Risposte brevi, da uno chef.\n---\n')
    (pathlib.Path(__file__).resolve().parent.parent / 'src/pagine/chiedilo-allo-chef.html').write_text(testa + corpo() + '\n', encoding='utf-8')


if __name__ == '__main__':
    scrivi()
