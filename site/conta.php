<?php
// Filo Corto – contatore delle visite alle pagine dei produttori.
// Niente cookie, niente indirizzi IP, niente dati personali: per ogni mese e per ogni pagina si salva solo un numero.
// I numeri servono a dire a ogni produttore quante volte è stata vista la sua pagina.
//
//   conta.php?p=la-libellula   -> +1 alla pagina produttori/la-libellula.html (lo chiama la pagina stessa)
//   conta.php?stato=1          -> i numeri per mese (solo testo)
//
// Il file dei numeri sta fuori dalla cartella pubblica, se si può; altrimenti in dati/ (protetta da .htaccess).

header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');

$cartella = dirname(__DIR__) . '/filocorto-dati';
if (!is_dir($cartella) && !@mkdir($cartella, 0750, true)) {
    $cartella = __DIR__ . '/dati';
    if (!is_dir($cartella)) { @mkdir($cartella, 0750, true); }
    if (!is_file($cartella . '/.htaccess')) { @file_put_contents($cartella . '/.htaccess', "Require all denied\nDeny from all\n"); }
}
$FILE = $cartella . '/visite.json';

function leggi(string $f): array {
    if (!is_file($f)) return [];
    $d = json_decode((string)file_get_contents($f), true);
    return is_array($d) ? $d : [];
}

if (isset($_GET['stato'])) {
    header('Content-Type: text/plain; charset=utf-8');
    $d = leggi($FILE);
    krsort($d);
    echo "Filo Corto – visite alle pagine dei produttori (senza cookie né dati personali)\n";
    if (!$d) { echo "\nAncora nessuna visita registrata.\n"; exit; }
    foreach ($d as $mese => $pagine) {
        arsort($pagine);
        echo "\n$mese\n";
        foreach ($pagine as $p => $n) { echo str_pad((string)$n, 6, ' ', STR_PAD_LEFT) . "  $p\n"; }
    }
    exit;
}

$p = (string)($_GET['p'] ?? $_POST['p'] ?? '');
$ua = strtolower((string)($_SERVER['HTTP_USER_AGENT'] ?? ''));
$robot = $ua === '' || preg_match('/bot|crawl|spider|slurp|preview|fetch|monitor|headless|lighthouse/', $ua);
if (preg_match('/^[a-z0-9-]{1,80}$/', $p) && is_file(__DIR__ . '/produttori/' . $p . '.html') && !$robot) {
    $h = @fopen($FILE, 'c+');
    if ($h && flock($h, LOCK_EX)) {
        $d = json_decode((string)stream_get_contents($h), true);
        if (!is_array($d)) $d = [];
        $mese = date('Y-m');
        $d[$mese][$p] = ($d[$mese][$p] ?? 0) + 1;
        ftruncate($h, 0); rewind($h);
        fwrite($h, json_encode($d, JSON_PRETTY_PRINT));
        fflush($h); flock($h, LOCK_UN);
    }
    if ($h) fclose($h);
}
http_response_code(204);
