"""Genera le pagine di foraloop.it a partire dai testi qui sotto.

Uso: python3 genera.py <cartella-del-sito> <logo-parti.json>
"""
import json, pathlib, sys

SITO = pathlib.Path(sys.argv[1])
PARTI = json.loads(pathlib.Path(sys.argv[2]).read_text())
BASE = "https://foraloop.it"
BOZZA = True            # finché è True le pagine non vengono indicizzate
ROSSO, ARANCIO = "#A75154", "#FF6C2F"
EMAIL = "citofono@foraloop.it"
INSTAGRAM = "https://www.instagram.com/foraloop.mi/"

# ── File del marchio ricavati dal logo ufficiale, senza toccarne la geometria ──
def svg(viewbox, corpo, titolo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">'
            f'<title>{titolo}</title>{corpo}</svg>\n')

(SITO / "assets/logo-breve.svg").write_text(svg(
    "-0.002 -91.502 616.592 106.504",
    f'<path d="{PARTI["anello"]}{PARTI["nome"]}" fill="{ROSSO}"/><path d="{PARTI["spia"]}" fill="{ARANCIO}"/>',
    "Föraloop"))
(SITO / "assets/segno.svg").write_text(svg(
    "-0.002 -91.502 140.493 106.504",
    f'<path d="{PARTI["anello"]}" fill="{ROSSO}"/><path d="{PARTI["spia"]}" fill="{ARANCIO}"/>',
    "Föraloop, la spia"))

MARCHIO = f"""<svg class="marchio" viewBox="-0.002 -91.502 616.592 140.802" width="760" height="174" aria-hidden="true" focusable="false">
<defs><mask id="anello-maschera" maskUnits="userSpaceOnUse" x="-10" y="-102" width="130" height="130"><circle class="marchio-tratto" cx="53.25" cy="-38.25" r="47.975" fill="none" stroke="#fff" stroke-width="14" pathLength="100" transform="rotate(-90 53.25 -38.25)"/></mask></defs>
<path class="marchio-anello" d="{PARTI["anello"]}" fill="{ROSSO}" mask="url(#anello-maschera)"/>
<path class="marchio-nome" d="{PARTI["nome"]}{PARTI["firma"]}" fill="{ROSSO}"/>
<path class="marchio-spia" d="{PARTI["spia"]}" fill="{ARANCIO}"/>
</svg>"""

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Föraloop",
    "alternateName": "Foraloop",
    "url": BASE + "/",
    "logo": BASE + "/assets/logo.svg",
    "email": EMAIL,
    "areaServed": "Milano",
    "sameAs": [INSTAGRAM],
}

# ── Pezzi comuni ──
def testa(title, desc, path, r="./", casa=False, indicizza=True):
    robots = '<meta name="robots" content="noindex">\n' if (BOZZA or not indicizza) else ""
    jsonld = f'<script type="application/ld+json">{json.dumps(ORG, ensure_ascii=False)}</script>\n' if casa else ""
    menu_href = "#" if casa else f"{r}#"
    classe = "testata testata--casa" if casa else "testata testata--fissa"
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{BASE}{path}">
<link rel="icon" type="image/png" sizes="16x16" href="{r}favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="{r}favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="{r}favicon-48.png">
<link rel="preload" href="{r}assets/fonts/geist-mono-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/source-serif-4-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/style.css">
<script src="{r}assets/main.js" defer></script>
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:locale" content="it_IT">
<meta name="theme-color" content="#F4E8C1">
{jsonld}</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
<header class="{classe}">
<div class="contenitore testata-riga">
<a class="testata-logo" href="{r}"><img src="{r}assets/logo-breve.svg" width="616" height="107" alt="Föraloop, pagina principale"></a>
<nav class="menu" id="menu" aria-label="Principale">
<a href="{menu_href}chi-siamo">Chi siamo</a>
<a href="{menu_href}cosa-facciamo">Cosa facciamo</a>
<a href="{menu_href}partecipa">Entra nel giro</a>
</nav>
<a class="bottone bottone-piccolo" href="{menu_href}ordine-del-giorno">Iscriviti</a>
<button class="menu-apri" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
</div>
</header>
<main id="contenuto">
"""

def piede(r="./"):
    return f"""</main>
