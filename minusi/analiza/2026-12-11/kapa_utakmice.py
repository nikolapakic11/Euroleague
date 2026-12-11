"""Test ograničenja po utakmici (11.12.2026), kola 8-16, Admiral, ispod, poeni i asistencije, kvota ispod >= 1,65.
Svaki dan: izbor = najboljih X% po spoju (tržište + minus-model + procene, signali.spoj_ispod).
Varijanta KAPA: isti broj stavki, ali iz jedne utakmice najviše c% izbora (višak se menja sledećim najboljim iz drugih utakmica).
Poredimo prolaz izbora, prosečnu procenu i rasipanje po danima.
python3 -I minusi/analiza/2026-12-11/kapa_utakmice.py"""
import json, os, sys, math, collections
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, K + '/spoj'); from signali import spoj_ispod
S = json.load(open(f'{K}/spoj/provera/skup.json'))
R = json.load(open(f'{K}/baza/rows.json'))
GM = {(r['d'][:10], r['team']): r['g'] for r in R}
by = collections.defaultdict(list)
for z in S:
    if z['izvor'] != 'admiral' or z['kolo'] < 8 or z['s'] == 'S' or z['u'] < 1.65 or z.get('preko') is None: continue
    g = GM.get((z['dan'], z['team']))
    if g is None: continue
    p = spoj_ispod(1 - z['tr'], z.get('mpu'), z.get('pm'))
    by[z['dan']].append(dict(g=g, p=p, res=1 - z['preko'], k=z['k']))
def izbor(L, n, kapa):
    L = sorted(L, key=lambda x: -x['p']); out = []; c = collections.Counter()
    lim = max(1, math.floor(kapa * n)) if kapa else None
    for x in L:
        if len(out) >= n: break
        if lim and c[x['g']] >= lim: continue
        out.append(x); c[x['g']] += 1
    return out
for udeo in (0.25, 0.35):
    print(f'\nizbor = najboljih {udeo:.0%} dana')
    for kapa in (None, 0.30, 0.20, 0.15):
        pr = []; ps = []; n_t = 0; dani = []; maxu = []
        for d, L in sorted(by.items()):
            ng = len({x['g'] for x in L})
            if ng < 4: continue
            n = max(4, round(udeo * len(L)))
            o = izbor(L, n, kapa)
            pr += [x['res'] for x in o]; ps += [x['p'] for x in o]
            dani.append(sum(x['res'] for x in o) / len(o))
            maxu.append(max(collections.Counter(x['g'] for x in o).values()) / len(o))
        m = sum(dani) / len(dani); sd = math.sqrt(sum((v - m) ** 2 for v in dani) / (len(dani) - 1))
        print(f"  kapa {('bez' if not kapa else f'{kapa:.0%}'):>4s}: stavki {len(pr):4d}, prošlo {sum(pr)/len(pr):.1%}, procena {sum(ps)/len(ps):.1%}, "
              f"po danu sd {sd:.1%}, najgori dan {min(dani):.0%}, dana {len(dani)}, najveći udeo utakmice prosečno {sum(maxu)/len(maxu):.0%}")
