// Il palco: un wafer in WebGL2 con un die per ogni processore.
// Le posizioni sono in pixel CSS rispetto al centro della finestra di vista; y cresce verso il basso.

const SPETTRO_SCALA = 2.4;

// ---------------------------------------------------------------- shader
const VERTICI_DIE = `#version 300 es
precision highp float;
precision highp int;
layout(location=0) in vec2 aAngolo;
layout(location=1) in vec3 aDa;       // x, y, lato alla partenza
layout(location=2) in vec3 aVerso;    // x, y, lato all'arrivo
layout(location=3) in vec4 aStat;     // ritardo, seme, tipo, ordine di comparsa
layout(location=4) in vec4 aPianta;   // colonne, righe, quota grafica, quota cache
layout(location=5) in vec2 aLuce;     // evidenza prima e dopo
uniform vec2 uTela, uOrigine, uPerno, uCentro;
uniform float uZoom, uDist, uVolo, uCambio, uComparsa, uRaggio, uTempo, uPochi, uFondo;
uniform mat3 uAssetto;
uniform vec4 uLente;                  // centro sul piano, raggio, ingrandimento
uniform vec2 uMira;                   // il punto che la lente ingrandisce
uniform int uPasso, uSopra, uAperto;
out vec2 vUv; out vec3 vPos; out vec2 vSchermo;
flat out vec3 vT; flat out vec3 vB; flat out vec3 vN;
flat out vec4 vPianta; flat out vec4 vStat;
flat out float vLuce; flat out float vLato; flat out float vLampo; flat out int vId;

float dolce(float t){ return t < .5 ? 4.*t*t*t : 1. - pow(-2.*t + 2., 3.)/2.; }
mat3 giro(vec3 a, float g){
  float s = sin(g), c = cos(g), o = 1. - c;
  return mat3(o*a.x*a.x + c, o*a.x*a.y + a.z*s, o*a.z*a.x - a.y*s,
              o*a.x*a.y - a.z*s, o*a.y*a.y + c, o*a.y*a.z + a.x*s,
              o*a.z*a.x + a.y*s, o*a.y*a.z - a.x*s, o*a.z*a.z + c);
}
void main(){
  int id = gl_InstanceID;
  float luce = mix(aLuce.x, aLuce.y, uCambio);
  bool sopra = id == uSopra || id == uAperto;
  int strato = sopra ? 2 : (luce > .5 ? 1 : 0);
  float t = dolce(clamp(uVolo*1.6 - aStat.x*.6, 0., 1.));
  vec2 p = mix(aDa.xy, aVerso.xy, t);
  float lato = mix(aDa.z, aVerso.z, t);
  float arco = sin(3.14159265*t);
  vec2 via = aVerso.xy - aDa.xy;
  p += vec2(-via.y, via.x)*arco*(aStat.y - .5)*.3;
  float z = arco*(50. + 190.*aStat.y);

  float c = clamp((uComparsa*1.25 - aStat.w)/.25, 0., 1.);
  float posa = 1. - pow(1. - c, 3.);
  lato *= mix(2.4, 1., posa);
  vLampo = 1. - posa;

  bool via_ = strato != uPasso || c <= 0.;
  if (uPasso == 3) {
    vec2 d = p - uMira;
    via_ = c <= 0. || max(abs(d.x), abs(d.y)) > uLente.z/uLente.w + lato;
    p = uLente.xy + d*uLente.w; lato *= uLente.w; z = 0.;
  } else if (luce > .5) {
    lato *= 1. + uPochi*(.75 + .22*sin(uTempo*4.2 + aStat.y*6.283));
  }
  if (via_) { gl_Position = vec4(3., 3., 0., 1.); return; }

  mat3 M = uAssetto;
  if (arco > .0005 && uPasso != 3) {
    float g = aStat.y*6.2831853;
    M = uAssetto*giro(normalize(vec3(cos(g), sin(g), .3)), t*6.2831853*(aStat.y < .5 ? 1. : -1.));
  }
  vec3 q = uAssetto*vec3(p, z) + M*vec3(aAngolo*lato, 0.);
  float w = max(.08, (uDist - q.z)/uDist);
  vec2 s0 = uOrigine + q.xy/w;
  vec2 s = uCentro + (s0 - uPerno)*uZoom;
  gl_Position = vec4((s.x/uTela.x*2. - 1.)*w, (1. - s.y/uTela.y*2.)*w, 0., w);
  vUv = aAngolo + .5;
  vSchermo = s;
  vPos = mix(q/uRaggio, vec3((s - uCentro)/uRaggio, 0.), uFondo);
  float inclina = (fract(aStat.y*17.31) - .5)*.075*(1. - uFondo);
  vN = normalize(M[2] + M[0]*inclina);
  vT = M[0]; vB = M[1];
  vPianta = aPianta; vStat = aStat; vLuce = luce; vLato = lato*uZoom; vId = id;
}`;

