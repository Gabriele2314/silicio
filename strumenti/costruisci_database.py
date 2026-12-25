"""Costruisce processori.json a partire dalle fonti e dalle tabelle curate.

Uso: python3 -I strumenti/costruisci_database.py CARTELLA_CSV FILE_JSON
"""
import collections
import json
import math
import os
import re
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fonti import leggi, pulisci, numero, ghz, chiave_intel, chiave_amd  # noqa: E402
import regole  # noqa: E402
import soc  # noqa: E402
import curati  # noqa: E402

MASSIMO = 171118          # il punteggio piu' alto fra i processori singoli misurati = 100
X64, X86, MISTO = regole.X64, regole.X86, regole.MISTO


# --------------------------------------------------------------------- utilita'
def intero(t):
    v = numero(t)
    return int(v) if v else None


def anno_da(t):
    """Anno da "Q1'23", '3/15/2021', '4/22/26', '6/25', 'Q216', '2Q18', '2023'."""
    t = (t or '').strip()
    if not t:
        return None
    for rx in (r"'(\d\d)$", r'^\d+/\d+/(\d{4})$', r'^\d+/\d+/(\d\d)$', r'^\d+/(\d\d)$', r'^Q\d(\d\d)$', r'^\dQ(\d\d)$', r'(\d{4})$'):
        m = re.search(rx, t)
        if m:
            a = int(m.group(1))
            return a if a > 1900 else (2000 + a if a < 60 else 1900 + a)
    return None


def visto(t):
    m = re.search(r'(\d{4})', t or '')
    return int(m.group(1)) if m else None


def pulisci_nm(t):
    t = pulisci(t)
    if not t:
        return None
    if re.search(r'intel \d', t, re.I):
        return re.search(r'intel \w+', t, re.I).group().replace('INTEL', 'Intel').replace('intel', 'Intel')
    m = re.search(r'(\d+(?:\.\d+)?)\s*nm', t, re.I)
    if m:
        return m.group(1).replace('.', ',') + ' nm'
    m = re.search(r'N(\d)', t)
    return m.group(1) + ' nm' if m else None


def socket_pulito(t):
    t = pulisci(t)
    if not t or t.lower() in ('unknown', 'na', 'n/a', 'none'):
        return None
    t = re.split(r'[.,;/]| and ', t)[0].strip()
    t = re.sub(r'^(FCLGA|PLGA)\s?(\d+)', r'LGA\2', t)
    t = re.sub(r'^LGA (\d+)', r'LGA\1', t)
    t = re.sub(r'^LGA(\d+)-\d$', r'LGA\1', t)
    t = re.sub(r'^LGA2011-v3$', 'LGA2011-3', t)
    t = re.sub(r'^Socket (?=[A-Z]{1,3}\d)', '', t)
    if re.fullmatch(r'\d+', t):
        t = 'Socket ' + t
    return t[:16]


def grafica(t, marca):
    if not t:
        return None
    t = re.sub(r'(?i)\s+graphics$', '', t).strip()
    if t.lower() in ('graphics', ''):
        return 'Intel Graphics' if marca == 'Intel' else 'Radeon Graphics'
    if re.fullmatch(r'R\d', t):
        t = 'Radeon ' + t
    if t == 'Radeon':
        return 'Radeon Graphics'
    if marca == 'Intel' and not t.startswith('Intel'):
        t = 'Intel ' + t
    return t.replace('graphics', 'Graphics')


# Grafica nota per famiglia, quando le fonti non la riportano. Le APU per portatili AMD ce l'hanno sempre;
# tra quelle desktop esistono versioni con la grafica disattivata, quindi lì il campo resta vuoto.
APU_PORTATILI = re.compile(r'Llano|Trinity|Richland|Kaveri|Carrizo|Bristol Ridge|Stoney Ridge|Ontario|Zacate|Desna|Kabini|Temash|Beema|Mullins|'
                           r'Raven Ridge|Picasso|Dali|Renoir|Lucienne|Cezanne|Barcelo|Rembrandt|Mendocino|Phoenix|Hawk Point|Strix|Krackan|Gorgon')


def grafica_nota(nome, marca, anno, micro, formato):
    if marca == 'Apple':
        return 'PowerVR' if re.search(r'APL0298|A[4-9]X?\b|A10X?\b', nome) else 'GPU Apple'
    if 'Snapdragon' in nome:
        return 'Qualcomm Adreno'
    m = re.search(r'BCM(2835|2836|2837|2711|2712)', nome)
    if m:
        return {'2711': 'VideoCore VI', '2712': 'VideoCore VII'}.get(m[1], 'VideoCore IV')
    if re.search(r'Exynos 2[2456]00', nome):
        return 'Samsung Xclipse'
    if 'Van Gogh' in (micro or ''):
        return 'Radeon RDNA 2'
    if marca == 'AMD' and formato == 'p' and APU_PORTATILI.search(micro or ''):
        return 'Radeon Graphics'
    return None


SOCKET_AMD = {'S1': 'Socket S1', 'G34': 'Socket G34', 'C32': 'Socket C32', 'F (1207)': 'Socket F', 'BGA (FT4)': 'FT4'}


def moda(valori):
    valori = [v for v in valori if v not in (None, '', 0)]
    return collections.Counter(valori).most_common(1)[0][0] if valori else None


def mediana(valori):
    valori = [v for v in valori if v]
    return statistics.median(valori) if valori else None


# --------------------------------------------------------------------- nomi leggibili
PAROLE = {
    'core2': 'Core 2', 'core': 'Core', 'duo': 'Duo', 'quad': 'Quad', 'extreme': 'Extreme', 'solo': 'Solo', 'xeon': 'Xeon',
    'pentium': 'Pentium', 'celeron': 'Celeron', 'atom': 'Atom', 'gold': 'Gold', 'silver': 'Silver', 'bronze': 'Bronze',
    'platinum': 'Platinum', 'ultra': 'Ultra', 'plus': 'Plus', 'mobile': 'Mobile', 'itanium': 'Itanium', 'quark': 'Quark',
    'phi': 'Phi', 'iii': 'III', 'soc': 'SoC', 'max': 'Max', 'edition': 'Edition', 'arc': 'Arc', 'dual': 'Dual', 'mv': 'MV',
    'ryzen': 'Ryzen', 'threadripper': 'Threadripper', 'epyc': 'EPYC', 'embedded': 'Embedded', 'pro': 'PRO', 'ai': 'AI',
    'max+': 'Max+', 'athlon': 'Athlon', 'sempron': 'Sempron', 'opteron': 'Opteron', 'phenom': 'Phenom', 'turion': 'Turion',
    'ii': 'II', 'neo': 'Neo', 'micro-6400t': 'Micro-6400T', 'geode': 'Geode', 'duron': 'Duron', 'fx': 'FX', 'black': 'Black',
    'with': 'con', 'series': 'Series', 'custom': 'Custom', 'apu': 'APU', 'microsoft': 'Microsoft', 'surface': 'Surface',
    'scalable': 'Scalable', 'g3': 'G3', 'creator': 'Creator', 'chassis': 'Chassis', 'go': 'Go', 'quad-core': '', 'x-series': '',
}
MINUSCOLE = re.compile(r'^(i[3579]|m[357]?|v\d|x[3579]|w[3579]|c3|e5|a\d)(-|$)')


def nome_bello(chiave, marca):
    parti = []
    for p in chiave.split():
        if p in PAROLE:
            q = PAROLE[p]
        elif re.fullmatch(r'[\d.]+[gm]hz', p):
            q = re.sub(r'([gm])hz', lambda m: ' ' + m.group(1).upper() + 'Hz', p)
        elif re.match(r'^(i[3579]|m[357]|x[357]|w[3579])-', p):
            a, b = p.split('-', 1)
            q = a + '-' + b.upper()
        elif re.fullmatch(r'v\d', p):
            q = p
        elif p.startswith('micro-'):
            q = 'Micro-' + p[6:].upper()
        else:
            q = p.upper()
        if q:
            parti.append(q)
    n = ' '.join(parti)
    if marca == 'AMD' and re.match(r'(athlon|phenom|sempron|a\d+-|e\d-|30\d\d)', chiave):
        n = re.sub(r'(\d{3,4})E$', r'\1e', n)            # AMD scrive 255e, 4850e, 3020e
    n = {'Custom 0405': 'Custom APU 0405 (Steam Deck)', 'Custom 0932': 'Custom APU 0932 (Steam Deck OLED)',
         'Custom 1772': 'Custom 1772 (Steam Machine)', 'Pentium 840': 'Pentium Extreme Edition 840',
         'Pentium 955': 'Pentium Extreme Edition 955', 'Pentium 965': 'Pentium Extreme Edition 965',
         'Pentium 4 3.46 GHz': 'Pentium 4 Extreme Edition 3.46 GHz', 'Pentium 4 3.73 GHz': 'Pentium 4 Extreme Edition 3.73 GHz'}.get(n, n)
    return f'{marca} {n}' if not n.startswith(marca) else n


# --------------------------------------------------------------------- benchmark
def carica_benchmark(cartella):
    righe = []
    for r in leggi(cartella, 'benchmark-cpus.csv'):
        if r['CpuCount'] != '1':
            continue
        mark = numero(r['CpuMark'])
        if not mark:
            continue
        righe.append({
            'nome': pulisci(r['CpuName']), 'mark': mark, 'st': numero(r['ThreadMark']),
            'core': intero(r['Cores']), 'thread': intero(r['Threads']), 'tdp': numero(r['TDP']),
            'base': ghz(r['ClockSpeed']), 'turbo': ghz(r['TurboSpeed']), 'socket': socket_pulito(r['Socket']),
            'visto': visto(r['ReleaseDate']), 'cat': r['Category'] or ''})
    return righe


