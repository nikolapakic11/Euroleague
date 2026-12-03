"""Bazen opsega za 3.12.2026: procena iz spoj/analiza/opseg.py + /tmp/opseg2.py (obe granice se računaju).
Filtrirani timovi (≥35 min izostanaka): opsezi ispod granice (gornja < granica) samo za igrače čiji su poeni u izboru
(3.-5. strelac), kao kod minusa."""
import json,unicodedata,collections,sys
D='minusi/arhiva/kola/r15d1'; MINEV=float(sys.argv[1]) if len(sys.argv)>1 else 0.12
def nk(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().replace('-',' ').replace('.','')
    return ' '.join(w for w in s.split() if w not in('jr','iii','iv'))
O=json.load(open('/tmp/opseg_c.json')); A=json.load(open(f'{D}/sel_sve_b.json')); S=json.load(open(f'{D}/sel_b.json'))
SIF={nk(k):v for k,v in json.load(open('baza/ponude/admiral/2026-12-03_opseg_sifre.json')).items()}
tim={nk(x['p']):x['t'] for x in A}; uP={nk(x['p']) for x in S if x['s']=='P'}
FT={'Real Madrid','Barcelona','Baskonia','Fenerbahce','Crvena Zvezda'}
pool=[];izb=[]
for o in O:
    k=nk(o['ime']); a,b=map(int,o['r'].split('-')); t=tim[k]
    if o['evI']<MINEV: continue
    if t in FT and b<o['l'] and k not in uP: izb.append(f"{o['ime']} {o['r']}"); continue
    pool.append({'c':SIF[k],'p':o['ime'],'t':t,'s':'R','r':o['r'],'l':o['r'],'u':o['k'],'pr':round(o['pI'],4),'g':o['g'],'evI':round(o['evI'],3),'fair':round(0.85/o['k'],4),'own':o['own']})
tez={}
for x in pool: tez[x['p']]=max(tez.get(x['p'],0),round(min(1.2,max(0.5,0.6+x['evI'])),3))
json.dump(pool,open(f'{D}/opseg_pool.json','w'),ensure_ascii=False); json.dump(tez,open(f'{D}/opseg_tez.json','w'),ensure_ascii=False)
print('bazen',len(pool),'opsega,',len(tez),'igrača | po utakmici',dict(collections.Counter(x['g'] for x in pool)))
print('izbačeno (filtrirani tim, ispod granice):',izb)
