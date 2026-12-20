exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
a=bnd4.BND4(dcx.decompress(modfiles.read(dvd,None,'/chr/c0000.anibnd.dcx'),oodle=helper))
taes=dict(read_tae(a.read(e)) for e in a.entries if e.name.endswith('.tae'))
def ev(sec,i,path=()):
 if (sec,i) in path or i not in taes.get(sec,{}):return []
 events,imp=taes[sec][i]
 return events+(ev(*divmod(imp,1000000),path+((sec,i),)) if imp else [])
from erlib import regulation
assert regulation.load(str(game/'regulation.bin'))[24:32]==b'11730034'
snap=d/'release23.json'
if not snap.exists():snap.write_bytes(Path('site/battle.json').read_bytes())
b=json.loads(snap.read_bytes())
get=functools.lru_cache(None)(row)
secmap=dict(zip([301,302,303,306,307,309,600,601,602,603,604,605,606,700,701,702,800,801,802,850,1010,1013,1042,1053,1169],[691,692,693,696,697,699,730,731,732,733,734,735,736,750,751,752,755,756,757,760,810,813,842,853,769]))
def evt(sec):return [(i,t,round(a*30,1),round(e*30,1),struct.unpack_from('<iii',p)) for i in taes.get(sec,{}) for t,a,e,p in ev(sec,i) if len(p)>=12]
secmap.update({1195:795,1197:797})
def flags(s):
 return sorted({p[0] for i,t,a,e,p in evt(s) if t in (66,67,331) and p[0] not in (45,430,100420)})
def judges(s):
 return sorted({p[2] for i,t,a,e,p in evt(s) if t in (1,2,307) and p[2] not in (504,550)})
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
def tab(name):return list(csv.reader(open('../'+name+'.tsv',encoding='utf-8-sig'),delimiter='\t'))[1:]
def loadjson(name):return json.loads((d/(name+'.json')).read_text('utf-8-sig'))
aliases={x['ID'][6:]:x['Name'] for x in loadjson('data24Animations') if x['ID'].startswith('c0000_')}
secmap.update({1195:795,1197:797,4210:957,5340:935,5360:937,5460:954,5490:958,5520:872,5600:971})
def anim(s,i):return 'a%03d_%06d'%(s,i)
proof=[]
for name,(ident,title,why) in list(b['eventNames'].items()):
 if why!='同组推定':continue
 sec,i=map(int,name[1:].split('_'))
 alias=aliases[name]
 role={'Sword Arts Oneshot Combo End 2':'派生终段二','Sword Arts One Shot Shield Left':'左手施放','Sword Arts Charge Cancel Early':'蓄力提前取消','Sword Arts Rolling Left':'左移','Sword Arts Rolling Front':'前移','Sword Arts Rolling Back':'后移','Sword Arts Rolling Right':'右移'}[alias.removesuffix(' No MP')]+(' · FP 不足' if alias.endswith(' No MP') else '')
 jset=sorted({p[2] for j,t,a,e,p in evt(sec) if j==i and t in [1,2,307] and p[2]>=6000})
 data=b['dlcEvents'][name]
 assert set(jset)=={r[10] for r in data}
 for z in data:
  h=get('BehaviorParam_PC',z[0]);assert h['refType']==0 and h['refId']==z[1]
 proof.append([name,title,role,alias,jset,sorted({z[0] for z in data}),sorted({z[1] for z in data}),'本机事件与角色动作别名对应，技能归属由同动画组交叉匹配'])
 b['eventNames'][name]=[ident,title+' · '+role,'动作别名与事件对应，战技按同组匹配']
