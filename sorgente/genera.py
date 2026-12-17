"""Genera le pagine di foraloop.it a partire dai testi qui sotto.

Uso: python3 genera.py <cartella-del-sito> <logo-parti.json>
"""
import json, pathlib, sys

SITO = pathlib.Path(sys.argv[1])
PARTI = json.loads(pathlib.Path(sys.argv[2]).read_text())
BASE = "https://foraloop.it"
BOZZA = True            # finché è True le pagine non vengono indicizzate
ROSSO, ARANCIO = "#A75154", "#FF6C2F"
SERATA = {"inizio": "2027-01-30T19:30:00+01:00", "giorno": "2027-01-30"}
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
<a href="{menu_href}serata">La serata</a>
<a href="{menu_href}come-si-entra">Come si entra</a>
<a href="{menu_href}chi-siamo">Chi siamo</a>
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
<label for="email-apertura">La tua email, per l'Ordine del giorno</label>
<div class="iscrizione-riga">
<input id="email-apertura" name="email" type="email" autocomplete="email" placeholder="nome@esempio.it" required>
<button class="bottone" type="submit">Iscriviti</button>
</div>
<p class="nota">Una mail al mese, più una nella settimana di ogni serata. Ti cancelli con un clic. Come usiamo il tuo indirizzo: <a href="privacy/">privacy</a>.</p>
<p class="esito" role="status"></p>
</form>"""

QUARTIERI = ["Barona", "Quarto Oggiaro", "Ortica", "Lambrate", "Giambellino", "Bovisa e Ghisolfa",
             "QT8 e Monte Stella", "Chinatown", "Isola", "NoLo e via Padova", "Niguarda", "Bicocca",
             "Corvetto", "Chiaravalle", "Gratosoglio", "Baggio"]
FASCIA = "".join(f"<li>{q}</li>" for q in QUARTIERI)

# ── Home ──
HOME = testa(
    "Föraloop (foraloop) · Feste e concerti in casa a Milano",
    "Föraloop, anche foraloop, si legge fö-ra-lup: feste e concerti nelle case di Milano, quasi sempre oltre la circonvalla. L'invito arriva con la newsletter.",
    "/", casa=True) + f"""
<section class="apertura" aria-label="Föraloop">
<div class="contenitore">
<div>
<h1 class="apertura-marchio"><span class="nascosto">Föraloop, produzioni oltre la circonvalla</span>{MARCHIO}</h1>
<p class="pronuncia">Si dice fö-ra-lup.</p>
<p class="apertura-titolo">Feste e concerti nelle case di Milano.</p>
<p class="apertura-testo">Un dj set, un ritornello dal vivo alle 21:59 e gente che non conoscevi, quasi sempre oltre la circonvalla. Si entra anche da soli: l'invito arriva con l'Ordine del giorno, la nostra newsletter.</p>
{MODULO_CORTO}
</div>
<aside class="prossima" data-serata="{SERATA["inizio"]}" data-giorno="{SERATA["giorno"]}" aria-labelledby="prossima-titolo">
<h2 id="prossima-titolo"><span class="spia-viva" aria-hidden="true"></span>La prossima serata</h2>
<div class="giorni" aria-hidden="true"><b data-giorni>30</b><span data-giorni-etichetta>gennaio</span></div>
<h3>Uso abitativo n. 1</h3>
<p class="prossima-quando">Sabato 30 gennaio, dalle 19:30</p>
<p>In una casa oltre la circonvalla. Il citofono arriva in privato a chi ha l'invito.</p>
<p class="prossima-conto" data-conto></p>
<a class="bottone" href="#ordine-del-giorno">Iscriviti per chiedere l'invito</a>
<a class="prossima-link" href="#serata">Com'è una serata</a>
</aside>
</div>
</section>