const FRAMMENTI_DIE = `#version 300 es
precision highp float;
precision highp int;
in vec2 vUv; in vec3 vPos; in vec2 vSchermo;
flat in vec3 vT; flat in vec3 vB; flat in vec3 vN;
flat in vec4 vPianta; flat in vec4 vStat;
flat in float vLuce; flat in float vLato; flat in float vLampo; flat in int vId;
uniform sampler2D uSpettro, uTrama, uPellicola;
uniform vec3 uFaro, uTinte[6];
uniform vec4 uLente;
uniform vec2 uLenteSchermo;
uniform float uTinta, uFondo, uPochi, uMostra, uCorrente, uTempo, uGriglia, uDensita;
uniform int uPasso, uSopra, uAperto;
out vec4 oCol;

vec3 arcobaleno(float w){ return texture(uSpettro, vec2(clamp(w/${SPETTRO_MAX}., 0., 1.), .5)).rgb*${SPETTRO_SCALA.toFixed(2)}; }
float finestra(vec2 p, vec2 a, vec2 b, vec2 f){
  vec2 s = smoothstep(a - f, a + f, p)*(1. - smoothstep(b - f, b + f, p));
  return s.x*s.y;
}
void main(){
  if (uPasso == 3 && distance(vSchermo, uLenteSchermo) > uLente.z) discard;

  // --- la pianta: da lontano solo un tono, da vicino i core contati
  float passo = .56 + (vStat.y - .5)*.16, rilievo = .82, ordine = 0.;
  float vicino_ = smoothstep(11., 26., vLato);
  if (vLato > 11.) {
    vec2 u = vUv;
    float xg = .95 - vPianta.z, hc = vPianta.w*.5, mezzo = .45 - hc - .02;
    float su = step(u.y, .5);
    float yy = mix((u.y - .52 - hc)/mezzo, (u.y - .05)/mezzo, su);
    vec2 cella = vec2((u.x - .05)/(xg - .07)*vPianta.x, yy*vPianta.y);
    vec2 f = vec2(1./vLato)*vec2(vPianta.x/(xg - .07), vPianta.y/mezzo);
    float inCella = finestra(fract(cella), vec2(.07), vec2(.93), f);
    float inCore = step(0., cella.x)*step(cella.x, vPianta.x)*step(0., yy)*step(yy, 1.)*inCella;
    float fettaC = finestra(u, vec2(.05, .5 - hc), vec2(xg - .02, .5 + hc), vec2(.8/vLato));
    float fettaG = vPianta.z > 0. ? finestra(u, vec2(xg, .05), vec2(.95), vec2(.8/vLato)) : 0.;
    float l2 = smoothstep(.68, .7, fract(cella.y));
    float p2 = .5 + inCore*(.13 + .16*l2) + fettaC*.33 + fettaG*.24;
    float r2 = .3 + .56*max(inCore, max(fettaC*.9, fettaG*.86));
    passo = mix(passo, p2 + (vStat.y - .5)*.12, vicino_);
    rilievo = mix(rilievo, r2, vicino_);
  }
  if (vId == uAperto && uMostra > 0.) {
    vec4 tr = texture(uTrama, vUv);
    passo = mix(passo, tr.r, uMostra);
    rilievo = mix(rilievo, tr.g*1.08, uMostra);
    ordine = texelFetch(uTrama, ivec2(vUv*vec2(textureSize(uTrama, 0))), 0).b*uMostra;
  }

  // --- luce: una pellicola sottile dà la tinta di fondo, due reticoli ad angolo retto l'arcobaleno
  vec3 L = normalize(uFaro - vPos), V = normalize(vec3(0., 0., 3.) - vPos);
  vec3 h = L + V;
  float a = dot(h, vT), b = dot(h, vB), n = max(dot(normalize(h), vN), 0.);
  float periodo = mix(900., 2100., passo);
  // lo spessore cresce dal centro al bordo, cioè con gli anni: gli anelli di colore sono epoche
  float ottico = (560. + 760.*sqrt(vStat.w) + 38.*(vStat.y - .5) + 560.*(passo - .56))*(.82 + .18*n);
  vec3 film = pow(texture(uPellicola, vec2(ottico/${PELLICOLA_MAX}., .5)).rgb, vec3(1.2));
  vec3 riga = arcobaleno(abs(a)*periodo)*(.03 + .97*exp(-b*b*7.))
            + arcobaleno(abs(b)*periodo*1.04)*(.03 + .97*exp(-a*a*7.));
  vec3 fondo = vec3(.092, .075, .122);
  vec3 irid = film*(.25 + .66*pow(n, 4.)) + riga*.33;
  vec3 col = fondo + irid*rilievo + vec3(1., .9, .66)*(pow(n, 60.)*.34 + pow(n, 700.)*.5)*(1. - .5*uFondo);
  vec3 spento = fondo*1.5 + irid*rilievo*.11;

  // --- accensione: la corrente entra dai bordi e raggiunge un core dopo l'altro
  if (vId == uAperto && ordine > .01 && uCorrente > 0.) {
    float fronte = uCorrente*1.12 - ordine;
    float acceso = smoothstep(0., .015, fronte);
    float ondata = acceso*exp(-fronte*13.);
    float core = step(.12, ordine)*step(ordine, .79);
    float vita = .5 + .5*sin(uTempo*(2.2 + 5.*fract(ordine*37.7)) + ordine*190.);
    col += vec3(1., .8, .26)*(ondata*.95 + acceso*core*(.1 + .16*vita))*(.35 + rilievo);
  }

  float alfa = 1.;
  col = mix(spento, col, vLuce);
  if (uPochi > 0. && vLuce > .5) col = mix(col, vec3(1., .86, .25), uPochi*.78);
  if (uTinta > 0.) {
    col = mix(col, uTinte[int(vStat.z)], uTinta);
    alfa = mix(1., mix(.09, uDensita, vLuce), uTinta);
  }
  col = mix(col, vec3(1., .95, .74), vLampo);
  alfa *= mix(1., .0, clamp(vLampo*1.25 - .25, 0., 1.));
  if (vId == uSopra && uPasso >= 2 && uFondo < .01) {
    vec2 e = min(vUv, 1. - vUv)*vLato;
    col = mix(vec3(1., .97, .86), col, smoothstep(1.6, 2.4, min(e.x, e.y)));
    alfa = 1.;
  }
  if (vId != uAperto) {
    float d = distance(vPos.xy, vec2(0.));
    col *= mix(1., .16 + .3*exp(-d*d*1.2), uFondo);
    alfa *= mix(1., uGriglia, uFondo);
  }
  oCol = vec4(col*alfa, alfa);
}`;

const VERTICI_DISCO = `#version 300 es
precision highp float;
layout(location=0) in vec2 aAngolo;
uniform vec2 uTela, uOrigine, uPerno, uCentro;
uniform float uZoom, uDist, uRaggio;
uniform mat3 uAssetto;
uniform vec4 uDisco;                  // centro, raggio, opacità
uniform vec4 uLente;
uniform int uPasso;                   // 0 disco, 1 fondo pieno, 2 fondo della lente
out vec2 vP; out vec3 vPos;
void main(){
  if (uPasso == 1) { gl_Position = vec4(aAngolo*2., 0., 1.); vP = vec2(0.); vPos = vec3(0.); return; }
  vec2 p = uPasso == 2 ? uLente.xy + aAngolo*2.05*uLente.z : uDisco.xy + aAngolo*2.7*uDisco.z;
  vec3 q = uAssetto*vec3(p, 0.);
  float w = max(.08, (uDist - q.z)/uDist);
  vec2 s = uCentro + (uOrigine + q.xy/w - uPerno)*uZoom;
  gl_Position = vec4((s.x/uTela.x*2. - 1.)*w, (1. - s.y/uTela.y*2.)*w, 0., w);
  vP = uPasso == 2 ? aAngolo*2.05 : aAngolo*2.7;
  vPos = q/uRaggio;
}`;

const FRAMMENTI_DISCO = `#version 300 es
precision highp float;
precision highp int;
in vec2 vP; in vec3 vPos;
uniform vec4 uDisco, uPieno;
uniform vec3 uFaro;
uniform mat3 uAssetto;
uniform int uPasso;
uniform float uOmbra, uFondo;
out vec4 oCol;
void main(){
  if (uPasso == 1) { oCol = vec4(uPieno.rgb*uPieno.a, uPieno.a); return; }
  float r = length(vP), f = fwidth(r);
  vec3 L = normalize(uFaro - vPos), V = normalize(vec3(0., 0., 3.) - vPos);
  if (uPasso == 2) {
    float d = 1. - smoothstep(1. - f, 1., r);
    oCol = vec4(vec3(.085, .07, .112)*d, d); return;
  }
  float tacca = .021 - length(vP - vec2(0., 1.003));
  float bordo = max(r - 1., tacca);
  float dentro = 1. - smoothstep(-f, f, bordo);
  // silicio lucidato: riflette la stanza gialla da un lato e il buio dall'altro
  float smusso = smoothstep(.978, 1., r);
  vec3 n = normalize(uAssetto[2] + vec3(normalize(vP + 1e-5)*smusso*.9, 0.));
  vec3 R = reflect(-V, n);
  float stanza = smoothstep(-.25, .75, R.x*.5 - R.y*.8);
  float luce = pow(max(dot(R, L), 0.), 26.);
  vec3 col = mix(vec3(.105, .086, .135), vec3(.36, .29, .24), stanza*.55) + vec3(1., .88, .6)*luce*.5;
  col = mix(col, vec3(.93, .8, .5)*(.32 + .8*stanza), smusso*.85);
  float anello = smoothstep(f*1.6, 0., abs(r - .984));
  col *= (1. - anello*.35)*(1. - uFondo*.86);
  vec2 om = vP - vec2(.018, .05);
  float ombra = uOmbra*(1. - uFondo)*exp(-max(length(om) - .985, 0.)*13.)*(1. - dentro);
  float alfa = (dentro + ombra)*uDisco.w;
  oCol = vec4(col*dentro*uDisco.w, alfa);
}`;

