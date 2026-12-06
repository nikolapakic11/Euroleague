"""Sadašnji spoj (sve osobine iz spoj/tezine.py) prema jednostavnijim varijantama, pošteno kroz vreme (kola 8-15),
na Admiral granicama P/A (i posebno P, A). Ista mera kao m2: koliko dodaje tržištu i top 25% po danu."""
import json,math,collections,sys,os
import numpy as np
E='/home/claude/Euroleague'; sys.path.insert(0,E+'/spoj')
from signali import osobine,lgt
F=[x for x in json.load(open(E+'/spoj/analiza/F.json')) if x['izvor']=='admiral']
M={(r['dan'],r['k'],r['s'],r['l']):r for r in json.load(open(E+'/spoj/analiza/model_2026-12-06/m1_osobine.json'))}
FE=['pu','ms','mm','zl','pmid','mt','hot','tempo','minsd']
R=[]
for x in F:
    m=M.get((x['dan'],x['k'],x['s'],x['l']))
    if not m: continue
    x['X']=osobine(x['pm'],x['tr'],x['msig'],x['missmin'],x['zline'],x['s'],x['l'],x); x['y']=1-x['preko']; x['off']=lgt(1-x['tr'])
    for v in ('trenutno','trenutno_izost_stv','m_izost_manje_forme','m_ew_izost'):
        x['n_'+v]=lgt(m['pv'][v])-x['off']
    R.append(x)
def mat(R,fs):
    out=[]
    for x in R:
        row=[]
        for f in fs:
            v=x['X'].get(f) if f in FE else x.get(f)
            row.append(v)
        out.append(row)
    A=np.array([[np.nan if v is None else v for v in r] for r in out],float)
    return A
def fit(X,y,off,l2=2.0):
    X=np.c_[np.ones(len(X)),X]; w=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-(off+X@w))); g=X.T@(p-y)+l2*np.r_[0,w[1:]]; H=(X.T*(p*(1-p)))@X+l2*np.diag(np.r_[0,np.ones(len(w)-1)]); w-=np.linalg.solve(H,g)
    return w
def oceni(R,naslov):
    y=np.array([x['y'] for x in R],float); off=np.array([x['off'] for x in R]); ko=np.array([x['kolo'] for x in R]); te=ko>=8
    def wf(fs):
        P=np.zeros(len(R))
        X=mat(R,fs) if fs else np.zeros((len(R),0))
        for k in range(8,16):
            tr=ko<k; ts=ko==k
            if not ts.any(): continue
            mu=np.nanmean(X[tr],0) if fs else None; sd=np.nanstd(X[tr],0) if fs else None
            Z=np.nan_to_num((X-mu)/np.where(sd>0,sd,1)) if fs else X
            w=fit(Z[tr],y[tr],off[tr]); P[ts]=1/(1+np.exp(-(off[ts]+np.c_[np.ones(ts.sum()),Z[ts]]@w)))
        return P
    def ll(P): P=np.clip(P[te],1e-4,1-1e-4); return -np.mean(y[te]*np.log(P)+(1-y[te])*np.log(1-P))
    def izbor(P,po):
        d=collections.defaultdict(list)
        for i,x in enumerate(R):
            if te[i] and x['u']>=1.6: d[x['dan']].append(i)
        h=n=0; ro=0
        for I in d.values():
            I=sorted(I,key=(lambda i:P[i]) if po=='p' else (lambda i:P[i]*R[i]['u']),reverse=True)[:max(1,round(len(I)*.25))]
            for i in I: n+=1; h+=y[i]; ro+=(R[i]['u']-1) if y[i] else -1
        return h/n,ro/n,n
    b=ll(wf([]))
    print(f"\n### {naslov} (provera kola 8-15: {te.sum()} granica)")
    for ime,fs in (('samo tržište',[]),('SADA: spoj (9 osobina)',FE),('samo procene',['pu']),('samo minus-model',['ms']),
                   ('procene + minus',['pu','ms']),('procene (manje forme)',['n_m_izost_manje_forme']),
                   ('procene + izostanci (procena)',['pu','mm']),('procene + stvarni sastav',['n_trenutno_izost_stv']),
                   ('procene + stvarni sastav + mt',['n_trenutno_izost_stv','mt'])):
        P=wf(fs); h,ro,n=izbor(P,'p'); h2,ro2,_=izbor(P,'v')
        print(f"  {ime:32} dodaje {b-ll(P):+.4f} | top25% po verovatnoći {h:.1%} povrat {ro:+.1%} | po vrednosti {h2:.1%} povrat {ro2:+.1%} (n={n})")
for naslov,f in (('POENI + ASISTENCIJE',lambda x:x['s']!='S'),('POENI',lambda x:x['s']=='P'),('ASISTENCIJE',lambda x:x['s']=='A'),('SKOKOVI',lambda x:x['s']=='S')):
    oceni([x for x in R if f(x)],naslov)
