exec(open('build24.py',encoding='utf-8-sig').read().split('def val(')[0])
k='ReinforceParamWeapon'
for h,s in [*old.items(),('now',rows)]:
 print(h,len(s[k][0]),len(s[k].get(8600,b'')),[i for i in sorted(s[k]) if 8500<=i<=8700][:4])
print([(k,v['n']) for k,v in items.items() if v.get('w') and any(w['key']==v['w'] and w['reinforceTypeId']==8600 for w in db['reg']['weapons'])][:20])
