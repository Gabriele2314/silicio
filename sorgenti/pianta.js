// La pianta di un chip, ricavata dai suoi dati: core, cache, grafica, chiplet.
// È uno schema, non una foto: le proporzioni sono verosimili, non misurate.
//
// Un blocco è { x, y, w, h, k, i } in un quadrato di lato 1. Tipi (k):
//   P core grande   E core efficiente   L core a basso consumo   C cache   G grafica
//   I memoria e porte   A altro (moduli non descritti dai dati)   S supporto (sotto i chiplet)
//   R registri   M controllo   U calcolo (questi tre solo nei chip storici)

// ---------------------------------------------------------------- colore
// Lo spettro visibile, da una lunghezza d'onda in nanometri a rosso, verde e blu (0-1).
const campana = (x, centro, largo) => Math.exp(-((x - centro) ** 2) / (2 * largo * largo));
function spettro(nm) {
  return [
    campana(nm, 604, 52) + 0.5 * campana(nm, 425, 26),
    campana(nm, 543, 47) * 0.94,
    campana(nm, 458, 37) * 1.05,
  ];
}
// Un reticolo rimanda più ordini insieme: colori puri in basso, pastello in alto.
const SPETTRO_MAX = 3200;
function arcobaleno(w) {
  const c = [0, 0, 0];
  for (let n = 1; n <= 7; n++) {
    const s = spettro(w / n), forza = 1 / n ** 0.55;
    for (let k = 0; k < 3; k++) c[k] += s[k] * forza;
  }
  return c;
}

// Una pellicola sottile colora il silicio secondo lo spessore: oro, magenta, blu, verde, poi di nuovo oro.
// Qui si somma davvero tutto lo spettro, con le curve dell'occhio umano (Wyman, 2013).
const PELLICOLA_MAX = 2400;
const TAVOLA_PELLICOLA = (() => {
  const g = (l, m, a, b) => Math.exp(-0.5 * ((l - m) / (l < m ? a : b)) ** 2), onde = [], n = 1024, out = [];
  let X0 = 0, Y0 = 0, Z0 = 0;
  for (let l = 380; l <= 740; l += 8) {
    const x = 1.056 * g(l, 599.8, 37.9, 31) + 0.362 * g(l, 442, 16, 26.7) - 0.065 * g(l, 501.1, 20.4, 26.2);
    const y = 0.821 * g(l, 568.8, 46.9, 40.5) + 0.286 * g(l, 530.9, 16.3, 31.1);
    const z = 1.217 * g(l, 437, 11.8, 36) + 0.681 * g(l, 459, 26, 13.8);
    onde.push([l, x, y, z]); X0 += x; Y0 += y; Z0 += z;
  }
  for (let i = 0; i < n; i++) {
    const d = (i + 0.5) / n * PELLICOLA_MAX; let X = 0, Y = 0, Z = 0;
    for (const [l, x, y, z] of onde) { const r = 0.5 + 0.5 * Math.cos(2 * Math.PI * d / l); X += r * x; Y += r * y; Z += r * z; }
    X *= 0.9505 / X0; Y /= Y0; Z *= 1.089 / Z0;
    out.push([3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z, 0.0557 * X - 0.204 * Y + 1.057 * Z]
      .map((v) => { const u = Math.min(1, Math.max(0, v)); return u <= 0.0031308 ? 12.92 * u : 1.055 * u ** (1 / 2.4) - 0.055; }));
  }
  return out;
})();
const pellicola = (nm) => TAVOLA_PELLICOLA[Math.min(1023, Math.max(0, (nm / PELLICOLA_MAX * 1024) | 0))];
// Lo spessore cresce dal centro al bordo del wafer, cioè con gli anni; ogni tipo di blocco lo sposta un poco.
const spessore = (quota, passo) => 560 + 760 * quota + 560 * (passo - 0.56);

