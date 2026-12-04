"""A6: koliko su ishodi minusa povezani: isti tim, protivnici u istoj utakmici, različite utakmice (cela Admiral ponuda)."""
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
F={}
for f in sorted(glob.glob(f'{E}/baza/ponude/admiral/2026-*_[a-z].json')): F[os.path.basename(f)[:10]]=f
acc=collections.defaultdict(lambda:[0,0.0,0.0,0.0,0])   # n parova, suma xy, suma x, suma y
for dan,f in F.items():
    if dan not in BYD: continue
    it=[]
    for x in json.load(open(f))['picks']:
        if x['u']<1.61: continue
        r=red(dan,x['p'])
        if not r or r['min']<=0: continue
        it.append((x['p'],r['g'],r['team'],x['s'],int(r[x['s']]<x['l'])))
    # po jedan zapis po (igrač, stat)
    it=list({(a,d):(a,b,c,d,e) for a,b,c,d,e in it}.values())
    # centriranje po danu
    m=sum(e for *_,e in it)/len(it)
    for i in range(len(it)):
        for j in range(i+1,len(it)):
            a,b=it[i],it[j]
            if a[0]==b[0]: k='isti igrač, druga stat'
            elif a[2]==b[2]: k='isti tim'
            elif a[1]==b[1]: k='protivnici, ista utakmica'
            else: k='različite utakmice'
            x=a[4]-m; y=b[4]-m; z=acc[k]; z[0]+=1; z[1]+=x*y; z[2]+=x*x; z[3]+=y*y
print('povezanost ishoda (korelacija, 0 = nezavisno):')
for k,(n,xy,xx,yy,_) in acc.items(): print(f'  {k:28} parova {n:7d}  korelacija {xy/math.sqrt(xx*yy):+.3f}')
