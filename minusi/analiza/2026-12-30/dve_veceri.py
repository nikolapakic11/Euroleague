"""Dve večeri, 29. i 30.12.2026 (kolo 20): cela ponuda, bazen, odigrani planovi, sreća rasporeda
(isti bazen i ista pravila, drugo seme), opsezi. Pokretanje iz korena repoa:
    python3 -I minusi/analiza/2026-12-30/dve_veceri.py [--semena 100]
"""
import json, math, collections, unicodedata, re, subprocess, sys, os, argparse, random
ap = argparse.ArgumentParser(); ap.add_argument('--semena', type=int, default=100); A = ap.parse_args()

def nk(x):
    t = unicodedata.normalize('NFD', str(x or '')); t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn').lower()
    t = re.sub(r"[.']", '', t); t = re.sub(r'-', ' ', t); t = re.sub(r'[^a-z ]', '', t)
    return ' '.join(w for w in t.split() if w not in {'jr', 'sr', 'ii', 'iii', 'iv'})
lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
def pc(x):
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    m = min(max(m, .01), .99)
    return sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
BON = {4: .03, 6: .07, 7: .11, 8: .16, 9: .21, 10: .26}

DANI = {
  '29.12': dict(g=range(191, 196), ponuda='baza/ponude/admiral/2026-12-29_a.json', sel='minusi/arhiva/kola/r20d1/sel_sve.json',
               b=0.52, van='sylvain francisco,jasiel rivero,lamar stevens',
               odigrano=['minusi/planovi/plan_admiral_40_29dec_max7.txt', 'minusi/planovi/plan_admiral_10_29dec_dopuna.txt'],
               opsezi='baza/ponude/admiral_opsezi/2026-12-29_a.json', op_plan='minusi/planovi/plan_admiral_opsezi_29dec.txt',
               op_ulozi=[200, 400, 100, 100, 100, 113.7]),
  '30.12': dict(g=range(196, 201), ponuda='baza/ponude/admiral/2026-12-30_a.json', sel='minusi/arhiva/kola/r20d2/sel_sve.json',
               b=0.53, van='Bruno Fernando',
               odigrano=['minusi/planovi/plan_admiral_60_30dec.txt'],
               opsezi='baza/ponude/admiral_opsezi/2026-12-30_a.json', op_plan='minusi/planovi/plan_admiral_opsezi_30dec.txt',
               op_ulozi=None),
}

def box(gs):
    B = {}; GT = {}; IM = {}
    for g in gs:
        d = json.load(open(f'baza/zapisnici/{g}.json')); GT[g] = [t['totr']['Points'] for t in d['Stats']]
        IM[g] = ' – '.join(t['Team'].split()[0] if len(t['Team'].split()[0]) > 3 else t['Team'] for t in d['Stats'])
        for s in d['Stats']:
            for p in s['PlayersStats']:
                x = p['Player'].split(','); B[nk(x[1] + ' ' + x[0])] = dict(g=g, P=p['Points'], S=p['TotalRebounds'], A=p['Assistances'], min=p['Minutes'])
    return B, GT, IM

def nadji(B, n):
    k = nk(n)
    if k in B: return B[k]
    t = k.split(); c = [kk for kk in B if kk.split()[-1] == t[-1] and kk.split()[0][:3] == t[0][:3]]
    if len(c) != 1: c = [kk for kk in B if kk.split()[-1] == t[-1]]
    return B[c[0]] if len(c) == 1 else None

def ishod(B, p, s, l):
    b = nadji(B, p)
    if not b or b['min'] in ('DNP', '', None, '00:00'): return None, None
    return b[s] < l, b['g']

