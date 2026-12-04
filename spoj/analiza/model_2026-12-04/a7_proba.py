"""A7: proba predloga na danima 12.11.-3.12. (procene kakve su bile tog dana, stvarni ishodi).
Tiketi od 8 nogu po 100, nasumično složeni (isti igrač najviše jednom, najviše 2 iz utakmice), prosek preko 300 slaganja.
Pažnja: pravila su birana gledajući iste dane, pa je ovo gornja granica, ne obećanje."""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
D=[z for z in D1() if z['u']>=1.61]
rnd=random.Random(5)
def ref(ost): k=1 if ost<50 else 2 if ost<70 else 3 if ost<96 else 5; return min(500,k*100)
def slozi(items,N,cap):
    for _ in range(50):
        use=collections.Counter(); tk=[]
        ok=True
        for _t in range(N):
            t=[];pl=set();gc=collections.Counter()
            cand=sorted(items,key=lambda z:(use[id(z)],rnd.random()))
            for z in cand:
                if use[id(z)]>=cap or z['p'] in pl or gc[z['g']]>=2: continue
                t.append(z); pl.add(z['p']); gc[z['g']]+=1
                if len(t)==8: break
            if len(t)<8: ok=False; break
            for z in t: use[id(z)]+=1
            tk.append(t)
        if ok: return tk
    return None
def proba(ime,izbor,N,cap):
    tot=collections.Counter(); dani=0
    for dan in sorted({z['dan'] for z in D}):
        items=izbor([z for z in D if z['dan']==dan])
        if len(items)<12: continue
        s=collections.Counter(); R=60
        for _ in range(R):
            tk=slozi(items,N,cap)
            if tk is None: continue
            s['n']+=1
            for t in tk:
                m=[z for z in t if not z['ispod']]
                if not m: s['cist']+=1; s['isp']+=100*math.prod(z['u'] for z in t)*1.16
                elif len(m)==1: s['jedan']+=1; s['ref']+=ref(math.prod(z['u'] for z in t if z['ispod']))
                s['noge']+=sum(z['ispod'] for z in t); s['mesta']+=8
        if not s['n']: print('   ',dan,'nije moglo da se složi'); continue
        dani+=1
        for k in ('cist','jedan','isp','ref','noge','mesta'): tot[k]+=s[k]/s['n']
        tot['ulog']+=N*100; tot['tik']+=N
    print(f"  {ime:46} dana {dani}  tiketa {tot['tik']:4.0f}  noge {tot['noge']/tot['mesta']:.1%}  čistih {tot['cist']:.1f}  jedan {tot['jedan']:.1f}  uloženo {tot['ulog']:7,.0f}  vraćeno {tot['isp']+tot['ref']:9,.0f}  povrat {(tot['isp']+tot['ref'])/tot['ulog']-1:+.0%}")
print('PROBA 12.11.-3.12. (osmice po 100):')
top=lambda f,K: (lambda X: sorted([z for z in X if f(z)],key=lambda z:-z['mix'])[:K])
proba('svi iz izbora, mix ≥ 0,50 (kao sada)', lambda X:[z for z in X if z['mix']>=.50 and not (z.get('filt') and z['mix']<.58)], 60, 8)
proba('bez skokova, mix ≥ 0,50', lambda X:[z for z in X if z['mix']>=.50 and z['s']!='S'], 60, 8)
proba('najboljih 40 (P, A, S), 30 osmica', top(lambda z:True,40), 30, 8)
proba('najboljih 40 bez skokova, 30 osmica', top(lambda z:z['s']!='S',40), 30, 8)
proba('najboljih 30 bez skokova, 20 osmica', top(lambda z:z['s']!='S',30), 20, 8)
proba('najboljih 25 bez skokova, 20 osmica', top(lambda z:z['s']!='S',25), 20, 8)
proba('najboljih 50 bez skokova, 40 osmica', top(lambda z:z['s']!='S',50), 40, 8)
proba('najboljih 50 sa skokovima, 40 osmica', top(lambda z:True,50), 40, 8)