<section class="sezione" id="cose" aria-labelledby="cose-titolo">
<div class="contenitore">
<h2 class="titolo" id="cose-titolo">Cos'è Föraloop</h2>
<p class="attacco">Feste in casa con la musica scelta bene. Il quartiere lo sai da subito, il citofono arriva in privato.</p>
<ul class="tre">
<li><h3>Una casa vera</h3><p>Un salotto, un cortile, la scala B. Qui il posto non è una sorpresa: è il punto, e chi apre la porta ha il suo nome nei crediti.</p></li>
<li><h3>Musica scelta</h3><p>Un dj set e, alle 21:59, un ritornello suonato dal vivo. Poi il volume scende: i vicini sono vicini.</p></li>
<li><h3>Gente nuova</h3><p>Si entra anche da soli. Chi arriva da fuori sta in primo piano, non in fondo a una lista.</p></li>
</ul>
</div>
</section>

<section class="sezione" id="serata" aria-labelledby="serata-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="serata-titolo">Com'è una serata</h2>
<p class="attacco">Uso abitativo è la nostra festa in casa. Circa sei all'anno, ogni volta in una casa diversa.</p>
</div>
<div>
<ol class="programma" aria-label="Uso abitativo n. 1, sabato 30 gennaio">
<li><time datetime="19:30">19:30</time><p>Si apre la porta. Fuori è buio da due ore: il sole tramonta alle 17:26.</p></li>
<li><span class="quando">Poi</span><p>Il dj set, e da mangiare la michetta.</p></li>
<li><time datetime="21:59">21:59</time><p>Il ritornello dal vivo. Poi il volume scende.</p></li>
<li><span class="quando">Tutta la sera</span><p>Conoscere qualcuno di nuovo.</p></li>
</ol>
<div class="pratico">
<p><strong>Quanto costa.</strong> Lo scriviamo nell'avviso di sabato 9 gennaio, insieme ai posti.</p>
<p><strong>L'indirizzo.</strong> Arriva in privato giovedì 28 gennaio, a chi ha l'invito.</p>
</div>
</div>
</div>
</section>

<section class="sezione" id="come-si-entra" aria-labelledby="entra-titolo">
<div class="contenitore">
<h2 class="titolo" id="entra-titolo">Come si entra</h2>
<ol class="linea">
<li><span class="passo">Prima fermata</span><h3>Ti iscrivi all'Ordine del giorno</h3><p>Una mail al mese con la prossima serata, una fermata e un disco milanese.</p></li>
<li><span class="passo">Seconda fermata</span><h3>Chiedi l'invito</h3><p>Quando apriamo una serata, nella mail trovi il pulsante. Rispondiamo a tutti.</p></li>
<li><span class="passo">Fermata prenotata</span><h3>Suoni al citofono</h3><p>Qualche giorno prima ti mandiamo l'indirizzo in privato. Sì, sali.</p></li>
</ol>
<a class="bottone" href="#ordine-del-giorno">Iscriviti all'Ordine del giorno</a>
</div>
</section>

<div class="fascia" data-fascia role="img" aria-label="Le fermate, i quartieri che raccontiamo: {", ".join(QUARTIERI)}">
<div class="fascia-binario" aria-hidden="true"><ul>{FASCIA}</ul><ul>{FASCIA}</ul></div>
</div>

<section class="sezione" id="chi-siamo" aria-labelledby="chi-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="chi-titolo">Chi siamo</h2>
<p class="dichiarazione">Una casa di produzione senza sede. Entriamo nelle case.</p>
</div>
<div>
<p class="attacco">Föraloop porta feste, concerti e piccole produzioni nelle case e nei cortili di Milano, quasi sempre oltre la circonvalla. Mettiamo insieme chi suona, chi scrive, chi fotografa e chi ha un posto da aprire, e li facciamo lavorare con persone che di solito non incontrano.</p>
<p>Stiamo con la Milano che torna a casa, accende la luce e invita i vicini. Non con quella in vetrina, delle liste all'ingresso.</p>
<dl class="valori">
<div><dt>Abitare</dt><dd>La cultura si abita, non si consuma. Si sta vicini e si rispettano i vicini.</dd></div>
<div><dt>Aprire</dt><dd>Si entra da fuori. Chi arriva da un altro quartiere o da un altro paese porta qualcosa: non è un ospite di passaggio.</dd></div>
<div><dt>Fare</dt><dd>Diciamo cosa, dove, quando e quanto costa. Poi lo facciamo bene.</dd></div>
</dl>
</div>
</div>
</section>

