"""Upis odigranih tiketa 4.12. (r15d2): 42 tiketa iz plan_admiral_42_04dec.txt i 3 tiketa opsega.
Novac: 4.000 svežeg + ~700 povraćaja od 3.12. -> 'dobitak' su 3 tiketa opsega i osmice 26-29 (700), ostalo 'novi'."""
import json,re,time,sys
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r15d2-')]
st['opsezi']=[t for t in st['opsezi'] if not t['id'].startswith('op-r15d2-')]
T=json.load(open('minusi/planovi/plan_admiral_42_04dec.txt'))['tickets']
DOB={26,27,28,29}
for n,t in enumerate(T,1):
    legs=[]
    for l in t['legs']:
        z=dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u'])
        if l.get('d')=='O': z['d']='O'
        legs.append(z)
    st['tickets'].append(dict(id=f'r15d2-{n:02d}',date='2026-12-04',round='15',stake=t['stake'],fund='dobitak' if n in DOB else 'novi',legs=legs))
O=json.load(open('minusi/planovi/plan_admiral_opseg_3_04dec.txt'))['tickets']
for i,t in enumerate(O,1):
    legs=[]
    for l in t['legs']:
        lo,hi=map(int,l['r'].split('-')); legs.append(dict(p=l['p'],team=l['t'],lo=lo,hi=hi,odds=l['u']))
    st['opsezi'].append(dict(id=f'op-r15d2-{i:02d}',date='2026-12-04',round='15',stake=100,fund='dobitak',legs=legs))
note=('Kolo 15, 4.12.2026 (3 utakmice, prvi dan po novim pravilima iz provere modela: bez skokova, samo najbolji poeni i asistencije, '
 'do 4 noge iz utakmice i 3 iz tima, stavka do 45% tiketa): 29 osmica × 100, 10 desetki × 50, 3 četvorke × 333 (jedna sa plusom: '
 'Hernangomez P preko 3,5 @1,84; aplikacija od danas zna par „preko“, polje d: O), 3 tiketa opsega × 100 (procena samo iz tržišta). '
 'Ukupno 4.699: 4.000 svežeg + ~700 povraćaja od 3.12. (fond dobitak: opsezi i osmice 26-29). Odigrano po planu (ponuda 13:37).')
st['notes']['text']=[x for x in st['notes']['text'] if not x.startswith('Kolo 15, 4.12.2026')]+[note]
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
nv=sum(t['stake'] for t in st['tickets'] if t['id'].startswith('r15d2-') and t['fund']=='novi'); db=sum(t['stake'] for t in st['tickets'] if t['id'].startswith('r15d2-') and t['fund']=='dobitak')+300
print('tiketa',len(T),'opsega',len(O),'| svež',nv,'dobitak',db,'ukupno',nv+db)
