"""Build spell categories from the local game. Run at the project root."""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(os.environ['LOCALAPPDATA'])/'EldenLoot/loot_checker_data/engine/tools'))
from erlib import param, paramdef

db = json.loads(Path('site/data.json').read_bytes())['items']
battle = json.loads(Path('site/battle.json').read_bytes())
reg = Path(os.environ.get('ELDEN_GAME',r'D:\Steam\steamapps\common\ELDEN RING\Game'))/'regulation.bin'
assert hashlib.sha256(reg.read_bytes()).hexdigest() == battle['meta']['sha256']
params = param.load_params(str(reg))
tables = {}
for name in ('Magic','AtkParam_Pc','SpEffectParam','EquipParamWeapon','EquipParamProtector','EquipParamAccessory'):
    file = Path('cache/AtkParam.xml') if name=='AtkParam_Pc' else Path('defs')/(name+'.xml')
    definition = paramdef.load(file)
    rows = {x.id:x.data for x in params[name].rows}
    assert definition.row_size == len(next(iter(rows.values())))
    tables[name] = (definition,rows)

def row(name,n):
    definition, rows = tables[name]
    return definition.as_dict(rows[n])

def cats(record,prefix):
    return sorted(set(v for k,v in record.items() if k.startswith(prefix) and v>0))

out = {k:{} for k in ['spellCategories','spellHitCategories','catalystPassives','armorSpellPassives','spellFPCosts']}
used = set()
for key,obj in db.items():
    if 'spell' not in obj:
        continue
    # The spell and its individual hit rows can carry different filters.
    tags = cats(row('Magic',int(key[1:])), 'subCategory')
    out['spellCategories'][key] = tags
    used.update(tags)
    for hit,*_ in battle['items'][key]['segments']:
        tags = cats(row('AtkParam_Pc',hit),'subCategory')
        if tags:
            out['spellHitCategories'][str(hit)] = tags
            used.update(tags)

for key,obj in db.items():
    source = {'W':'EquipParamWeapon','P':'EquipParamProtector','A':'EquipParamAccessory'}.get(key[0])
    if not source:
        continue
    entry = row(source,int(key[1:]))
    effects = [v for k,v in entry.items() if (k.startswith('residentSpEffectId') or k=='refId') and v>0]
    for fx in effects:
        if fx not in tables['SpEffectParam'][1]:
            assert (key,fx) in [('W18050000',5180500),('W22030000',5220300),('W24510000',5245100)]
            continue  # dangling non-catalyst references in regulation 11730034
        record = row('SpEffectParam',fx)
        cost = [round(record[x+'ConsumptionRate'],5) for x in ('magic','miracle')]
        if cost != [1,1]:
            assert key not in out['spellFPCosts']
            out['spellFPCosts'][key] = [*cost,fx]
        tags = set(cats(record,'magicSubCategoryChange')) & used
        if not tags or key[0]=='A':
            continue  # talisman damage handled by bonus41 and castSpell
        rates = {round(record[x+'AttackRate'],5) for x in ('physics','magic','fire','thunder','dark')}
        assert len(rates)==1,(key,rates)
        rate = rates.pop()
        if rate!=1:
            table = 'catalystPassives' if key[0]=='W' else 'armorSpellPassives'
            out[table].setdefault(key,[]).append(dict(id=fx,tags=sorted(tags),rate=rate))

assert all(out['armorSpellPassives'][k][0]['rate']==1.06 for k in ('P120000','P121000','P120100','P120200'))
assert 'P121100' not in out['armorSpellPassives'] and out['spellCategories']['G4600']==[]
assert out['spellFPCosts']['W33230000'][:2]==[1.2,1] and out['spellFPCosts']['A3080'][:2]==[.75,.75]
Path('history/spells101.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n','utf8')
print({k:len(v) for k,v in out.items()})
