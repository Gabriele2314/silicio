"""Lettura delle quattro fonti CSV e normalizzazione dei nomi.

Le fonti sono dati scaricati: qui vengono solo lette come testo.
"""
import csv
import os
import re

RE_MARCHI = re.compile(r'[®™©\u200b‡]|\((?:r|tm|c)\)', re.I)


def leggi(cartella, nome):
    percorso = os.path.join(cartella, nome)
    with open(percorso, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def pulisci(testo):
    testo = RE_MARCHI.sub('', testo or '').replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', testo).strip()


def numero(testo):
    """Primo numero contenuto in un testo, oppure None."""
    if testo is None:
        return None
    m = re.search(r'\d+(?:[.,]\d+)?', str(testo))
    return float(m.group().replace(',', '.')) if m else None


def ghz(testo):
    """Frequenza in GHz da '3.40 GHz', '800 MHz', '3400', 'Up to 5.7GHz'."""
    if not testo:
        return None
    m = re.search(r'(\d+(?:[.,]\d+)?)\s*(ghz|mhz)?', str(testo), re.I)
    if not m:
        return None
    v = float(m.group(1).replace(',', '.'))
    u = (m.group(2) or '').lower()
    if u == 'mhz' or (not u and v > 40):
        v /= 1000
    return round(v, 3) if 0.0001 < v < 10 else None


# ---------------------------------------------------------------- Intel

def chiave_intel(nome):
    n = pulisci(nome).lower()
    n = re.sub(r'\(.*?\)', ' ', n)
    n = re.sub(r'\bcoret\b|\bcoretm\b', 'core', n)
    n = re.sub(r'\bintel\b|\bprocessor\b|\bcpu\b|\bgenuine\b', ' ', n)
    n = re.sub(r'\bcore 2\b', 'core2', n)
    n = re.sub(r'\bv(\d)\b', r' v\1', n)
    senza = re.sub(r'@.*$', ' ', n)
    # Processori identificati solo dalla frequenza (Pentium 4 2.80GHz, Xeon 3.06GHz...)
    if not re.search(r'\d', re.sub(r'\b(?:core2|pentium 4|pentium 5)\b', '', re.sub(r'\d[\d.]*\s*[gm]hz.*$', '', senza))):
        n = re.sub(r'\s*([gm])hz', r'\1hz', n).replace('@', ' ')
    else:
        n = senza
    n = re.sub(r',.*$', '', n)
    return re.sub(r'\s+', ' ', n).strip()


# ---------------------------------------------------------------- AMD

NUM_CORE = (r'(?:single|dual|two|triple|quad|four|six|hexa|eight|octa|twelve|sixteen|\d+)[- ]?core')


def chiave_amd(nome):
    n = pulisci(nome).lower()
    n = re.sub(r'\(.*?\)', ' ', n)
    n = re.sub(r'\bamd\b', ' ', n)
    n = re.sub(r'\b\d+th gen\b', ' ', n)
    n = re.sub(r'\bw(?:ith|/)\s+(?:amd\s+)?(?:radeon|near|r\d).*$', ' ', n)
    n = re.sub(r',?\s*\bradeon\b.*$', ' ', n)
    n = re.sub(r'\b' + NUM_CORE + r'\b.*$', ' ', n)
    n = re.sub(r'\b(?:processor|apu|soc|mobile|edition|graphics)\b', ' ', n)
    n = re.sub(r'\bpro\s+(a\d+)-', r'\1 pro-', n)
    n = re.sub(r'\bfx (\d)', r'fx-\1', n)
    return re.sub(r'\s+', ' ', n).strip(' ,-')
