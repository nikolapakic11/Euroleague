"""Upis odigranih tiketa 10.12. (r16d1): 55 tiketa iz plan_admiral_55_10dec.txt (45 osmica × 100, 10 desetki × 50),
svež novac 5.000. Freebet tiket (8 minusa) NIJE odigran (freebet istekao)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r16d1-')]
T=json.load(open('minusi/planovi/plan_admiral_55_10dec.txt'))['tickets']
for n,t in enumerate(T,1):
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    st['tickets'].append(dict(id=f'r16d1-{n:02d}',date='2026-12-10',round='16',stake=t['stake'],fund='novi',legs=legs))
note=('Kolo 16, 10.12.2026 (6 utakmica; Admiral skinuo igrače Hapoela zbog Micića): 45 osmica × 100 i 10 desetki × 50 = 5.000 '
 'svežeg novca, plan iz ravnomerno.py: stavka na najviše ~15% tiketa (Nikola), svaki tiket po jedan skok (samo po tržištu, '
 'fer ispod >= 0,53), desetke i po jedna slabija stavka (procena 0,53-0,545), kvote izjednačene. Odigrano po planu (ponuda 16:50).')
pravilo=('Stalno pravilo od 10.12.2026 (Nikola): ne ponavlja se STAVKA, a isti igrač sme sa više stavki (poeni, asistencije, skokovi) '
 'na različitim tiketima, na istom tiketu najviše jednom; skokovi da, ali manje: najviše jedan po tiketu i samo oni kojima i '
 'kladionica daje bar 53% za ispod; ponavljanje jedne stavke oko 15% tiketa (smanjuje se samo većim bazenom, ne brojem tiketa).')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 16, 10.12.2026') and not x.startswith('Stalno pravilo od 10.12.2026')]+[pravilo,note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('upisano',len(T),'tiketa, ulog',sum(t['stake'] for t in T))
