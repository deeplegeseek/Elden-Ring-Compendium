exec(open('probe26.py',encoding='utf-8-sig').read().split('for i in (11101600')[0])
b=json.loads(Path('history/release24.json').read_bytes())
def cuts(a):return [round(100*(1-a[k+'DamageCutRate']),4) for k in 'neutral blow slash thrust magic fire thunder dark'.split()]
dif=[];miss=[];numbers=collections.Counter()
for e in b['enemies']:
 a=get('NpcParam',int(e['id']))
 if not a:miss.append(e);continue
 rates=cuts(a)
 if rates!=e['cut']:dif.append((e['id'],e['n'],e['cut'],rates));numbers[tuple(round(x-y,2) for x,y in zip(rates,e['cut']))]+=1
print(len(dif),len(miss),numbers.most_common(4))
for x in dif[:7]:print(x)
print({k:v for k,v in get('NpcParam',21300014).items() if 'def' in k.lower() or 'tough' in k.lower()})
for i in (11101600,11101700):
 a=get('Bullet',i);print(i,vals(a,'hitRadius hitRadiusMax life spreadTime'),get('AtkParam_Pc',i)['atkSuperArmor'])
for id in (2203,2204):
 a=get('BehaviorParam_PC',id);print(id,a['refId'],a['refType'],str(get('AtkParam_Pc',a['refId']))[:70])

