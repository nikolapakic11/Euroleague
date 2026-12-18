"""Kako bi na stvarnim ishodima 18.12. prošli drugi planovi sa istim budžetom (50×8 po 100 + 20×10 po 50)."""
import json,math,subprocess,collections,unicodedata,statistics,sys
def norm(s): return unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower().replace('.','').replace('-',' ')
st={}
for g in (175,176,177,178,179,180):
    d=json.load(open(f'baza/zapisnici/{g}.json'))
    for s in d['Stats']:
        for p in s['PlayersStats']:
            last,first=(p['Player'].split(',')+[''])[:2]
            st[norm(first.strip()+' '+last.strip())]=(p['Points'],p['Assistances'],p['TotalRebounds'],p['Minutes'])
def find(name):
    k=norm(name)
    if k in st: return st[k]
    ks=[kk for kk in st if kk.split()[-1]==k.split()[-1] or k.split()[-1] in kk.split()]
    ks=[kk for kk in ks if kk[0]==k[0]] or ks
    return st[ks[0]] if ks else None
def ish(l):
    v=find(l['p'])
    if v is None or not v[3] or v[3]=='DNP': return None
    x={'P':v[0],'A':v[1],'S':v[2]}[l['s']]
    return x<l['l']
B={7:.11,8:.16,9:.21,10:.26}
def oceni(f):
    T=json.load(open(f))['tickets']; cist=0; isp=0; pov=0; uloz=0
    for t in T:
        uloz+=t['stake']; r=[(l,ish(l)) for l in t['legs']]; val=[(l,o) for l,o in r if o is not None]; miss=[l for l,o in val if not o]
        if not miss:
            od=math.prod(l['u'] for l,_ in val); isp+=t['stake']*od*(1+B.get(len(val),0)); cist+=1
        elif len(miss)==1 and len(val)>=7:
            po=math.prod(l['u'] for l,o in val if o); m=5 if len(t['legs'])>=9 else (1 if po<50 else 2 if po<70 else 3 if po<96 else 5)
            pov+=min(500,m*t['stake'])
    return cist,isp,pov,uloz
if __name__=='__main__':
    for f in sys.argv[1:]:
        c,i,p,u=oceni(f); print(f"{f.split('/')[-1]:40s} čistih {c}, isplata {i:,.0f}, povraćaj {p:,.0f}, ukupno {i+p-u:+,.0f}")
