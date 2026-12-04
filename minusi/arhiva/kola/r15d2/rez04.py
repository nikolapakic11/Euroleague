"""4.12. (r15d2): ishodi tiketa iz stanja aplikacije, povraćaji po pravilu (procena dok Nikola ne potvrdi), ishodi opsega."""
import json,re,time,math,sys,collections,unicodedata
sys.path.insert(0,'minusi'); from putanje import APP_HTML,MINUSI,BAZA
h=open(APP_HTML,encoding='utf8').read()
pat=re.compile(r'(<script type="application/json" id="state">)(.*?)(</script>)',re.S); st=json.loads(pat.search(h).group(2))
def ls(x): return str(int(x)) if float(x).is_integer() else repr(float(x))
def ishod(l):
    r=st['results'].get('|'.join(['15',l['p'].strip().lower(),l['stat'],ls(l['line'])]))
    if r is None: return None
    if r['dnp']: return 'v'
    a=r['actual']
    if l.get('d')=='O': return 'p' if a>l['line'] else 'x'
    return 'p' if a<l['line'] else 'x'
BON={4:.03,5:.04,6:.07,7:.11,8:.16,9:.21,10:.26}
ref={}; zbir=collections.Counter(); pale=collections.Counter(); dob=[]
for t in st['tickets']:
    if not t['id'].startswith('r15d2-'): continue
    rs=[ishod(l) for l in t['legs']]; m=rs.count('x'); zbir[m]+=1
    for l,r in zip(t['legs'],rs):
        if r=='x': pale[(l['p'],l['stat'],l['line'],'O' if l.get('d')=='O' else 'U')]+=1
    t.pop('refund',None)
    n=len(t['legs']); o=math.prod(l['odds'] for l,r in zip(t['legs'],rs) if r=='p')
    if m==0: dob.append((t['id'],o))
    if m==1 and n>=7:
        if n<=8: k=1 if o<50 else 2 if o<70 else 3 if o<96 else 5; t['refund']=min(500,k*t['stake'])
        else: t['refund']=5*t['stake']
        ref[t['id']]=(t['refund'],round(o,1),rs.count('v'))
B={}
for g in (146,147,150):
    for s in json.load(open(f'{BAZA}/zapisnici/{g}.json'))['Stats']:
        for p in s['PlayersStats']:
            x=p['Player'].split(','); B[(x[1].strip()+' '+x[0]).lower()]=p
def nk(x): return ' '.join(w for w in unicodedata.normalize('NFD',x).encode('ascii','ignore').decode().lower().replace('-',' ').split() if w not in ('iv','jr'))
BB={nk(k):v for k,v in B.items()}
for t in st['opsezi']:
    if not t['id'].startswith('op-r15d2-'): continue
    for z in t['legs']:
        z.pop('actual',None); z.pop('dnp',None)
        b=BB.get(nk(z['p']))
        if not b or b['Minutes'] in ('DNP','',None): z['dnp']=True
        else: z['actual']=b['Points']
    print(t['id'],[(z['p'].split()[-1],f"{z['lo']}-{z['hi']}",z.get('actual','DNP')) for z in t['legs']])
st['savedAt']=int(time.time()*1000)
js=json.dumps(st,ensure_ascii=False,separators=(',',':'))
open(APP_HTML,'w',encoding='utf8').write(pat.sub(lambda m:m.group(1)+js.replace('<','\\u003c')+m.group(3),h,count=1))
open(MINUSI+'/aplikacija/stanje.json','w',encoding='utf8').write(json.dumps(st,ensure_ascii=False,indent=0))
print('promašaja po tiketu:',dict(sorted(zbir.items())),'| dobitni:',dob)
print('pali parovi:',pale.most_common())
print('povraćaji (iznos, ostatak kvote, vraćenih parova):',ref,'ukupno',sum(v[0] for v in ref.values()))
