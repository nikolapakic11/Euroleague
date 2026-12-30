"""Da li očekivani zbir poena utakmice (pre utakmice, iz ranijih utakmica sezone) govori nešto o prolazu minusa
posle kvote i posle našeg modela? Sve Admiral ponude od 27.10. (prvi snimak dana), P/A/S minusi.
Pokretanje iz korena repoa: python3 -I minusi/analiza/2026-12-31/zbir.py
"""
import json, glob, math, re, unicodedata, collections, random, os, datetime as dt

def nk(x):
    t = unicodedata.normalize('NFD', str(x or '')); t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn').lower()
    t = re.sub(r"[.']", '', t); t = re.sub(r'-', ' ', t); t = re.sub(r'[^a-z ]', '', t)
    return ' '.join(w for w in t.split() if w not in {'jr', 'sr', 'ii', 'iii', 'iv'})
lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))

G = json.load(open('baza/games.json')); G = G['data'] if isinstance(G, dict) and 'data' in G else G
IGRE = {}   # kod -> (datum, dom, gost, poeni dom, poeni gost)
for x in G:
    f = f"baza/zapisnici/{x['gameCode']}.json"
    if not os.path.exists(f): continue
    d = json.load(open(f))
    if d.get('Live'): continue
    pts = [t['totr']['Points'] for t in d['Stats']]
    IGRE[x['gameCode']] = (x['date'][:10], x['local']['club']['code'], x['road']['club']['code'], pts[0], pts[1])
PO_DANU = collections.defaultdict(list)
for k, v in IGRE.items(): PO_DANU[v[0]].append(k)

def ocekivano(kod):
    d, h, a, _, _ = IGRE[kod]
    S = collections.defaultdict(list); Al = collections.defaultdict(list)
    for k, (d2, h2, a2, ph, pa) in IGRE.items():
        if d2 >= d: continue
        S[h2].append(ph); Al[h2].append(pa); S[a2].append(pa); Al[a2].append(ph)
    if len(S[h]) < 4 or len(S[a]) < 4: return None
    ligа = sum(sum(v) for v in S.values()) / sum(len(v) for v in S.values())
    m = lambda L: sum(L) / len(L)
    return m(S[h]) * m(Al[a]) / ligа + m(S[a]) * m(Al[h]) / ligа

BOX = {}
for k in IGRE:
    d = json.load(open(f'baza/zapisnici/{k}.json'))
    for s in d['Stats']:
        for p in s['PlayersStats']:
            x = p['Player'].split(','); BOX[(IGRE[k][0], nk(x[1] + ' ' + x[0]))] = dict(g=k, P=p['Points'], S=p['TotalRebounds'], A=p['Assistances'], min=p['Minutes'])
def nadji(dan, n):
    k = nk(n)
    if (dan, k) in BOX: return BOX[(dan, k)]
    t = k.split(); c = [kk for (d, kk) in BOX if d == dan and kk.split()[-1] == t[-1] and kk.split()[0][:3] == t[0][:3]]
    if len(c) != 1: c = [kk for (d, kk) in BOX if d == dan and kk.split()[-1] == t[-1]]
    return BOX[(dan, c[0])] if len(c) == 1 else None

# naš model (kalibrisan) gde postoji sel
def pc(x):
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']; m = min(max(m, .01), .99)
    return sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
MOD = {}
for f in glob.glob('minusi/arhiva/kola/*/sel_sve.json'):
    for x in json.load(open(f)):
        if not x.get('fair') or x.get('pr') is None: continue
        m = re.search(r'(\d+)\. (\d+)\. (\d{4})', x.get('time', ''))
        if not m: continue
        dan = f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
        MOD[(dan, nk(x['p']), x['s'], float(x['l']))] = pc(x)

dani = sorted({os.path.basename(f)[:10] for f in glob.glob('baza/ponude/admiral/2026-*_a.json')})
X = []; OCE = {}
for dan in dani:
    O = json.load(open(f'baza/ponude/admiral/{dan}_a.json'))['picks']
    for o in O:
        if o.get('s') not in ('P', 'A', 'S') or not o.get('u') or not o.get('o'): continue
        b = nadji(dan, o['p'])
        if not b or b['min'] in ('DNP', '', None, '00:00'): continue
        g = b['g']
        if g not in OCE: OCE[g] = ocekivano(g)
        if OCE[g] is None: continue
        l = float(o['l']); fair = (1 / o['u']) / (1 / o['u'] + 1 / o['o'])
        X.append(dict(dan=dan, g=g, p=o['p'], s=o['s'], l=l, u=o['u'], fair=fair, ok=int(b[o['s']] < l),
                      oc=OCE[g], st=IGRE[g][3] + IGRE[g][4], pm=MOD.get((dan, nk(o['p']), o['s'], l))))
print(f'stavki {len(X)}, utakmica {len({x["g"] for x in X})}, dana {len({x["dan"] for x in X})}, sa našim modelom {sum(x["pm"] is not None for x in X)}')
igre = {x['g']: (x['oc'], x['st']) for x in X}
oc = [v[0] for v in igre.values()]; st = [v[1] for v in igre.values()]
mo, ms = sum(oc) / len(oc), sum(st) / len(st)
kor = sum((a - mo) * (b - ms) for a, b in zip(oc, st)) / math.sqrt(sum((a - mo) ** 2 for a in oc) * sum((b - ms) ** 2 for b in st))
sd_o = math.sqrt(sum((a - mo) ** 2 for a in oc) / len(oc)); sd_s = math.sqrt(sum((b - ms) ** 2 for b in st) / len(st))
print(f'očekivani zbir: prosek {mo:.1f}, raspon {min(oc):.0f}–{max(oc):.0f}, sd {sd_o:.1f} | stvarni: prosek {ms:.1f}, sd {sd_s:.1f} | korelacija {kor:.2f}')