// ---------------------------------------------------------------- disposizioni
// Il wafer: anelli per anno dal centro, e dentro ogni anello spicchi per tipo.
function celleWafer(D) {
  const N = D.length, m = Math.ceil(Math.sqrt(N / Math.PI)) + 3, celle = [];
  for (let j = -m; j < m; j++) for (let i = -m; i < m; i++) {
    const x = i + 0.5, y = j + 0.5;
    celle.push([x, y, Math.hypot(x, y), (Math.atan2(x, -y) + 2 * Math.PI) % (2 * Math.PI)]);
  }
  celle.sort((a, b) => a[2] - b[2] || a[3] - b[3]);
  const posto = new Float32Array(N * 2), confini = new Map();
  let da = 0;
  while (da < N) {
    let a = da; while (a < N && D[a].y === D[da].y) a++;
    const anello = celle.slice(da, a).sort((p, q) => p[3] - q[3]);
    const chi = []; for (let i = da; i < a; i++) chi.push(i);
    chi.sort((p, q) => ORDINE_TIPI.indexOf(D[p].k) - ORDINE_TIPI.indexOf(D[q].k) || p - q);
    chi.forEach((i, k) => { posto[i * 2] = anello[k][0]; posto[i * 2 + 1] = anello[k][1]; });
    confini.set(D[da].y, [Math.sqrt(da / Math.PI), Math.sqrt(a / Math.PI)]);
    da = a;
  }
  return { posto, confini, raggio: Math.sqrt(N / Math.PI) + 0.85 };
}

function celleTipi(D) {
  const gruppi = {};
  for (const k of ORDINE_TIPI) {
    const chi = []; D.forEach((r, i) => { if (r.k === k) chi.push(i); });
    const m = Math.ceil(Math.sqrt(chi.length / Math.PI)) + 3, celle = [];
    for (let j = -m; j < m; j++) for (let i = -m; i < m; i++) celle.push([i + 0.5, j + 0.5, Math.hypot(i + 0.5, j + 0.5)]);
    celle.sort((a, b) => a[2] - b[2] || Math.atan2(a[1], a[0]) - Math.atan2(b[1], b[0]));
    gruppi[k] = { chi, celle: celle.slice(0, chi.length), raggio: Math.sqrt(chi.length / Math.PI) + 0.85 };
  }
  return gruppi;
}

