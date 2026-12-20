exec(open('build24.py',encoding='utf-8-sig').read().split('old={}')[0])
for i in (12520000,22000000,7520000,64500000,14510000):
 a=get('EquipParamWeapon',i)
 print(i,a['saWeaponDamage'],a['behaviorVariationId'])
for i in (6400160,6400161,6400162,6400360,706100,706300,1400160,1400360):
 print(i,vals(get('AtkParam_Pc',i),'atkPhysCorrection atkSuperArmorCorrection atkSuperArmor'))
for i,s in b['skills'].items():
 for z in s[2]:
  if b['attackRules'][str(z[1])][3]==1:print(s[0],z[1],z[2],z[3],z[7])
for i in [5360,5600]:
 print(i,[(ai,[(a,p[2]) for j,t,a,e,p in evt(secmap[i]) if j==ai and t in (1,2,307)]) for ai in sorted(taes[secmap[i]])][:10])
