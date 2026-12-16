"""Preklapanje tiketa u odigranim planovima (16.12.2026).
Za plan: koliko stavki dele parovi tiketa, očekivano čistih po modelu i šansa za bar jedan čist (simulacija ishoda iz procena),
pa isto za nasumičan raspored ISTIH mesta (bez istog igrača na tiketu) i za raspored sa najmanjim preklapanjem (lokalna pretraga).
python3 -I minusi/analiza/2026-12-16/preklapanje.py <plan> <sel_sve.json> [<plan> <sel> ...]"""
import json, os, sys, math, random, collections, itertools
lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))


def procene(sel):
    P = {}
    for x in json.load(open(sel)):
        if not x.get('fair'): continue
        if x['s'] == 'S': p = min(0.75, x['fair'] + 0.05)
        elif x.get('pr') is None: continue
        else:
            m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
            p = sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
        P[(x['p'], x['s'], x['l'])] = p
    return P


def mere(T, P, rng, n=6000):
    keys = sorted({k for t in T for k in t})
    E = sum(math.prod(P[k] for k in t) for t in T)
    bar1 = 0; cist = []
    for _ in range(n):
        o = {k: rng.random() < P[k] for k in keys}
        c = sum(all(o[k] for k in t) for t in T); bar1 += c > 0; cist.append(c)
    pre = [len(set(a) & set(b)) for a, b in itertools.combinations(T, 2)]
    return E, bar1 / n, sum(pre) / len(pre), max(pre), collections.Counter(pre)


def nasumicno(T, rng):
    duz = [len(t) for t in T]; M = [k for t in T for k in t]
    for _ in range(500):
        rng.shuffle(M); cnt = collections.Counter(k[0] for k in M)
        order = sorted(M, key=lambda k: -cnt[k[0]]); N = [[] for _ in T]; ok = True
        for k in order:
            kand = [i for i in range(len(T)) if len(N[i]) < duz[i] and all(y[0] != k[0] for y in N[i])]
            if not kand: ok = False; break
            m = min(len(N[i]) / duz[i] for i in kand); N[rng.choice([i for i in kand if len(N[i]) / duz[i] == m])].append(k)
        if ok: return N
    return None


def najmanje_preklapanje(T, rng, koraka=20000):
    N = [list(t) for t in nasumicno(T, rng)]
    def kazna(N):
        return sum(len(set(a) & set(b)) ** 2 for a, b in itertools.combinations(N, 2))
    best = kazna(N)
    for _ in range(koraka):
        i, j = rng.sample(range(len(N)), 2); a = rng.randrange(len(N[i])); b = rng.randrange(len(N[j]))
        x, y = N[i][a], N[j][b]
        if x == y or any(z[0] == y[0] for z in N[i] if z != x) or any(z[0] == x[0] for z in N[j] if z != y): continue
        if y in N[i] or x in N[j]: continue
        N[i][a], N[j][b] = y, x
        k = kazna(N)
        if k <= best: best = k
        else: N[i][a], N[j][b] = x, y
    return N


rng = random.Random(16)
args = sys.argv[1:]
for plan, sel in zip(args[::2], args[1::2]):
    P = procene(sel)
    T = [[(l['p'], l['s'], l['l']) for l in t['legs']] for t in json.load(open(plan))['tickets']]
    T = [t for t in T if all(k in P for k in t)]
    print(f'\n{os.path.basename(plan)}: tiketa {len(T)}')
    E, B, mp, mx, dist = mere(T, P, rng)
    print(f'  odigrani plan        : očekivano čistih {E:4.2f} | bar jedan čist {B:4.0%} | parovi tiketa dele u proseku {mp:4.2f} stavki, najviše {mx} | {dict(sorted(dist.items()))}')
    rs = [mere(nasumicno(T, rng), P, rng, 3000) for _ in range(5)]
    print(f'  nasumičan raspored   : očekivano čistih {sum(r[0] for r in rs)/5:4.2f} | bar jedan čist {sum(r[1] for r in rs)/5:4.0%} | dele u proseku {sum(r[2] for r in rs)/5:4.2f}, najviše {max(r[3] for r in rs)}')
    N = najmanje_preklapanje(T, rng)
    E, B, mp, mx, dist = mere(N, P, rng)
    print(f'  najmanje preklapanje : očekivano čistih {E:4.2f} | bar jedan čist {B:4.0%} | dele u proseku {mp:4.2f}, najviše {mx} | {dict(sorted(dist.items()))}')


def grupisi(T, P, rng, koraka=30000):
    """lokalna pretraga koja povećava očekivani broj čistih (jake stavke se skupljaju na iste tikete)."""
    N = [list(t) for t in T]
    lp = [sum(math.log(P[k]) for k in t) for t in N]
    for _ in range(koraka):
        i, j = rng.sample(range(len(N)), 2); a = rng.randrange(len(N[i])); b = rng.randrange(len(N[j]))
        x, y = N[i][a], N[j][b]
        if x == y or y in N[i] or x in N[j]: continue
        if any(z[0] == y[0] for z in N[i] if z != x) or any(z[0] == x[0] for z in N[j] if z != y): continue
        ni = lp[i] - math.log(P[x]) + math.log(P[y]); nj = lp[j] - math.log(P[y]) + math.log(P[x])
        if math.exp(ni) + math.exp(nj) > math.exp(lp[i]) + math.exp(lp[j]):
            N[i][a], N[j][b] = y, x; lp[i], lp[j] = ni, nj
    return N


if os.environ.get('GRUPISI'):
    for plan, sel in zip(args[::2], args[1::2]):
        P = procene(sel)
        T = [[(l['p'], l['s'], l['l']) for l in t['legs']] for t in json.load(open(plan))['tickets']]
        T = [t for t in T if all(k in P for k in t)]
        N = grupisi(T, P, rng)
        E, B, mp, mx, dist = mere(N, P, rng)
        isti = sum(1 for a, b in itertools.combinations(N, 2) if set(a) == set(b))
        print(f'{os.path.basename(plan)} GRUPISANO: očekivano čistih {E:4.2f} | bar jedan čist {B:4.0%} | dele u proseku {mp:4.2f}, najviše {mx}, identičnih parova {isti} | {dict(sorted(dist.items()))}')