<footer class="piede">
<div class="contenitore">
<div class="piede-griglia">
<div>
<img class="piede-logo" src="{r}assets/logo-breve.svg" width="616" height="107" alt="Föraloop">
<p style="margin-top:14px">Produzioni oltre la circonvalla.<br>Si dice fö-ra-lup.</p>
</div>
<div>
<p>Scrivici</p>
<ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{INSTAGRAM}">Instagram @foraloop.mi</a></li></ul>
</div>
<div>
<p>Il sito</p>
<ul><li><a href="{r}citofono/">Citofono</a></li><li><a href="{r}privacy/">Privacy</a></li><li><a href="{r}cookie/">Cookie</a></li></ul>
</div>
<img class="piede-segno" src="{r}assets/segno.svg" width="140" height="107" alt="">
</div>
<p class="tramonto" data-tramonto></p>
</div>
</footer>
</body>
</html>
"""

MODULO_CORTO = f"""<form class="iscrizione" data-iscrizione action="mailto:{EMAIL}?subject=Ordine%20del%20giorno" method="post" enctype="text/plain">
<label for="email-apertura">La tua email, per ricevere gli inviti</label>
<div class="iscrizione-riga">
<input id="email-apertura" name="email" type="email" autocomplete="email" placeholder="nome@esempio.it" required>
<button class="bottone" type="submit">Iscriviti</button>
</div>
<p class="nota">Una mail al mese, più l'invito quando c'è una serata. Ti cancelli con un clic. Come usiamo il tuo indirizzo: <a href="privacy/">privacy</a>.</p>
<p class="esito" role="status"></p>
</form>"""

QUARTIERI = ["Barona", "Quarto Oggiaro", "Ortica", "Lambrate", "Giambellino", "Bovisa e Ghisolfa",
             "QT8 e Monte Stella", "Chinatown", "Isola", "NoLo e via Padova", "Niguarda", "Bicocca",
             "Corvetto", "Chiaravalle", "Gratosoglio", "Baggio"]
FASCIA = "".join(f"<li>{q}</li>" for q in QUARTIERI)

# ── Home: chi siamo, cosa facciamo, come si entra nel giro ──
# Le cinque tappe del giro, a 72 gradi l'una dall'altra sull'anello (raggio 140, centro 200,200)
TAPPE = "\n".join(
    f'<circle cx="{x}" cy="{y}" r="19" fill="#F4E8C1" stroke="#2340A8" stroke-width="2"/><text x="{x}" y="{y + 6:.1f}">{n}</text>'
    for n, (x, y) in enumerate([(200.0, 60.0), (333.1, 156.7), (282.3, 313.3), (117.7, 313.3), (66.9, 156.7)], 1))

HOME = testa(
    "Föraloop (foraloop) · Feste e concerti in casa a Milano",
    "Föraloop, anche foraloop, si legge fö-ra-lup: feste e concerti nelle case di Milano, quasi sempre oltre la circonvalla. L'invito arriva con la newsletter.",
    "/", casa=True) + f"""
<section class="apertura" aria-label="Föraloop">
<div class="contenitore">
<h1 class="apertura-marchio"><span class="nascosto">Föraloop, produzioni oltre la circonvalla</span>{MARCHIO}</h1>
<p class="pronuncia">Si dice fö-ra-lup.</p>
<div class="apertura-riga">
<div>
<p class="apertura-titolo">Feste, concerti e piccole produzioni nelle case di Milano.</p>
<p class="apertura-testo">Portiamo musica, parole e immagini dove la città abita: nei salotti e nei cortili, quasi sempre oltre la circonvalla.</p>
</div>
{MODULO_CORTO}
</div>
</div>
</section>

