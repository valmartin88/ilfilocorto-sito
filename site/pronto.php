<?php
// Filo Corto – «Pronto da vendere»: la lista che i produttori mandano da Filo Verde.
// Arriva a info@ilfilocorto.it con un link per dire sì o no. Solo dopo il sì compare in disponibile.html.
// Il file sta in filocorto-dati, fuori dalla cartella pubblica; le voci si cancellano 30 giorni dopo la loro scadenza.

declare(strict_types=1);
require __DIR__ . '/conta-lib.php';
date_default_timezone_set('Europe/Rome');

const DESTINATARIO = 'info@ilfilocorto.it';
const UNITA = ['kg' => 'kg', 'l' => 'litri', 'pz' => 'pezzi', 'cas' => 'cassette'];

function json(array $d, int $stato = 200): void {
    http_response_code($stato);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo json_encode($d, JSON_UNESCAPED_UNICODE);
    exit;
}

function pulito(mixed $v, int $max): string {
    return is_string($v) ? mb_substr(trim((string)preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v)), 0, $max) : '';
}

function h(string $t): string { return htmlspecialchars($t, ENT_QUOTES, 'UTF-8'); }

function giorno(string $d): string { return (int)substr($d, 8, 2) . '/' . (int)substr($d, 5, 2) . '/' . substr($d, 0, 4); }

function quanto(array $v): string {
    return rtrim(rtrim(number_format((float)$v['q'], 1, ',', '.'), '0'), ',') . ' ' . UNITA[$v['u']];
}

// Legge il file, lascia fare la modifica e lo riscrive, tutto con il file bloccato.
function lista(callable $fai): mixed {
    $h = @fopen(dirname(file_numeri()) . '/pronti.json', 'c+');
    if (!$h || !flock($h, LOCK_EX)) { return null; }
    $d = json_decode((string)stream_get_contents($h), true);
    $d = ['voci' => is_array($d['voci'] ?? null) ? $d['voci'] : [], 'invii' => is_array($d['invii'] ?? null) ? $d['invii'] : []];
    $limite = date('Y-m-d', time() - 30 * 86400);
    $d['voci'] = array_filter($d['voci'], fn($v) => $v['fino'] >= $limite);
    $d['invii'] = array_values(array_filter($d['invii'], fn($r) => $r['t'] > time() - 3600));
    $esito = $fai($d);
    ftruncate($h, 0); rewind($h);
    fwrite($h, json_encode($d, JSON_UNESCAPED_UNICODE));
    fflush($h); flock($h, LOCK_UN); fclose($h);
    return $esito;
}

// La pagina con i due tasti, per chi decide in Filo Corto.
function pagina(string $titolo, string $corpo): void {
    header('Content-Type: text/html; charset=utf-8');
    header('X-Robots-Tag: noindex');
    header('Referrer-Policy: no-referrer');
    header('Cache-Control: no-store');
    echo '<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' . h($titolo) . '</title>'
        . '<style>body{margin:0;background:#e8f0ea;color:#191d1a;font:400 18px/1.5 Arial,sans-serif}main{max-width:620px;margin:auto;padding:32px 22px}h1{font-size:34px;line-height:1.1;letter-spacing:-.03em;margin:0 0 6px}'
        . 'section{background:#fff;border-radius:18px;padding:20px 22px;margin-top:16px}h2{margin:0;font-size:24px}p{margin:6px 0 0}.a{color:#b5470f;font-weight:600}.v{color:#2f5d3a;font-weight:600}form{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}'
        . 'button{min-height:52px;padding:0 24px;border-radius:99px;border:1.5px solid #2f5d3a;background:#fff;color:#2f5d3a;font:600 17px Arial,sans-serif}.p{background:#e8692c;border-color:#e8692c;color:#191d1a}</style></head><body><main>'
        . $corpo . '</main></body></html>';
    exit;
}

$metodo = $_SERVER['REQUEST_METHOD'] ?? 'GET';
$azione = $metodo === 'POST' ? pulito($_POST['azione'] ?? '', 10) : '';

