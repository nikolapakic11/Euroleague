# kopija iz 2026-12-06 (11.12.2026): putanja relativna, izlaz u 2026-12-11
"""Cela Admiral ponuda po danu sa ishodom (6.12.2026): za svaku granicu ispod -> 1 prošla, 0 pala, None vraćena
(igrač nije igrao). Izvor ponude isti kao spoj/provera.py (ds_all 8.-23.10., pa baza/ponude/admiral, poslednji snimak dana).
Izlaz: minusi/analiza/2026-12-11/ponuda_ishodi.json"""
import sys,os,json,collections,importlib.util
E=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')); os.chdir(E)
sys.path.insert(0,E+'/spoj'); import signali
sp=importlib.util.spec_from_file_location('pp',E+'/procene/skripte/provera.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
S=signali.Signali(); B=S.B
out=collections.defaultdict(list); stat=collections.Counter()
for x in m.ponude():
    if x['izvor']!='admiral': continue
    k,tk=B.nadji_u_utakmici(x['p'],x.get('t'),x.get('tk'))
    if not k: stat['nenađen']+=1; continue
    danas=[r for r in B.byk[k] if r['dan']==x['dan']]
    if not danas:
        # da li je tim igrao tog dana?
        tim=(B.byk[k][-1]['team'] if B.byk.get(k) else None)
        igrao_tim=any(r['team']==tim and r['dan']==x['dan'] for r in B.rows) if tim else False
        if not igrao_tim: stat['tim nije igrao']+=1; continue
        res=None; act=None; stat['nije igrao']+=1
    else:
        r=danas[0]
        if r['min']<=0: res=None; act=None; stat['0 minuta']+=1
        else: act=r[x['s']]; res=1 if act<x['l'] else 0; stat['ok']+=1
    out[x['dan']].append(dict(k=k,team=danas[0]['team'] if danas else tk,s=x['s'],l=x['l'],u=x['u'],o=x['o'],res=res,act=act))
json.dump(out,open(E+'/minusi/analiza/2026-12-11/ponuda_ishodi.json','w'),ensure_ascii=False)
print(stat)
for d in sorted(out):
    L=out[d]; v=[z for z in L if z['res'] is not None]
    print(d,len(L),'ispod prošlo',f"{sum(z['res'] for z in v)/len(v):.0%}",'u<1.60:',sum(z['u']<1.6 for z in L),'1.60-1.65:',sum(1.6<=z['u']<1.65 for z in L),'vraćeno:',len(L)-len(v))
