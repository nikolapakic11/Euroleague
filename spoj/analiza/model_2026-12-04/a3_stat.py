"""A3: skokovi, asistencije, poeni - da li je razlika stabilna (periodi, jedinstvene noge, cela ponuda, model)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
T,st=D2()
per=lambda d: 'do 23.10.' if d<='2026-10-23' else '27.10.-13.11.' if d<='2026-11-13' else '17.11.-3.12.'
print('ODIGRANE NOGE po statistici i periodu: jedinstvene (n, prošlo, kvota, povrat) | po mestima')
for k in ('do 23.10.','27.10.-13.11.','17.11.-3.12.'):
    for s in 'PSA':
        U={};M=[]
        for t in T:
            if per(t['date'])!=k: continue
            for l in t['legs']:
                if l['res'] is None or l['stat']!=s: continue
                U[(t['date'],l['p'],l['line'])]=l; M.append(l)
        X=list(U.values())
        if X: print(f"  {k:14} {s}: {len(X):4d} {sum(l['res'] for l in X)/len(X):.1%} {sum(l['odds'] for l in X)/len(X):.2f} {sum(l['odds']*l['res'] for l in X)/len(X)-1:+.1%} | {len(M):5d} {sum(l['res'] for l in M)/len(M):.1%} {sum(l['odds']*l['res'] for l in M)/len(M)-1:+.1%}")
S=json.load(open(f'{E}/spoj/provera/skup.json'))
print('\nCELA ADMIRAL PONUDA, kola 4-14 (spoj/provera/skup.json), ispod: n, prošlo, tržište, kvota, povrat')
for kola,ime in (((4,7),'kola 4-7'),((8,11),'kola 8-11'),((12,14),'kola 12-14')):
    for s in 'PSA':
        X=[x for x in S if x['izvor']=='admiral' and kola[0]<=x['kolo']<=kola[1] and x['s']==s and x['u']>=1.6]
        if X: print(f"  {ime:10} {s}: {len(X):4d} {sum(1-x['preko'] for x in X)/len(X):.1%} {sum(1-x['tr'] for x in X)/len(X):.3f} {sum(x['u'] for x in X)/len(X):.2f} {sum((x['u'] if not x['preko'] else 0)-1 for x in X)/len(X):+.1%}")
D=[z for z in D1() if z['u']>=1.60]
print('\nIZBOR DANA 12.11.-3.12. (D1), skokovi po mix: n, prošlo, povrat')
for a,b in ((0,.54),(.54,.58),(.58,.62),(.62,1)):
    for s in 'SAP':
        X=[z for z in D if z['s']==s and a<=z['mix']<b]
        if X: print(f"  {s} mix {a:.2f}-{b:.2f}: {len(X):4d} {sum(z['ispod'] for z in X)/len(X):.1%} {sum((z['u'] if z['ispod'] else 0)-1 for z in X)/len(X):+.1%}")
