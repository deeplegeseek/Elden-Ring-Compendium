exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
from erlib import regulation
assert regulation.load(str(game/'regulation.bin'))[24:32]==b'11730034'
snap=d/'release22.json'
if not snap.exists():snap.write_bytes(Path('site/battle.json').read_bytes())
b=json.loads(snap.read_bytes())
get=functools.lru_cache(None)(row)
read=lambda k:json.loads((d/(k+'.json')).read_bytes())
v=read('ver1.17.2')
artname={int(i):names['en']['ArtsName'].get(int(i)) for i in b['skills']}
lookup=sorted([(norm(n),i) for i,n in artname.items() if n],key=lambda z:-len(z[0]))
def keyname(n):return norm(re.sub(r'^(?:\[[^]]+\]\s*)+','',n))
def artids(n):
 name=keyname(n)
 target=next((k for k,i in lookup if name.startswith(k)),None)
 return [i for k,i in lookup if k==target]
m=collections.defaultdict(list)
for r in v['Ashes']:m[r['id']].append(r['Name'])
def animids(rows):
 return {i for z in rows for n in m[z[1]] for i in artids(n)}
groups=collections.defaultdict(set)
for anim,z in b['dlcEvents'].items():groups[anim[:4]].update(animids(z))
def bulletchain(i,seen=()):
 if i in seen or not i or i<0:return
 q=get('Bullet',i)
 if not q:return
 yield i,q['atkId_Bullet'],q['numShoot']
 for key in ['HitBulletID','intervalCreateBulletId']:yield from bulletchain(q[key],seen+(i,))
def skillrows(i):
 h=get('BehaviorParam_PC',i)
 if not h:return
 seq=[(0,h['refId'],1)] if h['refType']==0 else bulletchain(h['refId']) if h['refType']==1 else []
 for bullet,aid,n in seq:
  a=get('AtkParam_Pc',aid)
  if not a:continue
  mv=vals(a,'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection')
  base=vals(a,'atkPhys atkMag atkFire atkThun atkDark')
  if not (any(mv) or any(base) or a['atkSuperArmor'] or a['atkSuperArmorCorrection']):continue
  yield [i,aid,mv,base,a['atkAttribute'],round(a['atkSuperArmorCorrection'],3),round(a['atkSuperArmor'],3),bullet,n]

def report(filename,header,data):
 with open('../'+filename+'.tsv','w',encoding='utf-8-sig',newline='') as f:
  t=csv.writer(f,delimiter='\t');t.writerow(header);t.writerows(data)
def splitnums(s):return [float(t) for t in re.findall('[0-9]+[.]?[0-9]*',s)]
branches=[]
for k,x in b['items'].items():
 if x.get('mv')==None:continue
 for g in ['1h','2h']:
  for u in b['moves'][x['mv']][g]:
   if '分支待核' not in u[6][2]:continue
   anim,ss,note,chain,alts,trace=u[6]
   key=g+' '+u[0]
   mv,sa,ty=[next(r for r in v[tab] if r['Weapon']==items[k]['en'])[key] for tab in ['Motion','Poise','Physical']]
   local=[s[2] for s in ss]
   diff=u[1]!=splitnums(mv) or local!=splitnums(sa)
   label='同版外表有差异 · 采用本机动画判定' if diff else '倍率与削韧同版一致'
   if u[0]=='Running R2':label+=' · 早段普通与后段突刺分开试算'
   u[6][2]=label
   u[6].append([mv,sa,ty])
   branches.append([items[k]['n'],key,anim,[s[4] for s in ss],[s[0] for s in ss],mv,u[1],sa,local,ty,[s[3] for s in ss],label])
