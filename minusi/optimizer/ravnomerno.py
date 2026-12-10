"""Ravnomeran plan tiketa (6.12.2026; analiza: minusi/analiza/2026-12-06/IZVESTAJ.md, odluke Nikole 6.12.).

Fokus je ČIST TIKET (povraćaji su nuspojava): bez jurenja kvote, bez rasporeda po kvoti.
Bazen: poeni i asistencije (bez skokova), kvota ispod >= 1,65, bez filtera 'granica podignuta', jedan igrač jedna stavka
(najverovatnija), kalibrisana procena >= --min-p (0,55: provera kola 8-15, P/A: ispod 0,55 prolazi ~50% i manje,
0,55-0,58 57%, 0,58-0,62 59%, 0,62+ 64%). Od 10.12. (Nikola: 22-25% jednog igrača je mnogo) uzimaju se SVE jake
stavke, pa je jedan igrač na oko dužina/broj stavki tiketa (10.12.: 44 stavke -> 18% osmica). Niže ponavljanje traži
niži prag (--min-p 0,54 -> ~15%, 0,53 -> ~12%), uz manje čistih tiketa (10.12., 25 osmica: 0,29 -> 0,24 -> 0,21).
--cilj X (npr. 0,22) vraća stari način: samo najjačih toliko stavki da jedna bude na najviše X tiketa.
Raspored: osmice i desetke posebno, svaka stavka isti broj puta (±1), nasumično, isti igrač najviše jednom po tiketu,
najviše jedan par sa kvotom ispod 1,70 po tiketu (pravilo od 28.10.). Zatim blago izjednačavanje ukupnih kvota tiketa
(zamene parova između tiketa, iste stavke i isti broj ponavljanja), da nijedan tiket nema samo niske ili samo visoke
kvote; pregled pokazuje i očekivani broj čistih tiketa pre i posle izjednačavanja.

  python3 minusi/optimizer/ravnomerno.py <sel_sve.json> --kolo 16 --osmice 30 --desetke 10
         [--ulog8 100] [--ulog10 50] [--min-p 0.55] [--cilj X] [--van "Ime Prezime,..."] [--seme 1]
         [--izlaz minusi/planovi/plan_admiral_..._DDmes.txt]

Ulaz je izlaz izbor.py (sel_sve*.json: c, p, t, s, l, u, fair, pr, pm, filt, g). Izlaz: plan za pomoćnik (v3).
Kalibrisana procena kao u rang.py: logit p = 0,071 + 0,83·logit(tržište) + 0,412·(logit(mix) − logit(tržište)).
"""
import argparse, collections, json, math, random, sys

ap = argparse.ArgumentParser()
ap.add_argument('sel'); ap.add_argument('--kolo', type=int, required=True)
ap.add_argument('--osmice', type=int, default=0); ap.add_argument('--desetke', type=int, default=0)
ap.add_argument('--ulog8', type=float, default=100); ap.add_argument('--ulog10', type=float, default=50)
ap.add_argument('--min-p', type=float, default=0.55); ap.add_argument('--cilj', type=float, default=None)
ap.add_argument('--niska', type=float, default=1.70); ap.add_argument('--odnos', type=float, default=1.25)
ap.add_argument('--van', default=''); ap.add_argument('--seme', type=int, default=1); ap.add_argument('--izlaz')
a = ap.parse_args()

lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
van = {x.strip().lower() for x in a.van.split(',') if x.strip()}
best = {}
for x in json.load(open(a.sel)):
    if x['s'] not in ('P', 'A') or x['u'] < 1.65 or x.get('filt') == 'granica podignuta' or x['p'].lower() in van:
        continue
    if x.get('pr') is None or not x.get('fair'):
        continue
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    z = dict(x); z['pcal'] = sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
    if z['pcal'] >= a.min_p and (x['p'] not in best or z['pcal'] > best[x['p']]['pcal']):
        best[x['p']] = z                      # jedan igrač jedna stavka: najverovatnija
M = sorted(best.values(), key=lambda z: -z['pcal'])
rng = random.Random(a.seme)
nis = lambda it: it['u'] < a.niska


def rasporedi(items, sizes):
    """Svaka stavka isti broj puta (±1), nasumično, isti igrač najviše jednom, najviše jedna niska kvota po tiketu."""
    N, S = len(items), sum(sizes)
    for _ in range(300):
        b, r = divmod(S, N); e = [b] * N
        for i in rng.sample(range(N), r):
            e[i] += 1
        pl = [i for i in range(N) for _ in range(e[i])]; rng.shuffle(pl)
        pl.sort(key=lambda i: not nis(items[i]))          # niske kvote prve (najviše jedna po tiketu)
        tk = [[] for _ in sizes]; free = list(sizes); ig = [set() for _ in sizes]; nn = [0] * len(sizes); ok = True
        for i in pl:
            lo = nis(items[i])
            c = [j for j in range(len(sizes)) if free[j] > 0 and items[i]['p'] not in ig[j] and not (lo and nn[j])]
            if not c:
                ok = False; break
            mx = max(free[j] for j in c); c = [j for j in c if free[j] >= mx - 1]
            j = rng.choice(c); tk[j].append(i); free[j] -= 1; ig[j].add(items[i]['p']); nn[j] += lo
        if ok:
            return tk
    return None


