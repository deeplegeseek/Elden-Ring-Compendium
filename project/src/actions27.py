exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
v=loadjson('frame')['moves']
b=json.loads(Path('site/battle.json').read_bytes())
for anim in sorted(set(r[-1].split()[0] for r in tab('仅争议项_动作与物品') if r[1].startswith('W'))):
 sec,i=map(int,anim[1:].split('_'))
 ext=next((q for q in v if q['id']==anim),{})
 print(anim,[(t,a0,a1,p) for id,t,a0,a1,p in evt(sec) if id==i and t in (1,2,307)],ext.get('damage',{}).get('mv'),ext.get('active'))
for i in (1021,1022):print(i,get('EquipParamAccessory',i)['weight'])
for i in (2200140,2200141,6400160,6400161):print(i,vals(get('AtkParam_Pc',i),'atkAttribute atkPhysCorrection atkSuperArmorCorrection hit0_Radius hit1_Radius'))
print('variant',str(db['reg']['weapons'][0])[:320])
for i in (22010000,22020000,22030000,22500000):
 j=get('EquipParamWeapon',i)['behaviorVariationId'];print(j,[(q,get('BehaviorParam_PC',100000000+q*1000+141).get('refId')) for q in [j,j//100*100]])
print({k:v for k,v in get('AtkParam_Pc',2200141).items() if v not in (0,-1,255,65535)})
for sec,i in [(22,30400),(220,32200),(258,32700),(832,32020)]:
 print(sec,taes[sec][i][1],[(t,round(x*30,1),round(y*30,1)) for t,x,y,p in ev(sec,i) if t in (1,2,608,0,32,33)])
for r in tab('仅争议项_动作与物品'):
 if r[0]!='分支选择':continue
 w=get('EquipParamWeapon',int(r[1][1:]))['behaviorVariationId']
 a,ids=r[-1].split(' ',1);s,i=map(int,a[1:].split('_'))
 print(r[2],w,[(j,get('BehaviorParam_PC',100000000+w*1000+j).get('refId'),get('BehaviorParam_PC',100000000+w//100*100000+j).get('refId')) for t,x,y,p in ev(s,i) if t==1 for j in [struct.unpack_from('<iii',p)[2]]],ids)
