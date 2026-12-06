"""Test 1 (6.12.2026): da li bi nasumično i ravnomerno slaganje CELE Admiral ponude prošlo bolje od stvarnih tiketa?
Za svaki dan sa tiketima i snimkom ponude (8.10.-4.12.): isti broj tiketa, iste dužine i ulozi kao stvarno odigrano;
stavke iz ponude (ispod, kvota >= 1,65) raspoređene što ravnomernije (svaka stavka isti broj puta +-1), nasumično,
isti igrač najviše jednom po tiketu. Isplata = ulog x kvote važećih parova x (1 + bonus); vraćen par = kvota 1.
Povraćaj (minus promocija): tačno jedan promašaj i bar 7 važećih parova: 9-10 parova 5x ulog; 7-8 parova po ostatku
kvote 1x/2x/3x/5x (<50 / 50-70 / 70-96 / >=96), najviše 500; 11+ parova bez povraćaja.
Varijante: A cela ponuda; B cela ponuda bez skokova; C cela ponuda, najboljih 20% po proceni (tržište + modeli) 2x;
D naše stvarno odigrane stavke, raspoređene ravnomerno; STVARNO = odigrani tiketi po istim pravilima."""
import json,math,random,collections,sys,os
E='/home/claude/Euroleague'; os.chdir(E)
sys.path.insert(0,E+'/spoj/analiza/model_2026-12-04'); sys.path.insert(0,E+'/spoj')
from podaci import D2, nk
from signali import spoj_ispod
P=json.load(open('minusi/analiza/2026-12-06/ponuda_ishodi.json'))
SK=json.load(open('spoj/provera/skup.json'))
# procena pre utakmice (tržište + minus-model + procene, fiksne težine) za varijantu C
PRO={}
for z in SK:
    if z['izvor']!='admiral': continue
    fu=1-z['tr']; PRO[(z['dan'],z['k'],z['s'],z['l'])]=spoj_ispod(fu,z.get('mpu'),z.get('pm'))
T,st=D2()
BON={3:0,4:.03,5:.04,6:.07,7:.11,8:.16,9:.21,10:.26}
def bon(n): return BON.get(n,.26+.05*(n-10)) if n>=4 else 0
def ishod(legs,stake):
    """legs: lista (kvota, res) res 1/0/None. Vraća (isplata, povraćaj, promašaja)."""
    miss=sum(1 for o,r in legs if r==0); val=[(o,r) for o,r in legs if r is not None]; n=len(val)
    if miss==0:
        return stake*math.prod(o for o,r in val)*(1+bon(n)),0.0,0
    if miss==1 and n>=7:
        ost=math.prod(o for o,r in val if r==1)
        if n<=8: return 0.0,min(500,(1 if ost<50 else 2 if ost<70 else 3 if ost<96 else 5)*stake),1
        if n<=10: return 0.0,5*stake,1
    return 0.0,0.0,miss
def rasporedi(items,sizes,rng,izl=None):
    """items: lista (igrač, kvota, res); izl: izloženost po stavci (None = ravnomerno). Vraća tikete (lista lista)."""
    N=len(items); S=sum(sizes)
    for _ in range(60):
        if izl is None:
            b,r=divmod(S,N); e=[b]*N
            for i in rng.sample(range(N),r): e[i]+=1
        else: e=list(izl)
        pl=[i for i in range(N) for _ in range(e[i])]; rng.shuffle(pl)
        # igrači sa najviše mesta prvi (da ne zaglave), inače nasumično
        po=collections.Counter(items[i][0] for i in pl); pl.sort(key=lambda i:-po[items[i][0]])
        tk=[[] for _ in sizes]; free=list(sizes); ig=[set() for _ in sizes]; ok=True
        for i in pl:
            c=[j for j in range(len(sizes)) if free[j]>0 and items[i][0] not in ig[j]]
            if not c: ok=False; break
            m=max(free[j] for j in c); c=[j for j in c if free[j]>=m-1]
            j=rng.choice(c); tk[j].append(i); free[j]-=1; ig[j].add(items[i][0])
        if ok: return tk
    raise RuntimeError('nema rasporeda')
