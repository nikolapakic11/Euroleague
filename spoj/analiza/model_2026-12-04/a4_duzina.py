"""A4: očekivani povrat po dužini tiketa (Admiral bonus + minus povraćaji) i koliko je raspored koštao po danu."""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
from math import comb
BON={3:0,4:.03,5:.04,6:.07,7:.11,8:.16,9:.21,10:.26}
def bon(n): return BON.get(n,.26+.05*(n-10))
def ref(n,ost,ulog):
    if n in (7,8): k=1 if ost<50 else 2 if ost<70 else 3 if ost<96 else 5; return min(500,k*ulog)
    if n in (9,10): return min(500,5*ulog)
    return 0
def ev(n,p,u,ulog=100):
    cist=p**n; isp=ulog*u**n*(1+bon(n)); jedan=n*p**(n-1)*(1-p)
    return cist, (cist*isp + jedan*ref(n,u**(n-1),ulog))/ulog-1, jedan
print('OČEKIVANI POVRAT PO TIKETU (nezavisne noge): dužina | šansa čistog | sa 1 promašajem | povrat na ulog (sa povraćajem)')
for p,u,ime in ((0.553,1.92,'kao 17.11.-3.12. (55,3% @1,92)'),(0.584,1.91,'bez skokova (P+A 58,4% @1,91)'),(0.596,1.86,'najboljih 30% po danu (59,6% @1,86)'),(0.540,1.94,'cela ponuda ispod (54% @1,94)')):
    print(' ',ime)
    for n in (6,7,8,9,10,12):
        c,e,j=ev(n,p,u); print(f'    {n:2d} nogu: čist {c:6.2%}  jedan {j:5.1%}  povrat {e:+.0%}')
# koliko je raspored koštao: nasumično raspoređene iste noge (iste dužine tiketa) prema stvarnom
T,st=D2(); rnd=random.Random(7)
print('\nRASPORED PO DANU: noge prošle (mesta), čistih stvarno / očekivano nasumično, sa 1 promašajem stvarno / nasumično, najveća stavka (% tiketa)')
for d in sorted({t['date'] for t in T if t['date']>='2026-10-27'}):
    X=[t for t in T if t['date']==d]
    if len(X)<20: continue
    legs=[l['res'] for t in X for l in t['legs']]; sizes=[len(t['legs']) for t in X]
    ms=[sum(1 for l in t['legs'] if l['res']==0) for t in X]
    c0=c1=0; N=400
    for _ in range(N):
        idx=legs[:]; rnd.shuffle(idx); pos=0
        for s in sizes:
            m=sum(1 for r in idx[pos:pos+s] if r==0); pos+=s; c0+=m==0; c1+=m==1
    rep=collections.Counter((l['p'],l['stat']) for t in X for l in t['legs']).most_common(1)[0][1]
    print(f"  {d}: {len(X):3d} tiketa, noge {sum(1 for r in legs if r)/len(legs):.1%}  čistih {ms.count(0)} / {c0/N:.2f}  jedan {ms.count(1)} / {c1/N:.1f}  stavka max {rep/len(X):.0%}")
