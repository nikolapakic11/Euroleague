"""Ocena varijanti iz m1_osobine.json: pošteno kroz vreme (težine se uče samo na ranijim kolima, provera na kolu 8-15).
Za svaku varijantu: koliko dodaje tržištu (log-gubitak), i kako bi prošao izbor najboljih 25% po danu (P/A, kvota >= 1,60)."""
import json,math,collections,sys
import numpy as np
from sklearn.metrics import roc_auc_score
D=json.load(open('/home/claude/Euroleague/spoj/analiza/model_2026-12-06/m1_osobine.json'))
def lg(p): p=min(max(p,1e-4),1-1e-4); return math.log(p/(1-p))
def fit(X,y,off,l2=1.0):
    X=np.c_[np.ones(len(X)),X]; w=np.zeros(X.shape[1])
    for _ in range(50):
        z=off+X@w; p=1/(1+np.exp(-z)); g=X.T@(p-y)+l2*np.r_[0,w[1:]]; H=(X.T*(p*(1-p)))@X+l2*np.diag(np.r_[0,np.ones(len(w)-1)])
        w-=np.linalg.solve(H,g)
    return w
def pred(X,off,w): X=np.c_[np.ones(len(X)),X]; return 1/(1+np.exp(-(off+X@w)))
VAR=['prosek','medijana8','trenutno','trenutno_izost_stv','m_ew','m_l3','m_med5','m_ew_izost','m_ew_izost_stv','m_izost_forma','m_izost_manje_forme','m_izost_odbrana','m_izost_tempo','m_sve_jace','m_sve_jace_stv']
def ocena(R,naslov,TEST=range(8,16)):
    R=[r for r in R if all(v in r['pv'] for v in VAR)]
    y=np.array([r['y'] for r in R]); fu=np.array([1-r['tr'] for r in R]); off=np.array([lg(x) for x in fu]); ko=np.array([r['kolo'] for r in R])
    te=np.isin(ko,list(TEST))
    def wf(F):
        P=np.zeros(len(R))
        for k in TEST:
            tr=(ko<k); ts=(ko==k)
            if ts.sum()==0: continue
            w=fit(F[tr],y[tr],off[tr]) if F is not None else fit(np.zeros((tr.sum(),0)),y[tr],off[tr])
            P[ts]=pred(F[ts] if F is not None else np.zeros((ts.sum(),0)),off[ts],w)
        return P
    def ll(P): P=np.clip(P[te],1e-4,1-1e-4); return -np.mean(y[te]*np.log(P)+(1-y[te])*np.log(1-P))
    def izbor(P,po='p',udeo=0.25):
        # najboljih 25% po danu (među granicama sa kvotom ispod >= 1,60)
        dani=collections.defaultdict(list)
        for i,r in enumerate(R):
            if te[i] and r['u']>=1.60: dani[r['dan']].append(i)
        h=n=0; ro=0.0; kv=0.0
        for d,I in dani.items():
            sc=(lambda i:P[i]) if po=='p' else (lambda i:P[i]*R[i]['u'])
            I=sorted(I,key=sc,reverse=True)[:max(1,round(len(I)*udeo))]
            for i in I: n+=1; h+=y[i]; ro+=(R[i]['u']-1) if y[i] else -1; kv+=R[i]['u']
        return n,h/n,kv/n,ro/n
    base=wf(None); LLb=ll(base)
    print(f"\n### {naslov}: granica u proveri {te.sum()}, ispod prošlo {y[te].mean():.1%}, tržište očekivalo {fu[te].mean():.1%}")
    print(f"{'varijanta':22} {'AUC sama':>9} {'dodaje tržištu':>15} {'top25% p: prošlo':>17} {'povrat':>7} {'top25% vrednost':>16} {'povrat':>7}")
    n,h,kv,ro=izbor(fu); n2,h2,kv2,ro2=izbor(fu,'v')
    print(f"{'samo tržište':22} {roc_auc_score(y[te],fu[te]):9.3f} {0:15.4f} {h:16.1%} {ro:+7.1%} {h2:15.1%} {ro2:+7.1%}")
    # sadašnji spoj: procene i minus-model kao signali (učenje kroz vreme)
    F=np.array([[lg(1-r['pm'])-lg(1-r['tr']), r['msig'] if r['msig'] is not None else 0.3] for r in R])
    P=wf(F); n,h,kv,ro=izbor(P); n2,h2,kv2,ro2=izbor(P,'v')
    print(f"{'sada: procene+minus':22} {'':>9} {LLb-ll(P):15.4f} {h:16.1%} {ro:+7.1%} {h2:15.1%} {ro2:+7.1%}")
    rez={}
    for v in VAR:
        x=np.array([lg(r['pv'][v])-lg(1-r['tr']) for r in R])[:,None]
        P=wf(x); n,h,kv,ro=izbor(P); n2,h2,kv2,ro2=izbor(P,'v')
        a=roc_auc_score(y[te],np.array([r['pv'][v] for r in R])[te])
        rez[v]=(LLb-ll(P),h,ro,h2,ro2)
        print(f"{v:22} {a:9.3f} {LLb-ll(P):15.4f} {h:16.1%} {ro:+7.1%} {h2:15.1%} {ro2:+7.1%}")
    # najbolja nova varijanta + sadašnji signali zajedno
    for v in ('m_sve_jace','m_ew_izost','trenutno'):
        F2=np.c_[F,np.array([lg(r['pv'][v])-lg(1-r['tr']) for r in R])]
        P=wf(F2); n,h,kv,ro=izbor(P); n2,h2,kv2,ro2=izbor(P,'v')
        print(f"{'sada + '+v:22} {'':>9} {LLb-ll(P):15.4f} {h:16.1%} {ro:+7.1%} {h2:15.1%} {ro2:+7.1%}")
    print(f"(top 25% po danu: n={n})")
for naslov,f in (('POENI',lambda r:r['s']=='P'),('ASISTENCIJE',lambda r:r['s']=='A'),('SKOKOVI',lambda r:r['s']=='S'),('POENI + ASISTENCIJE',lambda r:r['s']!='S')):
    ocena([r for r in D if f(r)],naslov)