def unisci_righe(righe):
    return {
        'mark': mediana([r['mark'] for r in righe]), 'st': mediana([r['st'] for r in righe]),
        'core': moda([r['core'] for r in righe]), 'thread': moda([r['thread'] for r in righe]),
        'tdp': moda([r['tdp'] for r in righe]), 'base': moda([r['base'] for r in righe]),
        'turbo': moda([r['turbo'] for r in righe]), 'socket': moda([r['socket'] for r in righe]),
        'visto': min([r['visto'] for r in righe if r['visto']] or [0]) or None, 'cat': righe[0]['cat']}


# --------------------------------------------------------------------- Intel
SCARTA_INTEL = re.compile(
    r'^(1300|1400|1500|2\.80ghz|t1[245]00|t2050|u4100|e3000|cc150|0000|celeron u1900|celeron 1\.30ghz|pentium 5 .*|core 330|core 860|core i5-?\s?520'
    r'|core i7-610|core i5 e 520|core2 duo q6867|core2 extreme q9200|core2 duo t59?850|core i5-24050s|core i3-21050|core i3-2140|core i7-985|core i7-995x'
    r'|core i5-3170k|core i5-4670k cpt|xeon e5-2696|xeon e7- 2830|xeon @?\s?2\.00ghz|xeon 6973p-c|xeon 6975p-c|xeon platinum (8475b|8481c|8575c|8581c|8380h|8480c|8469c)'
    r'|xeon platinum p-8124|pentium 4 (3\.83|4\.00|2\.93)ghz|core i7-2630um|xeon gold 6430\s?l?x|xeon e3-1265l|pentium silver a1030|pentium t1080|pentium e6000|celeron q8300|core i7-4860eq x|pentium 0'
    r'|celeron 2\.13ghz x)$')


def normalizza_intel(k):
    k = re.sub(r'^pentium 4( extreme edition)? supporting ht technology ([\d.]+)e? ?ghz.*', r'pentium 4 \2ghz', k)
    k = re.sub(r'\b(x-series|extreme edition|supporting .*|with .*|for .*)\b', ' ', k)
    k = re.sub(r'^64-bit ', '', k)
    k = re.sub(r'^core (i[3579]) (?=\w*\d{3})', r'core \1-', k)
    k = re.sub(r'^core (i[3579])\s+(\d)', r'core \1-\2', k)
    k = re.sub(r'^xeon e e-', 'xeon e-', k)
    k = re.sub(r'^ultra ', 'core ultra ', k)
    k = re.sub(r'^mobile pentium iii - m ', 'mobile pentium iii ', k)
    k = re.sub(r'^mobile pentium 4 - m ', 'mobile pentium 4-m ', k)
    k = re.sub(r'^pentium iii mobile ', 'mobile pentium iii ', k)
    k = re.sub(r'^pentium 4 mobile ', 'mobile pentium 4-m ', k)
    k = re.sub(r'^pentium dual t', 'pentium t', k)
    k = re.sub(r'^pentium (44\d\d[uy]|5405u|6[48]05u?|6500y|65\d\d(?:u|y)?)$', r'pentium gold \1', k)
    k = re.sub(r'^celeron d (4\d0)$', r'celeron \1', k)
    k = re.sub(r'^celeron m (5\d\d|7\d\d)$', r'celeron \1', k)
    k = re.sub(r'^celeron m (3\d\d) .*', r'celeron m \1', k)
    k = re.sub(r'^core2 (\d{4})$', r'core2 duo e\1', k)
    k = re.sub(r'^core2 duo (x[679]\d00|x7[89]\d0)$', r'core2 extreme \1', k)
    k = re.sub(r'^core2 extreme qx', 'core2 extreme q', k)
    k = re.sub(r'^xeon w(35\d\d)$', r'xeon w\1', k)
    k = re.sub(r'(\d)\s+([gm]hz)$', r'\1\2', k)
    m = re.match(r'^(pentium 4|celeron|celeron m|pentium m|mobile celeron|mobile pentium 4-m) (1\d00|[6-9]00)mhz$', k)
    if m and m.group(1) in ('pentium 4', 'pentium m', 'celeron m', 'mobile pentium 4-m'):
        k = f'{m.group(1)} {int(m.group(2)) / 1000:.2f}ghz'
    return re.sub(r'\s+', ' ', k).strip()


# schede Intel con un dato sbagliato
MICRO_GIUSTE = {'pentium 4 3.46ghz': 'Gallatin'}
NM_GIUSTI = {'pentium d1517': '14 nm', 'pentium d1519': '14 nm'}


def scheda_ark(r):
    base = ghz(r['Processor Base Frequency']) or ghz(r['Performance-core Base Frequency'])
    turbo = (ghz(r['Max Turbo Frequency']) or ghz(r.get('Performance-core Max Turbo Frequency')) or
             ghz(r.get('Burst Frequency')))
    gpu = pulisci(r.get('GPU Name‡') or '')
    gpu = re.sub(r'^Intel ', '', gpu)
    gpu = re.sub(r'\s*(eligible|for .*)$', '', gpu)
    p, e, l = (intero(r['# of Performance-cores']), intero(r['# of Efficient-cores']), intero(r['# of Low Power Efficient-cores']))
    core = intero(r['Total Cores'])
    if core and p and e is not None and p + (e or 0) + (l or 0) != core:
        p = e = l = None
    micro = re.sub(r'^Products formerly ', '', pulisci(r['Code Name'])) or None
    if micro == 'KABY LAKE':
        micro = 'Kaby Lake R'
    return {
        'anno': anno_da(r['Launch Date']), 'core': core,
        # per i Pentium 4 e coetanei la scheda dice solo se c'e' l'Hyper-Threading
        'thread': intero(r['Total Threads']) or (core and 2 * core if (r.get('Intel® Hyper-Threading Technology ‡') or '').strip() == 'Yes' else None),
        'P': p, 'E': e, 'L': l, 'base': base, 'turbo': turbo,
        'tdp': numero(r['TDP']) or numero(r['Processor Base Power']) or numero(r.get('Scenario Design Power (SDP)')),
        'mtp': numero(r['Maximum Turbo Power']), 'micro': micro,
        'nm': pulisci_nm(r['CPU Lithography'] or r['Lithography']), 'socket': socket_pulito(r['Sockets Supported']),
        'gpu': gpu or None, 'cache': cache_mb(r['Cache']), 'seg': r['Vertical Segment'], 'coll': pulisci(r['Product Collection']),
        'x64': (r.get('Intel® 64 ‡') or '').strip(), 'isa': pulisci(r.get('Instruction Set') or '')}


def cache_mb(t):
    m = re.search(r'([\d.]+)\s*(MB|KB|M\b|K\b)', t or '', re.I)
    if not m:
        return None
    v = float(m.group(1))
    if m.group(2).upper().startswith('K'):
        v /= 1024
    return round(v, 2) if v else None


def intel(cartella, bench):
    gruppi = collections.defaultdict(list)
    for r in bench:
        if 'intel' in r['nome'].lower() or re.match(r'^(ultra \d|celeron dual-core t|pentium dual-core)', r['nome'], re.I):
            k = normalizza_intel(chiave_intel(re.sub(r'(?i)dual-core ', '', r['nome'])))
            if SCARTA_INTEL.match(k):
                continue
            gruppi[k].append(r)
    ark = {}
    for r in leggi(cartella, 'intel-cpus.csv'):
        k = normalizza_intel(chiave_intel(r['CpuName']))
        s = scheda_ark(r)
        if not s['core'] and not s['base']:
            continue
        if k in ark:                     # doppioni: si tiene la scheda piu' completa
            if sum(v is not None for v in s.values()) <= sum(v is not None for v in ark[k].values()):
                continue
        ark[k] = s
    fuori = []
    for k in list(gruppi) + [k for k in ark if k not in gruppi]:
        b = unisci_righe(gruppi[k]) if k in gruppi else {}
        a = ark.get(k, {})
        reg = regole.regola_intel(k)
        micro = MICRO_GIUSTE.get(k) or a.get('micro') or (reg and reg[0])
        nm = NM_GIUSTI.get(k) or a.get('nm') or (reg and reg[1])
        esatto = 0
        if a.get('anno'):
            anno = a['anno']
        elif k in regole.ANNI:
            anno, esatto = regole.ANNI[k], 0
        elif reg and reg[2]:
            anno, esatto = reg[2], 1
        else:
            anno, esatto = b.get('visto'), 1
        if a.get('x64') == 'No' or a.get('isa') == '32-bit':
            isa = X86
        elif reg:
            isa = reg[3]
        else:
            isa = X64
        if 'itanium' in k:
            isa = 'IA-64 (64 bit)'
        core = a.get('core') or b.get('core')
        thread = a.get('thread') or b.get('thread') or core
        if thread and core and thread < core:
            thread = core
        fuori.append({
            'k': k, 'marca': 'Intel', 'nome': nome_bello(k, 'Intel'), 'anno': anno, 'anno_ind': esatto, 'core': core, 'thread': thread,
            'P': a.get('P'), 'E': a.get('E'), 'L': a.get('L'), 'isa': isa, 'micro': micro, 'nm': nm,
            'base': a.get('base') or b.get('base'), 'turbo': a.get('turbo') or b.get('turbo'),
            'tdp': a.get('tdp') or b.get('tdp'), 'mtp': a.get('mtp'), 'socket': a.get('socket') or b.get('socket'),
            'gpu': a.get('gpu'), 'cache': a.get('cache'), 'mark': b.get('mark'), 'st': b.get('st'),
            'seg': a.get('seg') or '', 'cat': b.get('cat', ''), 'scheda': bool(a)})
    return fuori


