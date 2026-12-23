"""Upis 23.12. (r19d2): 60 tiketa iz plan_admiral_60_23dec.txt = 40 osmica × 100 + 20 desetki × 50 = 5.000 din."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r19d2-')]
T=json.load(open('minusi/planovi/plan_admiral_60_23dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r19d2-{n:02d}',date='2026-12-23',round="19",stake=t['stake'],fund='dobitak',legs=legs))
note=('Kolo 19, 23.12.2026: 60 tiketa = 5.000 din (40 osmica × 100 + 20 desetki × 50). Plan sastav_v.py: prag 0,53, igrač najviše 10 tiketa, '
      'najviše 3 slabe stavke (procena ispod 0,54) po tiketu, ≤ 2 para iz utakmice na osmici, ≤ 3 na desetki; Ntilikina van (upitan). Ponuda 14:14.')
pravilo=('Pravilo od 23.12.2026 (Nikola): cilj je da dođe bar jedan čist tiket; stavke se biraju po proceni (ne po proceni × kvota). '
         'Raznovrsnost je važnija od strogog praga: može više slabijih igrača da bi jedan igrač bio na manje tiketa, ali bez tiketa punih slabih stavki.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 19, 23.12.2026:') and not x.startswith('Pravilo od 23.12.2026')]+[pravilo,note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r19d2-')]
print('upisano',len(d),'tiketa,',sum(t['stake'] for t in d),'din | beleški',len(st['notes']['text']))
