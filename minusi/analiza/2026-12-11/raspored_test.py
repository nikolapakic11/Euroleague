"""Da li je raspored stavki po tiketima imao lošu sreću? (11.12.2026)
Za svaki dan: isti ishodi stavki, iste višestrukosti (koliko puta je stavka bila na tiketima), nasumičan raspored u osmice
uz pravilo da na tiketu nema dva puta istog igrača. Poredi broj čistih osmica sa stvarnim. Samo osmice sa 8 važećih parova.
python3 -I minusi/analiza/2026-12-11/raspored_test.py"""
import json, re, unicodedata, collections, random, os
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
s = open(f'{K}/minusi/aplikacija/evroliga-minusi.html').read()
st = json.loads(re.search(r'<script type="application/json" id="state">(.*?)</script>', s, re.S).group(1))
R = st['results']
def nk(x): x = unicodedata.normalize('NFD', x); return ''.join(c for c in x if unicodedata.category(c) != 'Mn').lower().strip()
rng = random.Random(7)
def rasporedi(stavke, n_t):
    """stavke: lista (igrač, ishod) sa ponavljanjem; vraća n_t tiketa po 8 različitih igrača ili None."""
    for _ in range(200):
        pool = stavke[:]; rng.shuffle(pool); T = [[] for _ in range(n_t)]; ok = True
        cnt = collections.Counter(p for p, _ in pool)
        pool.sort(key=lambda x: -cnt[x[0]])   # najčešće prvo, da se lakše rasporede
        for p, r in pool:
            kand = [t for t in T if len(t) < 8 and all(q != p for q, _ in t)]
            if not kand: ok = False; break
            m = min(len(t) for t in kand); kand = [t for t in kand if len(t) == m]
            rng.choice(kand).append((p, r))
        if ok: return T
    return None
for od, do in (('2026-09-01', '2026-10-31'), ('2026-11-01', '2026-12-31')):
    dani = collections.defaultdict(list); real = 0
    for t in st['tickets']:
        if not (od <= t['date'] <= do): continue
        v = []; pend = False
        for l in t['legs']:
            r = R.get(f"{t['round']}|{nk(l['p'])}|{l['stat']}|{l['line']}")
            if r is None: pend = True; break
            if r.get('dnp'): continue
            v.append((nk(l['p']), 1 if r['actual'] < l['line'] else 0))
        if pend or len(v) != 8: continue
        dani[t['date']].append(v); real += all(x for _, x in v)
    sims = []
    for _ in range(int(os.environ.get('N', '400'))):
        c = 0
        for d, T in dani.items():
            Tn = rasporedi([x for v in T for x in v], len(T))
            if Tn is None: Tn = T
            c += sum(all(x for _, x in t) for t in Tn)
        sims.append(c)
    m = sum(sims) / len(sims)
    print(od, do, 'dana', len(dani), 'osmica', sum(len(T) for T in dani.values()), '| stvarno čistih', real,
          '| nasumičan raspored istih ishoda (bez istog igrača na tiketu): prosek', round(m, 1),
          '| P(<= stvarno)', round(sum(1 for x in sims if x <= real) / len(sims), 3))
