"""Upis 17.12. dodatak (r18d1-55..74): plan_admiral_17dec_dodatak_20.txt, 13 osmica × 100 + 7 desetki × 50 = 1.650, uplaćeno 18:05–18:09.
Po snimku tiketa (PDF): Bryant P 16,5 @ 1,88 umesto 15,5 (tiketi dodatka 2, 10, 17), Valančiūnas P 13,5 @ 1,88 umesto 12,5 (5, 12, 19).
Ostale kvote po planu (na snimku male razlike u pojedinim kvotama, granice iste)."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
ids=[f'r18d1-{n:02d}' for n in range(55,75)]
st['tickets']=[t for t in st['tickets'] if t['id'] not in ids]
T=json.load(open('minusi/planovi/plan_admiral_17dec_dodatak_20.txt'))['tickets']
izm={'Elijah Bryant':(16.5,1.88),'Jonas Valanciunas':(13.5,1.88)}
for n,t in enumerate(T):
    legs=[]
    for l in t['legs']:
        line,odds=l['l'],l['u']
        if l['p'] in izm and l['s']=='P': line,odds=izm[l['p']]
        legs.append(dict(p=l['p'],team=l['t'],stat=l['s'],line=line,odds=odds))
    st['tickets'].append(dict(id=ids[n],date='2026-12-17',round='18',stake=t['stake'],fund='dobitak',legs=legs))
note=('Kolo 18, 17.12.2026, dodatak: r18d1-55..74 = 1.650 (13 osmica × 100 + 7 desetki × 50) po ponudi 17:58 kad se Real vratio sa podignutim granicama. '
 'Na Nikolin zahtev što raznovrsnije: 61 stavka (procena ≥ 0,52, uključene i podignute granice), svaka na 3–4 tiketa. '
 'Bryant P 16,5 i Valančiūnas P 13,5 (granice podignute dok je igrao). Ukupno za dan 74 tiketa = 6.500 din.')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 18, 17.12.2026, dodatak')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
d=[t for t in st['tickets'] if t['id'].startswith('r18d1-')]
print('dodatak upisan; r18d1 ukupno',len(d),'tiketa,',sum(t['stake'] for t in d),'din')