<section class="sezione" id="giro" aria-labelledby="giro-titolo">
<div class="contenitore due-colonne">
<div class="giro" aria-hidden="true">
<svg viewBox="0 0 400 400">
<circle cx="200" cy="200" r="140" fill="none" stroke="{ROSSO}" stroke-width="31"/>
<g font-family="Geist Mono, monospace" font-weight="500" font-size="18" text-anchor="middle" fill="#2340A8">
<circle cx="200" cy="60" r="19" fill="#F4E8C1" stroke="#2340A8" stroke-width="2"/><text x="200" y="66">1</text>
<circle cx="340" cy="200" r="19" fill="#F4E8C1" stroke="#2340A8" stroke-width="2"/><text x="340" y="206">2</text>
<circle cx="200" cy="340" r="19" fill="#F4E8C1" stroke="#2340A8" stroke-width="2"/><text x="200" y="346">3</text>
<circle cx="60" cy="200" r="19" fill="#F4E8C1" stroke="#2340A8" stroke-width="2"/><text x="60" y="206">4</text>
</g>
</svg>
<div class="giro-spia"></div>
</div>
<div>
<h2 class="titolo" id="giro-titolo">Cosa vogliamo fare</h2>
<p class="attacco">Quattro attività che si passano le persone. Chi viene a una festa può finire in un laboratorio, chi suona in un laboratorio può firmare la prossima produzione, e tutto resta nell'archivio.</p>
<ol class="attivita">
<li><h3>Uso abitativo</h3><p class="stato stato-adesso">Adesso: la prima è il 30 gennaio</p><p>Le feste in casa: un dj set, un ritornello dal vivo alle 21:59 e i crediti per tutti, anche per chi apre la porta.</p></li>
<li><h3>Cambio lato</h3><p class="stato">In preparazione</p><p>Un laboratorio per chi comincia. Un dj e una voce lavorano a coppie con chi non ha ancora un portfolio: alla fine, due minuti di musica fatti insieme.</p></li>
<li><h3>Parete d'ascolto</h3><p class="stato">In preparazione</p><p>Una fotografa e un musicista raccontano lo stesso posto di Milano. Tre immagini e una traccia originale tornano nel quartiere, con chi ci abita.</p></li>
<li><h3>Archivio delle stanze</h3><p class="stato">In preparazione</p><p>Appunti, foto, registrazioni autorizzate e crediti di ogni serata, per ritrovare chi hai sentito e proporgli qualcosa.</p></li>
</ol>
<p class="poi">Poi verrà Varie ed eventuali, una pièce da camera. Partirà quando ci saranno soci e fondi per pagare tutti: da noi nessuna produzione parte senza il compenso coperto.</p>
</div>
</div>
</section>

<section class="sezione" id="regole" aria-labelledby="regole-titolo">
<div class="contenitore">
<div class="avviso">
<div class="avviso-testa"><h2 id="regole-titolo">Regole di casa</h2><p>Avviso ai condòmini</p></div>
<ol class="articoli">
<li><b>Art. 1</b><p>Si entra anche da soli.</p></li>
<li><b>Art. 2</b><p>L'invito si chiede, non si compra, e lo può chiedere chiunque.</p></li>
<li><b>Art. 3</b><p>L'indirizzo arriva in privato a chi ha l'invito. In pubblico diciamo il quartiere, mai la via.</p></li>
<li><b>Art. 4</b><p>Alle 21:59 il volume scende.</p></li>
<li><b>Art. 5</b><p>Chi non vuole essere ripreso prende il bollino blu alla porta. Se compari in una foto che non ti piace, la togliamo entro un giorno.</p></li>
<li><b>Art. 6</b><p>Ogni serata ha i suoi crediti: chi suona, chi fotografa, chi apre casa.</p></li>
<li><b>Art. 7</b><p>Nessuna produzione parte senza il compenso coperto per chi ci lavora.</p></li>
</ol>
<p class="avviso-firma">I vicini li avvisiamo noi, prima. È gradita la presenza dei residenti.<br>La portineria di Föraloop</p>
</div>
</div>
</section>

