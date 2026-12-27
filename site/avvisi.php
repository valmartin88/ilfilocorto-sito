<?php
// Filo Corto – gli avvisi sul telefono di Filo Verde, mandati all'ora scelta anche ad app chiusa.
// Qui si tengono solo l'indirizzo tecnico che il browser dà per gli avvisi, le ore scelte e il giorno dell'ultimo invio: niente nomi, niente campi, niente posizione.
// Al telefono parte un colpo vuoto: il testo lo scrive il telefono con i suoi dati (site/filo-verde/sw.js e avvisi.js).
//   avvisi.php            -> manda gli avvisi arrivati a scadenza (lo chiama il server ogni cinque minuti; chiamarlo in più non fa danni)
//   avvisi.php?chiave=1   -> la chiave pubblica che serve al telefono per iscriversi
//   POST {indirizzo, mattina, sera}  iscrive o cambia le ore;  {via: indirizzo}  toglie;  {prova: indirizzo}  manda subito un avviso
// Il file sta in filocorto-dati, fuori dalla cartella pubblica. Chi non apre l'app per 90 giorni viene tolto da solo.

declare(strict_types=1);
require_once __DIR__ . '/conta-lib.php';

const AVVISI_CONTATTO = 'mailto:info@ilfilocorto.it';
// solo i servizi di avviso dei browser: Google, Mozilla, Apple, Microsoft
const AVVISI_SERVIZI = '~^https://(fcm\.googleapis\.com|[a-z0-9.-]+\.push\.services\.mozilla\.com|[a-z0-9.-]+\.push\.apple\.com|[a-z0-9.-]+\.notify\.windows\.com)/[\x21-\x7e]{10,900}$~i';
const AVVISI_ORA = '/^(0\d|1\d|2[0-3]):(00|30)$/';
const AVVISI_TARDI = 10800;     // oltre tre ore di ritardo l'avviso non serve più
const AVVISI_TANTI = 5000;      // iscritti al massimo
const AVVISI_NUOVI = 200;       // iscrizioni nuove in un'ora, al massimo

function avvisi_b64(string $b): string { return rtrim(strtr(base64_encode($b), '+/', '-_'), '='); }

// Legge il file, lascia fare la modifica e lo riscrive, tutto con il file bloccato.
function avvisi_dati(callable $fai) {
    $file = dirname(file_numeri()) . '/avvisi-telefono.json';
    $h = @fopen($file, 'c+');
    if (!$h || !flock($h, LOCK_EX)) return null;
    @chmod($file, 0600);
    $d = json_decode((string)stream_get_contents($h), true);
    $d = is_array($d) ? $d : [];
    foreach (['iscritti', 'gettoni', 'nuovi'] as $k) if (!is_array($d[$k] ?? null)) $d[$k] = [];
    $esito = $fai($d);
    $testo = json_encode($d, JSON_UNESCAPED_SLASHES);
    if ($testo !== false) { ftruncate($h, 0); rewind($h); fwrite($h, $testo); fflush($h); }
    flock($h, LOCK_UN); fclose($h);
    return $esito;
}

// La coppia di chiavi che fa riconoscere il nostro server ai servizi di avviso (VAPID). Nasce da sola la prima volta e non cambia più.
function avvisi_chiave(array &$d): bool {
    if (!empty($d['pubblica']) && !empty($d['privata'])) return true;
    if (!function_exists('openssl_pkey_new')) return false;
    $k = @openssl_pkey_new(['curve_name' => 'prime256v1', 'private_key_type' => OPENSSL_KEYTYPE_EC]);
    if (!$k || !@openssl_pkey_export($k, $pem)) return false;
    $x = openssl_pkey_get_details($k);
    if (empty($x['ec']['x']) || empty($x['ec']['y'])) return false;
    $d['privata'] = $pem;
    $d['pubblica'] = avvisi_b64("\x04" . str_pad($x['ec']['x'], 32, "\0", STR_PAD_LEFT) . str_pad($x['ec']['y'], 32, "\0", STR_PAD_LEFT));
    return true;
}

// Il gettone firmato per un servizio (ES256). Vale dodici ore e si riusa: Apple chiede di non rifarlo più di una volta all'ora.
function avvisi_gettone(array &$d, string $servizio): string {
    $g = $d['gettoni'][$servizio] ?? null;
    if (is_array($g) && ($g['fine'] ?? 0) > time() + 3600) return $g['t'];
    $fine = time() + 43200;
    $testo = avvisi_b64('{"typ":"JWT","alg":"ES256"}') . '.' . avvisi_b64((string)json_encode(['aud' => $servizio, 'exp' => $fine, 'sub' => AVVISI_CONTATTO], JSON_UNESCAPED_SLASHES));
    if (!openssl_sign($testo, $der, $d['privata'], OPENSSL_ALGO_SHA256)) return '';
    // openssl dà la firma in DER; qui servono i due numeri di 32 byte uno dopo l'altro
    $p = 2; $firma = '';
    for ($i = 0; $i < 2; $i++) { $n = ord($der[$p + 1]); $firma .= str_pad(ltrim(substr($der, $p + 2, $n), "\0"), 32, "\0", STR_PAD_LEFT); $p += 2 + $n; }
    $d['gettoni'][$servizio] = ['t' => $testo . '.' . avvisi_b64($firma), 'fine' => $fine];
    return $d['gettoni'][$servizio]['t'];
}