def izl_tilt(items,score,S,rng,udeo=0.2):
    N=len(items); top=set(sorted(range(N),key=lambda i:-score[i])[:max(1,int(N*udeo))])
    w=[2 if i in top else 1 for i in range(N)]; W=sum(w)
    e=[int(S*x/W) for x in w]; r=S-sum(e)
    for i in rng.sample(range(N),r): e[i]+=1
    return e
dani=sorted(d for d in P if any(t['date']==d for t in T))
R=int(sys.argv[1]) if len(sys.argv)>1 else 300
VARS=(sys.argv[2] if len(sys.argv)>2 else 'ABCDEFG')
rng=random.Random(7)
rez=collections.defaultdict(lambda:collections.defaultdict(list))   # rez[var][dan] = lista (ulog, vraćeno, čistih, jedan)
stv={}
for d in dani:
    TT=[t for t in T if t['date']==d]; sizes=[len(t['legs']) for t in TT]; stakes=[t['stake'] for t in TT]
    U=sum(stakes)
    # stvarno
    a=[ishod([(l['odds'],l['res']) for l in t['legs']],t['stake']) for t in TT]
    stv[d]=(U,sum(x[0]+x[1] for x in a),sum(1 for x in a if x[2]==0),sum(1 for x in a if x[2]==1),sum(x[1] for x in a))
    M=[z for z in P[d] if z['u']>=1.65]
    PA=[z for z in M if z['s']!='S']
    PAs=sorted(PA,key=lambda z:-PRO.get((d,z['k'],z['s'],z['l']),1/z['u']))
    def dovoljno(L,n0):
        # najmanje n0 stavki, i dovoljno igrača da se tiketi mogu složiti (proba rasporeda)
        n=max(n0,1)
        while n<len(L):
            it=[(z['k'],z['u'],z['res']) for z in L[:n]]
            try: rasporedi(it,sizes,random.Random(1)); break
            except RuntimeError: n+=3
        return L[:n]
    PAv=sorted(PA,key=lambda z:-PRO.get((d,z['k'],z['s'],z['l']),1/z['u'])*z['u'])
    var={'A':M,'B':PA,'C':M,'E':dovoljno(PAs,len(PAs)//2),'F':dovoljno(PAs,int(len(PAs)*0.3)),'G':dovoljno(PAv,len(PAv)//2)}
    print(d,'stavki: cela',len(M),'P/A',len(PA),'E',len(var['E']),'F',len(var['F']),'mesta',sum(sizes),file=sys.stderr)
    # D: jedinstvene stvarno odigrane stavke
    Du={}
    for t in TT:
        for l in t['legs']: Du[(nk(l['p']),l['stat'],l['line'])]=(nk(l['p']),l['odds'],l['res'])
    for v in VARS:
        if v=='D': items=list(Du.values())
        else: items=[(z['k'],z['u'],z['res']) for z in var[v]]
        score=[PRO.get((d,z['k'],z['s'],z['l']),1/z['u']) for z in var['C']] if v=='C' else None
        for _ in range(R):
            izl=izl_tilt(items,score,sum(sizes),rng) if v=='C' else None
            tk=rasporedi(items,sizes,rng,izl)
            a=[ishod([(items[i][1],items[i][2]) for i in t],s) for t,s in zip(tk,stakes)]
            rez[v][d].append((U,sum(x[0]+x[1] for x in a),sum(1 for x in a if x[2]==0),sum(1 for x in a if x[2]==1)))
json.dump({'stv':stv,'rez':{v:dict(x) for v,x in rez.items()},'dani':dani},open(f'minusi/analiza/2026-12-06/sim_rez_{VARS}.json','w'))
PER=[('8.10.-23.10.','2026-10-08','2026-10-23'),('27.10.-13.11.','2026-10-27','2026-11-13'),('17.11.-4.12.','2026-11-17','2026-12-04'),('UKUPNO','2026-10-08','2026-12-04')]
for ime,od,do in PER:
    D=[d for d in dani if od<=d<=do]
    U=sum(stv[d][0] for d in D); V=sum(stv[d][1] for d in D)
    print(f"\n== {ime}: {len(D)} dana, uloženo {U:,.0f}")
    print(f"  STVARNO: vraćeno {V:,.0f} ({V/U-1:+.0%}), čistih {sum(stv[d][2] for d in D)}, sa jednim {sum(stv[d][3] for d in D)}, povraćaji {sum(stv[d][4] for d in D):,.0f}")
    for v,opis in [x for x in (('A','cela ponuda'),('B','cela ponuda bez skokova'),('C','cela ponuda, najboljih 20% duplo'),('D','naše stavke, ravnomerno'),('E','P/A, bolja polovina po proceni'),('F','P/A, najboljih 30% po proceni'),('G','P/A, bolja polovina po vrednosti')) if x[0] in VARS]:
        tot=[sum(rez[v][d][i][1] for d in D) for i in range(R)]
        cis=[sum(rez[v][d][i][2] for d in D) for i in range(R)]; jed=[sum(rez[v][d][i][3] for d in D) for i in range(R)]
        tot.sort()
        print(f"  {v} {opis:34}: prosek {sum(tot)/R:9,.0f} ({sum(tot)/R/U-1:+.0%}), medijana {tot[R//2]:9,.0f} ({tot[R//2]/U-1:+.0%}), "
              f"10-90% [{tot[R//10]/U-1:+.0%}, {tot[9*R//10]/U-1:+.0%}], bolje od stvarnog {sum(x>V for x in tot)/R:.0%}, "
              f"čistih {sum(cis)/R:.1f}, sa jednim {sum(jed)/R:.1f}")

# dnevni rizik: udeo dana sa povraćajem manjim od 30% uloga
print("\nDANI sa manje od 30% vraćenog (stvarno vs prosek simulacija):")
print("  stvarno:",sum(1 for d in dani if stv[d][1]<0.3*stv[d][0]),"od",len(dani))
for v in VARS:
    print(f"  {v}: {sum(sum(1 for x in rez[v][d] if x[1]<0.3*x[0])/R for d in dani):.1f} od {len(dani)}")
# noge: prolaznost i kvota po periodu
print("\nNOGE (jedinstvene) po periodu: prošlo, prosečna kvota, povrat po nozi")
for ime,od,do in PER:
    D=[d for d in dani if od<=d<=do]
    for opis,f in (('cela ponuda >=1,65',lambda z:z['u']>=1.65),('P/A >=1,65',lambda z:z['u']>=1.65 and z['s']!='S')):
        X=[z for d in D for z in P[d] if f(z) and z['res'] is not None]
        print(f"  {ime:14} {opis:20} n={len(X):4d} prošlo {sum(z['res'] for z in X)/len(X):.1%} kvota {sum(z['u'] for z in X)/len(X):.2f} povrat {sum(z['u']*z['res'] for z in X)/len(X)-1:+.1%}")
    U={}
    for t in T:
        if od<=t['date']<=do and t['date'] in dani:
            for l in t['legs']:
                if l['res'] is not None: U[(t['date'],nk(l['p']),l['stat'],l['line'])]=(l['odds'],l['res'])
    X=list(U.values())
    print(f"  {ime:14} {'naše stavke':20} n={len(X):4d} prošlo {sum(r for o,r in X)/len(X):.1%} kvota {sum(o for o,r in X)/len(X):.2f} povrat {sum(o*r for o,r in X)/len(X)-1:+.1%}")
