exec(open('audit27.py',encoding='utf-8-sig').read().split('seen=set()')[0])
for k in (23040,23041,23192,27900,23680,23681,23682,23683,23701,23711,23611,23612,2024190,2024193,23160,23163):
 print(k,[items.get('W'+str(i//10000*10000),{}).get('n',str(i)) for i in [get('CharaInitParam',k)['equip_Wep_'+s] for s in ('Right','Left')]],[(g,items.get('P'+str(g),{}).get('n'))for g in armor(k)])
print([(i,items.get('P'+str(i),{}).get('n'))for i in rows['EquipParamProtector'] if 160000<=i<=160399])
print([(i,get('BehaviorParam_PC',i)['refId']) for i in rows['BehaviorParam_PC'] if 101421000<=i<=101421999][:30])
print([(k,v) for k,v in get('EquipParamWeapon',14510000).items() if 'behavior' in k.lower() or 'motion' in k.lower()])
for i in (1665,1661):
 print(i,{k:v for k,v in get('SpEffectParam',i).items() if type(v) in (int,float) and v not in (-1,0,1,100,255)})

for i in [1400160,1400360,1421360,1400180,1400380,1421380,706300,706100,6400382,6402182,6402382,6400182]:
 print(i,vals(get('AtkParam_Pc',i),'atkPhysCorrection atkSuperArmorCorrection hit0_DmyPoly1 hit0_DmyPoly2'))
for s,i in [(258,33230),(258,32700),(257,32505),(58,32700),(22,30400)]:
 print(s,i,[(t,round(x*30),p[:16].hex())for t,x,y,p in ev(s,i) if t in (1,2,307,66,67,331)][:10])
print([k for k in params if 'custom' in k.lower()])
from erlib import paramdef
for id in (523680062,523680065):
 a=get('NpcParam',id);print(id,[(k,v) for k,v in a.items() if 'DamageCutRate' in k or 'spEffectID' in k and v>0])
for k in (23680,23681,23682,23683,23040,23041):
 print(k,{j:v for j,v in get('CharaInitParam',k).items() if 'equip_' in j and v!=-1})
print('custom',[(r.id,r.data[:16].hex()) for r in params['EquipParamCustomWeapon'].rows if 3680<=r.id<=3684])
print([(z,get('EquipParamProtector',z).get('reinforceTypeId')) for z in [950000,950100,950200,950300]])
