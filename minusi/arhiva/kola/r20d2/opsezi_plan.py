"""29.12. opsezi za 1.000 din: trojke (i varijanta sa četvorkom) iz opsega sa procenjenom vrednošću ≥ 1,10, svaki tiket iz 3 različite utakmice."""
import json,itertools,random,math,collections,sys
V=json.load(open('/tmp/r20d2/opsezi_ver.json'))
G={'IST-BAR':['Cameron Payne','Dario Šarić','Matthew Strazel','Bruno Fernando','PJ Dozier','Kevin Punter','Justin Robinson','Joel Parra','Umoja Gibson','Tyrese Martin'],
   'MUN-BES':['Duane Washington Jr.','Andreas Obst','Austin Wiley','Justinian Jessup','Johannes Thiemann','Scottie Wilbekin','David DeJulius','Jaylen Nowell','DaQuan Jeffries','Ante Žižić'],
   'ASV-OLY':['Patty Mills','Jae Crowder','TyTy Washington Jr.','Hugo Besson','Joel Bolomboy','Sasha Vezenkov','Evan Fournier','Tyson Ward','Nikola Milutinov','Codi Miller McIntyre','Tyrique Jones'],
   'VIR-MIL':['Wendell Moore Jr.','Aliou Diarra','Marcus Carr','Trent Frazier','Rasheed Bello','Moses Wright','Devon Hall','RJ Cole','Darius Thompson','Giampaolo Ricci'],
   'PRS-RED':['Nadir Hifi','Allan Dokossi','Sebastian Herrera','Frank Ntilikina','Mouhamed Faye','Chris Jones','Tyson Carter','Chima Moneke','Semi Ojeleye','Christian Koloko','David Kramer']}
ut={p:g for g,L in G.items() for p in L}
K=[v for v in V if v['ev']>=1.10 and v['p']!='Bruno Fernando']
for k in K: k['g']=ut[k['p']]
print('kandidata',len(K)); 
for k in sorted(K,key=lambda z:-z['ev']): print(f"  {k['p']:20s} {k['op']:6s} {k['kv']:.2f} šansa {k['ver']:.0%} EV {k['ev']:.2f} ({k['g']})")
def sim(T,n=100000,seme=1):
    rnd=random.Random(seme); keys=sorted({(x['p'],x['op']) for t,_ in T for x in t}); P={(x['p'],x['op']):x['ver'] for t,_ in T for x in t}
    bar=0; vr=0
    for _ in range(n):
        ok={k:rnd.random()<P[k] for k in keys}; w=[ (st*math.prod(x['kv'] for x in t)) for t,st in T if all(ok[(x['p'],x['op'])] for x in t)]
        bar+=bool(w); vr+=sum(w)
    return bar/n, vr/n
def gradi(n3,n4,st3,st4,seme):
    rnd=random.Random(seme); upot=collections.Counter(); T=[]
    for duz,br,st in ((4,n4,st4),(3,n3,st3)):
        for _ in range(br):
            best=None
            for c in itertools.combinations(K,duz):
                if len({x['g'] for x in c})<duz or len({x['p'] for x in c})<duz: continue
                if any(upot[(x['p'],x['op'])]>=2 for x in c): continue
                if any(set((x['p'],x['op']) for x in c)==set((y['p'],y['op']) for y in t) for t,_ in T): continue
                p=math.prod(x['ver'] for x in c); ev=math.prod(x['ev'] for x in c)
                sc=p*(ev**0.5)/(1+0.6*sum(upot[(x['p'],x['op'])] for x in c))+rnd.random()*1e-4
                if best is None or sc>best[0]: best=(sc,c)
            for x in best[1]: upot[(x['p'],x['op'])]+=1
            T.append((best[1],st))
    return T
for naziv,args in (('5 trojki × 200',(5,0,200,0)),('4 trojke × 200 + 1 četvorka × 200',(4,1,200,200)),('6 trojki: 4×200 + 2×100',None)):
    if args is None:
        T=gradi(6,0,200,0,1); T=[(t,200 if i<4 else 100) for i,(t,_) in enumerate(T)]
    else: T=gradi(*args,1)
    bar,vr=sim(T); ul=sum(st for _,st in T)
    print(f"\n{naziv}: ulog {ul} | bar jedan dobitan {bar:.0%} | prosečno nazad (model) {vr:,.0f}")
    for t,st in T: print(f"  {st:3d} din | kvota {math.prod(x['kv'] for x in t):6.1f} | šansa {math.prod(x['ver'] for x in t):.1%} | "+'; '.join(f"{x['p']} {x['op']} ({x['kv']})" for x in t))
