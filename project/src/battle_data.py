exec(open('extract.py',encoding='utf8').read().split('site=Path')[0].replace(' print(k,d.row_size,len(params[k].rows[0].data))',''))
for f in Path('cache').glob('*.xml'):
 k={'BulletParam':'Bullet','AtkParam':'AtkParam_Pc','BehaviorParam':'BehaviorParam_PC'}.get(f.stem,f.stem)
 if k not in params:print('missing',k);continue
 defs[k]=paramdef.load(f)
 rows[k]={r.id:r.data for r in params[k].rows}
 assert len(next(iter(rows[k].values())))==defs[k].row_size,k
db=json.load(open('site/data.json',encoding='utf8'))
items=db['items']

import math,collections,unicodedata
def norm(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
def vals(r,keys):return [round(r.get(k,0),4) for k in keys.split()]
def read(n):return json.loads(Path('cache/'+n+'.json').read_text('utf8'))
atk=read('attacks')
atk['weapons']={norm(k):v for k,v in atk['weapons'].items()}
attr='physicsAttackPower magicAttackPower fireAttackPower thunderAttackPower darkAttackPower poizonAttackPower diseaseAttackPower bloodAttackPower freezeAttackPower sleepAttackPower madnessAttackPower curseAttackPower'
def payload(i):
 a=row('SpEffectParam',i)
 b=row('SpEffectParam',a.get('atkOccurrenceSpEffectId'))
 return [x+y for x,y in zip(vals(a,attr),vals(b,attr))]
def spell(i):
 magic=row('Magic',i)
 out={}
 effects=set()
 seen=set()
 def visit(v):
  if not v or v<=0 or v in seen:return
  seen.add(v);bullet=row('Bullet',v)
  if not bullet:return
  aid=bullet['atkId_Bullet'];a=row('AtkParam_Pc',aid)
  powers=vals(a,'atkPhys atkMag atkFire atkThun atkDark')
  if max(powers)>0:
   sig=(*powers,a['atkSuperArmor'],a['atkAttribute'])
   if sig not in out:out[sig]=[aid,powers,round(a['atkSuperArmor'],3),a['atkAttribute'],bullet['numShoot']]
  for x in range(5):
   for r in (a,bullet):
    s=r.get('spEffectId'+str(x),-1)
    if s>0:effects.add(s)
  for k in ['HitBulletID','intervalCreateBulletId']:visit(bullet[k])
 for j in range(1,33):
  v=magic.get('refId'+str(j))
  if v and v>0:
   if magic.get('refCategory'+str(j))==2:effects.add(v)
   elif magic.get('refCategory'+str(j))==0:
    a=row('AtkParam_Pc',v)
    powers=vals(a,'atkPhys atkMag atkFire atkThun atkDark')
    if max(powers)>0:out.setdefault((*powers,a['atkSuperArmor'],a['atkAttribute']),[v,powers,a['atkSuperArmor'],a['atkAttribute'],1])
    for x in range(5):
     if a.get('spEffectId'+str(x),0)>0:effects.add(a['spEffectId'+str(x)])
   else:visit(v)
 return list(out.values()),sorted(effects)
def detail(i):
 a=row('SpEffectParam',i)
 if not a:return {}
 r={}
 for k,label in [('effectEndurance','时长（秒）'),('staminaRecoverChangeSpeed','精力恢复速度'),('changeHpPoint','单次生命变化（反向值）'),('changeHpRate','生命变化 %（反向值）'),('changeMpRate','专注变化 %（反向值）'),('motionInterval','间隔（秒）')]:
  if a.get(k) not in (0,None,-1):r[label]=round(a[k],3)
 for k,label in [('maxHpRate','最大生命'),('maxMpRate','最大专注'),('maxStaminaRate','最大精力'),('equipWeightChangeRate','负重上限'),('saAttackPowerRate','削韧倍率'),('toughnessDamageCutRate','强韧承伤'),('artsConsumptionRate','战技消耗'),('soulRate','卢恩获取')]:
  if a.get(k,1)!=1:r[label]=f'{(a[k]-1)*100:+.2f}%'
 for j,x in enumerate(['Physics','Magic','Fire','Thunder','Dark']):
  for pre,lab in [('atkEnemyDmgCorrectRate_','伤害'),('defEnemyDmgCorrectRate_','承伤')]:
   v=a.get(pre+x,1)
   if v!=1:r['物魔火雷圣'[j]+lab]=f'{(v-1)*100:+.2f}%'
 for j,v in enumerate(payload(i)[5:]):
  if v:r[['毒','腐败','出血','冻伤','睡眠','发狂','咒死'][j]+'累积']=v
 return r
mount=[k for k in defs['EquipParamGem'].by_name if k.startswith('canMountWep_')]
classes=[1,3,5,7,9,11,13,14,15,16,17,19,21,23,24,25,27,28,29,31,35,37,39,41,50,51,53,55,56,57,59,61,65,67,69,87]
data={};S=collections.Counter()
for id,o in items.items():
 i=int(id[1:]);a=data[id]={}
 if o.get('w'):
  w=row('EquipParamWeapon',i);typ=w['wepType']
  a.update(typ=typ,motion=vals(w,'wepmotionCategory wepmotionOneHandId wepmotionBothHandId'),enh=[f for f in range(13) if row('EquipParamWeapon',i+100*f).get('isEnhance')],gem=w['gemMountType'])
  a['mv']=atk['weapons'].get(norm(o['en']))
  a['status']=[sum(payload(w['spEffectBehaviorId'+str(j)])[l] for j in range(3)) for l in range(5,12)]
  if a['mv']!=None:S['moves']+=1
 if o.get('spell'):
  a['segments'],ids=spell(i)
  if a['segments']:S[o['t']]+=1
  a['effects']={str(j):detail(j) for j in ids if detail(j)}
 if o['t']=='战灰':
  g=row('EquipParamGem',i)
  a.update(types=[v for v,k in zip(classes,mount) if g[k]],affs=[j for j in range(13) if g['configurableWepAttr%02d'%j]])
 if id.startswith('G') and not o.get('spell'):
  g=row('EquipParamGoods',i)
  if g.get('refCategory')==2:
   sp=g['refId_default'];a['values']=payload(sp)
   if 'Grease' in o['en'] and any(a['values']):a['grease']=True
   if o['t'] in ['灵药','道具'] or a.get('grease'):a['raw']=detail(sp)
 if id.startswith('A'):
  sp=row('EquipParamAccessory',i)['refId']
  child=row('SpEffectParam',sp).get('cycleOccurrenceSpEffectId')
  if child and child>0 and len(detail(child))>1:a['effects']={str(child):detail(child)}
 if o.get('spell'):
  for sp in ids:
   if row('SpEffectParam',sp).get('spCategory')==162:
    a['enchant']=payload(sp);a['duration']=eff(sp).get('effectEndurance')
 if not a:data.pop(id)
print(S)
for i in ['W2510000','G4710','G4620','G6000','G2001450','A8160']:print(i,str(data.get(i))[:245])
def num(s):
 try:return float(s.replace(',','').replace('%',''))
 except:return None
enemies=[]
npc={norm(en):names['zh']['NpcName'].get(i) for i,en in names['en']['NpcName'].items() if en}
qa=next(Path('../../work/handoff').rglob('enemy_ng_qa.csv'))
for r in list(csv.reader(qa.open(encoding='utf-8-sig')))[1:]:
 if len(r)<46 or not num(r[6]) or not num(r[2]) or not all(num(r[i])!=None for i in [9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25]):continue
 n=row('NpcParam',int(num(r[2])))
 sp=row('SpEffectParam',n.get('GameClearSpEffectID'))
 h=sp.get('maxHpRate');de=sp.get('physicsDiffenceRate')
 title=r[1];basic=norm(re.split(r' \[| \(',title)[0]);zh=npc.get(basic) or ''
 enemies.append(dict(n=title,z=zh,place=r[0],id=r[2],hp=num(r[6]),d=[num(x) for x in r[9:17]],cut=[num(x) for x in r[18:26]],res=r[27:34],poise=num(r[44]),delay=num(r[45]),ng=[round(h,5),round(de,5)] if h and de else None))
print('enemies',len(enemies),sum(bool(e['ng']) for e in enemies))
print([e['n'] for e in enemies if 'malenia' in e['n'].lower()][:4])
ng=[vals(row('ClearCountCorrectParam',i),'MaxHpRate PhysicsDefenseRate') for i in range(1,8)]
out=dict(items=data,moves=atk['movesets'],enemies=enemies,ng=ng)
Path('cache/local.json').write_text(json.dumps(out,ensure_ascii=False),'utf8')