<section class="sezione" id="partecipa" aria-labelledby="partecipa-titolo">
<div class="contenitore">
<h2 class="titolo" id="partecipa-titolo">Entra nel giro</h2>
<p class="attacco">Per ora basta una mail. A febbraio arriva il modulo.</p>
<ul class="porte">
<li><h3>Suona da noi</h3><p>Una data, un pubblico che ascolta e il tuo nome nei crediti. Ti mettiamo in coppia con qualcuno fuori dal tuo giro: con chi vorresti lavorare?</p><a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Suono%20da%20voi">Mandaci due righe e un link</a></li>
<li><h3>Apri casa</h3><p>Hai un salotto grande o un cortile? Al resto pensiamo noi: l'avviso ai vicini, le regole della serata, le pulizie del giorno dopo.</p><a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Apro%20casa">Proponi casa tua</a></li>
<li><h3>Diventa socio</h3><p>Cerchiamo i primi soci. Chi entra adesso decide con noi le prossime produzioni, e alla porta ha La chiave, la tessera di Föraloop.</p><a class="bottone bottone-vuoto" href="mailto:{EMAIL}?subject=Diventare%20socio">Chiedi come si diventa soci</a></li>
</ul>
</div>
</section>

<section class="sezione" id="fermate" aria-labelledby="fermate-titolo">
<div class="contenitore">
<h2 class="titolo" id="fermate-titolo">Le fermate</h2>
<p class="attacco">Le cose piccole di Milano, raccontate da chi ci abita. Una fermata ogni due settimane, da gennaio.</p>
<ul class="fermate">
<li><p class="quando">Gennaio</p><h3>La spia della 90-91</h3><p>Il filobus che fa il giro della città tutte le notti, e perché il nostro segno è una spia.</p></li>
<li><p class="quando">Gennaio</p><h3>Il citofono che non suona più</h3><p>L'orecchio di bronzo di Adolfo Wildt in via Serbelloni 10, patrono del nostro citofono.</p></li>
<li><p class="quando">Marzo</p><h3>«A ufo» non viene dal Duomo</h3><p>Il timbro AUF sui marmi, e perché per Treccani è un'etimologia popolare.</p></li>
</ul>
</div>
</section>

<section class="sezione sezione-blu" id="ordine-del-giorno" aria-labelledby="odg-titolo">
<div class="contenitore due-colonne">
<div>
<h2 class="titolo" id="odg-titolo">Ordine del giorno</h2>
<p class="attacco">La newsletter da cui arriva l'invito. Dentro trovi l'avviso della prossima serata, una fermata, un disco milanese e chi c'era.</p>
<p class="nota">Una mail al mese, più una nella settimana di ogni serata. Ti cancelli con un clic. Come usiamo i tuoi dati: <a href="privacy/">privacy</a>.</p>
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
<p class="nota">Fino a gennaio il pulsante apre una mail già scritta a {EMAIL}: inviala e ti aggiungiamo noi.</p>
<p class="esito" role="status"></p>
</form>
</div>
</section>
""" + piede()

# ── Citofono: il link in bio ──
CITOFONO = testa(
    "Citofono · Föraloop",
    "I link di Föraloop: l'Ordine del giorno, la prossima serata, Instagram e come scriverci.",
    "/citofono/", r="../", indicizza=False) + f"""
<section class="pagina">
<div class="contenitore articolo">
<p class="sali">Sì, sali.</p>
<p class="citofono-serata" data-serata="{SERATA["inizio"]}" data-giorno="{SERATA["giorno"]}"><span class="spia-viva" aria-hidden="true"></span><span>Uso abitativo n. 1, sabato 30 gennaio. <span data-conto></span></span></p>
<ul class="citofono-lista">
<li><a class="primo" href="../#ordine-del-giorno">Iscriviti all'Ordine del giorno</a></li>
<li><a href="../#serata">Com'è una serata</a></li>
<li><a href="../#chi-siamo">Chi siamo</a></li>
<li><a href="mailto:{EMAIL}?subject=Suono%20o%20apro%20casa">Suoni o hai un salotto? Scrivici</a></li>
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
