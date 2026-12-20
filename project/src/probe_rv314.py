import sys,os
from pathlib import Path
root=Path(os.environ['LOCALAPPDATA'])/'EldenLoot'
engine=root/'loot_checker_data/engine'
sys.path.insert(0,str(engine/'tools'))
from erlib import param,paramdef
src=Path(__file__).resolve().parent
game=Path(r'D:\Steam\steamapps\common\ELDEN RING\Game')
params=param.load_params(str(game/'regulation.bin'))
defs={
 'AtkParam_Pc':paramdef.load(src/'cache'/'AtkParam.xml'),
 'Bullet':paramdef.load(src/'cache'/'BulletParam.xml'),
 'SpEffectParam':paramdef.load(src/'defs'/'SpEffectParam.xml'),
 'EquipParamGoods':paramdef.load(src/'defs'/'EquipParamGoods.xml')}
def rows(name):
 d=defs[name];p=params[name]
 return {r.id:d.as_dict(r.data) for r in p.rows}
atk=rows('AtkParam_Pc');bul=rows('Bullet');spe=rows('SpEffectParam');goods=rows('EquipParamGoods')
print('Atk 0 nonzero:', {k:v for k,v in atk[0].items() if v not in (0,-1,1) and ('Power' in k or 'atk' in k.lower() or 'spEffect' in k or 'SuperArmor' in k)})
for aid in [10064000,10064001,210074000,210074001,10030001,10030002,10301101,10301102,10301001,10301002]:
 a=atk.get(aid)
 if not a: print('no atk',aid);continue
 print('Atk',aid,'Phys',a['atkPhys'],'Mag',a['atkMag'],'Fire',a['atkFire'],'Thun',a['atkThun'],'Dark',a['atkDark'],'SA',a['atkSuperArmor'],'attr',a['atkAttribute'],'sp',[a['spEffectId%d'%i] for i in range(5)], 'cat',a['subCategory1'],a['subCategory2'])
for bid in [10064001,10064000,210074001,210074000,10030002,10030003,10301120,10301121,10301122,10301020,10301021,10301022]:
 b=bul[bid]
 print('Bullet',bid,'atk',b['atkId_Bullet'],'Hit',b['HitBulletID'],'period',b['intervalCreateBulletId'],'life',b['life'],'dmgLife',b['dmgHitRecordLifeTime'],'shoot',b['numShoot'],'radius',b['hitRadius'],b['hitRadiusMax'],'dist',b['dist'],'sp',[b['spEffectId%d'%i] for i in range(5)])
for sid in [500640,20500740,500000,20500380]:
 s=spe.get(sid,{})
 print('SpEffect',sid, {k:s.get(k) for k in ['stateInfo','sleepAttackPower','effectEndurance','motionInterval','changeHpRate','changeHpPoint','magicSubCategoryChange1','atkEnemyDmgCorrectRate_Physics','physicsAttackRate','atkOccurrenceSpEffectId']})
for gid in [640,2000740,300,3011,3010,650,320]:
 g=goods[gid];print('Goods',gid,'ref',g['refId_default'],'wep',g['refVirtualWepId'],'consumeMP',g['consumeMP'])
