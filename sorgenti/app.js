// Il sito: dati, ricerca, scheda breve, classifica, confronto e schermata del chip.

const $ = (s) => document.querySelector(s);
const el = (nome, attributi = {}, ...figli) => {
  const n = document.createElement(nome);
  for (const [k, v] of Object.entries(attributi)) {
    if (v === undefined || v === null || v === false) continue;
    if (k === 'class') n.className = v;
    else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
    else if (k === 'dati') Object.assign(n.dataset, v);
    else n.setAttribute(k, v === true ? '' : v);
  }
  for (const f of figli.flat()) if (f !== null && f !== undefined && f !== false) n.append(f);
  return n;
};
const numero = new Intl.NumberFormat('it-IT', { useGrouping: 'always', maximumFractionDigits: 2 });
const unDecimale = new Intl.NumberFormat('it-IT', { useGrouping: 'always', maximumFractionDigits: 1 });
const n0 = (x) => numero.format(Math.round(x));
const limita = (x, a, b) => Math.min(b, Math.max(a, x));
const menoMoto = matchMedia('(prefers-reduced-motion: reduce)');
const ridotto = () => menoMoto.matches;
const attesa = (ms) => new Promise((ok) => setTimeout(ok, ms));

const COLORI = { g: '#d1003f', u: '#00719e', s: '#6a1bb0', altro: '#7a6420', forte: '#17120c' };
const RIGHE_PAGINA = 50;
const INIZIALE = 'AMD Ryzen 7 9800X3D';
const TAPPE = ['Intel 4004', 'Intel Core 2 Duo E6600', INIZIALE];

const stato = { q: '', tipo: '', marca: '', sistema: '', ordine: 'S', pagina: 0, peso: 70, vista: 'wafer', cpu: -1, aperta: -1, a: -1, b: -1 };
let D = [], tutti = [], filtrati = [], perSlug = new Map(), perNome = new Map(), palco = null, tocco = matchMedia('(hover: none)').matches;
let ordinati = { P: [], E: [], S: [] };

// ---------------------------------------------------------------- dati
const slug = (n) => n.toLowerCase().replace(/\+/g, '-plus').replace(/µ/g, 'u').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
const pulisci = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/µ/g, 'u').replace(/[^a-z0-9+]+/g, ' ').trim();

async function carica(avanza) {
  const risposta = await fetch('processori.json');
  if (!risposta.ok) throw new Error(`HTTP ${risposta.status}`);
  let campi = null, resto = '';
  const righe = [];
  const leggi = (testo, fine) => {
    const pezzi = (resto + testo).split('\n');
    resto = fine ? '' : pezzi.pop();
    for (const pezzo of pezzi) {
      const p = pezzo.trim().replace(/,$/, '');
      if (p.length < 3) continue;
      const v = JSON.parse(p);
      if (!campi) { campi = v; continue; }
      const r = {};
      for (let k = 0; k < campi.length; k++) r[campi[k]] = v[k];
      righe.push(r);
    }
    avanza(righe.length);
  };
  if (risposta.body && window.TextDecoderStream) {
    const lettore = risposta.body.pipeThrough(new TextDecoderStream()).getReader();
    for (;;) { const { done, value } = await lettore.read(); leggi(value || '', done); if (done) break; }
  } else leggi(await risposta.text(), true);
  return righe;
}

// "core i7 14700k" → corei714700k, i714700k, 14700k: così si trova anche chi scrive tutto attaccato
const attaccate = (parole) => parole.map((_, k) => parole.slice(k).join(''));
function prepara() {
  D.forEach((r, i) => {
    r.i = i;
    r.slug = slug(r.n);
    const so = sistemi(r); r.so = SISTEMI[so.epoca]; r.oggi = so.oggi && SISTEMI[so.oggi];
    r.p = limita(r.P, 0, 100); r.q = Math.sqrt(i / D.length);
    perSlug.set(r.slug, i); perNome.set(r.n, i);
    const vecchio = /(?:80|Am|Cx|Nx|i)([1-5]86)/.exec(r.n);           // chi cerca "486" vuole l'80486
    const nome = pulisci(r.n), alias = pulisci(`${r.x || ''} ${r.d || ''} ${vecchio ? `${vecchio[1]} i${vecchio[1]}` : ''}`);
    const contesto = pulisci([r.u, r.a, r.s, r.y, r.gpu, TIPI[r.k].parole, r.k2 && TIPI[r.k2].parole, FORMATI[r.f].parole, r.so.nome, r.oggi && r.oggi.nome].filter(Boolean).join(' '));
    r.p1 = nome.split(' '); r.p2 = alias ? alias.split(' ') : []; r.p3 = contesto.split(' ');
    r.j1 = attaccate(r.p1); r.j2 = attaccate(r.p2); r.j3 = attaccate(pulisci(r.u || '').split(' '));
  });
  tutti = D.map((r) => r.i);
  ordinati.P = Float32Array.from(D, (r) => r.P).sort(); ordinati.E = Float32Array.from(D, (r) => r.E).sort();
  pesa();
}
function pesa() {
  const w = stato.peso / 100;
  for (const r of D) r.S = r.p * w + r.E * (1 - w);
  ordinati.S = Float32Array.from(D, (r) => r.S).sort();
}
// Quanti valori sono minori di x
function sotto(v, x) { let a = 0, b = v.length; while (a < b) { const m = (a + b) >> 1; if (v[m] < x) a = m + 1; else b = m; } return a; }

// ---------------------------------------------------------------- testi dai dati
const marcaCorta = (r) => (r.n.startsWith(`${r.m} `) ? r.n.slice(r.m.length + 1) : r.n);
const watt = (x) => numero.format(x);
function testoCore(r) {
  const n = contaCore(r), p = [];
  if (n.E || n.L) {
    if (n.P) p.push(`${n.P} grandi`);
    if (n.E) p.push(`${n.E} efficienti`);
    if (n.L) p.push(`${n.L} a basso consumo`);
  }
  return p.join(', ');
}
const quantiCore = (r) => `${r.c} core`;
const quantiThread = (r) => (r.t && r.t !== r.c ? `${r.t} thread` : '');
const anno = (r) => (r.yf ? `circa ${r.y}` : String(r.y));
const tipoLungo = (r) => {
  const t = TIPI[r.k].nome, f = FORMATI[r.f].nome;
  return ['s', 't', 'e'].includes(r.k) ? t : `${t}, ${f}`;
};
function frequenza(r) {
  const una = (g) => (g >= 1 ? `${numero.format(g)} GHz` : `${numero.format(g * 1000)} MHz`);
  if (r.g && r.gt) return `${una(r.g)}, fino a ${una(r.gt)}`;
  return r.g ? una(r.g) : r.gt ? `fino a ${una(r.gt)}` : '';
}
const circa = (si) => (si ? '≈ ' : '');
const chiaveS = (s) => n0(s);

