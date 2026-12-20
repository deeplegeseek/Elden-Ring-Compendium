from pathlib import Path
# Reuse the 3.12 loader, resolve graph edges in addition to impact bullets.
src=Path('history/data44.py').read_text('utf-8-sig')
exec(src[:src.index('out=b')].replace('base44','base46'))
prior=b['goods44'];out=b['goods44']={}
def effect(i):return get('SpEffectParam',i) if i>0 else {}
extra=[380,450,2000380,3030,3050,3051,3060,3070,2000660,2000670,2000680,2000690,2000700,2000710,2000740,2000760]
extra=[1760,3000,3010,3011,3080,3510,3580,2001700,2001710,2002030,2003001,2003130,2003140,2003150,2003160,2003180,2003190,2003200,2020027]
def graph45(i):
 q=[i];graph={}
 while q:
  j=q.pop(0)
  if j<=0 or j in graph:continue
  x=get('Bullet',j)
  if not x:continue
  graph[j]={k:round(x[k],4)for k in 'atkId_Bullet HitBulletID intervalCreateBulletId life numShoot shootAngle shootAngleInterval dmgHitRecordLifeTime intervalCreateTimeMin intervalCreateTimeMax intervalCreateWaitTime shootInterval hitRadius hitRadiusMax dist'.split()}
  q.extend([x['HitBulletID'],x['intervalCreateBulletId']])
 return graph
for i in [int(k[1:])for k in prior]+extra:
 key='G'+str(i)
 g=get('EquipParamGoods',i);wid=g['refVirtualWepId']
 w=get('EquipParamWeapon',wid)if wid>0 else {}
 corr=get('AttackElementCorrectParam',w['attackElementCorrectId']) if w else {}
 graph=graph45(g['refId_default']);hits=[]
 for bid in graph:
  q=get('Bullet',bid)
  aid=q['atkId_Bullet'];a=get('AtkParam_Pc',max(0,aid))
  if not a:continue
  vec=[a['atk'+v] for v in ['Phys','Mag','Fire','Thun','Dark']]
  powers=[0]*7;ids=[0]*7;oil=0
  for r in [a,q]:
   for n in range(5):
    sid=r['spEffectId'+str(n)];s=effect(sid)
    if sid in [420,20500380]:oil=sid
    for h,v in enumerate(['poizon','disease','blood','freeze','sleep','madness','curse']):
     value=s.get(v+'AttackPower',0)
     if 0<value<9999:
      powers[h]=value;ids[h]=sid
      if s['stateInfo'] in (2,5,6,260) and (s['changeHpRate']>0 or s['changeHpPoint']>0):
       b['proc43'][str(sid)]=[s[l] for l in 'stateInfo changeHpRate changeHpPoint effectEndurance motionInterval'.split()]
  if not any(vec+powers) and not oil:continue
  scales=[]
  for v in ['Physics','Magic','Fire','Thunder','Dark']:
   scale=[]
   for h,l in enumerate(['Strength','Dexterity','Magic','Faith','Luck']):
    if not corr.get('is'+l+'Correct_by'+v):continue
    raw=corr['overwrite'+l+'CorrectRate_by'+v]
    coef=w['correct'+('Agility' if h==1 else l)] if raw==-1 else raw
    if coef:scale.append([h+3,coef/100,w['correctType_'+v]])
   scales.append(scale)
  cats=[a['subCategory1'],a['subCategory2']]
  hits.append(dict(id=aid,bullet=bid,vec=vec,sa=round(a['atkSuperArmor'],3),type=[2,1,3,0][min(3,a['atkAttribute'])],cats=cats,scales=scales,source=[powers,ids],fp=max(0,g['consumeMP']),virtual=wid,oil=oil))
 assert hits,key
 hits.sort(key=lambda h:(bool(h['oil']),any(h['source'][0]),h['bullet']==prior.get(key,{}).get('bullet'),sum(h['vec']),h['sa']),reverse=True)
 unique={}
 for h in hits:unique.setdefault(str([h[k]for k in ['vec','sa','type','cats','source','oil']]),h)
 head,*alts=unique.values()
 out[key]=dict(head,alts=alts,graph=graph)
 if key not in prior:print(key,db['items'][key]['n'],[(v['bullet'],sum(v['vec']),sum(v['source'][0])) for v in unique.values()])
for key in ['G340','G470','G2000340']:assert out[key]['source'][0][2]==70
for k in ['A8110','A2190','A2210']:
 row=b['fx41'][k];s=effect(row[3])
 assert row[0]==s['magicSubCategoryChange1'] and row[1]==round(s['atkEnemyDmgCorrectRate_Physics']if row[2]else s['physicsAttackRate'],3)
 if k in b['main44']:assert row[:2]==b['main44'][k]
b['oil45']={i:[round(effect(i)['fireDamageCutRate'],3),effect(i)['effectEndurance']] for i in [420,20500380]}
assert all(round(effect(880)[k+'DamageCutRate'],2)==1.2 for k in ['slash','blow','thrust','neutral','magic','fire','thunder','dark'])
b['inherit45']={k:{'weapon':{'apply':True,'consume':True},'skill':{'apply':False,'consume':False,'pending':True}} for k in ['600','601']}
w=get('EquipParamWeapon',1100000);radahn=False
b['pair45']={'W1100000':dict(model='W9000000',moves=copy.deepcopy(b['wak42']))}
for key,v in b['pair45']['W1100000']['moves'].items():
 for j,z in enumerate(v[1]):
  a=resolve(w,dict(judge=z[4],start=z[5],end=z[6]))
  assert a and not any(a[-1]),(key,z)
  v[1][j]=a[:7];r=get('AtkParam_Pc',a[0]);v[4][j]=r['statusAilmentAtkPowerCorrectRate']
  pts=[effect(r['spEffectId'+str(i)])for i in range(5)]
  pts=[u['accumuVal'] for u in pts if u and u['stateInfo']==314]
  v[3][j]=pts[0]if len(pts)==1 else None
  b['point39'][str(a[0])]=r['statusAilmentAtkPowerCorrectRate_byPoint']
wheel=b['skills']['1039']
wheel[2]=[z for z in wheel[2] if z[0]//1000==302309 and z[0] in range(302309900,302309908)]
assert len(wheel[2])==8 and all(112 in b['tags41'][str(z[1])] and 106 not in b['tags41'][str(z[1])] for z in wheel[2])
b['noFP25']['1039']=[z[0]for z in wheel[2] if z[0]>=302309904]
assert out['G380']['oil']==420
for k,g in out.items():
 for v in [g]+g['alts']:
  for scale in v['scales']:
   for _,_,idx in scale:
    if str(idx) not in db['reg']['calcCorrectGraphs']:
     r=get('CalcCorrectGraph',idx)
     db['reg']['calcCorrectGraphs'][str(idx)]=[dict(maxVal=r['stageMaxVal'+n],maxGrowVal=r['stageMaxGrowVal'+n]/100,adjPt=r['adjPt_maxGrowVal'+n])for n in '01234']
for k in ['A2190','A2210']:
 row=b['fx41'][k];s=effect(row[3])
 b['categories42'][k]=[s['magicSubCategoryChange'+str(i)] for i in range(1,4) if s['magicSubCategoryChange'+str(i)]>0]
 b['main44'][k]=row[:2]
assert all(119 not in out[k]['cats'] for k in ['G1830','G1831','G1840','G1841'])
for name,d in [('data',db),('battle',b)]:
 d['meta'].update(appVersion='3.14.0',generated=date.today().isoformat())
 Path('site/'+name+'.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')