assert len(branches)==17
report('17项分支核验','武器 动作 动画 本机判定 本机攻击ID 外表倍率 本机倍率 外表削韧 本机削韧 外表物理 本机物理 结论'.split(),branches)
b['localRules'].update(count=13021,inferred=0,branches=17)
choices={'a861':4010,'a914':5130,'a915':5140,'a934':5330,'a953':5450,'a961':5510,'a965':5250,'a966':5290}
mapping={};dlcreport=[];extra=collections.defaultdict(list)
for anim,z in b['dlcEvents'].items():
 g=anim[:4];pick=choices.get(g,next(iter(groups[g])))
 variation={'a861':0,'a934':2420,'a953':0,'a961':2210}.get(g)
 use=[a for a in z if variation is None or a[0]//1000%10000==variation]
 if not use:print('NO',anim);continue
 b['dlcEvents'][anim]=use
 direct=animids(use)
 reason='同组推定' if not direct else '同名或共用判定，按武器区分' if g in choices else '攻击编号对应'
 cn=b['skills'][str(pick)][0]
 mapping[anim]=[pick,cn,reason]
 dlcreport.append([anim,pick,cn,artname[pick],reason,sorted({a[0] for a in use}),sorted({a[1] for a in use}),' / '.join(sorted(set(n for a in use for n in m[a[1]])))])
 for a in use:
  if a[1]!=304:extra[pick].append(a[:9])
print('mapped',len(mapping),len({t[0] for t in mapping.values()}),collections.Counter(t[2] for t in mapping.values()))
b['eventNames']=mapping
report('DLC战技名称映射','动画 战技ID 本机名 英文 对应方式 行为ID 攻击ID 外表行名'.split(),dlcreport)
# Add DLC rows which are outside the usual skill animations, by exact attack reference.
more=collections.defaultdict(set)
for r in v['Ashes']:
 arts=artids(r['Name'])
 if len(arts)==1 and not b['skills'][str(arts[0])][2]:more[r['id']].add(arts[0])
for i in rows['BehaviorParam_PC']:
 if i<100000000:continue
 for z in skillrows(i):
  for art in more.get(z[1],[]):
   if art not in {a[0] for a in mapping.values()} and art!=5510:extra[art].append(z)
for art,ss in extra.items():
 skill=b['skills'][str(art)]
 seen=set()
 combined=[]
 for z in skill[2]+ss:
  key=tuple(z[:2])
  if key not in seen:combined.append(z);seen.add(key)
 skill[2]=combined
print('skills',sum(bool(a[2]) for a in b['skills'].values()),[(i,en) for i,en in artname.items() if i>=2000 and not b['skills'][str(i)][2]])
b['costs']={z[0]:get('BehaviorParam_PC',z[0])['stamina'] for v0 in b['skills'].values() for z in v0[2]}
k='AttackElementCorrectParam';defs[k]=paramdef.load(d/(k+'.xml'));rows[k]={r.id:r.data for r in params[k].rows}
assert len(rows[k][0])==defs[k].row_size
ch='Physics Magic Fire Thunder Dark'.split()
stat='Strength Dexterity Magic Faith Luck'.split()
b['element']={}
for idx in rows[k]:
 w=get(k,idx)
 b['element'][idx]=[[[j,w['overwrite'+name+'CorrectRate_by'+c],w['Influence'+name+'CorrectRate_by'+c]] for j,name in enumerate(stat) if w['is'+name+'Correct_by'+c]] for c in ch]
b['baseRates']={}
for k,levels in db['reg']['reinforceTypes'].items():
 rates=[round(get('ReinforceParamWeapon',int(k)+j)['baseAtkRate'],5) for j in range(len(levels))]
 b['baseRates'][k]=rates
print('rates',collections.Counter((len(v),v[-1]) for v in b['baseRates'].values()).most_common(6))
b['attackRules']={}
for z in [s for skill in b['skills'].values() for s in skill[2]]+[s for group in b['dlcEvents'].values() for s in group]:
 a=get('AtkParam_Pc',z[1])
 b['attackRules'][z[1]]=vals(a,'overwriteAttackElementCorrectId isAddBaseAtk isDisableBothHandsAtkBonus hitSourceType')
print('rules',len(b['attackRules']),set(a[0] for a in b['attackRules'].values())-set(b['element']))
print('scaling',collections.Counter(tuple(b['attackRules'][z[1]][1:]) for t in b['skills'].values() for z in t[2] if any(z[3])).most_common(10))

def value(a):
 try:return round(float(a),4)
 except:return None
summary=[];contrasts=[];diffs=collections.defaultdict(list)
spec={'Ashes':dict(zip(['Phys MV','Magic MV','Fire MV','Ltng MV','Holy MV','Poise Dmg MV','AtkPhys','AtkMag','AtkFire','AtkLtng','AtkHoly','AtkSuperArmor','overwriteAttackElementCorrectId','isAddBaseAtk','isDisableBothHandsAtkBonus'],'atkPhysCorrection atkMagCorrection atkFireCorrection atkThunCorrection atkDarkCorrection atkSuperArmorCorrection atkPhys atkMag atkFire atkThun atkDark atkSuperArmor overwriteAttackElementCorrectId isAddBaseAtk isDisableBothHandsAtkBonus'.split())),'Spell':dict(zip(['Physical Atk','Magic Atk','Fire Atk','Lightning Atk','Holy Atk','PvE Poise Atk'],'atkPhys atkMag atkFire atkThun atkDark atkSuperArmor'.split()))}
records=collections.defaultdict(dict)
vs=read('vlist')
for version in vs:
 snapshot=read('ver'+version)
 for tab,fields in spec.items():
  done=set();counts=collections.Counter()
  for r in snapshot[tab]:
   aid=r['id'];a=get('AtkParam_Pc',aid)
   if not a:
    if (aid,'id') not in done:contrasts.append([version,tab,aid,r['Name'],'未找到同ID','','','未应用']);counts['missing']+=1;done.add((aid,'id'))
    continue
   for column,field in fields.items():
    ext=value(r.get(column));local=value(a.get(field))
    if ext==None or local==None or (aid,field,ext) in done:continue
    done.add((aid,field,ext));counts['checked']+=1
    records[tab,aid,field,''].setdefault(version,set()).add(ext)
    if abs(local-ext)<.0001:continue
    counts['diff']+=1
    contrasts.append([version,tab,aid,r['Name'],field,ext,local,'显示精度差，采用本机' if abs(local-ext)<=.000501 else '本机优先'])
    if version==vs[-1]:diffs[str(aid)].append([field,ext,local])
  summary.append([version,tab,len(snapshot[tab]),counts['checked'],counts['diff'],counts['missing']])
print('latest',summary[-2:],list(diffs.items())[:2])
report('历版参数与本机差异','社区表版本 分类 攻击ID 行名 字段 社区值 本机值 处理'.split(),contrasts)
report('同版参数与本机差异','社区表版本 分类 攻击ID 行名 字段 社区值 本机值 处理'.split(),[r for r in contrasts if r[0]==vs[-1]])
report('历史样本覆盖','版本 分类 原表行数 去重可比较字段 不同字段 未找到同ID'.split(),summary)
report('历史字段变化',['类型','攻击ID','字段',*vs,'本机'],[[tab,i,key,*[' / '.join(f'{x:g}' for x in sorted(vals0.get(version,[]))) for version in vs],get('AtkParam_Pc',i)[key]] for (tab,i,key,_),vals0 in records.items() if len(set.union(*vals0.values()))>1])
b['localDiff']=diffs
for x in b['items'].values():
 for seg in x.get('segments',[]):
  seg[2]=round(get('AtkParam_Pc',seg[0])['atkSuperArmor'],6)
rawhist=[];seen=set()
for filename in sorted(d.glob('old*.bin')):
 version=regulation.load(str(filename))[24:32].decode()
 if version in seen:continue
 seen.add(version)
 old=param.load_params(str(filename))
 for tab,keys0 in [('AtkParam_Pc',sorted(set(b['attackRules'])|{r['id'] for r in v['Spell']})),('ReinforceParamWeapon',sorted({int(z)+i for z,q in b['baseRates'].items() for i in range(len(q))}))]:
  fields=list(spec['Ashes'].values()) if tab=='AtkParam_Pc' else ['baseAtkRate']
  records0={r.id:r.data for r in old[tab].rows}
  for idx in keys0:
   if idx not in records0 or idx not in rows[tab] or len(records0[idx])!=defs[tab].row_size:continue
   for field in fields:
    before=round(defs[tab].get(records0[idx],field),5);now=round(defs[tab].get(rows[tab][idx],field),5)
    if before!=now:rawhist.append([version,tab,idx,field,before,now])
report('旧规则文件与本机差异','内部版本 参数表 行ID 字段 原值 本机值'.split(),rawhist)
print('old',collections.Counter(t[0] for t in rawhist))
report('2.3战技覆盖','编号 中文 英文 对应攻击ID个数'.split(),[[k,skill[0],artname[int(k)],len(set(z[1] for z in skill[2]))] for k,skill in b['skills'].items()])
b['stageLabels']={aid:list(dict.fromkeys(labels))[:3] for aid,labels in m.items() if aid in b['attackRules']}
report('本机战技补正表','攻击编号 补正覆盖编号 叠加基础值 禁用双持力气加成 判定来源 物魔火雷圣基础值'.split(),[[aid,*vals0,vals(get('AtkParam_Pc',aid),'atkPhys atkMag atkFire atkThun atkDark')] for aid,vals0 in b['attackRules'].items()])
Path('site/battle.json').write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')