// ---------------------------------------------------------------- ricerca
const INUTILI = new Set(['cpu', 'processore', 'processori', 'chip', 'il', 'lo', 'la', 'di', 'da', 'del', 'con', 'per', 'e', 'socket', 'anno', 'un', 'mio', 'piu', 'migliore', 'migliori', 'top', 'in', 'con', 'tra', 'i', 'gli', 'le']);
function interpreta(testo) {
  const vincoli = [];
  let t = ` ${pulisci(testo)} `.replace(/ ps ?([1-5]) /g, ' playstation $1 ');
  t = t.replace(/ pentium ([23]) /g, (_, n) => ` pentium ${n === '2' ? 'ii' : 'iii'} `);
  t = t.replace(/ (\d{1,3}) ?(core|cores|thread|threads|nm|watt|w)(?= )/g, (_, n, che) => {
    n = +n;
    vincoli.push(che.startsWith('core') ? (r) => r.c === n : che.startsWith('thread') ? (r) => r.t === n : che === 'nm' ? (r) => r.nm === `${n} nm` : (r) => Math.round(r.w) === n);
    return ' ';
  });
  // "il più potente", "il più efficiente", "il più vecchio": cambia l'ordine, non il filtro
  const ordine = / (potent|veloc|fort)\w* /.test(t) ? 'P' : / (efficien|parsimon)\w* /.test(t) ? 'E' : / (nuov|recent)\w* /.test(t) ? 'y' : / (vecchi|antic|storic)\w* /.test(t) ? 'v' : '';
  if (ordine) t = t.replace(/ (potent|veloc|fort|efficien|parsimon|nuov|recent|vecchi|antic|storic)\w*(?= )/g, ' ');
  const parole = t.split(' ').filter((p) => p && !INUTILI.has(p));
  return { parole, vincoli, ordine, unito: parole.join(''), vuota: !parole.length && !vincoli.length && !ordine };
}
function valuta(r, q) {
  for (const v of q.vincoli) if (!v(r)) return 0;
  const inizia = (j) => j.some((x) => x.startsWith(q.unito));
  const intero = q.unito.length < 3 ? 0 : inizia(r.j1) ? 1 : inizia(r.j2) ? 2 : q.parole.length > 1 && inizia(r.j3) ? 3 : 0;
  let s = 1, persa = false, sigla = false;
  for (const p of q.parole) {
    let v = 0;
    for (const w of r.p1) {
      if (w === p) { v = 12; break; }
      if (w.startsWith(p)) v = Math.max(v, p.length > 2 ? 8 : 5);
      else if (p.length > 2 && w.includes(p)) v = Math.max(v, 4);
    }
    if (v && /\d/.test(p)) sigla = true;
    if (v < 12) for (const w of r.p2) { if (w === p) v = 12; else if (w.startsWith(p)) v = Math.max(v, 5); }
    if (v < 9) for (const w of r.p3) { if (w === p) v = Math.max(v, /\d/.test(p) && p.length > 2 ? 9 : 3); else if (v) continue; else if (p.length > 2 && w.startsWith(p)) v = Math.max(v, 2); }
    if (!v) { if (intero) { s = 11; persa = true; break; } return 0; }
    s += v;
  }
  if (intero === 3) return 40;                            // "zen 5", "raptor lake": conta l'architettura
  if (intero && (persa || q.parole.length > 1)) s += intero === 1 ? 14 : 12;
  if (r.j1.includes(q.unito)) s += 10;
  return sigla ? s - r.p1.length * 0.3 : s;        // con una sigla vince il nome più corto, con una marca il più forte
}
function cerca(testo) {
  const q = interpreta(testo);
  if (q.vuota) return { indici: tutti, voti: null, vuota: true };
  const voti = new Map();
  for (const r of D) { const v = valuta(r, q); if (v > 0) voti.set(r.i, v); }
  return { indici: [...voti.keys()], voti, vuota: false, parole: q.parole, ordine: q.ordine };
}
// Errori di battitura: la parola più vicina tra quelle dei nomi
let vocabolario = null;
function distanza(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let prima = null, riga = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const nuova = [i]; let minimo = i;
    for (let j = 1; j <= b.length; j++) {
      let v = Math.min(riga[j] + 1, nuova[j - 1] + 1, riga[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (prima && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, prima[j - 2] + 1);
      nuova.push(v); if (v < minimo) minimo = v;
    }
    if (minimo > max) return max + 1;
    prima = riga; riga = nuova;
  }
  return riga[b.length];
}
function correggi(testo) {
  if (!vocabolario) {
    vocabolario = new Map();
    for (const r of D) for (const p of [...r.p1, ...r.p2]) if (p.length > 1) vocabolario.set(p, (vocabolario.get(p) || 0) + 1);
  }
  const staccata = testo.replace(/([a-z]{3,})(\d)/gi, '$1 $2');              // "ryzen5600x" → "ryzen 5600x"
  if (staccata !== testo && cerca(staccata).indici.length) return staccata;
  let cambiata = false;
  const parole = interpreta(testo).parole.map((p) => {
    if (vocabolario.has(p) || p.length < 4) return p;
    const max = p.length < 5 ? 1 : 2;
    let meglio = null, d0 = max + 1, f0 = 0;
    for (const [v, f] of vocabolario) {
      const d = distanza(p, v, max);
      if (d < d0 || (d === d0 && d <= max && f > f0)) { meglio = v; d0 = d; f0 = f; }
    }
    if (!meglio) return p;
    cambiata = true; return meglio;
  });
  return cambiata ? parole.join(' ') : null;
}

// Tutto ciò che è filtrato passa da qui: wafer, tendina, tasti dei tipi, classifica
let trovati = { indici: [], voti: null, vuota: true }, corretta = null;
function filtra({ pagina = 0, muovi = false } = {}) {
  corretta = null;
  trovati = cerca(stato.q);
  if (!trovati.vuota && !trovati.indici.length) {
    const nuova = correggi(stato.q);
    if (nuova) { const altri = cerca(nuova); if (altri.indici.length) { trovati = altri; corretta = nuova; } }
  }
  const passa = (r, senza) => (senza === 'tipo' || !stato.tipo || r.k === stato.tipo) && (!stato.marca || r.m === stato.marca) && (!stato.sistema || r.so.gruppo === stato.sistema || (r.oggi && r.oggi.gruppo === stato.sistema));
  filtrati = trovati.indici.filter((i) => passa(D[i]));
  const perTipo = {}; for (const i of trovati.indici) if (passa(D[i], 'tipo')) perTipo[D[i].k] = (perTipo[D[i].k] || 0) + 1;
  stato.pagina = pagina;
  aggiornaTipi(perTipo);
  if (palco) {
    if (filtrati.length === D.length) palco.evidenzia(null, D.length);
    else { const m = new Uint8Array(D.length); for (const i of filtrati) m[i] = 1; palco.evidenzia(m, filtrati.length); }
    coloraPalco();
  }
  disegnaClassifica(muovi);
}
const migliori = (n) => {
  const v = trovati.voti;
  if (trovati.ordine) return filtrati.filter((i) => trovati.ordine === 'v' || !D[i].pf).sort((a, b) => VERSI[trovati.ordine](D[a], D[b])).slice(0, n);
  return [...filtrati].sort((a, b) => (v ? v.get(b) - v.get(a) : 0) || D[a].pf - D[b].pf || D[b].S - D[a].S).slice(0, n);
};

// Dopo un filtro la lente non resta su un chip escluso: vola sul migliore di quelli rimasti
function mostraMigliore() {
  fermaTour();
  if (filtrati.length && !filtrati.includes(stato.cpu)) scegli(migliori(1)[0]);
}

// ---------------------------------------------------------------- pezzi comuni
function conta(nodo, a, { da = 0, ms = 900, testo = n0 } = {}) {
  if (ridotto() || !document.hasFocus() && document.hidden) { nodo.textContent = testo(a); return; }
  const t0 = performance.now(), giro = (nodo.giro = {});
  const passo = (t) => {
    if (nodo.giro !== giro) return;
    const k = limita((t - t0) / ms, 0, 1), e = 1 - (1 - k) ** 4;
    nodo.textContent = testo(da + (a - da) * e);
    if (k < 1) requestAnimationFrame(passo);
  };
  passo(t0);
}
const mini = (r, lato, classe = 'mini') => { const c = el('canvas', { class: classe, 'aria-hidden': 'true' }); miniatura(c, r, lato); return c; };

function voceElenco(r, id, parole) {
  const nome = el('span', { class: 'v-nome' });
  let resto = r.n;                                       // le parti cercate in evidenza
  const trova = (parole || []).filter((p) => p.length > 1).map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  if (trova.length) {
    for (const pezzo of resto.split(new RegExp(`(${trova.join('|')})`, 'i'))) nome.append(trova.some((t) => new RegExp(`^${t}$`, 'i').test(pezzo)) ? el('b', {}, pezzo) : pezzo);
  } else nome.textContent = resto;
  const li = el('li', { role: 'option', id, 'aria-selected': 'false', dati: { i: r.i } }, mini(r, 40), el('span', { class: 'v-testo' }, nome,
    el('span', { class: 'v-sotto' }, [anno(r), quantiCore(r), TIPI[r.k].nome].join(' · '))), el('span', { class: 'v-punti' }, circa(r.pf) + chiaveS(r.S)));
  return li;
}

// Campo di ricerca con tendina, usato in alto e nel confronto
function tendina({ campo, tenda, lista, cerca: trova, scelto, sopra = () => {}, primo = () => {}, chiusa = () => {} }) {
  let attivo = -1, voci = [];
  const segna = (k) => {
    attivo = k;
    [...lista.children].forEach((li, j) => li.setAttribute('aria-selected', String(j === k)));
    if (k >= 0) { campo.setAttribute('aria-activedescendant', lista.children[k].id); lista.children[k].scrollIntoView({ block: 'nearest' }); sopra(voci[k]); }
    else campo.removeAttribute('aria-activedescendant');
  };
  const apri = () => {
    voci = trova(campo.value);
    lista.replaceChildren(...voci.map((i, k) => voceElenco(D[i], `${lista.id}-${k}`, pulisci(corretta && campo.id === 'cerca' ? corretta : campo.value).split(' '))));
    tenda.hidden = false; campo.setAttribute('aria-expanded', 'true'); segna(-1);
    if (campo.value.trim() && voci.length) primo(voci[0]);
  };
  const chiudi = () => { if (tenda.hidden) return; tenda.hidden = true; campo.setAttribute('aria-expanded', 'false'); segna(-1); chiusa(); };
  const prendi = (k) => { const i = voci[k]; if (i === undefined) return; chiudi(); scelto(i); };
  campo.addEventListener('focus', () => D.length && apri());
  campo.addEventListener('input', () => D.length && apri());
  campo.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault(); if (tenda.hidden) apri();
      const n = voci.length; if (n) segna(((attivo < 0 && e.key === 'ArrowUp' ? 0 : attivo) + (e.key === 'ArrowDown' ? 1 : -1) + n) % n);
    } else if (e.key === 'Enter') { e.preventDefault(); if (tenda.hidden) apri(); prendi(attivo < 0 ? 0 : attivo); }
    else if (e.key === 'Escape') { if (!tenda.hidden) { e.stopPropagation(); chiudi(); } }
  });
  lista.addEventListener('pointerdown', (e) => e.preventDefault());
  lista.addEventListener('click', (e) => { const li = e.target.closest('li'); if (li) prendi([...lista.children].indexOf(li)); });
  lista.addEventListener('pointermove', (e) => { const li = e.target.closest('li'); const k = li ? [...lista.children].indexOf(li) : -1; if (k >= 0 && k !== attivo && e.pointerType === 'mouse') segna(k); });
  document.addEventListener('pointerdown', (e) => { if (!tenda.contains(e.target) && e.target !== campo) chiudi(); });
  campo.addEventListener('blur', () => setTimeout(() => { if (!tenda.contains(document.activeElement) && document.activeElement !== campo) chiudi(); }, 0));
  return { apri, chiudi };
}