# --------------------------------------------------------------------- AMD
SCARTA_AMD = re.compile(
    r'^(ryzen 7 edition|ryzen 7 extreme|ryzen 9 3950h|epyc (9r45|9r05|9b45|9d25)|epyc-milan.*|athlon xp pro3.*|athlon 64 fx-(34|59)|athlon|athlon mp|athlon xp|athlon xp-m|athlon 4'
    r'|phenom 2 .*|phenom ultra.*|phenom ii x4 (12000|8700e|25\d+)|fx-870k|athlon xp-m \(?lv.*|k7|k6.*|geode|opteron|epyc|sempron|eng sample.*|.*100-0.*|athlon 64|athlon x2|phenom|r11'
    r'|athlon ii x4 6400e|phenom ii 42 twkr.*|.*engineering.*|syzen.*|ryzen|custom apu|athlon qi-46|athlon x2 440|athlon 64 (2200|3300|3600)\+|athlon 64 x2|turion 64 x2|sempron le|a\d+-0+|athlon 64 fx-25|phenom fx-.*|turionx2 ultra|turion x2 ultra|ryzen threadripper 2990x|ryzen \d|ryzen 5 microsoft surface|athlon x4 530|athlon x2 ls-5800|athlon xp 3400\+|ryzen 3 3500u)$')


def normalizza_amd(k):
    k = re.sub(r'\b(technology|processor|series|gfx|vega|unit|r\d+ graphics)\b', ' ', k)
    k = re.sub(r',.*$', ' ', k)
    k = re.sub(r'\s+r\d+$', '', k)
    k = re.sub(r'\bryzenai\b', 'ryzen ai', k)
    k = re.sub(r'\bfx\(tm\)-', 'fx-', k)
    k = re.sub(r'^athlon (xp|mp)(\d)', r'athlon \1 \2', k)
    k = re.sub(r'^athlon 64(\d{4})', r'athlon 64 \1', k)
    k = re.sub(r'\bmicrosoft surface\b', '', k)
    k = re.sub(r'^athlon (64 )?dual core (\d{4})\+', r'athlon 64 x2 \2+', k)
    k = re.sub(r'^athlon (1[45]00|1[6-9]00|2[0-9]00|3[0-4]00)\+$', r'athlon xp \1+', k)
    k = re.sub(r'^athlon xp-m (\d)', r'athlon xp-m \1', k)
    k = re.sub(r'^athlon mp-m ', 'athlon mp-m ', k)
    k = re.sub(r'^athlon xp (1500|1700)$', r'athlon xp \1+', k)
    k = re.sub(r'^athlon 64 x2 (be|tk|tl|ql)', r'athlon 64 x2 \1', k)
    k = re.sub(r'^(\d{4}\w*) with$', r'\1', k)
    k = re.sub(r'\s+\d+-cores?$', '', k)
    k = re.sub(r'^embedded [gr]- ', '', k)
    k = re.sub(r'^(epyc \w+) emb$', lambda m: m.group(1).replace('epyc ', 'epyc embedded '), k)
    k = re.sub(r'\bcreator\b', '', k)
    k = re.sub(r'^(ryzen (?:ai )?\d(?: pro)?) h (\d{3})$', r'\1 \2', k)      # "Ryzen 7 H 260" e' il Ryzen 7 260
    k = re.sub(r'^athlon64', 'athlon 64', k)
    k = re.sub(r'^athlon (5[02]00)$', r'athlon 64 x2 \1+', k)
    k = re.sub(r'^athlon (x2 )?(3250e|(?:4[04]|48|50)50e|(?:44|48)50b|5[02456]00b)$', r'athlon x2 \2', k)
    k = re.sub(r'^athlon (7[4-8]50)( 2\.8g)?$', r'athlon x2 \1', k)
    k = re.sub(r'^athlon x2 (2\d\de?u?)$', r'athlon ii x2 \1', k)
    k = re.sub(r'^athlon x3 (4\d\de?)$', r'athlon ii x3 \1', k)
    k = re.sub(r'^athlon x4 (6\d\de?)$', r'athlon ii x4 \1', k)
    k = re.sub(r'^athlon (neo )?x2 6850e$', 'athlon x2 6850e', k)
    k = re.sub(r'^turion ?x2 rm-|^turion rm-', 'turion x2 rm-', k)
    k = re.sub(r'^phenom ii n830 3\+1$', 'phenom ii n830', k)
    k = re.sub(r'^sempron (2[1-3]00|4[79]00)$', r'sempron x2 \1', k)
    return re.sub(r'\s+', ' ', k).strip(' -')


def chiave_scheda_amd(r):
    k = normalizza_amd(chiave_amd(re.sub(r'(?i)with wraith cooler|2 dual edition', lambda m: '2' if 'dual' in m.group().lower() else '', r['Name'])))
    s = pulisci(r['Series'])
    n = re.sub(r'^(phenom ii|athlon|phenom)\s+', '', k)
    if 'Phenom' in s:
        for t in ('X6', 'X4', 'X3', 'X2'):
            if t in s:
                return f'phenom ii {t.lower()} {n}'
        return f'phenom ii {n}'
    m = re.search(r'Athlon II (X\d)', s)
    if m:
        return f'athlon ii {m.group(1).lower()} {n}'
    if 'Athlon X4' in s:
        return f"athlon x4 {n.replace('x4 ', '')}"
    return k


def scheda_amd(r):
    nome = pulisci(r['Name'])
    gpu = pulisci(r['Graphics Model'])
    if re.search(r'discrete|required|^n/?a$|^none$', gpu, re.I):
        gpu = ''
    gpu = re.sub(r'^AMD ', '', gpu)
    gpu = re.sub(r'^Integrated ', '', gpu)
    cod = pulisci(r['Former Codename']).replace(' AM5', '')
    ff = r['Form Factor']
    return {
        'nome': nome, 'anno': anno_da(r['Launch Date']), 'core': intero(r['# of CPU Cores']), 'thread': intero(r['# of Threads']),
        'base': ghz(r['Base Clock']), 'turbo': ghz(r['Max. Boost Clock']), 'tdp': numero(r['Default TDP']),
        'cod': cod or None, 'nm': pulisci_nm(r['Processor Technology for CPU Cores']),
        'socket': socket_pulito(r['CPU Socket'] or r['Platform']), 'gpu': gpu or None,
        'cache': cache_mb(r['L3 Cache']) or cache_mb(r['L2 Cache']), 'ff': ff}


def amd(cartella, bench):
    gruppi = collections.defaultdict(list)
    for r in bench:
        n = r['nome'].replace('Embedded Ryzen V', 'AMD Ryzen Embedded V')
        if not (re.search(r'\bamd\b', n, re.I) or re.match(r'(?i)^(ryzen|athlon|turion|sempron|phenom|opteron|epyc)', n)):
            continue
        if re.search(r'(?i)syzen|100-0000', n):
            continue
        n = re.sub(r'(?i)\b(mobile technology|technology)\b', ' ', n)
        k = normalizza_amd(chiave_amd(re.sub(r'(?i)\b((?:dual|triple|quad|six|eight|twelve|sixteen)[- ]core|dual core)\b(?=\s+(?:processor\s+|mobile\s+)*[a-z]{0,3}-?\d)', ' ', n)))
        if re.match(r'(?i)^athlon 64 dual core|^athlon dual core', r['nome']):
            k = re.sub(r'^athlon (64 )?(?=\d{4}\+)', 'athlon 64 x2 ', k)
        if SCARTA_AMD.match(k) or not re.search(r'\d', k):
            continue
        gruppi[k].append(r)
    schede = {}
    for r in leggi(cartella, 'amd-cpus.csv'):
        k = chiave_scheda_amd(r)
        if k not in schede:
            schede[k] = scheda_amd(r)
    fuori = []
    for k in list(gruppi) + [k for k in schede if k not in gruppi]:
        b = unisci_righe(gruppi[k]) if k in gruppi else {}
        a = schede.get(k, {})
        reg = regole.regola_amd(k)
        micro = reg and reg[0]
        nm = (reg and reg[1]) or a.get('nm')
        ind = 0
        if a.get('anno'):
            anno = a['anno']
        elif k in regole.ANNI:
            anno = regole.ANNI[k]
        elif reg and reg[2]:
            anno, ind = reg[2], 1
            v = b.get('visto')
            if v and v >= 2010 and v > anno and v - anno <= 3 and reg[2] >= 2009:
                anno = v
        else:
            anno, ind = b.get('visto'), 1
        core = a.get('core') or b.get('core')
        thread = a.get('thread') or b.get('thread') or core
        if thread and core and thread < core:
            thread = core
        fuori.append({
            'k': k, 'marca': 'AMD', 'nome': nome_bello(k, 'AMD'), 'anno': anno, 'anno_ind': ind, 'core': core, 'thread': thread,
            'P': None, 'E': None, 'L': None, 'isa': reg[3] if reg else X64, 'micro': micro, 'nm': nm,
            'base': a.get('base') or b.get('base'), 'turbo': a.get('turbo') or b.get('turbo'), 'tdp': a.get('tdp') or b.get('tdp'),
            'mtp': None, 'socket': a.get('socket') or b.get('socket'), 'gpu': a.get('gpu'), 'cache': a.get('cache'),
            'mark': b.get('mark'), 'st': b.get('st'), 'seg': a.get('ff') or '', 'cat': b.get('cat', ''), 'scheda': bool(a)})
    return fuori



