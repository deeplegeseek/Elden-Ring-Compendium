exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
from datetime import date
base=Path('history/base48/site')
b,db=[json.loads((base/f'{n}.json').read_bytes())for n in ['battle','data']]
assert hashlib.sha256(p.read_bytes()).hexdigest()==b['meta']['sha256']
for g in b['goods44'].values():
 for i,x in g['graph'].items():
  q=get('Bullet',int(i))
  assert all(round(q[k],4)==v for k,v in x.items() if k!='effects47')
  x['isEndlessHit']=int(q['isEndlessHit'])
for i in [20500690,20500700]:
 assert get('SpEffectParam',i)['replaceSpEffectId']==i+1 and get('SpEffectParam',i+1)['effectEndurance']==1.5
weak={i:'D' if get('NpcParam',i)['isWeakD'] else 'C' for i in rows['NpcParam'] if any(get('NpcParam',i)['isWeak'+k] for k in 'CD')}
for e in b['enemies']:
 if int(e['id']) in weak:assert e['harpoon47']==dict(D=1.5,C=1.2)[weak[int(e['id'])]]
b['weakMissing48']={i:v for i,v in weak.items()if i not in {int(e['id'])for e in b['enemies']}}
print(len(weak),len(b['weakMissing48']))
for n,data in [('battle',b),('data',db)]:
 data['meta'].update(appVersion='3.16.0',generated=date.today().isoformat())
 Path('site/'+n+'.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
