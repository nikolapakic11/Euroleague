"""Ravnomeran plan tiketa (6.12.2026; analiza: minusi/analiza/2026-12-06/IZVESTAJ.md, odluke Nikole 6.12. i 10.12.).

Fokus je ČIST TIKET (povraćaji su nuspojava): bez jurenja kvote, bez rasporeda po kvoti.
Bitno je da se jedna STAVKA ne ponavlja mnogo; isti igrač sme sa više stavki (poeni, asistencije, skokovi) na RAZLIČITIM
tiketima (Nikola, 10.12.), na istom tiketu najviše jednom.

Slojevi bazena (kvota ispod >= 1,65, bez filtera 'granica podignuta', bez --van igrača):
  A  poeni i asistencije sa kalibrisanom procenom >= --min-p (0,55). Provera kola 8-15, P/A (spoj učen kroz vreme):
     ispod 0,52 ~47%, 0,52-0,55 51%, 0,55-0,58 57%, 0,58-0,62 59%, 0,62+ 64%.
  S  skokovi samo po TRŽIŠTU (naš model skokove bira naopako): fer verovatnoća ispod >= --s-trziste (0,53).
     Cela ponuda 8.10.-4.12.: tržište 0,53-0,56 -> 59,8% prošlo (n=87), 0,50-0,53 52,9%, 0,45-0,50 54,2%.
  B  (po želji) poeni i asistencije sa procenom od --min-p-b do --min-p (0,52-0,55 prolazi ~51%).
Sastav svakog tiketa je isti: --s-po-tiketu skokova (1), --b-po-tiketu iz B (0), ostalo iz A. U svakom sloju svaka stavka
isti broj puta (±1), nasumično; najviše jedan par sa kvotom ispod 1,70 po tiketu (pravilo od 28.10.). Zatim blago
izjednačavanje ukupnih kvota (zamene parova ISTOG sloja između tiketa), da nema tiketa sa samo niskim ili samo visokim
kvotama; očekivani broj čistih se time praktično ne menja (pregled ga pokazuje pre i posle).
Udeo jedne stavke = (broj mesta tog sloja na tiketu) / (broj stavki u sloju); broj tiketa ga ne menja.

  python3 minusi/optimizer/ravnomerno.py <sel_sve.json> --kolo 16 --osmice 40 --desetke 12
         [--ulog8 100] [--ulog10 50] [--min-p 0.55] [--s-trziste 0.53] [--s-po-tiketu 1] [--min-p-b 0.53 --b-po-tiketu 1 [--b-samo-desetke]]
         [--jedna-po-igracu] [--van "Ime Prezime,..."] [--seme 1] [--izlaz minusi/planovi/plan_admiral_..._DDmes.txt]

Ulaz je izlaz izbor.py (sel_sve*.json: c, p, t, s, l, u, fair, pr, pm, filt, g). Izlaz: plan za pomoćnik (v3).
Kalibrisana procena (A, B) kao u rang.py: logit p = 0,071 + 0,83·logit(tržište) + 0,412·(logit(mix) − logit(tržište)).
Za pregled se skok računa kao tržište + 0,05 (cela ponuda: skokovi ispod prolaze ~5 poena procenta češće od tržišta).
"""
import argparse, collections, json, math, random, sys

ap = argparse.ArgumentParser()
ap.add_argument('sel'); ap.add_argument('--kolo', type=int, required=True)
ap.add_argument('--osmice', type=int, default=0); ap.add_argument('--desetke', type=int, default=0)
ap.add_argument('--ulog8', type=float, default=100); ap.add_argument('--ulog10', type=float, default=50)
ap.add_argument('--min-p', type=float, default=0.55); ap.add_argument('--min-p-b', type=float, default=0.0)
ap.add_argument('--b-po-tiketu', type=int, default=0); ap.add_argument('--b-samo-desetke', action='store_true')
ap.add_argument('--s-trziste', type=float, default=0.53); ap.add_argument('--s-po-tiketu', type=int, default=1)
ap.add_argument('--jedna-po-igracu', action='store_true')
ap.add_argument('--niska', type=float, default=1.70); ap.add_argument('--odnos', type=float, default=1.25)
ap.add_argument('--van', default=''); ap.add_argument('--seme', type=int, default=1); ap.add_argument('--izlaz')
a = ap.parse_args()

lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
van = {x.strip().lower() for x in a.van.split(',') if x.strip()}
SL = {'A': [], 'B': [], 'S': []}
for x in json.load(open(a.sel)):
    if x['u'] < 1.65 or x.get('filt') == 'granica podignuta' or x['p'].lower() in van or not x.get('fair'):
        continue
    z = dict(x)
    if x['s'] == 'S':
        if x['fair'] >= a.s_trziste:
            z['prob'] = min(0.75, x['fair'] + 0.05); z['sloj'] = 'S'; SL['S'].append(z)
        continue
    if x.get('pr') is None:
        continue
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    z['prob'] = sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair'])))
    if z['prob'] >= a.min_p:
        z['sloj'] = 'A'; SL['A'].append(z)
    elif a.min_p_b and z['prob'] >= a.min_p_b:
        z['sloj'] = 'B'; SL['B'].append(z)
if a.jedna_po_igracu:                     # stari način: jedan igrač jedna stavka (najverovatnija, preko svih slojeva)
    sve = sorted(SL['A'] + SL['B'] + SL['S'], key=lambda z: -z['prob']); vid = set()
    for k in SL:
        SL[k] = []
    for z in sve:
        if z['p'] not in vid:
            vid.add(z['p']); SL[z['sloj']].append(z)
for k in SL:
    SL[k].sort(key=lambda z: -z['prob'])
rng = random.Random(a.seme)
nis = lambda it: it['u'] < a.niska


def rasporedi(items, n_t, kap, ranije=None):
    """kap = {sloj: mesta po tiketu}. U svakom sloju svaka stavka isti broj puta (±1); isti igrač najviše jednom po tiketu;
    najviše jedna niska kvota po tiketu. ranije = koliko je puta stavka već iskorišćena u prethodnoj grupi (osmice):
    višak (+1) dobijaju stavke koje su do sada najmanje korišćene, da ukupno ponavljanje bude što ravnomernije."""
    ranije = ranije or {}
    po_sloju = collections.defaultdict(list)
    for i, it in enumerate(items):
        po_sloju[it['sloj']].append(i)
    for _ in range(400):
        pl = []
        for s, k in kap.items():
            I = po_sloju[s]; S_ = n_t * k
            if not k:
                continue
            b, r = divmod(S_, len(I)); e = {i: b for i in I}
            red = sorted(I, key=lambda i: (ranije.get(i, 0), rng.random()))
            for i in red[:r]:
                e[i] += 1
            pl += [i for i in I for _ in range(e[i])]
        rng.shuffle(pl)
        po = collections.Counter(items[i]['p'] for i in pl)
        pl.sort(key=lambda i: (not nis(items[i]), -po[items[i]['p']]))
        cap = [dict(kap) for _ in range(n_t)]; tk = [[] for _ in range(n_t)]; ig = [set() for _ in range(n_t)]; nn = [0] * n_t; ok = True
        for i in pl:
            s = items[i]['sloj']; lo = nis(items[i])
            c = [j for j in range(n_t) if cap[j][s] > 0 and items[i]['p'] not in ig[j] and not (lo and nn[j])]
            if not c:
                ok = False; break
            mx = max(cap[j][s] for j in c); c = [j for j in c if cap[j][s] >= mx - 1]
            j = rng.choice(c); tk[j].append(i); cap[j][s] -= 1; ig[j].add(items[i]['p']); nn[j] += lo
        if ok:
            return tk
    return None


kv = lambda t, it: math.prod(it[i]['u'] for i in t)
pcis = lambda t, it: math.prod(it[i]['prob'] for i in t)


