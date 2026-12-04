"""Bazen 4.12. po novim pravilima: P/A, mix ≥ 0,58, kvota ≥ 1,61; bez Omoruyija (upitan, nije igrao 14. kolo);
Sestina i Jeffries (kraj klupe, nestabilni minuti) samo kao dopuna."""
import json,collections
D='minusi/arhiva/kola/r15d2'
R=json.load(open(f'{D}/rang.json'))
IZBACI={'Eugene Omoruyi'}; DOPUNA={'Nathan Sestina','DaQuan Jeffries'}
P=[z for z in R if z['s'] in 'PA' and z['mix']>=0.58 and z['u']>=1.61 and z['p'] not in IZBACI]
for z in P: z['pr']=z['mix']
tez={}
for z in P:
    w=0.4 if z['p'] in DOPUNA else 1.0 if z['mix']>=0.62 else 0.85
    tez[z['p']]=max(tez.get(z['p'],0),w)
for p in tez:
    n=sum(1 for z in P if z['p']==p)
    if n>1 and p not in DOPUNA: tez[p]=min(1.2,tez[p]+0.1*(n-1))
cap={f"{z['p']}|{z['s']}":5 for z in P if z['p'] in DOPUNA}
json.dump(P,open(f'{D}/sel_v1.json','w'),ensure_ascii=False); json.dump(tez,open(f'{D}/tez_v1.json','w'),ensure_ascii=False); json.dump(cap,open(f'{D}/cap_v1.json','w'),ensure_ascii=False)
print('stavki',len(P),'igrača',len(tez),'po utakmici',dict(collections.Counter(z['g'] for z in P)),'po timu',dict(collections.Counter(z['t'] for z in P)))
print('srednji mix %.3f, kalibrisano %.3f, kvota %.2f'%(sum(z['mix'] for z in P)/len(P),sum(z['pcal'] for z in P)/len(P),sum(z['u'] for z in P)/len(P)))
G=sorted({z['g'] for z in P})
for ime,sz,secs in (('test',[8]*29+[10]*10,25),):
    cfg={"sel":f"{D}/sel_v1.json","out":f"/tmp/plan_test_r15d2.json","sizes":sz,"gcaps":{"8":{g:3 for g in G},"10":{g:4 for g in G}},"tcap":2,
         "maxu":99,"pmax":99,"k":12,"seed":7,"secs":secs,"lowu":1.65,"lowmax":1,"lowothers":1.75,"kv":1,"ravnomerno":1,"tol":0.45,
         "maxpct":0.40,"maxpct_igrac":0.45,"tezine_igraca":tez,"cap_stavke":cap}
    json.dump(cfg,open(f'{D}/cfg_{ime}.json','w'),ensure_ascii=False)
