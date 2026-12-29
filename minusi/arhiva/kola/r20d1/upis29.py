"""Upis 29.12. (r20d1): 40 tiketa iz plan_admiral_40_29dec_max7.txt (20 osmica × 100 + 20 desetki × 50 = 3.000),
10 osmica dopune (plan_admiral_10_29dec_dopuna.txt, r20d1-41..50, 1.000) i 6 tiketa opsega (op-r20d1-01..06, 1.013,70)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r20d1-')]
T=json.load(open('minusi/planovi/plan_admiral_40_29dec_max7.txt'))['tickets']+json.load(open('minusi/planovi/plan_admiral_10_29dec_dopuna.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r20d1-{n:02d}',date='2026-12-29',round='20',stake=t['stake'],fund='novi',legs=legs))
st['opsezi']=[t for t in st['opsezi'] if not t['id'].startswith('op-r20d1-')]
O=json.load(open('minusi/planovi/plan_admiral_opsezi_29dec.txt'))['tickets']
for n,t in enumerate(O,1):
    legs=[dict(p=l['p'],team=l['t'],lo=int(l['r'].split('-')[0]),hi=int(l['r'].split('-')[1]),odds=l['u']) for l in t['legs']]
    st['opsezi'].append(dict(id=f'op-r20d1-{n:02d}',date='2026-12-29',round='20',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 20, 29.12.2026: 50 tiketa minusa = 4.000 din (20 osmica × 100 + 20 desetki × 50 iz plana „max 7“ + 10 osmica dopune × 100 '
      'sa 8 novih igrača); ukupno igrač najviše 8 tiketa; upitni van (Francisco, Rivero, Stevens). Valančiūnas P upisan sa 12,5 (Admiral u 14:15 podigao na 13,5) — proveriti. '
      'Opsezi poena: 6 trojki = 1.013,70 (200, 400, 100, 100, 100, 113,70), skoro sve 5-10 ispod glavne granice.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 20, 29.12.2026:')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r20d1-')]; o=[t for t in st['opsezi'] if t['id'].startswith('op-r20d1-')]
print('upisano',len(d),'tiketa minusa',sum(t['stake'] for t in d),'| opsega',len(o),round(sum(t['stake'] for t in o),2))
