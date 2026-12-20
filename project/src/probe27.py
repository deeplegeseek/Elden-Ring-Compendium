exec(open('probe26.py',encoding='utf-8-sig').read().split('for i in (11101600')[0])
for id in [33501920,44910720,52700280,523590024]:
 a=get('NpcParam',id)
 print(id,{k:v for k,v in a.items() if v not in (-1,0) and re.search('init|Init|SpEffect|spEffectID|chara|Chara',k)})
 for j in range(32):
  x=a['spEffectID'+str(j)]
  if x<1:continue
  se=get('SpEffectParam',x)
  q={k:round(v,4) for k,v in se.items() if re.search('DamageCutRate|CutRate|DmgCut',k) and v not in (0,1,100)}
  if q:print(x,str(q)[:190])
print('init',len(rows['CharaInitParam']),[i for i in rows['CharaInitParam'] if '2359' in str(i)][:12]);print([k for k in get('CharaInitParam',next(iter(rows['CharaInitParam']))) if 'equip' in k])
for k in ('AtkParam_Pc','NpcParam','EquipParamWeapon','Magic'):print(k,params[k].raw[:24].hex(),params[k].raw[44:52].hex(),len(params[k].rows),len(rows[k]))

