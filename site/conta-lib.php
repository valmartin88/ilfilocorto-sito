<?php
// Filo Corto – il file dei numeri, usato da conta.php (visite e clic) e da invia.php (moduli arrivati).
// Niente cookie, niente indirizzi IP, niente dati personali: per ogni mese e per ogni voce si salva solo un numero.
// Il file sta fuori dalla cartella pubblica, se si può; altrimenti in dati/ (protetta da .htaccess).

// Protezioni di tutte le risposte del server: solo https, niente pagine dentro altri siti, niente tipi di file indovinati.
if (PHP_SAPI !== 'cli' && !headers_sent()) {
    header('Strict-Transport-Security: max-age=15552000');
    header('X-Content-Type-Options: nosniff');
    header('X-Frame-Options: DENY');
    header("Content-Security-Policy: frame-ancestors 'none'");
}

// Quante cose nuove può creare lo stesso indirizzo in un'ora. Dell'indirizzo si tiene solo un'impronta, per un'ora.
function troppe_nuove(string $cosa, int $massimo): bool {
    $h = @fopen(dirname(file_numeri()) . '/nuove-' . $cosa . '.json', 'c+');
    if (!$h || !flock($h, LOCK_EX)) { if ($h) fclose($h); return false; }
    $d = json_decode((string)stream_get_contents($h), true);
    $d = is_array($d) ? $d : [];
    $sale = is_string($d['sale'] ?? null) ? $d['sale'] : bin2hex(random_bytes(16));
    $l = array_values(array_filter(is_array($d['l'] ?? null) ? $d['l'] : [], function ($r) { return is_array($r) && ($r['t'] ?? 0) > time() - 3600; }));
    $chi = substr(hash('sha256', $sale . ($_SERVER['REMOTE_ADDR'] ?? '')), 0, 16);
    $troppe = count(array_filter($l, function ($r) use ($chi) { return ($r['h'] ?? '') === $chi; })) >= $massimo;
    if (!$troppe) $l[] = ['t' => time(), 'h' => $chi];
    ftruncate($h, 0); rewind($h); fwrite($h, (string)json_encode(['sale' => $sale, 'l' => $l])); fflush($h); flock($h, LOCK_UN); fclose($h);
    return $troppe;
}

function file_numeri(): string {
    $cartella = dirname(__DIR__) . '/filocorto-dati';
    if (!is_dir($cartella) && !@mkdir($cartella, 0750, true)) {
        $cartella = __DIR__ . '/dati';
        if (!is_dir($cartella)) { @mkdir($cartella, 0750, true); }
        if (!is_file($cartella . '/.htaccess')) { @file_put_contents($cartella . '/.htaccess', "Require all denied\nDeny from all\n"); }
    }
    return $cartella . '/visite.json';
}

function conta_uno(string $voce): void {
    $h = @fopen(file_numeri(), 'c+');
    if ($h && flock($h, LOCK_EX)) {
        $d = json_decode((string)stream_get_contents($h), true);
        if (!is_array($d)) $d = [];
        $mese = date('Y-m');
        $d[$mese][$voce] = ($d[$mese][$voce] ?? 0) + 1;
        ftruncate($h, 0); rewind($h);
        fwrite($h, json_encode($d, JSON_PRETTY_PRINT));
        fflush($h); flock($h, LOCK_UN);
    }
    if ($h) fclose($h);
}

// «arrivo» dei moduli: vale solo se è una scheda che esiste davvero.
function scheda_vera(string $slug): bool {
    return preg_match('/^[a-z0-9-]{1,80}$/', $slug) === 1 && is_file(__DIR__ . '/prodotti-tipici/' . $slug . '.html');
}
