"""Crea anteprime autonome delle pagine del sito: un solo file HTML per pagina, con stile,
font, script e immagini dentro, da aprire con un doppio clic o da mandare in chat senza
pubblicare nulla.

Uso, dalla cartella principale del repository:
    python3 sorgente/anteprima.py . <cartella di destinazione>

Crea un file per pagina: home, chi siamo, cosa facciamo, entra nel giro,
ordine del giorno e citofono. Per altre
pagine o altri nomi si cambia l'elenco in fondo al file.

Cosa fa con ogni pagina:
- mette il foglio di stile dentro la pagina, con i font di assets/fonts/ incorporati;
- incorpora lo script principale in fondo alla pagina;
- incorpora il logo breve, il segno e la favicon come immagini.

Basta Python 3, senza librerie da installare.
"""
import base64, re, pathlib, sys

SITO = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

css = (SITO / "assets/style.css").read_text()
css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url(data:font/woff2;base64,{b64(SITO / 'assets' / m.group(1))})", css)
js = (SITO / "assets/main.js").read_text()
immagini = {
    "assets/logo-breve.svg": "data:image/svg+xml;base64," + b64(SITO / "assets/logo-breve.svg"),
    "assets/segno.svg": "data:image/svg+xml;base64," + b64(SITO / "assets/segno.svg"),
    "assets/logo-breve-burro.svg": "data:image/svg+xml;base64," + b64(SITO / "assets/logo-breve-burro.svg"),
    "assets/segno-burro.svg": "data:image/svg+xml;base64," + b64(SITO / "assets/segno-burro.svg"),
    "favicon": "data:image/png;base64," + b64(SITO / "favicon-32.png"),
}

def impacchetta(rel, nome):
    h = (SITO / rel).read_text()
    h = re.sub(r'<link rel="preload"[^>]+>\n', "", h)
    h = re.sub(r'<link rel="stylesheet"[^>]+>', lambda m: f"<style>{css}</style>", h)
    h = re.sub(r'<script src="[^"]*main\.js" defer></script>', "", h)
    h = h.replace("</body>", f"<script>{js}</script>\n</body>")
    for chiave in ("assets/logo-breve.svg", "assets/segno.svg", "assets/logo-breve-burro.svg", "assets/segno-burro.svg"):
        h = re.sub(r'src="(?:\.\./|\./|/)?' + re.escape(chiave) + '"', f'src="{immagini[chiave]}"', h)
    h = re.sub(r'href="(?:\.\./|\./|/)?favicon-\d+\.png"', f'href="{immagini["favicon"]}"', h)
    (OUT / nome).write_text(h)
    return OUT / nome

PAGINE = [("index.html", "home"), ("chi-siamo/index.html", "chi-siamo"), ("cosa-facciamo/index.html", "cosa-facciamo"),
          ("entra-nel-giro/index.html", "entra-nel-giro"),
          ("ordine-del-giorno/index.html", "ordine-del-giorno"), ("citofono/index.html", "citofono")]
for rel, nome in [(rel, f"foraloop-{nome}-bozza-7.html") for rel, nome in PAGINE]:
    p = impacchetta(rel, nome)
    print(p, p.stat().st_size)