// 1. La lista per le cucine: solo le voci con il sì e non scadute. Niente email, niente prezzi.
if ($metodo === 'GET' && isset($_GET['lista'])) {
    $oggi = date('Y-m-d');
    $v = lista(fn(&$d) => $d['voci']) ?? [];
    $v = array_filter($v, fn($x) => $x['stato'] === 'si' && $x['fino'] >= $oggi);
    usort($v, fn($a, $b) => strcmp($b['quando'], $a['quando']));
    json(['voci' => array_map(fn($x) => ['nome' => $x['nome'], 'q' => quanto($x), 'fino' => $x['fino'], 'nota' => $x['nota'], 'azienda' => $x['azienda'], 'comune' => $x['comune']], $v)]);
}

// 2. Il produttore manda la lista dall'app.
if ($azione === 'manda') {
    $azienda = pulito($_POST['azienda'] ?? '', 80);
    $comune = pulito($_POST['comune'] ?? '', 80);
    $email = pulito($_POST['email'] ?? '', 120);
    $voci = json_decode(is_string($_POST['voci'] ?? null) ? substr($_POST['voci'], 0, 20000) : '', true);
    if ($azienda === '' || $comune === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || ($_POST['ok'] ?? '') !== 'si' || !is_array($voci) || !$voci || count($voci) > 20) {
        json(['ok' => false], 400);
    }
    $nuove = [];
    foreach ($voci as $v) {
        if (!is_array($v)) { json(['ok' => false], 400); }
        $q = is_numeric($v['q'] ?? null) ? (float)$v['q'] : 0.0;
        $nome = pulito($v['nome'] ?? '', 60);
        $fino = pulito($v['fino'] ?? '', 10);
        $u = pulito($v['u'] ?? '', 4);
        $g = DateTime::createFromFormat('!Y-m-d', $fino);
        if ($nome === '' || $q <= 0 || $q > 1e7 || !isset(UNITA[$u]) || !$g || $g->format('Y-m-d') !== $fino || $fino < date('Y-m-d')) { json(['ok' => false], 400); }
        $fino = min($fino, date('Y-m-d', time() + 60 * 86400));
        $nuove[bin2hex(random_bytes(16))] = [
            'id' => pulito($v['id'] ?? '', 20), 'nome' => $nome, 'q' => $q, 'u' => $u, 'fino' => $fino, 'nota' => pulito($v['nota'] ?? '', 120),
            'prezzo' => is_numeric($v['prezzo'] ?? null) ? max(0, round((float)$v['prezzo'], 2)) : 0, 'avviso' => pulito($v['avviso'] ?? '', 200),
            'azienda' => $azienda, 'comune' => $comune, 'email' => $email, 'stato' => 'attesa', 'quando' => date('c'), 'invio' => '',
        ];
    }
    $invio = bin2hex(random_bytes(16));
    foreach ($nuove as &$n) { $n['invio'] = $invio; }
    unset($n);
    // Al massimo 6 invii all'ora dallo stesso indirizzo e 60 in tutto; dell'indirizzo si tiene solo un'impronta, per un'ora.
    $chi = substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . '|' . __FILE__), 0, 16);
    $salvato = lista(function (&$d) use ($nuove, $chi) {
        if (count($d['invii']) >= 60 || count(array_filter($d['invii'], fn($r) => $r['h'] === $chi)) >= 6 || count($d['voci']) > 3000) { return false; }
        $d['invii'][] = ['t' => time(), 'h' => $chi];
        // la stessa azienda rimanda lo stesso prodotto: la proposta vecchia ancora in attesa lascia il posto alla nuova
        foreach ($nuove as $k => $n) {
            foreach ($d['voci'] as $kk => $x) {
                if ($x['stato'] === 'attesa' && $x['email'] === $n['email'] && $x['nome'] === $n['nome'] && $x['id'] === $n['id']) { unset($d['voci'][$kk]); }
            }
            $d['voci'][$k] = $n;
        }
        return true;
    });
    if (!$salvato) { json(['ok' => false], 429); }
    $testo = "Pronto da vendere, da Filo Verde\n\nAzienda: $azienda\nComune: $comune\nEmail: $email\n\n";
    foreach ($nuove as $n) {
        $testo .= '- ' . $n['nome'] . ', ' . quanto($n) . ($n['prezzo'] ? ', ' . number_format($n['prezzo'], 2, ',', '.') . ' €' : '') . ', fino al ' . giorno($n['fino'])
            . ($n['nota'] !== '' ? "\n  Nota: " . $n['nota'] : '') . ($n['avviso'] !== '' ? "\n  Attenzione: " . $n['avviso'] : '') . "\n";
    }
    $testo .= "\nPer mostrarli alle cucine, o per dire di no:\nhttps://ilfilocorto.it/pronto.php?i=$invio\n\nRicorda: alle cucine solo prodotti già assaggiati.\n";
    $int = implode("\r\n", ['From: Filo Corto <info@ilfilocorto.it>', 'Reply-To: ' . $email, 'MIME-Version: 1.0', 'Content-Type: text/plain; charset=UTF-8', 'Content-Transfer-Encoding: 8bit']);
    $partita = mail(DESTINATARIO, '=?UTF-8?B?' . base64_encode('Pronto da vendere: ' . $azienda) . '?=', $testo, $int, '-f info@ilfilocorto.it');
    if (!$partita) {
        lista(function (&$d) use ($nuove) { $d['voci'] = array_diff_key($d['voci'], $nuove); });
        json(['ok' => false], 500);
    }
    conta_uno('pronto-mandato');
    $chiavi = [];
    foreach ($nuove as $k => $n) { $chiavi[$n['id']] = $k; }
    json(['ok' => true, 'chiavi' => $chiavi]);
}