def izjednaci(tk, it, krug=4000):
    """Blago izjednačavanje ukupnih kvota: zamene parova istog sloja između tiketa sa najvećom i najmanjom kvotom."""
    for _ in range(krug):
        s = sorted(range(len(tk)), key=lambda j: kv(tk[j], it)); lo_, hi_ = s[0], s[-1]
        if kv(tk[hi_], it) / kv(tk[lo_], it) <= a.odnos:
            break
        tl, th = tk[lo_], tk[hi_]; pl_ = {it[i]['p'] for i in tl}; ph = {it[i]['p'] for i in th}
        cur = kv(th, it) / kv(tl, it); best = None
        for x in th:
            for y in tl:
                if it[x]['sloj'] != it[y]['sloj'] or it[x]['u'] <= it[y]['u']:
                    continue
                if it[x]['p'] in pl_ or it[y]['p'] in ph:
                    continue
                if (nis(it[x]) and sum(nis(it[i]) for i in tl if i != y)) or (nis(it[y]) and sum(nis(it[i]) for i in th if i != x)):
                    continue
                nl = [i for i in tl if i != y] + [x]; nh = [i for i in th if i != x] + [y]
                r = max(kv(nl, it), kv(nh, it)) / min(kv(nl, it), kv(nh, it))
                if r < cur - 1e-9 and (best is None or r < best[0]):
                    best = (r, x, y)
        if not best:
            break
        _, x, y = best; tk[lo_] = [i for i in tl if i != y] + [x]; tk[hi_] = [i for i in th if i != x] + [y]
    return tk


items = SL['A'] + SL['B'] + SL['S']
plan = []; pregled = collections.Counter(); grupe = []
for n_t, duz, ulog in ((a.osmice, 8, a.ulog8), (a.desetke, 10, a.ulog10)):
    if n_t <= 0:
        continue
    kS = a.s_po_tiketu if SL['S'] else 0
    kB = a.b_po_tiketu if SL['B'] and (duz == 10 or not a.b_samo_desetke) else 0
    kap = {'A': duz - kS - kB, 'S': kS, 'B': kB}
    tk = rasporedi(items, n_t, kap, dict(pregled))
    if not tk:
        sys.exit(f'STOP: {n_t} tiketa od {duz} parova ne može da se složi (slojevi A {len(SL["A"])}, S {len(SL["S"])}, B {len(SL["B"])})')
    e0 = sum(pcis(t, items) for t in tk); k0 = [kv(t, items) for t in tk]
    tk = izjednaci(tk, items)
    grupe.append((duz, n_t, kap, tk, e0, k0))
    for t in tk:
        plan.append({'stake': ulog, 'legs': [{k: items[i][k] for k in ('c', 'p', 't', 's', 'l', 'u')} for i in t]})
        for i in t:
            pregled[i] += 1

igr = collections.Counter(z['p'] for z in items)
print(f"Bazen: A (P/A, procena >= {a.min_p}) {len(SL['A'])}, S (skokovi, tržište >= {a.s_trziste}) {len(SL['S'])}"
      + (f", B (procena {a.min_p_b}-{a.min_p}) {len(SL['B'])}" if a.min_p_b else '')
      + f" | ukupno {len(items)} stavki, {len(igr)} igrača ({sum(1 for v in igr.values() if v > 1)} sa više stavki)")
for duz, n_t, kap, tk, e0, k0 in grupe:
    c = collections.Counter(i for t in tk for i in t); kk = [kv(t, items) for t in tk]
    delovi = []
    for s in ('A', 'B', 'S'):
        if kap[s]:
            I = [i for i in c if items[i]['sloj'] == s]; m = max(c[i] for i in I)
            delovi.append(f"{s}: {kap[s]} po tiketu, {len(I)} stavki, svaka na {min(c[i] for i in I)}–{m} tiketa (najviše {m/n_t:.0%})")
    ig = collections.Counter()
    for t in tk:
        for i in t:
            ig[items[i]['p']] += 1
    pmax = ig.most_common(1)[0]
    print(f"  {n_t} × {duz}: " + '; '.join(delovi))
    print(f"      igrač sa više stavki najviše na {pmax[1]} od {n_t} tiketa ({pmax[1]/n_t:.0%}, {pmax[0]}); "
          f"ukupne kvote {min(k0):.0f}–{max(k0):.0f} -> {min(kk):.0f}–{max(kk):.0f}; očekivano čistih {e0:.2f} -> {sum(pcis(t, items) for t in tk):.2f}")
print('Izloženost:', ', '.join(f"{items[i]['p'].split()[-1]} {items[i]['s']}{items[i]['l']}×{n}" for i, n in pregled.most_common()))
if a.izlaz:
    json.dump({'v': 1, 'round': a.kolo, 'tickets': plan}, open(a.izlaz, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('Plan:', a.izlaz, f"({len(plan)} tiketa, ulog {sum(t['stake'] for t in plan):,.0f} din)")
