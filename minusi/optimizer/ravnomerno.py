"""Ravnomeran plan tiketa (6.12.2026; analiza: minusi/analiza/2026-12-06/IZVESTAJ.md).

Bazen: poeni i asistencije (bez skokova), kvota ispod >= 1,65, bez filtera 'granica podignuta', jedan igrač jedna
stavka (najbolja), kalibrisana verovatnoća bar --min-p (0,52; inače vrednost uvlači „lutrijske“ asistencije ispod 1,5
@2,3+); bolja polovina dana po VREDNOSTI (kalibrisana verovatnoća × kvota) ili po verovatnoći (--po verovatnoca).
Na malim danima bazen se širi (sledeće po rangu, i dalje sa procenom >= --min-p) dok jedna stavka ne bude na najviše
--cilj tiketa (0,25: osmice >= 32 stavke, desetke >= 40; isto pravilo kao 14.11.).
Raspored: osmice i desetke posebno, svaka stavka isti broj puta (±1), isti igrač najviše jednom po tiketu,
najviše jedan par sa kvotom ispod 1,70 po tiketu (pravilo od 28.10.).
Posle rasporeda: zamene parova između osmica, da što više osmica posle bilo kog jednog promašaja ima ostatak
kvote >= 100 (povraćaj 5×; 96,0 je dalo 3×, granica je između 96 i 99); stavke i broj ponavljanja se ne menjaju.

  python3 minusi/optimizer/ravnomerno.py <sel_sve.json> --kolo 16 --osmice 20 --desetke 8
         [--ulog8 100] [--ulog10 50] [--udeo 0.5] [--po vrednost|verovatnoca] [--cilj 0.25]
         [--van "Ime Prezime,..."] [--seme 1] [--izlaz minusi/planovi/plan.txt]

Ulaz je izlaz izbor.py (sel_sve*.json: c, p, t, s, l, u, fair, pr, pm, filt, g).
Kalibrisana verovatnoća kao u rang.py: logit p = 0,071 + 0,83·logit(tržište) + 0,412·(logit(mix) − logit(tržište)).
"""
import argparse, collections, json, math, random, sys

ap = argparse.ArgumentParser()
ap.add_argument('sel'); ap.add_argument('--kolo', type=int, required=True)
ap.add_argument('--osmice', type=int, default=0); ap.add_argument('--desetke', type=int, default=0)
ap.add_argument('--ulog8', type=float, default=100); ap.add_argument('--ulog10', type=float, default=50)
ap.add_argument('--udeo', type=float, default=0.5); ap.add_argument('--po', default='vrednost', choices=['vrednost', 'verovatnoca'])
ap.add_argument('--cilj', type=float, default=0.25); ap.add_argument('--van', default='')
ap.add_argument('--seme', type=int, default=1); ap.add_argument('--izlaz')
ap.add_argument('--niska', type=float, default=1.70); ap.add_argument('--prag5', type=float, default=100.0)
ap.add_argument('--min-p', type=float, default=0.52)
a = ap.parse_args()

lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
van = {x.strip().lower() for x in a.van.split(',') if x.strip()}
S = json.load(open(a.sel))
M = []
for x in S:
    if x['s'] not in ('P', 'A') or x['u'] < 1.65 or x.get('filt') == 'granica podignuta' or x['p'].lower() in van:
        continue
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    z = dict(x); z['pcal'] = sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
    if z['pcal'] >= a.min_p:
        M.append(z)
key = (lambda z: z['pcal'] * z['u']) if a.po == 'vrednost' else (lambda z: z['pcal'])
M.sort(key=key, reverse=True)
_vid = set(); _M = []
for z in M:                      # jedan igrač jedna stavka (najbolja po rangu)
    if z['p'] not in _vid:
        _vid.add(z['p']); _M.append(z)
M = _M
rng = random.Random(a.seme)


def rasporedi(items, sizes):
    """Svaka stavka isti broj puta (±1), nasumično, isti igrač najviše jednom po tiketu."""
    N, S_ = len(items), sum(sizes)
    for _ in range(300):
        b, r = divmod(S_, N); e = [b] * N
        for i in rng.sample(range(N), r):
            e[i] += 1
        pl = [i for i in range(N) for _ in range(e[i])]; rng.shuffle(pl)
        po = collections.Counter(items[i]['p'] for i in pl); pl.sort(key=lambda i: -po[items[i]['p']])
        tk = [[] for _ in sizes]; free = list(sizes); ig = [set() for _ in sizes]; nis = [0] * len(sizes); ok = True
        pl.sort(key=lambda i: (-po[items[i]['p']], items[i]['u'] >= a.niska))
        for i in pl:
            lo = items[i]['u'] < a.niska
            c = [j for j in range(len(sizes)) if free[j] > 0 and items[i]['p'] not in ig[j] and not (lo and nis[j])]
            if not c:
                ok = False; break
            mx = max(free[j] for j in c); c = [j for j in c if free[j] >= mx - 1]
            j = rng.choice(c); tk[j].append(i); free[j] -= 1; ig[j].add(items[i]['p']); nis[j] += lo
        if ok:
            return tk
    return None


