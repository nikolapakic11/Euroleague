"""Pravi cfg_<ime>.json za optg7 i proverava kapacitet (zbir mogućih mesta po igraču prema potrebnim mestima).
Upotreba: python3 cfg.py <ime> <seed> [tol] [secs]"""
import json,math,sys,collections
D='minusi/arhiva/kola/r15d1'; ime=sys.argv[1]; seed=int(sys.argv[2]); tol=float(sys.argv[3]) if len(sys.argv)>3 else 0.4
secs=int(sys.argv[4]) if len(sys.argv)>4 else 420
P=json.load(open(f'{D}/sel_{ime}.json')); tez=json.load(open(f'{D}/tez_{ime}.json')); capst=json.load(open(f'{D}/cap_{ime}.json'))
G=sorted({x['g'] for x in P})
sizes=[8]*50+[10]*20+[12]*10
cfg={"sel":f"{D}/sel_{ime}.json","out":f"{D}/plan_{ime}.json","sizes":sizes,
     "gcaps":{"8":{g:2 for g in G},"10":{g:2 for g in G},"12":{g:3 for g in G}},"maxpuno":{"12":2},"tcap":2,"maxu":99,"pmax":99,
     "k":12,"seed":seed,"secs":secs,"lowu":1.65,"lowmax":1,"lowothers":1.75,"kv":1,"ravnomerno":1,"tol":tol,
     "maxpct":0.125,"maxpct_igrac":0.15,"tezine_igraca":tez,"cap_stavke":capst}
json.dump(cfg,open(f'{D}/cfg_{ime}.json','w'),ensure_ascii=False)
slots=sum(sizes); N=len(sizes); sw=sum(tez.get(p,1) for p in {x['p'] for x in P})
capi=int(0.15*N); capu=int(0.125*N)
pm={}
for p in {x['p'] for x in P}:
    t=slots*tez.get(p,1)/sw; pm[p]=min(max(1,math.ceil(t*(1+tol))),capi)
ic=collections.defaultdict(int)
for x in P: ic[x['p']]+=min(capu,capst.get(f"{x['p']}|{x['s']}",capu))
cap={p:min(pm[p],ic[p]) for p in pm}
bg=collections.defaultdict(int)
for x in {(z['p'],z['g']) for z in P}: bg[x[1]]+=cap[x[0]]
print(f'{ime}: mesta {slots}, kapacitet {sum(cap.values())} ({sum(cap.values())/slots:.2f}x), igrača {len(pm)}, po utakmici',dict(bg))
