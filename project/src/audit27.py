exec(open('resolve27.py',encoding='utf-8-sig').read().split('out=[]')[0])
from reader27 import Reader27
import hashlib,functools
site=root/'RingDesk/site'
for f in ('battle.json','data.json'):
 assert (site/f).read_bytes()==Path('site',f).read_bytes()
b=json.loads((site/'battle.json').read_bytes())
sha=hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()
assert sha==b['localRules']['sha256']
reg={k:Reader27(params[k]) for k in defs}
seen=set();errors=[];counts=collections.Counter()
def val(k,i,f):
 x=reg[k](i,f)
 if (k,i,f) not in seen:
  seen.add((k,i,f))
  if f in defs[k].by_name:
   y=defs[k].get(rows[k][i],f)
   if x!=y:errors.append(['解析器',k,i,f,x,y])
 return x
def chk(label,k,i,f,x,eps=.000051):
 y=val(k,i,f);counts[label]+=1
 if abs(float(x)-y)>eps:errors.append([label,k,i,f,x,y])
for k,i,f,*l in tab('25历史规则字段快照'):chk('历史快照当前列',k,int(i),f,l[-1])
for key,o in items.items():
 i=int(key[1:]);k={'A':'EquipParamAccessory','P':'EquipParamProtector','W':'EquipParamWeapon'}.get(key[0])
 if k:chk('物品重量',k,i,'weight',o['weight'],.00501)
 if 'spell' in o:
  for f,x in zip('requirementIntellect requirementFaith requirementLuck mp stamina slotLength'.split(),o['spell']):chk('法术', 'Magic',i,f,x)
 if 'base' in o:
  for f,x in zip('attackBasePhysics attackBaseMagic attackBaseFire attackBaseThunder attackBaseDark'.split(),o['base']):chk('武器基础','EquipParamWeapon',i,f,x)
 if 'cuts' in o:
  for f,x in zip('neutral magic fire thunder dark blow slash thrust'.split(),o['cuts']):chk('防具','EquipParamProtector',i,f+'DamageCutRate',x)
 if o['t']=='战灰':
  for j,t in enumerate('HandToHand PerfumeBottle ThrustingShield ThrowingWeapon ReverseHandSword LightGreatsword GreatKatana BeastClaw'.split()):
   chk('DLC适配位','EquipParamGem',i,'canMountWep_'+t,int(88+j in b['items'][key]['types']))
A='AtkParam_Pc';S='SpEffectParam';P='EquipParamProtector';C='CharaInitParam';N='NpcParam'
for i,x in b['attackRules'].items():
 for f,y in zip('overwriteAttackElementCorrectId isAddBaseAtk isDisableBothHandsAtkBonus hitSourceType'.split(),x):chk('攻击开关',A,int(i),f,y)
for key,o in b['items'].items():
 if o.get('mv')==None:continue
 w=int(key[1:]);sa=val('EquipParamWeapon',w,'saWeaponDamage')
 for side in ['1h','2h']:
  for m in b['moves'][o['mv']][side]:
   if len(m)<7 or not m[6]:continue
   for aid,mv,st,*rest in m[6][1]:
    for ch,x in zip(('Phys','Mag','Fire','Thun','Dark'),mv):chk('动作倍率',A,aid,'atk'+ch+'Correction',x)
    calcsa=sa*val(A,aid,'atkSuperArmorCorrection')/100+val(A,aid,'atkSuperArmor')
    counts['动作削韧']+=1
    if abs(calcsa-st)>.00051:errors.append(['动作削韧',key,aid,m[0],st,calcsa])