// ---------------------------------------------------------------- scheda breve, sotto la lente
let breveOra = -1;
const stretto = matchMedia('(max-width: 900px)');
function mostraBreve(i) {
  if (i < 0 || i === breveOra) return;
  const prima = breveOra >= 0 ? D[breveOra] : null; breveOra = i;
  const r = D[i], box = $('#breve');
  const punti = [['Punteggio', r.S, prima && prima.S], ['Potenza', r.p, prima && prima.p], ['Efficienza', r.E, prima && prima.E]].map(([nome, v, da], k) => {
    const n = el('b', {}, circa(k < 2 ? r.pf : r.wf || r.pf) + n0(v));
    if (prima) conta(n, v, { da, ms: 420, testo: (x) => circa(k < 2 ? r.pf : r.wf || r.pf) + n0(x) });
    return el('div', { class: k ? '' : 'b-primo' }, el('dt', {}, nome), el('dd', {}, n));
  });
  box.replaceChildren(
    el('div', { class: 'b-capo' }, mini(r, 56), el('div', {}, el('h2', {}, r.n), el('p', {}, `${tipoLungo(r)}, ${anno(r)}`))),
    el('dl', { class: 'b-punti' }, punti),
    el('dl', { class: 'b-fatti' },
      el('div', {}, el('dt', {}, 'Core'), el('dd', {}, [quantiCore(r), quantiThread(r)].filter(Boolean).join(', '))),
      el('div', {}, el('dt', {}, 'Architettura'), el('dd', {}, architettura(r))),
      el('div', { class: 'b-largo' }, el('dt', {}, 'Sistema consigliato'), el('dd', {}, r.so.nome))),
    el('a', { class: 'tasto', href: `#${r.slug}`, onclick: (e) => { e.preventDefault(); naviga(i); } }, 'Entra nel chip'));
  // su schermi stretti la scheda sta sopra il resto della pagina: può crescere ma non si restringe, così sotto non balla nulla
  if (stretto.matches) box.style.minHeight = `${Math.max(parseFloat(box.style.minHeight) || 0, box.offsetHeight)}px`;
}
const architettura = (r) => [r.a.replace(/ \((32|64) bit\)/, ''), r.u].filter((x, k, v) => x && v.indexOf(x) === k).join(', ');
function scegli(i) { stato.cpu = i; if (palco) palco.riposa(i); mostraBreve(i); }

// ---------------------------------------------------------------- palco: viste, assi, lente
const DIDASCALIE = {
  wafer: () => (tocco ? 'Al centro il 1971, sul bordo il 2026. Trascina la lente per esplorare, tocca per scegliere.' : 'Al centro il 1971, sul bordo il 2026. Esplora con la lente, clicca per entrare nel chip.'),
  tempo: () => 'Ogni 10 punti la potenza raddoppia. Il primato è raddoppiato in media ogni due anni.',
  efficienza: () => 'A destra i più potenti, in alto i più parsimoniosi. La linea unisce i chip con lo stesso punteggio.',
  tipi: () => 'Un wafer per ogni uso: l’area dice quanti modelli ci sono.',
};
const NOTI = [['Intel 4004', 1], ['Intel 80386DX 16', 1], ['Intel Pentium 60', 1], ['Intel Pentium III 1.00 GHz', 1], ['Intel Core 2 Duo E6600', 1], ['AMD Ryzen Threadripper PRO 9995WX', -1]];

function aggiornaTipi(conteggi) {
  const box = $('#tipi');
  if (!box.children.length) {
    for (const k of ORDINE_TIPI) box.append(el('button', { type: 'button', 'aria-pressed': 'false', dati: { k }, onclick: () => { stato.tipo = stato.tipo === k ? '' : k; filtra(); mostraMigliore(); } },
      el('i', { style: `background:${COLORI[k] || COLORI.altro}` }), el('span', {}, TIPI[k].corto || TIPI[k].nome), el('small', {})));
  }
  for (const b of box.children) {
    const k = b.dataset.k;
    b.setAttribute('aria-pressed', String(stato.tipo === k));
    b.querySelector('small').textContent = n0(conteggi[k] || 0);
    b.classList.toggle('spento', !conteggi[k]);
  }
}
const rgb = (e) => [1, 3, 5].map((k) => parseInt(e.slice(k, k + 2), 16) / 255);
function coloraPalco() {
  palco.tinte(ORDINE_TIPI.map((k) => rgb(COLORI[k] || (stato.tipo === k ? COLORI.forte : COLORI.altro))));
}

function etichetta(testo, x, y, classe) { return el('span', { class: classe, style: `left:${x.toFixed(1)}px;top:${y.toFixed(1)}px` }, testo); }
let anniSulWafer = [], noteSulGrafico = [];
function disegnaAssi() {
  const sotto_ = $('#assi'), sopra_ = $('#assi-sopra'), s = palco.scala();
  sotto_.replaceChildren(); sopra_.replaceChildren(); anniSulWafer = []; noteSulGrafico = [];
  if (!s) return;
  const f = $('#finestra').getBoundingClientRect(), p = $('#palco').getBoundingClientRect();
  const ox = f.left - p.left + f.width / 2, oy = f.top - p.top + f.height / 2;
  const linea = (x1, y1, x2, y2, c = 'griglia') => el('i', { class: c, style: `left:${ox + Math.min(x1, x2)}px;top:${oy + Math.min(y1, y2)}px;width:${Math.max(1, Math.abs(x2 - x1))}px;height:${Math.max(1, Math.abs(y2 - y1))}px` });
  if (s.nome === 'wafer') {
    const voci = f.width < 420 ? [2005, 2015, 2025] : [2000, 2005, 2010, 2015, 2020, 2025];
    anniSulWafer = voci.filter((a) => s.anni.has(a)).map((a) => {
      const n = el('span', { class: 'anno' }, String(a)); sopra_.append(n);
      const r = s.anni.get(a)[0] * s.passo, g = -0.62; return { n, x: r * Math.cos(g), y: r * Math.sin(g) };
    });
    mettiAnni();
  } else if (s.nome === 'tipi') {
    for (const g of s.gruppi) sopra_.append(el('span', { class: 'gruppo', style: `left:${ox + g.x}px;top:${oy + g.y + 12}px` }, el('b', {}, f.width < 560 && TIPI[g.k].corto || TIPI[g.k].nome), n0(D.filter((r) => r.k === g.k).length)));
  } else if (s.nome === 'tempo') {
    const passo = s.pw < 480 ? 20 : 10;
    for (let a = 1980; a <= 2020; a += passo) { sotto_.append(linea(s.xDi(a), s.py, s.xDi(a), s.py + s.ph)); sopra_.append(etichetta(String(a), ox + s.xDi(a), oy + s.py + s.ph + 8, 'asse-x')); }
    for (const v of [-150, -100, -50, 0, 50, 100]) { sotto_.append(linea(s.px, s.yDi(v), s.px + s.pw, s.yDi(v))); sopra_.append(etichetta(String(v).replace('-', '−'), ox + s.px - 8, oy + s.yDi(v), 'asse-y')); }
    sopra_.append(etichetta('Potenza', ox + s.px + 6, oy + s.py - 2, 'asse-nome'));
    if (s.pw > 480) for (const [n, lato] of NOTI) {
      const r = D[perNome.get(n)]; if (!r) continue;
      const x = ox + s.xDi(r.y + 0.5), y = oy + s.yDi(r.P);
      const nota = el('span', { class: `noto ${lato < 0 ? 'a-sinistra' : ''}`, style: `left:${x}px;top:${y}px` }, el('i'), marcaCorta(r).replace(/ (16|60|1\.00 GHz)$/, ''));
      sopra_.append(nota); noteSulGrafico.push({ n: nota, x, y, da: lato < 0 ? x - 12 - nota.offsetWidth : x - 6, a: lato < 0 ? x + 6 : x + 12 + nota.offsetWidth });
    }
  } else {
    for (const v of [0, 25, 50, 75, 100]) {
      sotto_.append(linea(s.xDi(v), s.py, s.xDi(v), s.py + s.ph), linea(s.px, s.yDi(v), s.px + s.pw, s.yDi(v)));
      sopra_.append(etichetta(String(v), ox + s.xDi(v), oy + s.py + s.ph + 14, 'asse-x'), etichetta(String(v), ox + s.px - 8, oy + s.yDi(v), 'asse-y'));
    }
    sopra_.append(etichetta('Efficienza', ox + s.px + 6, oy + s.py + 4, 'asse-nome'), etichetta('Potenza', ox + s.px + s.pw, oy + s.py + s.ph + 32, 'asse-nome a-destra'));
    const w = stato.peso / 100, S0 = 70, punti = [];
    for (let x = 0; x <= 100; x++) { const e = w < 1 ? (S0 - w * x) / (1 - w) : NaN; if (e >= 0 && e <= 100) punti.push([x, e]); }
    if (w === 1) punti.push([S0, 0], [S0, 100]); else if (punti.length < 2) { punti.length = 0; punti.push([(S0 - (1 - w) * 100) / w, 100], [Math.min(100, S0 / w), 0]); }
    const a = punti[0], b = punti[punti.length - 1], ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg'), l = document.createElementNS(ns, 'path');
    svg.setAttribute('class', 'iso'); l.setAttribute('d', `M${ox + s.xDi(a[0])} ${oy + s.yDi(a[1])}L${ox + s.xDi(b[0])} ${oy + s.yDi(b[1])}`); svg.append(l); sotto_.append(svg);
    sopra_.append(etichetta('Punteggio 70', ox + s.xDi(a[0]) + 8, oy + s.yDi(a[1]) + 14, 'asse-nota'));
  }
}
function cambiaVista(nome) {
  if (stato.vista === nome) return;
  stato.vista = nome;
  for (const b of $('#viste').children) b.setAttribute('aria-pressed', String(b.dataset.vista === nome));
  $('#didascalia').textContent = DIDASCALIE[nome]();
  $('#palco').classList.add('in-volo'); $('.scena').dataset.vista = nome;
  if (palco) { palco.vista(nome); coloraPalco(); disegnaAssi(); }
  setTimeout(() => $('#palco').classList.remove('in-volo'), ridotto() ? 0 : 1500);
}

