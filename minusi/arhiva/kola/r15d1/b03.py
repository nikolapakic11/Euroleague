"""Težine za 3.12.2026 (r15d1): po uzoru na r14d2/b25.py, uz granicu po stavci (slabe i dopuna iz filtriranih timova ≤ 4).
Upotreba: python3 b03.py <ime> [cap] [-v]"""
import json,collections,sys
D='minusi/arhiva/kola/r15d1'
S=json.load(open(f'{D}/sel_b.json')); A=json.load(open(f'{D}/sel_sve_b.json'))
ins={(x['p'],x['s']) for x in S}
FT={'Real Madrid','Barcelona','Baskonia','Fenerbahce','Crvena Zvezda'}
ime=sys.argv[1] if len(sys.argv)>1 else 'v1'; cap=float(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='-v' else 1.2
SLABA=0.30; DOPUNA=0.25; CAP_SLABA=4; CAP_DOPUNA=3
for x in A: x['mix']=round((x['pr']+1-x['pm'])/2 if x.get('pm') is not None else x['pr'],4)
def iw(x):
    m=x['mix']
    if (x['p'],x['s']) not in ins:
        return .45 if (x['t'] in FT and m>=.58) else 0
    return 1.0 if m>=.62 else .85 if m>=.58 else .7 if m>=.54 else SLABA if m>=.50 else 0
# ručne izmene (3.12.): Butler – samo 2 utakmice ove sezone (15 poena za 18 min), a bez Chrisa Jonesa dobija više minuta
RUCNO={'Jared Butler':(0.5,4)}
pool=[];tez=collections.defaultdict(list);rows=[];capst={}
for x in A:
    if x['u']<1.61: continue
    w=iw(x)
    if w<=0: continue
    z=dict(x); z['pr']=x['mix']; pool.append(z); rows.append((x['mix'],x['p'],x['s'],x['l'],x['u'],x['g'],w))
    if w!=.45 or (x['p'],x['s']) in ins: tez[x['p']].append(w)     # dopuna iz filtriranih ne podiže težinu igrača
    if w==.45 and (x['p'],x['s']) not in ins: capst[f"{x['p']}|{x['s']}"]=CAP_DOPUNA
    elif w==SLABA: capst[f"{x['p']}|{x['s']}"]=CAP_SLABA
    if x['p'] in RUCNO: capst[f"{x['p']}|{x['s']}"]=min(capst.get(f"{x['p']}|{x['s']}",99),RUCNO[x['p']][1])
FTP={x['p'] for x in pool}-{p for p,s in ins}
tez={p:(DOPUNA if p in FTP else RUCNO[p][0] if p in RUCNO else round(min(max(tez[p])+0.1*(len(tez[p])-1),cap),3)) for p in {x['p'] for x in pool}}
json.dump(pool,open(f'{D}/sel_{ime}.json','w'),ensure_ascii=False); json.dump(tez,open(f'{D}/tez_{ime}.json','w'),ensure_ascii=False)
json.dump(capst,open(f'{D}/cap_{ime}.json','w'),ensure_ascii=False)
print(ime,'stavki',len(pool),'igrača',len(tez),'po utakmici',dict(collections.Counter(x['g'] for x in pool)), 'igrača po utakmici',dict(collections.Counter(x['g'] for x in {(z['p'],z['g']):z for z in pool}.values())))
print('zbir težina',round(sum(tez.values()),1), 'raspon',min(tez.values()),max(tez.values()),'| stavki sa granicom',len(capst))
if '-v' in sys.argv:
    for r in sorted(rows,reverse=True): print('  %.3f %-24s %s u%-5s @%-5s %s w%.2f'%r)
