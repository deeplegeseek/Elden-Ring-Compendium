exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
from erlib import regulation
assert regulation.load(str(game/'regulation.bin'))[24:32]==b'11730034'
snap=d/'release22.json'
if not snap.exists():snap.write_bytes(Path('site/battle.json').read_bytes())
b=json.loads(snap.read_bytes())
get=functools.lru_cache(None)(row)
read=lambda k:json.loads((d/(k+'.json')).read_bytes())
v=read('ver1.17.2')
artname={int(i):names['en']['ArtsName'].get(int(i)) for i in b['skills']}
lookup=sorted([(norm(n),i) for i,n in artname.items() if n],key=lambda z:-len(z[0]))
def keyname(n):return norm(re.sub(r'^(?:\[[^]]+\]\s*)+','',n))
def artids(n):
 name=keyname(n)
 target=next((k for k,i in lookup if name.startswith(k)),None)
 return [i for k,i in lookup if k==target]
m=collections.defaultdict(list)
for r in v['Ashes']:m[r['id']].append(r['Name'])
def animids(rows):
 return {i for z in rows for n in m[z[1]] for i in artids(n)}
groups=collections.defaultdict(set)
for anim,z in b['dlcEvents'].items():groups[anim[:4]].update(animids(z))
for k,x in b['items'].items():
 if items[k]['en'] in ['Hookclaws','Black Steel Greathammer']:
  print(k,x['weaponFields'],get('EquipParamWeapon',int(k[1:]))['saWeaponDamage'])
print([(i,artname[i]) for i in [5130,5140,5510]])
print([(i,get('AtkParam_Pc',i).get('atkSuperArmor')) for i in [40801,43600]])