// Su schermi stretti la tela finisce poco sotto il wafer: così non dipende da quanto è alta la scheda breve
function altezzaPalco() {
  const s = $('.scena').getBoundingClientRect(), v = $('.viste').getBoundingClientRect();
  $('#palco').style.setProperty('--alto', `${Math.round(v.bottom - s.top + 26)}px`);
}

// Lente, filo e anni seguono il disegno quadro per quadro
let ultimaLente = '', nomeLente = -1;
let lenteOra = null, targa = null;                      // dove stanno la lente e il nome sotto di lei
function mettiAnni() {
  const l = lenteOra && lenteOra.forza > 0.3 ? lenteOra : null;
  for (const a of anniSulWafer) {                        // un anno si nasconde se la lente o il nome lo coprono
    const [x, y] = palco.proietta(a.x, a.y); a.n.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`;
    a.n.classList.toggle('coperto', !!l && (Math.hypot(x - l.x, y - l.y) < l.r + 26 || !!targa && x > targa.x - 26 && x < targa.x + targa.w + 26 && y > targa.y - 14 && y < targa.y + 44));
  }
}
function suQuadro({ lente, fondo, comparsa }) {
  const box = $('#lente'), nome = $('#lente-nome'), filo = $('#filo');
  lenteOra = lente; mettiAnni();
  for (const v of noteSulGrafico) v.n.classList.toggle('coperto', lente.forza > 0.3 && Math.abs(v.y - lente.y - 14) < lente.r + 26 && v.a > lente.x - lente.r - 30 && v.da < lente.x + lente.r + 30);
  $('#assi-sopra').style.opacity = String(limita((comparsa - 0.85) * 7, 0, 1) * (1 - limita(fondo * 5, 0, 1)));
  const chiave = `${lente.x.toFixed(1)}|${lente.y.toFixed(1)}|${lente.r.toFixed(1)}`;
  if (chiave === ultimaLente && nomeLente === breveOra) return;
  ultimaLente = chiave;
  const c = $('#palco').getBoundingClientRect();
  box.style.transform = `translate(${lente.x - lente.r}px,${lente.y - lente.r}px)`;
  box.style.width = box.style.height = `${lente.r * 2}px`; box.style.opacity = nome.style.opacity = filo.style.opacity = String(limita(lente.forza * 1.6 - 0.6, 0, 1));
  if (breveOra >= 0 && nomeLente !== breveOra) { nomeLente = breveOra; nome.textContent = `${marcaCorta(D[breveOra])}, ${D[breveOra].y}`; }
  const largo = nome.offsetWidth, sopraLente = lente.y + lente.r + 42 > $('#viste').getBoundingClientRect().top - c.top;
  const b = $('#breve').getBoundingClientRect(), accanto = b.right - c.left < c.width * 0.6, aLato = b.right - c.left < lente.x - lente.r;
  targa = { x: limita(lente.x - largo / 2, accanto ? b.right - c.left + 10 : 8, c.width - largo - 8), y: sopraLente ? lente.y - lente.r - 38 : lente.y + lente.r + 8, w: largo };
  nome.style.transform = `translate(${targa.x}px,${targa.y}px)`;
  let d = '';                                            // su schermi stretti la scheda sta sotto: basta il nome vicino alla lente
  if (aLato) {
    const x0 = b.right - c.left, y0 = b.top - c.top + 28, x1 = Math.min(x0 + 34, lente.x - lente.r - 8);
    const g = Math.atan2(y0 - lente.y, x1 - lente.x);
    d = `M${x0} ${y0}H${x1.toFixed(1)}L${(lente.x + Math.cos(g) * lente.r).toFixed(1)} ${(lente.y + Math.sin(g) * lente.r).toFixed(1)}`;
  }
  for (const p of filo.children) p.setAttribute('d', d);
}

function ascoltaPalco() {
  const tela = $('#tela'), qui = (e) => { const c = tela.getBoundingClientRect(); return [e.clientX - c.left, e.clientY - c.top]; };
  let giu = null;
  const lascia = () => { palco.punta(null); mostraBreve(stato.cpu); };
  tela.addEventListener('pointermove', (e) => {
    fermaTour();
    if (stato.aperta >= 0) return;
    const [x, y] = qui(e);
    if (e.pointerType !== 'mouse') {
      if (!giu || e.pointerId !== giu.id) return;
      if (!giu.mosso) {                                   // di lato, o partendo dalla lente, si esplora; in verticale scorre la pagina
        const dx = Math.abs(x - giu.x), dy = Math.abs(y - giu.y);
        if (giu.scorre || Math.hypot(dx, dy) < (giu.presa ? 4 : 8)) return;
        if (!giu.presa && dy > dx) { giu.scorre = true; return; }
        giu.mosso = true;
      }
      const i = palco.punta(x, y - 64, true); if (i >= 0) { giu.i = i; mostraBreve(i); }
      return;
    }
    const i = palco.punta(x, y);
    if (i >= 0) mostraBreve(i); else palco.punta(null);
    tela.style.cursor = i >= 0 ? 'pointer' : '';
  });
  tela.addEventListener('pointerleave', lascia);
  tela.addEventListener('pointerdown', (e) => {
    if (e.pointerType === 'mouse' || !e.isPrimary) return;
    const [x, y] = qui(e), l = lenteOra;
    giu = { id: e.pointerId, x, y, i: -1, mosso: false, scorre: false, presa: !!l && l.forza > 0.5 && Math.hypot(x - l.x, y - l.y) < l.r + 16 };
  });
  // mentre si trascina la lente la pagina non deve scorrere
  tela.addEventListener('touchmove', (e) => { if (giu && (giu.presa || giu.mosso) && e.cancelable) e.preventDefault(); }, { passive: false });
  tela.addEventListener('pointercancel', () => { giu = null; lascia(); });
  tela.addEventListener('pointerup', (e) => {
    if (e.pointerType === 'mouse' || !giu || e.pointerId !== giu.id) return;
    if (giu.scorre) { giu = null; return; }
    fermaTour();
    const [x, y] = qui(e), i = giu.mosso ? giu.i : palco.punta(x, y); giu = null;
    if (i >= 0) scegli(i); lascia();
  });
  tela.addEventListener('click', (e) => { if (e.pointerType && e.pointerType !== 'mouse') return; const i = palco.punta(...qui(e)); if (i >= 0) naviga(i); });
}

// ---------------------------------------------------------------- classifica
const VERSI = {
  S: (a, b) => b.S - a.S, P: (a, b) => b.P - a.P, E: (a, b) => b.E - a.E || b.S - a.S, s: (a, b) => (b.s1c ?? -99) - (a.s1c ?? -99),
  y: (a, b) => b.y - a.y || b.S - a.S, v: (a, b) => a.y - b.y || a.i - b.i, c: (a, b) => b.c - a.c || b.S - a.S, n: (a, b) => a.n.localeCompare(b.n, 'it', { numeric: true }),
};
let conStime = false, listaOrdinata = [];
function barra(v, stima, nome) {
  return el('span', { class: 'barra' }, el('i', { style: `--v:${limita(v, 0, 100) / 100}` }), el('b', {}, circa(stima) + n0(limita(v, 0, 100))), el('span', { class: 'nascosto' }, ` su 100, ${nome}`));
}
function disegnaClassifica(muovi) {
  const filtroAttivo = !trovati.vuota || stato.marca || stato.sistema;
  const senzaStime = !conStime && !filtroAttivo && 'SPE'.includes(stato.ordine);
  listaOrdinata = filtrati.map((i) => D[i]).filter((r) => (!senzaStime || !r.pf) && (stato.ordine !== 's' || r.s1c !== null)).sort((a, b) => VERSI[stato.ordine](a, b) || a.pf - b.pf || b.y - a.y);
  const n = listaOrdinata.length, pagine = Math.max(1, Math.ceil(n / RIGHE_PAGINA));
  stato.pagina = limita(stato.pagina, 0, pagine - 1);
  const da = stato.pagina * RIGHE_PAGINA, corpo = $('#righe');
  const inVista = corpo.getBoundingClientRect().top < innerHeight && corpo.getBoundingClientRect().bottom > 0;
  const prima = muovi && inVista && !ridotto() ? new Map([...corpo.children].map((t) => [t.dataset.i, t.getBoundingClientRect().top])) : null;
  const vecchie = new Map([...corpo.children].map((t) => [t.dataset.i, t]));
  corpo.replaceChildren(...listaOrdinata.slice(da, da + RIGHE_PAGINA).map((r, k) => {
    let t = vecchie.get(String(r.i));
    if (!t) {
      t = el('tr', { dati: { i: r.i } },
        el('td', { class: 't-num' }), el('td', { class: 't-mini' }, mini(r, 44)),
        el('th', { scope: 'row', class: 't-nome' }, el('a', { href: `#${r.slug}`, onclick: (e) => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); naviga(r.i); } }, r.n), el('span', { class: 'solo-stretto' }, `${quantiCore(r)}, ${anno(r)}`), el('span', {}, `${TIPI[r.k].nome} · ${r.so.nome}`)),
        el('td', { class: 't-core' }, el('b', {}, String(r.c)), el('span', {}, quantiThread(r) || 'core')),
        el('td', { class: 't-anno' }, (r.yf ? '≈ ' : '') + r.y),
        el('td', { class: 't-barra' }, barra(r.P, r.pf, 'potenza')), el('td', { class: 't-barra' }, barra(r.E, r.wf || r.pf, 'efficienza')),
        el('td', { class: 't-punti' }));
    }
    t.children[0].textContent = n0(da + k + 1);
    t.lastChild.textContent = circa(r.pf) + n0(r.S);
    return t;
  }));
  if (!n) corpo.append(el('tr', { class: 'vuoto' }, el('td', { colspan: '8' }, 'Nessun processore con questi filtri. Prova a toglierne uno.')));
  if (prima) for (const t of corpo.children) {
    const y = prima.get(t.dataset.i);
    if (y === undefined) t.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 420 });
    else { const dy = y - t.getBoundingClientRect().top; if (Math.abs(dy) > 1) t.animate([{ transform: `translateY(${dy}px)` }, { transform: 'none' }], { duration: 620, easing: 'cubic-bezier(.2,.8,.2,1)' }); }
  }
  // riga di stato e filtri attivi
  const stime = senzaStime ? filtrati.filter((i) => D[i].pf).length : 0;
  $('#conteggio').replaceChildren(`${n0(n)} ${n === 1 ? 'processore' : 'processori'}${senzaStime ? ' con potenza misurata' : ''}`);
  if (stime || (conStime && !filtroAttivo && 'SPE'.includes(stato.ordine))) $('#conteggio').append(' ', el('button', { type: 'button', class: 'legame', onclick: () => { conStime = !conStime; disegnaClassifica(true); } }, conStime ? 'Togli le stime' : `Aggiungi ${n0(stime)} stimati`));
  const togli = (testo, fa) => el('button', { type: 'button', onclick: fa, 'aria-label': `Togli il filtro ${testo}` }, testo, el('span', { 'aria-hidden': 'true' }, '×'));
  $('#attivi').replaceChildren(...[
    stato.q.trim() && togli(`“${stato.q.trim()}”`, () => { stato.q = $('#cerca').value = ''; $('#svuota').hidden = true; filtra(); }),
    stato.tipo && togli(TIPI[stato.tipo].nome, () => { stato.tipo = ''; filtra(); }),
    stato.marca && togli(stato.marca, () => { stato.marca = ''; filtra(); }),
    stato.sistema && togli(stato.sistema, () => { stato.sistema = ''; filtra(); }),
  ].filter(Boolean));
  $('#f-tipo').value = stato.tipo; $('#f-marca').value = stato.marca; $('#f-sistema').value = stato.sistema; $('#f-ordine').value = stato.ordine;
  // pagine
  const vai = (p) => { stato.pagina = p; disegnaClassifica(false); $('#classifica').scrollIntoView({ behavior: ridotto() ? 'auto' : 'smooth' }); };
  const nav = $('#pagine'); nav.replaceChildren(); nav.hidden = pagine < 2;
  if (pagine > 1) nav.append(
    el('button', { type: 'button', disabled: stato.pagina === 0, onclick: () => vai(stato.pagina - 1) }, 'Indietro'),
    el('span', {}, `Pagina ${n0(stato.pagina + 1)} di ${n0(pagine)}`),
    el('button', { type: 'button', disabled: stato.pagina === pagine - 1, onclick: () => vai(stato.pagina + 1) }, 'Avanti'));
}
function riempiFiltri() {
  const conta_ = (f) => { const m = new Map(); for (const r of D) m.set(f(r), (m.get(f(r)) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1]); };
  const contaSistemi = () => {                             // un processore conta sia per il sistema dell'epoca sia per quello di oggi
    const m = new Map();
    for (const r of D) for (const g of new Set([r.so.gruppo, (r.oggi || r.so).gruppo])) m.set(g, (m.get(g) || 0) + 1);
    return [...m].sort((a, b) => b[1] - a[1]);
  };
  const metti = (sel, vuota, voci) => sel.replaceChildren(el('option', { value: '' }, vuota), ...voci.map(([v, t]) => el('option', { value: v }, t)));
  metti($('#f-tipo'), 'Tutti', ORDINE_TIPI.map((k) => [k, TIPI[k].nome]));
  metti($('#f-marca'), 'Tutte', conta_((r) => r.m).map(([v, n]) => [v, `${v} (${n0(n)})`]));
  metti($('#f-sistema'), 'Tutti', contaSistemi().map(([v, n]) => [v, `${v} (${n0(n)})`]));
  for (const [id, campo] of [['#f-tipo', 'tipo'], ['#f-marca', 'marca'], ['#f-sistema', 'sistema']]) $(id).addEventListener('change', (e) => { stato[campo] = e.target.value; filtra(); mostraMigliore(); });
  $('#f-ordine').addEventListener('change', (e) => { stato.ordine = e.target.value; stato.pagina = 0; disegnaClassifica(true); });
  const peso = $('#peso'); let prossimo = 0;
  peso.addEventListener('input', () => {
    stato.peso = +peso.value; stato.pagina = 0; scriviPeso();
    cancelAnimationFrame(prossimo); prossimo = requestAnimationFrame(() => { pesa(); disegnaClassifica(true); disegnaConfronto(); breveOra = -1; mostraBreve(stato.cpu); if (palco && stato.vista === 'efficienza') disegnaAssi(); });
  });
}
function scriviPeso() {
  const p = stato.peso; $('#peso').value = p; $('#peso').style.setProperty('--v', p / 100);
  $('#peso-testo').textContent = p === 100 ? 'Solo potenza' : p === 0 ? 'Solo efficienza' : `${p}% potenza, ${100 - p}% efficienza`;
}

