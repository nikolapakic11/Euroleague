"""Revizija minusa (22.12.2026): svi tiketi iz aplikacije, parovi naspram ishoda, tržišta i prolaznosti."""
import json,collections,math,glob,os,unicodedata,re
def nk(s): 
    s=unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\b([a-z])\.\s*([a-z])\.',r'\1\2',s); s=re.sub(r'[-.]',' ',s); s=re.sub(r'[^a-z ]','',s)
    return ' '.join(w for w in s.split() if w not in ('jr','sr','ii','iii','iv'))
st=json.load(open('minusi/aplikacija/stanje.json'))
R=st['results']
RK=collections.defaultdict(dict)
for k,v in R.items():
    rnd,p,s,l=k.split('|'); RK[(rnd,s,l)][nk(p)]=v
# ponude: (dan, ime, s, l) -> (u,o)
OF={}
for f in sorted(glob.glob('baza/ponude/admiral/*.json')):
    dan=os.path.basename(f)[:10]
    try: P=json.load(open(f))['picks']
    except Exception: continue
    for x in P:
        if x.get('o'): OF[(dan,nk(x['p']),x['s'],float(x['l']))]=(x['u'],x['o'])
B={7:.11,8:.16,9:.21,10:.26}
legs=[]; tik=[]; nema=collections.Counter()
for t in st['tickets']:
    out=[]
    for l in t['legs']:
        key=(str(t['round']),l['stat'],str(l['line']).rstrip('0').rstrip('.') if False else None)
        cand=None
        for lk in (str(l['line']), str(float(l['line'])), str(int(l['line'])) if float(l['line']).is_integer() else str(l['line'])):
            D=RK.get((str(t['round']),l['stat'],lk))
            if D:
                n=nk(l['p']); cand=D.get(n)
                if cand is None:
                    last=n.split()[-1]; c=[v for p,v in D.items() if p.split()[-1]==last]
                    cand=c[0] if len(c)==1 else None
                if cand is not None: break
        if cand is None: st_='?' ; nema[(t['date'],l['p'])]+=1
        elif cand.get('dnp'): st_='v'
        else: st_='p' if cand['actual']<l['line'] else 'f'
        uo=OF.get((t['date'],nk(l['p']),l['stat'],float(l['line'])))
        fair=(1/uo[0])/(1/uo[0]+1/uo[1]) if uo else None
        out.append(st_); legs.append(dict(dan=t['date'],p=l['p'],s=l['stat'],l=l['line'],u=l['odds'],st=st_,fair=fair))
    tik.append((t,out))
done=[(t,o) for t,o in tik if '?' not in o]
print('tiketa',len(tik),'sa svim ishodima',len(done),'| parova bez ishoda',sum(1 for x in legs if x['st']=='?'))
def ishod(t,o):
    val=[(l,s) for l,s in zip(t['legs'],o) if s!='v']; miss=sum(s=='f' for _,s in val)
    if miss==0 and val: return t['stake']*math.prod(l['odds'] for l,_ in val)*(1+B.get(len(val),0)),'čist'
    if miss==1 and len(val)>=7:
        po=math.prod(l['odds'] for l,s in val if s=='p'); m=5 if len(t['legs'])>=9 else (1 if po<50 else 2 if po<70 else 3 if po<96 else 5)
        return min(500,m*t['stake']),'povraćaj'
    return 0,'pao'
M=collections.defaultdict(lambda:[0,0.0,0.0,0,0])
for t,o in done:
    v,k=ishod(t,o); m=t['date'][:7]
    M[m][0]+=1; M[m][1]+=t['stake']; M[m][2]+=v; M[m][3]+=k=='čist'; M[m][4]+=k=='povraćaj'
tot=[0,0,0,0,0]
for m in sorted(M):
    n,s,v,c,p=M[m]; tot=[a+b for a,b in zip(tot,M[m])]
    print(f"{m}: tiketa {n}, uloženo {s:,.0f}, vraćeno (procena) {v:,.0f}, neto {v-s:+,.0f} ({(v-s)/s:+.0%}), čistih {c}, povraćaja {p}")
n,s,v,c,p=tot; print(f"UKUPNO: tiketa {n}, uloženo {s:,.0f}, vraćeno {v:,.0f}, neto {v-s:+,.0f} ({(v-s)/s:+.0%}), čistih {c}, povraćaja {p}")
# parovi
L=[x for x in legs if x['st'] in 'pf']
def red(naziv,X):
    if not X: return
    pr=sum(x['st']=='p' for x in X)/len(X); F=[x['fair'] for x in X if x['fair'] is not None]
    ef=sum(F)/len(F) if F else float('nan'); bp=sum(1/x['u'] for x in X)/len(X)
    print(f"  {naziv:28s} n={len(X):5d} prošlo {pr:.1%} | tržište (fer) {ef:.1%} | prag po kvoti {bp:.1%}")
