<?php
// Filo Corto – riceve i moduli del sito, li inoltra a info@ilfilocorto.it
// e manda a chi ha scritto un'email di conferma con i prossimi passi.
// Nessun dato salvato sul server: solo email.

declare(strict_types=1);
require __DIR__ . '/conta-lib.php';

const DESTINATARIO = 'info@ilfilocorto.it';
const MITTENTE = 'Filo Corto <info@ilfilocorto.it>';

function torna(string $pagina): void {
    header('Location: ' . $pagina, true, 303);
    exit;
}

// Pulisce un campo: niente a capo nei campi brevi (evita intestazioni email false), lunghezza massima.
function campo(string $nome, int $max = 200, bool $multiriga = false): string {
    $v = isset($_POST[$nome]) && is_string($_POST[$nome]) ? trim($_POST[$nome]) : '';
    if (!$multiriga) {
        $v = preg_replace('/[\r\n]+/', ' ', $v);
    }
    return mb_substr($v, 0, $max);
}

function spedisci(string $a, string $oggetto, string $testo, string $rispondiA): bool {
    $intestazioni = implode("\r\n", [
        'From: ' . MITTENTE,
        'Reply-To: ' . $rispondiA,
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: 8bit',
    ]);
    return mail($a, '=?UTF-8?B?' . base64_encode($oggetto) . '?=', $testo, $intestazioni, '-f info@ilfilocorto.it');
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    torna('./');
}
// Trappola per i robot: il campo nascosto deve restare vuoto.
if (campo('sito_web') !== '') {
    torna('grazie.html');
}

// Limite di invii (15/12/2026): al massimo 5 moduli all'ora dallo stesso indirizzo e 40 all'ora in tutto,
// così nessuno può usare il modulo per mandare email di conferma a raffica.
// Si salva solo un'impronta dell'indirizzo (non l'indirizzo) e solo per un'ora.
function troppi_invii(): bool {
    $cartella = dirname(__DIR__) . '/filocorto-dati';
    if (!is_dir($cartella) && !@mkdir($cartella, 0750, true)) {
        $cartella = __DIR__ . '/dati';
        if (!is_dir($cartella)) { @mkdir($cartella, 0750, true); }
        if (!is_file($cartella . '/.htaccess')) { @file_put_contents($cartella . '/.htaccess', "Require all denied\nDeny from all\n"); }
    }
    $h = @fopen($cartella . '/invii.json', 'c+');
    if (!$h || !flock($h, LOCK_EX)) { if ($h) fclose($h); return false; }
    $d = json_decode((string)stream_get_contents($h), true);
    if (!is_array($d)) $d = [];
    $ora = time();
    $d = array_values(array_filter($d, fn($r) => is_array($r) && ($r['t'] ?? 0) > $ora - 3600));
    $chi = substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . '|' . __FILE__), 0, 16);
    $miei = count(array_filter($d, fn($r) => ($r['h'] ?? '') === $chi));
    $troppi = $miei >= 5 || count($d) >= 40;
    if (!$troppi) { $d[] = ['t' => $ora, 'h' => $chi]; }
    ftruncate($h, 0); rewind($h);
    fwrite($h, json_encode($d));
    fflush($h); flock($h, LOCK_UN); fclose($h);
    return $troppi;
}
if (troppi_invii()) {
    torna('errore.html');
}

$tipo = campo('tipo', 20);
$tipi = [
    'campione'   => 'Cucina – richiesta campione',
    'ordine'     => 'Cucina – richiesta ordine',
    'produttore' => 'Produttore – candidatura',
    'scheda'     => 'Produttore – scheda di adesione',
];
if (!isset($tipi[$tipo]) || campo('consenso', 5) !== 'si') {
    torna('errore.html');
}
$arrivo = campo('arrivo', 80);   // la scheda di «L'Italia da assaggiare» da cui arriva chi scrive
if (!scheda_vera($arrivo)) {
    $arrivo = '';
}
$email = campo('email', 160);
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    torna('errore.html');
}