// ---------------------------------------------------------------- schermata del chip
const dialogo = $('#scheda');
let dopoChiusura = null, apertaDa = 0;
function naviga(i) {
  try { history[stato.aperta >= 0 ? 'replaceState' : 'pushState']({ scheda: true }, '', `#${D[i].slug}`); } catch { location.hash = D[i].slug; }
  apri(i);
}
function bersaglio() {
  const c = $('#s-chip').getBoundingClientRect(), largo = c.width > 640;
  if (largo) return { x: c.left + c.width / 2, y: c.top + c.height / 2 - 8, lato: Math.min(c.width * 0.6, c.height * 0.66, 640) };
  const sopra = 36, sotto = 74, alto = c.height - sopra - sotto;      // posto per la nota e per tre righe di nomi
  return { x: c.left + c.width / 2, y: c.top + sopra + alto / 2, lato: Math.min(c.width * 0.74, alto) };
}
function apri(i) {
  fermaTour();
  const gia = stato.aperta >= 0;
  stato.aperta = i; apertaDa = performance.now(); scegli(i);
  riempiScheda(D[i], gia);
  if (!gia) {
    clearTimeout(dopoChiusura);
    const s = $('.scena').getBoundingClientRect(), inVista = s.bottom > innerHeight * 0.4;
    document.documentElement.classList.add('bloccata');
    dialogo.classList.remove('esce'); dialogo.showModal(); dialogo.scrollTo(0, 0); $('#s-pannello').scrollTop = 0;
    if (palco) {
      const box = $('#palco'), f = $('#finestra').getBoundingClientRect();
      if (!box.classList.contains('pieno')) {
        box.classList.add('pieno'); box.classList.toggle('sfuma', !inVista);
        palco.sposta(s.left, inVista ? s.top : s.top + innerHeight / 2 - (f.top + f.height / 2), innerWidth, innerHeight);
      }
      palco.lenteVisibile(false); palco.punta(null);
      palco.apri(i, bersaglio(), !inVista);
    }
  } else if (palco) palco.apri(i, bersaglio(), false);
  disegnaFili(D[i]);
}
function chiudi() {
  if (stato.aperta < 0) return;
  stato.aperta = -1; dialogo.classList.add('esce'); $('#s-etichette').replaceChildren(); $('#s-fili').replaceChildren();
  if (palco) palco.chiudi();
  const box = $('#palco'), tempo = ridotto() ? 0 : 1060;
  if (box.classList.contains('sfuma')) box.classList.add('via');
  setTimeout(() => { if (stato.aperta < 0) dialogo.close(); }, ridotto() ? 0 : 380);
  dopoChiusura = setTimeout(() => {
    box.classList.remove('pieno', 'sfuma', 'via'); document.documentElement.classList.remove('bloccata');
    if (palco) { altezzaPalco(); palco.lenteVisibile(true); palco.misura(); disegnaAssi(); }
  }, tempo);
}
function esci() {
  if (history.state && history.state.scheda) { try { history.back(); return; } catch { /* si chiude qui sotto */ } }
  try { history.replaceState(null, '', location.pathname + location.search); } catch { location.hash = ''; }
  chiudi();
}
function vicinoDi(i, passo) {                            // il precedente e il successivo nell'ordine della classifica
  const lista = listaOrdinata.length > 1 && listaOrdinata.includes(D[i]) ? listaOrdinata : D;
  const k = lista.indexOf(D[i]); return lista[(k + passo + lista.length) % lista.length].i;
}

