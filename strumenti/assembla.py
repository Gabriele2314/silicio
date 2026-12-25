"""Unisce i pezzi in sorgenti/ nella pagina unica index.html e controlla che testi e dati combacino.

Uso: python3 -I strumenti/assembla.py
"""
import json
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
SORGENTI = RADICE / 'sorgenti'


def main():
    dati = json.loads((RADICE / 'processori.json').read_text())
    campi, righe = dati[0], dati[1:]
    pagina = (SORGENTI / 'pagina.html').read_text()
    for nome in ('stile.css', 'testi.js', 'pianta.js', 'wafer.js', 'app.js'):
        segno = '/*{{%s}}*/' % nome
        assert pagina.count(segno) == 1, segno
        pagina = pagina.replace(segno, (SORGENTI / nome).read_text().rstrip())
    pagina = pagina.replace('{{TOTALE}}', f'{len(righe):,}'.replace(',', '.'))

    errori = []
    testi, app = (SORGENTI / 'testi.js').read_text(), (SORGENTI / 'app.js').read_text()
    definiti = set(re.findall(r"^  (\w+): \{ nome: '[^']+', gruppo:", testi, re.M))
    usati = {r[campi.index('o')] for r in righe}
    if usati - definiti - {'x86vecchio'}:      # sistemi() lo traduce sempre
        errori.append(f'sistemi senza testo: {sorted(usati - definiti - {'x86vecchio'})}')
    # quelli dell'epoca non stanno nel database: li sceglie la funzione sistemi() in testi.js
    scelti = set(re.findall(r"'(\w+)'", testi[testi.index('const PC_X86'):]))
    if definiti - usati - scelti:
        print('sistemi definiti ma non usati:', sorted(definiti - usati - scelti))
    nomi = {r[0] for r in righe}
    citati = set(re.findall(r"'((?:Intel|AMD|Apple|Qualcomm|Broadcom) [^']+)'", app))
    if citati - nomi:
        errori.append(f'processori citati ma assenti: {sorted(citati - nomi)}')
    if '{{' in pagina:
        errori.append('segnaposto rimasti')
    if errori:
        sys.exit('\n'.join(errori))
    (RADICE / 'index.html').write_text(pagina)
    print(f'index.html: {len(pagina.encode()):,} byte, {len(righe)} processori, {len(usati)} sistemi')


main()