if ($tipo === 'scheda') {
    if (campo('patti', 5) !== 'si') {
        torna('errore.html');
    }
    $righe = [
        'Azienda'                  => campo('azienda', 120),
        'Referente'                => campo('referente', 120),
        'Email'                    => $email,
        'Comune e provincia'       => campo('comune', 120),
        'Registrazione sanitaria'  => campo('registrazione', 20),
        'Prodotti, formati, prezzi' => "\n" . campo('prodotti', 3000, true),
        'Ordine minimo'            => campo('ordine_minimo', 120),
        'Validità dei prezzi'      => campo('validita', 120),
        'Allergeni'                => campo('allergeni', 1500, true),
        'Conservazione'            => campo('conservazione', 200),
        'Durata (scadenza o TMC)'  => campo('durata', 200),
        'Temperatura di trasporto' => campo('trasporto', 160),
        'Giorni di consegna'       => campo('giorni', 160),
        'Tempo ordine-consegna'    => campo('tempi', 120),
        'Come consegna oggi'       => campo('consegna', 120),
        'Quantità a settimana'     => campo('quantita', 200),
        'Mesi di disponibilità'    => campo('mesi', 160),
        'Note'                     => campo('note', 1500, true),
        'Racconto per la pagina'   => "\n" . campo('storia', 2500, true),
        'Certificazioni dichiarate' => campo('certificazioni', 200),
        'Vuole la pagina sul sito' => campo('pubblicazione', 5) === 'si' ? 'sì (consenso da confermare sul testo finale)' : 'no',
        'Patti chiari accettati'   => 'sì',
    ];
    $obbligatori = ['Azienda', 'Referente', 'Comune e provincia', 'Allergeni', 'Conservazione', 'Durata (scadenza o TMC)', 'Giorni di consegna', 'Quantità a settimana'];
    if (trim($righe['Prodotti, formati, prezzi']) === '') {
        torna('errore.html');
    }
} elseif ($tipo === 'produttore') {
    $righe = [
        'Azienda'            => campo('azienda', 120),
        'Referente'          => campo('referente', 120),
        'Email'              => $email,
        'Telefono'           => campo('telefono', 40) ?: 'non lasciato',
        'Comune'             => campo('comune', 120),
        'Cosa produce'       => campo('prodotti', 2000, true),
        'Come consegna oggi' => campo('consegna', 120),
    ];
    $obbligatori = ['Azienda', 'Referente', 'Comune', 'Cosa produce'];
} else {
    $righe = [
        'Locale'           => campo('nome_locale', 120),
        'Tipo di locale'   => campo('tipo_locale', 40),
        'Referente'        => campo('referente', 120),
        'Email'            => $email,
        'Prodotti'         => campo('prodotti', 2000, true),
        'Zona di consegna' => campo('zona', 160),
    ];
    $obbligatori = ['Locale', 'Referente', 'Prodotti', 'Zona di consegna'];
}
foreach ($obbligatori as $k) {
    if ($righe[$k] === '') {
        torna('errore.html');
    }
}

$testo = $tipi[$tipo] . "\n\n";
foreach ($righe as $k => $v) {
    $testo .= $k . ': ' . $v . "\n";
}
if ($arrivo !== '') {
    $testo .= 'Arriva dalla scheda: https://ilfilocorto.it/prodotti-tipici/' . $arrivo . ".html\n";
}
$testo .= "\nConsenso privacy: sì\nInviato il: " . date('d/m/Y H:i') . "\n";
$nome = $righe['Locale'] ?? $righe['Azienda'];

$ok = spedisci(DESTINATARIO, 'Filo Corto – ' . $tipi[$tipo] . ' – ' . $nome, $testo, $email);