function fatti(r) {
  const n = testoCore(r);
  return [
    ['Core', `${quantiCore(r)}${quantiThread(r) ? `, ${quantiThread(r)}` : ''}`, n],
    ['Anno di uscita', anno(r), r.yf ? 'data indicativa' : ''],
    ['Architettura', r.a, r.u],
    ['Tipo', tipoLungo(r), r.k2 ? `adatto anche a: ${TIPI[r.k2].nome.toLowerCase()}` : ''],
    ['Frequenza', frequenza(r), ''],
    ['Consumo (TDP)', r.w ? `${circa(r.wf)}${watt(r.w)} W` : '', [r.wf ? 'valore stimato' : '', r.wt ? `fino a ${watt(r.wt)} W sotto sforzo` : ''].filter(Boolean).join(', ')],
    ['Processo produttivo', r.nm || '', ''],
    ['Cache', r.l ? `${numero.format(r.l)} MB` : '', ''],
    ['Socket', r.s || '', ''],
    ['Grafica integrata', r.gpu || '', ''],
    ['Montato su', r.d || '', ''],
  ].filter(([, v]) => v);
}
function notaWindows(r) {
  if (!r.a.startsWith('x86') && !r.o.startsWith('woa')) return null;
  if (r.k === 's' || ['Sistemi storici', 'Windows XP'].includes(r.so.gruppo) || r.o === 'console') return null;
  return r.w11 === 1 ? 'È negli elenchi Microsoft dei processori supportati da Windows 11.' : r.w11 === 2 ? 'Non compare negli elenchi Microsoft consultati, ma ha i requisiti di Windows 11.' : 'Non è tra i processori supportati da Windows 11.';
}
const alternative = (s) => (s.alt.length ? el('p', { class: 'so-alt' }, el('b', {}, 'In alternativa: '), s.alt.join('; '), '.') : null);
function riempiScheda(r, muovi) {
  const { so, oggi } = r, corpo = $('#s-corpo');
  // "più potente dell'81%", "più potente dell'8%", "più potente del 72%"
  const quota = (v, x, piu, primo, ultimo) => {
    const p = Math.round(sotto(v, x) / D.length * 100);
    return x >= v[v.length - 1] ? primo : p < 1 ? ultimo : p > 99 ? `${piu} di quasi tutti i processori in archivio` : `${piu} ${/^(8|11$)/.test(p) ? 'dell’' : 'del '}${p}% dei processori in archivio`;
  };
  const metrica = (nome, v, frase, stima) => {
    const num = el('b', {}, '0'); setTimeout(() => conta(num, v, { ms: 1300, testo: (x) => circa(stima) + n0(x) }), ridotto() ? 0 : muovi ? 200 : 900);
    return el('div', { class: 'm-voce' }, el('div', { class: 'm-capo' }, el('h3', {}, nome), num), el('span', { class: 'm-barra' }, el('i', { style: `--v:${v / 100}` })), el('p', {}, frase));
  };
  const punti = el('b', { class: 'm-grande' }, '0');
  setTimeout(() => conta(punti, r.S, { ms: 1500, testo: (x) => circa(r.pf) + n0(x) }), ridotto() ? 0 : muovi ? 200 : 900);
  const posto = D.length - sotto(ordinati.S, r.S + 0.0001) + 1;
  const simili = D.filter((x) => x !== r && x.k === r.k && x.f === r.f && Math.abs(x.y - r.y) <= 2 && Math.abs(x.p - r.p) <= 4)
    .sort((a, b) => (a.m === r.m) - (b.m === r.m) || a.pf - b.pf || Math.abs(a.p - r.p) - Math.abs(b.p - r.p)).slice(0, 4);
  const w11 = notaWindows(r);
  corpo.replaceChildren(...[
    el('h2', { id: 's-nome', tabindex: '-1' }, r.n),
    el('p', { class: 's-sotto' }, `${tipoLungo(r)}, ${r.yf ? 'uscito intorno al' : 'uscito nel'} ${r.y}`),
    el('section', { class: 's-punti', 'aria-label': 'Punteggi' },
      el('div', { class: 'm-totale' }, punti, el('div', {}, el('h3', {}, giudizio(r.S)), el('p', {}, `Punteggio su 100, ${n0(posto)}º su ${n0(D.length)}`))),
      metrica('Potenza', r.p, r.P <= 0 ? 'Sotto lo zero della scala, come tutti i chip fino al 2000 circa' : quota(ordinati.P, r.P, 'Più potente', 'Il più potente in archivio', 'Tra i meno potenti in archivio'), r.pf),
      metrica('Efficienza', r.E, quota(ordinati.E, r.E, 'Per watt rende più', 'Nessuno in archivio rende di più per watt', 'Tra i meno efficienti in archivio'), r.wf || r.pf)),
    el('section', { class: 's-sistema' }, el('h3', {}, 'Sistema operativo consigliato'), el('p', { class: 'so-nome' }, so.nome), el('p', {}, so.perche),
      alternative(so),
      oggi ? el('div', { class: 'so-oggi' }, el('h3', {}, 'Per usarlo oggi'), el('p', { class: 'so-nome2' }, oggi.nome), el('p', {}, oggi.perche), alternative(oggi)) : null,
      w11 ? el('p', { class: 'so-w11' }, w11) : null),
    el('dl', { class: 's-fatti' }, fatti(r).map(([t, v, n]) => el('div', {}, el('dt', {}, t), el('dd', {}, v, n ? el('small', {}, n) : null)))),
    r.pf ? el('p', { class: 's-stima' }, 'Il segno ≈ indica una stima: per questo modello non c’è una misura affidabile, quindi la potenza è calcolata da core, frequenza e architettura.') : null,
    el('div', { class: 's-azioni' }, el('button', { type: 'button', class: 'tasto', onclick: () => {
      stato.a = r.i; stato.b = simili.length ? simili[0].i : perNome.get(r.n === INIZIALE ? 'Intel Core Ultra 9 285K' : INIZIALE);
      esci(); setTimeout(() => { disegnaConfronto(); $('#confronto').scrollIntoView({ behavior: ridotto() ? 'auto' : 'smooth' }); }, ridotto() ? 0 : 1120);
    } }, 'Confronta con un altro')),
    simili.length ? el('section', { class: 's-simili' }, el('h3', {}, 'Dello stesso livello'), el('ul', {}, simili.map((x) => el('li', {}, el('a', { href: `#${x.slug}`, onclick: (e) => { e.preventDefault(); naviga(x.i); } }, mini(x, 44), el('span', {}, el('b', {}, x.n), el('small', {}, `${quantiCore(x)}, ${x.y}, potenza ${circa(x.pf)}${n0(x.p)}`))))))) : null].filter(Boolean));
  if (muovi && !ridotto()) corpo.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.2,.8,.2,1)' });
  if (muovi) { $('#s-pannello').scrollTop = 0; dialogo.scrollTo({ top: 0, behavior: ridotto() ? 'auto' : 'smooth' }); }
}

