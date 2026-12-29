import json,math,sys,random,collections
from statistics import NormalDist
N=NormalDist()
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
import os
SEL=os.environ.get('SEL','/tmp/r19d2/sel_sve.json')
S={(x['p'],x['s'],x['l']):x for x in json.load(open(SEL))}
B={7:.11,8:.16,9:.21,10:.26}
def oceni(f,sims=20000,rd=0.007,rg=0.008,seed=1):
    T=json.load(open(f))['tickets']
    keys=sorted({(l['p'],l['s'],l['l']) for t in T for l in t['legs']})
    ix={k:i for i,k in enumerate(keys)}; thr=[N.inv_cdf(pc(S[k])) for k in keys]; gm=[S[k]['g'] for k in keys]
    games=sorted(set(gm)); gi=[games.index(g) for g in gm]
    TT=[[ix[(l['p'],l['s'],l['l'])] for l in t['legs']] for t in T]
    isp=[t['stake']*math.prod(l['u'] for l in t['legs'])*(1+B[len(t['legs'])]) for t in T]
    ul=sum(t['stake'] for t in T)
    random.seed(seed); a=math.sqrt(rd); b=math.sqrt(rg); c=math.sqrt(1-rd-rg)
    bar=0; cist=0; vr=0
    for _ in range(sims):
        zd=random.gauss(0,1); zg=[random.gauss(0,1) for _ in games]
        ok=[a*zd+b*zg[gi[i]]+c*random.gauss(0,1)<thr[i] for i in range(len(keys))]
        w=[j for j,t in enumerate(TT) if all(ok[i] for i in t)]
        cist+=len(w); bar+=bool(w); vr+=sum(isp[j] for j in w)
    pu=collections.Counter(l['p'] for t in T for l in t['legs'])
    P=[pc(S[(l['p'],l['s'],l['l'])]) for t in T for l in t['legs']]
    return dict(tiketa=len(T),ulog=ul,igraca=len(pu),max_igrac=pu.most_common(1)[0][1],procena=sum(P)/len(P),cistih=cist/sims,bar=bar/sims,vraceno=vr/sims)
if __name__=='__main__':
    for f,n in zip(sys.argv[1::2],sys.argv[2::2]):
        r=oceni(f); print(f"{n:22s} tiketa {r['tiketa']} ulog {r['ulog']:,} | igrača {r['igraca']} max po igraču {r['max_igrac']} | prosečna procena {r['procena']:.3f} | čistih {r['cistih']:.3f} | bar jedan {r['bar']:.1%} | vraćeno od čistih {r['vraceno']:,.0f}")
