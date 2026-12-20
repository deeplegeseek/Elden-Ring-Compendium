exec(open('probe27.py',encoding='utf-8-sig').read().split('for id in [33501920')[0])
import math,ast
tt=tab('仅争议项_敌人减伤')
fields=[k+'DamageCutRate' for k in 'neutral blow slash thrust magic fire thunder dark'.split()]
def rates(k,i):
 a=get(k,i)
 return [a[f] for f in fields]
def calc(arr):return [round((1-math.prod(x))*100,3) for x in zip(*arr)]
def armor(i):return [get('CharaInitParam',i)['equip_'+f] for f in ['Helm','Armer','Gaunt','Leg']]
def ar(i):return calc([rates('EquipParamProtector',n) for n in armor(i) if n in rows['EquipParamProtector']])
def matches(x,y):return len(x)==8 and max(abs(a-b) for a,b in zip(x,y))<.0011
idx=collections.defaultdict(list)
for i in rows['CharaInitParam']:
 a=ar(i)
 if a:idx[tuple(round(x,2) for x in a)].append(i)
hits=collections.Counter()
for r in tt:
 if len(r[1])!=9:continue
 i=int(r[1])//1000%100000;y=ast.literal_eval(r[5]);choices=idx[tuple(round(x,2) for x in y)]
 hits['direct' if i in choices else 'other' if choices else 'missing']+=1
 if sum(hits.values())<=12:print(i,r[2],ar(i)[:2] if i in rows['CharaInitParam'] else '-',y[:2],choices[:6])
print(hits)
