exec(open('extract.py',encoding='utf8').read().split('site=Path')[0].replace(' print(k,d.row_size,len(params[k].rows[0].data))',''))
for f in Path('cache').glob('*.xml'):
 k={'BulletParam':'Bullet','AtkParam':'AtkParam_Pc','BehaviorParam':'BehaviorParam_PC'}.get(f.stem,f.stem)
 if k not in params:print('missing',k);continue
 defs[k]=paramdef.load(f)
 rows[k]={r.id:r.data for r in params[k].rows}
 assert len(next(iter(rows[k].values())))==defs[k].row_size,k
db=json.load(open('site/data.json',encoding='utf8'))
items=db['items']
from erlib import regulation
print(regulation.load(str(game/'regulation.bin'))[:50])
print([(p.name,p.stat().st_size) for p in game.glob('*reg*')])
print(str(row('AtkParam_Pc',10000))[:240])
print([k for k in defs['AtkParam_Pc'].by_name if 'super' in k.lower() or 'tough' in k.lower() or 'sa' in k.lower()])
print([(r.id,r.name[:30]) for r in params['AtkParam_Pc'].rows[:8]])
