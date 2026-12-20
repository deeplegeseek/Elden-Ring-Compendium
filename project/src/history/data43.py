exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
import csv
base=Path('history/base43/site')
b,db=[json.loads((base/(k+'.json')).read_bytes()) for k in ('battle','data')]
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
def write(k,h,q):
 with open('../3.11_'+k+'.csv','w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f);w.writerow(h);w.writerows(q)
def pick(a,keys):return [round(a[k],6)for k in keys.split()]
ng=b['cycle43']=[]
for i in range(1,8):
 r=get('ClearCountCorrectParam',i)
 assert pick(r,'MaxHpRate PhysicsDefenseRate')==b['ng'][i-1]
 ng.append(pick(r,'SuperArmorDamageRate PoisionResistRate DiseaseResistRate BloodResistRate FreezeResistRate SleepResistRate MadnessResistRate CurseResistRate'))
write('周目修正',['周目','削韧承伤','毒','腐败','出血','冻伤','睡眠','发狂','咒死'],[[i+2,*r]for i,r in enumerate(ng)])
def fx(i):return get('SpEffectParam',i)if i>0 else {}
for e in b['enemies']:
 a=get('NpcParam',int(e['id']))
 i=a.get('GameClearSpEffectID',-1);r=fx(i)
 if r and e['ng']:
  e['res43']=[i,*pick(r,'registPoizonChangeRate registDiseaseChangeRate registBloodChangeRate registFreezeChangeRate registSleepChangeRate registMadnessChangeRate registCurseChangeRate')]
 effects=[fx(r)for k,r in a.items()if k.startswith('spEffectID')and type(r)==int and r>0]
 e['burst43']=[round(math.prod(x.get(k,100)/100 for x in effects),5)for k in ('bloodDamageRate','freezeDamageRate')]
print('ng',ng[1],ng[-1],sum('res43'in x for x in b['enemies']),collections.Counter(str(x['burst43']) for x in b['enemies']).most_common(6))
b['resident43']={}
for k in ['A2190','A2210']:
 i=get('EquipParamAccessory',int(k[1:]))['residentSpEffectId1'];r=fx(i)
 b['resident43'][k]=[i,*pick(r,'magicSubCategoryChange1 physicsAttackRate atkEnemyDmgCorrectRate_Physics')]
b['fp43']=[round(fx(6190000)['artsConsumptionRate'],3),fx(511060)['effectEndurance']]
s=b['skills']['103'];special=b['skills']['1166'][2]
assert len(special)==7 and all(x in s[2]for x in special)
s[2]=[x for x in s[2] if x not in special]
types='poizon disease blood freeze sleep madness curse'.split()
def powers(r):
 return [r.get(k+'AttackPower',0) for k in types]
proc=b['proc43']={}
def effect(i):
 r=fx(i)
 if r and r['stateInfo'] in [2,5,6,260] and (r['changeHpRate']>0 or r['changeHpPoint']>0):
  proc[str(i)]=pick(r,'stateInfo changeHpRate changeHpPoint effectEndurance motionInterval')
for i in [6500,6600,6402,880,20000820,1703000,882,1756]:effect(i)
def candidates(o):
 res=[]
 for j in range(5):
  i=o.get('spEffectId'+str(j),-1);p=powers(fx(i))
  if any(p)and all(0<=x<9999 for x in p):
   effect(i);res.append((i,p))
 return res
wep=b['weaponProc43']={}
for k,o in db['items'].items():
 if not o.get('w'):continue
 for aff in range(13):
  w=get('EquipParamWeapon',int(k[1:])+aff*100)
  if not w:continue
  ids=[w.get('spEffectBehaviorId'+str(j),-1) for j in range(3)]
  for i in ids:
   effect(i)
   if str(i) in proc:
    for ch,p in enumerate(powers(fx(i))[:4]):
     if p>0:wep.setdefault(k,{}).setdefault(str(aff),{})[str(ch)]=i
bul=collections.defaultdict(dict)
for i in rows['Bullet']:
 r=get('Bullet',i);key=str(r['atkId_Bullet'])
 if key not in b['status42']:continue
 bul[key][str(i)]=candidates(r)
fixed=b['fixed42'];links=b['sources43']={};ambiguous=[];out=[]
for key in b['status42']:
 a=candidates(get('AtkParam_Pc',int(key)));q=bul[key]
 uniq={tuple((i,tuple(p))for i,p in v)for v in q.values()}
 if len(uniq)>1:ambiguous.append(key)
 if not a and not any(q.values()):continue
 def merge(u,v):
  vals=[0]*7;ids=[0]*7
  for i,p in u+v:
   for n,x in enumerate(p):
    if not x:continue
    if ids[n] and vals[n]==x and proc.get(str(ids[n]))==proc.get(str(i)):continue
    if ids[n] and ids[n]!=i:vals[n]=0;ids[n]=-1
    elif not ids[n]:vals[n]=x;ids[n]=i
  return [vals,ids]
 common=merge(a,next(iter(q.values()))if len(uniq)==1 else [])
 entry=links[key]={'base':common}
 if len(uniq)>1:entry['bullets']={i:merge(a,v) for i,v in q.items()}
 if any(common[0]):fixed[key]=common[0]
 else:fixed.pop(key,None)
 for bid,v in q.items()or [('',[])]:
  if v or a:out.append([key,bid,'/'.join(str(x[0])for x in a),'/'.join(str(x[0])for x in v),*merge(a,v)[0],'按弹号区分'if len(uniq)>1 else '双来源同值只计一次'if a and v else '一致'])
write('异常来源',['攻击ID','弹号','攻击效果ID','弹道效果ID','毒','腐败','出血','冻伤','睡眠','发狂','咒死','口径'],out)
print('fixed',len(fixed),'links',len(links),'ambiguous',len(ambiguous),'wep',len(wep))
for k in ('30300863','30300862','43610','44319','70300','72101','44000','44100'):print(k,str(links.get(k))[:115])
p=b['point39'];q=b['status42']
b['stats43']=[len(q),sum(v[0]!=100 for v in q.values()),sum(p[i]!=100 for i in q),sum(v[0]!=p[i]for i,v in q.items()),len(fixed),len(ambiguous)]
print(b['stats43'],wep.get('W9000000'))
write('异常补正',['攻击ID','常规百分比','byPoint百分比','是否不同'],[[i,v[0],p[i],int(v[0]!=p[i])]for i,v in q.items()])
for key,obj in [('battle',b),('data',db)]:
 obj['meta']['appVersion']='3.11.0'
 Path('site/'+key+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')