def oceni(B, T):
    """vrati (čistih, isplata, povraćaj, ulog, po tiketu [(promašaja, važećih)])"""
    cist = 0; isp = 0.0; pov = 0; ul = 0; po = []
    for t in T:
        ul += t['stake']; L = t['legs']; ok = []; mis = 0; dnp = 0
        for l in L:
            r, _ = ishod(B, l['p'], l['s'], l['l'])
            if r is None: dnp += 1
            elif r: ok.append(l['u'])
            else: mis += 1
        v = len(L) - dnp; po.append((mis, v))
        if mis == 0:
            cist += 1; isp += t['stake'] * math.prod(ok) * (1 + BON.get(v, 0))
        elif mis == 1 and v >= 7:
            pr = math.prod(ok)
            k = 5 if len(L) == 10 else (1 if pr < 50 else 2 if pr < 70 else 3 if pr < 99 else 5)
            pov += min(k * t['stake'], 500)
    return cist, isp, pov, ul, po

def red(n, X):
    X = [x for x in X if x['ok'] is not None]
    if not X: return
    pr = sum(x['ok'] for x in X) / len(X); bp = sum(1 / x['u'] for x in X) / len(X)
    ex = sum(x['pc'] for x in X) / len(X) if all('pc' in x for x in X) else None
    print(f"  {n:38s} n={len(X):3d} prošlo {pr:5.1%} | prag kvota {bp:5.1%}" + (f" | model {ex:5.1%}" if ex else ''))

def plan(sel, n8, b, van, seme, cap):
    out = f'/tmp/dv_{os.getpid()}.txt'
    for c in range(cap, cap + 6):
        r = subprocess.run([sys.executable, '-I', 'minusi/optimizer/sastav_v.py', '--sel', sel, '--osmice', str(n8), '--desetke', '20',
                            '--b', str(b), '--kapa-igrac', str(c / (n8 + 20) - 1e-9), '--van', van, '--slab-kapa', '--slabih', '3',
                            '--seme', str(seme), '--izlaz', out], capture_output=True, text=True)
        if r.returncode == 0: return json.load(open(out))['tickets'], c
    return None, None

