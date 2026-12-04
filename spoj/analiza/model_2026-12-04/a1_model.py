"""A1: koliko model (mix, pr) zaista pogađa na stavkama iz izbora dana, 12.11.-3.12. (procene kakve su bile tog dana)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
D=[z for z in D1() if z['u']>=1.60]
def roi(S): return sum((z['u'] if z['ispod'] else 0)-1 for z in S)/len(S) if S else 0
def tab(S,key,granice,ime):
    print(f'\n{ime}: n, prošlo, srednja procena, srednje tržište, kvota, povraćaj')
    for a,b in zip(granice[:-1],granice[1:]):
        X=[z for z in S if a<=key(z)<b]
        if X: print(f'  {a:.2f}-{b:.2f}: {len(X):4d}  {sum(z["ispod"] for z in X)/len(X):5.1%}  {sum(key(z) for z in X)/len(X):.3f}  {sum(z["fair"] for z in X)/len(X):.3f}  {sum(z["u"] for z in X)/len(X):.2f}  {roi(X):+.1%}')
n=len(D); print('stavki',n,'dana',len({z["dan"] for z in D}),'| prošlo ispod %.1f%%, tržište kaže %.1f%%, spoj pr %.1f%%, mix %.1f%%, kvota %.2f, povraćaj %+.1f%%'%(
 100*sum(z['ispod'] for z in D)/n,100*sum(z['fair'] for z in D)/n,100*sum(z['pr'] for z in D)/n,100*sum(z['mix'] for z in D)/n,sum(z['u'] for z in D)/n,100*roi(D)))
G=[0,.46,.50,.54,.58,.62,.66,1]
tab(D,lambda z:z['mix'],G,'PO MIX (ono po čemu biramo)')
tab(D,lambda z:z['fair'],G,'PO TRŽIŠTU (Admiral bez marže)')
tab(D,lambda z:z['pr'],G,'PO SPOJU pr')
def auc(S,key):
    P=[key(z) for z in S if z['ispod']]; N=[key(z) for z in S if not z['ispod']]
    import bisect; N.sort(); s=0
    for p in P: s+=bisect.bisect_left(N,p)+0.5*(bisect.bisect_right(N,p)-bisect.bisect_left(N,p))
    return s/(len(P)*len(N))
def ll(S,key): return -sum(math.log(key(z)) if z['ispod'] else math.log(1-key(z)) for z in S)/len(S)
print('\nRANGIRANJE (AUC, 0,5 = slučajno) i log-gubitak (manje bolje):')
base=sum(z['ispod'] for z in D)/n
for ime,k in (('tržište',lambda z:z['fair']),('spoj pr',lambda z:z['pr']),('mix',lambda z:z['mix']),('procene 1-pm',lambda z:1-z['pm'] if z.get('pm') is not None else z['fair'])):
    print(f'  {ime:14} AUC {auc(D,k):.3f}  logloss {ll(D,k):.4f}')
print(f'  {"stalno %.3f"%base:14} logloss {ll(D,lambda z:base):.4f}')
# logistička regresija: ishod ~ a + b*lg(fair) + c*(lg(mix)-lg(fair))
import random
def fit(X,y,it=3000,lr=0.5):
    w=[0.0]*len(X[0])
    for _ in range(it):
        g=[0.0]*len(w)
        for xi,yi in zip(X,y):
            p=1/(1+math.exp(-sum(a*b for a,b in zip(w,xi))))
            for j in range(len(w)): g[j]+=(yi-p)*xi[j]
        w=[a+lr*gj/len(y) for a,gj in zip(w,g)]
    return w
X=[[1,lg(z['fair']),lg(z['mix'])-lg(z['fair'])] for z in D]; y=[z['ispod'] for z in D]
w=fit(X,y); print('\nREGRESIJA ishod ~ a + b·tržište + c·(mix − tržište): a=%.3f b=%.3f c=%.3f'%tuple(w))
# bootstrap po danima za c
dani=sorted({z['dan'] for z in D}); rnd=random.Random(1); cs=[]
for _ in range(60):
    pick=[rnd.choice(dani) for _ in dani]; XX=[];yy=[]
    for dd in pick:
        for z in D:
            if z['dan']==dd: XX.append([1,lg(z['fair']),lg(z['mix'])-lg(z['fair'])]); yy.append(z['ispod'])
    cs.append(fit(XX,yy,800,0.8)[2])
cs.sort(); print('  c po danima (bootstrap 60): medijana %.2f, 90%% interval %.2f do %.2f'%(cs[30],cs[3],cs[56]))
print('\nPO STATISTICI: n, prošlo, tržište, mix, kvota, povraćaj')
for s in 'PSA':
    X=[z for z in D if z['s']==s]; print(f'  {s}: {len(X)} {sum(z["ispod"] for z in X)/len(X):.1%} {sum(z["fair"] for z in X)/len(X):.3f} {sum(z["mix"] for z in X)/len(X):.3f} {sum(z["u"] for z in X)/len(X):.2f} {roi(X):+.1%}')
print('\nPO KVOTI ISPOD:')
for a,b in ((1.6,1.75),(1.75,1.9),(1.9,2.05),(2.05,9)):
    X=[z for z in D if a<=z['u']<b]; print(f'  {a}-{b}: {len(X)} prošlo {sum(z["ispod"] for z in X)/len(X):.1%} tržište {sum(z["fair"] for z in X)/len(X):.3f} povraćaj {roi(X):+.1%}')
print('\nFILTER IZOSTANAKA:')
for f in (True,False):
    X=[z for z in D if bool(z.get('filt'))==f]; print(f'  filtrirano={f}: {len(X)} prošlo {sum(z["ispod"] for z in X)/len(X):.1%} tržište {sum(z["fair"] for z in X)/len(X):.3f} povraćaj {roi(X):+.1%}')
print('\nPO DANU: n, prošlo, tržište, top 30% po mix prošlo, ostalo prošlo')
for dd in dani:
    X=sorted([z for z in D if z['dan']==dd],key=lambda z:-z['mix']); k=max(1,int(.3*len(X)))
    print(f'  {dd}: {len(X):3d} {sum(z["ispod"] for z in X)/len(X):.1%} {sum(z["fair"] for z in X)/len(X):.3f}  top {sum(z["ispod"] for z in X[:k])/k:.1%}  ostalo {sum(z["ispod"] for z in X[k:])/max(1,len(X)-k):.1%}')
top=[];rest=[]
for dd in dani:
    X=sorted([z for z in D if z['dan']==dd],key=lambda z:-z['mix']); k=max(1,int(.3*len(X))); top+=X[:k]; rest+=X[k:]
print('  UKUPNO top 30%%: %d prošlo %.1f%% kvota %.2f povraćaj %+.1f%% | ostalo %d prošlo %.1f%% povraćaj %+.1f%%'%(len(top),100*sum(z['ispod'] for z in top)/len(top),sum(z['u'] for z in top)/len(top),100*roi(top),len(rest),100*sum(z['ispod'] for z in rest)/len(rest),100*roi(rest)))