assert len(proof)==15
report('15条动画分支','动画 战技 分支 英文别名 判定号 行为号 攻击号 证据'.split(),proof)
# TAE timing in 30 fps, one-based inclusive frames
def windows(s,skill):
 result=[]
 for i in sorted(taes[s]):
  events=ev(s,i);clock=frame_clock(events)
  for t,a,e,p in events:
   if e>=1e6 or len(p)<12:continue
   j=struct.unpack_from('<i',p,8)[0]
   what=None
   if skill in (302,303,306,307,309) and t in (1,2) and j in (591,3685,3690,3695):what='格挡' if t==1 else '投射事件'
   if skill in (701,800,801,802) and t==0 and struct.unpack_from('<i',p)[0]==8:what='无敌'
   if skill==802 and t==66 and struct.unpack_from('<i',p)[0]==1570:what='受击响应'
   if what and clock(e)>clock(a):result.append([anim(s,i),what,clock(a)+1,clock(e),aliases.get(anim(s,i),'')])
 return result
def fx(i):return get('SpEffectParam',i)
def dur(i):return round(fx(i)['effectEndurance'],3)
def rate(i,k):return round(fx(i)[k],4)
def power(i):return rate(i,'atkEnemyDmgCorrectRate_Physics')
def cut(i):return rate(i,'defEnemyDmgCorrectRate_Physics')
profiles={}
def add(i,kind,desc,ref,seconds=0,attack=1,defense=1):
 s=secmap.get(i)
 profiles[str(i)]={'kind':kind,'desc':desc,'ref':ref,'dur':seconds,'atk':attack,'cut':defense,'section':s,'frames':windows(s,i) if s else []}
add(301,'盾牌强化','小盾、中盾、大盾的弹开攻击修正分别为 3、1.8、1.29 倍。此字段不等于防御强度。','801 / 806 / 811',dur(801))
for i in (302,303,306,307,309):
 add(i,'格挡','按装备和 FP 状态选择对应动画。普通格挡与术法、风暴投射事件分列，帧数为 30 帧每秒口径。','TAE 1 / 2')
for i,f in [(600,1691),(601,1701)]:
 add(i,'下一击强化','生效后仅预览下一次有效命中，命中消耗后不继续生效。',str(f),dur(f),power(f))
add(602,'隐匿','消耗 35 HP，降低行动声响，敌方视野搜索倍率 0.4。','1765 / 1766 / 1767',dur(1767))
for i,f in [(603,1730),(1010,1768)]:
 add(i,'范围增益','显示 PvE 攻击和承伤变化。相同增益类别不能直接乘算。',str(f),dur(f),power(f),cut(f))
for i,f,f2 in [(604,1841,1849),(605,1870,1876)]:
 add(i,'圣律','另有对死诞者的特攻倍率 ×'+str(rate(f,'weakDmgRateB'))+'，未自动计入普通目标。',str(f)+' / '+str(f2),dur(f),power(f2))
add(606,'武器附魔','发动时扣最大 HP 的 15% 加 100，物理攻击 +30，出血基础累积 +30。感应补正另计。','1753 / 1755 / 1756',dur(1755))
add(700,'短时防御','动画 40000 对应 3 秒，40200 对应 3.5 秒。下方按 3 秒分支预览。','1650 / 1655',dur(1650),1,cut(1650))
add(701,'无敌','以动画的无敌事件为准，不将整个动作视作无敌。','TAE 0 · 8')
add(702,'持续区域','范围内每 0.3 秒恢复 5 HP。站满 35 秒按完整间隔估算 580 HP，离开后效果无需持续至区域结束。','弹 2070 / 效果 1640、1641',get('Bullet',2070)['life'],1,rate(1640,'neutralDamageCutRate'))
for i in (800,801,802):add(i,'位移与无敌','按方向、连续发动与 FP 状态分列。潜雾猛禽的受击响应与触发后无敌分开记录。' if i==802 else '表内为不同方向、派生与 FP 状态的本机窗口。','TAE 0 · 8')
add(850,'诱导','末段投射物存在 5 秒，效果 487 单次时长 1 秒。目标是否响应取决于敌人。','弹 2670 → 2671 → 2672',get('Bullet',2672)['life'])
add(1013,'目标减益','雾存在 9 秒，目标受影响后 PvE 承伤增加 30%。这里的倍率作用于目标。','弹 2065 / 效果 1545',dur(1545),1,cut(1545))
add(1042,'全能力提升','八项能力各 +5，另有 5 秒 PvE 承伤降低 45% 的短效。','1850 / 1851',dur(1850))
add(1053,'范围增益','另附加圣攻击 25，对死诞者特攻倍率 ×2。','1836 / 1838',dur(1836),power(1836))
add(1181,'文本记录','本机有战技名和说明，未找到装备直接引用，英文名为空。保留资料，不作为可装配战技。','SwordArtsParam 1181 / ArtsCaption 1181')
add(1195,'睡眠累积','烛火睡眠基础 72，火焰与余烬分别按 56% 和 28% 修正，单次累积 40.32 和 20.16。余烬弹存在 5 秒。','6452 / 攻击 302404900、302404901')
add(1197,'盾牌强化','以维持盾牌效果为前提。','1585 → 1586',dur(1586),power(1586))
add(5460,'隐匿','敌方视野搜索倍率 0.3，不能据此推断完全不可见。','20001020',dur(20001020))
add(5490,'剧毒累积','毒雾存在 7 秒，效果基础毒累积 10。触发剧毒后每秒扣目标最大 HP 的 0.14% 加 14，持续 30 秒。','弹 200003260 / 效果 20001050',dur(20001050))
add(5520,'武器强化','有效命中额外恢复最大 HP 的 1%，与武器自带恢复分列。','20001011 / 20001012',dur(20001011),power(20001011))