// Numeri casuali ma sempre uguali per lo stesso processore
function dado(seme) {
  let a = seme >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function semeDi(testo) {
  let h = 2166136261;
  for (let i = 0; i < testo.length; i++) h = Math.imul(h ^ testo.charCodeAt(i), 16777619);
  return h >>> 0;
}

// ---------------------------------------------------------------- pianta
function contaCore(r) {
  const n = { P: 0, E: 0, L: 0 };
  if (r.cc) {
    for (const pezzo of r.cc.split('+')) {
      const m = /^(\d+)(P|E|LPE)$/.exec(pezzo.trim());
      if (m) n[m[2] === 'LPE' ? 'L' : m[2]] += +m[1];
    }
  }
  if (!n.P && !n.E) n.P = r.c;
  return n;
}

// Quanti core per chiplet: 0 se il chip è un pezzo unico
function coreColChiplet(r) {
  if (r.m !== 'AMD') return 0;
  if (/Naples|Whitehaven|Colfax/.test(r.u)) return 8;
  if (/Matisse|Vermeer|Raphael|Granite Ridge|Rome|Milan|Genoa|Castle Peak|Chagall|Storm Peak|Shimada|Dragon Range|Fire Range|Grado/.test(r.u)) return 8;
  if (/Bergamo|Siena|Sorano/.test(r.u)) return 16;
  if (/Turin/.test(r.u)) return r.c > 128 || /Dense/.test(r.u) ? 16 : 8;
  if (/Zen 6/.test(r.u)) return r.c > 96 ? 32 : 12;
  return 0;
}

// Divide un'area in una griglia di celle con un piccolo spazio
function griglia(out, x, y, w, h, colonne, righe, n, k, spazio) {
  const cw = w / colonne, ch = h / righe;
  for (let i = 0; i < n; i++) {
    const cx = i % colonne, cy = (i / colonne) | 0;
    out.push({ x: x + cx * cw + spazio / 2, y: y + cy * ch + spazio / 2, w: cw - spazio, h: ch - spazio, k, i });
  }
}
// La griglia più quadrata possibile per n celle in un'area w × h
function forma(n, w, h, lungo = 1) {
  let meglio = null;
  for (let c = 1; c <= n; c++) {
    const r = Math.ceil(n / c), lato = Math.log((w / c) / (h / r) / lungo);
    const costo = Math.abs(lato) + (c * r - n) * 0.12;
    if (!meglio || costo < meglio.costo) meglio = { c, r, costo };
  }
  return meglio;
}

function pianta(r) {
  const out = [];
  const n = contaCore(r);
  const totale = n.P + n.E + n.L;
  const conGrafica = !!r.gpu || r.k === 't';

  // ---- chip storici: niente cache, si vedono le unità di base
  if (r.c === 1 && r.y < 1989) {
    const d = dado(semeDi(r.n)), a = 0.36 + d() * 0.14, b = 0.42 + d() * 0.12;
    out.push({ x: 0.07, y: 0.08, w: a, h: b, k: 'M', i: 0 });
    out.push({ x: 0.07 + a + 0.02, y: 0.08, w: 0.84 - a, h: b * 0.62, k: 'R', i: 0 });
    out.push({ x: 0.07 + a + 0.02, y: 0.1 + b * 0.62, w: 0.84 - a, h: b * 0.38 - 0.02, k: 'I', i: 0 });
    out.push({ x: 0.07, y: 0.1 + b, w: 0.86, h: 0.82 - b, k: 'U', i: 0 });
    return out;
  }

  // ---- chiplet: più pezzi di silicio sullo stesso supporto
  const perChiplet = coreColChiplet(r);
  if (perChiplet) {
    const quanti = Math.max(1, Math.ceil(r.c / perChiplet));
    out.push({ x: 0.02, y: 0.02, w: 0.96, h: 0.96, k: 'S', i: 0 });
    const posti = [];
    if (/Naples|Whitehaven|Colfax/.test(r.u)) {
      const q = Math.max(2, quanti);
      for (let i = 0; i < q; i++) posti.push([0.09 + (i % 2) * 0.43, q > 2 ? 0.09 + (i >> 1) * 0.43 : 0.26, 0.39, q > 2 ? 0.39 : 0.48]);
    } else if (quanti <= 2) {
      out.push({ x: 0.12, y: 0.56, w: 0.76, h: 0.32, k: 'I', i: 0 });
      for (let i = 0; i < quanti; i++) posti.push([0.12 + i * 0.4, 0.12, 0.36, 0.37]);
    } else {
      out.push({ x: 0.41, y: 0.1, w: 0.18, h: 0.8, k: 'I', i: 0 });
      const lato = Math.ceil(quanti / 2), col = lato > 2 ? 2 : 1, rig = Math.ceil(lato / col);
      const pw = 0.33 / col, ph = 0.8 / rig;
      for (let i = 0; i < quanti; i++) {
        const destra = i % 2, j = i >> 1;
        posti.push([(destra ? 0.61 : 0.06) + (j % col) * pw + 0.006, 0.1 + ((j / col) | 0) * ph + 0.008, pw - 0.012, ph - 0.016]);
      }
    }
    let resto = r.c, indice = 0;
    for (const [x, y, w, h] of posti) {
      const qui = Math.min(resto, Math.ceil(r.c / posti.length)); resto -= qui;
      if (qui <= 0) break;
      const colonne = Math.ceil(qui / 2), alto = h * 0.36, sp = Math.min(0.012, w / colonne * 0.14);
      const orizz = w >= h;
      const inizio = out.length;
      if (orizz) {
        griglia(out, x, y, w, alto, colonne, 1, colonne, 'P', sp);
        griglia(out, x, y + h - alto, w, alto, colonne, 1, qui - colonne, 'P', sp);
        out.push({ x: x + sp / 2, y: y + alto + sp / 2, w: w - sp, h: h - 2 * alto - sp, k: 'C', i: 0 });
      } else {
        const largo = w * 0.36, spv = Math.min(0.012, h / colonne * 0.14);
        griglia(out, x, y, largo, h, 1, colonne, colonne, 'P', spv);
        griglia(out, x + w - largo, y, largo, h, 1, colonne, qui - colonne, 'P', spv);
        out.push({ x: x + largo + spv / 2, y: y + spv / 2, w: w - 2 * largo - spv, h: h - spv, k: 'C', i: 0 });
      }
      for (let b = inizio; b < out.length; b++) if (out[b].k === 'P') out[b].i = indice++;
    }
    return out;
  }

  // ---- pezzo unico
  let x0 = 0.045, x1 = 0.955, y0 = 0.045, y1 = 0.955;
  const memoriaDentro = r.y >= 2008 || r.k === 't' || r.k === 'e' || (r.m === 'AMD' && r.y >= 2003);
  if (memoriaDentro) {
    griglia(out, x0, y1 - 0.075, x1 - x0, 0.075, r.c > 16 ? 8 : 4, 1, r.c > 16 ? 8 : 4, 'I', 0.01);
    y1 -= 0.09;
  }
  if (r.k === 't') {                                   // SoC da telefono: metà del chip non è CPU
    out.push({ x: x0, y: y0, w: 0.4, h: 0.3, k: 'A', i: 0 });
    out.push({ x: x0 + 0.415, y: y0, w: 0.24, h: 0.3, k: 'A', i: 1 });
    out.push({ x: x0 + 0.67, y: y0, w: x1 - x0 - 0.67, h: 0.3, k: 'A', i: 2 });
    y0 += 0.315;
  }
  if (conGrafica) {
    const wg = r.k === 't' ? 0.32 : r.y >= 2013 ? 0.3 : 0.24;
    out.push({ x: x1 - wg, y: y0, w: wg, h: y1 - y0, k: 'G', i: 0 });
    x1 -= wg + 0.018;
  }

  // Molti core uguali: una maglia, con la cache divisa tra i core
  if (totale > 16 && !n.E) {
    const { c, r: righe } = forma(totale, x1 - x0, y1 - y0);
    const cw = (x1 - x0) / c, ch = (y1 - y0) / righe, sp = Math.min(cw, ch) * 0.1;
    for (let i = 0; i < totale; i++) {
      const x = x0 + (i % c) * cw + sp / 2, y = y0 + ((i / c) | 0) * ch + sp / 2, w = cw - sp, h = ch - sp;
      out.push({ x, y, w: w * 0.7, h, k: 'P', i });
      out.push({ x: x + w * 0.74, y, w: w * 0.26, h, k: 'C', i });
    }
    return out;
  }

  // I core piccoli stanno a destra di quelli grandi, a gruppi
  const area = n.P + 0.34 * n.E + 0.3 * n.L;
  const largoE = n.E + n.L ? Math.max(0.12, (x1 - x0) * (0.34 * n.E + 0.3 * n.L) / area) : 0;
  const mega = r.l || (r.y >= 1999 ? 0.5 : 0.1);
  const altaC = Math.min(0.36, 0.11 + 0.034 * Math.log2(1 + mega)) * (y1 - y0);
  const xp1 = n.P ? x1 - largoE - (largoE ? 0.014 : 0) : x0;
  if (n.P) {
    const w = xp1 - x0, h = y1 - y0;
    if (n.P <= 2) {
      const hc = h - altaC - 0.014;
      griglia(out, x0, y0, w, hc, n.P, 1, n.P, 'P', 0.012);
      out.push({ x: x0 + 0.006, y: y0 + hc + 0.014, w: w - 0.012, h: altaC, k: 'C', i: 0 });
    } else {
      const sopra = Math.ceil(n.P / 2), hc = (h - altaC) / 2;
      griglia(out, x0, y0, w, hc, sopra, 1, sopra, 'P', 0.012);
      griglia(out, x0, y1 - hc, w, hc, sopra, 1, n.P - sopra, 'P', 0.012);
      for (let b = out.length - (n.P - sopra); b < out.length; b++) out[b].i += sopra;
      out.push({ x: x0 + 0.006, y: y0 + hc + 0.004, w: w - 0.012, h: altaC - 0.008, k: 'C', i: 0 });
    }
  }
  if (largoE) {
    const xe = n.P ? x1 - largoE : x0, we = x1 - xe;
    const quotaL = n.L ? (n.E ? Math.max(0.16, n.L * 0.3 / (n.E * 0.34 + n.L * 0.3)) : 1) : 0;
    const he = (y1 - y0) * (1 - quotaL);
    if (n.E) { const f = forma(n.E, we, he); griglia(out, xe, y0, we, he, f.c, f.r, n.E, 'E', 0.01); }
    if (n.L) { const f = forma(n.L, we, y1 - y0 - he); griglia(out, xe, y0 + he, we, y1 - y0 - he, f.c, f.r, n.L, 'L', 0.012); }
  }
  return out;
}

// ---------------------------------------------------------------- miniature
// Il passo del reticolo decide la tinta di ogni tipo di blocco
const PASSO = { P: 0.62, E: 0.36, L: 0.22, C: 0.86, G: 0.74, I: 0.46, A: 0.54, S: 0.1, R: 0.8, M: 0.4, U: 0.64 };

function miniatura(tela, r, lato) {
  const dpr = Math.min(2, window.devicePixelRatio || 1), px = Math.round(lato * dpr);
  tela.width = tela.height = px;
  const g = tela.getContext('2d');
  g.fillStyle = '#17131f';
  g.fillRect(0, 0, px, px);
  const d = dado(semeDi(r.n));
  for (const b of pianta(r)) {
    if (b.k === 'S') { g.fillStyle = '#2c2437'; g.fillRect(b.x * px, b.y * px, b.w * px, b.h * px); continue; }
    const c = pellicola(spessore(r.q || 0, PASSO[b.k]) + (b.x + b.y - 1) * 46 + (d() - 0.5) * 12);
    g.fillStyle = `rgb(${c.map((v) => Math.round(255 * Math.min(1, 0.08 + 0.92 * v))).join()})`;
    const x = Math.round(b.x * px), y = Math.round(b.y * px), w = Math.round((b.x + b.w) * px) - x, h = Math.round((b.y + b.h) * px) - y;
    g.fillRect(x, y, Math.max(1, w > 3 ? w - 1 : w), Math.max(1, h > 3 ? h - 1 : h));    // un filo di buio tra i blocchi
  }
}

// ---------------------------------------------------------------- texture per lo zoom
// Rosso = passo del reticolo, verde = rilievo, blu = momento di accensione.
function dividi(x, y, w, h, livello, d, foglia) {
  if (livello <= 0 || Math.max(w, h) < 0.09) { foglia(x, y, w, h); return; }
  const t = 0.34 + d() * 0.32;
  if (w > h) { dividi(x, y, w * t, h, livello - 1, d, foglia); dividi(x + w * t, y, w * (1 - t), h, livello - 1, d, foglia); }
  else { dividi(x, y, w, h * t, livello - 1, d, foglia); dividi(x, y + h * t, w, h * (1 - t), livello - 1, d, foglia); }
}

function timbro(k, w, h, seme) {                       // disegna un blocco una volta sola, poi si ripete
  const tela = document.createElement('canvas');
  tela.width = Math.max(2, Math.round(w)); tela.height = Math.max(2, Math.round(h));
  const g = tela.getContext('2d', { willReadFrequently: false }), d = dado(seme);
  const W = tela.width, H = tela.height, base = PASSO[k];
  g.fillStyle = `rgb(${Math.round(base * 255)},74,0)`; g.fillRect(0, 0, W, H);
  const profondo = Math.min(W, H) < 26 ? 0 : Math.min(W, H) < 60 ? 2 : k === 'C' ? 3 : 4;
  const memoria = k === 'C' || k === 'R';
  dividi(0, 0, 1, 1, profondo, d, (x, y, w1, h1) => {
    const passo = Math.min(1, Math.max(0, base + (d() - 0.5) * 0.3)), luce = 0.56 + d() * 0.34;
    const X = x * W + 1, Y = y * H + 1, LW = w1 * W - 2, LH = h1 * H - 2;
    if (LW < 1 || LH < 1) return;
    const rosso = Math.round(passo * 255), verde = Math.round(luce * 255);
    g.fillStyle = `rgb(${rosso},${verde},0)`; g.fillRect(X, Y, LW, LH);
    if (Math.min(LW, LH) < 7) return;
    if (memoria || d() < 0.38) {                       // memoria: righe fitte e regolari
      g.fillStyle = `rgba(${rosso},${Math.round(verde * 0.42)},0,.75)`;
      const orizz = d() < 0.5, p = 3 + ((d() * 3) | 0);
      if (orizz) for (let q = Y + p; q < Y + LH - 1; q += p) g.fillRect(X + 1, q, LW - 2, 1);
      else for (let q = X + p; q < X + LW - 1; q += p) g.fillRect(q, Y + 1, 1, LH - 2);
      g.fillStyle = `rgba(${rosso},${Math.round(verde * 0.3)},0,.9)`;
      if (orizz) g.fillRect(X + LW * 0.5 - 1, Y, 2, LH); else g.fillRect(X, Y + LH * 0.5 - 1, LW, 2);
    } else {                                           // logica: grana irregolare
      const grani = Math.min(900, (LW * LH) / 14);
      for (let q = 0; q < grani; q++) {
        const v = Math.round(verde * (0.55 + d() * 0.75));
        g.fillStyle = `rgba(${Math.round(Math.min(255, rosso * (0.92 + d() * 0.16)))},${Math.min(255, v)},0,.6)`;
        g.fillRect(X + d() * (LW - 2), Y + d() * (LH - 2), 1 + d() * 3, 1 + d() * 1.6);
      }
    }
  });
  return tela;
}

function dipingiPianta(r, blocchi, lato) {
  const tela = document.createElement('canvas');
  tela.width = tela.height = lato;
  const g = tela.getContext('2d', { willReadFrequently: true });
  const seme = semeDi(r.n), d = dado(seme);
  g.fillStyle = 'rgb(110,34,0)'; g.fillRect(0, 0, lato, lato);
  for (let q = 0; q < 1500; q++) {                     // piste metalliche tra i blocchi
    g.fillStyle = `rgba(${90 + d() * 90},${40 + d() * 60},0,.5)`;
    if (d() < 0.5) g.fillRect(d() * lato, d() * lato, 14 + d() * 70, 1); else g.fillRect(d() * lato, d() * lato, 1, 14 + d() * 70);
  }
  const passo = lato / 46;                             // piazzole di contatto sul bordo
  g.fillStyle = 'rgb(200,205,6)';
  for (let q = 0; q < 46; q++) {
    const s = passo * 0.46, p = q * passo + passo * 0.27;
    g.fillRect(p, lato * 0.008, s, s); g.fillRect(p, lato * 0.992 - s, s, s);
    g.fillRect(lato * 0.008, p, s, s); g.fillRect(lato * 0.992 - s, p, s, s);
  }
  const nCore = blocchi.filter((b) => 'PEL'.includes(b.k)).length || 1;
  const timbri = new Map();
  let contati = 0;
  for (const b of blocchi) {
    const X = Math.round(b.x * lato), Y = Math.round(b.y * lato);
    const W = Math.max(2, Math.round((b.x + b.w) * lato) - X), H = Math.max(2, Math.round((b.y + b.h) * lato) - Y);
    if (b.k === 'S') { g.fillStyle = 'rgb(60,58,0)'; g.fillRect(X, Y, W, H); continue; }
    const ripete = 'PEL'.includes(b.k) || (b.k === 'C' && nCore > 16) || b.k === 'I';
    const chiave = ripete ? `${b.k}${Math.round(W / 3)}x${Math.round(H / 3)}` : `${b.k}${X}:${Y}`;
    if (!timbri.has(chiave)) timbri.set(chiave, timbro(b.k, W, H, seme ^ semeDi(ripete ? b.k : chiave)));
    g.save();                                          // i core si ripetono specchiati, come nei chip veri
    g.translate(X + W / 2, Y + H / 2);
    if (ripete) g.scale(b.i & 1 ? -1 : 1, b.y > 0.45 ? -1 : 1);
    g.drawImage(timbri.get(chiave), -W / 2, -H / 2, W, H);
    g.restore();
    let ordine;                                        // prima le porte, poi i core uno a uno, poi il resto
    if ('PEL'.includes(b.k)) ordine = 34 + Math.round((contati++ / nCore) * 160);
    else ordine = { I: 14, M: 60, R: 110, U: 160, C: 212, A: 226, G: 240 }[b.k] ?? 220;
    g.globalCompositeOperation = 'lighter';
    g.fillStyle = `rgb(0,0,${ordine})`; g.fillRect(X, Y, W, H);
    g.globalCompositeOperation = 'source-over';
  }
  return tela;
}

// La pianta sotto una luce ferma: serve al confronto e quando manca WebGL
const SPETTRO_TAVOLA = Array.from({ length: 1024 }, (_, i) => arcobaleno((i + 0.5) / 1024 * SPETTRO_MAX));
const spettroDi = (w) => SPETTRO_TAVOLA[Math.min(1023, (w / SPETTRO_MAX * 1024) | 0)];
function illumina(trama, r) {
  const lato = trama.width, g = trama.getContext('2d'), da = g.getImageData(0, 0, lato, lato), a = da.data;
  for (let y = 0; y < lato; y++) for (let x = 0; x < lato; x++) {
    const k = (y * lato + x) * 4, passo = a[k] / 255, rilievo = a[k + 1] / 255, X = x / lato, Y = y / lato;
    const luce = Math.exp(-((X - 0.3) ** 2 + (Y - 0.22) ** 2) * 1.5), c = pellicola(spessore(r.q, passo) * (0.86 + 0.14 * luce));
    const s = spettroDi(Math.abs(X - 0.3) * (900 + 1200 * passo) * 1.7), striscia = 0.3 * Math.exp(-((Y - 0.22) ** 2) * 9);
    for (let q = 0; q < 3; q++) a[k + q] = Math.min(255, 255 * ([0.092, 0.075, 0.122][q] + (c[q] ** 1.1 * (0.46 + 0.62 * luce) + s[q] * striscia) * rilievo));
    a[k + 3] = 255;
  }
  g.putImageData(da, 0, 0);
  return trama;
}
