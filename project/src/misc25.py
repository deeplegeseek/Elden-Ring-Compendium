exec(open('probe25.py',encoding='utf-8-sig').read().split('for i in special')[0])
for i in (6400382,6402382,106400382,106402382,300000885):
 print(i,str(get('BehaviorParam_PC',i))[:170])
for i in [511070,511071,511078,511076,511077]:
 a=get('SpEffectParam',i)
 print(i,{k:v for k,v in a.items() if 'category' in k.lower() or 'priority' in k.lower() or 'interval' in k.lower()})
for i in [11016,11017]:print(i,str(items['G'+str(i)])[:230])
for i in [64500000,64520000,64530000]:print(i,vals(get('EquipParamWeapon',i),'behaviorVariationId saWeaponDamage'))
for k in special:
 print(k,get('AtkParam_Pc',k).get('atkSuperArmorCorrection'),get('AtkParam_Pc',k).get('atkSuperArmor'))
