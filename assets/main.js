/* Föraloop · foraloop.it — poche righe, nessun cookie, nessun tracciamento */
(() => {
  const d = document;
  const radice = d.documentElement;
  radice.classList.add('js');
  const fermo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ROMA = 'Europe/Rome';

  // Data di oggi a Milano, come "AAAA-MM-GG"
  const oggi = new Intl.DateTimeFormat('en-CA', { timeZone: ROMA, year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());

  // ── Testata: il logo piccolo compare quando quello grande esce dallo schermo ──
  const testata = d.querySelector('.testata');
  const marchio = d.querySelector('.apertura-marchio');
  if (testata && marchio && 'IntersectionObserver' in window) {
    new IntersectionObserver(([voce]) => testata.classList.toggle('is-giu', !voce.isIntersecting), { rootMargin: '-80px 0px 0px 0px' }).observe(marchio);
  } else if (testata) {
    testata.classList.add('is-giu');
  }

  // ── Menu su telefono ──
  const apri = d.querySelector('.menu-apri');
  const menu = d.getElementById('menu');
  if (apri && menu) {
    const imposta = (aperto) => {
      menu.classList.toggle('is-aperto', aperto);
      apri.setAttribute('aria-expanded', String(aperto));
      apri.textContent = aperto ? 'Chiudi' : 'Menu';
      d.body.classList.toggle('menu-aperto', aperto);
    };
    apri.addEventListener('click', () => imposta(!menu.classList.contains('is-aperto')));
    menu.addEventListener('click', (e) => { if (e.target.closest('a')) imposta(false); });
    d.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.classList.contains('is-aperto')) { imposta(false); apri.focus(); } });
    matchMedia('(min-width: 881px)').addEventListener('change', () => imposta(false));
  }

  // ── La spia conta i giorni alla prossima serata ──
  d.querySelectorAll('[data-serata]').forEach((blocco) => {
    const inizio = new Date(blocco.dataset.serata).getTime();
    const fine = inizio + 6 * 3600e3;
    const giorni = blocco.querySelector('[data-giorni]');
    const etichetta = blocco.querySelector('[data-giorni-etichetta]');
    const conto = blocco.querySelector('[data-conto]');
    if (blocco.dataset.giorno === oggi) radice.classList.add('oggi');
    const aggiorna = () => {
      const ora = Date.now();
      const resta = inizio - ora;
      if (resta > 0) {
        const g = Math.floor(resta / 864e5);
        const h = Math.floor(resta / 36e5) % 24;
        const m = Math.floor(resta / 6e4) % 60;
        const s = Math.floor(resta / 1e3) % 60;
        if (giorni) giorni.textContent = g;
        if (etichetta) etichetta.textContent = g === 1 ? 'giorno' : 'giorni';
        const parola = (n, uno, tanti) => `${n} ${n === 1 ? uno : tanti}`;
        if (conto) conto.textContent = `Mancano ${parola(g, 'giorno', 'giorni')}, ${parola(h, 'ora', 'ore')}, ${parola(m, 'minuto', 'minuti')} e ${parola(s, 'secondo', 'secondi')}.`;
      } else if (ora < fine) {
        if (giorni) giorni.textContent = 'ora';
        if (etichetta) etichetta.textContent = 'si sale';
        if (conto) conto.textContent = 'È stasera: la porta è aperta.';
      } else {
        if (giorni) giorni.textContent = '✓';
        if (etichetta) etichetta.textContent = 'fatta';
        if (conto) conto.textContent = 'Questa serata è passata: la prossima arriva con l\u2019Ordine del giorno.';
        return false;
      }
      return true;
    };
    if (aggiorna()) {
      const timer = setInterval(() => { if (!aggiorna()) clearInterval(timer); }, 1000);
    }
  });

  // ── L'ora del tramonto a Milano (formule solari della NOAA) ──
  const tramonto = (giorno) => {
    const lat = 45.46, lon = 9.19, r = Math.PI / 180;
    const [a, me, g] = giorno.split('-').map(Number);
    let ora = 12, minuti = 0;
    for (let passo = 0; passo < 2; passo++) {
      const jd = Date.UTC(a, me - 1, g) / 864e5 + 2440587.5 + ora / 24;
      const T = (jd - 2451545) / 36525;
      const L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360;
      const M = 357.52911 + T * (35999.05029 - 0.0001537 * T);
      const e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T);
      const C = Math.sin(M * r) * (1.914602 - T * (0.004817 + 0.000014 * T)) + Math.sin(2 * M * r) * (0.019993 - 0.000101 * T) + Math.sin(3 * M * r) * 0.000289;
      const om = 125.04 - 1934.136 * T;
      const lam = L0 + C - 0.00569 - 0.00478 * Math.sin(om * r);
      const eps = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60 + 0.00256 * Math.cos(om * r);
      const decl = Math.asin(Math.sin(eps * r) * Math.sin(lam * r));
      const y = Math.tan(eps / 2 * r) ** 2;
      const eqt = 4 / r * (y * Math.sin(2 * L0 * r) - 2 * e * Math.sin(M * r) + 4 * e * y * Math.sin(M * r) * Math.cos(2 * L0 * r) - 0.5 * y * y * Math.sin(4 * L0 * r) - 1.25 * e * e * Math.sin(2 * M * r));
      const ha = Math.acos(Math.cos(90.833 * r) / (Math.cos(lat * r) * Math.cos(decl)) - Math.tan(lat * r) * Math.tan(decl)) / r;
      minuti = 720 - 4 * lon - eqt + 4 * ha;
      ora = minuti / 60;
    }
    const quando = new Date(Date.UTC(a, me - 1, g) + Math.round(minuti) * 6e4);
    return new Intl.DateTimeFormat('it-IT', { timeZone: ROMA, hour: '2-digit', minute: '2-digit' }).format(quando);
  };
  d.querySelectorAll('[data-tramonto]').forEach((el) => {
    el.innerHTML = `Oggi a Milano il sole tramonta alle <time>${tramonto(oggi)}</time>.`;
  });
  // Chi siamo: l'ora di oggi in grande e i giorni che contano nella stagione dei caloriferi in corso
  d.querySelectorAll('[data-tramonto-oggi]').forEach((el) => {
    el.innerHTML = `Oggi a Milano il sole tramonta alle <time datetime="${oggi}">${tramonto(oggi)}</time>`;
  });
  const [annoOggi, meseOggi, giornoOggi] = oggi.split('-').map(Number);
  const stagione = (meseOggi > 10 || (meseOggi === 10 && giornoOggi >= 15)) ? annoOggi : annoOggi - 1;
  d.querySelectorAll('[data-tramonto-giorno]').forEach((el) => {
    const [m, g] = el.dataset.tramontoGiorno.split('-').map(Number);
    const giorno = `${m >= 10 ? stagione : stagione + 1}-${String(m).padStart(2, '0')}-${String(g).padStart(2, '0')}`;
    el.dateTime = giorno;
    el.textContent = tramonto(giorno);
  });

  // ── Le fasce dei quartieri scorrono con la pagina, come le fermate dal finestrino; la seconda va al contrario ──
  if (!fermo) d.querySelectorAll('[data-fascia]').forEach((fascia) => {
    const binario = fascia.querySelector('.fascia-binario');
    const inversa = fascia.dataset.fascia === 'inversa';
    let visibile = false, attesa = false;
    const muovi = () => {
      attesa = false;
      const box = fascia.getBoundingClientRect();
      const corsa = Math.min(Math.max((innerHeight - box.top) / (innerHeight + box.height), 0), 1);
      binario.style.setProperty('--sposta', `${(inversa ? -28 + corsa * 22 : -6 - corsa * 22).toFixed(2)}%`);
    };
    new IntersectionObserver(([voce]) => { visibile = voce.isIntersecting; if (visibile) muovi(); }).observe(fascia);
    addEventListener('scroll', () => { if (visibile && !attesa) { attesa = true; requestAnimationFrame(muovi); } }, { passive: true });
  });

  // ── Cosa facciamo: la spia gira sull'anello e si ferma sulla tappa che stai leggendo ──
  const percorso = d.querySelector('[data-percorso]');
  if (percorso) {
    const spia = percorso.querySelector('.percorso-spia');
    const nome = percorso.querySelector('.percorso-nome');
    const tappe = [...percorso.querySelectorAll('.tappa')];
    const fermate = [...percorso.querySelectorAll('.percorso-fermata')];
    const passo = 360 / tappe.length;
    let attiva = -1, attesa = false;
    const segui = () => {
      attesa = false;
      const fuoco = innerHeight / 2;
      const centri = tappe.map((t) => { const b = t.getBoundingClientRect(); return b.top + b.height / 2; });
      const ultima = centri.length - 1;
      let pos = 0;
      if (fuoco >= centri[ultima]) pos = ultima;
      else if (fuoco > centri[0]) {
        const i = centri.findIndex((c, k) => k < ultima && fuoco >= c && fuoco < centri[k + 1]);
        pos = i + (fuoco - centri[i]) / (centri[i + 1] - centri[i]);
      }
      if (fermo) pos = Math.round(pos);
      spia.style.transform = `rotate(${(pos * passo).toFixed(2)}deg)`;
      fermate.forEach((f, k) => f.classList.toggle('is-accesa', Math.abs(pos - k) < 0.25));
      const ora = Math.round(pos);
      if (ora !== attiva) {
        attiva = ora;
        tappe.forEach((t, k) => t.classList.toggle('is-attiva', k === ora));
        if (nome) nome.textContent = tappe[ora].querySelector('h2').textContent;
      }
    };
    addEventListener('scroll', () => { if (!attesa) { attesa = true; requestAnimationFrame(segui); } }, { passive: true });
    addEventListener('resize', segui);
    segui();
  }

  // ── Fogli: ogni sezione scorre sopra la precedente; se stanno tutte nello schermo, la pagina si ferma a ogni foglio ──
  const fogli = [...d.querySelectorAll('.foglio')];
  if (fogli.length) {
    const piede = d.querySelector('.piede');
    const sistema = () => {
      const testata = parseFloat(getComputedStyle(radice).getPropertyValue('--testata')) || 60;
      const vista = innerHeight;
      let stanno = true;
      fogli.forEach((f) => {
        const alto = f.offsetHeight;
        f.style.setProperty('--cima', `${Math.min(testata, vista - alto)}px`);
        if (alto > vista - testata + 2) stanno = false;
      });
      if (piede) radice.style.setProperty('--piede-alto', `${piede.offsetHeight}px`);
      radice.classList.toggle('a-scatti', stanno && !fermo);
    };
    sistema();
    addEventListener('resize', sistema);
    if (d.fonts) d.fonts.ready.then(sistema);
  }

  // ── Iscrizione all'Ordine del giorno ──
  // Finché il modulo di Brevo non è attivo, il pulsante apre una mail già scritta.
  d.querySelectorAll('form[data-iscrizione]').forEach((modulo) => {
    modulo.addEventListener('submit', (e) => {
      e.preventDefault();
      const righe = ["Vorrei iscrivermi all'Ordine del giorno."];
      new FormData(modulo).forEach((valore, nome) => { if (valore) righe.push(`${nome}: ${valore}`); });
      location.href = 'mailto:citofono@foraloop.it?subject=' + encodeURIComponent('Ordine del giorno') + '&body=' + encodeURIComponent(righe.join('\n'));
      const esito = modulo.querySelector('.esito');
      if (esito) esito.textContent = 'Si è aperta una mail già scritta: inviala e ti aggiungiamo noi.';
    });
  });
})();
