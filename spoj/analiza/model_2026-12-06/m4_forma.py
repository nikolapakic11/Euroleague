"""Forma (6.12.2026): da li manja ili veća težina skorašnjih utakmica u modelu procena daje bolje rezultate?
DR = opadanje težine učinka po utakmici unazad (manje = više forme), K = skupljanje ka polaznoj proceni (manje = više forme).
Dve mere, obe pošteno kroz vreme i po polovinama (kola 8-11 i 12-15):
 (a) verodostojnost SVIH ishoda (poeni, asistencije) igrača sa bar 2 ranije utakmice;
 (b) Admiral granice P/A: koliko model dodaje tržištu (učenje na ranijim kolima) i najboljih 25% po danu."""
import sys,os,json,math,copy,collections
import numpy as np
E='/home/claude/Euroleague'; os.chdir(E); sys.path.insert(0,E+'/spoj'); sys.path.insert(0,E+'/procene/skripte')
import signali, model as PM
S=signali.Signali(); B=S.B; PAR0=copy.deepcopy(PM.PAR)
SK=[z for z in json.load(open('spoj/provera/skup.json')) if z['izvor']=='admiral' and z['s']!='S']
VAR=[]
for dr in (0.65,0.75,0.85,0.9,0.95):
    for km in (0.5,1.0,2.0):
        VAR.append((dr,km))
def postavi(dr,km):
    PM.PAR.clear(); PM.PAR.update(copy.deepcopy(PAR0)); PM.PAR['DR']=dr; PM.PAR['K']={s:PAR0['K'][s]*km for s in 'PSA'}
# (a) verodostojnost svih ishoda
RW=[r for r in B.rows if r['r']>=8 and r['min']>0]
lik=collections.defaultdict(lambda:collections.defaultdict(float)); cnt=collections.Counter()
for dr,km in VAR:
    postavi(dr,km)
    for r in RW:
        e=B.procena(r['k'],r['dan'],r['team'],r['opp'])
        if not e or e['n']<2: continue
        h='8-11' if r['r']<=11 else '12-15'
        for s in 'PA':
            sx=e['s'][s]; lik[(dr,km)][(h,s)]+=PM.log_ver(sx['mu'],sx['var'],r[s])
        if (dr,km)==VAR[0]: cnt[h]+=1
# (b) granice
def lg(p): p=min(max(p,1e-4),1-1e-4); return math.log(p/(1-p))
lin=collections.defaultdict(dict)
for dr,km in VAR:
    postavi(dr,km)
    for i,z in enumerate(SK):
        row=next((r for r in B.byk.get(z['k'],[]) if r['dan']==z['dan']),None)
        if not row: continue
        e=B.procena(z['k'],z['dan'],row['team'],row['opp'])
        if not e or e['n']<2: continue
        sx=e['s'][z['s']]; lin[(dr,km)][i]=1-PM.p_preko(sx['mu'],sx['var'],z['l'])
postavi(*VAR[0]); PM.PAR.clear(); PM.PAR.update(PAR0)
idx=sorted(set.intersection(*[set(v) for v in lin.values()]))
y=np.array([1-SK[i]['preko'] for i in idx]); off=np.array([lg(1-SK[i]['tr']) for i in idx]); ko=np.array([SK[i]['kolo'] for i in idx])
def fit(X,yy,oo,l2=1.0):
    X=np.c_[np.ones(len(X)),X]; w=np.zeros(X.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-(oo+X@w))); g=X.T@(p-yy)+l2*np.r_[0,w[1:]]; H=(X.T*(p*(1-p)))@X+l2*np.diag(np.r_[0,np.ones(len(w)-1)]); w-=np.linalg.solve(H,g)
    return w
def wf(x):
    P=np.zeros(len(idx))
    for k in range(8,16):
        tr=ko<k; ts=ko==k
        if ts.any():
            w=fit(x[tr],y[tr],off[tr]); P[ts]=1/(1+np.exp(-(off[ts]+np.c_[np.ones(ts.sum()),x[ts]]@w)))
    return P
def ll(P,m): P=np.clip(P[m],1e-4,1-1e-4); return -np.mean(y[m]*np.log(P)+(1-y[m])*np.log(1-P))
def top(P,m):
    d=collections.defaultdict(list)
    for j,i in enumerate(idx):
        if m[j] and SK[i]['u']>=1.6: d[SK[i]['dan']].append(j)
    h=n=0; ro=0
    for J in d.values():
        J=sorted(J,key=lambda j:P[j],reverse=True)[:max(1,round(len(J)*.25))]
        for j in J: n+=1; h+=y[j]; ro+=(SK[idx[j]]['u']-1) if y[j] else -1
    return h/n,ro/n
base=wf(np.zeros((len(idx),0)))
print("DR   K×  | verodostojnost ishoda (veće = bolje), kola 8-11 / 12-15 | granice: dodaje tržištu 8-11 / 12-15 | top25% 8-11 / 12-15")
for v in VAR:
    x=np.array([lg(lin[v][i])-off[j] for j,i in enumerate(idx)])[:,None]; P=wf(x)
    m1=(ko>=8)&(ko<=11); m2=ko>=12
    a1=sum(lik[v][('8-11',s)] for s in 'PA')/cnt['8-11']; a2=sum(lik[v][('12-15',s)] for s in 'PA')/cnt['12-15']
    t1=top(P,m1); t2=top(P,m2)
    star=' <- sada' if v==(0.75,1.0) else ''
    print(f"{v[0]:.2f} {v[1]:.1f} | {a1:.4f} / {a2:.4f} | {ll(base,m1)-ll(P,m1):+.4f} / {ll(base,m2)-ll(P,m2):+.4f} | {t1[0]:.1%} ({t1[1]:+.1%}) / {t2[0]:.1%} ({t2[1]:+.1%}){star}")
print('igrač-utakmica:',dict(cnt),'granica:',len(idx))