// Email di conferma a chi ha scritto: testo fisso, senza riportare i dati inviati.
if ($ok) {
    conta_uno('modulo-' . ($tipo === 'produttore' ? 'candidatura' : ($tipo === 'scheda' ? 'scheda' : 'cucina')));
    if ($arrivo !== '' && ($tipo === 'campione' || $tipo === 'ordine')) {
        conta_uno('chiesto-' . $arrivo);
    }
    $firma = "\n\nValerio Semeraro\nFilo Corto – dal produttore alla cucina\nhttps://ilfilocorto.it\n\nQuesta è un'email automatica di conferma. Per qualsiasi domanda puoi rispondere a questo messaggio.";
    if ($tipo === 'produttore') {
        $conferma = "Buongiorno,\n\ngrazie per la candidatura a Filo Corto: l'abbiamo ricevuta.\n\nIl prossimo passo è uno solo: farci assaggiare quello che produci. Ti scriviamo noi per dirti dove mandare il campione. Basta una confezione come quella che vendi, con la sua etichetta (ingredienti, allergeni, lotto e scadenza). La spedizione è a tuo carico.\n\nSe il prodotto ci convince, ti chiediamo listino, consegne e scheda tecnica con un modulo da dieci minuti, e prepariamo insieme la tua pagina in vetrina. Esce solo se la approvi. Se non ci convince te lo diciamo in privato, e puoi rimandarlo.\n\nTi ricordiamo i patti chiari della rete: aderire è gratuito, non ti impegna e non promette vendite. Fatturi tu, direttamente alla cucina. Un eventuale margine di Filo Corto sugli ordini richiede prima un accordo scritto con te.\n\nPiù avanti, se sei in vetrina, possiamo proporti la visita in azienda per il primo filo d'oro: è gratuita.\n\nSe intanto vuoi capire a che punto sei, c'è una prova di dieci domande: https://ilfilocorto.it/prova.html";
        $oggettoConferma = 'Filo Corto – candidatura ricevuta: il prossimo passo';
    } elseif ($tipo === 'scheda') {
        $conferma = "Buongiorno,\n\ngrazie: abbiamo ricevuto la tua scheda di adesione a Filo Corto.\n\nSe abbiamo già assaggiato i tuoi prodotti, ora prepariamo la tua pagina e ti mandiamo il testo da approvare. Se il campione non è ancora arrivato, ti scriviamo noi per dirti dove mandarlo (la spedizione è a tuo carico): la pagina esce dopo l'assaggio.\n\nSe nel frattempo cambiano prodotti, prezzi, scheda tecnica o giorni di consegna, basta rispondere a questa email.";
        if (campo('pubblicazione', 5) === 'si') {
            $conferma .= "\n\nHai chiesto anche la tua pagina sul sito: rispondendo a questa email puoi mandarci 2 o 3 foto della tua azienda e dei tuoi prodotti (solo foto tue, o che hai il permesso di usare). La pagina la scriviamo insieme dopo l'assaggio: prima che esca ti mandiamo il testo da approvare.";
        }
        $oggettoConferma = 'Filo Corto – scheda di adesione ricevuta';
    } else {
        $conferma = "Buongiorno,\n\ngrazie: abbiamo ricevuto la tua richiesta.\n\nTi rispondiamo con i produttori della rete che hanno quello che cerchi. I prodotti li abbiamo già assaggiati noi; se vuoi provarli nella tua cucina, ci accordiamo con il produttore. Poi ordini direttamente a loro. Se quello che cerchi non è ancora in rete, ti scriviamo quando arriva.\n\nIntanto, se vuoi scrivere il nome dei tuoi fornitori nel menu, c'è uno strumento gratuito: https://ilfilocorto.it/riga-menu.html";
        $oggettoConferma = 'Filo Corto – richiesta ricevuta';
    }
    spedisci($email, $oggettoConferma, $conferma . $firma, DESTINATARIO);
}
torna($ok ? 'grazie.html' : 'errore.html');