<div class="fascia" data-fascia role="img" aria-label="Quartieri di Milano: {", ".join(QUARTIERI)}">
<div class="fascia-binario" aria-hidden="true"><ul>{FASCIA}</ul><ul>{FASCIA}</ul></div>
</div>

<section class="sezione" id="chi-siamo" aria-labelledby="chi-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="chi-titolo">Chi siamo</h2>
<p class="dichiarazione">Una casa di produzione senza sede. Entriamo nelle case.</p>
</div>
<div>
<p class="attacco">Föraloop mette insieme chi suona, chi recita, chi scrive, chi fotografa e chi ha un posto da aprire, e li fa lavorare con persone che di solito non incontrano. Ogni volta in una casa diversa, davanti a un pubblico che ascolta.</p>
<p>Stiamo con la Milano che torna a casa, accende la luce e invita i vicini. Non con quella in vetrina, delle liste all'ingresso.</p>
<dl class="valori">
<div><dt>Abitare</dt><dd>La cultura si abita, non si consuma. Si sta vicini e si rispettano i vicini.</dd></div>
<div><dt>Aprire</dt><dd>Si entra anche da fuori, e anche da soli. Chi arriva da un altro quartiere o da un altro paese porta qualcosa: non è un ospite di passaggio.</dd></div>
<div><dt>Fare</dt><dd>Diciamo cosa, dove, quando e quanto costa. Poi lo facciamo bene.</dd></div>
</dl>
</div>
</div>
</section>

<section class="sezione" id="cosa-facciamo" aria-labelledby="cosa-titolo">
<div class="contenitore due-colonne">
<div class="giro" aria-hidden="true">
<svg viewBox="0 0 400 400">
<circle cx="200" cy="200" r="140" fill="none" stroke="{ROSSO}" stroke-width="31"/>
<g font-family="Geist Mono, monospace" font-weight="500" font-size="18" text-anchor="middle" fill="#2340A8">
{TAPPE}
</g>
</svg>
<div class="giro-spia"></div>
</div>
<div>
<h2 class="titolo" id="cosa-titolo">Cosa facciamo</h2>
<p class="attacco">Cinque modi di aprire una porta, che si passano le persone: chi viene a una festa può finire in un laboratorio, chi passa da un laboratorio può firmare la prossima produzione.</p>
<ol class="attivita">
<li><h3>Uso abitativo</h3><p>Feste e concerti in casa: musica dal vivo, dischi scelti e gente nuova, ogni volta in un quartiere diverso.</p></li>
<li><h3>Varie ed eventuali</h3><p>Piccoli spettacoli da camera, fatti per un salotto e per chi lo abita.</p></li>
<li><h3>Cambio lato</h3><p>Laboratori per chi comincia: si lavora in coppia con chi ha più esperienza, e si entra anche senza portfolio.</p></li>
<li><h3>Parete d'ascolto</h3><p>Progetti di quartiere: artisti di discipline diverse raccontano lo stesso luogo di Milano, e il lavoro torna a chi ci abita.</p></li>
<li><h3>Archivio delle stanze</h3><p>Appunti, fotografie, registrazioni e crediti di ogni produzione, per ritrovare chi hai visto e proporgli qualcosa.</p></li>
</ol>
</div>
</div>
</section>

