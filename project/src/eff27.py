exec(open('detail27.py',encoding='utf-8-sig').read().split('for r in out:')[0])
def se(i):
 a=get('SpEffectParam',i)
 print(i,{k:round(v,4) for k,v in a.items() if v not in (0,1,100,-1,255) and re.search('cut|target|rate|pvp|EffectId',k,re.I) and isinstance(v,(float,int))})
for t in [2030,4003,4052,4020]:
 i=get('EquipParamAccessory',t)['refId'];print(t,items['A'+str(t)]['n']);se(i)
for i in armor(2024230):
 s=get('EquipParamProtector',i)['residentSpEffectId'];print(i);se(s)
for i in (533190065,524230091):
 for j in range(32):
  ef=get('NpcParam',i)['spEffectID'+str(j)]
  if ef>0 and any(n!=1 for n in rates('SpEffectParam',ef)):se(ef)
print([(r[1],r[2],r[8]) for r in out if any(160200 in armor(k)for m,k in r[7] if k in rows['CharaInitParam'])])
print([k for k in params if 'pvp' in k.lower()])
