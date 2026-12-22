"""Veče 22.12.2026: cela Admiral ponuda, naš bazen i plan na stvarnim ishodima."""
import json,math,collections,unicodedata,re
def nk(x):
    t=unicodedata.normalize('NFD',str(x or '')); t=''.join(ch for ch in t if unicodedata.category(ch)!='Mn').lower()
    t=re.sub(r"[.']",'',t); t=re.sub(r'-',' ',t); t=re.sub(r'[^a-z ]','',t); return ' '.join(w for w in t.split() if w not in {'jr','sr','ii','iii','iv'})
BOX={}; GT={}
for g in range(181,186):
    d=json.load(open(f'baza/zapisnici/{g}.json')); GT[g]=sum(t['totr']['Points'] for t in d['Stats'])
    for s in d['Stats']:
        for p in s['PlayersStats']:
            x=p['Player'].split(','); BOX[nk(x[1]+' '+x[0])]=dict(g=g,P=p['Points'],S=p['TotalRebounds'],A=p['Assistances'],min=p['Minutes'])
def find(n):
    k=nk(n)
    if k in BOX: return BOX[k]
    c=[kk for kk in BOX if kk.split()[-1]==k.split()[-1]]
    return BOX[c[0]] if len(c)==1 else None
def ish(p,s,l):
    b=find(p)
    if not b or b['min'] in ('DNP','',None,'00:00'): return None,None
    return b[s]<l,b['g']
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
def red(n,X):
    X=[x for x in X if x['ok'] is not None]
    if not X: return
    pr=sum(x['ok'] for x in X)/len(X); bp=sum(1/x['u'] for x in X)/len(X)
    print(f"  {n:34s} n={len(X):3d} prošlo {pr:.0%} | prag {bp:.0%}")
print('poena po utakmici:',GT)
O=json.load(open('baza/ponude/admiral/2026-12-22_b.json'))['picks']
W=[]
for o in O:
    if o.get('s') in ('P','A','S') and o.get('u') and o.get('o'):
        ok,g=ish(o['p'],o['s'],float(o['l'])); W.append(dict(p=o['p'],s=o['s'],l=float(o['l']),u=o['u'],ok=ok,g=g))
print('CELA PONUDA (minusi):'); red('sve P/A',[x for x in W if x['s'] in 'PA'])
for s in 'PAS': red('stat '+s,[x for x in W if x['s']==s])
for g in range(181,186): red(f'utakmica {g} ({GT[g]} poena) P/A',[x for x in W if x['g']==g and x['s'] in 'PA'])
SEL=json.load(open('/tmp/r19d1/sel_b_mz.json'))
B=[]
for x in SEL:
    if x['s'] in 'PA' and x.get('fair') and x.get('pr') is not None:
        ok,g=ish(x['p'],x['s'],x['l']); B.append(dict(p=x['p'],s=x['s'],l=x['l'],u=x['u'],ok=ok,g=g,pc=pc(x)))
print('BAZEN (izbor posle Mozzarta):'); red('sve',B)
for a,b in ((0,0.52),(0.52,0.54),(0.54,0.56),(0.56,0.58),(0.58,1)): red(f'procena {a}-{b}',[x for x in B if a<=x['pc']<b])
for a,b in ((1.5,1.8),(1.8,2.0),(2.0,9)): red(f'kvota {a}-{b}',[x for x in B if a<=x['u']<b])
T=json.load(open('minusi/planovi/plan_admiral_40_22dec.txt'))['tickets']
PL=[]; PI={(x['p'],x['s'],x['l']):x for x in B}
for t in T:
    for l in t['legs']:
        ok,g=ish(l['p'],l['s'],l['l']); PL.append(dict(p=l['p'],s=l['s'],l=l['l'],u=l['u'],ok=ok,g=g,pc=PI.get((l['p'],l['s'],l['l']),{}).get('pc')))
print('PLAN (sva mesta):'); red('sve',PL)
for a,b in ((0,0.54),(0.54,0.56),(0.56,1)): red(f'procena {a}-{b}',[x for x in PL if x['pc'] is not None and a<=x['pc']<b])
for g in range(181,186): red(f'utakmica {g}',[x for x in PL if x['g']==g])
U={(x['p'],x['s'],x['l']):x for x in PL}
pad=collections.Counter((x['p'],x['s'],x['l']) for x in PL if x['ok'] is False)
print('najskuplji promašaji (mesta):',[(k[0],k[1],k[2],n) for k,n in pad.most_common(10)])
