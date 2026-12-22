"""Cela Admiral ponuda (svi minusi P/A sa ishodom) naspram onoga što smo stavljali na tikete."""
import json,collections,math,sys
sys.path.insert(0,'minusi/analiza'); 
S=[x for x in json.load(open('spoj/provera/skup.json')) if x['izvor']=='admiral' and x['s'] in 'PA' and x.get('u')]
def red(n,X,ev=True):
    if not X: return
    pr=sum(1-x['preko'] for x in X)/len(X); bp=sum(1/x['u'] for x in X)/len(X); e=sum((1-x['preko'])*x['u'] for x in X)/len(X)
    print(f"  {n:24s} n={len(X):5d} minus prošao {pr:.1%} | prag {bp:.1%} | povrat po paru {e:.3f}")
print('CELA PONUDA (Admiral, P/A, minus):'); red('sve',S)
for a,b in ((1.5,1.7),(1.7,1.8),(1.8,1.9),(1.9,2.0),(2.0,2.2),(2.2,9)): red(f'kvota {a}-{b}',[x for x in S if a<=x['u']<b])
for m in sorted({x['dan'][:7] for x in S}): red('mesec '+m,[x for x in S if x['dan'][:7]==m])
for s in 'PA':
    print(' stat',s)
    for a,b in ((1.5,1.8),(1.8,2.0),(2.0,9)): red(f'  kvota {a}-{b}',[x for x in S if x['s']==s and a<=x['u']<b])

lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
T=[x for x in S if x.get('pm') is not None and x.get('mpu') is not None and x.get('tr')]
for x in T:
    f=1-x['tr'] if False else x['tr']; m=(x['mpu']+1-x['pm'])/2
    x['pc']=sg(0.071+0.83*lg(f)+0.412*(lg(m)-lg(f))); x['ev']=x['pc']*x['u']-1
print('\nCELA PONUDA po proceni (pcal):')
for a,b in ((0,0.52),(0.52,0.54),(0.54,0.56),(0.56,0.58),(0.58,0.6),(0.6,1)): red(f'pcal {a}-{b}',[x for x in T if a<=x['pc']<b])
print('CELA PONUDA po očekivanoj vrednosti (pcal×kvota−1):')
for a,b in ((-1,-0.02),(-0.02,0.02),(0.02,0.06),(0.06,0.1),(0.1,1)): red(f'ev {a:+.2f}..{b:+.2f}',[x for x in T if a<=x['ev']<b])
print('pcal>=0.56 po kvoti:')
for a,b in ((1.5,1.8),(1.8,2.0),(2.0,9)): red(f'  kvota {a}-{b}',[x for x in T if x['pc']>=0.56 and a<=x['u']<b])
print('od 6.12, cela ponuda:'); red('sve',[x for x in T if x['dan']>='2026-12-06'])
for a,b in ((1.5,1.8),(1.8,2.0),(2.0,9)): red(f'  kvota {a}-{b}',[x for x in T if x['dan']>='2026-12-06' and a<=x['u']<b])
