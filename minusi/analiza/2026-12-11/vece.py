"""Analiza dana: cela Admiral ponuda (ispod) prema našem bazenu, slojevima, planu i sajtu (opšta verzija vece_10dec.py).
python3 -I minusi/analiza/2026-12-11/vece.py --utakmice 158,159,160 --ponude 2026-12-11_a.json --sel minusi/arhiva/kola/r16d2/sel_sve.json \
   --plan minusi/planovi/plan_admiral_30_11dec.txt --van-fajl minusi/arhiva/kola/r16d2/van.txt --van-dodaj "Oshae Brissett" --dan 2026-12-11"""
import json, math, re, os, sys, unicodedata, collections, subprocess, argparse
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ap = argparse.ArgumentParser(); ap.add_argument('--utakmice'); ap.add_argument('--ponude'); ap.add_argument('--sel'); ap.add_argument('--plan')
ap.add_argument('--van-fajl', default=''); ap.add_argument('--van-dodaj', default=''); ap.add_argument('--dan'); ap.add_argument('--min-p', type=float, default=0.545); ap.add_argument('--kolo', default='16')
ARG = ap.parse_args()
UT = [int(x) for x in ARG.utakmice.split(',')]
SUF = {'jr', 'sr', 'ii', 'iii', 'iv'}
def nk(x):
    t = unicodedata.normalize('NFD', str(x or '')); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower()
    t = re.sub(r"[.']", '', t); t = re.sub(r'-', ' ', t); t = re.sub(r'[^a-z ]', '', t); return ' '.join(w for w in t.split() if w not in SUF)
BOX = {}; TIMG = {}; TOT = {}
for g in UT:
    d = json.load(open(f'{K}/baza/zapisnici/{g}.json'))
    q = d['ByQuarter']; TOT[g] = (q[0]['Team'], q[1]['Team'], sum(sum((t.get(k) or 0) for k in ('Quarter1','Quarter2','Quarter3','Quarter4','Extra1')) for t in q))
    for s in d['Stats']:
        for p in s['PlayersStats']:
            x = p['Player'].split(','); m = p['Minutes']; mm = 0 if (not m or m == 'DNP') else int(str(m).split(':')[0])
            BOX[nk((x[1] if len(x) > 1 else '') + ' ' + x[0])] = dict(g=g, P=p['Points'], S=p['TotalRebounds'], A=p['Assistances'], min=mm)
keys = list(BOX)
def find(name):
    k = nk(name)
    if k in BOX: return BOX[k]
    t = k.split(); c = [kk for kk in keys if kk.split()[-1] == t[-1] and kk.split()[0][:3] == t[0][:3]]
    return BOX[c[0]] if len(c) == 1 else None
def ishod(p, s, l):
    b = find(p)
    if not b or b['min'] == 0: return None, None
    return (1 if b[s] < l else 0), b
# cela ponuda: jutarnja + popodnevna, poslednja kvota važi
P = {}
for f in ARG.ponude.split(','):
    for x in json.load(open(f'{K}/baza/ponude/admiral/{f}'))['picks']:
        if x['s'] in 'PAS' and x.get('o'): P[(x['p'], x['s'], x['l'])] = x
def fair(x): a, b = 1 / x['u'], 1 / x['o']; return a / (a + b)
lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
SEL = json.load(open(f'{K}/{ARG.sel}'))
van = {v.strip().lower() for v in ((open(f'{K}/{ARG.van_fajl}').read() if ARG.van_fajl else '') + ',' + ARG.van_dodaj).split(',') if v.strip()}
def prob(x):
    if x['s'] == 'S': return min(0.75, x['fair'] + 0.05)
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    return sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
A, B, S = [], [], []
for x in SEL:
    if x['u'] < 1.65 or x.get('filt') == 'granica podignuta' or x['p'].lower() in van or not x.get('fair'): continue
    if x['s'] == 'S':
        if x['fair'] >= 0.53: S.append(x)
        continue
    if x.get('pr') is None: continue
    p = prob(x)
    if p >= ARG.min_p: A.append(x)
    elif p >= 0.53: B.append(x)
