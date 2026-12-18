"""Upis 18.12. (r18d2): 70 tiketa iz plan_admiral_70_18dec.txt = 50 osmica × 100 + 20 desetki × 50 = 6.000 din, uplaćeno do 12:33."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r18d2-')]
T=json.load(open('minusi/planovi/plan_admiral_70_18dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r18d2-{n:02d}',date='2026-12-18',round='18',stake=t['stake'],fund='dobitak',legs=legs))
note=('Kolo 18, 18.12.2026: 70 tiketa = 6.000 din (50 osmica × 100 + 20 desetki × 50), Nikolin budžet. Plan sastav.py: 85 stavki (procena ≥ 0,53; '
 '≥ 0,56 dvostruka težina), igrač najviše na 11 tiketa (15%), najviše 2 para iz iste utakmice po tiketu (pouka od 17.12), bez skokova. '
 'Ponuda 11:41, provera 12:19 (Dozier P i Lessort P samo kvota). Uplaćeno do 12:33.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 18, 18.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r18d2-')]
print('upisano',len(d),'tiketa,',sum(t['stake'] for t in d),'din')