// 3. Il produttore dice «Finito» o corregge: la voce sparisce subito.
if ($azione === 'togli') {
    $k = pulito($_POST['k'] ?? '', 40);
    lista(function (&$d) use ($k) { unset($d['voci'][$k]); });
    json(['ok' => true]);
}

// 4. Filo Corto apre il link dell'email e decide, prodotto per prodotto. Aprire il link non cambia niente: serve il tasto.
$invio = pulito($metodo === 'POST' ? ($_POST['i'] ?? '') : ($_GET['i'] ?? ''), 40);
if (preg_match('/^[a-f0-9]{32}$/', $invio)) {
    if ($azione === 'si' || $azione === 'no') {
        $k = pulito($_POST['k'] ?? '', 40);
        lista(function (&$d) use ($k, $invio, $azione) { if (($d['voci'][$k]['invio'] ?? '') === $invio) { $d['voci'][$k]['stato'] = $azione; } });
        header('Location: pronto.php?i=' . $invio, true, 303);
        exit;
    }
    $voci = array_filter(lista(fn(&$d) => $d['voci']) ?? [], fn($v) => $v['invio'] === $invio);
    if (!$voci) { pagina('Pronto da vendere', '<h1>Non c’è più niente qui</h1><p>Il produttore ha tolto o corretto questi prodotti.</p>'); }
    $p = reset($voci);
    $c = '<h1>' . h($p['azienda']) . '</h1><p>' . h($p['comune']) . ', <a href="mailto:' . h($p['email']) . '">' . h($p['email']) . '</a></p>';
    foreach ($voci as $k => $v) {
        $c .= '<section><h2>' . h($v['nome']) . ', ' . h(quanto($v)) . '</h2><p>Fino al ' . giorno($v['fino']) . ($v['prezzo'] ? '. Prezzo: ' . number_format($v['prezzo'], 2, ',', '.') . ' € (lo vedi solo tu)' : '') . '</p>'
            . ($v['nota'] !== '' ? '<p>' . h($v['nota']) . '</p>' : '') . ($v['avviso'] !== '' ? '<p class="a">' . h($v['avviso']) . '</p>' : '')
            . ($v['stato'] === 'si' ? '<p class="v">Le cucine lo vedono.</p>' : ($v['stato'] === 'no' ? '<p class="a">Non si vede.</p>' : ''))
            . '<form method="post"><input type="hidden" name="i" value="' . $invio . '"><input type="hidden" name="k" value="' . h((string)$k) . '">'
            . ($v['stato'] !== 'si' ? '<button class="p" name="azione" value="si">Mostralo alle cucine</button>' : '') . ($v['stato'] !== 'no' ? '<button name="azione" value="no">' . ($v['stato'] === 'si' ? 'Toglilo' : 'No') . '</button>' : '') . '</form></section>';
    }
    pagina('Pronto da vendere: ' . $p['azienda'], $c . '<p style="margin-top:20px">Alle cucine solo prodotti già assaggiati. <a href="disponibile.html">Guarda la pagina</a></p>');
}
json(['ok' => false], 400);
