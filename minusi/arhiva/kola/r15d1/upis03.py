"""Upis odigranih tiketa 3.12. (r15d1) i opsega u aplikaciju; povraćaji po pravilu (procena dok Nikola ne potvrdi)."""
import json,re,time,math,sys,os
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI
exec(open('/tmp/analiza03base.py').read().split('# 1)')[0])
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
st['tickets']=[t for t in st['tickets'] if not t['id'].startswith('r15d1-')]
st['opsezi']=[t for t in st['opsezi'] if not t['id'].startswith('op-r15d1-')]
T=json.load(open('minusi/planovi/plan_admiral_80_03dec_odigrano.txt'))['tickets']
ref={}
for t in T:
    legs=[dict(p=l['p'],team=l['t'],stat=l['s'],line=l['l'],odds=l['u']) for l in t['legs']]
    rs=[ishod(l['p'],l['s'],l['l']) for l in t['legs']]; m=sum(1 for r in rs if r is False)
    x=dict(id=f"r15d1-{t['n']:02d}",date='2026-12-03',round='15',stake=t['stake'],fund='novi',legs=legs)
    if m==1:
        o=math.prod(l['u'] for l,r in zip(t['legs'],rs) if r)
        if len(t['legs'])<=8: k=1 if o<50 else 2 if o<70 else 3 if o<96 else 5; x['refund']=min(500,k*t['stake'])
        elif len(t['legs'])<=10: x['refund']=5*t['stake']
        if 'refund' in x: ref[x['id']]=(x['refund'],round(o,1))
    st['tickets'].append(x)
O=json.load(open('minusi/planovi/plan_admiral_opseg_15_03dec.txt'))['tickets']
for i,t in enumerate(O,1):
    legs=[]
    for l in t['legs']:
        lo,hi=map(int,l['r'].split('-')); b=box(l['p'])
        z=dict(p=l['p'],team=l['t'],lo=lo,hi=hi,odds=l['u'])
        if not b or b['min']==0: z['dnp']=True
        else: z['actual']=b['P']
        legs.append(z)
    st['opsezi'].append(dict(id=f'op-r15d1-{i:02d}',date='2026-12-03',round='15',stake=100,fund='novi',legs=legs))
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('tiketa',len(T),'opsega',len(O),'povraćaji',ref,'ukupno',sum(v[0] for v in ref.values()))
