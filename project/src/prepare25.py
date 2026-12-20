from pathlib import Path
p=Path('history25.py')
s=p.read_text('utf-8-sig')
s=s.replace('state={k:',"""W='EquipParamWeapon';H='BehaviorParam_PC';R='ReinforceParamWeapon'
keys.update((W,i,k) for i in [64500000,64520000,64530000,22000000,12520000] for k in ['behaviorVariationId','saWeaponDamage'])
keys.update((H,i,'refId') for i in [106400382,106402382,300000885])
keys.update((R,i,'baseAtkRate') for i in range(8600,8626))
keys.update((S,i,k) for i in range(511070,511082) for k in ['behaviorId','replaceSpEffectId','cycleOccurrenceSpEffectId'])
state={k:""").replace('if k not in [A,M,S]','if k not in [A,M,S,W,H,R]').replace("out.append([v,z", """if verdict=='其他版本吻合' and v=='1.12' and eq(history['11210015'][key],x):verdict='1.12系列后续规则吻合'
 if verdict=='同版规则支持版本变化' and float(n)!=float(x):verdict='旧值吻合含显示精度差'
 out.append([v,z""")
s=s.replace("print('missing',list(keys-set(state))[:10])","assert keys==set(state),keys-set(state)")
p.write_text(s,'utf8')