// Manda il colpo vuoto a più indirizzi insieme. Torna il codice di risposta di ognuno.
function avvisi_manda(array $lista, string $pubblica): array {
    $codici = [];
    if (!function_exists('curl_multi_init')) return $codici;
    foreach (array_chunk($lista, 25, true) as $gruppo) {
        $m = curl_multi_init(); $aperte = [];
        foreach ($gruppo as $id => $x) {
            $c = curl_init($x['dove']);
            curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => '', CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 5, CURLOPT_TIMEOUT => 12, CURLOPT_FOLLOWLOCATION => false,
                CURLOPT_HTTPHEADER => ['TTL: ' . AVVISI_TARDI, 'Urgency: high', 'Topic: giornata', 'Content-Length: 0', 'Content-Type:', 'Authorization: vapid t=' . $x['gettone'] . ', k=' . $pubblica]]);
            curl_multi_add_handle($m, $c); $aperte[$id] = $c;
        }
        do { $s = curl_multi_exec($m, $vivi); if ($vivi) curl_multi_select($m, 1.0); } while ($vivi && $s === CURLM_OK);
        foreach ($aperte as $id => $c) { $codici[$id] = (int)curl_getinfo($c, CURLINFO_HTTP_CODE); curl_multi_remove_handle($m, $c); curl_close($c); }
        curl_multi_close($m);
    }
    return $codici;
}

function avvisi_servizio(string $indirizzo): string { return 'https://' . strtolower((string)parse_url($indirizzo, PHP_URL_HOST)); }

// Prima si segna l'invio, poi si manda: se due giri si incrociano nessuno riceve due avvisi.
function avvisi_giro(?int $adesso = null): string {
    if (!is_file(dirname(file_numeri()) . '/avvisi-telefono.json')) return 'nessun iscritto';
    $zona = new DateTimeZone('Europe/Rome'); $adesso = $adesso ?? time();
    $oggi = (new DateTimeImmutable('@' . $adesso))->setTimezone($zona); $giorno = $oggi->format('Y-m-d');
    $pubblica = ''; $quanti = 0;
    $lista = avvisi_dati(function (array &$d) use ($adesso, $oggi, $giorno, &$pubblica, &$quanti) {
        $da = [];
        foreach ($d['iscritti'] as $id => $x) {
            if (($x['visto'] ?? 0) < $adesso - 90 * 86400) { unset($d['iscritti'][$id]); continue; }
            foreach (['mattina', 'sera'] as $k) {
                if (empty($x[$k]) || ($x['u' . $k] ?? '') === $giorno) continue;
                // fino a nove minuti dopo l'ora scelta, diversi per ognuno: non si chiede il meteo tutti nello stesso momento
                $ora = $oggi->setTime((int)substr($x[$k], 0, 2), (int)substr($x[$k], 3, 2))->getTimestamp() + 60 * (hexdec(substr((string)$id, 0, 4)) % 10);
                if ($adesso < $ora || $adesso > $ora + AVVISI_TARDI) continue;
                $d['iscritti'][$id]['u' . $k] = $giorno;
                $t = avvisi_chiave($d) ? avvisi_gettone($d, avvisi_servizio($x['dove'])) : '';
                if ($t !== '') $da[$id] = ['dove' => $x['dove'], 'gettone' => $t, 'k' => $k];
            }
        }
        $pubblica = $d['pubblica'] ?? ''; $quanti = count($d['iscritti']);
        return $da;
    });
    if (!$lista) return ($quanti === 1 ? '1 iscritto' : $quanti . ' iscritti') . ', nessun avviso da mandare';
    $codici = avvisi_manda($lista, $pubblica); $bene = 0;
    avvisi_dati(function (array &$d) use ($codici, $lista, &$bene) {
        foreach ($codici as $id => $c) {
            if ($c >= 200 && $c < 300) { $bene++; unset($d['iscritti'][$id]['no']); continue; }
            if (!isset($d['iscritti'][$id])) continue;
            if ($c === 404 || $c === 410) { unset($d['iscritti'][$id]); continue; }              // il telefono non c'è più
            if ($c === 0 || $c === 429 || $c >= 500) { unset($d['iscritti'][$id]['u' . $lista[$id]['k']]); }  // il servizio non risponde: si riprova al giro dopo
            elseif (($d['iscritti'][$id]['no'] = ($d['iscritti'][$id]['no'] ?? 0) + 1) > 6) unset($d['iscritti'][$id]);
        }
        $d['ultimo'] = date('c') . ' ' . $bene . ' su ' . count($lista);
    });
    return $bene . ' avvisi mandati su ' . count($lista);
}

