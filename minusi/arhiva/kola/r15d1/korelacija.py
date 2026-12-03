"""Da li slaganje nogu iz iste utakmice menja šansu za čist tiket? Nasumični tiketi od 8 nogu iz cele Admiral ponude
(poslednji snimak dana, kvota ≥1,61), ishodi iz baza/rows.json; različiti igrači na tiketu."""
import json,glob,os,re,unicodedata,collections,random
E='/home/claude/Euroleague'
def nk(x):
    x=unicodedata.normalize('NFD',str(x)); x=''.join(c for c in x if unicodedata.category(c)!='Mn').lower()
    x=re.sub(r"[.']",'',x).replace('-',' '); x=re.sub(r'[^a-z ]','',x)
    return ' '.join(w for w in x.split() if w not in{'jr','sr','ii','iii','iv'})
R=json.load(open(f'{E}/baza/rows.json')); byd=collections.defaultdict(dict)
for r in R: byd[r['d'][:10]][r['k']]=r
F={}
for f in sorted(glob.glob(f'{E}/baza/ponude/admiral/2026-*_[a-z].json')):
    F[os.path.basename(f)[:10]]=f
def nadji(rows,p):
    k=nk(p)
    if k in rows: return rows[k]
    w=k.split(); c=[v for kk,v in rows.items() if kk.split()[-1]==w[-1] and kk.split()[0][:3]==w[0][:3]]
    return c[0] if len(c)==1 else None
L=int(os.environ.get('NOGU','8')); rnd=random.Random(3); out=collections.defaultdict(lambda:[0,0,0]); rows_d=[]
for dan,f in F.items():
    rows=byd.get(dan) or {}
    if not rows: continue
    items=[]
    for x in json.load(open(f))['picks']:
        if x['u']<1.61: continue
        r=nadji(rows,x['p'])
        if not r or r['min']<=0: continue
        items.append((x['p'],r['g'],r[x['s']]<x['l']))
    G=collections.defaultdict(list)
    for it in items: G[it[1]].append(it)
    if len(G)<4: continue
    p=sum(i[2] for i in items)/len(items)
    def tiket(pol):
        if pol=='2 utakmice × 4':
            gs=[g for g in G if len({i[0] for i in G[g]})>=4]; 
            if len(gs)<2: return None
            g1,g2=rnd.sample(gs,2); t=[]
            for g in (g1,g2):
                c=rnd.sample(list({i[0]:i for i in G[g]}.values()),4); t+=c
            return t
        cap={'najviše 1 po utakmici':1,'najviše 2 po utakmici':2,'bez ograničenja':99}[pol]
        if cap*len(G)<L: return None
        pool=items[:]; rnd.shuffle(pool); t=[]; pl=set(); gc=collections.Counter()
        for i in pool:
            if i[0] in pl or gc[i[1]]>=cap: continue
            t.append(i); pl.add(i[0]); gc[i[1]]+=1
            if len(t)==L: return t
        return None
    res={}
    for pol in ('najviše 1 po utakmici','najviše 2 po utakmici','bez ograničenja','2 utakmice × 4'):
        n=c0=c1=0
        for _ in range(4000):
            t=tiket(pol)
            if t is None: break
            m=sum(1 for i in t if not i[2]); n+=1; c0+=m==0; c1+=m<=1
        if n: out[pol][0]+=c0/n; out[pol][1]+=c1/n; out[pol][2]+=1; res[pol]=(round(100*c0/n,2),round(100*c1/n,1))
    rows_d.append((dan,len(G),len(items),round(p,3),res))
for r in rows_d: print(r)
print(f'\nPROSEK po danu (tiket od {L} nogu): % čistih / % sa najviše 1 promašajem')
for pol,(a,b,n) in out.items(): print(f'  {pol:24} čist {100*a/n:.2f}%  ≤1 promašaj {100*b/n:.1f}%  (dana {n})')
