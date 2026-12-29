"""Provera strukture (29.12.2026): na svim danima sa bazenom (sel_sve.json) i ishodima — planovi 40/50/60 (3:1),
kapa po igraču, slabe stavke; po N semena. Meri: udeo rasporeda sa bar jednim čistim, prosečan i srednji neto."""
import json,math,glob,os,re,subprocess,statistics,unicodedata,collections,sys,itertools
from multiprocessing import Pool
os.chdir('/home/claude/euroleague')
def nk(x):
    t=unicodedata.normalize('NFD',str(x or '')); t=''.join(ch for ch in t if unicodedata.category(ch)!='Mn').lower()
    t=re.sub(r"[.']",'',t); t=re.sub(r'-',' ',t); t=re.sub(r'[^a-z ]','',t); return ' '.join(w for w in t.split() if w not in {'jr','sr','ii','iii','iv'})
G=json.load(open('baza/games.json'))['data']
PO_DANU=collections.defaultdict(list)
for g in G: PO_DANU[g['date'][:10]].append(g['gameCode'])
def dan_iz(t):
    m=re.search(r'(\d+)\. (\d+)\. (\d{4})',t); return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
BOXC={}
def box(dan):
    if dan in BOXC: return BOXC[dan]
    B={}
    for c in PO_DANU.get(dan,[]):
        f=f'baza/zapisnici/{c}.json'
        if not os.path.exists(f): continue
        d=json.load(open(f))
        for s in d.get('Stats',[]):
            for p in s['PlayersStats']:
                x=p['Player'].split(','); B[nk(x[1]+' '+x[0]) if len(x)>1 else nk(x[0])]=p
    BOXC[dan]=B; return B
M={'P':'Points','A':'Assistances','S':'TotalRebounds'}
def ish(B,p,s,l):
    k=nk(p); b=B.get(k)
    if b is None:
        c=[kk for kk in B if kk.split()[-1]==k.split()[-1]]; b=B[c[0]] if len(c)==1 else None
    if b is None or b['Minutes'] in ('DNP','',None,'00:00'): return None
    return b[M[s]]<l
BON={7:.11,8:.16,9:.21,10:.26}
def oceni(f,B):
    T=json.load(open(f))['tickets']; c=0; vr=0; ul=0
    for t in T:
        ul+=t['stake']; r=[(l,ish(B,l['p'],l['s'],l['l'])) for l in t['legs']]; val=[(l,o) for l,o in r if o is not None]; m=sum(1 for _,o in val if not o)
        if m==0 and val: vr+=t['stake']*math.prod(l['u'] for l,_ in val)*(1+BON.get(len(val),0)); c+=1
        elif m==1 and len(val)>=7:
            po=math.prod(l['u'] for l,o in val if o); mu=5 if len(t['legs'])>=9 else (1 if po<50 else 2 if po<70 else 3 if po<99 else 5); vr+=min(500,mu*t['stake'])
    return c,vr-ul,ul
STRUKT={40:(30,10),50:(38,12),60:(45,15)}
def posao(a):
    dan_dir,sel,dan,N,kapa,slabih,seme=a
    o,d=STRUKT[N]; out=f'/tmp/struk/{os.path.basename(dan_dir)}_{N}_{kapa}_{slabih}_{seme}.txt'
    p=subprocess.run(['python3','-I','minusi/optimizer/sastav_v.py','--sel',sel,'--osmice',str(o),'--desetke',str(d),'--b','0.53','--kapa-igrac',str(kapa/N+1e-9),'--slab-kapa','--slabih',str(slabih),'--seme',str(seme),'--izlaz',out],capture_output=True,text=True)
    if p.returncode: return (dan,N,kapa,slabih,seme,None)
    c,neto,ul=oceni(out,box(dan)); os.remove(out); return (dan,N,kapa,slabih,seme,(c,neto,ul))
if __name__=='__main__':
    os.makedirs('/tmp/struk',exist_ok=True)
    DANI=[]
    for d in sorted(glob.glob('minusi/arhiva/kola/r1[1-9]d*/sel_sve.json')):
        S=json.load(open(d)); dan=dan_iz(S[0]['time']); B=box(dan)
        if not B: continue
        DANI.append((os.path.dirname(d),d,dan))
    print('dana:',len(DANI),[x[2] for x in DANI])
    SEM=int(sys.argv[1]) if len(sys.argv)>1 else 10
    POS=[]
    for dd,sel,dan in DANI:
        for N,kapa in ((40,7),(50,9),(60,10)): POS+=[(dd,sel,dan,N,kapa,3,s) for s in range(1,SEM+1)]
        for kapa in (8,12): POS+=[(dd,sel,dan,60,kapa,3,s) for s in range(1,SEM+1)]
        POS+=[(dd,sel,dan,40,7,2,s) for s in range(1,SEM+1)]
    with Pool(2) as pl: R=pl.map(posao,POS,chunksize=4)
    json.dump(R,open('minusi/analiza/2026-12-29/struktura_rez.json','w'))
    grp=collections.defaultdict(list)
    for dan,N,kapa,slabih,seme,r in R: grp[(N,kapa,slabih)].append((dan,r))
    for k in sorted(grp):
        X=grp[k]; ok=[r for _,r in X if r]; neu=len(X)-len(ok)
        dani=collections.defaultdict(list)
        for dan,r in X:
            if r: dani[dan].append(r)
        bar=sum(1 for r in ok if r[0]>0)/len(ok) if ok else 0
        neto_dan=[statistics.mean(x[1] for x in v) for v in dani.values()]
        print(f"N={k[0]} kapa {k[1]} slabih≤{k[2]}: rasporeda {len(ok)} (neuspelih {neu}) | bar jedan čist {bar:.0%} | prosečan neto po danu {statistics.mean(neto_dan):+,.0f} | medijana neto rasporeda {statistics.median(r[1] for r in ok):+,.0f} | uloženo po danu {statistics.mean(r[2] for r in ok):,.0f} | dana {len(dani)}")
