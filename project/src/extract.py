from pathlib import Path
import sys,os,json,re,csv
root=Path(os.environ['LOCALAPPDATA'])/'EldenLoot'
engine=root/'loot_checker_data/engine'
sys.path.insert(0,str(engine/'tools'))
from erlib import param,paramdef,fmg,oodle,modfiles
from erlib.dvdbnd import DvdBnd
game=Path(r'D:\Steam\steamapps\common\ELDEN RING\Game')
params=param.load_params(str(game/'regulation.bin'))
dvd=DvdBnd(str(game),cache_dir=str(engine/'cache'),verbose=False)
helper=oodle.make_helper(str(game))
names={}
for loc,folder in [('en','engus'),('zh','zhocn')]:
 tables=names[loc]={}
 for file in ['item.msgbnd.dcx','item_dlc02.msgbnd.dcx']:
  for k,v in fmg.load_msgbnd(modfiles.read(dvd,None,f'/msg/{folder}/{file}'),oodle=helper).items():
   tables.setdefault(k.split('_dlc')[0],{}).update(v)
defs={}
for f in Path('defs').glob('*.xml'):
 k=f.stem
 d=defs[k]=paramdef.load(f)
 print(k,d.row_size,len(params[k].rows[0].data))
rows={k:{r.id:r.data for r in params[k].rows} for k in defs}
def row(k,id):return defs[k].as_dict(rows[k].get(id,b''))
def eff(i):return {k:round(v,4) for k,v in row('SpEffectParam',i).items() if isinstance(v,(int,float)) and v not in [0,1,-1,100] and not k.startswith('pad')}
site=Path('site')
work=Path('../../work')
reg=json.loads((work/'regulation-vanilla-v1.17.json').read_text('utf8'))
def norm(x):return re.sub('[^a-z0-9]','',x.lower().replace('’',"'"))
weps={norm(w['weaponName']) for w in reg['weapons']}
pose={norm(r[1]):[r[i].strip() for i in [2,8,10,16,17,18,19,25,27,33,34,35]] for r in list(csv.reader(next((work/'handoff').rglob('posture-moves.csv')).open(encoding='utf-8-sig')))[1:] if len(r)>35}
cats=['Weapon','Protector','Accessory','Goods','Gem']
items={}
def pick(a,keys):return [round(a.get(i,0),4) for i in keys.split()]
def rates(i):
 a=row('SpEffectParam',i)
 if not a:return {}
 out={}
 for k in ('maxHpRate maxMpRate maxStaminaRate equipWeightChangeRate toughnessDamageCutRate saAttackPowerRate').split():
  if a[k]!=1:out[k]=round(a[k],4)
 for k in ('effectEndurance staminaRecoverChangeSpeed').split():
  if a[k]>0:out[k]=round(a[k],2)
 for j,x in enumerate('LifeForce Willpower Endure Strength Dexterity Magic Faith Luck'.split()):
  v=a['add'+x+'Status']
  if v:out['s'+str(j)]=v
 for j,x in enumerate('Physics Magic Fire Thunder Dark'.split()):
  for key,fields in [('atk',['atkEnemyDmgCorrectRate_'+x,x.lower()+'AttackRate']),('def',['defEnemyDmgCorrectRate_'+x,('neutral' if not j else x.lower())+'DamageCutRate'])]:
   v=1
   for field in fields:v*=a.get(field,1)
   if abs(v-1)>.00001:out[key+str(j)]=round(v,4)
 return out
def txt(locale,k,i):
 s=names[locale].get(k,{}).get(i,'').strip()
 return '' if not s or s.startswith(('%','[ERROR','<')) else s
