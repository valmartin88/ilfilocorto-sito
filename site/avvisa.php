<?php
// Filo Corto – dice ai motori di ricerca che usano IndexNow (Bing, e quindi anche DuckDuckGo e altri) quali pagine sono nuove o cambiate.
// Google non usa IndexNow: per Google valgono la sitemap e Search Console.
// Parte da sola: conta.php la chiama a ogni visita e qui si lavora una volta sola per ogni versione del sito (versione.txt).
//   avvisa.php    -> fa il controllo e scrive com'è andato l'ultimo avviso (solo testo)
// Nessun parametro, nessun dato di chi visita. La chiave è pubblica per regola: dimostra solo che il file sta sul nostro sito.

require_once __DIR__ . '/conta-lib.php';

const AVVISA_CHIAVE = 'bec5fe5d7c39b024945a04b011003625';
const AVVISA_SITO = 'https://ilfilocorto.it/';
// i due indirizzi passano l'avviso agli stessi motori: se uno rifiuta, al giro dopo si prova l'altro
const AVVISA_SERVIZI = ['https://api.indexnow.org/indexnow', 'https://www.bing.com/indexnow'];
// se l'avviso non riesce si riprova dopo 10 minuti, un'ora, sei ore e un giorno; poi ci pensa la prossima versione del sito
const AVVISA_ATTESE = [600, 3600, 21600, 86400];

// una pagina è cambiata se cambiano titolo, descrizione o testo: la testata, il piede e lo stile non contano
function avvisa_impronta(string $file): string {
    $t = (string)@file_get_contents($file);
    $titolo = preg_match('~<title>.*?</title>\s*<meta name="description"[^>]*>~s', $t, $m) ? $m[0] : '';
    $testo = preg_match('~<main id="contenuto">(.*)</main>~s', $t, $m) ? $m[1] : $t;
    return md5($titolo . $testo);
}

// il perché di un rifiuto, come lo scrive il servizio: solo lettere e segni semplici
function avvisa_motivo(string $risposta): string {
    $j = json_decode($risposta, true);
    $t = '';
    foreach (['code', 'errorCode', 'message'] as $k) if (is_array($j) && isset($j[$k]) && is_string($j[$k])) $t .= ' ' . $j[$k];
    return substr(trim((string)preg_replace('/[^A-Za-z0-9 .,:;_-]+/', ' ', $t !== '' ? $t : strip_tags($risposta))), 0, 160);
}

function avvisa_motori(string $dove = ''): string {
    $versione = trim((string)@file_get_contents(__DIR__ . '/versione.txt'));
    if ($versione === '') return 'manca versione.txt';
    $h = @fopen(dirname(file_numeri()) . '/avvisi.json', 'c+');
    if (!$h) return 'non posso scrivere';
    if (!flock($h, LOCK_EX | LOCK_NB)) { fclose($h); return 'già al lavoro'; }
    $d = json_decode((string)stream_get_contents($h), true);
    if (!is_array($d)) $d = [];
    $scrivi = function () use ($h, &$d) { ftruncate($h, 0); rewind($h); fwrite($h, json_encode($d)); fflush($h); };
    $fine = function (string $t) use ($h) { flock($h, LOCK_UN); fclose($h); return $t; };

    if (($d['versione'] ?? '') === $versione) {
        if (empty($d['riprova']) || time() < (int)$d['riprova']) return $fine($d['esito'] ?? 'fatto');
    } else {
        // la copia del sito dura qualche secondo: si aspettano tre minuti dalla prima volta che si vede la versione nuova
        if (($d['vista'] ?? '') !== $versione) { $d['vista'] = $versione; $d['da'] = time(); $scrivi(); return $fine('versione nuova: avviso tra tre minuti'); }
        if (time() - (int)$d['da'] < 180) return $fine('versione nuova: avviso tra poco');
        $d['tentativi'] = 0;
    }

    preg_match_all('~<loc>(' . preg_quote(AVVISA_SITO, '~') . '([^<]*))</loc>~', (string)@file_get_contents(__DIR__ . '/sitemap.xml'), $m, PREG_SET_ORDER);
    $prima = is_array($d['pagine'] ?? null) ? $d['pagine'] : [];
    $ora = []; $cambiate = [];
    foreach ($m as $x) {
        $file = __DIR__ . '/' . $x[2] . ($x[2] === '' || substr($x[2], -1) === '/' ? 'index.html' : '');
        if (strpos($x[2], '..') !== false || !is_file($file)) continue;
        $ora[$x[2]] = avvisa_impronta($file);
        if (($prima[$x[2]] ?? '') !== $ora[$x[2]]) $cambiate[] = $x[1];
    }
    // si segna subito, con l'ora del prossimo tentativo: se il servizio non risponde non si riprova a ogni visita
    $d['versione'] = $versione; $d['riprova'] = 0; $d['esito'] = 'nessuna pagina cambiata';
    if (!$cambiate) { $d['pagine'] = $ora; $scrivi(); return $fine($d['esito']); }
    $volta = (int)($d['tentativi'] ?? 0); $attese = AVVISA_ATTESE; $servizi = AVVISA_SERVIZI;
    $d['tentativi'] = $volta + 1; $d['riprova'] = isset($attese[$volta]) ? time() + $attese[$volta] : 0;
    $d['esito'] = 'avviso partito, nessuna risposta'; $scrivi();
    if ($dove === '') $dove = $servizi[$volta % count($servizi)];
    $codice = 0; $risposta = '';
    if (function_exists('curl_init')) {
        $c = curl_init($dove);
        curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 5, CURLOPT_TIMEOUT => 12,
            CURLOPT_HTTPHEADER => ['Content-Type: application/json; charset=utf-8'],
            CURLOPT_POSTFIELDS => json_encode(['host' => parse_url(AVVISA_SITO, PHP_URL_HOST), 'key' => AVVISA_CHIAVE, 'keyLocation' => AVVISA_SITO . AVVISA_CHIAVE . '.txt', 'urlList' => array_slice($cambiate, 0, 10000)], JSON_UNESCAPED_SLASHES)]);
        $risposta = (string)curl_exec($c); $codice = (int)curl_getinfo($c, CURLINFO_HTTP_CODE); curl_close($c);
    }
    $bene = $codice === 200 || $codice === 202;
    if ($bene) { $d['pagine'] = $ora; $d['riprova'] = 0; }   // se è andata male restano da avvisare
    $motivo = $bene ? '' : avvisa_motivo($risposta);
    $d['esito'] = date('d/m/Y H:i') . ' – ' . (count($cambiate) === 1 ? '1 pagina' : count($cambiate) . ' pagine') . ', ' . ($bene ? 'avviso ricevuto' : 'avviso non riuscito')
        . ' (' . $codice . ($motivo !== '' ? ': ' . $motivo : '') . ')' . ($bene ? '' : ($d['riprova'] ? ', riprovo dopo le ' . date('H:i', $d['riprova']) . ' del ' . date('d/m', $d['riprova']) : ', riprovo con la prossima versione'));
    $scrivi();
    return $fine($d['esito']);
}

if (basename((string)($_SERVER['SCRIPT_FILENAME'] ?? '')) === 'avvisa.php') {
    header('Content-Type: text/plain; charset=utf-8'); header('X-Robots-Tag: noindex'); header('Cache-Control: no-store');
    echo avvisa_motori(), "\n";
}
