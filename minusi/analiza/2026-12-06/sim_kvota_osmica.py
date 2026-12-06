"""Osmice (6.12.2026): da li vredi slagati osmice tako da posle jednog promašaja ostatak kvote bude >= 96 (povraćaj 5x)?
Varijante (samo osmice i kraći tiketi, stvarni broj/ulozi):
  E  bolja polovina P/A po verovatnoći, ravnomerno (nasumično)
  EB isto, ali posle rasporeda zamene parova između tiketa da najslabiji tiketi dobiju veću kvotu (iste stavke, isti broj puta)
  G  bolja polovina P/A po vrednosti (verovatnoća x kvota), ravnomerno
  GB G + izjednačavanje kvota"""
import json,math,random,collections,sys,os
E0='/home/claude/Euroleague'; os.chdir(E0)
src=open(E0+'/minusi/analiza/2026-12-06/sim_ravnomerno.py').read().split('dani=sorted(')[0]
exec(src)
dani=sorted(d for d in P if any(t['date']==d for t in T))
R=int(sys.argv[1]) if len(sys.argv)>1 else 100
rng=random.Random(9)
def izjednaci(tk,items,it=400):
    """Zamene između tiketa: povećaj najmanju 'kvotu bez najjačeg para' (ostatak posle najgoreg promašaja)."""
    def ost(t): o=[items[i][1] for i in t]; return math.prod(o)/max(o)
    for _ in range(it):
        s=sorted(range(len(tk)),key=lambda j:ost(tk[j])); a,b=s[0],s[-1]
        best=None
        ta,tb=tk[a],tk[b]; pa={items[i][0] for i in ta}; pb={items[i][0] for i in tb}
        for x in ta:
            for y in tb:
                if items[y][1]<=items[x][1]: continue
                if items[y][0] in pa and items[y][0]!=items[x][0]: continue
                if items[x][0] in pb and items[x][0]!=items[y][0]: continue
                na=[i for i in ta if i!=x]+[y]; nb=[i for i in tb if i!=y]+[x]
                m=min(ost(na),ost(nb))
                if m>min(ost(ta),ost(tb))+1e-9 and (best is None or m>best[0]): best=(m,x,y)
        if not best: break
        _,x,y=best; tk[a]=[i for i in ta if i!=x]+[y]; tk[b]=[i for i in tb if i!=y]+[x]
    return tk
agg=collections.defaultdict(lambda:[0.0,0.0,0.0,collections.Counter(),0.0])
def per(d): return '17.11.-4.12.' if d>='2026-11-17' else 'do 13.11.'
for d in dani:
    TT=[t for t in T if t['date']==d and len(t['legs'])<=8]
    if not TT: continue
    M=[z for z in P[d] if z['u']>=1.65 and z['s']!='S']
    sc=lambda z:PRO.get((d,z['k'],z['s'],z['l']),1/z['u'])
    poolE=sorted(M,key=lambda z:-sc(z))[:len(M)//2]; poolG=sorted(M,key=lambda z:-sc(z)*z['u'])[:len(M)//2]
    sizes=[len(t['legs']) for t in TT]
    def dovoljno(L,n):
        while n<len(L):
            try: rasporedi([(z['k'],z['u'],z['res']) for z in L[:n]],sizes,random.Random(1)); break
            except RuntimeError: n+=3
        return L[:n]
    poolE=dovoljno(sorted(M,key=lambda z:-sc(z)),len(M)//2); poolG=dovoljno(sorted(M,key=lambda z:-sc(z)*z['u']),len(M)//2)
    for v,pool,bal in (('E',poolE,0),('EB',poolE,1),('G',poolG,0),('GB',poolG,1)):
        items=[(z['k'],z['u'],z['res']) for z in pool]
        for _ in range(R):
            tk=rasporedi(items,sizes,rng)
            if bal: tk=izjednaci(tk,items)
            for t,TTt in zip(tk,TT):
                legs=[(items[j][1],items[j][2]) for j in t]; x=ishod(legs,TTt['stake'])
                for pp in (per(d),'UKUPNO'):
                    a=agg[(v,pp)]; a[0]+=TTt['stake']/R; a[1]+=x[0]/R; a[2]+=x[1]/R; a[4]+=math.prod(o for o,r in legs)/R/len(TT)
                    if x[2]==1 and len(legs)==8: a[3][x[1]/TTt['stake']]+=1/R
for v in ('E','EB','G','GB'):
    for pp in ('do 13.11.','17.11.-4.12.','UKUPNO'):
        a=agg[(v,pp)]
        print(f"{v:2} {pp:13} uloženo {a[0]:8,.0f} isplate {a[1]:9,.0f} povraćaji {a[2]:7,.0f} ukupno {(a[1]+a[2])/a[0]-1:+.0%}  povraćaj po pragu {dict(sorted((round(k),round(c,1)) for k,c in a[3].items()))}")
