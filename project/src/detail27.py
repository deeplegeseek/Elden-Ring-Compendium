exec(open('resolve27.py',encoding='utf-8-sig').read().split('print(collections')[0])
for r in out:
 if r[0]=='待核':
  k=r[7][0][1];tr=[get('CharaInitParam',k)['equip_Accessory0'+str(j)] for j in range(1,5)]
  eq=[i//100*100 for i in armor(k) if i>0]
  vals=calc([rates('EquipParamProtector',id) for id in eq])
  print(r[1],k,tr,[round((100-a)/(100-b),5) for a,b in zip(ast.literal_eval(r[5]),vals)],r[4])
print('missing',[(r[2],j) for r in out for m,k in r[7] if k in rows['CharaInitParam'] for j in armor(k) if j>=0 and j not in rows['EquipParamProtector']][:14])
print(collections.Counter(r[8][0][0] for r in out if r[8]))
print('multi',[(r[1],r[2]) for r in out if r[8] and r[9]][:10])