# --------------------------------------------------------------------- altri marchi
ALIAS = {
    'SDM460': 'SM4250', 'SDM662': 'SM6115', 'BENGALP': 'SM6115', 'BENGALP-IOT': 'SM6115', 'SM611': 'SM6115', 'SDM665': 'SM6125', 'QCM6125': 'SM6125',
    'SDM720G': 'SM7125', 'SDM730G': 'SM7150', 'SDMMAGPIEP': 'SM7150', 'SDM750G': 'SM7225', 'SDM765G': 'SM7250', 'SDM778G': 'SM7325',
    'SDA450': 'SDM450', 'SDA429W': 'SDM429', 'SCUBAIIOT': 'QCM2290', 'SCUBAPIIOT': 'QCM2290', 'APQ8094': 'MSM8994',
    'MTK6757': 'MT6757', 'MT8789V': 'MT6789', 'MT8789': 'MT6789', 'MT8781': 'MT6789', 'MT8781V': 'MT6789', 'MT8798Z': 'MT6983', 'MT8775': 'MT6878',
    'UMS9230': 'T606', 'UMS9230E': 'T606', 'UMS9230H': 'T606', 'UMS9230S': 'T606', 'UMS9230T': 'T606', 'UMS9620': 'T760', 'UMS9620S': 'T760',
    'UMS9621S': 'T765', 'UMS9632': 'T8300', 'UIS7885': 'T820', 'UIS7862A': 'T618', 'UIS7862S': 'T618', 'UIS7861': 'T610', 'T610S': 'T610',
    'UIS8581A': 'SC9863A', 'UIS8581E': 'SC9863A', 'SL8541E': 'SC9832E', 'SUN50IW6': 'H6', 'SUN8IW7': 'H3', 'SMDK4X12': 'EXYNOS4412',
    'ODROID-N2PLUS': 'S922X',
}
NOMI_SNAPDRAGON = [
    ('SNAPDRAGON 435', 'MSM8940'), ('SNAPDRAGON 662', 'SM6115'), ('SNAPDRAGON 7325', 'SM7325'), ('SNAPDRAGON 8 GEN2', 'SM8550'),
    ('SNAPDRAGON 8350', 'SM8350'), ('SNAPDRAGON 835', 'MSM8998'), ('SNAPDRAGON 845', 'SDM845'), ('SNAPDRAGON 855', 'SM8150'),
    ('SNAPDRAGON 860', 'SM8150-AC'), ('SNAPDRAGON888', 'SM8350'), ('SNAPDRAGON 808', 'MSM8992'), ('SNAPDRAGON 810', 'MSM8994'), ('天玑900', 'MT6877'),
    ('TENSOR G6', 'TENSORG6'), ('TENSOR G5', 'TENSORG5'), ('TENSOR G4', 'TENSORG4'), ('TENSOR G3', 'TENSORG3'), ('TENSOR G2', 'TENSORG2'),
    ('KOMPANIO ULTRA 910', 'MT8196'), ('KOMPANIO 838', 'MT8188'), ('KOMPANIO 500', 'MT8183'), ('SG8275', 'SG8275P'), ('INC 450', 'SDM450'),
    ('KIRIN 925', 'KIRIN920'), ('H728', 'A523'), ('S905Y5', 'S905X5')]
# misure palesemente sbagliate nella fonte (emulatori, prototipi): si usa la stima
MISURE_ANOMALE = {'Samsung Exynos 4412': 380, 'Allwinner A13': 70, 'Qualcomm Snapdragon 8 Elite Gen 5': 15000, 'Google Tensor G6': 13000}
# chip mai misurati: stima per confronto con i parenti stretti, sulla stessa scala dei misurati
STIME = {
    'Qualcomm Snapdragon 685': 3550, 'Qualcomm QCS8250': 6400, 'Qualcomm QCS605': 2700, 'Qualcomm Snapdragon XR2': 6300, 'Qualcomm Snapdragon G1': 2500,
    'Qualcomm Snapdragon 626': 2050, 'Qualcomm Snapdragon 610': 560, 'MediaTek MT6595': 1000, 'MediaTek Helio X30': 2600, 'MediaTek Helio P30': 1850,
    'MediaTek Dimensity 6100+': 4100, 'MediaTek Dimensity 1000L': 5600, 'MediaTek MT8135': 550, 'Samsung Exynos 5260': 640, 'Samsung Exynos 5410': 680,
    'Samsung Exynos 7872': 1750, 'Samsung Exynos 7883': 1800, 'Samsung Exynos 9609': 2600, 'Samsung Exynos W1000': 1500, 'HiSilicon Kirin 920': 900,
    'HiSilicon Kirin 9000S': 7000, 'HiSilicon Kirin 9010': 7400, 'HiSilicon Kirin 9020': 8500, 'HiSilicon Kirin 8000': 5200, 'Unisoc T619': 2800,
    'Unisoc Tiger T740': 3200, 'Unisoc T750': 4100, 'Unisoc Tanggula T770': 5000, 'Unisoc T7250': 2850, 'Unisoc T7280': 2900, 'Unisoc T8100': 4100,
    'Unisoc T8200': 4700, 'Unisoc T9100': 5600, 'Spreadtrum SC9860': 1500, 'Rockchip RK3588S': 4500, 'Allwinner A80': 900, 'Amlogic A311D': 2150,
    'Amlogic S928X': 1800, 'NVIDIA Tegra X2': 1900, 'NVIDIA Jetson Orin': 6895, 'NVIDIA Jetson Xavier': 4600}
SCARTA_ALTRI = re.compile(
    r'(?i)virtual|^virt-|kvm|qemu|ranchu|stratovirt|^do-|general purpose|jmjwoa|^arm - |armv[78]|^qti$|^qualcomm$|^rockchip$|^amlogic$'
    r'|^mediatek$|^arm (cortex|krait|kryo|falkor|oryon|firestorm|avalanche|exynos|neoverse|x-gene|ft|huawei|kunpeng)|unprovisioned|hylia')
CORTI = {'S4', 'S5', 'S6', 'T7', 'S7D', 'SM1', 'SC2', 'SUN'}


def trova_soc(nome):
    u = nome.upper()
    for testo, sigla in NOMI_SNAPDRAGON:
        if testo in u:
            return sigla
    u = re.sub(r'\b(MSM|APQ) (\d{4})', r'\1\2', u)
    u = re.sub(r'UNIVERSAL\s?(\d{4})', r'EXYNOS\1', u)
    toks = [t for t in re.split(r'[^A-Z0-9+\-_]+', u) if t]
    for t in toks:
        for v in (t, ALIAS.get(t), re.split(r'[-_/]', t)[0], ALIAS.get(re.split(r'[-_/]', t)[0]), re.sub(r'^AML(?=[AST]\d)', '', t)):
            if v and v in soc.PER_SIGLA:
                if len(v) <= 3 or v in CORTI or re.fullmatch(r'[AH]\d\d?\d?T?', v):
                    marca = soc.PER_SIGLA[v]['marca'].upper()
                    if marca not in u and not (marca == 'ALLWINNER' and 'SUN' in u) and v != 'S922X':
                        continue
                return v
    for t in toks:
        m = re.match(r'(MT\d{4}|SM\d{4}|SDM\d{3}|MSM\d{4}|APQ\d{4}|S5E\d{4}|RK\d{4}|SC\d{4}|EXYNOS\d+)', t)
        if m:
            v = ALIAS.get(m.group(1), m.group(1))
            if v in soc.PER_SIGLA:
                return v
    j = re.sub(r'[^A-Z0-9]', '', u)
    m = re.search(r'EXYNOSE?(\d{3,4})|KIRIN(\d{3,4}S?)|TEGRAT?(\d{3})|(HI\d{4}\w*)', j)
    if m:
        g = m.groups()
        v = (g[0] and 'EXYNOS' + g[0]) or (g[1] and 'KIRIN' + g[1]) or (g[2] and 'TEGRA' + g[2]) or g[3]
        return v if v in soc.PER_SIGLA else None
    return None


ISA_BREVE = {'8': 'ARMv8 (64 bit)', '9': 'ARMv9 (64 bit)', 'X': X64, 'Y': X86}

# punti per core delle architetture ARM, dedotti dai chip misurati: servono solo per i SoC mai misurati
PER_CORE = {'ARM11': 22, 'Cortex-A5': 45, 'Cortex-A7': 100, 'Cortex-A8': 70, 'Cortex-A9': 110, 'Scorpion': 100, 'Krait': 170, 'Cortex-A15': 290,
            'Cortex-A17': 220, 'Cortex-A35': 119, 'Cortex-A53': 150, 'Cortex-A57': 330, 'Denver': 600, 'Carmel': 900, 'Cortex-A55': 230}


def specifica_core(testo):
    """'4P+4E' -> (4, 4, None)"""
    v = {t: int(n) for n, t in re.findall(r'(\d+)([PEL])', testo or '')}
    return v.get('P'), v.get('E'), v.get('L')


def watt(testo):
    """'15*' -> (15.0, 1) dove 1 = stima"""
    testo = testo.strip()
    if not testo:
        return None, 1
    return float(testo.rstrip('*').replace(',', '.')), int(testo.endswith('*'))


def vuoto(**k):
    base = dict.fromkeys(('P', 'E', 'L', 'base', 'turbo', 'tdp', 'mtp', 'socket', 'gpu', 'cache', 'mark', 'st', 'k2', 'so', 'alias', 'mark_st', 'tdp_st'))
    base.update({'anno_ind': 0, 'seg': '', 'cat': '', 'scheda': True})
    base.update(k)
    base['k'] = base.get('k') or base['nome'].lower()
    return base


