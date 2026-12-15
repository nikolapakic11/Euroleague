"""Upis odigranih tiketa 15.12. (r17d1): 40 osmica × 100 + 10 desetki × 50 iz plan_admiral_50_15dec.txt, svež novac 4.500."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r17d1-')]
T=json.load(open('minusi/planovi/plan_admiral_50_15dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r17d1-{n:02d}',date='2026-12-15',round='17',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 17, 15.12.2026 (ponuda 17:18, 7 utakmica): 40 osmica × 100 + 10 desetki × 50 = 4.500 svežeg novca (Nikolina odluka: sve utakmice, raznovrsnost). '
 'Plan iz ravnomerno.py: prag 0,545, 73 stavke A (svaka na 4-6 od 50 tiketa, ~12%), u desetkama po jedna B (0,53-0,545), bez skokova '
 '(dobri skokovi na 1,65 sudaraju se sa pravilom o niskoj kvoti). Admiral spustio Ulanovasa na P 3,5: na 6 tiketa zamenjen drugom stavkom.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 17, 15.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('upisano',len(T),'tiketa, ulog',sum(t['stake'] for t in T))
