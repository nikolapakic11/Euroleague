"""Test 2 (6.12.2026): da li bolje radi procena zasnovana na OČEKIVANIM MINUTIMA (skorašnji minuti, izostanci i povratci
saigrača), uz jaču formu, odbranu protivnika po poziciji i tempo? Sve iz utakmica PRE dana granice.
Za svaku Admiral granicu iz spoj/provera/skup.json računa verovatnoću ISPOD po više varijanti modela procena
(isti model, menja se samo ulaz minuta i težine konteksta) i po „čistom proseku“. Izlaz: m1_osobine.json"""
import sys,os,json,math,statistics as stt,collections,copy
E='/home/claude/Euroleague'; os.chdir(E); sys.path.insert(0,E+'/spoj'); sys.path.insert(0,E+'/procene/skripte')
import signali, model as PM
S=signali.Signali(); B=S.B
PAR0=copy.deepcopy(PM.PAR)
SK=[z for z in json.load(open('spoj/provera/skup.json')) if z['izvor']=='admiral']
# redovi tima po danu (za stvarni sastav) i dani tima
TD=collections.defaultdict(list)
for r in B.rows: TD[(r['team'],r['dan'])].append(r)
def g_pre(k,dan): return [r for r in B.byk.get(k,[]) if r['dan']<dan and r['min']>0]
def prosek_min(k,dan):
    g=g_pre(k,dan)
    if g: return sum(r['min'] for r in g)/len(g)
    pr=B.prosla.get(k)
    return pr['min']/pr['n'] if pr and pr.get('n') else 10.0
_sk={}
def skala(tim,dan,mod):
    """Koliko minuta ima više/manje za prisutne: 200 / zbir uobičajenih minuta prisutnih (stisnuto 0,8-1,3)."""
    kl=(tim,dan,mod)
    if kl in _sk: return _sk[kl]
    if mod=='stvarno':
        pris={r['k'] for r in TD.get((tim,dan),[]) if r['min']>0}
    else:
        dani=sorted({d for (t,d) in TD if t==tim and d<dan})[-3:]
        pris={r['k'] for d in dani for r in TD[(tim,d)] if r['min']>0}
        pris|=set(signali.rotacija(S,tim,dan))
        pris-=set(signali.izostanci(S,tim,dan))
    tot=sum(prosek_min(k,dan) for k in pris)
    v=max(0.8,min(1.3,200/tot)) if tot>0 else 1.0
    _sk[kl]=v; return v
def minuti(k,dan,nacin):
    g=g_pre(k,dan)
    if not g: return None
    m=[r['min'] for r in g]
    if nacin=='sezona': return sum(m)/len(m)
    if nacin=='l3': return sum(m[-3:])/len(m[-3:])
    if nacin=='med5': return stt.median(m[-5:])
    if nacin=='ew':
        w=[0.8**(len(m)-1-i) for i in range(len(m))]; return sum(a*b for a,b in zip(w,m))/sum(w)
