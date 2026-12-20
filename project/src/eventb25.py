exec(open('probe25.py',encoding='utf-8-sig').read().split('for i in special')[0])
aliases={x['ID'][6:]:x['Name'] for x in loadjson('data24Animations') if x['ID'].startswith('c0000_')}
for s in sorted(taes):
 for i,t,x,y,p in evt(s):
  if t in (1,2,307) and ((s>600 and p[2]%1000 in (885,342,56,51,882,883,884) and i>=40000) or (s==58 and i==32700)):
   print(s,i,t,x,y,p,aliases.get('a%03d_%06d'%(s,i)))
for i in [51040,51030,51060]:print(i,b['element'][str(i)])
for i in (6903,6904,511070,511071,511078):
 a=get('SpEffectParam',i);print(i,{k:v for k,v in a.items() if v not in (1,-1,0,100,255,65535) and not k.startswith('dummy')})
for i in (2201,2202):print(i,str(get('BehaviorParam_PC',i))[:400])
for i in [*special]:
 print(i,[(k,v) for k,v in get('AtkParam_Pc',i).items() if re.search('^(is|disable|enable|atkOccurrence)',k) and v==1])



