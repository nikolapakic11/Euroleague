python3 - <<'PY'
import json
P=json.load(open('procene/podaci/povrede.json'))
danas={'ULK','IST','ZAL','BAS','HTA','ASV','PAM','RED','MIL','MUN','PRS','MAD'}
L=[' '.join(w.capitalize() for w in k.split()) for k,v in P['igraci'].items() if v.get('tim') in danas and v['stanje'] in ('van','upitan')]
print(','.join(L+['Tyson Carter']))
PY
