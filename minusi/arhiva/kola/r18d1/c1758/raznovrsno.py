import json,math,collections,random,sys
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
MINP=float(sys.argv[1]); N8,N10=int(sys.argv[2]),int(sys.argv[3]); izlaz=sys.argv[4]
S=json.load(open('/tmp/r17d5/sel_sve.json'))
van={'timothe luwawu-cabarrot','mikael jantunen'}
k=lambda l:(l['p'],l['s'],l['l'])
A={}
for x in S:
    if x['s']=='S' or x['u']<1.65 or x['p'].lower() in van or not x.get('fair'): continue
    p=pc(x)
    if p>=MINP: A[k(x)]=(p,{kk:x[kk] for kk in ('c','p','t','s','l','u')},x.get('filt'))
st=json.load(open('minusi/aplikacija/stanje.json'))
played=[[(l['p'],l['stat'],l['line']) for l in t['legs']] for t in st['tickets'] if t['id'].startswith('r18d1-')]
used=collections.Counter(i for t in played for i in t)
new=collections.Counter()
random.seed(1)
T=[]
for size,stake in [(8,100)]*N8+[(10,50)]*N10:
    legs=[]
    while len(legs)<size:
        ps={l['p'] for l in legs}; low=sum(l['u']<1.70 for l in legs)
        cand=[(new[i]*3+used[i]*0.5, -v[0]+random.random()*0.01, i) for i,v in A.items()
              if v[1]['p'] not in ps and not (v[1]['u']<1.70 and low>=1)]
        cand.sort(); i=cand[0][2]; legs.append(A[i][1]); new[i]+=1
    T.append({'stake':stake,'legs':legs})
json.dump({'v':1,'round':18,'tickets':T},open(izlaz,'w'),ensure_ascii=False,separators=(',',':'))
B={8:.16,10:.26}
pr=lambda t: math.prod(A[k(l)][0] for l in t['legs'])
ni=[i for i in new]
print(f"min p {MINP}: bazen {len(A)} stavki (od toga podignutih {sum(1 for v in A.values() if v[2]=='granica podignuta')}), u dodatku {len(ni)} različitih; "
      f"nove (nekorišćene danas) {sum(1 for i in ni if used[i]==0)}; najviše na {max(new.values())} od {N8+N10}; "
      f"očekivano čistih {sum(pr(t) for t in T):.3f}, bar jedan {1-math.prod(1-pr(t) for t in T):.0%}")
print('  nove stavke:',sorted((i,new[i]) for i in ni if used[i]==0))
