exec(open('release24.py',encoding='utf-8-sig').read().split('aliases=')[0])
special=[300000885,300200826,30300864,30300871,600000201,600000203,600000753]
for i in special:
 a=get('AtkParam_Pc',i)
 print(i,{k:v for k,v in a.items() if v not in (0,-1,255,65535) and re.search('hit|Hit|atkPhys|Source|Target|DamageLevel|overwrite|isAddBase|atkAttr|atkSuper|spEffect',k)})
 print([(id,s[0],z[0],get('BehaviorParam_PC',z[0]).get('variationId'),get('BehaviorParam_PC',z[0]).get('behaviorJudgeId')) for id,s in b['skills'].items() for z in s[2] if z[1]==i])
for i in range(511060,511101):
 a=get('SpEffectParam',i)
 if a:print(i,vals(a,'effectEndurance cycleOccurrenceSpEffectId replaceSpEffectId atkOccurrenceSpEffectId behaviorId'),[(k,v)for k,v in a.items() if 'behavior' in k.lower() and v>0])
for i in (11016,11017):print(i,items['G'+str(i)]['n'],get('EquipParamGoods',i).get('refId'))
for i in (6940,7500,6020,6941,6921,6950,6230):print(i,vals(get('Magic',i),'stamina stamina_charge mp mp_charge'))
