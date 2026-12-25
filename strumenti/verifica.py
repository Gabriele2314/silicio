"""Controlli sul database prodotto. Uso: python3 -I strumenti/verifica.py processori.json [vista]"""
import collections
import json
import re
import sys

dati = json.load(open(sys.argv[1], encoding='utf-8'))
C = dati[0]
R = [dict(zip(C, r)) for r in dati[1:]]
C_ = collections.Counter


def slug(n):
    return re.sub(r'[^a-z0-9]+', '-', n.lower().replace('+', '-plus').replace('µ', 'u')).strip('-')


def mostra(x):
    return (f"{x['n']} | {x['y']}{'~' if x['yf'] else ''} | {x['c']}c {x['cc']} {x['t']}t | {x['u']} {x['nm']} | {x['k']}{'/' + x['k2'] if x['k2'] else ''} {x['f']} | "
            f"{x['w']}W{'~' if x['wf'] else ''}{'/' + str(x['wt']) if x['wt'] else ''} {x['g']}-{x['gt']}GHz | {x['s']} | P{x['P']}{'~' if x['pf'] else ''} E{x['E']} S{x['S']} | {x['o']} w{x['w11']}")


vista = sys.argv[2] if len(sys.argv) > 2 else 'generale'
if vista == 'generale':
    print(len(R), 'righe')
    for campo in ('k', 'f', 'o', 'w11', 'yf', 'pf', 'wf'):
        print(campo, C_(x[campo] for x in R).most_common())
    print('marche', C_(x['m'] for x in R).most_common())
    print('decenni', sorted(C_(x['y'] // 5 * 5 for x in R).items()))
    print('isa', C_(x['a'] for x in R).most_common())
    print('nm', C_(x['nm'] for x in R).most_common())
    print('socket', C_(x['s'] for x in R).most_common(70))
    print('gpu', C_(x['gpu'] for x in R).most_common(60))
    problemi = [x['n'] for x in R if not x['y'] or not x['c'] or not x['u'] or not x['f'] or x['w'] is None or x['P'] is None]
    print('incompleti', problemi[:40], len(problemi))
    print('anni strani', [x['n'] for x in R if not 1971 <= x['y'] <= 2026])
    s = C_(slug(x['n']) for x in R)
    print('slug doppi', [k for k, v in s.items() if v > 1])
elif vista == 'cerca':
    for t in sys.argv[3:]:
        for x in R:
            if re.search(t, x['n'], re.I):
                print(mostra(x))
elif vista == 'estremi':
    for campo in ('P', 'E', 'S'):
        o = sorted((x for x in R if x[campo] is not None), key=lambda x: -x[campo])
        print(f'== {campo} in testa')
        for x in o[:22]:
            print('  ', mostra(x))
    print('== rapporto thread/core insolito', [(x['n'], x['c'], x['t']) for x in R if x['m'] in ('Intel', 'AMD') and x['t'] not in (x['c'], 2 * x['c']) and not x['cc']][:40])
    print('== TDP insoliti', [(x['n'], x['w']) for x in R if x['m'] in ('Intel', 'AMD') and (x['w'] < 1.5 or x['w'] > 400)][:60])
