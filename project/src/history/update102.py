"""Apply the locally verified 1.17.3 exports to the 1.0.1/1.01 runtime snapshot."""
from pathlib import Path
from datetime import date
import json
def read(p):
    return json.loads(Path(p).read_bytes())
battle=read('site/battle.json')
data=read('site/data.json')
assert battle['meta']==data['meta'] and battle['meta']['appVersion'] in ('1.0.1','1.0.2','1.01')
assert battle['meta']['sha256']=='b8cdab84c0772f66811fdc5176a381877ca6657b37d420cc2c1562a90d63870e'
for module,key in [('rates102','resistGear102'),('tags102','attackPassives102')]:
    payload=read('history/'+module+'.json')
    assert set(payload)=={key} and payload[key]
    battle.update(payload)
cloak=data['items']['P310100']['effect']
assert cloak.get('equipWeightChangeRate',0)==0
cloak.pop('equipWeightChangeRate',None)
assert all(v>0 for item in data['items'].values() for k,v in item.get('effect',{}).items() if k.endswith('Rate'))
for key,doc in [('data',data),('battle',battle)]:
    doc['meta'].update(appVersion='1.01',generated=date.today().isoformat())
    Path('site/'+key+'.json').write_text(json.dumps(doc,ensure_ascii=False,separators=(',',':')),'utf8')
print('Patched',len(battle['resistGear102']),'resistance sources and',len(battle['attackPassives102']),'passive items')
