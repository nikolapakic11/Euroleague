"""Upis 30.12. (r20d2): 60 tiketa iz plan_admiral_60_30dec.txt (40 osmica × 100 + 20 desetki × 50 = 5.000)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r20d2-')]
T=json.load(open('minusi/planovi/plan_admiral_60_30dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r20d2-{n:02d}',date='2026-12-30',round='20',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 20, 30.12.2026: 60 tiketa minusa = 5.000 din (40 osmica × 100 + 20 desetki × 50, plan „60“, b 0,53, najviše 3 slabije stavke po tiketu); '
      '56 igrača, igrač najviše 10 tiketa; upitni van (Bruno Fernando); Loyd i Bolmaro ne igraju. Opsezi nisu igrani.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 20, 30.12.2026:')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r20d2-')]
print('upisano',len(d),'tiketa',sum(t['stake'] for t in d),'| osmica',sum(len(t['legs'])==8 for t in d),'desetki',sum(len(t['legs'])==10 for t in d))
