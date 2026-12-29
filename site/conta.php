<?php
// Filo Corto – contatore di visite e clic.
// Niente cookie, niente indirizzi IP, niente dati personali: per ogni mese e per ogni voce si salva solo un numero (vedi conta-lib.php).
//
//   conta.php?p=la-libellula         -> +1 alla pagina produttori/la-libellula.html (lo chiama la pagina stessa)
//   conta.php?p=tipici-castelmagno   -> +1 alla scheda prodotti-tipici/castelmagno.html (tipici-index = la mappa)
//   conta.php?p=salva-limone          -> +1 alla scheda filo-verde/limone.html (salva-index = la pagina iniziale)
//   conta.php?p=app-installata        -> +1 alle installazioni di Filo Verde (anche app-aperta, app-azienda e app-azienda-iniziata)
//   conta.php?p=clic-candidati       -> +1 ai clic verso la candidatura (anche clic-cucina e clic-whatsapp)
//   conta.php?stato=1                -> i numeri per mese (solo testo)
// I moduli arrivati (modulo-…, chiesto-…) li conta invia.php: da qui non si possono aggiungere.

require __DIR__ . '/conta-lib.php';
header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');

if (isset($_GET['stato'])) {
    header('Content-Type: text/plain; charset=utf-8');
    $d = is_file(file_numeri()) ? json_decode((string)file_get_contents(file_numeri()), true) : [];
    if (!is_array($d)) $d = [];
    krsort($d);
    echo "Filo Corto – visite alle pagine dei produttori (senza cookie né dati personali)\n";
    if (!$d) { echo "\nAncora nessuna visita registrata.\n"; exit; }
    $gruppi = ['' => 'Produttori', 'modulo-' => 'Moduli arrivati', 'chiesto-' => 'Prodotti chiesti dalle cucine', 'clic-' => 'Clic', 'tipici-' => 'Mappa e schede dei prodotti tipici', 'app-' => 'Filo Verde, uso dell’app', 'salva-' => 'Filo Verde, pagine'];
    foreach ($d as $mese => $voci) {
        arsort($voci);
        echo "\n$mese\n";
        foreach ($gruppi as $inizio => $titolo) {
            $righe = array_filter($voci, function ($v) use ($inizio) {
                return $inizio === '' ? !preg_match('/^(modulo|chiesto|clic|tipici|app|salva)-/', (string)$v) : strpos((string)$v, $inizio) === 0;
            }, ARRAY_FILTER_USE_KEY);
            if (!$righe) continue;
            echo $inizio === '' ? '' : "\n  $titolo (" . array_sum($righe) . ")\n";
            foreach ($righe as $v => $n) { echo str_pad((string)$n, 6, ' ', STR_PAD_LEFT) . '  ' . substr((string)$v, strlen($inizio)) . "\n"; }
        }
    }
    exit;
}

$p = $_GET['p'] ?? $_POST['p'] ?? '';
$p = is_string($p) ? $p : '';
$ua = strtolower((string)($_SERVER['HTTP_USER_AGENT'] ?? ''));
$robot = $ua === '' || preg_match('/bot|crawl|spider|slurp|preview|fetch|monitor|headless|lighthouse/', $ua);
$vera = in_array($p, ['clic-candidati', 'clic-cucina', 'clic-whatsapp', 'app-installata', 'app-aperta', 'app-azienda', 'app-azienda-iniziata'], true)
    || (strpos($p, 'tipici-') === 0 && scheda_vera(substr($p, 7)))
    || (preg_match('/^salva-([a-z0-9-]{1,60})$/', $p, $m) && is_file(__DIR__ . '/filo-verde/' . $m[1] . '.html'))
    || (preg_match('/^[a-z0-9-]{1,80}$/', $p) && is_file(__DIR__ . '/produttori/' . $p . '.html'));
if ($vera && !$robot) conta_uno($p);
http_response_code(204);
// quando il sito è cambiato, avvisa Bing e gli altri motori (vedi avvisa.php). Chi visita non aspetta: la risposta è già partita
if ($vera && !$robot) {
    if (function_exists('fastcgi_finish_request')) fastcgi_finish_request(); elseif (function_exists('litespeed_finish_request')) litespeed_finish_request();
    try { require_once __DIR__ . '/avvisa.php'; avvisa_motori(); } catch (Throwable $e) { }
    // di riserva: gli avvisi sul telefono li manda il server ogni cinque minuti (vedi avvisi.php), ma se quel giro salta ci pensa una visita
    try { require_once __DIR__ . '/avvisi.php'; avvisi_giro(); } catch (Throwable $e) { }
}
