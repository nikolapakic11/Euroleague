"""Raznovrsan plan sa ciljanim brojem pojavljivanja po stavki (bolje stavke malo češće), kapom po igraču i
najviše --po-utakmici parova iz iste utakmice na tiketu. Najviše jedan par ispod 1,70 po tiketu, igrač jednom po tiketu.
Od 31.12.2026: --visoke "IST-BAR,MUN-BES" = utakmice sa visokim očekivanim zbirom poena (vidi visoke.py): procena stavki iz njih
se umanjuje za --visoke-umanji (0,02, iz provere minusi/analiza/2026-12-31), a na tiketu ih je najviše --visoke-kapa (osmica, 1)
i --visoke-kapa-10 (desetka, 2)."""
import json,math,collections,random,argparse
ap=argparse.ArgumentParser(); ap.add_argument('--osmice',type=int,default=50); ap.add_argument('--desetke',type=int,default=20)
ap.add_argument('--ulog8',type=float,default=100); ap.add_argument('--ulog10',type=float,default=50)
ap.add_argument('--a',type=float,default=0.56); ap.add_argument('--b',type=float,default=0.53)
ap.add_argument('--tez-a',type=float,default=2.0); ap.add_argument('--kapa-igrac',type=float,default=0.15)
ap.add_argument('--po-utakmici',type=int,default=2); ap.add_argument('--po-utakmici-10',type=int,default=3); ap.add_argument('--van',default=''); ap.add_argument('--seme',type=int,default=1)
ap.add_argument('--vrednost',action='store_true'); ap.add_argument('--ev-a',type=float,default=1.06); ap.add_argument('--max-kvota',type=float,default=2.20); ap.add_argument('--slabih',type=int,default=1); ap.add_argument('--slab-do',type=float,default=0.54); ap.add_argument('--slab-kapa',action='store_true');
ap.add_argument('--visoke',default=''); ap.add_argument('--visoke-umanji',type=float,default=0.02); ap.add_argument('--visoke-kapa',type=int,default=1); ap.add_argument('--visoke-kapa-10',type=int,default=2)
ap.add_argument('--sel',default='/tmp/r18d2/sel_sve.json'); ap.add_argument('--izlaz'); a=ap.parse_args()
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
def pc(x):
    m=(x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr']
    return sg(0.071+0.83*lg(x['fair'])+0.412*(lg(m)-lg(x['fair'])))
van={v.strip().lower() for v in a.van.split(',') if v.strip()}
visoke={v.strip().upper() for v in a.visoke.split(',') if v.strip()}
def kapa_g(g,size):
    n=a.po_utakmici if size<=8 else a.po_utakmici_10
    return (a.visoke_kapa if size<=8 else a.visoke_kapa_10) if g in visoke and VK[size] else n
k=lambda l:(l['p'],l['s'],l['l'])
I={}
for x in json.load(open(a.sel)):
    if x['s']=='S' or x['u']<1.65 or x.get('filt')=='granica podignuta' or x['p'].lower() in van or not x.get('fair') or x.get('pr') is None: continue
    p=pc(x)-(a.visoke_umanji if str(x.get('g','')).upper() in visoke else 0)
    if a.vrednost:   # (a) od 23.12. predlog: tezina po proceni x kvota, procena >= --b, kvota <= --max-kvota; (b) slabe (< --slab-do) najvise --slabih po tiketu
        if p>=a.b and x['u']<=a.max_kvota: I[k(x)]=dict(p=p,w=a.tez_a if p*x['u']>=a.ev_a else 1.0,slab=p<a.slab_do,leg={kk:x[kk] for kk in ('c','p','t','s','l','u')},g=x['g'])
    elif p>=a.b: I[k(x)]=dict(p=p,w=a.tez_a if p>=a.a else 1.0,slab=a.slab_kapa and p<a.slab_do,leg={kk:x[kk] for kk in ('c','p','t','s','l','u')},g=x['g'])
sizes=[8]*a.osmice+[10]*a.desetke; slots=sum(sizes)
# manja kapa za visoke utakmice samo kad tiket i dalje može lako da se popuni (zbir kapa po utakmicama bar veličina + 2);
# inače (malo utakmica u danu) ostaje samo umanjenje procene
GI={v['g'] for v in I.values()}; VK={}
for size in (8,10):
    n=a.po_utakmici if size<=8 else a.po_utakmici_10; kv=a.visoke_kapa if size<=8 else a.visoke_kapa_10
    VK[size]=sum(kv if g in visoke else n for g in GI)>=size+2
W=sum(v['w'] for v in I.values())
for v in I.values(): v['cilj']=slots*v['w']/W
ntik=len(sizes); kap=math.ceil(a.kapa_igrac*ntik)
best=None
for pokusaj in range(40):
    random.seed(a.seme*1000+pokusaj)
    use=collections.Counter(); pu=collections.Counter(); T=[]; ok=True
    for size in sizes:
        legs=[]
        while len(legs)<size:
            ps={l['p'] for l in legs}; low=sum(l['u']<1.70 for l in legs); gc=collections.Counter(I[k(l)]['g'] for l in legs)
            c=[(use[i]/v['cilj']+random.random()*0.15, i) for i,v in I.items() if v['leg']['p'] not in ps and pu[v['leg']['p']]<kap
               and not (v['leg']['u']<1.70 and low>=1) and not (v['slab'] and sum(I[k(l)]['slab'] for l in legs)>=a.slabih) and gc[v['g']]<kapa_g(v['g'],size) and i not in {k(l) for l in legs}]
            if not c: ok=False; break
            c.sort(); i=c[0][1]; legs.append(I[i]['leg']); use[i]+=1; pu[I[i]['leg']['p']]+=1
        if not ok: break
        T.append(legs)
    if not ok: continue
    pr=[math.prod(I[k(l)]['p'] for l in t) for t in T]
    sc=sum(pr)
    if best is None or sc>best[0]: best=(sc,T,use,pu)
if best is None: raise SystemExit('nije uspelo sastavljanje (previše uslova)')
sc,T,use,pu=best
st={8:a.ulog8,10:a.ulog10}
out={'v':1,'round':18,'tickets':[{'stake':st[len(t)],'legs':t} for t in T]}
json.dump(out,open(a.izlaz,'w'),ensure_ascii=False,separators=(',',':'))
nA=sum(1 for v in I.values() if v['w']>1); nv=sum(1 for v in I.values() if v['g'] in visoke); print(f"bazen {len(I)} (A {nA}, B {len(I)-nA}); kapa igrač {kap}"+(f"; iz visokih utakmica {nv} stavki ({', '.join(sorted(visoke))}), manja kapa osmica {'da' if VK[8] else 'ne'}, desetka {'da' if VK[10] else 'ne'}" if visoke else ''))
