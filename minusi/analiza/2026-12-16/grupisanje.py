"""Ravnomerno mešanje ili grupisanje jakih stavki? (16.12.2026)
Kola 8-17, Admiral, ispod, poeni i asistencije, kvota ispod >= 1,65, procena spoja >= 0,545 (sloj A).
Svaki dan: 30 osmica od istih stavki, svaka stavka isti broj puta (ravnomerno po mestima), bez istog igrača na tiketu.
Raspored: RAVNOMERNO (svaki tiket dobija sličan zbir snage), NASUMIČNO, GRUPISANO (jake sa jakima).
Mera: (1) po modelu: očekivano čistih i šansa za bar jedan čist (simulacija ishoda iz procena);
      (2) stvarno: koliko bi čistih bilo na stvarnim ishodima.
python3 -I minusi/analiza/2026-12-16/grupisanje.py"""
import json, os, sys, math, random, collections
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, K + '/spoj'); from signali import spoj_ispod
S = json.load(open(f'{K}/spoj/provera/skup.json'))
N_T, DUZ, PRAG = 30, 8, 0.545
by = collections.defaultdict(list)
for z in S:
    if z['izvor'] != 'admiral' or z['kolo'] < 8 or z['s'] == 'S' or z['u'] < 1.65 or z.get('preko') is None: continue
    p = spoj_ispod(1 - z['tr'], z.get('mpu'), z.get('pm'))
    if p >= PRAG: by[z['dan']].append(dict(k=z['k'], s=z['s'], l=z['l'], p=p, res=1 - z['preko']))


def mesta(L):
    n = N_T * DUZ; base, extra = divmod(n, len(L)); out = []
    Ls = sorted(L, key=lambda x: -x['p'])
    for i, x in enumerate(Ls): out += [x] * (base + (1 if i < extra else 0))
    return out


def slozi(L, nacin, rng):
    M = mesta(L)
    for _ in range(300):
        T = [[] for _ in range(N_T)]; lp = [0.0] * N_T; ok = True
        cnt = collections.Counter(x['k'] for x in M)
        if nacin == 'nasumicno':
            order = M[:]; rng.shuffle(order); order.sort(key=lambda x: -cnt[x['k']])
        else:
            order = sorted(M, key=lambda x: (-x['p'], rng.random()))
        for x in order:
            kand = [i for i in range(N_T) if len(T[i]) < DUZ and all(y['k'] != x['k'] for y in T[i])]
            if not kand: ok = False; break
            if nacin == 'ravnomerno':   # tiket sa najmanje stavki, pa najjači do sada (najveći log p) dobija sledeću; jake se rasipaju
                i = min(kand, key=lambda i: (len(T[i]), -lp[i], rng.random()))
            elif nacin == 'grupisano':  # popunjavaj redom: jake stavke u prve tikete koji imaju mesta
                i = min(kand)
            else:
                m = min(len(T[i]) for i in kand); i = rng.choice([i for i in kand if len(T[i]) == m])
            T[i].append(x); lp[i] += math.log(x['p'])
        if ok: return T
    return None


def model(T, rng, n):
    stav = {}
    for t in T:
        for x in t: stav[(x['k'], x['s'], x['l'])] = x['p']
    E = sum(math.prod(x['p'] for x in t) for t in T); bar1 = 0
    keys = list(stav)
    for _ in range(n):
        o = {k: rng.random() < stav[k] for k in keys}
        bar1 += any(all(o[(x['k'], x['s'], x['l'])] for x in t) for t in T)
    return E, bar1 / n


rng = random.Random(16)
uk = collections.defaultdict(lambda: [0.0, 0.0, 0.0, 0])
print(f"{'dan':10s} {'stavki':>6s} | " + ' | '.join(f'{n:^28s}' for n in ('ravnomerno', 'nasumicno', 'grupisano')))
for d, L in sorted(by.items()):
    if len(L) < 16: continue
    red = []
    for nacin in ('ravnomerno', 'nasumicno', 'grupisano'):
        Es, Bs, Rs = [], [], []
        for s in range(5 if nacin == 'nasumicno' else 1):
            T = slozi(L, nacin, rng)
            if T is None: continue
            E, B = model(T, rng, int(os.environ.get('SIM', '1500'))); R = sum(all(x['res'] for x in t) for t in T)
            Es.append(E); Bs.append(B); Rs.append(R)
        if not Es: red.append('nije moguće'); continue
        E, B, R = sum(Es) / len(Es), sum(Bs) / len(Bs), sum(Rs) / len(Rs)
        u = uk[nacin]; u[0] += E; u[1] += B; u[2] += R; u[3] += 1
        red.append(f'oček {E:4.2f} bar1 {B:4.0%} stv {R:4.1f}')
    print(f'{d:10s} {len(L):6d} | ' + ' | '.join(red), flush=True)
print('\nUKUPNO (po 30 osmica dnevno):')
for n, u in uk.items():
    print(f'  {n:11s} dana {u[3]:2d} | očekivano čistih po modelu {u[0]:5.2f} | dana sa bar jednim čistim (model) {u[1]:4.1f} | stvarno čistih {u[2]:4.1f}')
