"""Dodatna provera (6.12.2026): osmice iz bolje polovine P/A (ravnomerno), a desetke (i duže) iz:
X bolje polovine (isto kao osmice), Y lošije polovine (igrači van izbora), Z cele P/A ponude.
Povrat po dužini tiketa i povraćaji osmica po pragu ostatka kvote (1x/2x/3x/5x)."""
import json,math,random,collections,sys,os
E='/home/claude/Euroleague'; os.chdir(E)
src=open(E+'/minusi/analiza/2026-12-06/sim_ravnomerno.py').read().split('dani=sorted(')[0]
exec(src)
dani=sorted(d for d in P if any(t['date']==d for t in T))
R=int(sys.argv[1]) if len(sys.argv)>1 else 150
rng=random.Random(5)
agg=collections.defaultdict(lambda:[0.0,0.0,0,0])          # (var, period, grupa) -> ulog, vraćeno, čistih, tiketa
tier=collections.Counter(); tier_n=0
def per(d): return '8.10.-23.10.' if d<='2026-10-23' else '27.10.-13.11.' if d<='2026-11-13' else '17.11.-4.12.'
for d in dani:
    TT=[t for t in T if t['date']==d]
    M=[z for z in P[d] if z['u']>=1.65 and z['s']!='S']
    Ms=sorted(M,key=lambda z:-PRO.get((d,z['k'],z['s'],z['l']),1/z['u']))
    gore=Ms[:len(Ms)//2]; dole=Ms[len(Ms)//2:]
    I8=[i for i,t in enumerate(TT) if len(t['legs'])<=8]; I10=[i for i,t in enumerate(TT) if len(t['legs'])>8]
    for v,pool10 in (('X',gore),('Y',dole),('Z',Ms)):
        for _ in range(R):
            for I,pool in ((I8,gore),(I10,pool10)):
                if not I: continue
                items=[(z['k'],z['u'],z['res']) for z in pool]
                sizes=[len(TT[i]['legs']) for i in I]
                try: tk=rasporedi(items,sizes,rng)
                except RuntimeError: continue
                for t,i in zip(tk,I):
                    st=TT[i]['stake']; legs=[(items[j][1],items[j][2]) for j in t]
                    x=ishod(legs,st); g='osmice i kraće' if len(legs)<=8 else 'desetke i duže'
                    for pp in (per(d),'UKUPNO'):
                        a=agg[(v,pp,g)]; a[0]+=st/R; a[1]+=(x[0]+x[1])/R; a[2]+=(x[2]==0)/R; a[3]+=1/R
                    if v=='X' and len(legs)==8 and x[2]==1:
                        val=[(o,r) for o,r in legs if r is not None]
                        if len(val)>=7:
                            ost=math.prod(o for o,r in val if r==1); k=1 if ost<50 else 2 if ost<70 else 3 if ost<96 else 5
                            tier[k]+=1/R; tier_n+=1/R
for v,opis in (('X','desetke iz bolje polovine'),('Y','desetke iz lošije polovine (van izbora)'),('Z','desetke iz cele P/A ponude')):
    print(f"\n== {v}: {opis}")
    for pp in ('8.10.-23.10.','27.10.-13.11.','17.11.-4.12.','UKUPNO'):
        for g in ('osmice i kraće','desetke i duže'):
            a=agg[(v,pp,g)]
            if a[0]: print(f"  {pp:14} {g:15} tiketa {a[3]:5.0f} uloženo {a[0]:8,.0f} vraćeno {a[1]:9,.0f} ({a[1]/a[0]-1:+.0%}) čistih {a[2]:.1f}")
print('\nOSMICE sa jednim promašajem (bolja polovina, ravnomerno): po pragu povraćaja',{k:round(v,1) for k,v in sorted(tier.items())},'ukupno',round(tier_n,1))
ex=sum({1:100,2:200,3:300,5:500}[k]*v for k,v in tier.items()); print(f"  povraćaji osmica: {ex:,.0f} din; da su svi 5x: {500*tier_n:,.0f} din (razlika {500*tier_n-ex:,.0f})")
