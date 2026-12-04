"""Zajednički podaci za analizu modela i tiketa (4.12.2026).
D1: sve stavke iz izbora dana (sel_sve*, inače sel*) sa procenama kakve su bile tog dana + ishod iz baza/rows.json.
D2: odigrane noge iz aplikacije (stanje.json) sa ishodima; D3: tiketi."""
import json,glob,os,re,unicodedata,collections,math
E='/home/claude/Euroleague'
def nk(x):
    x=unicodedata.normalize('NFD',str(x)); x=''.join(c for c in x if unicodedata.category(c)!='Mn').lower()
    x=re.sub(r"[.']",'',x).replace('-',' '); x=re.sub(r'[^a-z ]','',x)
    return ' '.join(w for w in x.split() if w not in{'jr','sr','ii','iii','iv'})
R=json.load(open(f'{E}/baza/rows.json'))
BYD=collections.defaultdict(dict)
for r in R: BYD[r['d'][:10]][r['k']]=r
def red(dan,p):
    rows=BYD.get(dan) or {}; k=nk(p)
    if k in rows: return rows[k]
    w=k.split()
    c=[v for kk,v in rows.items() if kk.split() and w and kk.split()[-1]==w[-1] and kk.split()[0][:3]==w[0][:3]]
    if len(c)==1: return c[0]
    c=[v for kk,v in rows.items() if kk.replace(' ','')==k.replace(' ','')]
    return c[0] if len(c)==1 else None
def dan_iz(t):
    m=re.search(r'(\d+)\.\s*(\d+)\.\s*(\d{4})',t or ''); return f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}' if m else None
def lg(p): p=min(max(p,1e-4),1-1e-4); return math.log(p/(1-p))
def D1():
    out=[]
    for d in sorted(glob.glob(f'{E}/minusi/arhiva/kola/r*/')):
        fs=os.listdir(d); izb=None
        for c in ('sel_sve_b.json','sel_sve.json'):
            if c in fs: izb=c; break
        if not izb: continue
        S=json.load(open(d+izb))
        for x in S:
            dan=dan_iz(x.get('time')); r=red(dan,x['p']) if dan else None
            if not r or r['min']<=0: continue
            z=dict(x); z['dan']=dan; z['fold']=os.path.basename(d.rstrip('/')); z['act']=r[x['s']]; z['ispod']=int(r[x['s']]<x['l']); z['min']=r['min']
            if z.get('pm') is not None: z['mix']=(z['pr']+1-z['pm'])/2
            else: z['mix']=z['pr']
            out.append(z)
    # jedan zapis po (dan, igrač, stat): poslednji folder za taj dan
    u={}
    for z in out: u[(z['dan'],z['p'],z['s'])]=z
    return list(u.values())
def D2():
    st=json.load(open(f'{E}/minusi/aplikacija/stanje.json')); res=st['results']; T=st['tickets']
    def key(t,l):
        ln=l['line']; ls=str(int(ln)) if float(ln).is_integer() else repr(float(ln))
        return '|'.join([str(t['round']),l['p'].strip().lower(),l['stat'],ls])
    for t in T:
        for l in t['legs']:
            r=res.get(key(t,l)); l['res']=None if not r or r.get('dnp') or r.get('actual') is None else int(r['actual']<l['line'])
    return T,st