<section class="sezione" id="partecipa" aria-labelledby="partecipa-titolo">
<div class="contenitore">
<h2 class="titolo" id="partecipa-titolo">Entra nel giro</h2>
<p class="attacco">Si entra da più porte.</p>
<ul class="porte">
<li><h3>Vieni</h3><p>Gli inviti arrivano con l'Ordine del giorno, la nostra mail. Si può venire anche da soli.</p><a class="bottone bottone-vuoto" href="#ordine-del-giorno">Iscriviti all'Ordine del giorno</a></li>
<li><h3>Proponiti</h3><p>Suoni, reciti, scrivi o fotografi? Ti mettiamo in coppia con qualcuno fuori dal tuo giro, davanti a un pubblico che ascolta.</p><a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Mi%20propongo">Mandaci due righe e un link</a></li>
<li><h3>Apri casa</h3><p>Hai un salotto o un cortile? Al resto pensiamo noi: l'avviso ai vicini, le regole della serata, le pulizie del giorno dopo.</p><a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Apro%20casa">Proponi casa tua</a></li>
</ul>
</div>
</section>

<section class="sezione sezione-blu" id="ordine-del-giorno" aria-labelledby="odg-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="odg-titolo">Ordine del giorno</h2>
<p class="attacco">La nostra mail: gli inviti, le novità e una cosa piccola di Milano.</p>
<p class="nota">Una al mese, più l'invito quando c'è una serata. Ti cancelli con un clic. Come usiamo i tuoi dati: <a href="privacy/">privacy</a>.</p>
</div>
<!-- Quando Brevo è pronto, qui va il suo modulo con gli stessi tre campi e la doppia conferma -->
<form class="modulo" data-iscrizione action="mailto:{EMAIL}?subject=Ordine%20del%20giorno" method="post" enctype="text/plain">
<div class="campo"><label for="odg-nome">Nome</label><input id="odg-nome" name="nome" autocomplete="given-name" required></div>
<div class="campo"><label for="odg-email">Email</label><input id="odg-email" name="email" type="email" autocomplete="email" required></div>
<div class="campo"><label for="odg-come">Come ci hai conosciuto</label>
<select id="odg-come" name="come ci hai conosciuto">
<option value="">Scegli una risposta</option>
<option>Instagram</option>
<option>Da un amico o un'amica</option>
<option>Da una locandina</option>
<option>In un altro modo</option>
</select></div>
<button class="bottone" type="submit">Iscriviti</button>
<p class="nota">Il pulsante apre una mail già scritta a {EMAIL}: inviala e ti aggiungiamo noi.</p>
<p class="esito" role="status"></p>
</form>
</div>
</section>
""" + piede()

# ── Citofono: il link in bio ──
CITOFONO = testa(
    "Citofono · Föraloop",
    "I link di Föraloop: l'Ordine del giorno, chi siamo, cosa facciamo, Instagram e come scriverci.",
    "/citofono/", r="../", indicizza=False) + f"""
<section class="pagina">
<div class="contenitore articolo">
<p class="sali">Sì, sali.</p>
<p class="citofono-serata"><span class="spia-viva" aria-hidden="true"></span><span>Feste, concerti e piccole produzioni nelle case di Milano.</span></p>
<ul class="citofono-lista">
<li><a class="primo" href="../#ordine-del-giorno">Iscriviti all'Ordine del giorno</a></li>
<li><a href="../#chi-siamo">Chi siamo</a></li>
<li><a href="../#cosa-facciamo">Cosa facciamo</a></li>
<li><a href="mailto:{EMAIL}?subject=Mi%20propongo">Vuoi proporti o aprire casa? Scrivici</a></li>
<li><a href="{INSTAGRAM}">Instagram</a></li>
</ul>
</div>
</section>
""" + piede("../")

PRIVACY = testa(
    "Privacy · Föraloop",
    "Come Föraloop tratta i dati di chi visita il sito, scrive una mail o si iscrive all'Ordine del giorno.",
    "/privacy/", r="../", indicizza=False) + f"""
