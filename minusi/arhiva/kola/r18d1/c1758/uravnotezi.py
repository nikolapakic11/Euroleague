import json,collections,math,sys
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
plan,sel,vanf,izlaz=sys.argv[1:5]
S=json.load(open(sel)); van={v.strip().lower() for v in open(vanf).read().split(',') if v.strip()}
k=lambda l:(l['p'],l['s'],l['l'])
A={}
for x in S:
    if x['s']=='S' or x['u']<1.65 or x.get('filt')=='granica podignuta' or x['p'].lower() in van or not x.get('fair'): continue
    p=pc(x)
    if p>=0.53: A[k(x)]=(p,{kk:x[kk] for kk in ('c','p','t','s','l','u')})
Tst=[{'stake':t['stake'],'legs':[dict(p=l['p'],t=l['team'],s=l['stat'],l=l['line'],u=l['odds']) for l in t['legs']]} for t in json.load(open('minusi/aplikacija/stanje.json'))['tickets'] if t['id'].startswith('r18d1-')]
od=list(range(1,len(Tst)+1))
played=[Tst[i-1] for i in od]
P=json.load(open(plan)); N=P['tickets']
def grp(t): return 8 if len(t['legs'])<=8 else 10
def ok(t):
    u=[l['u'] for l in t['legs']]
    return min(u)>=1.65 and sum(v<1.70 for v in u)<=1 and len({l['p'] for l in t['legs']})==len(u) and sum(l['s']=='S' for l in t['legs'])<=1
for g in (8,10):
    old=[t for t in played if grp(t)==g]; new=[t for t in N if grp(t)==g]
    tot=len(old)+len(new)
    def cnt():
        return collections.Counter(k(l) for t in old+new for l in t['legs'])
    c=cnt(); before=max(c[k(l)] for t in new for l in t['legs'])
    for it in range(2000):
        c=cnt()
        # najčešća stavka koja je na novom tiketu
        best=None
        for ti,t in enumerate(new):
            for li,l in enumerate(t['legs']):
                if k(l) not in A: continue
                for kk,(p,leg) in A.items():
                    if c[kk]+1>=c[k(l)]: continue
                    if any(x['p']==leg['p'] for j,x in enumerate(t['legs']) if j!=li): continue
                    t2={'legs':t['legs'][:li]+[leg]+t['legs'][li+1:]}
                    if not ok(t2): continue
                    gain=(c[k(l)]-c[kk])*10 - (A[k(l)][0]-p)*100
                    if gain>0 and (best is None or gain>best[0]): best=(gain,ti,li,leg)
        if best is None: break
        _,ti,li,leg=best; new[ti]['legs'][li]=leg
    c=cnt()
    after=max(c[k(l)] for t in new for l in t['legs'])
    ms=max(c.values())
    print(f"  {g}: ukupno {tot} tiketa; najčešća stavka pre {before}, posle {after} ({after/tot:.0%}); najviše uopšte {ms} ({c.most_common(2)})")
json.dump(P,open(izlaz,'w'),ensure_ascii=False)
# očekivano
B={8:.16,10:.26}
pr=lambda t: math.prod(A[k(l)][0] if k(l) in A else 0.52 for l in t['legs'])
print('  očekivano čistih',round(sum(pr(t) for t in N),3),'bar jedan',f"{1-math.prod(1-pr(t) for t in N):.0%}",'ulog',sum(t['stake'] for t in N))
