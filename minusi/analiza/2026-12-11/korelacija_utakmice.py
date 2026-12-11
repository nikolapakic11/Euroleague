"""Da li minusi iz iste utakmice padaju zajedno? (11.12.2026)
Cela Admiral ponuda ispod sa ishodom (ponuda_ishodi.json u ovom folderu). Ostatak r = ishod − fer verovatnoća (iz obe kvote).
Merimo prosečnu korelaciju ostataka među parovima stavki: ista utakmica, isti tim, protivnici, različite utakmice istog dana.
Značajnost: permutacija (ostaci izmešani među utakmicama istog dana, 2.000 puta).
python3 -I minusi/analiza/2026-12-11/korelacija_utakmice.py [od_dana]"""
import json, os, sys, random, collections, math
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ponuda_ishodi.json')))
OD = sys.argv[1] if len(sys.argv) > 1 else '2026-10-27'   # kola 8+
R = json.load(open(f'{K}/baza/rows.json'))
GM = {}
for r in R: GM[(r['d'][:10], r['team'])] = (r['g'], r['opp'])
items = []
for d, L in P.items():
    if d < OD: continue
    for z in L:
        if z['res'] is None or not z.get('o'): continue
        g = GM.get((d, z['team']))
        if not g: continue
        a, b = 1 / z['u'], 1 / z['o']; f = a / (a + b)
        items.append(dict(d=d, g=g[0], t=z['team'], s=z['s'], k=z['k'], r=z['res'] - f, v=f * (1 - f), res=z['res'], f=f))
print('stavki', len(items), 'dana', len({x['d'] for x in items}), 'utakmica', len({(x['d'], x['g']) for x in items}))
def kor(items, filt):
    """prosečan proizvod standardizovanih ostataka za parove koji zadovoljavaju filt (bez istog igrača)."""
    by = collections.defaultdict(list)
    for x in items: by[x['d']].append(x)
    s = 0.0; n = 0
    for L in by.values():
        z = [(x, x['r'] / math.sqrt(x['v'])) for x in L]
        for i in range(len(z)):
            for j in range(i + 1, len(z)):
                a, b = z[i][0], z[j][0]
                if a['k'] == b['k'] or not filt(a, b): continue
                s += z[i][1] * z[j][1]; n += 1
    return s / n if n else float('nan'), n
F = {
    'ista utakmica': lambda a, b: a['g'] == b['g'],
    '  isti tim': lambda a, b: a['g'] == b['g'] and a['t'] == b['t'],
    '  protivnici': lambda a, b: a['g'] == b['g'] and a['t'] != b['t'],
    '  ista utakmica, poeni-poeni': lambda a, b: a['g'] == b['g'] and a['s'] == 'P' and b['s'] == 'P',
    'različite utakmice istog dana': lambda a, b: a['g'] != b['g'],
}
base = {k: kor(items, f) for k, f in F.items()}
# permutacija: unutar dana izmešaj dodelu utakmice/tima po stavkama (čuva veličine utakmica)
rng = random.Random(11); N = int(os.environ.get('PERM', '400'))
perm = collections.defaultdict(list)
by = collections.defaultdict(list)
for x in items: by[x['d']].append(x)
for _ in range(N):
    it2 = []
    for d, L in by.items():
        lab = [(x['g'], x['t']) for x in L]; rng.shuffle(lab)
        for x, (g, t) in zip(L, lab): y = dict(x); y['g'] = g; y['t'] = t; it2.append(y)
    for k in ('ista utakmica', '  isti tim', '  protivnici'):
        perm[k].append(kor(it2, F[k])[0])
print(f"\n{'':32s} korelacija  parova   p (permutacija, {N}x)")
for k, (c, n) in base.items():
    p = ''
    if k in perm: p = f"{sum(1 for v in perm[k] if v >= c) / N:.3f}"
    print(f"{k:32s} {c:+.4f}   {n:7d}   {p}")
# raspodela po utakmicama: koliko često utakmica obori većinu stavki
G = collections.defaultdict(list)
for x in items: G[(x['d'], x['g'])].append(x)
rows = []
for (d, g), L in G.items():
    if len(L) < 8: continue
    pr = sum(x['res'] for x in L) / len(L); ex = sum(x['f'] for x in L) / len(L)
    sd = math.sqrt(sum(x['v'] for x in L)) / len(L)
    rows.append((pr - ex) / sd)
var = sum(z * z for z in rows) / len(rows)
print(f"\nutakmica sa 8+ stavki: {len(rows)}; varijansa standardizovanog odstupanja utakmice {var:.2f} (1,00 = nezavisno)")
print('utakmica ispod -2 SD:', sum(1 for z in rows if z < -2), f'(očekivano kod nezavisnih ~{0.023*len(rows):.1f})', '| iznad +2 SD:', sum(1 for z in rows if z > 2))
