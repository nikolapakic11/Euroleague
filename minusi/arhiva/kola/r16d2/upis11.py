"""Upis odigranih tiketa 11.12. (r16d2): 30 osmica × 100 iz plan_admiral_30_11dec.txt, svež novac 3.000.
Povraćaj 300 od 10.12. Nikola je potrošio van igre (ne ulazi u ovu uplatu)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r16d2-')]
T=json.load(open('minusi/planovi/plan_admiral_30_11dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r16d2-{n:02d}',date='2026-12-11',round='16',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 16, 11.12.2026 (ponuda 18:43, Dubai – Bešiktaš već počeo, Olimpijakos bez igrača u ponudi): 30 osmica × 100 = 3.000 '
 'svežeg novca, plan iz ravnomerno.py (prag 0,545, 31 stavka, svaka na 7-8 tiketa = 25%; sa 3 utakmice manje ponavljanje nije '
 'moguće bez slabijih stavki; skokova nema). Upitni (Hoard, Brissett, Klintman, Kalaitzakis) van. Povraćaj 300 od 10.12. Nikola potrošio van igre.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 16, 11.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('upisano',len(T),'tiketa, ulog',sum(t['stake'] for t in T))
