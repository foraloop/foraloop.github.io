# foraloop.github.io

Il sito di Föraloop: feste e concerti nelle case di Milano, quasi sempre oltre la circonvalla. Si dice fö-ra-lup.

Il sito è online su https://foraloop.it (file `CNAME`), pubblicato con GitHub Pages.

## Regole per chi ci mette mano

- Il repository è pubblico: niente indirizzi delle case, numeri di telefono o altri dati personali, né nei file né nei messaggi dei commit.
- Il sito non usa cookie e non carica servizi esterni: font, logo e script stanno in `assets/`. Solo il modulo dell'Ordine del giorno, quando lo invii, manda l'email a Brevo (codice «HTML semplice», senza script né captcha).

## Come è fatto

- `sorgente/genera.py` scrive le pagine HTML, `robots.txt`, `sitemap.xml` e le quattro versioni del logo in `assets/` (`logo-breve.svg` e `segno.svg` per i fondi burro, `logo-breve-burro.svg` e `segno-burro.svg` per il piè di pagina blu). I testi si cambiano lì, non nelle pagine.
- `assets/style.css` e `assets/main.js` si modificano direttamente.
- Per rigenerare le pagine, dalla cartella principale: `python3 sorgente/genera.py . sorgente/logo-parti.json`
- `BOZZA = True` in `sorgente/genera.py` rimette il `noindex` su tutte le pagine.
- `sorgente/anteprima.py` crea copie autonome delle pagine principali, da guardare senza pubblicare: `python3 sorgente/anteprima.py . <cartella>`

I font Geist Mono e Source Serif 4 sono distribuiti con la SIL Open Font License 1.1: le licenze sono in `assets/fonts/`.