// Le etichette sulla pianta: una per ogni gruppo di blocchi che i dati descrivono
function disegnaFili(r, subito = false) {
  const fili = $('#s-fili'), box = $('#s-etichette'), c = $('#s-chip').getBoundingClientRect(), t = bersaglio(), ns = 'http://www.w3.org/2000/svg';
  fili.replaceChildren(); box.replaceChildren(); fili.classList.toggle('subito', subito); box.classList.toggle('subito', subito);
  const b = pianta(r), n = contaCore(r), quali = [];
  const chiplet = coreColChiplet(r) ? Math.max(1, new Set(b.filter((x) => x.k === 'C').map((x) => `${x.x}|${x.y}`)).size) : 0;
  const storico = b.some((x) => x.k === 'U');
  if (storico) quali.push(['M', 'Controllo'], ['R', 'Registri'], ['U', 'Calcolo']);
  else {
    if (n.P) quali.push(['P', n.E || n.L ? `${n.P} core grandi` : quantiCore(r)]);
    if (n.E) quali.push(['E', `${n.E} core efficienti`]);
    if (n.L) quali.push(['L', `${n.L} core a basso consumo`]);
    if (r.l) quali.push(['C', `${numero.format(r.l)} MB di cache`]);
    if (b.some((x) => x.k === 'G') && r.gpu) quali.push(['G', r.gpu.length > 26 ? 'Grafica integrata' : r.gpu]);
    if (chiplet > 1) quali.push(['S', `${chiplet} chiplet di calcolo`]);
    else if (b.some((x) => x.k === 'I')) quali.push(['I', 'Memoria e porte']);
  }
  const inRiga = c.width <= 640;                         // poco spazio ai lati: i nomi vanno in fila sotto il chip
  box.classList.toggle('in-riga', inRiga); box.style.top = '';
  if (inRiga) {
    box.append(...quali.map(([, testo]) => el('span', {}, testo)));
    box.style.top = `${Math.min(t.y - c.top + t.lato / 2 + 8, c.height - box.offsetHeight - 4)}px`;
    return;
  }
  const x0 = t.x - c.left - t.lato / 2, y0 = t.y - c.top - t.lato / 2;
  const voci = quali.map(([k, testo]) => {
    const g = b.filter((x) => x.k === k), sinistra = g.reduce((m, x) => (x.x < m.x || (x.x === m.x && x.y < m.y) ? x : m)), destra = g.reduce((m, x) => (x.x + x.w > m.x + m.w + 1e-6 || (Math.abs(x.x + x.w - m.x - m.w) < 1e-6 && x.y < m.y) ? x : m));
    return { k, testo, sinistra, destra };
  });
  const lati = [[], []];
  for (const v of voci) { const preferita = v.k === 'G' || v.k === 'E' || v.k === 'L' || v.k === 'R' ? 1 : v.k === 'P' || v.k === 'M' ? 0 : lati[0].length <= lati[1].length ? 0 : 1; lati[preferita].push(v); }
  lati.forEach((gruppo, destro) => {
    const punti = gruppo.map((v) => { const q = destro ? v.destra : v.sinistra; return { ...v, px: x0 + t.lato * (destro ? q.x + q.w - Math.min(q.w * 0.35, 0.05) : q.x + Math.min(q.w * 0.35, 0.05)), py: y0 + t.lato * (q.y + q.h / 2) }; }).sort((p, q) => p.py - q.py);
    let ultimo = -99;
    punti.forEach((v, k) => {
      const y = Math.max(v.py, ultimo + 58); ultimo = y;
      const xe = destro ? x0 + t.lato + 22 : x0 - 22, ritardo = 1.45 + k * 0.14 + destro * 0.07;
      const linea = document.createElementNS(ns, 'path'), punto = document.createElementNS(ns, 'circle');
      linea.setAttribute('d', `M${xe} ${y}H${destro ? xe - 12 : xe + 12}L${v.px} ${v.py}`); linea.setAttribute('pathLength', '1'); linea.style.animationDelay = `${ritardo}s`;
      punto.setAttribute('cx', v.px); punto.setAttribute('cy', v.py); punto.setAttribute('r', '4'); punto.style.animationDelay = `${ritardo + 0.25}s`;
      fili.append(linea, punto);
      box.append(el('span', { style: `top:${y}px;${destro ? `left:${xe + 8}px` : `right:${c.width - xe + 8}px`};max-width:${Math.max(70, (c.width - t.lato) / 2 - 42)}px;animation-delay:${ritardo + 0.1}s`, class: destro ? 'a-destra' : 'a-sinistra' }, v.testo));
    });
  });
}

// ---------------------------------------------------------------- confronto
function ritratto(tela, r) {
  tela.width = tela.height = 440;
  tela.getContext('2d').drawImage(illumina(dipingiPianta(r, pianta(r), 440), r), 0, 0);
}

