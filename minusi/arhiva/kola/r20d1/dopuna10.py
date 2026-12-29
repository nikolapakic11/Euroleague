"""29.12. dopuna: 10 osmica po 100 uz odigrani plan_admiral_40_29dec_max7.txt — najveća raznovrsnost:
prednost igračima koji su najmanje (ili nimalo) u odigranom planu, i manje očekivanim (procena od 0,50), bez upitnih i podignutih granica."""
import json,math,random,collections,sys
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
VAN={'sylvain francisco','jasiel rivero','lamar stevens'}
S=[x for x in json.load(open('/tmp/r20d1/sel_b.json')) if x['s'] in 'PA' and x['u']>=1.65 and x.get('fair') and x.get('pr') is not None
   and x.get('filt')!='granica podignuta' and x['p'].lower() not in VAN]
for x in S: x['pc']=pc(x)
S=[x for x in S if x['pc']>=float(sys.argv[1] if len(sys.argv)>1 else 0.50)]
OD=json.load(open('minusi/planovi/plan_admiral_40_29dec_max7.txt'))['tickets']
staro=collections.Counter(l['p'] for t in OD for l in t['legs'])
stare_st=collections.Counter((l['p'],l['s'],l['l']) for t in OD for l in t['legs'])
def gradi(seme,N=10,K=8,kapa=2,ukupno=8):
    rnd=random.Random(seme); upot=collections.Counter(); T=[]; parovi=collections.Counter()
    for n in range(N):
        legs=[]; igr=set(); po_ut=collections.Counter(); low=0; slab=0
        while len(legs)<K:
            best=None
            for x in S:
                if x['p'] in igr or upot[x['p']]>=kapa or staro[x['p']]+upot[x['p']]>=ukupno or po_ut[x['g']]>=2: continue
                if x['u']<1.70 and low>=1: continue
                if x['pc']<0.54 and slab>=4: continue
                pr=sum(parovi[frozenset((x['p'],y['p']))] for y in legs)
                sc=(staro[x['p']]+upot[x['p']])+1.5*pr+3*stare_st[(x['p'],x['s'],x['l'])]/8-6*(x['pc']-0.5)+rnd.random()*1.2
                if best is None or sc<best[0]: best=(sc,x)
            if best is None: return None
            x=best[1]; legs.append(x); igr.add(x['p']); po_ut[x['g']]+=1; low+=x['u']<1.70; slab+=x['pc']<0.54
        for i,x in enumerate(legs):
            upot[x['p']]+=1
            for y in legs[i+1:]: parovi[frozenset((x['p'],y['p']))]+=1
        T.append(legs)
    return T
best=None
for s in range(200):
    T=gradi(s)
    if not T: continue
    keys=[frozenset((x['p'],x['s']) for x in t) for t in T]
    if len(set(keys))<len(keys): continue
    p=sum(math.prod(x['pc'] for x in t) for t in T)
    novi=len({x['p'] for t in T for x in t if staro[x['p']]==0})
    pp=collections.Counter(frozenset((a['p'],b['p'])) for t in T for i,a in enumerate(t) for b in t[i+1:])
    sc=(-max(pp.values()), novi, p)
    if best is None or sc>best[0]: best=(sc,T,s)
sc,T,s=best
out={'v':1,'round':20,'tickets':[{'stake':100,'legs':[{k:x[k] for k in ('c','p','t','s','l','u')} for x in t]} for t in T]}
json.dump(out,open('minusi/planovi/plan_admiral_10_29dec_dopuna.txt','w'),ensure_ascii=False,separators=(',',':'))
up=collections.Counter(x['p'] for t in T for x in t)
print('seme',s,'| igrača',len(up),'| novih (nema ih u odigranom planu)',sc[1],'| isti par igrača najviše',-sc[0],'puta | očekivano čistih (model)',round(sc[2],3))
for i,t in enumerate(T,1):
    print(f"D{i:02d} kvota {math.prod(x['u'] for x in t):6.1f} šansa {math.prod(x['pc'] for x in t):.2%} | "+'; '.join(f"{x['p']} {x['s']} {x['l']} ({x['u']}, {x['pc']:.2f}, ranije {staro[x['p']]})" for x in t))
uk=collections.Counter(staro); uk.update(up)
print('ukupno sa odigranim: najviše po igraču',max(uk.values()),'| igrača ukupno',len(uk))