def altri(cartella, bench, presi):
    fuori = []
    resto = [r for r in bench if id(r) not in presi]
    usati = set()

    # Apple
    for riga in curati.APPLE.strip().splitlines():
        sigla, nome, anno, core, det, isa, micro, nm, f, w, tipo, tipo2, formato, so = riga.split('|')
        m = re.fullmatch(r'(M\d.*) (\d+)', sigla)
        rx = re.compile(r'APPLE ' + re.escape(m.group(1)) + r'(?: ' + m.group(2) + r' CORE.*)$' if m else r'APPLE ' + re.escape(sigla) + r'$')
        rr = [r for r in resto if rx.search(re.sub(r'^ARM ', '', r['nome'].upper()))]
        usati.update(id(r) for r in rr)
        b = unisci_righe(rr) if rr else {}
        p, e, l = specifica_core(det)
        t, ts = watt(w)
        fuori.append(vuoto(nome=nome, marca='Apple', anno=int(anno), core=int(core), thread=int(core), P=p, E=e, isa=ISA_BREVE[isa], micro=micro, nm=nm,
                           turbo=float(f) if f else None, tdp=t, tdp_st=ts, tipo=tipo, k2=tipo2, formato=formato, so=so, mark=b.get('mark'), st=b.get('st')))

    # Snapdragon per PC, Zhaoxin, Hygon, VIA, NXP...
    for riga in curati.VARI.strip().splitlines():
        cerca, nome, anno, core, det, isa, micro, nm, f, w, tipo, tipo2, formato, so = riga.split('|')
        chiavi = [c.strip() for c in cerca.split(',')]
        rr = [r for r in resto if id(r) not in usati and any(c in r['nome'].upper() for c in chiavi)
              and not (nome.endswith('3350') and re.search(r'3350[EM]', r['nome']))]
        usati.update(id(r) for r in rr)
        if not rr:
            print('  (curati senza misura)', nome)
        b = unisci_righe([r for r in rr if r['core'] == int(core)] or rr) if rr else {}
        p, e, l = specifica_core(det)
        t, ts = watt(w)
        th = b.get('thread') if isa in 'XY' and b.get('thread') else int(core)
        marca = nome.split()[0]
        fuori.append(vuoto(nome=nome, marca=marca, anno=int(anno), core=int(core), thread=max(th, int(core)), P=p, E=e, isa=ISA_BREVE[isa], micro=micro, nm=nm or None,
                           turbo=float(f) if f else None, tdp=b.get('tdp') if ts and b.get('tdp') and isa in 'XY' else t, tdp_st=0 if ts and b.get('tdp') and isa in 'XY' else ts,
                           tipo=tipo, k2=tipo2, formato=formato, so=so, mark=b.get('mark'), st=b.get('st'), alias=' '.join(chiavi)))

    # Speciali (indice di potenza stimato o misurato a parte)
    for riga in curati.SPECIALI.strip().splitlines():
        nome, anno, core, det, thread, isa, micro, nm, base, turbo, w, pot, tipo, tipo2, formato, so = riga.split('|')
        p, e, l = specifica_core(det)
        marca = {'STMicroelectronics': 'STMicroelectronics', 'Raspberry': 'Raspberry Pi', 'AWS': 'AWS', 'MCST': 'MCST'}.get(nome.split()[0], nome.split()[0])
        fuori.append(vuoto(nome=nome, marca=marca, anno=int(anno), core=int(core), thread=int(thread), P=p, E=e, isa=isa, micro=micro, nm=nm or None,
                           base=float(base) if base else None, turbo=float(turbo) if turbo else None, tdp=float(w), tdp_st=1,
                           mark=float(pot.lstrip('M')), mark_st=0 if pot.startswith('M') else 1, tipo=tipo, k2=tipo2, formato=formato, so=so))

    # Storici: potenza dai MIPS
    for riga in curati.STORICI.strip().splitlines():
        nome, anno, core, thread, isa, micro, nm, f, w, mips, tipo, tipo2, formato, so = riga.split('|')
        marca = nome.split()[0]
        marca = {'MOS': 'MOS Technology', 'Texas': 'Texas Instruments', 'National': 'National Semiconductor', 'PowerPC': 'IBM / Motorola',
                 'ARM610': 'ARM', 'ARM7TDMI': 'ARM'}.get(marca, marca)
        fuori.append(vuoto(nome=nome, marca=marca, anno=int(anno), core=int(core), thread=int(thread), isa=isa, micro=micro, nm=nm, base=float(f), tdp=float(w), tdp_st=0,
                           mark=float(mips) / 20, mark_st=1, tipo=tipo, k2=tipo2, formato=formato, so=so))

    # Ampere (schede ufficiali)
    misure = {('Q64-22', 20592), ('Q64-30', 24838), ('Q80-30', 34745), ('M96-28', 29890), ('M128-26', 35265), ('M128-28', 43111), ('M128-30', 39780)}
    mis = dict(misure)
    for r in leggi(cartella, 'ampere-cpus.csv'):
        n = pulisci(r['CpuName'])
        core, fr, w = intero(r['Cores']), ghz(r['ClockSpeed']), numero(r['TDP'])
        fam = pulisci(r['Family'])
        n = re.sub(r'(?i)^ampere\s*(one|altra)?( max)?\s*', '', n)
        nome = f'{fam} {n}'
        if n in ('A192-26X', 'A192-32X'):       # gia' presenti fra i misurati
            continue
        uno = 'One' in fam
        stima = (1000 if uno else 1050) * core ** 0.76 * ((fr or 3) / 3) ** (0.95 if uno else 0.5)
        fuori.append(vuoto(nome=nome, marca='Ampere', anno=2024 if uno else (2021 if n.startswith('M') else 2020), core=core, thread=core, isa='ARMv8 (64 bit)',
                           micro='AmpereOne' if uno else 'Neoverse N1', nm='5 nm' if uno else '7 nm', turbo=fr, tdp=w, tdp_st=0 if w else 1, tipo='s', k2='', formato='s', so='srvarm',
                           mark=mis.get(n) or stima, mark_st=0 if n in mis else 1))

    # SoC per telefoni, tablet, schede
    gruppi = collections.defaultdict(list)
    for r in resto:
        if id(r) in usati or SCARTA_ALTRI.search(r['nome']):
            continue
        s = trova_soc(r['nome'])
        if s:
            usati.add(id(r))
            gruppi[soc.PER_SIGLA[s]['nome']].append(r)
    nomi_curati = {x['nome'] for x in fuori}
    for s in soc.righe():
        if s['nome'] in nomi_curati or s['nome'] in ('MediaTek MT8781', 'Raspberry Pi RP3A0 (Zero 2 W)'):
            continue
        rr = gruppi.get(s['nome'], [])
        b = unisci_righe(rr) if rr else {}
        mark, st_ = b.get('mark'), 0
        if s['nome'] in MISURE_ANOMALE:
            mark, st_, b = MISURE_ANOMALE[s['nome']], 1, dict(b, st=None)
        elif not mark:
            c = [k for k in PER_CORE if re.match(re.escape(k) + r'(?!\d)', s['micro'])]
            if s['nome'] in STIME:
                mark, st_ = STIME[s['nome']], 1
            elif c and '+' not in s['micro']:
                mark, st_ = PER_CORE[c[0]] * s['core'] ** 0.9, 1
            else:
                print('  (SoC senza misura, saltato)', s['nome'])
                continue
        det = re.findall(r'(\d+)x', s['micro'])
        p = e = None
        if ' + ' in s['micro'] or len(det) > 1:
            pezzi = [int(re.match(r'(\d+)x', t.strip()).group(1)) if re.match(r'\d+x', t.strip()) else 1
                     for t in re.sub(r'^.*\(|\).*$', '', s['micro']).split(' + ')]
            piccoli = [i for i, t in enumerate(re.sub(r'^.*\(|\).*$', '', s['micro']).split(' + ')) if re.search(r'A5\d\d?\b|A7\b|A35|A53|A520|A510', t)]
            e = sum(pezzi[i] for i in piccoli)
            p = s['core'] - e
            if not e or p < 1 or sum(pezzi) != s['core']:
                p = e = None
        anno = s['anno']
        uso, marca = s['uso'], s['marca']
        if uso == 't':
            tipo, k2, formato = 't', '', 'm'
            if s['watt'] <= 1:
                so = 'wearos'
            elif marca == 'Google':
                so = 'android-pixel'
            elif marca == 'HiSilicon' and anno >= 2018:
                so = 'harmony'
            elif s['isa'].startswith('ARMv6') or anno <= 2011:
                so = 'android-antico'
            else:
                so = 'android' if anno >= 2019 else 'android-vecchio'
            if marca == 'Qualcomm' and 'XR2' in s['nome']:
                k2 = 'g'
            if 'G3x' in s['nome'] or 'Snapdragon G1' in s['nome']:
                tipo, k2, formato = 'g', 't', 'h'
        elif uso == 'p':
            tipo, k2, formato, so = 'u', '', 'p', 'chromeos'
        else:
            tipo, k2, formato = 'e', '', 'e'
            so = 'jetson' if marca == 'NVIDIA' else 'android' if marca in ('Qualcomm', 'MediaTek') else 'armbian' if s['core'] >= 4 or anno >= 2013 else 'embarm'
        fuori.append(vuoto(nome=s['nome'], marca=marca, anno=anno, core=s['core'], thread=s['core'], P=p, E=e, isa=s['isa'], micro=s['micro'], nm=s['nm'] + ' nm',
                           turbo=b.get('base') if b.get('base') and 0.3 < b['base'] < 5 else None, tdp=s['watt'], tdp_st=1, mark=mark, mark_st=st_, st=b.get('st'),
                           tipo=tipo, k2=k2, formato=formato, so=so, alias=' '.join(s['sigle'])))
    non = [r['nome'] for r in resto if id(r) not in usati and not SCARTA_ALTRI.search(r['nome'])]
    return fuori, non


