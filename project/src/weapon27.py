exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
wmap={o['w']:int(k[1:]) for k,o in items.items() if o.get('w')}
err=[];n=0
for w in db['reg']['weapons']:
 if w['key'] not in wmap:continue
 i=wmap[w['key']]+100*max(w['affinityId'],0)
 a=get('EquipParamWeapon',i);n+=1
 for f,v in [('reinforceTypeId',w['reinforceTypeId']),('attackElementCorrectId',w['attackElementCorrectId'])]+[('attackBase'+ch,dict(w['attack']).get(j,0)) for j,ch in enumerate(['Physics','Magic','Fire','Thunder','Dark'])]:
  if a.get(f)!=v:err.append([i,w['name'],f,a.get(f),v])
print(n,len(err),collections.Counter(x[2] for x in err),err[:5])
print({k:v for k,v in get('SpEffectParam',1665).items() if type(v) in (int,float) and v not in (-1,0,1,100,255)})
print([(i,get('EquipParamProtector',i).get('protectorCategory'),items.get('P'+str(i),{}).get('n'))for i in [160000,160100,160200,160300]])
print([k for k in get('EquipParamWeapon',110000) if 'orrect' in k or 'einforce' in k][:28])
