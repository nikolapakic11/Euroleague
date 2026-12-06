"""Asistencije (6.12.2026): koje asistencije ulaze u izbor (bolja polovina / najboljih 25% po danu) ako se rangiraju po
kvotama (tržište) prema našem spoju (9 osobina, učen kroz vreme) i prema modelu procena. Po polovinama kola 8-11 i 12-15."""
import json,math,collections,sys
import numpy as np
E='/home/claude/Euroleague'; sys.path.insert(0,E+'/spoj')
from signali import osobine,lgt
F=[x for x in json.load(open(E+'/spoj/analiza/F.json')) if x['izvor']=='admiral']
FE=['pu','ms','mm','zl','pmid','mt','hot','tempo','minsd']
for x in F: x['X']=osobine(x['pm'],x['tr'],x['msig'],x['missmin'],x['zline'],x['s'],x['l'],x); x['y']=1-x['preko']; x['off']=lgt(1-x['tr'])
def fit(X,y,off,l2=2.0):
    X=np.c_[np.ones(len(X)),X]; w=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-(off+X@w))); g=X.T@(p-y)+l2*np.r_[0,w[1:]]; H=(X.T*(p*(1-p)))@X+l2*np.diag(np.r_[0,np.ones(len(w)-1)]); w-=np.linalg.solve(H,g)
    return w
# spoj se uči na SVIM stavkama (kao u proizvodnji), ocenjuju se asistencije
y=np.array([x['y'] for x in F],float); off=np.array([x['off'] for x in F]); ko=np.array([x['kolo'] for x in F])
X=np.array([[x['X'][f] if x['X'][f] is not None else np.nan for f in FE] for x in F],float)
Pspoj=np.full(len(F),np.nan)
for k in range(8,16):
    tr=ko<k; ts=ko==k
    mu=np.nanmean(X[tr],0); sd=np.nanstd(X[tr],0); Z=np.nan_to_num((X-mu)/np.where(sd>0,sd,1))
    w=fit(Z[tr],y[tr],off[tr]); Pspoj[ts]=1/(1+np.exp(-(off[ts]+np.c_[np.ones(ts.sum()),Z[ts]]@w)))
for x,p in zip(F,Pspoj): x['p_spoj']=p
A=[x for x in F if x['s']=='A' and x['kolo']>=8 and x['u']>=1.6]
def izbor(L,key,udeo):
    d=collections.defaultdict(list)
    for x in L: d[x['dan']].append(x)
    S=[]
    for v in d.values(): S+=sorted(v,key=key,reverse=True)[:max(1,round(len(v)*udeo))]
    n=len(S); h=sum(x['y'] for x in S); ro=sum((x['u']-1) if x['y'] else -1 for x in S)
    return f"{h/n:.1%} uz kvotu {sum(x['u'] for x in S)/n:.2f}, povrat {ro/n:+.1%} (n={n})"
for ime,kk in (('kola 8-11',(8,11)),('kola 12-15',(12,15)),('kola 8-15',(8,15))):
    L=[x for x in A if kk[0]<=x['kolo']<=kk[1]]
    print(f"\n{ime}: asistencija {len(L)}, ispod prošlo {sum(x['y'] for x in L)/len(L):.1%}")
    for udeo in (0.5,0.25):
        print(f"  najboljih {udeo:.0%} po danu: tržište {izbor(L,lambda x:1-x['tr'],udeo)}")
        print(f"  {'':>20}   naš spoj {izbor(L,lambda x:x['p_spoj'],udeo)}")
        print(f"  {'':>20}   procene  {izbor(L,lambda x:1-x['pm'],udeo)}")