# --------------------------------------------------------------------- tipo d'uso e formato
# tipo: g gaming, u ufficio e casa, s server, w workstation, t smartphone e tablet, e embedded
# formato: d desktop, p portatile, s server, m telefono o tablet, e embedded, c console, h console portatile
def formato_da(x):
    seg, cat = x['seg'], x['cat']
    if x['marca'] == 'Intel' and seg:
        f = {'Mobile': 'p', 'Desktop': 'd', 'Workstation': 'd', 'Server': 's', 'Embedded': 'e'}.get(seg)
        if f:
            return f
    if x['marca'] == 'AMD' and seg:
        if 'Handheld' in seg:
            return 'h'
        if 'Laptops' in seg and ('Desktops' not in seg or re.search(r'\d(u|h|hs|hx|hx3d|c|m|p|s)$|^ryzen \d (pro )?(h )?\d{2,3}\b|^ryzen ai', x['k'])):
            return 'p'
        if 'Desktops' in seg:
            return 'd'
    if cat.startswith('Laptop'):
        return 'p'
    if cat.startswith('Desktop'):
        return 'd'
    if cat.startswith('Server'):
        return 's'
    return 'e' if cat.startswith('Mobile/Embedded') else None


def tipo_intel(x):
    k, f = x['k'], formato_da(x)
    c = lambda r: re.search(r, k)
    if c('quark'):
        return 'e', '', 'e'
    if c('itanium|phi|xeon max'):
        return 's', '', 's'
    if c('xeon'):
        if c(r'\d(m|mle|mre|mld)( v\d)?$'):
            return 'w', '', 'p'
        if c(r'^xeon w|^xeon 6\d\dx?$'):
            return 'w', '', 'd'
        if c(r'^xeon (e3-1|e-2|e5-1|63\d\dp|[xl]?3[0-4]\d\d\b|e?31\d\d)'):
            return 's', 'w', 's'
        return 's', 'e' if c(r'^xeon d-') else '', 's'
    if c(r'^arc g3'):
        return 'g', '', 'h'
    if c(r'^atom'):
        if c(r'^atom [cps]\d'):
            return 's', 'e', 's'
        if c(r'^atom (z|x\d-z|x3-)'):
            return 't', '', 'm'
        if c(r'^atom (n\d|\d{3}$|d\d)'):
            return 'u', '', 'p' if c(r'atom n') else 'd'
        return 'e', '', 'e'
    if c(r'^core2 extreme|^pentium (extreme|4 3\.(46|73)ghz)|^pentium (840|955|965)$|^core \d 2\d\dhx$'):
        return 'g', '', f or 'd'
    if c(r'^core2 quad'):
        return 'u', 'g', f or 'd'
    if c(r'^core2'):
        return 'u', '', f or ('p' if c(r'(duo|solo) [tpuls]') else 'd')
    m = re.match(r'^core (i[3579])-l?(\d+)(\w*)', k)
    if m:
        fam, num, suf = m.groups()
        alto = fam != 'i3'
        if x['socket'] in ('LGA2011', 'LGA2011-3', 'LGA2066'):
            return 'w', 'g', 'd'
        if x['socket'] == 'LGA1366':
            return 'g', 'w', 'd'
        if re.fullmatch(r'(u|l|m|q|h|g|p|t|s|tl)?e|eq|ec|uel|hre|ure|gre|pre|hl|ul|ml|pte|pqe|pfe|ef|tef', suf) or (f == 'e' and suf not in ('k', 'kf')):
            return 'e', 'u', 'e'
        if re.fullmatch(r'k|kf|ks|f|c|ka|xe', suf):
            return ('g', 'w' if fam == 'i9' else 'u', 'd') if alto else ('u', 'g', 'd')
        if suf == 'x':
            return 'g', 'w', 'd'
        if re.fullmatch(r'hx|hk|hf|hq|h|mq|qm|xm|mx|g', suf):
            return ('g', 'w' if suf in ('hx', 'xm', 'mx') else 'u', 'p') if alto else ('u', 'g', 'p')
        if suf in ('t',):
            return 'u', '', 'd'
        if f == 'd' or suf in ('s', 'b', 'r'):
            return 'u', 'g' if alto else '', 'd'
        return 'u', '', f or 'p'
    m = re.match(r'^core ultra x?(\d) (\d+)(\w*)', k)
    if m:
        fam, num, suf = m.groups()
        if suf.startswith('k') or suf == 'f':
            return 'g', 'w' if fam in '79' else 'u', 'd'
        if suf == 'hx':
            return 'g', 'w', 'p'
        if re.fullmatch(r'hl|ul|e|te|ta|hre|ue', suf) or f == 'e':
            return 'e', 'u', 'e'
        if suf in ('h', 'hr'):
            return 'u', 'g', 'p'
        if suf == '':
            return 'u', 'g', 'd'
        return 'u', '', 'd' if suf == 't' else f or 'p'
    m = re.match(r'^core ([3579]) (\d+)(\w*)', k)
    if m:
        fam, num, suf = m.groups()
        if suf.endswith('e') or f == 'e':
            return 'e', 'u', 'e'
        if suf == 'h' and fam != '3':
            return 'g', 'u', 'p'
        return 'u', '', f or 'p'
    if c(r'^n\d+$'):                              # N97 e simili stanno soprattutto nei mini PC
        return 'u', 'e' if f == 'e' else '', 'p'
    if f == 's':
        return 's', 'u', 's'
    if f == 'e' or c(r'\d{3}\w*(e|te|ue|re)$') and not c(r'edition'):
        return 'e', 'u', 'e'
    return 'u', '', f or ('p' if c(r'mobile|\d(u|y|m)$|^pentium m|^celeron m|^core (duo|solo|m)') else 'd')


def tipo_amd(x):
    k, f = x['k'], formato_da(x)
    c = lambda r: re.search(r, k)
    if c(r'^epyc'):
        return 's', 'w' if c(r'^epyc 4\d') else 'e' if c('embedded') or c(r'^epyc 3\d') else '', 's'
    if c(r'^opteron'):
        return 's', 'w' if c(r'^opteron (1\d\d|1\d{3})\b') else 'e' if c(r'^opteron x') else '', 's'
    if c('threadripper'):
        return 'w', '' if c(' pro ') else 'g', 'd'
    if c(r'embedded|^rx-|^gx-|^r-\d|^g-t|^geode|^qc-'):
        return 'e', '', 'e'
    if c(r'^ryzen ai max'):
        return 'w', 'g', 'p'
    if c(r'^ryzen (ai )?z[12]|^custom 0'):
        return 'g', '', 'h'
    if c(r'^custom 1772'):
        return 'g', '', 'c'
    if c(r'^bc-250'):
        return 'g', 'e', 'd'
    if c(r'^4700s|^a9-9820'):
        return 'u', 'g', 'd'
    if c(r'^firepro'):
        return 'w', '', 'd'
    m = re.match(r'^ryzen ai \d (pro )?(hx |h )?(pro )?(\d+)(\w*)', k)
    if m:
        if m.group(5) in ('g', 'ge'):
            return 'u', '', 'd'
        return 'u', 'g' if m.group(2) else '', 'p'
    m = re.match(r'^ryzen (\d) (pro )?(h |hx )?(\d+)(\w*)', k)
    if m:
        fam, pro, _, num, suf = m.groups()
        if len(num) < 4:
            if len(num) == 2 or fam == '3':
                return 'u', '', 'p'
            return ('g', 'u', 'p') if int(num) >= 240 and not pro else ('u', '' if pro else 'g', 'p')
        if suf in ('u', 'c', 'ce'):
            return 'u', '', 'p'
        if suf in ('h', 'hs', 'hx', 'hx3d', 's'):
            return ('u', 'w', 'p') if pro else ('g', 'w' if fam == '9' or suf.startswith('hx') else 'u', 'p')
        if suf in ('g', 'ge', 'e'):
            return 'u', '' if pro or suf == 'ge' else 'g', 'd'
        if pro and 'x3d' not in suf:
            return 'u', 'w', 'd'
        if fam == '3':
            return 'u', 'g', 'd'
        return 'g', 'w' if fam == '9' else 'u', 'd'
    if c(r'^fx-'):
        return ('u', 'g', 'p') if c(r'\dp$|^fx-75') else ('g', 'u', 'd')
    if c(r'^athlon 64 fx'):
        return 'g', '', 'd'
    if c(r'^athlon mp'):
        return 's', 'w', 's'
    if c(r'micro|^z-\d'):
        return 't', 'u', 'm'
    if c(r'^athlon (ii )?x4|^phenom (ii x[346]|x[34]|\d)|^a(10|8)-\d+k'):
        return 'u', 'g', 'd'
    if c(r'^turion|xp-m|mp-m|^phenom ii [npx]\d|neo|^[ce]-\d|^v\d{3}|\d(m|mx|p|u)$|^athlon (ii )?[lmnpt]'):
        return 'u', '', 'p'
    return 'u', '', f if f in ('d', 'p') else 'd'