SVE = {}
for dan, D in DANI.items():
    B, GT, IM = box(D['g'])
    print(f'\n================ {dan} ================')
    for g in D['g']: print(f'  {g} {IM[g]}: {GT[g][0]}:{GT[g][1]} (ukupno {sum(GT[g])})')
    O = json.load(open(D['ponuda']))['picks']
    W = []
    for o in O:
        if o.get('s') in ('P', 'A') and o.get('u') and o.get('o'):
            ok, g = ishod(B, o['p'], o['s'], float(o['l'])); W.append(dict(p=o['p'], s=o['s'], l=float(o['l']), u=o['u'], ok=ok, g=g))
    print('CELA PONUDA (minusi P i A):'); red('sve', W)
    for s in 'PA': red('stat ' + s, [x for x in W if x['s'] == s])
    for g in D['g']: red(f'{IM[g]} ({sum(GT[g])})', [x for x in W if x['g'] == g])
    S = json.load(open(D['sel'])); BZ = []
    for x in S:
        if x['s'] in 'PA' and x.get('fair') and x.get('pr') is not None:
            ok, g = ishod(B, x['p'], x['s'], x['l']); BZ.append(dict(p=x['p'], c=x['c'], s=x['s'], l=x['l'], u=x['u'], ok=ok, g=g, pc=pc(x)))
    print('BAZEN (izbor):'); red('sve', BZ)
    for a, b in ((0, 0.52), (0.52, 0.54), (0.54, 0.56), (0.56, 0.58), (0.58, 1)): red(f'procena {a:.2f}-{b:.2f}', [x for x in BZ if a <= x['pc'] < b])
    red(f'u planu (procena ≥ {D["b"]})', [x for x in BZ if x['pc'] >= D['b']])
    PI = {(x['c'], x['s'], x['l']): x for x in BZ}
    T = sum((json.load(open(f))['tickets'] for f in D['odigrano']), [])
    PL = []
    for t in T:
        for l in t['legs']:
            ok, g = ishod(B, l['p'], l['s'], l['l']); q = PI.get((l['c'], l['s'], l['l']), {})
            PL.append(dict(p=l['p'], s=l['s'], l=l['l'], u=l['u'], ok=ok, g=g, pc=q.get('pc', 0.5)))
    print('ODIGRANO (sva mesta na tiketima):'); red('sve', PL)
    for g in D['g']: red(f'{IM[g]}', [x for x in PL if x['g'] == g])
    pad = collections.Counter((x['p'], x['s'], x['l']) for x in PL if x['ok'] is False)
    print('  najskuplji promašaji (broj tiketa):', ', '.join(f'{k[0]} {k[1]} {k[2]} ({n})' for k, n in pad.most_common(8)))
    c, isp, pov, ul, po = oceni(B, T)
    hist = collections.Counter(min(m, 3) for m, v in po)
    print(f'  ODIGRANI PLAN: {len(T)} tiketa, ulog {ul:.0f}, čistih {c}, isplata {isp:,.0f}, povraćaj {pov}, neto {isp + pov - ul:+,.0f}'
          f' | promašaja po tiketu 0:{hist[0]} 1:{hist[1]} 2:{hist[2]} 3+:{hist[3]}')
    # sreća rasporeda: isti bazen i pravila, drugo seme
    R = {}
    for n8 in (20, 30, 40):
        cap = None; rez = []
        _, cap = plan(D['sel'], n8, D['b'], D['van'], 1, 5)
        for s in range(1, A.semena + 1):
            T2, c2 = plan(D['sel'], n8, D['b'], D['van'], s, cap)
            if T2 is None: continue
            c, isp, pov, ul, po = oceni(B, T2); rez.append((c, isp, pov, ul, c2))
        R[n8] = rez
        k = len(rez); bar = sum(r[0] > 0 for r in rez)
        sr = sum(r[1] + r[2] - r[3] for r in rez) / k
        med = sorted(r[1] + r[2] - r[3] for r in rez)[k // 2]
        print(f'  RASPORED {n8}+20 (ulog {rez[0][3]}, max ~{cap}/igrač): {k} rasporeda, bar jedan čist u {bar} ({bar / k:.0%}),'
              f' prosečno čistih {sum(r[0] for r in rez) / k:.2f}, neto prosek {sr:+,.0f}, medijana {med:+,.0f}')
    SVE[dan] = R
    # opsezi
    OP = json.load(open(D['opsezi'])); sv = [];
    for p, L in OP.items():
        b = nadji(B, p)
        if not b or b['min'] in ('DNP', '', None, '00:00'): continue
        for lo, hi, k in L: sv.append(dict(p=p, lo=lo, hi=hi, u=k, ok=lo <= b['P'] <= hi))
    pr = sum(x['ok'] for x in sv) / len(sv); ev = sum(x['ok'] * x['u'] for x in sv) / len(sv)
    print(f'OPSEZI cela ponuda: {len(sv)} opsega, prošlo {pr:.0%}, ravnomerno po jedinici {ev:.2f}')
    for lo in sorted({x["lo"] for x in sv}):
        X = [x for x in sv if x['lo'] == lo]; print(f'  {lo}-{lo + 5}: n={len(X)} prošlo {sum(x["ok"] for x in X) / len(X):.0%}, vraćeno po jedinici {sum(x["ok"] * x["u"] for x in X) / len(X):.2f}')
    OT = json.load(open(D['op_plan']))['tickets']
    for i, t in enumerate(OT):
        res = []
        for l in t['legs']:
            b = nadji(B, l['p']); lo, hi = map(int, l['r'].split('-')); res.append(f"{l['p'].split()[-1]} {l['r']}={b['P'] if b else 'DNP'}{'✓' if b and lo <= b['P'] <= hi else '✗'}")
        u = D['op_ulozi'][i] if D['op_ulozi'] else t['stake']
        print(f'  opseg tiket {i + 1} ({u}): ' + ', '.join(res))
json.dump({d: {str(k): v for k, v in R.items()} for d, R in SVE.items()}, open('minusi/analiza/2026-12-30/rasporedi.json', 'w'))