let sfida = null;
function disegnaConfronto() {
  const box = $('#sfida');
  if (!sfida) {
    sfida = {};
    for (const lato of ['a', 'b']) {
      const campo = el('input', { type: 'text', id: `cf-${lato}`, role: 'combobox', 'aria-expanded': 'false', 'aria-controls': `cf-${lato}-elenco`, 'aria-autocomplete': 'list', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false' });
      const lista = el('ul', { id: `cf-${lato}-elenco`, role: 'listbox', 'aria-label': 'Processori' }), tenda = el('div', { class: 'elenco', hidden: true }, lista);
      const tela = el('canvas', { class: 'ritratto', role: 'img' });
      const pezzo = el('div', { class: `cf cf-${lato}` }, el('div', { class: 'cf-campo' }, el('label', { for: `cf-${lato}` }, lato === 'a' ? 'Primo processore' : 'Secondo processore'), campo, tenda), tela);
      sfida[lato] = { campo, tela, pezzo, ora: -1 };
      tendina({ campo, tenda, lista, cerca: (t) => {
        const q = cerca(t === D[stato[lato]].n ? '' : t); let v = q.indici;
        if (q.vuota) v = NOTI_CONFRONTO.map((n) => perNome.get(n)).filter((i) => i !== undefined);
        else { if (!v.length) { const c = correggi(t); if (c) v = cerca(c).indici; } const voti = q.voti; v = [...v].sort((x, y) => ((voti && voti.get(y)) || 0) - ((voti && voti.get(x)) || 0) || D[x].pf - D[y].pf || D[y].S - D[x].S); }
        return v.slice(0, 7);
      }, scelto: (i) => { stato[lato] = i; campo.value = D[i].n; campo.blur(); disegnaConfronto(); }, chiusa: () => { campo.value = D[stato[lato]].n; } });
      campo.addEventListener('focus', () => campo.select());
    }
    sfida.tabella = el('div', { class: 'cf-tabella' });
    box.replaceChildren(sfida.a.pezzo, sfida.tabella, sfida.b.pezzo);
  }
  const A = D[stato.a], B = D[stato.b]; if (!A || !B) return;
  for (const [lato, r] of [['a', A], ['b', B]]) {
    const s = sfida[lato]; if (document.activeElement !== s.campo) s.campo.value = r.n;
    if (s.ora !== r.i) { s.ora = r.i; s.tela.setAttribute('aria-label', `Schema di ${r.n}`); ritratto(s.tela, r); if (!ridotto()) s.tela.animate([{ opacity: 0, transform: 'scale(.92)' }, { opacity: 1, transform: 'none' }], { duration: 520, easing: 'cubic-bezier(.2,.8,.2,1)' }); }
  }
  const barre = [['Punteggio', A.S, B.S, A.pf, B.pf], ['Potenza', A.p, B.p, A.pf, B.pf], ['Efficienza', A.E, B.E, A.wf || A.pf, B.wf || B.pf]];
  const righe = [['Core e thread', (r) => `${r.c} / ${r.t || r.c}`], ['Anno', anno], ['Architettura', architettura], ['Tipo', tipoLungo], ['Frequenza', (r) => frequenza(r) || 'non nota'], ['Consumo', (r) => (r.w ? `${circa(r.wf)}${watt(r.w)} W` : 'non noto')], ['Processo', (r) => r.nm || 'non noto'], ['Sistema consigliato', (r) => r.so.nome], ['Per usarlo oggi', (r) => (r.oggi || r.so).nome]];
  if (!sfida.barre) {
    sfida.barre = barre.map(([nome]) => {
      const nodo = el('div', { class: 'cf-barra' }, el('b', {}), el('span', { class: 'cf-tratto cf-sx' }, el('i')), el('span', { class: 'cf-nome' }, nome), el('span', { class: 'cf-tratto cf-dx' }, el('i')), el('b', {}));
      return nodo;
    });
    sfida.righe = el('dl', { class: 'cf-righe' });
    sfida.tabella.replaceChildren(...sfida.barre, sfida.righe);
  }
  barre.forEach(([, x, y, sx, sy], k) => {
    const n = sfida.barre[k]; n.children[0].textContent = circa(sx) + n0(x); n.children[4].textContent = circa(sy) + n0(y);
    n.children[1].firstChild.style.setProperty('--v', x / 100); n.children[3].firstChild.style.setProperty('--v', y / 100);
    n.children[0].className = Math.round(x) >= Math.round(y) ? 'vince' : ''; n.children[4].className = Math.round(y) >= Math.round(x) ? 'vince' : '';
  });
  sfida.righe.replaceChildren(...righe.map(([nome, f]) => el('div', {}, el('dd', {}, f(A)), el('dt', {}, nome), el('dd', {}, f(B)))));
  $('#verdetto').textContent = verdetto(A, B);
}
const NOTI_CONFRONTO = ['AMD Ryzen 7 9800X3D', 'Intel Core Ultra 9 285K', 'Apple M4 Max (16 core)', 'Intel Core i7-2600K', 'AMD Ryzen 5 5600X', 'Intel N100', 'Qualcomm Snapdragon 8 Elite'];
function verdetto(A, B) {
  if (A === B) return 'Sono lo stesso processore: scegline un altro da uno dei due lati.';
  const a = marcaCorta(A), b = marcaCorta(B), d = A.P - B.P, volte = 2 ** (Math.abs(d) / 10);
  const [forte, debole] = d >= 0 ? [a, b] : [b, a];
  const f = volte < 1.05 ? `${a} e ${b} hanno la stessa potenza` : volte < 2 ? `${forte} è più potente di ${debole} del ${n0((volte - 1) * 100)}%` : `${forte} è ${volte < 10 ? unDecimale.format(volte) : n0(volte)} volte più potente di ${debole}`;
  const e = A.E - B.E;
  if (Math.abs(e) < 2) return `${f}. Per watt si equivalgono.`;
  const parco = e > 0 ? a : b;
  return volte >= 1.05 && parco === forte ? `${f}, e rende di più anche per watt.` : `${f}${volte < 1.05 ? ', ma' : ', ma per watt'} ${parco} rende di più${volte < 1.05 ? ' per watt' : ''}.`;
}

// ---------------------------------------------------------------- metodo
const SCALA = ['Intel Pentium III 1.00 GHz', 'Intel Pentium 4 3.00 GHz', 'Intel Core 2 Duo E8400', 'Broadcom BCM2712 (Raspberry Pi 5)', 'Intel Core i7-2600', 'Intel Core i5-12400', 'AMD Ryzen 7 9800X3D', 'AMD Ryzen 9 9950X', 'AMD Ryzen Threadripper PRO 9995WX'];
function disegnaMetodo() {
  $('#scala').replaceChildren(el('div', { class: 'scala-riga' }, Array.from({ length: 11 }, (_, k) => el('i', { style: `--x:${k / 10}` }, el('span', {}, String(k * 10))))),
    el('ul', {}, SCALA.map((n) => D[perNome.get(n)]).filter(Boolean).map((r, k) => el('li', { style: `--x:${r.p / 100}`, class: k % 2 ? 'sotto-riga' : '' }, el('a', { href: `#${r.slug}`, onclick: (e) => { e.preventDefault(); naviga(r.i); } }, marcaCorta(r).replace(/ \(Raspberry Pi 5\)/, '').replace('BCM2712', 'Raspberry Pi 5').replace(' 1.00 GHz', ' 1\u00a0GHz').replace(' 3.00 GHz', ' 3\u00a0GHz').replace('Ryzen Threadripper', 'Threadripper'), el('small', {}, String(r.y)))))));
  const stimati = D.filter((r) => r.pf).length;
  $('#nota-stime').textContent = `Per ${n0(stimati)} processori su ${n0(D.length)} manca una misura affidabile: la potenza è calcolata da core, frequenza e architettura, e porta il segno ≈. Sui modelli noti l’errore tipico è di circa un punto. Le schede dei chip ARM e storici contengono anche consumi e date indicative.`;
}

// ---------------------------------------------------------------- avvio
let tour = null;
function fermaTour() { if (!tour) return; clearTimeout(tour); tour = null; }
function iniziaTour() {
  const tappe = TAPPE.map((n) => perNome.get(n)).filter((i) => i !== undefined);
  if (ridotto() || !palco) return;
  let k = 0; scegli(tappe[0]);
  const passo = () => { k++; if (k >= tappe.length) { tour = null; return; } scegli(tappe[k]); tour = setTimeout(passo, 2300); };
  tour = setTimeout(passo, 3600);
  for (const e of ['keydown', 'wheel', 'touchstart']) addEventListener(e, fermaTour, { once: true, passive: true });
}

function instrada() {
  let h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch { /* indirizzo malformato */ }
  const i = perSlug.get(h);
  if (i !== undefined) { if (stato.aperta !== i) apri(i); } else if (stato.aperta >= 0) chiudi();
}

async function avvia() {
  scriviPeso();
  for (const piatto of [false, true]) {                 // se la grafica 3D non parte si disegna in piano
    try { palco = creaPalco({ tela: $('#tela'), finestra: $('#finestra'), ridotto, suQuadro, piatto }); break; }
    catch (e) { console.warn('Wafer in 3D non disponibile', e); $('#tela').replaceWith($('#tela').cloneNode()); }
  }
  if (palco) palco.misura();
  try { D = await carica((n) => { if (n && stato.vista === 'wafer') $('#didascalia').textContent = `Carico i processori: ${n0(n)}`; }); }
  catch (e) { $('#didascalia').textContent = 'Non riesco a caricare i dati. Ricarica la pagina per riprovare.'; console.error(e); return; }
  D.forEach((r) => { r.s1c = r.S; });                   // S nel file è l'indice del core singolo
  prepara();
  $('#totale').textContent = n0(D.length);
  riempiFiltri();
  if (palco) {
    palco.dati(D); const v = stato.vista; stato.vista = 'wafer'; if (v !== 'wafer') cambiaVista(v);
    disegnaAssi(); ascoltaPalco(); palco.appari();
  }
  $('#didascalia').textContent = DIDASCALIE[stato.vista]();
  if (stato.a < 0) { stato.a = perNome.get(INIZIALE); stato.b = perNome.get('Intel Core Ultra 9 285K'); }
  $('#cerca').value = stato.q; $('#svuota').hidden = !stato.q;
  filtra({ pagina: stato.pagina });
  scegli(stato.cpu >= 0 ? stato.cpu : perNome.get(INIZIALE));
  disegnaConfronto(); disegnaMetodo();
  if (stato.aperta >= 0) stato.aperta = -1;
  const conScheda = perSlug.has(location.hash.slice(1));
  instrada();
  if (!conScheda && !location.hash) iniziaTour();

  // ricerca principale
  const campo = $('#cerca'), nota = $('#cerca-nota'), pulsante = $('#cerca-tutti');
  const principale = tendina({ campo, tenda: $('#cerca-tenda'), lista: $('#cerca-elenco'),
    cerca: (t) => {
      if (t !== stato.q || stato.q === '') { stato.q = t; $('#svuota').hidden = !t; filtra(); }
      const n = filtrati.length;
      if (trovati.vuota) { nota.textContent = 'Qualche idea per iniziare'; pulsante.hidden = true; return ['Intel Core i7-2600', 'Apple M4 Max (16 core)', 'Qualcomm Snapdragon 8 Elite', 'AMD Custom APU 0405 (Steam Deck)', 'AMD EPYC 9965'].map((x) => perNome.get(x)).filter((i) => i !== undefined); }
      nota.textContent = !n ? (trovati.indici.length ? 'Nessun risultato con questo filtro sul tipo' : 'Nessun processore trovato. Prova con la sigla del modello, per esempio “5600X”.') : corretta ? `Nessun risultato esatto, ecco “${corretta}”` : `${n0(n)} ${n === 1 ? 'risultato' : 'risultati'}`;
      $('#annuncio').textContent = nota.textContent;
      pulsante.hidden = n <= 7; pulsante.textContent = `Vedi tutti i ${n0(n)} risultati`;
      return migliori(7);
    },
    scelto: (i) => { fermaTour(); campo.blur(); naviga(i); }, sopra: (i) => { fermaTour(); if (palco) palco.riposa(i); mostraBreve(i); }, primo: (i) => { fermaTour(); scegli(i); }, chiusa: () => scegli(stato.cpu) });
  pulsante.addEventListener('click', () => { principale.chiudi(); $('#classifica').scrollIntoView({ behavior: ridotto() ? 'auto' : 'smooth' }); });
  $('#svuota').addEventListener('click', () => { campo.value = ''; stato.q = ''; $('#svuota').hidden = true; filtra(); campo.focus(); });
  const vaiCerca = () => { scrollTo({ top: 0, behavior: ridotto() ? 'auto' : 'smooth' }); campo.focus({ preventScroll: true }); };
  $('#vai-cerca').addEventListener('click', vaiCerca);
  $('#viste').addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) { fermaTour(); cambiaVista(b.dataset.vista); } });

  // schermata del chip
  $('#s-chiudi').addEventListener('click', esci);
  $('#s-prima').addEventListener('click', () => naviga(vicinoDi(stato.aperta, -1)));
  $('#s-dopo').addEventListener('click', () => naviga(vicinoDi(stato.aperta, 1)));
  dialogo.addEventListener('cancel', (e) => { e.preventDefault(); esci(); });
  $('#s-chip').addEventListener('click', (e) => { if (!palco) return; const i = palco.sottoZoom(e.clientX, e.clientY); if (i >= 0 && i !== stato.aperta) naviga(i); });
  dialogo.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') naviga(vicinoDi(stato.aperta, -1)); if (e.key === 'ArrowRight') naviga(vicinoDi(stato.aperta, 1)); });
  addEventListener('keydown', (e) => { if (e.key === '/' && !dialogo.open && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); vaiCerca(); } });
  addEventListener('hashchange', instrada); addEventListener('popstate', instrada);

  // finestra e visibilità
  let attesaMisura = 0, largoPrima = innerWidth;
  const rimisura = () => { cancelAnimationFrame(attesaMisura); attesaMisura = requestAnimationFrame(() => {
    if (!palco) return;
    if (innerWidth !== largoPrima) { largoPrima = innerWidth; $('#breve').style.minHeight = ''; }
    altezzaPalco();
    if (palco.misura()) { disegnaAssi(); ultimaLente = ''; }
    if (stato.aperta >= 0) { palco.ridisponi(bersaglio()); disegnaFili(D[stato.aperta], performance.now() - apertaDa > 2500); }
  }); };
  new ResizeObserver(rimisura).observe($('.scena')); addEventListener('resize', rimisura);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(rimisura);
  new IntersectionObserver(([v]) => { if (palco) palco.attivo(v.isIntersecting || stato.aperta >= 0 || $('#palco').classList.contains('pieno')); }).observe($('.scena'));
}

avvia();
