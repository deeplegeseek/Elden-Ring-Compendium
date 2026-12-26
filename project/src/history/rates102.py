"""Check the 1.17.3 load-rate placeholder and export active resistance sources."""
import hashlib
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(os.environ['LOCALAPPDATA'])/'EldenLoot/loot_checker_data/engine/tools'))
from erlib import param, paramdef

db = json.loads(Path('site/data.json').read_bytes())
items = db['items']
reg = Path(os.environ.get('ELDEN_GAME',r'D:\Steam\steamapps\common\ELDEN RING\Game'))/'regulation.bin'
assert hashlib.sha256(reg.read_bytes()).hexdigest() == db['meta']['sha256']
params = param.load_params(str(reg))

def table(name):
    definition = paramdef.load(Path('defs')/(name+'.xml'))
    rows = {r.id:r.data for r in params[name].rows}
    assert len(next(iter(rows.values()))) == definition.row_size
    return rows, lambda n: definition.as_dict(rows[n])

_, armor = table('EquipParamProtector')
_, goods = table('EquipParamGoods')
wpRows, weapon = table('EquipParamWeapon')
fxRows, effect = table('SpEffectParam')

# The cloak points at the empty resident slot. The placeholder must never
# contribute a negative 100% load modifier to a build or item description.
assert armor(310100)['residentSpEffectId'] == 0
assert effect(0)['equipWeightChangeRate'] == 0
invalid = {(key,k,v) for key,o in items.items() for k,v in o.get('effect',{}).items()
           if k.endswith('Rate') and v <= 0}
assert invalid <= {('P310100','equipWeightChangeRate',0)}, invalid

def resist(row):
    a,b,c,d,e,f,g = (row['change'+k+'ResistPoint'] for k in
                     ('Poison','Disease','Blood','Freeze','Sleep','Madness','Curse'))
    assert a==b and c==d and e==f
    return [a,c,e,g]

def record(n):
    row = effect(n)
    return dict(id=n, res=resist(row), duration=row['effectEndurance'])

def resident(n):
    ids = {v for k,v in weapon(n).items() if k.startswith('residentSpEffectId')
           and v>0 and v in fxRows}
    matches = [i for i in ids if any(resist(effect(i)))]
    assert len(matches)<=1,(n,matches)
    if matches:
        fx = record(matches[0])
        assert fx['duration']==-1 and effect(fx['id'])['effectTargetSelf']==1
        return fx

gear = {}
variants = 0
for key,o in items.items():
    if not (key.startswith('W') and o.get('w')):
        continue
    base = int(key[1:])
    fx = resident(base)
    # Check matching resident IDs in all local affinity rows before grouping.
    for n in range(base,base+1300,100):
        if n in wpRows:
            assert resident(n)==fx,(key,n)
            if fx:
                variants+=1
    if fx:
        gear[key]=fx
assert len(gear)==12 and variants==108
assert gear['W32240000']['res']==gear['W30190000']['res']==[50,50,50,0]

# The short initial effect triggers a separate 180-second effect.
tear = goods(11006)['refId_default']
assert tear==3603
gear['G11006'] = record(effect(tear)['cycleOccurrenceSpEffectId'])
assert gear['G11006']==dict(id=3604,res=[90]*4,duration=180)
Path('history/rates102.json').write_text(json.dumps({'resistGear102':gear},separators=(',',':'))+'\n','utf8')
print('Load modifier checked, 12 items / 108 weapon rows and Speckled Hardtear verified.')
