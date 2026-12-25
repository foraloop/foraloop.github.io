"""Genera le pagine di foraloop.it a partire dai testi qui sotto.

Uso: python3 genera.py <cartella-del-sito> <logo-parti.json>
"""
import json, math, pathlib, sys

SITO = pathlib.Path(sys.argv[1])
PARTI = json.loads(pathlib.Path(sys.argv[2]).read_text())
BASE = "https://foraloop.it"
BOZZA = True            # finché è True le pagine non vengono indicizzate
ROSSO, ARANCIO = "#A75154", "#FF6C2F"
BURRO = "#F4E8C1"
EMAIL = "citofono@foraloop.it"
# Indirizzo del modulo «Ordine del giorno · sito» su Brevo (codice HTML semplice): riceve solo EMAIL, con la doppia conferma
BREVO_AZIONE = "https://c218a87f.sibforms.com/serve/MUIFAIf2YIsLT84yVZgPu0O7SIc5DhGHPHWulKUu4QF0MJDB_esYqpFtQech1XlD-99f8gQiLTSCJg-_NGLXKBRHsQZb4OEH9rKCMpo8B4uIhTFuajbGnKqRHEdorGYm6aMfa0XyJP9h1Jm0c4y6CgyWBtXCg7CgL2PV3Hou04LJqikIcZRZ0NYztOSSx6i7eZNM91UFlACVhL8jow=="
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
# Le stesse due versioni in burro, per i fondi blu (il piè di pagina): burro e arancio sul blu, come da regole del logo
(SITO / "assets/logo-breve-burro.svg").write_text(svg(
    "-0.002 -91.502 616.592 106.504",
    f'<path d="{PARTI["anello"]}{PARTI["nome"]}" fill="{BURRO}"/><path d="{PARTI["spia"]}" fill="{ARANCIO}"/>',
    "Föraloop"))
