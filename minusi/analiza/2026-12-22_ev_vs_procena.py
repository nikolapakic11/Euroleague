"""Po danu: najboljih N stavki po proceni naspram po očekivanoj vrednosti (procena × kvota), cela Admiral ponuda P/A."""
import json,math,collections
lg=lambda p: math.log(p/(1-p)); sg=lambda z:1/(1+math.exp(-z))
S=[x for x in json.load(open('spoj/provera/skup.json')) if x['izvor']=='admiral' and x['s'] in 'PA' and x.get('u') and x.get('pm') is not None and x.get('mpu') is not None and x.get('tr') and x['u']>=1.65]
for x in S:
    f=x['tr']; m=(x['mpu']+1-x['pm'])/2; x['pc']=sg(0.071+0.83*lg(f)+0.412*(lg(m)-lg(f))); x['ev']=x['pc']*x['u']
D=collections.defaultdict(list)
for x in S: D[x['dan']].append(x)
def ocena(X):
    n=len(X); pr=sum(1-x['preko'] for x in X)/n; e=sum((1-x['preko'])*x['u'] for x in X)/n; ku=sum(x['u'] for x in X)/n
    return n,pr,e,ku
for N in (20,30,40):
  for naziv,kljuc,uslov in (('po proceni',lambda x:-x['pc'],lambda x:True),
                            ('po vrednosti, procena>=0.54',lambda x:-x['ev'],lambda x:x['pc']>=0.54),
                            ('po vrednosti, procena>=0.54, kvota<=2.20',lambda x:-x['ev'],lambda x:x['pc']>=0.54 and x['u']<=2.2)):
    X=[]; dani=0
    for d,L in D.items():
        L=sorted([x for x in L if uslov(x)],key=kljuc)[:N]; X+=L; dani+=1
    n,pr,e,ku=ocena(X)
    # verovatnoća čistog tiketa od 8 nasumičnih iz izbora (gruba): pr^8, isplata ~ (ku^8)
    print(f"N={N:2d} {naziv:42s} mesta {n:5d} prošlo {pr:.1%} prosečna kvota {ku:.3f} povrat po paru {e:.3f} | 8 parova: šansa {pr**8:.2%}, povrat ~{e**8:.2f}")
print('dana',len(D))
X=[x for x in S if x['s']=='P' and x['u']<1.8]
for a in (0,0.56,0.58):
    Y=[x for x in X if x['pc']>=a]; 
    if Y: print(f"poeni ispod 1.80, procena>={a}: n={len(Y)} prošlo {sum(1-y['preko'] for y in Y)/len(Y):.1%} povrat {sum((1-y['preko'])*y['u'] for y in Y)/len(Y):.3f}")
X=[x for x in S if x['u']<1.8]
for a in (0,0.56,0.58):
    Y=[x for x in X if x['pc']>=a]
    if Y: print(f"svi P/A ispod 1.80, procena>={a}: n={len(Y)} prošlo {sum(1-y['preko'] for y in Y)/len(Y):.1%} povrat {sum((1-y['preko'])*y['u'] for y in Y)/len(Y):.3f}")