def logit_fit(rows, cols, iters=25):
    """pass ~ 1 + cols (Newton); vraća koeficijente."""
    k = len(cols) + 1; w = [0.0] * k
    for _ in range(iters):
        H = [[0.0] * k for _ in range(k)]; gr = [0.0] * k
        for r in rows:
            z = [1.0] + [r[c] for c in cols]; p = sg(sum(a * b for a, b in zip(w, z)))
            for i in range(k):
                gr[i] += (r['ok'] - p) * z[i]
                for j in range(k): H[i][j] += p * (1 - p) * z[i] * z[j]
        # rešavanje H d = gr (Gauss)
        M = [H[i][:] + [gr[i]] for i in range(k)]
        for i in range(k):
            pv = max(range(i, k), key=lambda r: abs(M[r][i])); M[i], M[pv] = M[pv], M[i]
            for r in range(k):
                if r != i:
                    f = M[r][i] / M[i][i]
                    for c in range(i, k + 1): M[r][c] -= f * M[i][c]
        d = [M[i][k] / M[i][i] for i in range(k)]
        w = [a + b for a, b in zip(w, d)]
    return w

def boot(rows, cols, idx, n=300, seed=1):
    rnd = random.Random(seed); gs = sorted({r['g'] for r in rows}); by = collections.defaultdict(list)
    for r in rows: by[r['g']].append(r)
    est = []
    for _ in range(n):
        smp = [r for g in (rnd.choice(gs) for _ in gs) for r in by[g]]
        est.append(logit_fit(smp, cols, 12)[idx])
    est.sort(); return est[int(.05 * n)], est[int(.95 * n)]

for r in X:
    r['lf'] = lg(min(max(r['fair'], .02), .98)); r['zo'] = (r['oc'] - mo) / 10; r['zs'] = (r['st'] - ms) / 10
    if r['pm'] is not None: r['lm'] = lg(r['pm'])

def tabela(naslov, rows):
    print(naslov)
    q = sorted(r['oc'] for r in rows); t1, t2 = q[len(q) // 3], q[2 * len(q) // 3]
    for ime, f in ((f'nizak (< {t1:.0f})', lambda r: r['oc'] < t1), (f'srednji', lambda r: t1 <= r['oc'] < t2), (f'visok (≥ {t2:.0f})', lambda r: r['oc'] >= t2)):
        R = [r for r in rows if f(r)]
        if not R: continue
        pr = sum(r['ok'] for r in R) / len(R); fa = sum(r['fair'] for r in R) / len(R)
        extra = ''
        Rm = [r for r in R if r['pm'] is not None]
        if Rm: extra = f" | sa modelom n={len(Rm)}: prošlo {sum(r['ok'] for r in Rm) / len(Rm):.1%}, model {sum(r['pm'] for r in Rm) / len(Rm):.1%}"
        print(f'  zbir {ime:16s} n={len(R):4d} prošlo {pr:.1%} | kvota (fer) {fa:.1%} | razlika {pr - fa:+.1%}{extra}')

tabela('SVI MINUSI (P, A, S) po očekivanom zbiru (trećine):', X)
for s in 'PAS': tabela(f'  stat {s}:', [r for r in X if r['s'] == s])
w = logit_fit(X, ['lf', 'zo']); lo, hi = boot(X, ['lf', 'zo'], 2)
print(f'\nLOGIT prolaz ~ kvota + očekivani zbir (po 10 poena): koef {w[2]:+.3f} (90% po utakmicama {lo:+.3f} do {hi:+.3f})')
w = logit_fit(X, ['lf', 'zs']); lo, hi = boot(X, ['lf', 'zs'], 2)
print(f'LOGIT prolaz ~ kvota + STVARNI zbir (naknadno, za poređenje): koef {w[2]:+.3f} ({lo:+.3f} do {hi:+.3f})')
XM = [r for r in X if r['pm'] is not None]
w = logit_fit(XM, ['lm', 'zo']); lo, hi = boot(XM, ['lm', 'zo'], 2)
print(f'LOGIT prolaz ~ naš model + očekivani zbir (n={len(XM)}): koef {w[2]:+.3f} ({lo:+.3f} do {hi:+.3f}), koef modela {w[1]:+.3f}')
XP = [r for r in X if r['s'] in 'PA']
w = logit_fit(XP, ['lf', 'zo']); lo, hi = boot(XP, ['lf', 'zo'], 2)
print(f'LOGIT samo P i A ~ kvota + očekivani zbir: koef {w[2]:+.3f} ({lo:+.3f} do {hi:+.3f})')
# poslednjih 10 dana posebno (stabilnija procena zbira)
kas = [r for r in X if r['dan'] >= '2026-12-01']
w = logit_fit(kas, ['lf', 'zo']); lo, hi = boot(kas, ['lf', 'zo'], 2)
print(f'LOGIT od 1.12. (n={len(kas)}): koef {w[2]:+.3f} ({lo:+.3f} do {hi:+.3f})')
tabela('OD 1.12.:', kas)
# šta znači koeficijent: razlika u prolazu za stavku sa fer 0,53 između utakmice 160 i 175
json.dump([{k: v for k, v in r.items() if k in ('dan', 'g', 'p', 's', 'l', 'u', 'fair', 'ok', 'oc', 'st', 'pm')} for r in X],
          open('minusi/analiza/2026-12-31/zbir_podaci.json', 'w'), ensure_ascii=False)
print('\nočekivani zbir po utakmicama 29. i 30.12:', {g: round(OCE[g], 1) for g in sorted(OCE) if g >= 191})
