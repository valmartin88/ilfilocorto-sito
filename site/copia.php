<?php
// Filo Corto – la copia al sicuro di Filo Verde: i dati di un'azienda, chiusi dal telefono con un codice che qui non arriva mai.
// Al server arriva un pacchetto già cifrato (AES-GCM) e un indirizzo ricavato dal codice: chi legge questi file non può aprirli, nemmeno noi.
//   POST {fai:'salva', chi, base, dati}  salva; base è la versione che il telefono crede di sostituire: se nel frattempo un altro telefono ha salvato, risponde 409
//   POST {fai:'leggi', chi}              restituisce la copia;   {fai:'togli', chi}  la cancella
// I file stanno in filocorto-dati/copie, fuori dalla cartella pubblica. Una copia ferma da più di un anno si cancella da sola.

declare(strict_types=1);
require_once __DIR__ . '/conta-lib.php';

const COPIA_GRANDE = 4000000;       // caratteri, circa 3 MB di dati
const COPIE_TANTE = 2000;           // copie in tutto
const COPIE_SPAZIO = 1500000000;    // byte in tutto
const COPIE_NUOVE = 60;             // copie nuove in un'ora
const COPIA_FERMA = 31622400;       // 366 giorni

function copia_dice(array $d, int $stato = 200): void {
    http_response_code($stato);
    header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
    echo json_encode($d, JSON_UNESCAPED_SLASHES); exit;
}
function copia_versione(string $dati): string { return substr(hash('sha256', $dati), 0, 16); }

// Toglie le copie ferme da un anno e dice quante ne restano, quanto pesano e quante sono nate nell'ultima ora.
function copie_conta(string $cartella): array {
    $n = 0; $peso = 0; $nuove = 0; $ora = time();
    foreach (glob($cartella . '/*.txt') ?: [] as $f) {
        $m = (int)@filemtime($f);
        if ($m < $ora - COPIA_FERMA) { @unlink($f); @unlink(substr($f, 0, -4) . '.nata'); continue; }
        $n++; $peso += (int)@filesize($f);
        if ((int)@filemtime(substr($f, 0, -4) . '.nata') > $ora - 3600) $nuove++;
    }
    return [$n, $peso, $nuove];
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'POST') copia_dice(['errore' => 'niente da vedere qui'], 405);
$sito = parse_url((string)($_SERVER['HTTP_ORIGIN'] ?? ''), PHP_URL_HOST);
if ($sito && $sito !== parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST)) copia_dice(['errore' => 'da qui no'], 403);
$q = json_decode((string)file_get_contents('php://input', false, null, 0, COPIA_GRANDE + 1000), true);
$chi = is_array($q) && is_string($q['chi'] ?? null) ? $q['chi'] : '';
if (!preg_match('/^[a-f0-9]{64}$/', $chi)) copia_dice(['errore' => is_array($q) ? 'dati' : 'grande'], is_array($q) ? 400 : 413);

$cartella = dirname(file_numeri()) . '/copie';
if (!is_dir($cartella)) @mkdir($cartella, 0700, true);
$file = $cartella . '/' . hash('sha256', $chi);     // il nome del file non basta per leggere o cambiare la copia
$fai = $q['fai'] ?? '';

if ($fai === 'leggi') {
    $dati = is_file($file . '.txt') ? @file_get_contents($file . '.txt') : false;
    if (!is_string($dati) || $dati === '') copia_dice(['errore' => 'manca'], 404);
    @touch($file . '.txt');
    copia_dice(['dati' => $dati, 'versione' => copia_versione($dati)]);
}
if ($fai === 'togli') {
    foreach (['.txt', '.nata'] as $e) if (is_file($file . $e)) @unlink($file . $e);
    copia_dice(['ok' => 1]);
}
if ($fai !== 'salva') copia_dice(['errore' => 'dati'], 400);

$dati = is_string($q['dati'] ?? null) ? $q['dati'] : ''; $base = is_string($q['base'] ?? null) ? $q['base'] : '';
if (strlen($dati) > COPIA_GRANDE) copia_dice(['errore' => 'grande'], 413);
if (!preg_match('~^[A-Za-z0-9+/]{40,}={0,2}$~D', $dati)) copia_dice(['errore' => 'dati'], 400);

// una alla volta: due telefoni che salvano insieme non si scrivono sopra
$blocco = @fopen($cartella . '/blocco', 'c');
if (!$blocco || !flock($blocco, LOCK_EX)) copia_dice(['errore' => 'server'], 503);
$prima = is_file($file . '.txt') ? (string)@file_get_contents($file . '.txt') : '';
if ($prima === '') {
    [$n, $peso, $nuove] = copie_conta($cartella);
    if ($n >= COPIE_TANTE || $peso > COPIE_SPAZIO || $nuove >= COPIE_NUOVE || troppe_nuove('copie', 8)) copia_dice(['errore' => 'pieno'], 503);
    @touch($file . '.nata');
} elseif ($base !== 'comunque' && $base !== copia_versione($prima)) copia_dice(['errore' => 'altra', 'versione' => copia_versione($prima)], 409);
// prima si scrive di fianco, poi si scambia: se la rete o il server cadono a metà resta buona la copia di prima
$nuovo = $file . '.nuova';
if (@file_put_contents($nuovo, $dati) !== strlen($dati) || !@rename($nuovo, $file . '.txt')) { @unlink($nuovo); copia_dice(['errore' => 'server'], 503); }
@chmod($file . '.txt', 0600);
flock($blocco, LOCK_UN);
copia_dice(['ok' => 1, 'versione' => copia_versione($dati)]);
