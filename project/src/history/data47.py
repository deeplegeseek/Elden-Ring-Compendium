exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
from datetime import date
base=Path('history/base47/site')
b,db=[json.loads((base/f'{x}.json').read_bytes())for x in ['battle','data']]
assert hashlib.sha256(p.read_bytes()).hexdigest()==b['meta']['sha256']
for k,g in b['goods44'].items():
 g['root47']=get('EquipParamGoods',int(k[1:]))['refId_default'];assert str(g['root47']) in g['graph']
 for i,x in g['graph'].items():
  raw=get('Bullet',int(i))
  assert all(round(raw[field],4)==value for field,value in x.items()),(k,i)
  x['effects47']=[raw['spEffectId'+str(j)]for j in range(5) if raw['spEffectId'+str(j)]>0]
w=get('EquipParamWeapon',get('EquipParamGoods',2001710)['refVirtualWepId'])
stats=collections.Counter()
for e in b['enemies']:
 npc=get('NpcParam',int(e['id']))
 if not npc:continue
 group=''.join(k for k in 'CDE' if npc['isWeak'+k])
 if not group:continue
 assert len(group)==1
 e['harpoon47']=round(w['weak'+group+'_DamageRate'],3)
 stats[group,e['harpoon47']]+=1
print(stats)
for name,d in [('data',db),('battle',b)]:
 d['meta'].update(appVersion='3.15.0',generated=date.today().isoformat())
 Path('site/'+name+'.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')

