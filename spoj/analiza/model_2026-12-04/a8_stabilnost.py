"""A8: da li 'najboljih 40 bez skokova' drži svaki dan; filter izostanaka unutar njih."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from podaci import *
D=[z for z in D1() if z['u']>=1.61]
roi=lambda X: sum((z['u'] if z['ispod'] else 0)-1 for z in X)/len(X)
print('dan: najboljih 40 P/A (n, prošlo, kvota) | ostali P/A | skokovi svi')
A=[];B=[];S=[]
for dan in sorted({z['dan'] for z in D}):
    X=[z for z in D if z['dan']==dan]; pa=sorted([z for z in X if z['s']!='S'],key=lambda z:-z['mix'])
    t=pa[:40]; r=pa[40:]; s=[z for z in X if z['s']=='S']; A+=t; B+=r; S+=s
    f=lambda Y: f"{len(Y):3d} {sum(z['ispod'] for z in Y)/len(Y):.0%} @{sum(z['u'] for z in Y)/len(Y):.2f}" if Y else '  -'
    print(f'  {dan}: {f(t)} | {f(r)} | {f(s)}')
print(f'UKUPNO: najboljih 40 P/A {len(A)} {sum(z["ispod"] for z in A)/len(A):.1%} povrat {roi(A):+.1%} | ostali P/A {len(B)} {sum(z["ispod"] for z in B)/len(B):.1%} {roi(B):+.1%} | skokovi {len(S)} {sum(z["ispod"] for z in S)/len(S):.1%} {roi(S):+.1%}')
for f in (True,False):
    X=[z for z in A if bool(z.get('filt'))==f]; print(f'  u najboljih 40, filtrirani tim={f}: {len(X)} prošlo {sum(z["ispod"] for z in X)/len(X):.1%}')
for s in 'PA':
    X=[z for z in A if z['s']==s]; print(f'  u najboljih 40, {s}: {len(X)} prošlo {sum(z["ispod"] for z in X)/len(X):.1%} kvota {sum(z["u"] for z in X)/len(X):.2f}')
# ceo izbor dana (kao sada) po mestima ide u tikete; za poređenje: srednja procena mix i tržište u najboljih 40
print(f'  najboljih 40: srednji mix {sum(z["mix"] for z in A)/len(A):.3f}, tržište {sum(z["fair"] for z in A)/len(A):.3f}')
