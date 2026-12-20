exec(open('localmotion.py',encoding='utf-8-sig').read().split('cnt=')[0])
import csv
base=Path('history/base42/site')
b,db=[json.loads((base/(k+'.json')).read_bytes()) for k in ('battle','data')]
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['meta']['sha256']
ad=paramdef.load(Path('history/atk41.xml'))
radahn=False
skills=b['skills']
def reg(i):
 a=get('AtkParam_Pc',i);raw=ad.as_dict(rows['AtkParam_Pc'][i])
 b['tags41'][str(i)]=[raw['subCategory'+str(j)]for j in range(1,11) if raw['subCategory'+str(j)]>0]
 b['point39'][str(i)]=a['statusAilmentAtkPowerCorrectRate_byPoint']
 eff=[get('SpEffectParam',a['spEffectId'+str(j)])for j in range(5)]
 p=[v['accumuVal']for v in eff if v and v['stateInfo']==314]
 return [a['statusAilmentAtkPowerCorrectRate'],p[0] if len(p)==1 else None]
def attack(i):
 h=get('BehaviorParam_PC',i);assert h and h['refType']in (0,1)
 bid=h['refId']if h['refType']==1 else 0
 t=get('Bullet',bid) if bid else {}
 if bid and not t:return
 if t.get('atkId_Bullet')==5099999:bid=t['HitBulletID'];t=get('Bullet',bid)
 aid=t['atkId_Bullet']if bid else h['refId']
 a=get('AtkParam_Pc',aid)
 b['costs'][str(i)]=h['stamina']
 b['attackRules'][str(aid)]=vals(a,'overwriteAttackElementCorrectId isAddBaseAtk isDisableBothHandsAtkBonus hitSourceType')
 reg(aid)
 return [i,aid,vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection'),vals(a,'atkPhys atkMag atkFire atkThun atkDark'),a['atkAttribute'],a['atkSuperArmorCorrection'],a['atkSuperArmor'],bid,t.get('numShoot',1)]
for i in (1165,1166,5590,4990,8000):
 a=get('SwordArtsParam',i);key=a['textId'];name=names['zh']['ArtsName'][key]
 if i==8000:segs=[attack(606100100),attack(606100101)]
 else:
  segs=skills[str(key)][2]
  if i in (1165,1166):segs=[z for z in segs if z[0]//1000=={1165:301810,1166:301811}[i]]
 assert segs
 skills[str(i)]=[name,vals(a,'useMagicPoint_L2 useMagicPoint_R1 useMagicPoint_R2 useMagicPoint_L1'),segs,False]
 print(i,name,len(segs),segs[0][:4])
for k in ('W50540000','W50550000'):
 v=get('EquipParamWeapon',int(k[1:]))['behaviorVariationId']
 for id in ('400','401','402','404','405','406'):
  js=sorted({z[0]%1000 for z in skills[id][2] if z[0]//1000==105000})
  z=[attack(100000000+1000*v+j) for j in js if get('BehaviorParam_PC',100000000+1000*v+j)]
  z=[a for a in z if a and (any(a[2]) or any(a[3]))]
  if z:b['arrows41'][id][k]=[db['items'][k]['base'],z];skills[id][2].extend(z)
print('arrows',[len(v)for v in b['arrows41'].values()])
# Re-resolve the left weapon using the katana animation judge, not the paired dagger judge.
wak=b['wak42']={};w=get('EquipParamWeapon',1100000)
for key,t in b['items']['W9000000']['dual39'].items():
 v=copy.deepcopy(t)
 for j,z in enumerate(v[1]):
  if v[2][j]!='L':continue
  a=resolve(w,dict(judge=z[4],start=z[5],end=z[6]))
  assert a and not any(a[-1])
  v[1][j]=a[:7];rate,pt=reg(a[0]);v[3][j]=pt;v[4][j]=rate
 wak[key]=v
print('wak',len(wak))
status=b['status42']={}
for i in list(b['tags41']):
 if int(i)in rows['AtkParam_Pc']:status[i]=reg(int(i))
b['crest42']=get('SpEffectParam',360200)['artsConsumptionRate']
for id in ['227','228']:
 u=b['buffs41'][id];assert u['value']==30 and u['status']==60
print('status',len(status),sum(bool(v[1])for v in status.values()))
fx=b['fx41'];extra=b['categories42']={}
for k in ['A2150','A2190','A2210','A2220','A3090','A8030','A8070','A8110','A8150','A8170','A8180','A1230','A1231']:
 i=db['items'][k]['numbers30'][0][2];v=get('SpEffectParam',i)
 post=v['atkEnemyDmgCorrectRate_Physics']!=1
 rates=[v['atkEnemyDmgCorrectRate_'+e]if post else v[e.lower()+'AttackRate'] for e in ['Physics','Magic','Fire','Thunder','Dark']]
 assert len(set(rates))==1,(k,rates)
 extra[k]=[r for j,r in v.items()if j.startswith('magicSubCategoryChange')and r>0]
 fx[k]=[extra[k][0],round(rates[0],5),post,i]
for v in b['ammo29'].values():status[str(v[3][0])]=reg(v[3][0])
for o in b['items'].values():
 for z in o.get('segments',[]):status[str(z[0])]=reg(z[0])
flat=b['fixed42']={}
for i in status:
 a=get('AtkParam_Pc',int(i))
 eff=[get('SpEffectParam',a['spEffectId'+str(j)])for j in range(5)]
 amounts=[[v.get(k+'AttackPower',0)for k in ('poizon','disease','blood','freeze','sleep','madness','curse')]for v in eff if v]
 amounts=[a for a in amounts if any(x>0 for x in a)and all(0<=x<9999 for x in a)]
 if len(amounts)==1:flat[i]=amounts[0]
print('fixed',len(flat),'tags',len(status),'arrow',b['tags41']['5000300'])
with open('../3.10_护符适用类别.csv','w',encoding='utf-8-sig',newline='')as file:
 wr=csv.writer(file);wr.writerow(['装备','名称','本机效果','适用类别（0为条件）','倍率','匹配攻击编号数'])
 for k,(cat,m,post,id)in fx.items():
  tags=extra.get(k,[cat]);wr.writerow([k,db['items'][k]['n'],id,tags,m,sum(bool(set(tags)&set(q))for q in b['tags41'].values())])
for key,obj in [('battle',b),('data',db)]:
 obj['meta']['appVersion']='3.10.0'
 Path('site/'+key+'.json').write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')),'utf8')