kv = lambda t, it: math.prod(it[i]['u'] for i in t)
pcis = lambda t, it: math.prod(it[i]['pcal'] for i in t)


def izjednaci(tk, it, krug=3000):
    """Blago izjednačavanje: zamene između tiketa sa najvećom i najmanjom ukupnom kvotom dok odnos ne padne ispod --odnos."""
    for _ in range(krug):
        s = sorted(range(len(tk)), key=lambda j: kv(tk[j], it)); lo_, hi_ = s[0], s[-1]
        if kv(tk[hi_], it) / kv(tk[lo_], it) <= a.odnos:
            break
        tl, th = tk[lo_], tk[hi_]; pl_ = {it[i]['p'] for i in tl}; ph = {it[i]['p'] for i in th}
        cur = kv(th, it) / kv(tl, it); bestc = None
        for x in th:                       # x: viša kvota iz najskupljeg tiketa, y: niža iz najjeftinijeg
            for y in tl:
                if it[x]['u'] <= it[y]['u']:
                    continue
                if (it[x]['p'] in pl_) or (it[y]['p'] in ph):
                    continue
                if (nis(it[x]) and sum(nis(it[i]) for i in tl if i != y)) or (nis(it[y]) and sum(nis(it[i]) for i in th if i != x)):
                    continue
                nl = [i for i in tl if i != y] + [x]; nh = [i for i in th if i != x] + [y]
                r = max(kv(nl, it), kv(nh, it)) / min(kv(nl, it), kv(nh, it))
                if r < cur - 1e-9 and (bestc is None or r < bestc[0]):
                    bestc = (r, x, y)
        if not bestc:
            break
        _, x, y = bestc; tk[lo_] = [i for i in tl if i != y] + [x]; tk[hi_] = [i for i in th if i != x] + [y]
    return tk


plan = []; pregled = collections.Counter(); grupe = []
for n_t, duz, ulog in ((a.osmice, 8, a.ulog8), (a.desetke, 10, a.ulog10)):
    if n_t <= 0:
        continue
    n = len(M) if a.cilj is None else min(len(M), math.ceil(duz / a.cilj))
    while True:
        items = M[:n]; tk = rasporedi(items, [duz] * n_t)
        if tk or n >= len(M):
            break
        n += 1
    if not tk:
        sys.exit(f'STOP: {n_t} tiketa od {duz} parova ne može da se složi iz {len(M)} stavki')
    e0 = sum(pcis(t, items) for t in tk); k0 = [kv(t, items) for t in tk]
    tk = izjednaci(tk, items)
    grupe.append((duz, n_t, items, tk, e0, k0))
    for t in tk:
        plan.append({'stake': ulog, 'legs': [{k: items[i][k] for k in ('c', 'p', 't', 's', 'l', 'u')} for i in t]})
        for i in t:
            pregled[(items[i]['p'], items[i]['s'], items[i]['l'])] += 1

print(f"Jakih stavki (P/A, kvota >= 1,65, procena >= {a.min_p}, jedan igrač jedna stavka): {len(M)}")
for duz, n_t, items, tk, e0, k0 in grupe:
    c = collections.Counter(i for t in tk for i in t); mx = max(c.values()); kk = [kv(t, items) for t in tk]
    print(f"  {n_t} × {duz}: {len(items)} stavki (procena {min(z['pcal'] for z in items):.3f}–{max(z['pcal'] for z in items):.3f}, "
          f"kvote {min(z['u'] for z in items):.2f}–{max(z['u'] for z in items):.2f}), svaka na {min(c.values())}–{mx} tiketa "
          f"(najviše {mx/n_t:.0%}; ravnomerno {duz}/{len(items)} = {duz/len(items):.0%})"
          + (f'  <-- iznad cilja {a.cilj:.0%}: jakih stavki nema dovoljno' if a.cilj and duz / len(items) > a.cilj + 0.02 else ''))
    print(f"      ukupne kvote tiketa: pre izjednačavanja {min(k0):.0f}–{max(k0):.0f}, posle {min(kk):.0f}–{max(kk):.0f}; "
          f"očekivano čistih tiketa {e0:.2f} -> {sum(pcis(t, items) for t in tk):.2f}")
print('Izloženost (svi tiketi):', ', '.join(f"{p.split()[-1]} {s}{l}×{c}" for (p, s, l), c in pregled.most_common()))
if a.izlaz:
    json.dump({'v': 1, 'round': a.kolo, 'tickets': plan}, open(a.izlaz, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('Plan:', a.izlaz, f"({len(plan)} tiketa, ulog {sum(t['stake'] for t in plan):,.0f} din)")