def ostatak(t, items):
    o = [items[i]['u'] for i in t]; return math.prod(o) / max(o)


def popravi_osmice(tk, items, prag=100.0, krug=2000):
    """Zamene parova između tiketa: što više tiketa sa ostatkom kvote >= prag (posle najgoreg jednog promašaja)."""
    for _ in range(krug):
        ispod = [j for j in range(len(tk)) if ostatak(tk[j], items) < prag]
        if not ispod:
            break
        a_ = min(ispod, key=lambda j: ostatak(tk[j], items)); uspeh = False
        for b_ in sorted(range(len(tk)), key=lambda j: -ostatak(tk[j], items)):
            if b_ == a_:
                continue
            ta, tb = tk[a_], tk[b_]; pa = {items[i]['p'] for i in ta}; pb = {items[i]['p'] for i in tb}
            best = None
            for x in ta:
                for y in tb:
                    if items[y]['u'] <= items[x]['u'] or x == y:
                        continue
                    if (items[y]['p'] in pa and items[y]['p'] != items[x]['p']) or (items[x]['p'] in pb and items[x]['p'] != items[y]['p']):
                        continue
                    if (items[y]['u'] < a.niska and sum(items[i]['u'] < a.niska for i in ta if i != x) >= 1) or \
                       (items[x]['u'] < a.niska and sum(items[i]['u'] < a.niska for i in tb if i != y) >= 1):
                        continue
                    na = [i for i in ta if i != x] + [y]; nb = [i for i in tb if i != y] + [x]
                    oa, ob = ostatak(na, items), ostatak(nb, items)
                    if ob < prag and ostatak(tb, items) >= prag:
                        continue          # ne kvari tiket koji je već iznad praga
                    if best is None or oa > best[0]:
                        best = (oa, x, y)
            if best and best[0] > ostatak(ta, items):
                _, x, y = best; tk[a_] = [i for i in ta if i != x] + [y]; tk[b_] = [i for i in tb if i != y] + [x]; uspeh = True
                break
        if not uspeh:
            break
    return tk


def bazen(sizes):
    """Bolja polovina (a.udeo), ali bar dužina/cilj stavki; ako se ne može složiti, širi po 3 stavke."""
    n = max(round(len(M) * a.udeo), math.ceil(max(sizes) / a.cilj)); n = min(n, len(M))
    while n <= len(M):
        tk = rasporedi(M[:n], sizes)
        if tk:
            return M[:n], tk
        n += 3
    sys.exit('STOP: ni cela ponuda ne može da se složi u ovoliko tiketa')


plan = []; pregled = collections.Counter(); grupe = []
for n_t, duz, ulog in ((a.osmice, 8, a.ulog8), (a.desetke, 10, a.ulog10)):
    if n_t <= 0:
        continue
    items, tk = bazen([duz] * n_t)
    if duz == 8:
        tk = popravi_osmice(tk, items, a.prag5)
    grupe.append((duz, n_t, items, tk))
    for t in tk:
        plan.append({'stake': ulog, 'legs': [{k: items[i][k] for k in ('c', 'p', 't', 's', 'l', 'u')} for i in t]})
        for i in t:
            pregled[(items[i]['p'], items[i]['s'], items[i]['l'])] += 1

uk = len(plan)
print(f"Bazen: {len(M)} stavki P/A (kvota >= 1,65), rang po {a.po}")
for duz, n_t, items, tk in grupe:
    ost = [ostatak(t, items) for t in tk]; kv = [math.prod(items[i]['u'] for i in t) for t in tk]
    pp = sum(items[i]['pcal'] for i in range(len(items))) / len(items)
    print(f"  {n_t} × {duz} parova: {len(items)} stavki (prosečna proc. {pp:.3f}, kvota {sum(z['u'] for z in items)/len(items):.2f}), "
          f"ukupna kvota {min(kv):.0f}–{max(kv):.0f}" + (f", ostatak posle 1 promašaja >= {a.prag5:.0f} (5×): {sum(o >= a.prag5 for o in ost)} od {n_t}" if duz == 8 else ''))
for duz, n_t, items, tk in grupe:
    c = collections.Counter(i for t in tk for i in t); mx = max(c.values())
    print(f"  {duz} parova: svaka stavka na {min(c.values())}–{mx} od {n_t} tiketa (najviše {mx/n_t:.0%}; ravnomerno je to oko {duz}/{len(items)} = {duz/len(items):.0%})"
          + (f'  <-- iznad cilja {a.cilj:.0%}: nema dovoljno stavki sa procenom >= {a.min_p}; manje ponavljanje traži kraće tikete' if duz / len(items) > a.cilj + 0.02 else ''))
print('Izloženost (svi tiketi):', ', '.join(f"{p.split()[-1]} {s}{l}×{c}" for (p, s, l), c in pregled.most_common()))
if a.izlaz:
    json.dump({'v': 1, 'round': a.kolo, 'tickets': plan}, open(a.izlaz, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('Plan:', a.izlaz, f"({uk} tiketa, ulog {sum(t['stake'] for t in plan):,.0f} din)")