VAR={   # ime: (minuti, izostanci, izmene parametara)
 'trenutno':('model',None,{}),
 'm_ew':('ew',None,{}),
 'm_l3':('l3',None,{}),
 'm_med5':('med5',None,{}),
 'm_ew_izost':('ew','procena',{}),
 'm_ew_izost_stv':('ew','stvarno',{}),
 'm_izost_forma':('ew','procena',{'DR':0.6,'K':{'P':45,'S':100,'A':65}}),
 'm_izost_manje_forme':('ew','procena',{'DR':0.9,'K':{'P':180,'S':400,'A':260}}),
 'm_izost_odbrana':('ew','procena',{'B_OF':{'P':1.0,'S':0.5,'A':1.0}}),
 'm_izost_tempo':('ew','procena',{'B_TEMPO':{'P':1.0,'S':0.5,'A':1.0}}),
 'm_sve_jace':('ew','procena',{'DR':0.6,'K':{'P':45,'S':100,'A':65},'B_OF':{'P':1.0,'S':0.5,'A':1.0},'B_TEMPO':{'P':1.0,'S':0.5,'A':1.0}}),
 'm_sve_jace_stv':('ew','stvarno',{'DR':0.6,'K':{'P':45,'S':100,'A':65},'B_OF':{'P':1.0,'S':0.5,'A':1.0},'B_TEMPO':{'P':1.0,'S':0.5,'A':1.0}}),
 'trenutno_izost_stv':('sezona','stvarno',{}),
}
out=[]
for i,z in enumerate(SK):
    k,dan=z['k'],z['dan']
    row=next((r for r in B.byk.get(k,[]) if r['dan']==dan),None)
    if not row: continue
    tim,opp=row['team'],row['opp']
    rec=dict(dan=dan,kolo=z['kolo'],k=k,team=tim,s=z['s'],l=z['l'],u=z['u'],o=z['o'],tr=z['tr'],pm=z['pm'],msig=z.get('msig'),
             mpu=z.get('mpu'),y=1-z['preko'],act=row[z['s']],min_stv=row['min'],pv={})
    g=g_pre(k,dan)
    if len(g)<2: continue
    # čist prosek stavke (ono što Nikola s pravom kritikuje) i medijana
    v=[r[z['s']] for r in g]; av=sum(v)/len(v); md=stt.median(v[-8:])
    for ime,mu in (('prosek',av),('medijana8',md)):
        mu=max(0.3,mu); var=PAR0['A'][z['s']]*mu+PAR0['C'][z['s']]*mu*mu
        rec['pv'][ime]=1-PM.p_preko(mu,var,z['l'])
    for ime,(mn,iz,par) in VAR.items():
        PM.PAR.clear(); PM.PAR.update(copy.deepcopy(PAR0)); PM.PAR.update(copy.deepcopy(par))
        m=None
        if mn!='model':
            m=minuti(k,dan,mn)
            if m is not None and iz: m=m*(1+0.8*(skala(tim,dan,iz)-1))
        e=B.procena(k,dan,tim,opp,minuti=m)
        if not e: continue
        sx=e['s'][z['s']]; rec['pv'][ime]=1-PM.p_preko(sx['mu'],sx['var'],z['l'])
        if ime=='trenutno': rec['min_model']=e['min']
        if ime=='m_ew_izost': rec['min_izost']=round(m,1) if m else None
    out.append(rec)
    if i%500==0: print(i,len(out),file=sys.stderr)
PM.PAR.clear(); PM.PAR.update(PAR0)
json.dump(out,open('spoj/analiza/model_2026-12-06/m1_osobine.json','w'))
print('granica',len(out))
# koliko su minuti pogođeni: srednja apsolutna greška minuta
for ime,f in (('sezonski prosek (sada)','min_model'),('skorašnji + izostanci','min_izost')):
    X=[abs(r[f]-r['min_stv']) for r in out if r.get(f) is not None and r['min_stv']>0]
    print(f"greška minuta, {ime}: {sum(X)/len(X):.2f} min (n={len(X)})")

for nacin in ('sezona','ew','l3','med5'):
    X=[]; Y=[]; Z=[]
    for r in out:
        m=minuti(r['k'],r['dan'],nacin)
        if m is None or r['min_stv']<=0: continue
        X.append(abs(m-r['min_stv']))
        Y.append(abs(m*(1+0.8*(skala(r['team'],r['dan'],'procena')-1))-r['min_stv']))
        Z.append(abs(m*(1+0.8*(skala(r['team'],r['dan'],'stvarno')-1))-r['min_stv']))
    print(f"greška minuta {nacin:6}: sama {sum(X)/len(X):.2f}, + izostanci po proceni {sum(Y)/len(Y):.2f}, + stvarni sastav {sum(Z)/len(Z):.2f}")
