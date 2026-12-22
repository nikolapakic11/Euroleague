"""Upis 22.12. (r19d1): 40 tiketa iz plan_admiral_40_22dec.txt (posle poređenja sa Mozzartom) = 30 osmica × 100 + 10 desetki × 50 = 3.500 din."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r19d1-')]
T=json.load(open('minusi/planovi/plan_admiral_40_22dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r19d1-{n:02d}',date='2026-12-22',round="19",stake=t['stake'],fund='dobitak',legs=legs))
note=('Kolo 19, 22.12.2026: 40 tiketa = 3.500 din (30 osmica × 100 + 10 desetki × 50). Plan sastav.py posle poređenja sa Mozzartom: izbačeni Moore P, Wainright P, Jeffries P, Satoransky A, Brizuela A, Pajola P (Mozzart ≥ 2,5 p.p. lošije za ispod) i Punter A (1,60); prag 0,52, 69 stavki / 58 igrača, igrač najviše 7 tiketa, ≤ 2 para iz utakmice na osmici. Ponuda 13:24.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 19, 22.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r19d1-')]
print('upisano',len(d),'tiketa,',sum(t['stake'] for t in d),'din')