for i,category,j0,info in [(1169,51,881,'采用大箭末段投射，箭雨命中次数由目标体积决定。'),(4210,51,890,'按发射的大箭逐发计算，咆哮另计。'),(5340,52,500,'本机动画有 12 个发射事件，按实际命中填写。'),(5360,50,881,'本机动画包含 1 个主箭与 7 个分散射击事件。主箭和侧箭可分别填写。'),(5600,50,900,'跟踪不等于必定命中，按单箭计算。')]:
 add(i,'弹药射击',info,'TAE '+str(secmap[i])+' / 弹药行为表')
 p=profiles[str(i)];p['ammo']={}
 for key,o in items.items():
  if not key.startswith('W') or int(key[1:])//1000000!=category:continue
  w=get('EquipParamWeapon',int(key[1:]));v=w['behaviorVariationId']
  attacks=[]
  for j in sorted(set(judges(secmap[i]))):
   if j>=1000:continue
   h=100000000+v*1000+j
   if get('BehaviorParam_PC',h).get('refType')!=1:continue
   for z in skillrows(h):
    a=get('AtkParam_Pc',z[1])
    if not any(z[2]) and not any(z[3]):continue
    if not any(q[:2]==z[:2] for q in attacks):attacks.append(z)
    b['attackRules'][str(z[1])]=vals(a,'overwriteAttackElementCorrectId isAddBaseAtk isDisableBothHandsAtkBonus hitSourceType')
    b['costs'][str(h)]=get('BehaviorParam_PC',h)['stamina']
  if attacks:p['ammo'][key]=[vals(w,'attackBasePhysics attackBaseMagic attackBaseFire attackBaseThunder attackBaseDark'),attacks]
 print(i,len(p['ammo']),str(next(iter(p['ammo'].values()),None))[:130])
assert set(profiles)=={i for i,r in b['skills'].items() if not r[2]}
print('windows',[(i,len(t['frames'])) for i,t in profiles.items() if t['frames']])
b['profiles']=profiles
report('35项战技机制','编号 中文 类型 说明 来源 持续秒 攻击倍率 承伤倍率 动画组 窗口数 弹药数'.split(),[[i,b['skills'][i][0],p['kind'],p['desc'],p['ref'],p['dur'] or '',p['atk'],p['cut'],p['section'],len(p['frames']),len(p.get('ammo',{}))] for i,p in profiles.items()])
report('战技生效帧','名称 动画 事件 首帧 尾帧 别名'.split(),[[b['skills'][i][0],*t] for i,p in profiles.items() for t in p['frames']])


