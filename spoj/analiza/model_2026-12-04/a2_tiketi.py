"""A2: odigrane noge i tiketi iz aplikacije (24.9.-3.12.): prolaznost, kvote, povrat po dužini tiketa i periodu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
T,st=D2()
BON={3:0,4:.03,5:.04,6:.07,7:.11,8:.16,9:.21,10:.26}
def bon(n): return BON.get(n, .26+.05*(n-10)) if n>=3 else 0
def isplata(t):
    legs=[l for l in t['legs'] if l['res'] is not None]
    if any(l['res']==0 for l in t['legs']): return 0.0
    if any(l['res'] is None for l in t['legs']) and not legs: return t['stake']
    o=math.prod(l['odds'] for l in legs); n=len(legs)
    return t['bonus']+t['stake']*o if t.get('bonus') else t['stake']*o*(1+bon(n))
per=lambda d: 'do 23.10.' if d<='2026-10-23' else '27.10.-13.11.' if d<='2026-11-13' else '17.11.-3.12.'
A=collections.defaultdict(lambda:collections.Counter())
for t in T:
    nres=[l['res'] for l in t['legs']]
    if any(r is None for r in nres) and all(r is None for r in nres): continue
    k=per(t['date']); n=len(t['legs']); miss=sum(1 for r in nres if r==0)
    p=isplata(t); ref=t.get('refund') or 0
    for kk in (k,'UKUPNO'):
        a=A[kk]; a['tik']+=1; a['ulog']+=t['stake']; a['isplata']+=p; a['povracaj']+=ref; a['cisti']+=miss==0; a['jedan']+=miss==1
        A[(kk,n)]['tik']+=1; A[(kk,n)]['ulog']+=t['stake']; A[(kk,n)]['isplata']+=p; A[(kk,n)]['cisti']+=miss==0; A[(kk,n)]['jedan']+=miss==1; A[(kk,n)]['povracaj']+=ref
print('TIKETI po periodu: broj, uloženo, isplate (dobitni), upisani povraćaji, čistih, sa 1 promašajem, povrat')
for k in ('do 23.10.','27.10.-13.11.','17.11.-3.12.','UKUPNO'):
    a=A[k]; print(f"  {k:14} {a['tik']:5d} {a['ulog']:9,.0f} {a['isplata']:9,.0f} {a['povracaj']:7,.0f}  čistih {a['cisti']:3d} jedan {a['jedan']:4d}  povrat {(a['isplata']+a['povracaj'])/a['ulog']-1:+.0%}")
print('\nPO DUŽINI (ukupno): broj, uloženo, isplate, čistih, sa 1 promašajem')
for n in sorted({k[1] for k in A if isinstance(k,tuple) and k[0]=='UKUPNO'}):
    a=A[('UKUPNO',n)]; print(f"  {n:2d} nogu: {a['tik']:4d} {a['ulog']:8,.0f} {a['isplata']:9,.0f} čistih {a['cisti']:3d} jedan {a['jedan']:3d}")
# noge: po mestima i jedinstvene
print('\nNOGE (po mestima na tiketima): n, prošlo, prosečna kvota, povrat po nozi; po periodu')
for k in ('do 23.10.','27.10.-13.11.','17.11.-3.12.'):
    L=[l for t in T if per(t['date'])==k for l in t['legs'] if l['res'] is not None]
    U={}
    for t in T:
        if per(t['date'])!=k: continue
        for l in t['legs']:
            if l['res'] is not None: U[(t['date'],l['p'],l['stat'],l['line'])]=l
    for ime,X in (('mesta',L),('jedinstvene',list(U.values()))):
        print(f"  {k:14} {ime:11} {len(X):5d} prošlo {sum(l['res'] for l in X)/len(X):.1%} kvota {sum(l['odds'] for l in X)/len(X):.2f} povrat {sum(l['odds']*l['res'] for l in X)/len(X)-1:+.1%}")
print('\nNOGE 17.11.-3.12. po statistici (mesta): ')
L=[l for t in T if per(t['date'])=='17.11.-3.12.' for l in t['legs'] if l['res'] is not None]
for s in 'PSA':
    X=[l for l in L if l['stat']==s]; print(f"  {s}: {len(X)} prošlo {sum(l['res'] for l in X)/len(X):.1%} kvota {sum(l['odds'] for l in X)/len(X):.2f} povrat {sum(l['odds']*l['res'] for l in X)/len(X)-1:+.1%}")
print('\nPO DANU (17.11.-3.12.): tiketa, noge prošle (mesta), čistih, jedan')
for d in sorted({t['date'] for t in T if t['date']>='2026-11-17'}):
    X=[t for t in T if t['date']==d]; L=[l for t in X for l in t['legs'] if l['res'] is not None]
    ms=[sum(1 for l in t['legs'] if l['res']==0) for t in X]
    print(f"  {d}: {len(X):3d} noge {sum(l['res'] for l in L)/max(1,len(L)):.1%} kvota {sum(l['odds'] for l in L)/max(1,len(L)):.2f}  čistih {ms.count(0)} jedan {ms.count(1)} dužine {dict(collections.Counter(len(t['legs']) for t in X))}")
