import os,sys,collections,json,hashlib,struct
from pathlib import Path
sys.path.insert(0,str(Path(os.environ['LOCALAPPDATA'])/'EldenLoot/loot_checker_data/engine/tools'))
from erlib import param,paramdef
game=Path(r'D:\Steam\steamapps\common\ELDEN RING\Game')
data=json.loads(Path('site/data.json').read_bytes())
battle=json.loads(Path('site/battle.json').read_bytes())
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==battle['meta']['sha256']==data['meta']['sha256']
params=param.load_params(str(game/'regulation.bin'))
def table(name):
 f=paramdef.load(next(p for p in (Path('defs',name+'.xml'),Path('cache',name+'.xml')) if p.exists()))
 vals={r.id:r.data for r in params[name].rows}
 assert len(next(iter(vals.values())))==f.row_size
 return lambda k:f.as_dict(vals[k])
npc=table('NpcParam')
sp=table('SpEffectParam')

from datetime import date
flags=['Poison','Disease','Blood','Freeze','Sleep','Madness','Curse']
effects={r.id:sp(r.id) for r in params['SpEffectParam'].rows}
references={}
for enemy in battle['enemies']:
    n=npc(int(enemy['id']))
    ids=sorted({v for k,v in n.items() if k.startswith('spEffectID') and v>0 and v in effects})
    immune=[next((i for i in ids if effects[i]['disable'+flag]),None) for flag in flags]
    for j,i in enumerate(immune):
        value=enemy['res'][j]
        if i is not None:
            assert value in ('','Immune'),(enemy['id'],j,value,i)
            enemy['res'][j]='Immune'
        else:
            assert value and value!='Immune',(enemy['id'],j,value)
    enemy['immune101']=immune
    for i in ids:
        if i in immune:references[i]=[f for f in flags if effects[i]['disable'+f]]
battle['immuneSources101']=references
battle['bless']=[]
battle['blessTaken101']=[]
for i in range(20000100,20000121):
    r=effects[i]
    rates={round(r['atkEnemyDmgCorrectRate_'+k],6) for k in ['Physics','Magic','Fire','Thunder','Dark']}
    assert len(rates)==1
    battle['bless'].append(rates.pop())
    battle['blessTaken101'].append(round(r['neutralDamageCutRate'],8))
labels=json.loads(Path('history/SpEffectParam.json').read_text('utf-8-sig'))
assert 'No Great Rune: Active Effect' in str(next(o for o in next(v for v in labels.values() if isinstance(v,list)) if o['ID']==790))
arc=effects[790]
assert arc['effectEndurance']==-1 and arc['spCategory']==effects[3450]['spCategory'] and round(arc['maxHpRate'],6)==1.1
data['items']['G190'].update(arcRate101=round(arc['maxHpRate'],6),hint30=['未装备大卢恩时，生命上限提高 10%（效果 790）。装备大卢恩后仅激活对应恩惠，死亡后失效。','Without a Great Rune, max HP +10% (effect 790). Otherwise activates the equipped blessing until death.'])
weapons=table('EquipParamWeapon')
for key,o in data['items'].items():
    if o.get('w'):
        w=weapons(int(key[1:]))
        o['critical101']=100+w['throwAtkRate']
battle['combatModes101']={'pve':{'enabled':True},'pvp':{'enabled':False,'pvpScale':None}}
# Enia's 51 trade rows reference a material set, not the remembrance itself.
# Resolve actual weapon packages (including their ash) before looking up names.
materials={r.id:struct.unpack_from('<i',r.data)[0] for r in params['EquipMtrlSetParam'].rows}
custom={r.id:struct.unpack_from('<ii',r.data) for r in params['EquipParamCustomWeapon'].rows}
items=data['items']
trades={k:[] for k,o in items.items() if o['t']=='追忆'}
for r in sorted(params['ShopLineupParam'].rows,key=lambda row:row.id):
    if not 101898<=r.id<=101948:continue
    target,_,material=struct.unpack_from('<iii',r.data)
    source='G'+str(materials[material])
    kind=r.data[23]
    if kind==5:
        weapon,ash=custom[target]
        rewards=['W'+str(weapon),'J'+str(ash)]
    else:
        rewards=[{0:'W',2:'A',3:'G',4:'J'}[kind]+str(target)]
    assert all(k in items for k in rewards)
    trades[source].append([r.id,rewards])
assert len(trades)==25 and sorted(map(len,trades.values()))==[2]*24+[3]
assert any([101932,['W3500000','J400000']] in t for t in trades.values())
battle['remembrance101']=trades
for name in ('spells101','buffs101'):
    f=Path('history/'+name+'.json')
    battle.update(json.loads(f.read_text('utf-8-sig')))
for key,o in [('battle',battle),('data',data)]:
    o['meta'].update(appVersion='1.0.1',generated=date.today().isoformat())
    Path('site/'+key+'.json').write_text(json.dumps(o,separators=(',',':'),ensure_ascii=False),'utf8')
print(len(references),battle['bless'],data['items']['W9000000']['critical101'])
