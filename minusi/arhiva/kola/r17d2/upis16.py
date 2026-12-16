"""Upis 16.12. (r17d2): 30 osmica × 100 iz plan_admiral_30_16dec.txt (2.350 iz povraćaja od 15.12. + 650 svežeg -> mešovito)
i 7 tiketa opsega (op-r17d2-01..07, 2.000) iz plan_admiral_opsezi_16dec.txt."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r17d2-')]
T=json.load(open('minusi/planovi/plan_admiral_30_16dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r17d2-{n:02d}',date='2026-12-16',round='17',stake=t['stake'],fund='mesovito',freshAmt=round(650/len(T),2),legs=legs))
st['opsezi']=[t for t in st['opsezi'] if not t['id'].startswith('op-r17d2-')]
O=json.load(open('minusi/planovi/plan_admiral_opsezi_16dec.txt'))['tickets']
for n,t in enumerate(O,1):
    legs=[]
    for l in t['legs']:
        lo,hi=[int(x) for x in l['r'].split('-')]
        legs.append(dict(p=l['p'],team=l['t'],lo=lo,hi=hi,odds=l['u']))
    st['opsezi'].append(dict(id=f'op-r17d2-{n:02d}',date='2026-12-16',round='17',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 17, 16.12.2026: 30 osmica × 100 = 3.000 (2.350 iz povraćaja od 15.12. + 650 svežeg), plan iz ravnomerno.py po ponudi od 14:41 '
 '(36 stavki, svaka na 6-7 tiketa, bez skokova; Joksimović upitan -> van). Opsezi poena: 7 tiketa = 2.000 (6 trojki × 300 + četvorka × 200), '
 'sve 5-10 (obe granice se računaju), procena: bar jedan dobitak ~40%; uneti kao svež novac.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 17, 16.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('upisano',len(T),'osmica i',len(O),'opsega')
