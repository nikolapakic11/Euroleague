"""Opsezi poena za jedan dan, procena SAMO iz tržišta (Admiral over/under za poene na trenutnoj granici),
neparametarski iz istorije (isti postupak kao spoj/analiza/opseg_istorija.py, varijanta 'samo kvote', obe granice se računaju).
Upotreba: python3 spoj/analiza/opseg_trziste.py <opsezi.txt> <admiral_ponuda.json> [izlaz.json]"""
import io, os, sys, json, contextlib, re, unicodedata
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(R, 'spoj/analiza/an3.py'), encoding='utf8').read()
src = src[:src.index("print('  po stavci (p3")]
g = {'__file__': os.path.join(R, 'spoj/analiza/an3.py'), '__name__': 'an3_deo'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, 'an3', 'exec'), g)
F = [x for x in g['F'] if x['s'] == 'P' and x.get('act') is not None and x.get('actmin', 1) > 0 and x['izvor'] == 'admiral']
for x in F: x['tr_u'] = 1 - x['tr']
def nk(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace('-', ' ').replace('.', '')
    return ' '.join(w for w in s.split() if w not in ('jr', 'iii', 'iv'))
def P(l, p, a, b):
    sl = [x for x in F if abs(x['l'] - l) <= 3 and abs(x['tr_u'] - p) <= 0.06]
    if len(sl) < 60: sl = [x for x in F if abs(x['l'] - l) <= 4 and abs(x['tr_u'] - p) <= 0.10]
    if len(sl) < 40: return None, len(sl)
    return sum(a <= x['act'] <= b for x in sl) / len(sl), len(sl)
ops, ponuda = sys.argv[1], sys.argv[2]
A = {nk(x['p']): x for x in json.load(open(ponuda))['picks'] if x['s'] == 'P'}
out = []
for r in open(ops).read().strip().split(';'):
    ime, vr, op = r.split('|'); x = A.get(nk(ime))
    if not x: print('nema P u ponudi:', ime); continue
    fu = (1 / x['u']) / (1 / x['u'] + 1 / x['o'])
    for o in op.split(','):
        rr, k = o.split(':'); a, b = map(int, rr.split('-')); k = float(k)
        p, n = P(x['l'], fu, a, b)
        if p is None: continue
        out.append(dict(ime=ime, r=rr, k=k, l=x['l'], fu=round(fu, 3), p=round(p, 3), ev=round(p * k - 1, 3), n=n, t=x['t']))
out.sort(key=lambda o: -o['ev'])
print(f'istorija: {len(F)} granica poena sa ishodom')
for o in out: print(f"  {o['ime'][:20]:20} l{o['l']:<5} trž.ispod {o['fu']:.2f} | {o['r']:>6} @{o['k']:.2f}  P {o['p']:.0%}  EV {o['ev']:+.0%}  (n={o['n']})")
if len(sys.argv) > 3: json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False)