def mult(k,i):return [val(k,i,f) for f in fields]
def spids(n):return [val(N,n,'spEffectID'+str(j)) for j in range(32) if val(N,n,'spEffectID'+str(j))>0]
records=[]
for cat,n,zh,en,place,ys,xs,_,num in tt:
 n=int(n);y=ast.literal_eval(ys);matches0=[];missing=set()
 paths=sorted({(m,k) for m,name,i,k in found if i==n})
 for sp in spids(n):
  if sp in reg[S].off:
   v=calc([mult(N,n),mult(S,sp)])
   if matches(v,y):matches0.append(['基础减伤与效果',sp,v])
 for k in sorted(set(k for _,k in paths)):
  if k not in reg[C].off:continue
  gear=[val(C,k,'equip_'+f) for f in ('Helm','Armer','Gaunt','Leg')]
  parts=[];details=[]
  for g0 in gear:
   if g0<0:continue
   g=g0
   if g not in reg[P].off:
    if g//100*100 in reg[P].off:g=g//100*100;details.append('按基础ID '+str(g))
    else:missing.add(g);continue
   parts.append(mult(P,g))
  tal=[val(C,k,'equip_Accessory0'+str(j)) for j in range(1,5)]
  factors=[]
  for tid in tal:
   if tid not in reg['EquipParamAccessory'].off:continue
   effect=val('EquipParamAccessory',tid,'refId')
   if effect not in reg[S].off:continue
   cut=[val(S,effect,'defPlayerDmgCorrectRate_'+t) for t in ['Physics']*4+['Magic','Fire','Thunder','Dark']]
   if any(x!=1 for x in cut):factors.append((str(tid)+'→'+str(effect),cut))
  for g in gear:
   if g in reg[P].off:
    ef=val(P,g,'residentSpEffectId')
    if ef in reg[S].off and any(x!=1 for x in mult(S,ef)):factors.append((str(g)+'→'+str(ef),mult(S,ef)))
  for ef in spids(n):
   if ef in reg[S].off and any(x!=1 for x in mult(S,ef)):factors.append((str(ef),mult(S,ef)))
  v=calc(parts+[q[1] for q in factors]) or [0]*8
  if matches(v,y):matches0.append(['防具及效果' if factors else '防具',k,gear,details,[z[0] for z in factors],v])
 status='未复现' if not matches0 else '缺防具行' if missing else '配置归属待核' if len(set(k for _,k in paths))>1 and len(matches0)<len(set(k for _,k in paths)) else '基础ID推算' if '按基础ID' in str(matches0) else '字段复现'
 records.append([status,n,zh,en,place,ys,paths,matches0,sorted(missing)])
print('cross',len(seen),counts,'errors',len(errors),collections.Counter(x[0] for x in errors),errors[:3])
print(collections.Counter(x[0] for x in records),[x[1] for x in records if x[0]=='未复现'][:20])
report('27敌人复核','判断 NPC 中文 记录 地区 社区减伤 地图与配置 复算证据 缺行'.split(),records)
report('27读值差异','类别 参数或装备 ID 字段 应用 复读'.split(),errors)
report('27核对范围','检查项 对照次数 差异次数'.split(),[[k,v,sum(r[0]==k for r in errors)] for k,v in counts.items()])
wmap={o['w']:int(k[1:]) for k,o in items.items() if o.get('w')}
attr=list(zip(['str','dex','int','fai','arc'],['Strength','Agility','Magic','Faith','Luck']))
chs=['Physics','Magic','Fire','Thunder','Dark']
for w in db['reg']['weapons']:
 i=wmap[w['key']]+100*max(w['affinityId'],0)
 for f in ['reinforceTypeId','attackElementCorrectId']:chk('质变索引','EquipParamWeapon',i,f,w[f])
 for j,ch in enumerate(chs):chk('质变基础','EquipParamWeapon',i,'attackBase'+ch,dict(w['attack']).get(j,0))
 for a,k in attr:
  chk('属性需求','EquipParamWeapon',i,'proper'+k,w['requirements'].get(a,0))
  chk('补正系数','EquipParamWeapon',i,'correct'+k,100*dict(w['attributeScaling']).get(a,0))
for typ,levels in db['reg']['reinforceTypes'].items():
 for lv,v in enumerate(levels):
  for j,ch in enumerate(chs):chk('强化面板','ReinforceParamWeapon',int(typ)+lv,ch.lower()+'AtkRate',v['attack'].get(str(j),1))
  for a,k in attr:chk('强化补正','ReinforceParamWeapon',int(typ)+lv,'correct'+k+'Rate',v['attributeScaling'].get(a,1))
print('additional',len(seen),sum(counts.values()),len(errors),collections.Counter(x[0] for x in errors),errors[:6])
report('27读值差异','类别 参数或装备 ID 字段 应用 复读'.split(),errors)
report('27核对范围','检查项 对照次数 差异次数'.split(),[[k,v,sum(r[0]==k for r in errors)] for k,v in counts.items()])