<section class="pagina">
<div class="contenitore articolo">
<h1>Privacy</h1>
<p class="data-agg">Ultimo aggiornamento: [DATA DI PUBBLICAZIONE]</p>
<p>Questa pagina spiega quali dati raccogliamo, perché e per quanto tempo, come chiede il Regolamento europeo 2016/679 (GDPR).</p>
<h2>Chi è il titolare</h2>
<p>Il titolare del trattamento è Alessandro Zosi, fondatore di Föraloop. Per qualsiasi richiesta: <a href="mailto:{EMAIL}">{EMAIL}</a>. Quando l'associazione sarà costituita, il titolare diventerà l'associazione e questa pagina sarà aggiornata.</p>
<h2>Quali dati e perché</h2>
<h3>Chi visita il sito</h3>
<p>Il sito non usa cookie, statistiche o strumenti di tracciamento. Il servizio che lo ospita, GitHub Pages di GitHub, Inc., può registrare l'indirizzo IP dei visitatori per la sicurezza del servizio.</p>
<h3>Chi ci scrive</h3>
<p>Se ci scrivi una mail, usiamo il tuo indirizzo e quello che ci racconti solo per risponderti. La posta è ospitata da OVHcloud, in Europa.</p>
<h3>Chi si iscrive all'Ordine del giorno</h3>
<p>Chiediamo nome, email e come ci hai conosciuto, niente di più. Li usiamo per mandarti la newsletter e gli inviti alle serate. La base è il tuo consenso, che puoi ritirare quando vuoi con il link in fondo a ogni mail. [DA COMPLETARE quando è attivo Brevo: fornitore, sede, conservazione.]</p>
<p>Non chiediamo mai il tuo indirizzo di casa, e non vendiamo né cediamo i tuoi dati a nessuno.</p>
<h2>Per quanto tempo</h2>
<p>Le mail, finché servono a risponderti. I dati della newsletter, finché resti iscritto: quando ti cancelli li togliamo dalla lista. [DA VERIFICARE con il CSV]</p>
<h2>I tuoi diritti</h2>
<p>Puoi chiederci di vedere, correggere o cancellare i tuoi dati, di limitarne l'uso o di riceverli in un formato leggibile, scrivendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Se pensi che li trattiamo in modo scorretto, puoi rivolgerti al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it">garanteprivacy.it</a>).</p>
</div>
</section>
""" + piede("../")

COOKIE = testa(
    "Cookie · Föraloop",
    "Il sito di Föraloop non usa cookie né strumenti di tracciamento: per questo non trovi il banner.",
    "/cookie/", r="../", indicizza=False) + """
<section class="pagina">
<div class="contenitore articolo">
<h1>Cookie</h1>
<p class="data-agg">Ultimo aggiornamento: [DATA DI PUBBLICAZIONE]</p>
<p>Questo sito non usa cookie: né tecnici, né di statistica, né di profilazione. Non ci sono strumenti di tracciamento, pubblicità o contenuti incorporati da altri siti, e i caratteri sono caricati dal sito stesso. Per questo non trovi il banner.</p>
<p>Se un giorno aggiungeremo qualcosa che usa cookie non tecnici, come statistiche o video incorporati, prima te lo chiederemo con un banner e lo scriveremo qui.</p>
<p>Per tutto il resto vale la pagina sulla <a href="../privacy/">privacy</a>.</p>
</div>
</section>
""" + piede("../")

ERRORE = testa(
    "Scala sbagliata · Föraloop",
    "Questa pagina non esiste.",
    "/404.html", r="/", indicizza=False) + """
<section class="pagina">
<div class="contenitore articolo">
<h1>Scala sbagliata</h1>
<p class="attacco">Questa pagina non esiste, o non esiste più.</p>
<p><a class="bottone" href="/">Torna al portone</a></p>
</div>
</section>
""" + piede("/")

for rel, html in [("index.html", HOME), ("citofono/index.html", CITOFONO), ("privacy/index.html", PRIVACY),
                  ("cookie/index.html", COOKIE), ("404.html", ERRORE)]:
    (SITO / rel).write_text(html, encoding="utf-8")

(SITO / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://foraloop.it/sitemap.xml\n")
(SITO / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    '<url><loc>https://foraloop.it/</loc></url>\n</urlset>\n')
print("pagine generate")