function creaPalco({ tela, finestra, ridotto, suQuadro, piatto = false }) {
  const gl = piatto ? null : tela.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true });
  const g2 = gl ? null : tela.getContext('2d');         // senza WebGL2 lo stesso palco, disegnato in piano

  // ---- risorse
  const compila = (tipo, testo) => {
    const s = gl.createShader(tipo); gl.shaderSource(s, testo); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) || 'shader');
    return s;
  };
  const programma = (v, f) => {
    const p = gl.createProgram();
    gl.attachShader(p, compila(gl.VERTEX_SHADER, v)); gl.attachShader(p, compila(gl.FRAGMENT_SHADER, f));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p) || 'programma');
    const u = {};
    for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) {
      const nome = gl.getActiveUniform(p, i).name.replace(/\[0\]$/, '');
      u[nome] = gl.getUniformLocation(p, nome);
    }
    return { p, u };
  };
  let die, disco, vaoDie, vaoDisco, bPos, bStat, bPianta, bLuce, spettroTex, pellicolaTex, tramaTex;

  // ---- stato
  let N = 0, D = [], pos = new Float32Array(0), stat = new Float32Array(0), piante = new Float32Array(0), luci = new Float32Array(0);
  let celle = null, tipi = null, vista = 'wafer', dischi = [], dischiPrima = [], scala = null;
  let W = 1, H = 1, dpr = 1, rett = { x: 0, y: 0, w: 1, h: 1 }, raggio = 300, latoDie = 6;
  let volo = 1, voloDa = 0, voloDurata = 1, cambio = 1, cambioDa = 0;
  let tinta = 0, tintaVerso = 0, comparsa = 0, comparsaDa = -1, pochi = 0, pochiVerso = 0;
  let tinte = new Float32Array(18), accese = null;
  let fondo = 0, fondoVerso = 0, fondoDa = 0, fondoInizio = 0, fondoDurata = 1, aperto = -1, bersaglio = { x: 0, y: 0, lato: 400 }, viaggio = null;
  let mostra = 0, corrente = 0, correnteDa = -1;
  let puntatore = null, sopra = -1, riposo = -1;
  const lente = { x: 0, y: 0, cx: 0, cy: 0, forza: 0, raggio: 84, pronta: false, visibile: true };
  const inclinazione = { x: 0, y: 0, z: -0.17 }, faro = { x: -0.5, y: -0.6, z: 1.15 };
  let assetto = [1, 0, 0, 0, 1, 0, 0, 0, 1];
  const DIST = 1700;
  let ultimo = 0, vivo = true, perso = false, sporco = true, qualita = 1, lenti = 0;

  function prepara() {
    if (!gl) return;
    die = programma(VERTICI_DIE, FRAMMENTI_DIE);
    disco = programma(VERTICI_DISCO, FRAMMENTI_DISCO);
    const angoli = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, angoli);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-0.5, -0.5, 0.5, -0.5, -0.5, 0.5, 0.5, 0.5]), gl.STATIC_DRAW);
    vaoDisco = gl.createVertexArray(); gl.bindVertexArray(vaoDisco);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    vaoDie = gl.createVertexArray(); gl.bindVertexArray(vaoDie);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    const istanza = (b, voci, passo) => {
      gl.bindBuffer(gl.ARRAY_BUFFER, b);
      for (const [luogo, n, dove] of voci) {
        gl.enableVertexAttribArray(luogo); gl.vertexAttribPointer(luogo, n, gl.FLOAT, false, passo * 4, dove * 4);
        gl.vertexAttribDivisor(luogo, 1);
      }
    };
    bPos = gl.createBuffer(); bStat = gl.createBuffer(); bPianta = gl.createBuffer(); bLuce = gl.createBuffer();
    istanza(bPos, [[1, 3, 0], [2, 3, 3]], 6);
    istanza(bStat, [[3, 4, 0]], 4);
    istanza(bPianta, [[4, 4, 0]], 4);
    istanza(bLuce, [[5, 2, 0]], 2);
    gl.bindVertexArray(null);

    const striscia = (colore) => {
      const n = 1024, punti = new Uint8Array(n * 4).fill(255), t = gl.createTexture();
      for (let i = 0; i < n; i++) colore(i, n).forEach((v, k) => { punti[i * 4 + k] = Math.min(255, v * 255); });
      gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, n, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, punti);
      for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
      return t;
    };
    spettroTex = striscia((i, n) => arcobaleno((i + 0.5) / n * SPETTRO_MAX).map((v) => v / SPETTRO_SCALA));
    pellicolaTex = striscia((i) => TAVOLA_PELLICOLA[i]);
    tramaTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tramaTex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([140, 160, 0, 255]));
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    if (N) carica(true);
  }
  function carica(tutto) {
    if (!gl) { coloraPiatto(); return; }
    const invia = (b, dati) => { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, dati, gl.DYNAMIC_DRAW); };
    invia(bPos, pos); invia(bStat, stat); invia(bLuce, luci);
    if (tutto) invia(bPianta, piante);
  }
  tela.addEventListener('webglcontextlost', (e) => { e.preventDefault(); perso = true; });
  tela.addEventListener('webglcontextrestored', () => { perso = false; prepara(); sporco = true; });
  prepara();

  // ---- disposizioni
  const dolce = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
  function fermaVolo() {                                // se si cambia vista a metà volo si riparte da dove si è
    const v = voloAttuale();
    for (let i = 0; i < N; i++) {
      const t = dolce(Math.min(1, Math.max(0, v * 1.6 - stat[i * 4] * 0.6)));
      for (let k = 0; k < 3; k++) pos[i * 6 + k] += (pos[i * 6 + 3 + k] - pos[i * 6 + k]) * t;
    }
  }
  const voloAttuale = () => volo;

  function disponi(nome) {
    const w = rett.w, h = rett.h;
    dischi = []; scala = { nome };
    const metti = (i, x, y, lato) => { pos[i * 6 + 3] = x; pos[i * 6 + 4] = y; pos[i * 6 + 5] = lato; };
    if (nome === 'wafer') {
      const R = Math.min(w, h) / 2 - 4, passo = R / 1.035 / celle.raggio;
      raggio = R; latoDie = passo * 0.88;
      for (let i = 0; i < N; i++) metti(i, celle.posto[i * 2] * passo, celle.posto[i * 2 + 1] * passo, latoDie);
      dischi.push({ x: 0, y: 0, r: R });
      scala.anni = celle.confini; scala.passo = passo; scala.r = R;
    } else if (nome === 'tipi') {
      const alto = h > w * 1.15, spazio = 5, etichetta = 50;
      const righe = alto ? [['u'], ['s', 'g'], ['w', 't', 'e']] : [['u', 's'], ['g', 'w', 't', 'e']];
      const larghezza = (r) => r.reduce((s, k) => s + 2 * tipi[k].raggio * 1.035, 0) + spazio * (r.length - 1);
      const altezza = righe.reduce((s, r) => s + 2 * Math.max(...r.map((k) => tipi[k].raggio)) * 1.035, 0);
      const colonne = w < 480;                          // sul telefono colonne uguali, così i nomi non si toccano
      const passo = Math.min(colonne ? Math.min(...righe.map((r) => w / r.length / (2 * Math.max(...r.map((k) => tipi[k].raggio)) * 1.035 + 1))) : w / Math.max(...righe.map(larghezza)), (h - etichetta * righe.length) / altezza);
      latoDie = passo * 0.88; raggio = Math.min(w, h) / 2;
      scala.gruppi = [];
      let y = -(altezza * passo + etichetta * righe.length) / 2;
      for (const riga of righe) {
        const hr = 2 * Math.max(...riga.map((k) => tipi[k].raggio)) * 1.035 * passo;
        const libero = (w - larghezza(riga) * passo) / (riga.length + 1);
        let x = -w / 2 + libero;
        for (const [c, k] of riga.entries()) {
          const g = tipi[k], r = g.raggio * 1.035 * passo, cx = colonne ? (c + 0.5) * w / riga.length - w / 2 : x + r, cy = y + hr - r;
          g.chi.forEach((i, q) => metti(i, cx + g.celle[q][0] * passo, cy + g.celle[q][1] * passo, latoDie));
          dischi.push({ x: cx, y: cy, r }); scala.gruppi.push({ k, x: cx, y: cy + r, r });
          x += 2 * r + spazio * passo + libero;
        }
        y += hr + etichetta;
      }
    } else {
      const stretto = w < 520;
      const m = { s: stretto ? 34 : 52, d: 10, a: 14, b: stretto ? 46 : 52 };
      const px = -w / 2 + m.s, py = -h / 2 + m.a, pw = w - m.s - m.d, ph = h - m.a - m.b;
      raggio = Math.min(w, h) / 2;
      Object.assign(scala, { px, py, pw, ph });
      if (nome === 'tempo') {
        const xDi = (a) => px + (a - 1970.2) / (2027 - 1970.2) * pw, yDi = (p) => py + (106 - p) / 270 * ph;
        latoDie = Math.min(7, Math.max(2.6, pw / 57 / 2.5));
        const colonna = pw / 57 * 0.96, riga = latoDie * 1.04, conta = new Map();
        const chiave = (i) => D[i].y * 1000 + Math.round(yDi(D[i].P) / riga);
        for (let i = 0; i < N; i++) conta.set(chiave(i), (conta.get(chiave(i)) || 0) + 1);
        const messi = new Map();
        for (let i = 0; i < N; i++) {
          const c = chiave(i), n = conta.get(c), k = messi.get(c) || 0; messi.set(c, k + 1);
          const passo = Math.min(latoDie * 1.06, colonna / n);
          metti(i, xDi(D[i].y + 0.5) + (k - (n - 1) / 2) * passo, yDi(D[i].P), latoDie);
        }
        Object.assign(scala, { xDi, yDi });
      } else {
        const xDi = (p) => px + p / 100 * pw, yDi = (e) => py + (100 - e) / 100 * ph;
        latoDie = Math.min(7, Math.max(3, pw / 120));
        for (let i = 0; i < N; i++) {
          const s = stat[i * 4 + 1], s2 = (s * 97.13) % 1, r = D[i];
          const p = Math.min(100, Math.max(0, r.P)), e = r.E;
          metti(i, xDi(p) + (r.P <= 0 ? s * 9 : 0), yDi(e) + (e <= 0 ? -s2 * 12 : e >= 100 ? s2 * 12 : (s2 - 0.5) * ph / 100), latoDie);
        }
        Object.assign(scala, { xDi, yDi });
      }
    }
  }

  function ritardi(nome) {
    const R = Math.min(rett.w, rett.h);
    for (let i = 0; i < N; i++) {
      const s = stat[i * 4 + 1];
      let t;
      if (nome === 'tempo') t = (D[i].y - 1971) / 55 * 0.8 + s * 0.2;
      else if (nome === 'tipi') t = ORDINE_TIPI.indexOf(D[i].k) / 6 * 0.6 + s * 0.4;
      else t = Math.min(1, Math.hypot(pos[i * 6 + 3], pos[i * 6 + 4]) / R) * 0.7 + s * 0.3;
      stat[i * 4] = Math.min(1, t);
    }
  }

  const raggioLente = () => (vista === 'wafer' ? Math.max(rett.w < 480 ? 54 : 60, Math.min(84, Math.min(rett.w, rett.h) * 0.125)) : vista === 'tipi' ? (rett.w < 480 ? 46 : 64) : 44);
  function vai(nome, subito) {
    if (N && !subito) fermaVolo();
    dischiPrima = subito ? [] : dischi.map((d) => ({ ...d }));
    vista = nome; lente.raggio = raggioLente();
    if (!N) return;
    disponi(nome); ritardi(nome);
    if (subito || ridotto()) {
      for (let i = 0; i < N; i++) for (let k = 0; k < 3; k++) pos[i * 6 + k] = pos[i * 6 + 3 + k];
      volo = 1; dischiPrima = [];
    } else { volo = 0; voloDa = performance.now(); voloDurata = 1900; }
    tintaVerso = nome === 'tempo' || nome === 'efficienza' ? 1 : 0;
    if (subito || ridotto()) tinta = tintaVerso;
    lente.pronta = false;
    carica(false); sporco = true;
  }

  // ---- proiezioni
  function ruota(x, y) {                                // da piano a schermo, senza zoom
    const a = assetto, vx = a[0] * x + a[3] * y, vy = a[1] * x + a[4] * y, vz = a[2] * x + a[5] * y;
    const w = (DIST - vz) / DIST;
    return [rett.x + rett.w / 2 + vx / w, rett.y + rett.h / 2 + vy / w];
  }
  function sulPiano(sx, sy) {                           // da schermo a piano
    const a = assetto, x = (sx - rett.x - rett.w / 2), y = (sy - rett.y - rett.h / 2);
    const m11 = a[0] + x / DIST * a[2], m12 = a[3] + x / DIST * a[5], m21 = a[1] + y / DIST * a[2], m22 = a[4] + y / DIST * a[5];
    const det = m11 * m22 - m12 * m21 || 1e-6;
    return [(x * m22 - m12 * y) / det, (m11 * y - x * m21) / det];
  }
  let zoomOra = { perno: [0, 0], centro: [0, 0], z: 1 };
  function proietta(x, y) {
    const [a, b] = ruota(x, y), { perno, centro, z } = zoomOra;
    return [centro[0] + (a - perno[0]) * z, centro[1] + (b - perno[1]) * z];
  }
  function vicino(x, y, limite, soloAccese = true) {
    let migliore = -1, d2 = limite * limite;
    for (let i = 0; i < N; i++) {
      if (soloAccese && accese && !accese[i]) continue;
      const dx = pos[i * 6 + 3] - x, dy = pos[i * 6 + 4] - y, d = dx * dx + dy * dy;
      if (d < d2) { d2 = d; migliore = i; }
    }
    return migliore;
  }

  function caricaTrama(trama) {
    if (!gl) { tramaPiatta = trama; return; }
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tramaTex);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, trama);
    gl.generateMipmap(gl.TEXTURE_2D);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  }
  // La via più dolce tra due inquadrature: si allarga, si sposta, si stringe (van Wijk e Nuij, 2003)
  function percorso([x0, y0, w0], [x1, y1, w1]) {
    const dx = x1 - x0, dy = y1 - y0, d2 = dx * dx + dy * dy, d = Math.sqrt(d2), rho = 1.3, rr = rho * rho;
    if (d < 1e-6) return { lungo: 0, punto: () => [x1, y1, w1] };
    const b0 = (w1 * w1 - w0 * w0 + rr * rr * d2) / (2 * w0 * rr * d), b1 = (w1 * w1 - w0 * w0 - rr * rr * d2) / (2 * w1 * rr * d);
    const r0 = Math.log(Math.sqrt(b0 * b0 + 1) - b0), r1 = Math.log(Math.sqrt(b1 * b1 + 1) - b1), lungo = (r1 - r0) / rho;
    return { lungo, punto: (t) => {
      const s = t * lungo, u = w0 / (rr * d) * (Math.cosh(r0) * Math.tanh(rho * s + r0) - Math.sinh(r0));
      return [x0 + u * dx, y0 + u * dy, w0 * Math.cosh(r0) / Math.cosh(rho * s + r0)];
    } };
  }

  // ---- quadro
  const verso = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
  function disegna(ora) {
    if (perso) return;
    const dt = Math.min(0.05, (ora - ultimo) / 1000 || 0.016); ultimo = ora;
    const fermo = ridotto(), T = fermo ? 6 : ora / 1000;

    if (volo < 1) volo = Math.min(1, (ora - voloDa) / voloDurata);
    if (volo >= 1 && dischiPrima.length) dischiPrima = [];
    if (cambio < 1) cambio = Math.min(1, (ora - cambioDa) / (fermo ? 1 : 420));
    if (comparsaDa >= 0 && comparsa < 1) comparsa = fermo ? 1 : Math.min(1, (ora - comparsaDa) / 2300);
    tinta = fermo ? tintaVerso : verso(tinta, tintaVerso, 3.2, dt); if (Math.abs(tinta - tintaVerso) < 0.004) tinta = tintaVerso;
    pochi = fermo ? pochiVerso : verso(pochi, pochiVerso, 7, dt); if (Math.abs(pochi - pochiVerso) < 0.004) pochi = pochiVerso;
    if (fondo !== fondoVerso) {
      const t = fermo ? 1 : Math.min(1, (ora - fondoDa) / fondoDurata);
      fondo = fondoInizio + (fondoVerso - fondoInizio) * (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
      if (t >= 1) { fondo = fondoVerso; if (fondo === 0) aperto = -1; }
    }
    let tappa = null, velo = fondo;
    if (viaggio) {
      const t = Math.min(1, (ora - viaggio.da) / viaggio.ms);
      tappa = viaggio.percorso(t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);
      velo = fondo * (1 - 0.55 * Math.sin(Math.PI * t));
      if (viaggio.trama) {
        mostra = Math.max(0, 1 - t / 0.17); corrente = Math.max(0, corrente - dt * 6);
        if (t >= 0.17) { caricaTrama(viaggio.trama); viaggio.trama = null; aperto = viaggio.a; corrente = 0; }
      } else mostra = Math.min(1, Math.max(0, (t - 0.7) / 0.2));
      if (t >= 1) { viaggio = null; correnteDa = ora; }
    } else if (aperto >= 0) {
      mostra = Math.min(1, Math.max(0, (fondo - 0.55) / 0.3));
      if (fondoVerso === 1 && fondo > 0.9 && correnteDa < 0) correnteDa = ora;
      corrente = correnteDa < 0 || fondoVerso === 0 ? Math.max(0, corrente - dt * 3) : fermo ? 1 : Math.min(1, (ora - correnteDa) / 1500);
    }

    // l'assetto segue il puntatore; da solo oscilla piano, come un wafer tenuto in mano
    const suPiano = vista === 'wafer' || vista === 'tipi' ? 1 : 0;
    let ax = 0.1 * Math.sin(T * 0.31), ay = 0.12 * Math.cos(T * 0.23), fx = -0.62 * Math.cos(T * 0.19), fy = -0.55 + 0.25 * Math.sin(T * 0.27);
    if (puntatore && !fermo) {
      const nx = (puntatore.x - rett.x - rett.w / 2) / (rett.w / 2), ny = (puntatore.y - rett.y - rett.h / 2) / (rett.h / 2);
      ax = -ny * 0.12; ay = nx * 0.14; fx = -nx * 0.75; fy = -ny * 0.75 - 0.12;
    }
    if (fermo || !gl) ax = ay = 0;
    const calma = suPiano * (1 - Math.min(1, fondo * 2.4)) * (volo < 1 ? 0.6 : 1);
    if (!(puntatore && puntatore.dito)) {               // sotto il dito il wafer sta fermo: si muove solo la lente
      inclinazione.x = verso(inclinazione.x, ax * calma, 4.5, dt); inclinazione.y = verso(inclinazione.y, ay * calma, 4.5, dt);
    }
    if (fondo > 0.42) inclinazione.x = inclinazione.y = 0;
    faro.x = verso(faro.x, fx, 3.5, dt); faro.y = verso(faro.y, fy, 3.5, dt);
    const giraA = vista === 'wafer' && gl ? -0.17 * (1 - Math.min(1, fondo * 1.7)) : 0;
    inclinazione.z = fondo > 0 ? giraA : verso(inclinazione.z, giraA, 2.6, dt);
    if (fermo || !gl) { inclinazione.x = inclinazione.y = 0; inclinazione.z = giraA; faro.x = fx; faro.y = fy; }
    const cx = Math.cos(inclinazione.x), sx = Math.sin(inclinazione.x), cy = Math.cos(inclinazione.y), sy = Math.sin(inclinazione.y);
    const cz = Math.cos(inclinazione.z), sz = Math.sin(inclinazione.z);
    // colonne di Ry·Rx·Rz
    assetto = [cy * cz + sy * sx * sz, cx * sz, -sy * cz + cy * sx * sz, -cy * sz + sy * sx * cz, cx * cz, sy * sz + cy * sx * cz, sy * cx, -sx, cy * cx];

    // zoom verso il chip aperto, oppure volo dall'uno all'altro
    if (tappa) zoomOra = { perno: ruota(tappa[0], tappa[1]), centro: [bersaglio.x, bersaglio.y], z: Math.min(W, H) / tappa[2] };
    else if (aperto >= 0 && fondo > 0) {
      const p = ruota(pos[aperto * 6 + 3], pos[aperto * 6 + 4]);
      zoomOra = { perno: p, centro: [p[0] + (bersaglio.x - p[0]) * fondo, p[1] + (bersaglio.y - p[1]) * fondo], z: Math.exp(fondo * Math.log(bersaglio.lato / pos[aperto * 6 + 5])) };
    } else zoomOra = { perno: [0, 0], centro: [0, 0], z: 1 };

    // la lente insegue il puntatore, altrimenti riposa sul processore scelto
    const tranquilla = volo >= 0.999 && comparsa >= 0.98 && fondoVerso === 0 && fondo < 0.02 && lente.visibile;
    let meta = null;
    if (puntatore && tranquilla) {
      meta = sulPiano(puntatore.x, puntatore.y);
      if (sopra >= 0 && (vista === 'wafer' || vista === 'tipi')) {   // sul bordo nudo resta agganciata al chip più vicino
        const cx = pos[sopra * 6 + 3], cy = pos[sopra * 6 + 4], dx = meta[0] - cx, dy = meta[1] - cy, d = Math.hypot(dx, dy), m = pos[sopra * 6 + 5] * 0.8;
        if (d > m) meta = [cx + dx / d * m, cy + dy / d * m];
      }
    }
    else if (riposo >= 0) meta = [pos[riposo * 6 + 3], pos[riposo * 6 + 4]];
    if (meta) {
      if (!lente.pronta || fermo) { lente.x = meta[0]; lente.y = meta[1]; lente.pronta = true; }
      const k = puntatore ? 22 : 8;
      lente.x = verso(lente.x, meta[0], k, dt); lente.y = verso(lente.y, meta[1], k, dt);
    }
    lente.forza = fermo ? (meta && tranquilla ? 1 : 0) : verso(lente.forza, meta && tranquilla ? 1 : 0, 9, dt);
    if (lente.forza < 0.01 && !(meta && tranquilla)) lente.forza = 0;
    // vicino ai bordi si scosta quel tanto che basta per restare intera e non finire sotto i comandi
    const [mx, my] = proietta(lente.x, lente.y), orlo = lente.raggio + 4;
    const alto = Math.max(0, rett.y - 10), basso = Math.min(H, rett.y + rett.h + 10);
    lente.cx = lente.x + Math.max(0, orlo - mx) - Math.max(0, mx + orlo - W);
    lente.cy = lente.y + Math.max(0, alto + orlo - my) - Math.max(0, my + orlo - basso);

    // ---- disegno
    const ingrandisci = Math.max(1.01, (vista === 'wafer' || vista === 'tipi' ? (raggio < 220 ? 40 : 56) : 24) / latoDie);
    const rLente = lente.raggio * lente.forza;
    if (gl) disegnaGl(T, velo, ingrandisci, rLente); else disegnaPiatto(ingrandisci, rLente);
    const cl = proietta(lente.cx, lente.cy);
    suQuadro({ lente: { x: cl[0], y: cl[1], r: rLente, forza: lente.forza }, fondo, volo, comparsa, vista });
  }

  function disegnaGl(T, velo, ingrandisci, rLente) {
    gl.viewport(0, 0, tela.width, tela.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    const comuni = (u) => {
      gl.uniform2f(u.uTela, W, H); gl.uniform2f(u.uOrigine, rett.x + rett.w / 2, rett.y + rett.h / 2);
      gl.uniform2f(u.uPerno, zoomOra.perno[0], zoomOra.perno[1]); gl.uniform2f(u.uCentro, zoomOra.centro[0], zoomOra.centro[1]);
      gl.uniform1f(u.uZoom, zoomOra.z); gl.uniform1f(u.uDist, DIST); gl.uniform1f(u.uRaggio, raggio + (Math.max(raggio, bersaglio.lato * 0.8) - raggio) * fondo);
      gl.uniformMatrix3fv(u.uAssetto, false, assetto);
      gl.uniform3f(u.uFaro, faro.x, faro.y, faro.z);
      gl.uniform4f(u.uLente, lente.cx, lente.cy, rLente, ingrandisci); gl.uniform2f(u.uMira, lente.x, lente.y);
      gl.uniform1f(u.uFondo, velo);
    };
    const quadro = () => gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    gl.useProgram(disco.p); gl.bindVertexArray(vaoDisco); comuni(disco.u);
    gl.uniform1f(disco.u.uOmbra, 0.3);
    if (fondo > 0) {
      gl.uniform1i(disco.u.uPasso, 1);
      gl.uniform4f(disco.u.uPieno, 0.066, 0.053, 0.09, Math.min(1, fondo * 1.7)); quadro();
    }
    gl.uniform1i(disco.u.uPasso, 0);
    const mostraDisco = (d, alfa, k) => { if (alfa > 0.003) { gl.uniform4f(disco.u.uDisco, d.x, d.y, d.r * k, alfa); quadro(); } };
    for (const d of dischiPrima) mostraDisco(d, 1 - Math.min(1, volo * 3.2), 1 - volo * 0.25);
    const arriva = dischiPrima.length || volo < 1 ? Math.max(0, (volo - 0.32) / 0.5) : 1;
    for (const d of dischi) mostraDisco(d, Math.min(1, arriva), 0.9 + 0.1 * Math.min(1, arriva));

    if (N && comparsa > 0) {
      gl.useProgram(die.p); gl.bindVertexArray(vaoDie); comuni(die.u);
      const u = die.u;
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, spettroTex); gl.uniform1i(u.uSpettro, 0);
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tramaTex); gl.uniform1i(u.uTrama, 1);
      gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, pellicolaTex); gl.uniform1i(u.uPellicola, 2); gl.activeTexture(gl.TEXTURE1);
      gl.uniform1f(u.uVolo, volo); gl.uniform1f(u.uCambio, cambio); gl.uniform1f(u.uComparsa, comparsa);
      gl.uniform1f(u.uTempo, T % 1000); gl.uniform1f(u.uPochi, pochi * (1 - tinta) * (1 - fondo)); gl.uniform1f(u.uTinta, tinta * (1 - fondo));
      gl.uniform3fv(u.uTinte, tinte); gl.uniform1f(u.uMostra, mostra); gl.uniform1f(u.uCorrente, corrente);
      gl.uniform1f(u.uGriglia, vista === 'wafer' || vista === 'tipi' ? 1 : 0); gl.uniform1f(u.uDensita, 0.86);
      gl.uniform1i(u.uSopra, fondo > 0 ? -1 : sopra); gl.uniform1i(u.uAperto, aperto);
      const centroLente = proietta(lente.cx, lente.cy);
      gl.uniform2f(u.uLenteSchermo, centroLente[0], centroLente[1]);
      for (let passo = 0; passo < 3; passo++) { gl.uniform1i(u.uPasso, passo); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, N); }
      if (rLente > 2) {
        gl.useProgram(disco.p); gl.bindVertexArray(vaoDisco); gl.uniform1i(disco.u.uPasso, 2); quadro();
        gl.useProgram(die.p); gl.bindVertexArray(vaoDie); gl.uniform1i(u.uPasso, 3); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, N);
      }
    }
    gl.bindVertexArray(null);
  }

  // ---- senza WebGL2: stesse posizioni e stessi colori, ma calcolati una volta per die sotto una luce ferma
  let vivi = [], spenti = [], tramaPiatta = null;
  const figurine = new Map();
  const css = (c, k = 1) => `rgb(${c.map((v) => Math.round(255 * Math.min(1, v * k))).join()})`;
  function coloraPiatto() {
    const buio = [0.092, 0.075, 0.122], luce = [-0.4, -0.5, 1.15], unita = (v) => { const l = Math.hypot(...v); return v.map((q) => q / l); };
    vivi = []; spenti = [];
    for (let i = 0; i < N; i++) {
      const x = pos[i * 6 + 3] / raggio, y = pos[i * 6 + 4] / raggio, seme = stat[i * 4 + 1], passo = 0.56 + (seme - 0.5) * 0.16;
      const L = unita([luce[0] - x, luce[1] - y, luce[2]]), V = unita([-x, -y, 3]), a = L[0] + V[0], b = L[1] + V[1], n = (L[2] + V[2]) / Math.hypot(a, b, L[2] + V[2]);
      const film = pellicola((spessore(Math.sqrt(stat[i * 4 + 3]), passo) + 38 * (seme - 0.5)) * (0.82 + 0.18 * n)), periodo = 900 + 1200 * passo;
      const r1 = spettroDi(Math.abs(a) * periodo), r2 = spettroDi(Math.abs(b) * periodo), k1 = 0.03 + 0.97 * Math.exp(-b * b * 7), k2 = 0.03 + 0.97 * Math.exp(-a * a * 7);
      const irid = [0, 1, 2].map((q) => 0.82 * (film[q] ** 1.2 * (0.25 + 0.66 * n ** 4) + 0.33 * (r1[q] * k1 + r2[q] * k2)));
      vivi.push(css(irid.map((v, q) => buio[q] + v))); spenti.push(css(irid.map((v, q) => buio[q] * 1.5 + v * 0.11)));
    }
  }
  function figurina(i) {                                // il die visto da vicino, disegnato quando serve
    let f = figurine.get(i);
    if (!f) { if (figurine.size > 500) figurine.clear(); f = document.createElement('canvas'); miniatura(f, D[i], 96); figurine.set(i, f); }
    return f;
  }
  function disegnaPiatto(ingrandisci, rLente) {
    const g = g2, z = zoomOra.z, ox = zoomOra.centro[0] + (rett.x + rett.w / 2 - zoomOra.perno[0]) * z, oy = zoomOra.centro[1] + (rett.y + rett.h / 2 - zoomOra.perno[1]) * z;
    const suWafer = vista === 'wafer' || vista === 'tipi', limiti = (v) => Math.min(1, Math.max(0, v));
    g.setTransform(tela.width / W, 0, 0, tela.height / H, 0, 0); g.globalAlpha = 1; g.clearRect(0, 0, W, H);
    if (fondo > 0) { g.globalAlpha = limiti(fondo * 1.7); g.fillStyle = 'rgb(17,14,23)'; g.fillRect(0, 0, W, H); }
    const arriva = dischiPrima.length || volo < 1 ? limiti((volo - 0.32) / 0.5) : 1;
    for (const d of dischi) {
      g.globalAlpha = arriva * (1 - fondo * 0.9); g.beginPath(); g.arc(ox + d.x * z, oy + d.y * z, d.r * z, 0, 7);
      g.fillStyle = 'rgb(44,35,42)'; g.fill(); g.lineWidth = Math.max(1.5, d.r * 0.012); g.strokeStyle = 'rgb(214,184,120)'; g.stroke();
    }
    const tinte6 = [0, 1, 2, 3, 4, 5].map((q) => css([...tinte.slice(q * 3, q * 3 + 3)])), aTinta = tinta > 0.5;
    for (const strato of [0, 1]) for (let i = 0; i < N; i++) {
      const acceso = !accese || accese[i] ? 1 : 0; if (acceso !== strato) continue;
      const c = limiti((comparsa * 1.25 - stat[i * 4 + 3]) / 0.25); if (c <= 0) continue;
      const t = dolce(limiti(volo * 1.6 - stat[i * 4] * 0.6)), q = i * 6;
      const l = (pos[q + 2] + (pos[q + 5] - pos[q + 2]) * t) * z, x = ox + (pos[q] + (pos[q + 3] - pos[q]) * t) * z, y = oy + (pos[q + 1] + (pos[q + 4] - pos[q + 1]) * t) * z;
      if (x < -l || y < -l || x > W + l || y > H + l) continue;
      g.globalAlpha = (aTinta && fondo === 0 ? (acceso ? 0.86 : 0.09) : 1) * c * (i === aperto ? 1 : 1 - (suWafer ? 0.76 : 1) * fondo);
      if (l > 34 && !aTinta) g.drawImage(figurina(i), x - l / 2, y - l / 2, l, l);
      else { g.fillStyle = aTinta ? tinte6[stat[i * 4 + 2] | 0] : acceso ? vivi[i] : spenti[i]; g.fillRect(x - l / 2, y - l / 2, l, l); }
    }
    if (aperto >= 0 && mostra > 0 && tramaPiatta) {
      const l = pos[aperto * 6 + 5] * z; g.globalAlpha = mostra; g.imageSmoothingQuality = 'high';
      g.drawImage(tramaPiatta, ox + pos[aperto * 6 + 3] * z - l / 2, oy + pos[aperto * 6 + 4] * z - l / 2, l, l);
    }
    g.globalAlpha = 1;
    if (rLente > 2) {
      const cx = ox + lente.cx, cy = oy + lente.cy;
      g.save(); g.beginPath(); g.arc(cx, cy, rLente, 0, 7); g.clip(); g.fillStyle = 'rgb(22,18,29)'; g.fillRect(cx - rLente, cy - rLente, rLente * 2, rLente * 2);
      for (let i = 0; i < N; i++) {
        const dx = (pos[i * 6 + 3] - lente.x) * ingrandisci, dy = (pos[i * 6 + 4] - lente.y) * ingrandisci, l = pos[i * 6 + 5] * ingrandisci;
        if (Math.max(Math.abs(dx), Math.abs(dy)) > rLente + l) continue;
        g.globalAlpha = !accese || accese[i] ? 1 : 0.25; g.drawImage(figurina(i), cx + dx - l / 2, cy + dy - l / 2, l, l);
        if (i === sopra) { g.globalAlpha = 1; g.lineWidth = 2; g.strokeStyle = 'rgb(255,247,219)'; g.strokeRect(cx + dx - l / 2, cy + dy - l / 2, l, l); }
      }
      g.restore();
    }
  }

  // Quando serve un altro quadro: sempre se qualcosa si muove, altrimenti 30 volte al secondo per il riflesso
  function inMoto() {
    return volo < 1 || cambio < 1 || (comparsaDa >= 0 && comparsa < 1) || tinta !== tintaVerso || pochi !== pochiVerso || fondo !== fondoVerso ||
      (aperto >= 0 && corrente < 1) || viaggio || puntatore;
  }
  let salto = false;
  function ciclo(ora) {
    requestAnimationFrame(ciclo);
    if (!vivo || document.hidden) return;
    if (ridotto()) { if (!sporco && !inMoto()) return; }
    else if (!inMoto() && !sporco) { salto = !salto; if (salto) return; }
    // se il computer fatica, meglio meno pixel che un movimento a scatti
    const passato = ora - ultimo;
    if (inMoto() && passato < 250 && comparsa > 0) lenti = passato > 42 ? lenti + 1 : Math.max(0, lenti - 2);
    if (lenti > 14 && qualita > 0.5) { qualita = Math.max(0.5, qualita * 0.75); lenti = 0; ridimensiona(); }
    sporco = false;
    disegna(ora);
  }
  requestAnimationFrame(ciclo);
  function ridimensiona() {
    dpr = Math.min(2, window.devicePixelRatio || 1);
    if (W * H * dpr * dpr > 6.5e6) dpr = Math.sqrt(6.5e6 / (W * H));
    dpr *= qualita;
    const pw = Math.round(W * dpr), ph = Math.round(H * dpr);
    if (tela.width !== pw || tela.height !== ph) { tela.width = pw; tela.height = ph; }
  }

  // ---- comandi
  return {
    dati(dati) {
      D = dati; N = D.length;
      pos = new Float32Array(N * 6); stat = new Float32Array(N * 4); piante = new Float32Array(N * 4); luci = new Float32Array(N * 2).fill(1);
      celle = celleWafer(D); tipi = celleTipi(D);
      D.forEach((r, i) => {
        stat[i * 4 + 1] = (semeDi(r.n) % 100000) / 100000;
        stat[i * 4 + 2] = ORDINE_TIPI.indexOf(r.k) + 0.5;
        stat[i * 4 + 3] = (i / N) * 0.999;
        const meta = Math.max(1, Math.ceil(r.c / 2)), grafica = r.gpu ? 0.27 : 0;
        const righe = Math.max(1, Math.round(Math.sqrt(meta / ((0.9 - grafica) / 0.36))));
        piante.set([Math.max(1, Math.ceil(meta / righe)), righe, grafica, Math.min(0.3, 0.1 + 0.03 * Math.log2(1 + (r.l || 0.5)))], i * 4);
      });
      vai(vista, true); carica(true);
    },
    appari() { comparsa = 0; comparsaDa = performance.now(); sporco = true; },
    misura() {
      const box = tela.parentElement.getBoundingClientRect(), f = finestra.getBoundingClientRect();
      const r = { x: f.left - box.left, y: f.top - box.top, w: f.width, h: f.height };
      const lontani = (a, b) => Math.abs(a - b) > 0.5, taglia = lontani(r.w, rett.w) || lontani(r.h, rett.h);
      if (!taglia && !lontani(W, box.width) && !lontani(H, box.height) && !lontani(r.x, rett.x) && !lontani(r.y, rett.y)) return false;
      W = box.width; H = box.height; rett = r; ridimensiona();
      if (N) { if (taglia) vai(vista, true); disegna(performance.now()); }   // i chip si ridispongono solo se cambia lo spazio per loro
      sporco = true; return true;
    },
    // La tela passa dalla sezione allo schermo intero e ritorno: si sposta solo l'origine
    sposta(dx, dy, w, h) {
      W = w; H = h; rett = { ...rett, x: rett.x + dx, y: rett.y + dy };
      ridimensiona(); disegna(performance.now());
    },
    vista: (nome) => { if (nome !== vista) vai(nome, false); },
    scala: () => scala,
    evidenzia(maschera, quanti) {
      for (let i = 0; i < N; i++) { luci[i * 2] += (luci[i * 2 + 1] - luci[i * 2]) * cambio; luci[i * 2 + 1] = !maschera || maschera[i] ? 1 : 0; }
      accese = maschera; cambio = 0; cambioDa = performance.now(); pochiVerso = maschera && quanti <= 60 ? 1 : 0;
      if (gl) { gl.bindBuffer(gl.ARRAY_BUFFER, bLuce); gl.bufferData(gl.ARRAY_BUFFER, luci, gl.DYNAMIC_DRAW); }
      sporco = true;
    },
    tinte(colori) { colori.forEach((c, i) => tinte.set(c, i * 3)); sporco = true; },
    punta(x, y, dito = false) {                                       // restituisce il processore sotto il puntatore
      if (x === null) { puntatore = null; sopra = -1; sporco = true; return -1; }
      puntatore = { x, y, dito };
      if (!N || volo < 0.999) return -1;
      const [a, b] = sulPiano(x, y);
      sopra = vicino(a, b, Math.max(26, latoDie * 1.6));
      return sopra;
    },
    riposa(i) { riposo = i; if (!puntatore) sopra = i; sporco = true; },
    lenteVisibile(si) { lente.visibile = si; sporco = true; },
    posizione(i) { const [x, y] = proietta(pos[i * 6 + 3], pos[i * 6 + 4]); return { x, y, lato: pos[i * 6 + 5] * zoomOra.z }; },
    proietta,
    apri(i, dove, daVicino) {                           // entra nel chip; se uno è già aperto ci si vola
      const dentro = aperto >= 0 && fondo > 0.95 && fondoVerso === 1 && !ridotto();
      const punti = Math.max(512, Math.min(1024, Math.round(dove.lato * dpr / qualita)));
      const trama = gl ? dipingiPianta(D[i], pianta(D[i]), punti) : illumina(dipingiPianta(D[i], pianta(D[i]), Math.min(640, punti)), D[i]);
      puntatore = null; sporco = true; bersaglio = dove; correnteDa = -1;
      if (dentro) {
        const K = Math.min(W, H), partenza = viaggio ? viaggio.a : aperto, z = dove.lato;
        const punto = (q) => [pos[q * 6 + 3], pos[q * 6 + 4], K * pos[q * 6 + 5] / z];
        const v = percorso(punto(partenza), punto(i));
        viaggio = { a: i, trama, percorso: v.punto, da: performance.now(), ms: Math.min(1900, 750 + 170 * v.lungo) };
        return;
      }
      viaggio = null; caricaTrama(trama); aperto = i; mostra = 0; corrente = 0;
      fondoInizio = daVicino ? 0.35 : fondo; fondo = fondoInizio; fondoVerso = 1; fondoDa = performance.now(); fondoDurata = 1500;
    },
    ridisponi(dove) { bersaglio = dove; sporco = true; },
    chiudi() { if (viaggio) { if (viaggio.trama) caricaTrama(viaggio.trama); aperto = viaggio.a; viaggio = null; } fondoInizio = fondo; fondoVerso = 0; fondoDa = performance.now(); fondoDurata = 1050; sporco = true; },
    sottoZoom(x, y) {                                   // quale die c'è in un punto mentre si è dentro il wafer
      if (vista !== 'wafer' && vista !== 'tipi') return -1;
      const a = zoomOra.perno[0] + (x - zoomOra.centro[0]) / zoomOra.z, b = zoomOra.perno[1] + (y - zoomOra.centro[1]) / zoomOra.z;
      const [px, py] = sulPiano(a, b); return vicino(px, py, latoDie * 0.62, false);
    },
    attivo(si) { vivo = si; if (si) sporco = true; },
    ridisegna() { sporco = true; },
  };
}
