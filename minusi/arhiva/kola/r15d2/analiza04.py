"""Večernja analiza 4.12. (r15d2): stavke iz izbora, cela ponuda, tiketi pre utakmica."""
import json,math,collections,unicodedata,re
def nk(x):
    x=unicodedata.normalize('NFD',str(x)); x=''.join(c for c in x if unicodedata.category(c)!='Mn').lower()
    x=re.sub(r"[.']",'',x).replace('-',' '); x=re.sub(r'[^a-z ]','',x)
    return ' '.join(w for w in x.split() if w not in {'jr','sr','ii','iii','iv'})
R=json.load(open('baza/rows.json')); B={}
for r in R:
    if r['g'] in (146,147,150): B[nk(r['k'])]=r
def akt(p):
    k=nk(p)
    if k in B: return B[k]
    w=k.split()
    for kk,v in B.items():
        if kk.split()[-1]==w[-1] and kk[:3]==k[:3]: return v
    return None
S=json.load(open('minusi/arhiva/kola/r15d2/sel_v2.json'))
T=json.load(open('minusi/planovi/plan_admiral_42_04dec.txt'))['tickets']
izl=collections.Counter((l['p'],l['s'],l['l']) for t in T[:39] for l in t['legs'])
print('STAVKE IZ IZBORA (pcal = kalibrisana verovatnoća, fair = tržište bez marže)')
ok=n=0; sp=sf=0; rows=[]
for x in S:
    b=akt(x['p'])
    if not b or b['min']==0: res='vraćeno'; v=None
    else: v=b[x['s']]; res='prošla' if v<x['l'] else 'pala'
    k=(x['p'],x['s'],x['l']); rows.append((izl[k],x,res,v))
    if res!='vraćeno': n+=1; ok+=res=='prošla'; sp+=x['pcal']; sf+=x['fair']
for e,x,res,v in sorted(rows,key=lambda r:-r[0]):
    print(f"  {x['p']:22} {x['s']} u{x['l']:<5} @{x['u']:<5} mix {x['mix']:.2f} pcal {x['pcal']:.2f} fair {x['fair']:.2f}  -> {v if v is not None else '-':>3} {res:8} na {e} tiketa")
print(f"  prošlo {ok}/{n} = {ok/n:.0%}; očekivano po pcal {sp:.1f}, po tržištu {sf:.1f}")
# izloženost: koliko tiketa je oborila svaka stavka
w=sum(e for e,x,res,v in rows if res=='pala'); tot=sum(e for e,x,res,v in rows)
print(f"  ponderisano izloženošću: palo {w} od {tot} mesta na tiketima ({w/tot:.0%})")
# cela ponuda
P=json.load(open('baza/ponude/admiral/2026-12-04_b.json'))['picks']
st=collections.defaultdict(lambda:[0,0,0.0])
for x in P:
    b=akt(x['p'])
    if not b or b['min']==0 or not x.get('o'): continue
    v=b[x['s']]
    if v==x['l']: continue
    fu=(1/x['u'])/((1/x['u'])+(1/x['o']))
    s=st[x['s']]; s[0]+=1; s[1]+=v<x['l']; s[2]+=fu
for k,(n,o,f) in sorted(st.items()):
    print(f"CELA PONUDA {k}: {n} granica, ispod {o} = {o/n:.0%}, tržište očekivalo {f/n:.0%}")
# po utakmici, izbor
pg=collections.defaultdict(lambda:[0,0])
for e,x,res,v in rows:
    if res!='vraćeno': pg[x['g']][0]+=1; pg[x['g']][1]+=res=='prošla'
print('IZBOR PO UTAKMICI:',{g:f"{o}/{n}" for g,(n,o) in pg.items()})
# tiketi pre utakmica: očekivani broj dobitnih uz pcal (nezavisno)
PC={(x['p'],x['s'],x['l']):x['pcal'] for x in S}; PC[('Juancho Hernangomez','P',3.5)]=0.571
PC[('Keenan Evans','A',2.5)]=0.523   # ispravljeno posle greške sa pozicijom
e=0; ep=0
for t in T:
    p=math.prod(PC.get((l['p'],l['s'],l['l']),0.55) for l in t['legs']); e+=p
print(f"očekivano dobitnih tiketa pre utakmica (pcal, nezavisno): {e:.2f} od {len(T)}")