function avvisi_json(array $d, int $stato = 200): void {
    http_response_code($stato);
    header('Content-Type: application/json; charset=utf-8'); header('Cache-Control: no-store'); header('X-Robots-Tag: noindex');
    echo json_encode($d, JSON_UNESCAPED_UNICODE); exit;
}

if (basename((string)($_SERVER['SCRIPT_FILENAME'] ?? '')) === 'avvisi.php') {
    if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'POST') {
        $q = json_decode((string)file_get_contents('php://input', false, null, 0, 8000), true);
        $testo = function (string $k) use ($q): string { return is_array($q) && isset($q[$k]) && is_string($q[$k]) ? $q[$k] : ''; };
        $sito = parse_url((string)($_SERVER['HTTP_ORIGIN'] ?? ''), PHP_URL_HOST);
        if ($sito && $sito !== parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST)) avvisi_json(['errore' => 'da qui no'], 403);
        if (($via = $testo('via')) !== '') {
            avvisi_dati(function (array &$d) use ($via) { unset($d['iscritti'][hash('sha256', $via)]); });
            avvisi_json(['ok' => 1]);
        }
        if (($prova = $testo('prova')) !== '') {
            $id = hash('sha256', $prova); $pubblica = '';
            $x = avvisi_dati(function (array &$d) use ($id, &$pubblica) {
                if (!isset($d['iscritti'][$id])) return 'manca';
                if (($d['iscritti'][$id]['prova'] ?? 0) > time() - 30) return 'aspetta';
                $d['iscritti'][$id]['prova'] = time();
                $t = avvisi_chiave($d) ? avvisi_gettone($d, avvisi_servizio($d['iscritti'][$id]['dove'])) : ''; $pubblica = $d['pubblica'] ?? '';
                return $t === '' ? 'chiave' : ['dove' => $d['iscritti'][$id]['dove'], 'gettone' => $t];
            });
            if (!is_array($x)) avvisi_json(['errore' => $x ?? 'dati'], $x === 'aspetta' ? 429 : ($x === 'manca' ? 404 : 503));
            $c = avvisi_manda([$id => $x], $pubblica)[$id] ?? 0;
            avvisi_json(['ok' => $c >= 200 && $c < 300 ? 1 : 0, 'codice' => $c], $c >= 200 && $c < 300 ? 200 : 502);
        }
        $dove = $testo('indirizzo'); $m = $testo('mattina'); $s = $testo('sera');
        if (!preg_match(AVVISI_SERVIZI, $dove) || ($m !== '' && !preg_match(AVVISI_ORA, $m)) || ($s !== '' && !preg_match(AVVISI_ORA, $s)) || $m . $s === '') avvisi_json(['errore' => 'dati'], 400);
        $prima = $testo('prima');
        $esito = avvisi_dati(function (array &$d) use ($dove, $m, $s, $prima) {
            if (!avvisi_chiave($d)) return 'chiave';
            if ($prima !== '' && $prima !== $dove) unset($d['iscritti'][hash('sha256', $prima)]);
            $id = hash('sha256', $dove); $c = $d['iscritti'][$id] ?? null;
            if (!$c) {
                if (troppe_nuove('avvisi', 12)) return 'pieno';
                $d['nuovi'] = array_values(array_filter($d['nuovi'], function ($t) { return $t > time() - 3600; }));
                if (count($d['iscritti']) >= AVVISI_TANTI || count($d['nuovi']) >= AVVISI_NUOVI) return 'pieno';
                $d['nuovi'][] = time(); $c = ['dove' => $dove];
            }
            // se l'ora scelta oggi è già passata si comincia da domani
            $ora = (new DateTimeImmutable('now', new DateTimeZone('Europe/Rome')));
            foreach (['mattina' => $m, 'sera' => $s] as $k => $v) { if (($c[$k] ?? '') !== $v) { $c[$k] = $v; unset($c['u' . $k]); if ($v !== '' && $ora->format('H:i') >= $v) $c['u' . $k] = $ora->format('Y-m-d'); } }
            $c['visto'] = time(); $d['iscritti'][$id] = $c;
            return 'ok';
        });
        avvisi_json($esito === 'ok' ? ['ok' => 1] : ['errore' => $esito ?? 'dati'], $esito === 'ok' ? 200 : 503);
    }
    if (isset($_GET['chiave'])) {
        $k = avvisi_dati(function (array &$d) { return avvisi_chiave($d) ? $d['pubblica'] : null; });
        avvisi_json($k ? ['chiave' => $k] : ['errore' => 'chiave'], $k ? 200 : 503);
    }
    if (PHP_SAPI !== 'cli') { header('Content-Type: text/plain; charset=utf-8'); header('X-Robots-Tag: noindex'); header('Cache-Control: no-store'); }
    echo avvisi_giro(), "\n";
}
