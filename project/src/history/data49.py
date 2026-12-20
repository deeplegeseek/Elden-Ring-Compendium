"""Read local animation events and rules. Abort if source version or joins change."""
exec(open('release24.py',encoding='utf-8-sig').read().split('aliases=')[0])
from datetime import date
import hashlib
base=Path('history/base49/site')
b,db=[json.loads((base/f'{n}.json').read_bytes())for n in ('battle','data')]
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
def ids(section,anim,t,offset=0):
 return [struct.unpack_from('<i',p,offset)[0]for typ,_,_,p in ev(section,anim)if typ==t]
def fx(i):return get('SpEffectParam',i)
def shot(i):return get('Bullet',i)
def pc(i):return get('BehaviorParam_PC',i)
def atk(i):return get('AtkParam_Pc',i)
def item(i):return get('EquipParamGoods',i)
def weapon(i):return get('EquipParamWeapon',i)
assert item(2001710)['goodsUseAnim']==13 and item(2001710)['refId_default']==210171000
for n in (50790,150790):
 for j in (0,1):
  assert 1 in ids(0,n+j,65) and (20501700 in ids(0,n+j,66))==bool(j)
  cost=[530024,530012][j]
  assert cost in ids(0,n+j,401) and fx(cost)['changeStaminaPoint']==[24,12][j]
assert vals(fx(20501700),'physicsAttackPowerRate saAttackPowerRate')==[.7,.7]
a=shot(210171000)
b['spear49']=dict(zip('dist speed accel minimum damp life'.split(),vals(a,'dist initVellocity accelOutRange minVellocity damageDamp life')),quick=.7,sp=[24,12])
assert list(b['spear49'].values())[:6]==[30,45,-20,15,30,4]
for g in b['goods44'].values():
 for i,x in g['graph'].items():
  a=shot(int(i));assert a['isEndlessHit']==x['isEndlessHit']
  x['shared49']=a['isUseSharedHitList']
for i,start in [(500640,102371),(20500740,102321)]:
 assert fx(i)['cycleOccurrenceSpEffectId']==start
assert fx(102321)['replaceSpEffectId']==102371 and fx(102371)['replaceSpEffectId']==507
assert fx(507)['behaviorId']==2150 and pc(2150)['refType']==1 and pc(2150)['refId']==1010 and shot(1010)['spEffectId0']==508
assert fx(508)['stateInfo']==fx(20381600)['invocationConditionsStateChange1']==480
assert get('EquipParamAccessory',8160)['refId']==20381600 and fx(20381600)['cycleOccurrenceSpEffectId']==20381601
smile=fx(20381601)
rates={round(smile['atkEnemyDmgCorrectRate_'+t],4)for t in ['Physics','Magic','Fire','Thunder','Dark']}
assert rates=={1.2} and smile['effectEndurance']==30 and shot(1010)['hitRadius']==7
b['smile49']={'seconds':smile['effectEndurance'],'mult':rates.pop(),'radius':shot(1010)['hitRadius']}
assert sorted(ids(50,35040,1,8))==[404,405]
for i in (19000000,19010000,19020000,19060000,19500000):
 w=weapon(i);assert w['wepmotionCategory']==50
 for j in [404,405]:
  for v in [w['behaviorVariationId'],1900]:
   assert not pc(100000000+v*1000+j)
w=weapon(64520000)
assert w['spAtkcategory']==265 and w['behaviorVariationId']==6402
assert ids(265,31720,304,4)==[530,531] and ids(265,31730,304,4)==[530,531]
assert not pc(106402530) and not pc(106402531) and pc(106400530)['refId']==6400530 and pc(106400531)['refId']==6400531 and not atk(6400531)
a=atk(6400530)
assert a['throwFlag']==2 and w['atkAttribute2']==0 and a['atkAttribute']==252
assert vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')==[400]*5
assert a['atkSuperArmor']==a['atkSuperArmorCorrection']==0 and a['statusAilmentAtkPowerCorrectRate']==100
hits=json.loads(next(f for f in Path('history/moves').glob('*.json') if json.loads(f.read_bytes())['class']=='Backhand Blade').read_bytes())['moves']['a265_031720']['hits']
assert [z['judge']for z in hits]==[530,531]
label='Backstab (Ground Stab, PvE) · Hit 1 only'
b['items']['W64520000']['extra41'][label]=[label,[400],'slash',None,None,None,['a265_031720',[[6400530,[400]*5,0,'slash',530,hits[0]['start'],hits[0]['end']]],'仅第一段'],[None],[100]]
for n,data in [('battle',b),('data',db)]:
 data['meta'].update(appVersion='3.17.0',generated=date.today().isoformat())
 Path('site/'+n+'.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
print(b['spear49'],b['smile49'])
