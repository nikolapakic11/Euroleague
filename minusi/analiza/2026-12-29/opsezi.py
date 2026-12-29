"""Opseg poena igrača (Admiral, 16.12.2026): verovatnoća da igrač postigne poene u opsegu.
Raspodela poena: negativna binomna; srednja vrednost podešena tako da P(ispod glavne granice) = kalibrisana procena
(tržište + model, kao u ravnomerno.py), rasipanje iz igračeve sezone (CV poena, skupljeno ka 0,6).
Opseg „a-b“: tumačenje nije sigurno, računamo [a, b-1] i [a+1, b] (0-5 -> 0..5) i uzimamo manju verovatnoću.
python3 -I minusi/analiza/2026-12-16/opsezi.py <opsezi.json> <sel_sve.json>"""
import json, sys, math, os, re, unicodedata, statistics as st
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
lg = lambda p: math.log(p / (1 - p)); sg = lambda z: 1 / (1 + math.exp(-z))
def nk(x):
    t = unicodedata.normalize('NFD', x); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn').lower()
    t = re.sub(r"[.'\-]", ' ', t); return ' '.join(w for w in t.split() if w not in ('jr', 'iii', 'ii', 'iv'))
OPS = json.load(open(sys.argv[1])); SEL = json.load(open(sys.argv[2]))
R = json.load(open(f'{K}/baza/rows.json'))
pts = {}
for r in R:
    if r.get('min', 0) and r['min'] >= 5: pts.setdefault(nk(r['p']) if 'p' in r else nk(r.get('name', '')), []).append(r['P'])
def nb_pmf(mu, var, kmax=80):
    if var <= mu * 1.01:
        return [math.exp(-mu + k * math.log(mu) - math.lgamma(k + 1)) for k in range(kmax)]
    r = mu * mu / (var - mu); p = r / (r + mu)
    return [math.exp(math.lgamma(k + r) - math.lgamma(r) - math.lgamma(k + 1) + r * math.log(p) + k * math.log(1 - p)) for k in range(kmax)]
def cdf(pmf, x): return sum(pmf[:int(math.floor(x)) + 1])
glavna = {}
for x in SEL:
    if x['s'] != 'P' or not x.get('fair') or x.get('pr') is None: continue
    m = (x['pr'] + 1 - x['pm']) / 2 if x.get('pm') is not None else x['pr']
    glavna[nk(x['p'])] = (x['l'], sg(0.071 + 0.83 * lg(x['fair']) + 0.412 * (lg(m) - lg(x['fair']))), x['fair'])
out = []
for ime, opsezi in OPS.items():
    k = nk(ime); g = glavna.get(k) or next((v for kk, v in glavna.items() if kk.split()[-1] == k.split()[-1]), None)
    if not g: print('nema glavne granice:', ime); continue
    l, pc, fair = g
    h = pts.get(k) or next((v for kk, v in pts.items() if kk.split()[-1] == k.split()[-1]), [])
    cv = (0.5 * (st.pstdev(h) / max(1, st.mean(h))) + 0.5 * 0.6) if len(h) >= 5 else 0.6
    lo, hi = 0.5, 40.0
    for _ in range(60):
        mu = (lo + hi) / 2; pmf = nb_pmf(mu, max(mu * 1.05, (cv * mu) ** 2))
        if cdf(pmf, l) > pc: lo = mu
        else: hi = mu
    pmf = nb_pmf(mu, max(mu * 1.05, (cv * mu) ** 2))
    for (a, b, kv) in opsezi:
        pA = sum(pmf[a:b]); pB = sum(pmf[(a + 1 if a > 0 else 0):b + 1]); pI = sum(pmf[a:b + 1])
        p = pI  # od 24.11.: obe granice se računaju
        out.append(dict(p=ime, op=f'{a}-{b}', kv=kv, ver=round(p, 3), ver_ukljuceno=round(pI, 3), ev=round(p * kv, 3), mu=round(mu, 1), granica=l, ispod=round(pc, 3)))
out.sort(key=lambda z: -z['ver'])
json.dump(out, open('/tmp/r20d1/opsezi_ver.json', 'w'), ensure_ascii=False, indent=0)
print(f"{'igrač':24s} {'opseg':6s} {'kvota':>5s} {'šansa':>6s} {'(ako su obe granice uključene)':>12s} {'EV':>5s} {'očekivano poena':>8s}")
for z in out[:80]:
    print(f"{z['p']:24s} {z['op']:6s} {z['kv']:5.2f} {z['ver']:6.1%} {z['ver_ukljuceno']:12.1%} {z['ev']:5.2f} {z['mu']:8.1f} (glavna {z['granica']}, ispod {z['ispod']:.2f})")
