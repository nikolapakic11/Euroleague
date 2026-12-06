"""Rizik rasporeda (6.12.2026): ISTE stavke, ISTE kvote, ishodi izvučeni nasumično (svaka noga prolazi sa istom
verovatnoćom p, nezavisno). Poredi stvarni (zgusnut) raspored tiketa i ravnomeran raspored istih stavki.
Pošto sve stavke imaju istu verovatnoću, očekivana zarada je ista; razlika je samo u kolebanju."""
import json,math,random,collections,sys,os
E='/home/claude/Euroleague'; os.chdir(E)
sys.path.insert(0,E+'/minusi/analiza/2026-12-06')
src=open(E+'/minusi/analiza/2026-12-06/sim_ravnomerno.py').read().split('dani=sorted(')[0]
exec(src)
p=float(sys.argv[1]) if len(sys.argv)>1 else 0.555; RUNS=int(sys.argv[2]) if len(sys.argv)>2 else 1000
dani=[d for d in sorted(P) if any(t['date']==d for t in T) and d>='2026-10-27']
rng=random.Random(11)
DAY={}
for d in dani:
    TT=[t for t in T if t['date']==d]
    U={}; tk=[]
    for t in TT:
        idx=[]
        for l in t['legs']:
            k=(nk(l['p']),l['stat'],l['line'])
            if k not in U: U[k]=len(U)
            idx.append(U[k])
        tk.append(idx)
    items=[None]*len(U)
    for t in TT:
        for l in t['legs']: items[U[(nk(l['p']),l['stat'],l['line'])]]=(nk(l['p']),l['odds'],l['res'])
    void=[it[2] is None for it in items]
    DAY[d]=(TT,tk,items,void)
ul=sum(t['stake'] for d in dani for t in DAY[d][0])
tot_s=[];tot_r=[]
for r in range(RUNS):
    a=b=0.0
    for d in dani:
        TT,tk,items,void=DAY[d]
        res=[None if void[i] else (1 if rng.random()<p else 0) for i in range(len(items))]
        for t,idx in zip(TT,tk): x=ishod([(items[i][1],res[i]) for i in idx],t['stake']); a+=x[0]+x[1]
        rt=rasporedi(items,[len(t['legs']) for t in TT],rng)
        for t,idx in zip(TT,rt): x=ishod([(items[i][1],res[i]) for i in idx],t['stake']); b+=x[0]+x[1]
    tot_s.append(a); tot_r.append(b)
for ime,X in (('stvarni raspored (zgusnut)',tot_s),('ravnomeran raspored',tot_r)):
    X=sorted(X); n=len(X)
    print(f"p={p}: {ime:28} prosek {sum(X)/n/ul-1:+.0%}, medijana {X[n//2]/ul-1:+.0%}, 10-90% [{X[n//10]/ul-1:+.0%}, {X[9*n//10]/ul-1:+.0%}], u plusu {sum(x>ul for x in X)/n:.0%}, ispod -50% {sum(x<0.5*ul for x in X)/n:.0%}")
print('uloženo',ul,'dana',len(dani))