# --------------------------------------------------------------------- Windows 11
# 1 = nell'elenco ufficiale di Microsoft, 2 = piu' recente dell'elenco, 0 = non supportato
# Serie elencate da Microsoft per Windows 11 25H2 (pagine Intel, AMD e Qualcomm lette il 24 dicembre 2026).
# Si interroga solo per le famiglie recenti: le più vecchie sono decise dall'elenco generale, qui sotto.
ELENCO_25H2 = {
    'Intel': r'^core ultra x?\d [123]\d\d|^core [3579] [12]\d\d|^core (i3-|3 )n3\d\d|^n(9\d|1\d\d|2\d\d)\b|^atom x7|^xeon (bronze|silver|gold|platinum) |^xeon w\d*-\d{4}|^xeon 6\d\d[a-z]*$',
    'AMD': r'^ryzen \d (pro )?([3-9]\d{3}|[12]\d\d|\d\d)(?!\d)|^ryzen ai \d (hx )?(pro )?3\d\d|^ryzen ai max\+? (pro )?3\d\d|^ryzen (ai )?z[12]|^ryzen threadripper (pro )?[3579]\d{3}|^epyc (7\d\d3|8\d\d4|9\d\d[45]|4\d\d[45])',
    'Qualcomm': r'snapdragon x2? ',
}


def windows11(x):
    """1 = negli elenchi Microsoft, 2 = non elencato ma con i requisiti, 0 = non supportato."""
    k, m, marca = x['k'], x['micro'] or '', x['marca']
    c = lambda r: re.search(r, k)
    if marca == 'Intel':
        if x['isa'] != X64 or c('^atom [^x]|^atom x[35]|quark|phi|itanium'):
            return 0
        if re.match(r'Sapphire|Emerald|Granite|Sierra|Clearwater|Meteor|Arrow|Lunar|Panther|Wildcat|Twin|Alder Lake-N|Amston|Bartlett', m):
            return 1 if c(ELENCO_25H2['Intel']) else 2
        if c(r'^atom'):
            return 0
        if re.match(r'(Coffee|Whiskey|Comet|Ice|Tiger|Rocket|Alder|Raptor|Cascade|Cooper|Gemini|Jasper|Elkhart|Cannon|Lakefield|Skylake (SP|W))', m):
            return 1
        if re.match(r'Amber', m):
            return 0 if c(r'^core (m3-7|i[57]-7)') else 1
        if re.match(r'Kaby Lake [RG]', m):
            return 1
        if m == 'Skylake':
            return 1 if c(r'^core i[79]-(7[89]\d\d|9[89]\d\d)x|^xeon (gold|silver|bronze|platinum|w-)') else 0
        return 1 if c(r'^core i[57]-7\d40x') else 0
    if marca == 'AMD':
        if x['isa'] != X64 or not m.startswith('Zen'):
            return 0
        if c(r'^athlon (3000g|300ge|320ge|300u|pro 300)'):
            return 1
        if re.match(r'Zen \((Dali)', m):
            return 0 if c('embedded') else 1
        if m.startswith('Zen ('):
            return 0
        if 'Colfax' in m:
            return 0
        if re.match(r'Zen (4|5|6)|Zen 3\+ \(Rembrandt-R|Zen 2 \(Van Gogh', m) or 'threadripper' in k and 'pro' not in k or c(r'embedded v3|^4700s|^bc-250'):
            return 1 if c(ELENCO_25H2['AMD']) else 2
        return 1
    if marca == 'Qualcomm':
        if c(r'snapdragon (850|7c|8c|8cx|sq)|microsoft sq'):
            return 1
        return 1 if c(ELENCO_25H2['Qualcomm']) else 2 if c(r'snapdragon c c1') else 0
    if marca == 'Microsoft' and c('sq[123]'):
        return 1
    return 2 if c('n1x') else 0


# --------------------------------------------------------------------- sistema operativo consigliato
UNIFICA_SO = {'android-vecchio': 'androidvecchio', 'android-antico': 'androidantico', 'android-pixel': 'pixel'}


def sistema(x):
    """Codice del sistema consigliato: i testi stanno nella pagina."""
    if x['so']:
        return UNIFICA_SO.get(x['so'], x['so'])
    k, t, P, w = x['k'], x['tipo'], x['P_grezza'], x['w11']
    vecchio32 = x['isa'] in (X86, MISTO)
    if x['isa'].startswith('ARM'):
        return 'srvarm'
    if x['isa'].startswith('IA-64'):
        return 'itanium'
    if re.search(r'quark', k):
        return 'embarm'
    if x['formato'] == 'h' and x['marca'] == 'Intel':
        return 'w11g'
    if x['formato'] == 'h' or k == 'custom 1772':
        return 'steamos'
    if re.search(r'^atom (z[256]\d\d\d?|z3[45]|x3-)', k) and x['anno'] >= 2010:
        return 'originale'
    if vecchio32:
        return 'antix32'
    if t == 's':
        return 'ubuntus' if x['anno'] >= 2014 and P >= 45 else 'debians'
    if t == 'e':
        return 'debiane' if P >= 25 else 'antix64'
    if t == 'w':
        return 'w11w' if w else 'ubuntuw' if x['anno'] >= 2013 and P >= 50 else 'mint' if P >= 40 else 'mintxfce'
    if w:
        return 'mintleggero' if P < 38 else 'w11g' if t == 'g' else 'w11u'
    if P < 22:
        return 'antix64'
    if P < 40:
        return 'mintxfce'
    return 'mintg' if t == 'g' else 'mint'


# --------------------------------------------------------------------- correzioni puntuali
# TDP sbagliati nella fonte (segnaposto da 1 W o valori di un altro modello)
TDP_GIUSTI = {
    'core2 duo l7100': 12, 'core2 duo l7800': 17, 'core2 duo e8135': 44, 'core2 duo e8235': 44, 'core2 duo e8335': 44, 'core2 duo e8435': 55, 'core2 duo p9300': 25,
    'phenom ii x4 965': 125, 'a10-6790b': 100, 'a10-6800b': 100, 'a8-6600k': 100, 'a4-7210': 15, 'a6 pro-7050b': 17, 'a8 pro-7150b': 19, 'a8-7200p': 35, 'e2-7110': 15,
    'a4-3300m': 35, 'celeron 4305ut': 15, 'xeon w-1350p': 125, 'pentium 4 3.80ghz': 115}
# date sbagliate di un anno nella fonte: i Ryzen AI 300 sono usciti a luglio 2024, i PRO a ottobre 2024
ANNI_GIUSTI = {k: 2024 for k in ('ryzen ai 9 hx 370', 'ryzen ai 9 365', 'ryzen ai 9 hx 375', 'ryzen ai 7 pro 360', 'ryzen ai 9 hx pro 370', 'ryzen ai 9 hx pro 375')}
# TDP non pubblicati: valori indicativi, segnalati come stima
TDP_STIMATI = {'4700s': 75, 'core i5-13400tef': 35, 'core i5-13400ef': 65, 'ryzen ai embedded x188': 45}
# misure impossibili per quel processore (macchine virtuali parziali, sistemi a piu' socket): si usa la stima
MISURE_X86_ANOMALE = {'epyc 8324pn', 'celeron b710', 'xeon 6980p', 'xeon e7-4809 v2', 'xeon 2.20ghz'}


