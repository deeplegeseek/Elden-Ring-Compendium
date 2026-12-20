buffs=b['buffs41']={}
for skill,id,channel,field in [(201,821,4,'dark'),(214,1776,2,'fire'),(217,1676,3,'thunder'),(227,826,8,'freeze'),(228,831,5,'poizon'),(606,1755,0,'physics'),(607,1821,0,'physics')]:
 r=get('SpEffectParam',id);extra=get('SpEffectParam',r['atkOccurrenceSpEffectId'])or {}
 buffs[skill]=dict(id=id,duration=r['effectEndurance'],channel=channel,value=r[field+'AttackPower'],status=extra.get(field+'AttackPower',0),bleed=extra.get('bloodAttackPower',0),phys=round(r['physicsAttackPowerRate'],4),stance=round(r['saAttackPowerRate'],4))
for sk in b['skills'].values():
 for z in sk[2]:
  if z[1] in rows['AtkParam_Pc']:tag(z[1])
print(buffs)
for skill,id,channel,field in [(1021,1806,1,'magic'),(1043,1891,3,'thunder'),(1186,1511,3,'thunder'),(1174,1791,4,'dark'),(1023,1881,9,'sleep'),(650,841,0,'physics'),(651,1811,0,'physics'),(654,1861,0,'physics'),(600,1691,0,'physics'),(601,1701,0,'physics'),(604,1841,0,'physics'),(603,1730,0,'physics'),(605,1870,0,'physics'),(1053,1836,0,'physics'),(1042,1850,0,'physics')]:
 r=get('SpEffectParam',id);extra=get('SpEffectParam',r['atkOccurrenceSpEffectId'])or {}
 u=buffs[skill]=dict(id=id,duration=r['effectEndurance'],channel=channel,value=r[field+'AttackPower'],bleed=0,phys=round(r['physicsAttackPowerRate'],4),stance=1,frost=extra.get('freezeAttackPower',0),sleep=extra.get('sleepAttackPower',0))
 if skill in [600,601]:
  u.update(once=round(r['atkEnemyDmgCorrectRate_Physics'],4),crit=get('SpEffectParam',id+3)['physicsAttackRate'])
 if skill==604:u.update(post=round(get('SpEffectParam',1849)['atkEnemyDmgCorrectRate_Physics'],4))
 if skill in [603,605,1053]:u.update(group='aura',post=round(get('SpEffectParam',1876 if skill==605 else id)['atkEnemyDmgCorrectRate_Physics'],4),holy=get('SpEffectParam',1838)['darkAttackPower']if skill==1053 else 0)
 if skill==1042:u.update(group='oath',stats=r['addStrengthStatus'])

u=get('SpEffectParam',1897)
assert u['defPlayerDmgCorrectRate_Magic']==u['defPlayerDmgCorrectRate_Dark']
buffs[1182]=dict(id=1897,group='debuff',duration=u['effectEndurance'],magic=round(u['defPlayerDmgCorrectRate_Magic'],4),phys=1)
for i in [400,401,402,404,405,406]:
 ammo={}
 for k,(typ,beh,*_)in b['ammo29'].items():
  segs=[z for z in b['skills'][str(i)][2] if z[0]//1000==beh//1000]
  if segs:ammo[k]=[items[k]['base'],segs]
 b.setdefault('arrows41',{})[i]=ammo
for p in b['profiles'].values():
 for flat,segs in p.get('ammo',{}).values():
  for z in segs:
   if z[1] in rows['AtkParam_Pc']:tag(z[1])
for skill,i in [(4140,20000891),(4170,20000961),(5520,20001011),(1197,1586),(1013,1545)]:
 r=get('SpEffectParam',i)
 u=buffs[skill]=dict(id=i,duration=r['effectEndurance'],channel=2,value=r['fireAttackPower'],bleed=0,phys=1,stance=1)
 if skill in (5520,1197,1013):u['post']=round(r['defEnemyDmgCorrectRate_Physics' if skill==1013 else 'atkEnemyDmgCorrectRate_Physics'],4)
 if skill==1197:u['group']='shield'
 if skill==1013:u['group']='mist'
write('战技增益',['战技ID','名称','效果ID','持续秒','本机字段及换算'],[[k,b['skills'][str(k)][0],u['id'],u['duration'],json.dumps(u)]for k,u in buffs.items()])
write('战技覆盖',['ID','名称','候选记录数','后续增益','说明'],[[k,v[0],len(v[2]),'支持'if int(k)in buffs else '—',b['profiles'].get(k,{}).get('desc','按行为筛选，命中及分支需指定')]for k,v in b['skills'].items()])
