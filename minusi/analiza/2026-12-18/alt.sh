cd /home/claude/euroleague
run(){ name=$1; shift; for s in $(seq 1 20); do eval "$@" > /dev/null 2>&1; python3 -I -c "
import sys;sys.path.insert(0,'minusi/analiza/2026-12-18');import alternativa as A
c,i,p,u=A.oceni('/tmp/r18d2/alt.txt');print(c,round(i+p-u))"; done | python3 -c "
import sys,statistics
r=[tuple(map(float,l.split())) for l in sys.stdin]
c=[x[0] for x in r];n=[x[1] for x in r]
print(f'$name: čistih prosek {statistics.mean(c):.2f} (0:{sum(x==0 for x in c)}, 1:{sum(x==1 for x in c)}, 2+:{sum(x>=2 for x in c)}) | dan prosek {statistics.mean(n):+,.0f}, medijana {statistics.median(n):+,.0f}, u plusu {sum(x>0 for x in n)}/20')"; }
run "naš (sastav, kapa 2 po utakmici)" 'python3 -I /tmp/r18d2/sastav.py --sel /tmp/r18d2/sel_b.json --seme $s --izlaz /tmp/r18d2/alt.txt'
run "sastav bez kape po utakmici"     'python3 -I /tmp/r18d2/sastav.py --sel /tmp/r18d2/sel_b.json --po-utakmici 9 --seme $s --izlaz /tmp/r18d2/alt.txt'
run "sastav samo poeni (bez A)"       'python3 -I /tmp/r18d2/sastav.py --sel /tmp/r18d2/sel_bezA.json --seme $s --izlaz /tmp/r18d2/alt.txt'
run "ravnomerno A>=0.545"             'python3 -I minusi/optimizer/ravnomerno.py /tmp/r18d2/sel_b.json --kolo 18 --osmice 50 --desetke 20 --min-p 0.545 --s-po-tiketu 0 --seme $s --izlaz /tmp/r18d2/alt.txt'
run "ravnomerno A>=0.545 + 1 skok"    'python3 -I minusi/optimizer/ravnomerno.py /tmp/r18d2/sel_b.json --kolo 18 --osmice 50 --desetke 20 --min-p 0.545 --s-po-tiketu 1 --seme $s --izlaz /tmp/r18d2/alt.txt'
run "ravnomerno A>=0.58 (uži)"        'python3 -I minusi/optimizer/ravnomerno.py /tmp/r18d2/sel_b.json --kolo 18 --osmice 50 --desetke 20 --min-p 0.58 --s-po-tiketu 0 --seme $s --izlaz /tmp/r18d2/alt.txt'