for c in cats:
 p='EquipParam'+c
 for i in rows[p]:
  n=txt('zh',c+'Name',i)
  en=txt('en',c+'Name',i)
  if not n or not en or '未使用' in n or '[ERROR' in en or 'DUMMY' in en.upper() or 'DEBUG' in en.upper():continue
  a=row(p,i);t={'Weapon':'武器','Protector':'防具','Accessory':'护符','Gem':'战灰','Goods':'道具'}[c]
  key=('J' if c=='Gem' else c[0])+str(i)
  obj=dict(id=key,n=n,en=en,desc=txt('zh',c+'Caption',i),info=txt('zh',c+'Info',i),weight=round(a.get('weight',0),2))
  if c=='Weapon':
   if i%10000:continue
   if norm(en) in weps:obj['w']=norm(en)
   elif i>=50000000:t='弹药'
   obj['art']=txt('zh','ArtsName',a['swordArtsParamId'])
   obj['guard']=pick(a,'physGuardCutRate magGuardCutRate fireGuardCutRate thunGuardCutRate darkGuardCutRate staminaGuardDef')
   obj['base']=pick(a,'attackBasePhysics attackBaseMagic attackBaseFire attackBaseThunder attackBaseDark')
   if norm(en) in pose:obj['pose']=pose[norm(en)]
  if c=='Protector':
   if a['protectorCategory']>3:continue
   obj.update(slot=a['protectorCategory'],poise=round(a['toughnessCorrectRate']*1000,2),cuts=pick(a,'neutralDamageCutRate magicDamageCutRate fireDamageCutRate thunderDamageCutRate darkDamageCutRate blowDamageCutRate slashDamageCutRate thrustDamageCutRate'),res=pick(a,'resistPoison resistDisease resistBlood resistFreeze resistSleep resistMadness resistCurse'))
   obj['effect']=rates(a['residentSpEffectId'])
  if c=='Accessory':
   if i<1000:continue
   sp=row('SpEffectParam',a['refId'])
   obj.update(group=a['accessoryGroup'],effect=rates(sp['cycleOccurrenceSpEffectId'] if i in (2160,2170) else a['refId']))
   more={}
   for k,label in zip('Poison Disease Blood Freeze Sleep Madness Curse'.split(),'毒 腐败 出血 冻伤 睡眠 发狂 咒死'.split()):
    val=sp.get('change'+k+'ResistPoint',0)
    if val:more[label+'抗性']=val
   for k,label in [('changeMagicSlot','记忆空格'),('dexterityCancelSystemOnlyAddDexterity','施法虚拟灵巧')]:
    if sp.get(k):more[label]=sp[k]
   for k,label in [('soulRate','获取卢恩'),('extendLifeRate','法术持续'),('changeHpEstusFlaskCorrectRate','红瓶恢复'),('changeMpEstusFlaskCorrectRate','蓝瓶恢复'),('artsConsumptionRate','战技消耗')]:
    if sp.get(k,1)!=1:more[label]=f"{round((sp[k]-1)*100):+}%"
   if more:obj['extra']=more
  if c=='Goods':
   g=a['goodsType']
   t={5:'魔法',17:'魔法',16:'祷告',18:'祷告',8:'骨灰',7:'骨灰',14:'强化材料',2:'制作材料',3:'追忆',15:'大卢恩'}.get(g,t)
   if g in [7,8] and re.search(r'\+\d+$',en):continue
   if 11000<=i<11100 or 2011000<=i<2011100:t='灵药'
   if t in ('魔法','祷告') and i in rows['Magic']:obj['spell']=pick(row('Magic',i),'requirementIntellect requirementFaith requirementLuck mp stamina slotLength')
   if i in (6600,6050):obj['effect']=rates(1660000 if i==6600 else 1605000)
   elif a['refCategory']==2 and t in ['灵药','道具']:obj['effect']=rates(a['refId_default'])
  if not obj['desc'] and not obj['info'] and not obj.get('w'):continue
  obj['t']=t;items[key]=obj
# Exact names only. No fuzzy association for map destinations.
from collections import defaultdict,Counter
idx=defaultdict(list)
for o in items.values():idx[norm(o['en'])].append(o)
config=Path(os.environ['RING_MAP_RESEARCH'])
for l in 'ABCD':
 for m in json.loads((config/f'current-config{l}.json').read_text('utf8'))['config']['markers']:
  title=(m.get('popup') or {}).get('title','') or m.get('tooltip','')
  matches=idx.get(norm(re.sub(r'\s+[x×]\s*\d+$','',title)),[])
  if len(matches)==1:matches[0].setdefault('loc',[]).append([l,str(m['uid']),title])
tr=json.loads((root/'atlas/coords.json').read_text())
lotDef=paramdef.load(engine/'data/paramdefs/ItemLotParam.xml')
lots={r.id:r.data for r in params['ItemLotParam_map'].rows}
for m in json.loads((engine/'data/items.json').read_text('utf8'))['markers']:
 matches=idx.get(norm(m['names'].get('en','')),[])
 lot=lots.get(m['lot'])
 o=None
 if lot:
  for slot in range(1,9):
   code=lotDef.get(lot,f'lotItemCategory{slot:02d}')
   iid=lotDef.get(lot,f'lotItemId{slot:02d}')
   if code in range(1,6) and iid:
    entry=items.get('G WPAJ'.replace(' ','')[code-1]+str(iid))
    if entry and norm(entry['en'])==norm(m['names']['en']):o=entry;break
 if not o:
  if len(matches)!=1:continue
  o=matches[0]
 k='C' if m['map'].startswith('m11_05') else {'M00':'A','M01':'B','M10':'D','M11':'D'}[m['master']]
 scale,u,v=tr['B2' if k=='B' and m['px']+m['py']>=9120 else k]
 o.setdefault('fixed',[]).append([k,m['lot'],m['map'],m['h'],round(m['px']*scale*2+8*u),round(m['py']*scale*2+8*v)])
for w in reg['weapons']:w['key']=norm(w['weaponName'])
stats=[pick(row('CharaInitParam',i),'baseVit baseWil baseEnd baseStr baseDex baseMag baseFai baseLuc') for i in range(3000,3010)]
curves=[list(row('CalcCorrectGraph',i).values())[:15] for i in [100,101,104,220]]
payload=dict(items=items,stats=stats,curves=curves,reg=reg)
(site/'data.json').write_text(json.dumps(payload,separators=(',',':'),ensure_ascii=False),'utf8')
print(Counter(o['t'] for o in items.values()),'sim',sum('w' in o for o in items.values()),'posture',sum('pose' in o for o in items.values()),'loc',sum(bool(o.get('fixed') or o.get('loc')) for o in items.values()))
print('missing',list(weps-{o.get('w') for o in items.values()})[:20])
for k in ['W9000000','W4000000','G6600','A1051','A8040','G11026']:print(k,str(items.get(k,{}).get('loc'))[:100],items.get(k,{}).get('effect'))

