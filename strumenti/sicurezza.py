"""Filo Verde: cosa può fare ogni pagina dell'app (Content-Security-Policy).
Il browser esegue solo gli script scritti da noi (riconosciuti dall'impronta) e parla solo con il nostro sito,
con il meteo (met.no) e con le immagini del satellite (Sentinel). Anche se qualcuno riuscisse a infilare
del codice in un testo, il browser non lo esegue e i dati dell'azienda non possono partire verso altri siti.
Sta dentro la pagina perché sul server non mettiamo impostazioni. build.py la rimette a ogni costruzione."""
import base64, hashlib, re

SERVIZI = 'https://api.met.no https://sentinel-cogs.s3.us-west-2.amazonaws.com'
SEGNO = '<meta http-equiv="Content-Security-Policy" content="'


def proteggi(testo):
    testo = re.sub(re.escape(SEGNO) + r'[^>]*>\n?', '', testo)
    impronte = []
    for attributi, corpo in re.findall(r'<script\b([^>]*)>(.*?)</script>', testo, re.S):
        if 'src=' in attributi or 'ld+json' in attributi:
            continue
        i = "'sha256-" + base64.b64encode(hashlib.sha256(corpo.encode()).digest()).decode() + "'"
        if i not in impronte:
            impronte.append(i)
    regole = ["default-src 'self'", "script-src 'self' " + ' '.join(impronte), "connect-src 'self' " + SERVIZI, "img-src 'self' data: blob:", "style-src 'self' 'unsafe-inline'",
              "font-src 'self'", "worker-src 'self' blob:", "object-src 'none'", "frame-src 'self'", "base-uri 'none'", "form-action 'self'"]
    qui = re.search(r'<meta charset="utf-8">\n?', testo)
    assert qui, 'manca il charset'
    return testo[:qui.end()] + SEGNO + '; '.join(regole) + '">\n' + testo[qui.end():]


def proteggi_cartella(cartella):
    for f in sorted(cartella.rglob('*.html')):
        t = f.read_text(encoding='utf-8')
        n = proteggi(t)
        if n != t:
            f.write_text(n, encoding='utf-8')
