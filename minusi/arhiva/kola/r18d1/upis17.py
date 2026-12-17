"""Upis 17.12. (r18d1): 54 odigrana tiketa = 4.850 din, novac iz dobitka od 16.12.
r18d1-01..24: tiketi 1-15, 17, 19, 28, 35, 36, 43, 45, 47, 68 iz plan_admiral_70_17dec.txt (14 bez Browna, 7 stavki).
r18d1-25..54: plan_admiral_17dec_ostatak_30.txt (20 osmica × 100 + 10 desetki × 50, bez Reala, ponuda 14:15)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r18d1-')]
P=json.load(open('minusi/planovi/plan_admiral_70_17dec.txt'))['tickets']
od=list(range(1,16))+[17,19,28,35,36,43,45,47,68]
T=[P[i-1] for i in od]+json.load(open('minusi/planovi/plan_admiral_17dec_ostatak_30.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r18d1-{n:02d}',date='2026-12-17',round='18',stake=t['stake'],fund='dobitak',legs=legs))
note=('Kolo 18, 17.12.2026: 54 tiketa = 4.850 din (2.350 + 2.500) iz dobitka od 16.12. Plan po ponudi 13:27 (50×8 po 100 + 20×10 po 50, prag 0,53), '
 'ali Admiral je u 13:45 skinuo igrače Reala (Luwawu-Cabarrot uganuće, ne igra; Abalde, Jantunen, Sarr upitni). Odigrano 24 iz prvog plana '
 '(r18d1-01..24: tiketi 1-15, 17, 19, 28, 35, 36, 43, 45, 47, 68; r18d1-14 bez Browna jer mu je granica spuštena 8,5→7,5, 7 stavki), '
 'pa 30 novih bez Reala po ponudi 14:15 (r18d1-25..54: 20 osmica × 100 + 10 desetki × 50; Kabengele P, Mirotić S, Bryant P podignuti → van; Brown van). '
 'Luwawu-Cabarrot P 11,5 na r18d1-04 i r18d1-11 → poništava se.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 18, 17.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('upisano',len(T),'tiketa, ulog',sum(t['stake'] for t in T), {k:sum(len(t['legs'])==k for t in T) for k in (7,8,10)})
