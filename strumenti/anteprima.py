"""Anteprima di una versione nuova del sito, da far vedere a Val prima di pubblicarla.

Uso (dalla cartella dell'archivio):
  python3 strumenti/anteprima.py apri <cartella>   copia in site/anteprima/ il sito costruito in <cartella>
                                                  (di solito la cartella site/ di un ramo di prova, es. ../fc-prova/site)
  python3 strumenti/anteprima.py chiudi            al posto dell'anteprima lascia pagine che rimandano a quelle vere

L'anteprima:
- non finisce su Google (noindex, fuori dalla mappa del sito) e porta in alto la scritta «Anteprima… non è ancora online»;
- usa le foto e i caratteri del sito vero (un piccolo foto.php che passa le richieste a quello principale);
- i moduli mandano al vero invia.php; le 5 guide storiche (solo sul server) si aprono dal sito vero.
Il server non cancella mai i file: per questo «chiudi» non toglie le pagine, le trasforma in rimandi.
"""
import pathlib
import re
import shutil
import sys

RADICE = pathlib.Path(__file__).resolve().parent.parent
DEST = RADICE / 'site' / 'anteprima'
SALTA = {'ricevi-foto.php', 'invia.php', 'sitemap.xml', 'foto.php', 'anteprima'}
STORICHE = ['vendere-ai-ristoranti', 'documenti-per-vendere-ai-ristoranti', 'cosa-chiede-uno-chef', 'listino-per-ristoranti', 'filiera-corta-km-0']
AVVISO = ('<div style="background:#eef3ef;color:#2f5d3a;text-align:center;font:600 13px/1.4 Archivo,Arial,sans-serif;padding:7px 12px">'
          'Anteprima della nuova versione · non è ancora online</div>')


def apri(sorgente):
    if DEST.exists():
        shutil.rmtree(DEST)
    for f in sorgente.rglob('*'):
        rel = f.relative_to(sorgente)
        if rel.parts[0] in SALTA or f.is_dir():
            continue
        out = DEST / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if f.suffix == '.html':
            t = f.read_text(encoding='utf-8')
            t = re.sub(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex, nofollow">', t)
            if 'name="robots"' not in t:
                t = t.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">', 1)
            t = re.sub(r'href="(?:\.\./)*fonts/', 'href="/fonts/', t)
            t = re.sub(r'action="(?:\.\./)*invia\.php"', 'action="/invia.php"', t)
            for s in STORICHE:
                t = re.sub(r'href="(?:\.\./)*(?:guide/)?' + re.escape(s) + r'\.html"', f'href="/guide/{s}.html"', t)
            t = t.replace('<a class="salta" href="#contenuto">Vai al contenuto</a>', '<a class="salta" href="#contenuto">Vai al contenuto</a>\n' + AVVISO, 1)
            out.write_text(t, encoding='utf-8')
        elif f.name == 'style.css':
            out.write_text(f.read_text(encoding='utf-8').replace('url(fonts/', 'url(/fonts/'), encoding='utf-8')
        else:
            shutil.copy2(f, out)
    (DEST / 'foto.php').write_text("<?php\n// Anteprima: usa le foto vere del sito (cartella foto/ in alto).\nrequire __DIR__ . '/../foto.php';\n", encoding='utf-8')
    print(sum(1 for _ in DEST.rglob('*.html')), "pagine nell'anteprima: https://ilfilocorto.it/anteprima/ (dal prossimo aggiornamento, al minuto 17)")


def chiudi():
    pagine = [p.relative_to(DEST) for p in DEST.rglob('*.html')] if DEST.exists() else []
    if DEST.exists():
        shutil.rmtree(DEST)
    for rel in pagine:
        u = '/' + str(rel).replace('\\', '/')
        u = u[:-len('index.html')] if u.endswith('index.html') else u
        out = DEST / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text('<!doctype html>\n<html lang="it"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                       f'<meta http-equiv="refresh" content="0; url={u}"><title>Filo Corto</title></head>'
                       f'<body><p><a href="{u}">Vai alla pagina</a></p></body></html>\n', encoding='utf-8')
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / 'foto.php').write_text("<?php\n// Anteprima chiusa.\nhttp_response_code(404);\n", encoding='utf-8')
    print(len(pagine), 'pagine dell\'anteprima ora rimandano a quelle vere')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'apri':
        apri(pathlib.Path(sys.argv[2]).resolve())
    elif len(sys.argv) == 2 and sys.argv[1] == 'chiudi':
        chiudi()
    else:
        print(__doc__)