PLAN = json.load(open(f'{K}/{ARG.plan}'))['tickets']
cnt = collections.Counter((l['p'], l['s'], l['l']) for t in PLAN for l in t['legs'])
def red(ime, L, ocek=None):
    v = [(z, ishod(z['p'], z['s'], z['l'])[0]) for z in L]; v = [(z, r) for z, r in v if r is not None]
    if not v: print(f'{ime:42s} nema'); return
    pr = sum(r for _, r in v) / len(v)
    e = sum(ocek(z) for z, _ in v) / len(v) if ocek else None
    print(f'{ime:42s} n={len(v):3d}  prošlo {pr:5.1%}' + (f'  očekivano {e:5.1%}' if e else ''))
    return pr
print('UTAKMICE (ukupno poena):')
for g, (a1, b1, t) in TOT.items(): print(f'  {g} {a1[:22]} – {b1[:22]}: {t}')
sve = list(P.values()); [x.__setitem__('fair', fair(x)) for x in sve]
print('\nCELA PONUDA (ispod)')
red('sve', sve, lambda z: z['fair'])
for s in 'PAS': red(f'  {s}', [x for x in sve if x['s'] == s], lambda z: z['fair'])
red('  kvota ispod >= 1.65', [x for x in sve if x['u'] >= 1.65], lambda z: z['fair'])
for lo, hi in ((0, .5), (.5, .53), (.53, .56), (.56, 1)):
    red(f'  tržište {lo:.2f}-{hi:.2f}', [x for x in sve if lo <= x['fair'] < hi], lambda z: z['fair'])
print('\nNAŠ BAZEN')
red('izbor (sel_sve_c, svi)', SEL, lambda z: z['fair'] if z.get('fair') else .5)
red('sloj A (P/A, procena >= 0.545)', A, prob)
red('sloj B (P/A, 0.53-0.545)', B, prob)
red('sloj S (skokovi, tržište >= 0.53)', S, prob)
pl = [dict(p=k[0], s=k[1], l=k[2]) for k in cnt]
red('stavke u planu (različite)', pl)
vv = [(k, ishod(*k)[0]) for k in cnt]; vv = [(k, r) for k, r in vv if r is not None]
print(f'{"plan, po mestima na tiketima":42s} n={sum(cnt[k] for k,_ in vv):3d}  prošlo {sum(cnt[k]*r for k,r in vv)/sum(cnt[k] for k,_ in vv):5.1%}')
# poređenje: isto toliko najverovatnijih po tržištu (P/A, kvota >= 1.65, bez van)
nA = len(A)
trz = sorted([x for x in sve if x['s'] in 'PA' and x['u'] >= 1.65 and x['p'].lower() not in van], key=lambda z: -z['fair'])[:nA]
red(f'samo tržište: top {nA} P/A po tržištu', trz, lambda z: z['fair'])
print('\nPO UTAKMICI (cela ponuda / sloj A):')
for g in UT:
    a_ = [x for x in sve if (ishod(x['p'], x['s'], x['l'])[1] or {}).get('g') == g]
    b_ = [x for x in A if (ishod(x['p'], x['s'], x['l'])[1] or {}).get('g') == g]
    ra = [ishod(x['p'], x['s'], x['l'])[0] for x in a_]; rb = [ishod(x['p'], x['s'], x['l'])[0] for x in b_]
    print(f'  {g} ukupno {TOT[g][2]:3d} | ponuda {sum(ra)}/{len(ra)} ({sum(ra)/max(1,len(ra)):.0%}) | sloj A {sum(rb)}/{len(rb)} ({sum(rb)/max(1,len(rb)):.0%})')
print(f'\nSAJT ({ARG.dan}):')
d = json.load(open(f'{K}/procene/predlozi/kolo{ARG.kolo}.json'))
for x in d['predlozi']:
    if x.get('povucen') or (ARG.dan and x.get('dan') != ARG.dan): continue
    r, b = ishod(x['ime'], x['s'], x['l'])
    if b is None: continue
    ok = (b[x['s']] < x['l']) if x['strana'] == 'u' else (b[x['s']] > x['l'])
    print(f"  {x['ime']} {x['s']} {'ispod' if x['strana']=='u' else 'preko'} {x['l']} @{x.get('kv') or x.get('u') or ''}: {b[x['s']]} → {'PROŠAO' if ok else 'pao'}")
