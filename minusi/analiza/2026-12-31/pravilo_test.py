"""Provera pravila „manje parova iz utakmica sa visokim zbirom“ na svim danima sa sačuvanim bazenom (r11d2–r20d2).
Isti bazen, struktura 40 osmica + 20 desetki, b 0,53, najviše 3 slabije po tiketu; tri varijante:
  A bez pravila | B pravilo sa našom procenom zbira (ono što bismo imali bez Admiralovih totala)
  C pravilo sa stvarnim zbirom (gornja granica: kao da zbir znamo unapred)
Za svaku varijantu više semena (raspored), ishod na stvarnim zapisnicima (bonus, povraćaj, DNP = vraćen par).
    python3 -u -I minusi/analiza/2026-12-31/pravilo_test.py --semena 8
"""
import json, glob, math, re, unicodedata, collections, subprocess, sys, os, argparse
sys.path.insert(0, 'minusi/optimizer'); import visoke as VS
ap = argparse.ArgumentParser(); ap.add_argument('--semena', type=int, default=8); ap.add_argument('--n8', type=int, default=40); A = ap.parse_args()
def nk(x):
    t = unicodedata.normalize('NFD', str(x or '')); t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn').lower()
    t = re.sub(r"[.']", '', t); t = re.sub(r'-', ' ', t); t = re.sub(r'[^a-z ]', '', t)
    return ' '.join(w for w in t.split() if w not in {'jr', 'sr', 'ii', 'iii', 'iv'})
BON = {4: .03, 6: .07, 7: .11, 8: .16, 9: .21, 10: .26}
sve, odig = VS.igre()
BOX = collections.defaultdict(dict)
for kod, (d, h, a, ph, pa) in odig.items():
    for s in json.load(open(f'baza/zapisnici/{kod}.json'))['Stats']:
        for p in s['PlayersStats']:
            x = p['Player'].split(','); BOX[d][nk(x[1] + ' ' + x[0])] = dict(P=p['Points'], S=p['TotalRebounds'], A=p['Assistances'], min=p['Minutes'])
def nadji(B, n):
    k = nk(n)
    if k in B: return B[k]
    t = k.split(); c = [kk for kk in B if kk.split()[-1] == t[-1] and kk.split()[0][:3] == t[0][:3]]
    if len(c) != 1: c = [kk for kk in B if kk.split()[-1] == t[-1]]
    return B[c[0]] if len(c) == 1 else None
def oceni(B, T):
    cist = 0; isp = 0.0; pov = 0; ul = 0; mesta = [0, 0]
    for t in T:
        ul += t['stake']; ok = []; mis = 0; dnp = 0
        for l in t['legs']:
            b = nadji(B, l['p'])
            if not b or b['min'] in ('DNP', '', None, '00:00'): dnp += 1; continue
            r = b[l['s']] < l['l']; mesta[0] += r; mesta[1] += 1
            if r: ok.append(l['u'])
            else: mis += 1
        v = len(t['legs']) - dnp
        if mis == 0: cist += 1; isp += t['stake'] * math.prod(ok) * (1 + BON.get(v, 0))
        elif mis == 1 and v >= 7:
            pr = math.prod(ok); k = 5 if len(t['legs']) == 10 else (1 if pr < 50 else 2 if pr < 70 else 3 if pr < 99 else 5)
            pov += min(k * t['stake'], 500)
    return cist, isp, pov, ul, mesta
def plan(sel, vis, seme, cap0):
    out = f'/tmp/pt_{os.getpid()}.txt'; N = A.n8 + 20
    for c in range(cap0, cap0 + 8):
        r = subprocess.run([sys.executable, '-I', 'minusi/optimizer/sastav_v.py', '--sel', sel, '--osmice', str(A.n8), '--desetke', '20', '--b', '0.53',
                            '--kapa-igrac', str(c / N - 1e-9), '--slab-kapa', '--slabih', '3', '--seme', str(seme), '--visoke', ','.join(vis), '--izlaz', out],
                           capture_output=True, text=True)
        if r.returncode == 0: return json.load(open(out))['tickets'], c
    return None, None
REZ = collections.defaultdict(list)
for f in sorted(glob.glob('minusi/arhiva/kola/*/sel_sve.json')):
    S = json.load(open(f))
    m = re.search(r'(\d+)\. (\d+)\. (\d{4})', S[0].get('time', '')); dan = f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
    if dan not in BOX or len(S) < 60: print(dan, 'preskočeno'); continue
    _, VB = VS.visoke(dan, None, 4.0, odig, sve); _, VC = VS.visoke(dan, None, 4.0, odig, sve, stvarni=True)
    red = [dan, f'B={",".join(VB) or "-"}', f'C={",".join(VC) or "-"}']
    for ime, vis in (('A', []), ('B', VB), ('C', VC)):
        if ime != 'A' and not vis:   # pravilo ništa ne menja -> isto kao A
            REZ[ime] += [(dan,) + x[1:] for x in REZ['A'] if x[0] == dan]; continue
        cap = None; c0 = 7
        for s in range(1, A.semena + 1):
            T, cap = plan(f, vis, s, c0 if cap is None else cap)
            if T is None: continue
            REZ[ime].append((dan,) + oceni(BOX[dan], T))
        X = [x for x in REZ[ime] if x[0] == dan]
        red.append(f'{ime}: čistih {sum(x[1] for x in X)}/{len(X)} neto {sum(x[2] + x[3] - x[4] for x in X) / max(1, len(X)):+.0f} mesta {sum(x[5][0] for x in X) / max(1, sum(x[5][1] for x in X)):.1%}')
    print(' | '.join(red), flush=True)
print('\nUKUPNO (po danu i semenu):')
for ime in 'ABC':
    X = REZ[ime]; n = len(X)
    print(f'  {ime}: {n} rasporeda, bar jedan čist {sum(x[1] > 0 for x in X) / n:.1%}, čistih po danu {sum(x[1] for x in X) / n:.3f}, '
          f'neto po danu {sum(x[2] + x[3] - x[4] for x in X) / n:+.0f}, povraćaj po danu {sum(x[3] for x in X) / n:.0f}, mesta {sum(x[5][0] for x in X) / sum(x[5][1] for x in X):.2%}')
json.dump({k: v for k, v in REZ.items()}, open('minusi/analiza/2026-12-31/pravilo_test.json', 'w'))