# --------------------------------------------------------------------- stime
def risolvi(A, y):
    """Sistema lineare piccolo con eliminazione di Gauss."""
    n = len(y)
    M = [riga[:] + [y[i]] for i, riga in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


SATURAZIONE = 64           # con moltissimi core il benchmark non cresce piu in proporzione: valore scelto con la prova sui processori tenuti fuori


def classe(x):
    return 'grande' if x['tipo'] in ('s', 'w') else 'comune'


def caratteristiche(x):
    core = x['core']
    if x['P'] and x['E'] is not None:
        eq = x['P'] + 0.55 * (x['E'] or 0) + 0.35 * (x['L'] or 0)
    else:
        eq = core
    if classe(x) == 'grande':
        eq = eq / (1 + eq / SATURAZIONE)
    f = x['turbo'] or x['base'] or 2.5
    return [math.log2(max(eq, 0.5)), math.log2(max(x['thread'] or core, core) / core), math.log2(f), math.log2(x['tdp'] or 35)]


class Stimatore:
    """log2(indice) = costante della microarchitettura + b . caratteristiche, con pendenze distinte per server e per gli altri"""

    def __init__(self, misurati):
        self.gruppi = collections.defaultdict(list)
        for x in misurati:
            self.gruppi[(classe(x), x['marca'], x['micro'])].append((caratteristiche(x), math.log2(x['mark']), x['anno']))
        self.b, self.costanti, n = {}, {}, 4
        for c in ('grande', 'comune'):
            A, y = [[1e-3 * (i == j) for j in range(n)] for i in range(n)], [0.0] * n
            for g, v in self.gruppi.items():
                if g[0] != c or len(v) < 3:
                    continue
                mx = [statistics.fmean(r[0][i] for r in v) for i in range(n)]
                my = statistics.fmean(r[1] for r in v)
                for f, t, _ in v:
                    d = [f[i] - mx[i] for i in range(n)]
                    for i in range(n):
                        y[i] += d[i] * (t - my)
                        for j in range(n):
                            A[i][j] += d[i] * d[j]
            self.b[c] = risolvi(A, y)
        for g, v in self.gruppi.items():
            b = self.b[g[0]]
            self.costanti[g] = (statistics.median(t - sum(p * q for p, q in zip(b, f)) for f, t, _ in v), statistics.fmean(r[2] for r in v), len(v))

    def prevedi(self, x):
        g = (classe(x), x['marca'], x['micro'])
        if g in self.costanti:
            c = self.costanti[g][0]
        else:
            vicini = sorted((abs(a - x['anno']), -n, k) for (cl, m, k), (_, a, n) in self.costanti.items() if m == x['marca'] and cl == g[0])[:5]
            c = statistics.median(self.costanti[(g[0], x['marca'], k)][0] for *_, k in vicini)
        return 2 ** (c + sum(b * q for b, q in zip(self.b[g[0]], caratteristiche(x))))


def errore_stima(misurati, parti=10):
    """Errore mediano e 90esimo percentile (in punti dell'indice) su processori tenuti fuori dal calcolo."""
    ordine = sorted(misurati, key=lambda x: (hash_stabile(x['nome']), x['nome']))
    errori = []
    for i in range(parti):
        fuori = ordine[i::parti]
        s = Stimatore([x for j, x in enumerate(ordine) if j % parti != i])
        errori += [abs(10 * math.log2(s.prevedi(x) / x['mark'])) for x in fuori]
    errori.sort()
    return errori[len(errori) // 2], errori[int(len(errori) * 0.9)]


def hash_stabile(t):
    v = 0
    for c in t:
        v = (v * 131 + ord(c)) % 1000003
    return v


# --------------------------------------------------------------------- punteggi
def potenza(mark):
    """100 = il piu' veloce misurato; ogni 10 punti in meno la potenza si dimezza."""
    return 100 + 10 * math.log2(mark / MASSIMO)


def turbo_stimato(x):
    """Potenza di picco dei desktop Intel di 10a e 11a generazione, che la scheda ufficiale non riporta."""
    if x['marca'] != 'Intel' or x['formato'] != 'd' or not x['tdp'] or x['mtp'] or x['micro'] not in ('Comet Lake', 'Rocket Lake'):
        return None
    if x['tdp'] >= 95:
        return 250
    fam = re.search(r'i([3579])-', x['k'])
    if not fam:
        return None
    if x['tdp'] >= 60:
        return {'9': 224, '7': 224, '5': 140, '3': 90}[fam.group(1)]
    return {'9': 123, '7': 123, '5': 98, '3': 55}[fam.group(1)]


def watt_effettivi(x):
    picco = x['mtp'] or turbo_stimato(x)
    if picco and picco > x['tdp']:
        return math.sqrt(x['tdp'] * picco)
    if x['marca'] == 'AMD' and x['formato'] == 'd' and x['socket'] in ('AM4', 'AM5'):
        return x['tdp'] * math.sqrt(1.35)
    return x['tdp']


def efficienza(mark, w):
    return min(100, max(0, 10 * math.log2(mark / w / 2)))


# --------------------------------------------------------------------- uscita
COLONNE = ['n', 'm', 'y', 'yf', 'c', 'cc', 't', 'a', 'u', 'k', 'k2', 'f', 'w', 'wt', 'wf', 'g', 'gt', 'nm', 's', 'gpu', 'l', 'P', 'pf', 'E', 'S', 'o', 'w11', 'x', 'd']


def slug(nome):
    return re.sub(r'[^a-z0-9]+', '-', nome.lower().replace('+', '-plus').replace('µ', 'u')).strip('-')


def corto(v, cifre=2):
    if v is None:
        return None
    v = float(v)
    v = round(v, cifre) if abs(v) >= 1 or cifre == 0 else float(f'{v:.3g}')
    return int(v) if v == int(v) else v


def costruisci(cartella):
    bench = carica_benchmark(cartella)
    I, A = intel(cartella, bench), amd(cartella, bench)
    presi = {id(r) for r in bench if re.search(r'(?i)intel|\bamd\b|^embedded ryzen', r['nome'])
             or re.match(r'(?i)^(ultra \d|celeron dual-core|pentium dual-core|ryzen|athlon|turion|sempron|phenom|opteron|epyc)', r['nome'])}
    altre, _ = altri(cartella, bench, presi)
    for x in I:
        x['tipo'], x['k2'], x['formato'] = tipo_intel(x)
    for x in A:
        x['tipo'], x['k2'], x['formato'] = tipo_amd(x)
    x86 = I + A
    for x in x86:
        x.setdefault('so', None)
        x.setdefault('alias', None)
        x['mark_st'] = 0
        x['tdp_st'] = 0
        x['tdp'] = TDP_GIUSTI.get(x['k'], x['tdp'])
        x['anno'] = ANNI_GIUSTI.get(x['k'], x['anno'])
        if x['base'] and x['turbo'] and x['turbo'] < x['base']:
            x['turbo'] = None                      # la fonte scambia i due valori: il turbo vero non si conosce
        if x['tdp'] and x['tdp'] <= 1:
            x['tdp'] = None
        if not x['tdp'] and x['k'] in TDP_STIMATI:
            x['tdp'], x['tdp_st'] = TDP_STIMATI[x['k']], 1
        if x['base'] and x['base'] < 0.3 and x['anno'] > 2005:
            x['base'] = None
        if x['k'] in MISURE_X86_ANOMALE:
            x['mark'] = x['st'] = None
    # processo produttivo mancante: vale quello della famiglia, se e' uno solo
    processi = collections.defaultdict(set)
    for x in x86:
        if x['nm']:
            processi[(x['marca'], x['micro'])].add(x['nm'])
    for x in x86:
        if not x['nm'] and len(processi[(x['marca'], x['micro'])]) == 1:
            x['nm'] = min(processi[(x['marca'], x['micro'])])
    # TDP mancanti: mediana dei parenti stretti; per i server nuovi conta anche il numero di core
    for x in x86:
        if not x['tdp'] and x['tipo'] == 's' and x['anno'] >= 2024:
            v = sorted((abs(math.log2(y['core'] / x['core'])), abs(y['anno'] - x['anno']), y['tdp']) for y in x86
                       if y['marca'] == x['marca'] and y['tipo'] == 's' and y['anno'] >= 2022 and y['tdp'] and not y['tdp_st'])[:5]
            x['tdp'], x['tdp_st'] = statistics.median(t for *_, t in v), 1
        if not x['tdp'] and x['k'].startswith('ryzen ai embedded'):
            x['tdp'], x['tdp_st'] = 28, 1
        if not x['tdp']:
            for prova in (lambda y: y['micro'] == x['micro'] and y['formato'] == x['formato'] and y['core'] == x['core'],
                          lambda y: y['micro'] == x['micro'] and y['formato'] == x['formato'], lambda y: y['micro'] == x['micro'],
                          lambda y: y['marca'] == x['marca'] and y['formato'] == x['formato'] and abs(y['anno'] - x['anno']) <= 1):
                v = [y['tdp'] for y in x86 if y['tdp'] and not y['tdp_st'] and prova(y)]
                if v:
                    x['tdp'], x['tdp_st'] = statistics.median(v), 1
                    break
    misurati = [x for x in x86 if x['mark']]
    st = Stimatore(misurati)
    for x in x86:
        x['attesa'] = st.prevedi(x)
        if not x['mark']:
            x['mark'], x['mark_st'] = min(x['attesa'], MASSIMO), 1      # una stima non supera mai il piu' veloce misurato
    tutti = x86 + altre
    massimo_st = max(x['st'] for x in tutti if x['st'])
    for x in tutti:
        x['P_grezza'] = potenza(x['mark'])
        x['w11'] = windows11(x)
        x['so'] = sistema(x)
        x['eff'] = efficienza(x['mark'], watt_effettivi(x))
        x['S'] = max(0, 100 + 10 * math.log2(x['st'] / massimo_st)) if x['st'] else None
    return tutti, misurati


MARCHE = {'TI': 'Texas Instruments', 'Baikal-M': 'Baikal', 'Spreadtrum': 'Unisoc', 'Sun': 'Sun / Oracle', 'Oracle': 'Sun / Oracle'}


def riga(x):
    det = ''
    if x['P'] and x['E']:
        det = f"{x['P']}P+{x['E']}E" + (f"+{x['L']}LPE" if x['L'] else '')
    alias = x['alias'] or ''
    return [x['nome'], MARCHE.get(x['marca'], x['marca']), x['anno'], x['anno_ind'], x['core'], det, x['thread'], x['isa'], x['micro'], x['tipo'], x['k2'] or '', x['formato'],
            corto(x['tdp'], 1), corto(x['mtp'], 0) if x['mtp'] and x['mtp'] > (x['tdp'] or 0) else None, x['tdp_st'] or 0, corto(x['base']), corto(x['turbo']) if x['turbo'] != x['base'] else None,
            x['nm'], SOCKET_AMD.get(x['socket'], x['socket']),
            grafica(x['gpu'], x['marca']) or grafica_nota(x['nome'], x['marca'], x['anno'], x['micro'], x['formato']), corto(x['cache'], 1), round(x['P_grezza'], 1), x['mark_st'] or 0, corto(x['eff'], 0), corto(x['S'], 0) if x['S'] is not None else None,
            x['so'], x['w11'], alias, curati.DISPOSITIVI.get(x['nome'], '')]


def main():
    tutti, misurati = costruisci(sys.argv[1])
    visti = {}
    for x in tutti:
        s = slug(x['nome'])
        if s in visti:
            print('DOPPIONE', x['nome'], '|', visti[s])
        visti[s] = x['nome']
    tutti.sort(key=lambda x: (x['anno'], x['marca'], x['nome']))
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        f.write('[\n' + json.dumps(COLONNE))
        for x in tutti:
            f.write(',\n' + json.dumps(riga(x), ensure_ascii=False, separators=(',', ':')))
        f.write('\n]\n')
    med, p90 = errore_stima(misurati)
    print(len(tutti), 'processori;', sum(1 for x in tutti if not x['mark_st']), 'con potenza misurata;', os.path.getsize(sys.argv[2]), 'byte')
    print(f'errore delle stime su processori tenuti fuori: mediano {med:.1f} punti, 90% entro {p90:.1f}')


if __name__ == '__main__':
    main()