print('PAROVI (jedinstveni par = svako mesto na tiketu):')
red('svi',L)
for s in 'PAS': red('stat '+s,[x for x in L if x['s']==s])
for a,b in ((1.6,1.7),(1.7,1.8),(1.8,1.9),(1.9,2.0),(2.0,3)): red(f'kvota {a}-{b}',[x for x in L if a<=x['u']<b])
for m in sorted({x['dan'][:7] for x in L}): red('mesec '+m,[x for x in L if x['dan'][:7]==m])
for d in sorted({x['dan'] for x in L})[-10:]: red('dan '+d,[x for x in L if x['dan']==d])
U={}
for x in L: U[(x['dan'],x['p'],x['s'],x['l'])]=x
red('jedinstvene stavke',list(U.values()))
print('bez ishoda (prvih 15):',[k for k,_ in nema.most_common(15)])
print('poništeno (DNP):',sum(1 for x in legs if x['st']=='v'))

# --- po proceni modela (skup.json) i po kvoti, jedinstvene stavke i sva mesta
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
SK={}
for x in json.load(open('spoj/provera/skup.json')):
    if x['izvor']!='admiral' or x.get('preko') is None or x.get('tr') is None or x.get('pm') is None or x.get('mpu') is None: continue
    SK[(x['dan'],nk(x['ime']) if x.get('ime') else x['k'],x['s'],float(x['l']))]=x
def pcal(x):
    f=x['tr']; m=(x['mpu']+1-x['pm'])/2
    return sg(0.071+0.83*lg(f)+0.412*(lg(m)-lg(f)))
ima=0
for x in L:
    s=SK.get((x['dan'],nk(x['p']),x['s'],float(x['l'])))
    x['pc']=pcal(s) if s and x['s']!='S' else None; ima+=x['pc'] is not None
print('\nPO PROCENI (P/A, sva mesta; spojeno sa skup.json:',ima,'od',len([x for x in L if x['s']!='S']),')')
for a,b in ((0,0.53),(0.53,0.545),(0.545,0.56),(0.56,0.58),(0.58,1)):
    X=[x for x in L if x.get('pc') is not None and a<=x['pc']<b]; red(f'procena {a}-{b}',X)
print('\nPO KVOTI, samo P/A:')
for a,b in ((1.6,1.7),(1.7,1.8),(1.8,1.9),(1.9,2.0),(2.0,3)): red(f'kvota {a}-{b}',[x for x in L if a<=x['u']<b and x['s']!='S'])
print('\nPO KVOTI, jedinstvene stavke P/A:')
for a,b in ((1.6,1.8),(1.8,3)): red(f'kvota {a}-{b}',[x for x in U.values() if a<=x['u']<b and x['s']!='S'])
print('\nDecembar bez 17.12:'); red('dec bez 17.12',[x for x in L if x['dan'][:7]=='2026-12' and x['dan']!='2026-12-17'])

def povrat(n,X):
    if not X: return
    pr=sum(x['st']=='p' for x in X)/len(X); bp=sum(1/x['u'] for x in X)/len(X); e=sum((x['st']=='p')*x['u'] for x in X)/len(X)
    print(f"  {n:30s} n={len(X):5d} prošlo {pr:.1%} | prag {bp:.1%} | povrat po paru {e:.3f}")
PA=[x for x in L if x['s'] in 'PA']
print('\nNAŠI PAROVI P/A, povrat po paru (1.000 = nula):')
povrat('svi P/A',PA)
for n,f in (('do 5.12 (staro slaganje)',lambda x:x['dan']<'2026-12-06'),('od 6.12 (ravnomerno)',lambda x:x['dan']>='2026-12-06'),('od 6.12 bez 17.12',lambda x:x['dan']>='2026-12-06' and x['dan']!='2026-12-17')):
    X=[x for x in PA if f(x)]; povrat(n,X)
    for s in 'PA':
        for a,b in ((1.5,1.8),(1.8,2.0),(2.0,9)): povrat(f'   {s} kvota {a}-{b}',[x for x in X if x['s']==s and a<=x['u']<b])

print('\nNAŠI PAROVI P/A po proceni, povrat:')
for n,f in (('sve',lambda x:True),('od 6.12',lambda x:x['dan']>='2026-12-06')):
    for a,b in ((0,0.53),(0.53,0.55),(0.55,0.57),(0.57,0.6),(0.6,1)): povrat(f'{n} pcal {a}-{b}',[x for x in PA if x.get('pc') is not None and a<=x['pc']<b and f(x)])
print('\nparovi bez ishoda pre 22.12:',sum(1 for x in legs if x['st']=='?' and x['dan']<'2026-12-22'), collections.Counter((x['dan'],x['p']) for x in legs if x['st']=='?' and x['dan']<'2026-12-22').most_common(8))
