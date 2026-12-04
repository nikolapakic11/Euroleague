"""Bazen 4.12. po novim pravilima (provera 4.12.2026): samo P/A, mix ≥ 0,58, kvota ≥ 1,61.
- izbačen Omoruyi (upitan, nije igrao 14. kolo)
- dopuna (najviše 5 tiketa po stavci): Sestina i Jeffries (kraj klupe, nestabilni minuti) i P/A sa mix 0,57-0,58 (mali dan, 3 utakmice)
Upotreba: python3 bazen.py <rang.json> <ime>"""
import json,collections,sys
D='minusi/arhiva/kola/r15d2'
R=json.load(open(f'{D}/'+(sys.argv[1] if len(sys.argv)>1 else 'rang.json'))); IME=sys.argv[2] if len(sys.argv)>2 else 'v1'
IZBACI={'Eugene Omoruyi'}; KRAJ_KLUPE={'Nathan Sestina','DaQuan Jeffries'}
P=[z for z in R if z['s'] in 'PA' and z['mix']>=0.57 and z['u']>=1.61 and z['p'] not in IZBACI]
dop=lambda z: z['p'] in KRAJ_KLUPE or z['mix']<0.58
for z in P: z['pr']=z['mix']
tez={}
for p in {z['p'] for z in P}:
    glavne=[z for z in P if z['p']==p and not dop(z)]
    if not glavne: tez[p]=0.4; continue
    w=max(1.0 if z['mix']>=0.62 else 0.85 for z in glavne)
    tez[p]=round(min(1.2,w+0.1*(len(glavne)-1)),3)
cap={f"{z['p']}|{z['s']}":5 for z in P if dop(z)}
json.dump(P,open(f'{D}/sel_{IME}.json','w'),ensure_ascii=False); json.dump(tez,open(f'{D}/tez_{IME}.json','w'),ensure_ascii=False); json.dump(cap,open(f'{D}/cap_{IME}.json','w'),ensure_ascii=False)
print('stavki',len(P),'igrača',len(tez),'| dopuna (≤5):',sorted(cap),'\npo utakmici',dict(collections.Counter(z['g'] for z in P)),'po timu',dict(collections.Counter(z['t'] for z in P)))
print('srednji mix %.3f, kalibrisano %.3f, kvota %.2f'%(sum(z['mix'] for z in P)/len(P),sum(z['pcal'] for z in P)/len(P),sum(z['u'] for z in P)/len(P)))