(SITO / "assets/segno-burro.svg").write_text(svg(
    "-0.002 -91.502 140.493 106.504",
    f'<path d="{PARTI["anello"]}" fill="{BURRO}"/><path d="{PARTI["spia"]}" fill="{ARANCIO}"/>',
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
# Le pagine del menu, ciascuna con le sue sezioni per la tendina
VOCI = [
    ("citofono", "Citofono", []),
    ("chi-siamo", "Chi siamo", [("promessa", "La promessa"), ("nome", "Il nome e il segno"), ("oltre", "Oltre la circonvalla"),
                                ("verbi", "Tre verbi"), ("diventa", "Milanesi si diventa"), ("voce", "Come parliamo"),
                                ("tramonto", "L'ora del tramonto"), ("nove-modi", "Nove modi di aprire una porta")]),
    ("cosa-facciamo", "Cosa facciamo", [("uso-abitativo", "Uso abitativo"), ("varie-ed-eventuali", "Varie ed eventuali"),
                                        ("cambio-lato", "Cambio lato"), ("parete-d-ascolto", "Parete d'ascolto"),
                                        ("fuori-porta", "Fuori porta"), ("fermata-prenotata", "Fermata prenotata"),
                                        ("non-residenti", "Non residenti"), ("il-verbale", "Il Verbale"),
                                        ("archivio-delle-stanze", "Archivio delle stanze")]),
    ("entra-nel-giro", "Entra nel giro", [("vieni", "Vieni"), ("proponiti", "Proponiti"), ("apri-casa", "Apri casa")]),
]

def voce_menu(r, slug, nome, sezioni, attiva):
    corrente = ' aria-current="page"' if slug == attiva else ""
    sotto = "".join(f'<li><a href="{r}{slug}/#{ancora}">{titolo}</a></li>' for ancora, titolo in sezioni)
    tendina = f'<ul class="tendina">{sotto}</ul>' if sotto else ""
    return f'<div class="menu-voce"><a class="menu-pagina" href="{r}{slug}/"{corrente}>{nome}</a>{tendina}</div>'

def testa(title, desc, path, r="./", casa=False, indicizza=True, attiva="", interna=False, fogli=False, ordine_qui=False, blu=False):
    robots = '<meta name="robots" content="noindex">\n' if (BOZZA or not indicizza) else ""
    jsonld = f'<script type="application/ld+json">{json.dumps(ORG, ensure_ascii=False)}</script>\n' if casa else ""
    classe = "testata testata--casa" if casa else "testata testata--fissa"
    menu = "\n".join(voce_menu(r, slug, nome, sezioni, attiva) for slug, nome, sezioni in VOCI)
    iscriviti = "#ordine-del-giorno" if ordine_qui else f"{r}ordine-del-giorno/"
    classi = " ".join(nome for nome, si in (("interna", interna), ("con-fogli", fogli), ("pagina-blu", blu)) if si)
    corpo = f' class="{classi}"' if classi else ""
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{BASE}{path}">
<link rel="icon" type="image/svg+xml" href="{r}assets/segno.svg">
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
<body{corpo}>
<a class="salta" href="#contenuto">Vai al contenuto</a>
<header class="{classe}">
<div class="contenitore testata-riga">
<a class="testata-logo" href="{r}"><img src="{r}assets/logo-breve.svg" width="616" height="107" alt="Föraloop, pagina principale"></a>
<nav class="menu" id="menu" aria-label="Principale">
{menu}
</nav>
<a class="bottone bottone-piccolo" href="{iscriviti}">Iscriviti</a>
<button class="menu-apri" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
</div>
</header>
<main id="contenuto">
"""

def piede(r="./"):
    pagine = ("".join(f'<li><a href="{r}{slug}/">{nome}</a></li>' for slug, nome, _ in VOCI if slug != "citofono")
              + f'<li><a href="{r}ordine-del-giorno/">Ordine del giorno</a></li>')
    return f"""</main>
<footer class="piede">
<div class="contenitore">
<div class="piede-griglia">
<div>
<img class="piede-logo" src="{r}assets/logo-breve-burro.svg" width="616" height="107" alt="Föraloop">
<p class="piede-firma">Produzioni oltre la circonvalla.<br>Si dice fö-ra-lup.</p>
</div>
<div>
<p>Scrivici</p>
<ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{INSTAGRAM}">Instagram @foraloop.mi</a></li></ul>
</div>
<div>
<p>Föraloop</p>
<ul>{pagine}</ul>
</div>
<div>
<p>Il sito</p>
<ul><li><a href="{r}privacy/">Privacy</a></li><li><a href="{r}cookie/">Cookie</a></li></ul>
</div>
<img class="piede-segno" src="{r}assets/segno-burro.svg" width="140" height="107" alt="">
</div>
<p class="tramonto" data-tramonto></p>
</div>
</footer>
</body>
</html>
"""

QUARTIERI = ["Barona", "Quarto Oggiaro", "Ortica", "Lambrate", "Giambellino", "Bovisa e Ghisolfa",
             "QT8 e Monte Stella", "Chinatown", "Isola", "NoLo e via Padova", "Niguarda", "Bicocca",
             "Corvetto", "Chiaravalle", "Gratosoglio", "Baggio"]
FASCIA = "".join(f"<li>{q}</li>" for q in QUARTIERI)

# ── Home: il marchio, poi le sezioni divise dalle fasce dei quartieri ──
FASCIA_INVERSA = "".join(f"<li>{q}</li>" for q in reversed(QUARTIERI))

def fascia(inversa=False, etichetta=""):
    """Una fascia dei quartieri. Scorre con la pagina; quella inversa va nel verso opposto."""
    lista = FASCIA_INVERSA if inversa else FASCIA
    classi = "fascia" + (" fascia--inversa" if inversa else "")
    dato = 'data-fascia="inversa"' if inversa else "data-fascia"
    if etichetta:
        return f'<div class="{classi}" {dato} role="img" aria-label="{etichetta}"><div class="fascia-binario" aria-hidden="true"><ul>{lista}</ul><ul>{lista}</ul></div></div>'
    return f'<div class="{classi}" {dato} aria-hidden="true"><div class="fascia-binario"><ul>{lista}</ul><ul>{lista}</ul></div></div>'

def impila(*fogli):
    """Le sezioni diventano fogli che, scorrendo, si sovrappongono. Tra un foglio e l'altro passa una fascia dei quartieri,
    ogni volta nel verso opposto; l'ancora davanti a ogni foglio è il punto in cui la pagina si ferma e dove porta la tendina."""
    pezzi = []
    for i, (ancora, foglio) in enumerate(fogli):
        if i:
            pezzi.append(fascia(inversa=bool((i - 1) % 2)))
        attributo = f' id="{ancora}"' if ancora else ""
        pezzi.append(f'<span class="ancora"{attributo} aria-hidden="true"></span>\n{foglio}')
    return '<div class="fogli">\n' + "\n".join(pezzi) + "\n</div>"

FASCIA_APERTURA = fascia(etichetta="Quartieri di Milano: " + ", ".join(QUARTIERI))

def citofono_lista(r):
    """I quattro pulsanti del citofono, uguali in home e nella pagina dedicata."""
    return f'''<ul class="citofono-lista">
<li><a class="primo" href="{r}ordine-del-giorno/">Iscriviti all'Ordine del giorno</a></li>
<li><a href="{r}cosa-facciamo/">Nove modi di aprire una porta</a></li>
<li><a href="{r}entra-nel-giro/">Entra nel giro</a></li>
<li><a href="{INSTAGRAM}">Instagram</a></li>
</ul>'''

HOME = testa(
    "Föraloop (foraloop) · Feste e concerti in casa a Milano",
    "Föraloop, anche foraloop, si legge fö-ra-lup: feste e concerti nelle case di Milano, quasi sempre oltre la circonvalla. L'invito arriva con la newsletter.",
    "/", casa=True) + f"""
<section class="apertura" aria-label="Föraloop">
<div class="contenitore">
<h1 class="apertura-marchio"><span class="nascosto">Föraloop, produzioni oltre la circonvalla</span>{MARCHIO}</h1>
<p class="pronuncia">Si dice fö-ra-lup <span class="ipa" lang="und-fonipa">/føraˈlup/</span></p>
</div>
</section>

{FASCIA_APERTURA}

<section class="sezione presentazione" aria-label="Föraloop in una frase">
<div class="contenitore apertura-riga">
<p class="apertura-titolo">Feste, concerti e piccole produzioni nelle case di Milano.</p>
<p class="apertura-testo">Portiamo musica, parole e immagini dove la città abita: nei salotti e nei cortili, quasi sempre oltre la circonvalla.</p>
</div>
</section>

{fascia(inversa=True)}

<section class="sezione" id="citofono" aria-labelledby="citofono-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="citofono-titolo">Citofono</h2>
<p class="dichiarazione">Sì, sali.</p>
</div>
{citofono_lista("./")}
</div>
</section>

{fascia()}

<section class="sezione sezione-blu rimando" aria-labelledby="odg-titolo">
<div class="contenitore rimando-riga">
<h2 class="titolo" id="odg-titolo">Ordine del giorno</h2>
<a class="bottone" href="ordine-del-giorno/">Iscriviti</a>
</div>
</section>
""" + piede()

# ── Chi siamo, per esteso: dall'identità comunicativa ──
# Schema non in scala: tre anelli intorno al Duomo e la spia fuori dalla circonvalla, verso le due come nel logo
ANELLI = f"""<svg class="anelli" viewBox="0 0 440 440" aria-hidden="true" focusable="false">
<circle cx="220" cy="220" r="52" fill="none" stroke="#2340A8" stroke-width="2"/>
<circle cx="220" cy="220" r="100" fill="none" stroke="#2340A8" stroke-width="2"/>
<circle cx="220" cy="220" r="150" fill="none" stroke="{ROSSO}" stroke-width="24"/>
<circle cx="220" cy="220" r="4" fill="#2340A8"/>
<circle cx="389" cy="133" r="18" fill="{ARANCIO}"/>
<g font-family="Geist Mono, monospace" font-weight="500" font-size="15" fill="#2340A8" text-anchor="middle">
<text x="220" y="244">Duomo</text>
<text x="220" y="300">Navigli</text>
<text x="220" y="347">Bastioni</text>
<text x="220" y="412">Circonvalla</text>
<text x="389" y="102">Oltre</text>
</g>
</svg>"""

# I giorni che contano nell'anno milanese: l'ora del tramonto la calcola lo script, per la stagione in corso
GIORNI_TRAMONTO = [("10-15", "15 ottobre", "Si possono riaccendere i caloriferi"),
                   ("12-21", "21 dicembre", "Il giorno più corto"),
                   ("04-15", "15 aprile", "Si spengono i caloriferi"),
                   ("06-21", "21 giugno", "Il giorno più lungo")]
RIGHE_TRAMONTO = "".join(f'<div><dt>{data}</dt><dd>{cosa}</dd><dd class="ora"><time data-tramonto-giorno="{mmgg}"></time></dd></div>'
                         for mmgg, data, cosa in GIORNI_TRAMONTO)

CHI_SIAMO = testa(
    "Chi siamo: una casa di produzione senza sede · Föraloop",
    "Föraloop è una casa di produzione culturale senza sede: porta feste, concerti e piccole produzioni nelle case di Milano, quasi sempre oltre la circonvalla.",
    "/chi-siamo/", r="../", attiva="chi-siamo", interna=True, fogli=True) + impila(
("", f"""<section class="testa-pagina foglio">
<div class="contenitore due-colonne">
<div>
<h1 class="testa-titolo">Chi siamo</h1>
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
</section>"""),
("promessa", f"""<section class="sezione foglio" aria-labelledby="promessa-titolo">
<div class="contenitore due-colonne">
<h2 class="titolo" id="promessa-titolo">La promessa</h2>
<div>
<p class="promessa">Ti facciamo entrare dove Milano abita, non dove si mette in mostra: dietro un portone, su per una scala, in una stanza dove ascolti qualcuno di bravo e conosci qualcuno di nuovo.</p>
</div>
</div>
</section>"""),
("nome", f"""<section class="sezione foglio" aria-labelledby="nome-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="nome-titolo">Il nome e il segno</h2>
<img class="segno-grande" src="../assets/segno.svg" width="140" height="107" alt="">
</div>
<div>
<p class="attacco">Föraloop si dice fö-ra-lup <span class="ipa" lang="und-fonipa">/føraˈlup/</span>. Föra in milanese vuol dire «fuori», loop è il giro.</p>
<p>In inglese <i lang="en">out of the loop</i> è chi sta fuori dal giro. Noi stiamo fuori dagli anelli della città e dai giri di persone che si conoscono già, e teniamo la porta aperta. Dove la ö non si può scrivere, il nome diventa foraloop.</p>
<p>Il segno è una spia: un cerchio con la luce fuori, come quella della fermata prenotata sulla 90-91. Il cerchio è il giro, la luce siamo noi che scendiamo.</p>
</div>
</div>
</section>"""),
("oltre", f"""<section class="sezione foglio" aria-labelledby="oltre-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="oltre-titolo">Oltre la circonvalla</h2>
{ANELLI}
</div>
<div>
<p class="attacco">Milano è fatta ad anelli. Ogni anello è stato un confine, e ogni volta la città l'ha scavalcato.</p>
<dl class="cerchie">
<div><dt>La cerchia dei Navigli</dt><dd>L'anello d'acqua più interno, coperto tra il 1929 e il 1930. Oggi è una fila di strade.</dd></div>
<div><dt>I Bastioni</dt><dd>Le mura spagnole, alzate nel Cinquecento e quasi tutte demolite tra Otto e Novecento. Fuori c'erano i Corpi Santi, dove le merci non pagavano il dazio.</dd></div>
<div><dt>La circonvalla</dt><dd>La circonvallazione esterna del Piano Beruto, del 1884. Il filobus 90-91 la percorre tutta, e passa anche di notte.</dd></div>
<div><dt>Oltre</dt><dd>Le tangenziali, le cascine, i campi dell'abbazia di Chiaravalle.</dd></div>
</dl>
<p class="dopo-elenco">Per noi «oltre la circonvalla» vuol dire questo: il punto dove la città ha sempre scavalcato i suoi confini. Le serate stanno quasi sempre lì, e quando una casa sta dentro lo diciamo.</p>
</div>
</div>
</section>"""),
("verbi", f"""<section class="sezione foglio" aria-labelledby="verbi-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="verbi-titolo">Tre verbi</h2>
<p>Abitare, aprire, fare: ecco come si vedono in quello che facciamo.</p>
</div>
<dl class="verbi">
<div><dt>Abitare</dt><dd>Feste in casa e nei cortili. Alle 21:59 il volume scende.</dd></div>
<div><dt>Aprire</dt><dd>Serate a quattro mani, quartieri raccontati da chi ci vive. La porta è aperta anche a chi viene da solo.</dd></div>
<div><dt>Fare</dt><dd>Avvisi chiari, orari rispettati, crediti per tutti. Nessuna produzione parte senza il compenso coperto per chi ci lavora.</dd></div>
</dl>
</div>
</section>"""),
("diventa", f"""<section class="sezione foglio" aria-labelledby="diventa-titolo">
<div class="contenitore due-colonne">
<h2 class="titolo" id="diventa-titolo">Milanesi si diventa</h2>
<div>
<p class="attacco">Milano si è sempre aperta a chi arriva.</p>
<p>Sant'Ambrogio, il patrono, era nato a Treviri. Leonardo arrivò da Firenze e si presentò a Ludovico il Moro con una lettera. Stendhal è sepolto a Montmartre sotto la scritta «Arrigo Beyle Milanese». E a Milano l'osteria popolare, il trani, prende il nome da un vino pugliese.</p>
<p>Da noi chi arriva da fuori è un Non residente: milanesi non si nasce, si diventa abitandoci.</p>
</div>
</div>
</section>"""),
("voce", f"""<section class="sezione foglio" aria-labelledby="voce-titolo">
<div class="contenitore due-colonne">
<h2 class="titolo" id="voce-titolo">Come parliamo</h2>
<div>
<p class="attacco">Se Föraloop fosse una persona, sarebbe la portinaia che mette i dischi: conosce i nomi sul citofono, apre il portone a chi arriva da fuori e il sabato alza il volume fino alle 21:59.</p>
<p>Eleganti e alla mano, ambiziosi senza tirarsela, ironici con chi comanda e teneri con chi abita. Prima le informazioni, poi il resto: il numero esatto al posto dell'aggettivo.</p>
</div>
</div>
</section>"""),
("tramonto", f"""<section class="sezione foglio" aria-labelledby="tramonto-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="tramonto-titolo">L'ora del tramonto</h2>
<p class="tramonto-oggi" data-tramonto-oggi></p>
</div>
<div>
<p class="attacco">In fondo a ogni nostro foglio c'è l'ora del tramonto di quella sera. In fondo a ogni pagina di questo sito c'è quella di oggi.</p>
<p>È la nostra firma, e dice che seguiamo la luce della città. A Milano i caloriferi si possono accendere dal 15 ottobre al 15 aprile: in quei mesi si sta in casa, e la casa è il nostro palco. Quando si spengono il sole va giù dopo le 20, e si esce nei cortili e sui terrazzi.</p>
<p>In Duomo c'è una meridiana del 1786: a mezzogiorno un raggio di sole entra da un foro nella volta e segna l'ora su una linea d'ottone. Noi guardiamo l'altro capo della giornata.</p>
<dl class="tramonti">{RIGHE_TRAMONTO}</dl>
<p class="nota">Ore calcolate per Milano (45,46 N, 9,19 E) con le formule solari della NOAA: dalle effemeridi ufficiali possono scostarsi di un minuto.</p>
</div>
</div>
</section>"""),
("nove-modi", f"""<section class="chiusura foglio foglio--breve" aria-label="Cosa facciamo">
<div class="contenitore">
<p>Nove modi di aprire una porta.</p>
<a class="bottone" href="../cosa-facciamo/">Cosa facciamo</a>
</div>
</section>""")) + "\n" + piede("../")

# ── Cosa facciamo: l'anello resta fermo, la spia gira e si ferma sulla tappa che stai leggendo ──
def sul_giro(raggio, k, n, centro=220):
    angolo = math.radians(360 / n * k)
    return round(centro + raggio * math.sin(angolo), 1), round(centro - raggio * math.cos(angolo), 1)

# Nove, come i municipi di Milano
ATTIVITA = [
    ("uso-abitativo", "Uso abitativo", "Feste e concerti in casa, ogni volta in un quartiere diverso.", [
        ("Com'è", "Musica dal vivo e dischi scelti, una scaletta che arriva da ovunque e gente nuova. Alle 21:59 il volume scende: i vicini sono vicini."),
        ("Chi ci lavora", "Chi suona, chi canta, chi cura il suono e chi apre la porta. Ognuno ha il suo nome nei crediti."),
        ("Per chi", "Per chiunque chieda l'invito. Si viene anche da soli.")]),
    ("varie-ed-eventuali", "Varie ed eventuali", "Piccoli spettacoli da camera, scritti a più mani per un salotto o una sala condominiale.", [
        ("Com'è", "Teatro, parole e musica a pochi passi dal pubblico. Il programma di sala è un foglio da portare a casa."),
        ("Chi ci lavora", "Persone di mestieri diversi che non avevano mai scritto insieme.")]),
    ("cambio-lato", "Cambio lato", "Laboratori per chi comincia, guidati da chi lo fa da anni.", [
        ("Com'è", "Si lavora a coppie, e alla fine resta qualcosa fatto insieme. Ci sono anche ascolti, letture e il barlafus, il mercatino di scambio."),
        ("Per chi", "Per chi comincia: si entra anche senza portfolio.")]),
    ("parete-d-ascolto", "Parete d'ascolto", "Progetti di quartiere: artisti di discipline diverse raccontano lo stesso luogo di Milano.", [
        ("Com'è", "Immagini, suoni e parole nati da una via, un cortile, una piazza. Il lavoro torna nel quartiere, con un incontro curato insieme a chi ci abita."),
        ("Come lo raccontiamo", "Con chi ci abita, mai al suo posto. I nomi giusti, niente cartoline del degrado.")]),
    ("fuori-porta", "Fuori porta", "Quando si spengono i caloriferi usciamo: cortili, terrazzi e cascine.", [
        ("Com'è", "Una serata al mese all'aperto, con sedie spaiate e lucine. Si comincia quando va giù il sole."),
        ("Per chi", "Per chi abita intorno e per chi arriva da un altro quartiere.")]),
    ("fermata-prenotata", "Fermata prenotata", "Un quartiere, o una cosa piccola di Milano, raccontati da chi ci abita.", [
        ("Com'è", "Una via, un suono, un posto aperto. Il racconto esce sul sito e su Instagram, poi si va a vedere insieme, a piedi."),
        ("Chi racconta", "Sempre una persona del quartiere, con il suo nome.")]),
    ("non-residenti", "Non residenti", "Serate a quattro mani: chi è arrivato da fuori lavora con chi a Milano c'era già.", [
        ("Com'è", "Due persone, due posti di partenza, una stanza. Ognuna porta una musica, un testo o un piatto, e la serata si costruisce lì."),
        ("Perché", "Milanesi si diventa abitandoci: chi arriva porta sempre qualcosa.")]),
    ("il-verbale", "Il Verbale", "Il foglio stampato che mette agli atti quello che è successo.", [
        ("Com'è", "Carta burro, inchiostro blu, una piega. Dentro ci sono le stanze aperte, chi c'era e l'ora del tramonto."),
        ("Chi ci lavora", "Chi scrive, chi fotografa e chi impagina, a partire dagli appunti di ogni serata.")]),
    ("archivio-delle-stanze", "Archivio delle stanze", "La memoria di ogni produzione.", [
        ("Cosa c'è", "Appunti, fotografie, registrazioni autorizzate e crediti."),
        ("A cosa serve", "A ritrovare chi hai visto, ascoltarne il lavoro e proporgli qualcosa. Ogni serata lascia al suo quartiere una pagina d'archivio.")]),
]

# I numeri stanno fuori dall'anello, sulla strada della spia: si accendono quando la spia ci passa sotto
NUMERI_SVG = "".join(f'<text x="{x}" y="{y}" dominant-baseline="central">{k + 1}</text>'
                     for k, (x, y) in enumerate(sul_giro(186, k, len(ATTIVITA)) for k in range(len(ATTIVITA))))
PERCORSO = f"""<svg viewBox="0 0 440 440" focusable="false">
<circle cx="220" cy="220" r="140" fill="none" stroke="{ROSSO}" stroke-width="31"/>
<g class="percorso-spia"><circle cx="220" cy="34" r="17" fill="{ARANCIO}"/></g>
<g class="percorso-numeri" font-family="Geist Mono, monospace" font-weight="500" font-size="22" fill="#2340A8" text-anchor="middle">{NUMERI_SVG}</g>
</svg>"""

def tappa(n, slug, titolo, attacco, dettagli):
    righe = "".join(f"<div><dt>{dt}</dt><dd>{dd}</dd></div>" for dt, dd in dettagli)
    return (f'<li class="tappa" id="{slug}"><p class="tappa-numero" aria-hidden="true">{n}</p>'
            f'<h2>{titolo}</h2><p class="tappa-attacco">{attacco}</p><dl class="tappa-dettagli">{righe}</dl></li>')

TAPPE_HTML = "\n".join(tappa(n, *voce) for n, voce in enumerate(ATTIVITA, 1))

COSA_FACCIAMO = testa(
    "Cosa facciamo: feste, spettacoli e laboratori · Föraloop",
    "Feste e concerti in casa, spettacoli da camera, laboratori, serate all'aperto, racconti di quartiere: i nove modi in cui Föraloop apre una porta a Milano.",
    "/cosa-facciamo/", r="../", attiva="cosa-facciamo", interna=True) + f"""
<section class="testa-pagina">
<div class="contenitore">
<h1 class="testa-titolo">Cosa facciamo</h1>
<p class="testa-attacco">Nove modi di aprire una porta, quanti sono i municipi di Milano. Si passano le persone: chi viene a una festa può finire in un laboratorio, chi passa da un laboratorio può firmare la prossima produzione.</p>
</div>
</section>

{fascia()}

<section class="percorso" data-percorso aria-label="Le nove attività">
<div class="contenitore percorso-griglia">
<div class="percorso-giro" aria-hidden="true">
{PERCORSO}
<p class="percorso-nome">{ATTIVITA[0][1]}</p>
</div>
<ol class="percorso-tappe">
{TAPPE_HTML}
</ol>
</div>
</section>

{fascia(inversa=True)}

<nav class="prossima" aria-label="Pagina successiva">
<a class="contenitore prossima-link" href="../entra-nel-giro/"><span class="prossima-etichetta">Prossima fermata</span><span class="prossima-nome">Entra nel giro</span></a>
</nav>
""" + piede("../")

# ── Entra nel giro: il titolo dentro il giro, con la spia che gira da sola; poi tre porte ──
GIRO_TITOLO = f"""<svg class="giro-anello" viewBox="0 0 440 440" aria-hidden="true" focusable="false">
<circle cx="220" cy="220" r="170" fill="none" stroke="{ROSSO}" stroke-width="24"/>
<g class="giro-pallina"><circle cx="220" cy="16" r="14" fill="{ARANCIO}"/></g>
</svg>"""

ENTRA = testa(
    "Entra nel giro: vieni, proponiti o apri casa · Föraloop",
    "Come entrare nel giro di Föraloop: vieni a una serata con l'invito, proponiti se suoni, reciti, scrivi o fotografi, oppure apri la tua casa a Milano.",
    "/entra-nel-giro/", r="../", attiva="entra-nel-giro", interna=True, fogli=True) + impila(
("", f"""<section class="testa-pagina foglio testa-giro">
<div class="contenitore">
<div class="giro-titolo">{GIRO_TITOLO}<h1 class="testa-titolo">Entra nel giro</h1></div>
<p class="testa-attacco">Si entra da più porte, e si aprono tutte con una mail.</p>
</div>
</section>"""),
("vieni", f"""<section class="sezione porta foglio" aria-labelledby="vieni-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="vieni-titolo">Vieni</h2>
<p class="attacco">Le serate sono su invito, e l'invito lo può chiedere chiunque. Si viene anche da soli.</p>
</div>
<div>
<ol class="linea">
<li><span class="passo">Prima fermata</span><h3>Ti iscrivi all'Ordine del giorno</h3><p>La nostra mail: una al mese, più l'invito quando c'è una serata.</p></li>
<li><span class="passo">Seconda fermata</span><h3>Chiedi l'invito</h3><p>Quando apriamo una serata, nella mail trovi come chiederlo. Rispondiamo a tutti.</p></li>
<li><span class="passo">Fermata prenotata</span><h3>Suoni al citofono</h3><p>Qualche giorno prima arriva l'indirizzo, in privato. Sì, sali.</p></li>
</ol>
<p>In pubblico diciamo il quartiere, mai la via.</p>
<a class="bottone" href="../ordine-del-giorno/">Iscriviti all'Ordine del giorno</a>
</div>
</div>
</section>"""),
("proponiti", f"""<section class="sezione porta foglio" aria-labelledby="proponiti-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="proponiti-titolo">Proponiti</h2>
<p class="attacco">Suoni, reciti, scrivi, fotografi? Cerchiamo persone che vogliono lavorare fuori dal proprio giro.</p>
</div>
<div>
<p>A chi si propone facciamo una domanda: con chi vorresti lavorare, se per una volta potessi pescare fuori dal tuo ambiente? Poi ti mettiamo in coppia, troviamo la stanza giusta e una prima data, davanti a un pubblico che ascolta.</p>
<ul class="elenco">
<li>Il tuo nome va nei crediti, sul foglio della serata e nei post.</li>
<li>Nessuna produzione parte senza il compenso coperto per chi ci lavora.</li>
<li>Quello che fai resta nell'Archivio delle stanze, con i tuoi link.</li>
</ul>
<a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Mi%20propongo">Mandaci due righe e un link</a>
</div>
</div>
</section>"""),
("apri-casa", f"""<section class="sezione porta foglio" aria-labelledby="casa-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="casa-titolo">Apri casa</h2>
<p class="attacco">Hai un salotto grande, una sala condominiale o un cortile? Da noi la casa non è uno sfondo: è il punto.</p>
</div>
<div>
<p>Tu apri la porta, al resto pensiamo noi.</p>
<ul class="elenco">
<li>Avvisiamo i vicini prima della serata.</li>
<li>Le regole sono chiare: alle 21:59 il volume scende.</li>
<li>Il giorno dopo pensiamo noi alle pulizie.</li>
<li>L'indirizzo non lo pubblichiamo mai: arriva solo a chi ha l'invito.</li>
<li>Il tuo nome va nei crediti, come quello di chi suona.</li>
</ul>
<a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Apro%20casa">Proponi casa tua</a>
</div>
</div>
</section>""")) + "\n" + piede("../")

# ── Ordine del giorno: la pagina blu dove confluiscono tutte le iscrizioni ──
ORDINE_PAGINA = testa(
    "Ordine del giorno · Newsletter di eventi a Milano · Föraloop",
    "Una mail al mese con la prossima serata, una fermata e un disco milanese. Chi è iscritto riceve l'invito alle feste di Föraloop. Si esce in un clic.",
    "/ordine-del-giorno/", r="../", interna=True, ordine_qui=True, blu=True) + f"""
<section class="sezione sezione-blu pagina-ordine" id="ordine-del-giorno" aria-labelledby="odg-titolo">
<div class="contenitore">
<h1 class="testa-titolo" id="odg-titolo">Ordine del giorno</h1>
<div class="due-colonne">
<div>
<p class="testa-attacco">La newsletter da cui arriva l'invito alle serate.</p>
<p>Una mail al mese con la prossima serata, una fermata e un disco milanese, più l'invito quando c'è una serata. Ti cancelli con un clic.</p>
<p class="nota">Come trattiamo i dati: <a href="../privacy/">privacy</a>.</p>
</div>
<form class="modulo" data-modulo action="{BREVO_AZIONE}" method="post">
<div class="campo"><label for="odg-email">Email</label><input id="odg-email" name="EMAIL" type="email" inputmode="email" autocomplete="email" autocapitalize="none" autocorrect="off" spellcheck="false" aria-describedby="odg-errore-email" required><p class="errore" id="odg-errore-email" role="alert"></p></div>
<div><label class="consenso"><input id="odg-consenso" type="checkbox" aria-describedby="odg-errore-consenso" required><span>Voglio ricevere l'Ordine del giorno e gli inviti di Föraloop. Mi cancello quando voglio.</span></label><p class="errore" id="odg-errore-consenso" role="alert"></p></div>
<input type="hidden" name="email_address_check" value="">
<input type="hidden" name="locale" value="it">
<input type="hidden" name="html_type" value="simple">
<button class="bottone" type="submit">Iscriviti</button>
<p class="nota">Ti mandiamo una mail per confermare: senza conferma non ti iscriviamo. Le mail partono da Brevo, che tratta i dati per nostro conto.</p>
</form>
</div>
</div>
</section>

<section class="sezione sezione-blu domanda" aria-label="Contatti">
<div class="contenitore">
<div class="domanda-riga">
<p>Hai una domanda? Rispondiamo a tutti.</p>
<a class="bottone" href="mailto:{EMAIL}">Scrivici</a>
</div>
</div>
</section>
""" + piede("../")

# ── Le due pagine dove Brevo rimanda: dopo l'invio del modulo e dopo il clic nella mail di conferma ──
MANCA_UN_CLIC = testa(
    "Manca un clic · Ordine del giorno · Föraloop",
    "Ti abbiamo scritto: apri la mail e conferma l'iscrizione all'Ordine del giorno.",
    "/ordine-del-giorno/manca-un-clic/", r="../../", indicizza=False, interna=True, blu=True) + f"""
<section class="sezione sezione-blu pagina-ordine arrivo" aria-labelledby="clic-titolo">
<div class="contenitore arrivo-testo">
<h1 class="testa-titolo" id="clic-titolo">Manca un clic</h1>
<p class="testa-attacco">Ti abbiamo scritto da {EMAIL}.</p>
<p>Apri la mail e premi «Sì, mi iscrivo»: senza quel clic non ti iscriviamo. Se non la trovi entro qualche minuto, guarda nello spam o tra le promozioni.</p>
<p><a class="bottone" href="../../">Torna al portone</a></p>
</div>
</section>
""" + piede("../../")

SEI_DENTRO = testa(
    "Sei dentro · Ordine del giorno · Föraloop",
    "Iscrizione all'Ordine del giorno confermata: l'invito alle serate arriva da lì.",
    "/ordine-del-giorno/sei-dentro/", r="../../", indicizza=False, interna=True, blu=True) + f"""
<section class="sezione sezione-blu pagina-ordine arrivo" aria-labelledby="dentro-titolo">
<div class="contenitore arrivo-testo">
<h1 class="testa-titolo" id="dentro-titolo">Sei dentro</h1>
<p class="testa-attacco">Iscrizione confermata: sei nell'Ordine del giorno.</p>
<p>Tra poco ti arriva la mail di benvenuto con quello che c'è da sapere. L'invito alle serate arriva da lì.</p>
<p>Intanto puoi leggere <a href="../../chi-siamo/">chi siamo</a> e <a href="../../cosa-facciamo/">cosa facciamo</a>, o seguirci su <a href="{INSTAGRAM}">Instagram</a>.</p>
</div>
</section>
""" + piede("../../")

# ── Citofono: il link in bio ──
CITOFONO = testa(
    "Citofono · Föraloop",
    "Suona a Föraloop: l'Ordine del giorno, nove modi di aprire una porta, come entrare nel giro e Instagram.",
    "/citofono/", r="../", indicizza=False, attiva="citofono") + f"""
<section class="pagina">
<div class="contenitore articolo">
<h1 class="sali">Sì, sali.</h1>
<p class="citofono-serata"><span class="spia-viva" aria-hidden="true"></span><span>Feste, concerti e piccole produzioni nelle case di Milano.</span></p>
{citofono_lista("../")}
</div>
</section>
""" + piede("../")

PRIVACY = testa(
    "Privacy · Föraloop",
    "Come Föraloop tratta i dati di chi visita il sito, scrive una mail o si iscrive all'Ordine del giorno con Brevo.",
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
<p>Chiediamo solo l'indirizzo email. Lo usiamo per mandarti l'Ordine del giorno e gli inviti alle serate. La base è il tuo consenso: dopo l'iscrizione ti mandiamo una mail per confermarlo, e puoi ritirarlo quando vuoi con il link in fondo a ogni mail.</p>
<p>Per l'iscrizione e l'invio delle mail usiamo Brevo (Sendinblue SAS, con sede a Parigi), che tratta i dati per nostro conto come responsabile del trattamento. Oltre all'indirizzo, Brevo registra quando hai inviato il modulo e quando hai confermato l'iscrizione.</p>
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

for rel, html in [("index.html", HOME), ("chi-siamo/index.html", CHI_SIAMO), ("cosa-facciamo/index.html", COSA_FACCIAMO),
                  ("entra-nel-giro/index.html", ENTRA), ("ordine-del-giorno/index.html", ORDINE_PAGINA), ("ordine-del-giorno/manca-un-clic/index.html", MANCA_UN_CLIC),
                  ("ordine-del-giorno/sei-dentro/index.html", SEI_DENTRO), ("citofono/index.html", CITOFONO), ("privacy/index.html", PRIVACY),
                  ("cookie/index.html", COOKIE), ("404.html", ERRORE)]:
    (SITO / rel).parent.mkdir(parents=True, exist_ok=True)
    (SITO / rel).write_text(html, encoding="utf-8")

(SITO / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://foraloop.it/sitemap.xml\n")
(SITO / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in ["/", "/chi-siamo/", "/cosa-facciamo/", "/entra-nel-giro/", "/ordine-del-giorno/"])
    + '</urlset>\n')
print("pagine generate")
