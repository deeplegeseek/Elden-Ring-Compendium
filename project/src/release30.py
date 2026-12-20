exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
import hashlib,struct,unicodedata
old=Path('history/base30/site')
db,b=[json.loads((old/(k+'.json')).read_bytes()) for k in ('data','battle')]
assert b['localRules']['sha256']==hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()
items=db['items']
def fmt(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
D={}
for c in ('NpcName','PlaceName','ArtsName','GoodsName','WeaponName','ProtectorName','GemName','AccessoryName'):
 for k,v in names['en'][c].items():
  z=names['zh'][c].get(k)
  if v and z and not z.startswith(('[','<','%')) and re.search('[一-龥]',z):D[v.strip()]=z.strip()
def num(v):return f'{round(v,5):g}'
def stat(s):
 a=row('SpEffectParam',s)
 if not a:return []
 out=[]
 def put(k,z,en,inv=1,unit=''):
  v=a.get(k,0)
  if v and isinstance(v,(int,float)) and not(k=='accumuOverVal' and v<0):out.append([z,en,num(inv*v)+unit])
 def rate(k,z,en):
  v=a.get(k,1)
  if v!=1:out.append([z,en,f'{(v-1)*100:+.3f}'.rstrip('0').rstrip('.')+'%'])
 for k,z,en in [('maxHpRate','生命上限','Max HP'),('maxMpRate','专注上限','Max FP'),('maxStaminaRate','精力上限','Max stamina'),('equipWeightChangeRate','负重上限','Equip load'),('saAttackPowerRate','削韧','Stance damage'),('toughnessDamageCutRate','强韧承伤','Poise damage taken'),('changeHpEstusFlaskCorrectRate','红瓶恢复','Crimson flask healing'),('soulRate','卢恩获取','Rune gain'),('fallDamageRate','坠落伤害','Fall damage'),('guardStaminaCutRate','防御精力消耗','Guard stamina cost')]:rate(k,z,en)
 for k,z,en in [('soul','获得卢恩','Runes gained'),('staminaRecoverChangeSpeed','精力恢复速度','Stamina regen'),('targetPriority','被锁定优先级','Target priority'),('changePoisonResistPoint','毒抗性','Poison resist'),('changeDiseaseResistPoint','腐败抗性','Rot resist'),('changeBloodResistPoint','出血抗性','Bleed resist'),('changeFreezeResistPoint','冻伤抗性','Frost resist'),('changeSleepResistPoint','睡眠抗性','Sleep resist'),('changeMadnessResistPoint','发狂抗性','Madness resist'),('changeCurseResistPoint','咒死抗性','Death resist')]:put(k,z,en)
 put('itemDropRate','寻获力增量','Discovery bonus',100)
 for key,zh,english in [('staminaAttackRate','对精力伤害','Stamina damage'),('extendLifeRate','效果时长加成','Duration bonus'),('changeMpEstusFlaskCorrectRate','蓝瓶恢复','Cerulean flask recovery'),('artsConsumptionRate','战技专注消耗','Skill FP cost'),('physicsAttackPowerRate','物攻倍率变化','Physical attack modifier')]:rate(key,zh,english)
 for key,zh,english in [('changeMagicSlot','记忆格增量','Memory slots'),('bowDistRate','弓射程参数','Bow range parameter'),('dexterityCancelSystemOnlyAddDexterity','施法虚拟灵巧','Casting DEX'),('accumuOverVal','触发阈值参数','Trigger threshold')]:put(key,zh,english)
 for code,z,en in zip(['Hp','Mp','Stamina'],['生命','专注','精力'],['HP','FP','Stamina']):
  put('change'+code+'Point',z+'变化',en+' change',-1)
  put('change'+code+'Rate',z+'变化率',en+' change',-1,'%')
  put('change'+code+'EstusFlaskPoint',z+'圣杯瓶恢复',en+' flask recovery',-1)
 for k,z,en in zip('LifeForce Willpower Endure Strength Dexterity Magic Faith Luck'.split(),'生命力 集中力 耐力 力气 灵巧 智力 信仰 感应'.split(),'VIG MND END STR DEX INT FAI ARC'.split()):put('add'+k+'Status',z,en)
 for j,(k,z,en) in enumerate(zip('Physics Magic Fire Thunder Dark'.split(),'物理 魔力 火 雷 圣'.split(),'Physical Magic Fire Lightning Holy'.split())):
  for key,zh,eng in [('atkEnemyDmgCorrectRate_','对敌伤害',' damage vs enemies'),('defEnemyDmgCorrectRate_','对敌承伤',' taken from enemies'),('atkPlayerDmgCorrectRate_','对玩家伤害',' damage vs players'),('defPlayerDmgCorrectRate_','对玩家承伤',' taken from players')]:rate(key+k,z+zh,en+eng)
  rate(k.lower()+'AttackRate',z+'攻击',en+' attack')
  rate(('neutral' if not j else k.lower())+'DamageCutRate',z+'承伤',en+' taken')
  put(k.lower()+'AttackPower',z+'攻击力',en+' attack power')
 for k,z,en in zip('poizon disease blood freeze sleep madness curse'.split(),'毒 腐败 出血 冻伤 睡眠 发狂 咒死'.split(),'Poison Rot Bleed Frost Sleep Madness Death'.split()):put(k+'AttackPower',z+'累积',en+' buildup')
 if a['effectEndurance']>0:out.insert(0,['效果时长','Duration',num(a['effectEndurance'])+' s'])
 if 0<a['motionInterval']<=a['effectEndurance'] or (a['motionInterval']>0 and a['effectEndurance']==-1):put('motionInterval','触发间隔','Tick interval',1,' s')
 return out
tips={
135:['入侵专用。效果 500135 使生命上限降低 10%。联机触发链待核。','Invasions only. Effect 500135 reduces max HP by 10%. Online triggers unverified.'],
190:['未装备大卢恩时生命上限提升 10%（社区值）。已装备时激活所选恩惠，死亡后失效。','Without a Great Rune, max HP +10% (community value). Otherwise activates the equipped blessing until death.'],
191:['八项属性各加 5，共 40 点。面板属性上限各为 99。','All eight attributes +5 each, 40 total. Each displayed attribute caps at 99.'],
192:['生命、专注和精力上限各提升 15%。','Max HP, FP and stamina each increase by 15%.'],
193:['生命上限提升 25%。','Max HP increases by 25%.'],
194:['每次有效击杀恢复最大生命的 7% 加 80。效果 630 → 500030。','Each eligible kill restores 7% of max HP plus 80. Effect 630 → 500030.'],
195:['赐福对象附近出血时，伤害提升 30%，持续 20 秒（候选效果 500139）。社区记录范围约 7 米，赐福对象恢复 5% 最大生命加 60，击杀时玩家恢复 10% 最大生命。联机及触发关系待核。','On nearby blood loss, blessed allies gain 30% damage for 20 s (candidate effect 500139). Community estimates: 7 m, heal ally for 5% max HP + 60, heal player for 10% max HP on ally kill. Trigger links unverified.'],
196:['红露滴圣杯瓶恢复量降低 15%。受伤后约 5 秒可反击恢复（社区时间）。各动作恢复量待核。','Crimson flask healing −15%. Rally window about 5 s (community estimate). Per-hit recovery unverified.'],
10080:['解锁重新诞生。每次消耗 1 个泪滴幼体，无可装备的属性加成。','Unlocks rebirth. Costs 1 Larval Tear per rebirth. No equippable stat bonus.'],
2008000:['用于解除米凯拉的魅惑印记。19683 的 0.1 秒是内部效果时长，不能当成免疫时长。','Clears the charm mark. Effect 19683 lasts 0.1 s internally, which does not establish immunity duration.']}
assert eff(600)['addLifeForceStatus']==5 and eff(610)['maxMpRate']==1.15 and eff(620)['maxHpRate']==1.25
assert eff(630)['applyIdOnGetSoul']==500030 and eff(500030)['changeHpRate']==-7 and eff(500030)['changeHpPoint']==-80 and eff(651)['changeHpEstusFlaskCorrectRate']==.85
assert eff(500139)['effectEndurance']==20 and eff(500139)['atkEnemyDmgCorrectRate_Physics']==1.3
for i in range(8148,8154):tips[i]=['未恢复恩惠。当前属性加成为 0，请查看同名已激活版本。','Unrestored. No active bonus. See the restored version of the same name.']
results=[]
for k,o in items.items():
 i=int(k[1:]);kind={'W':'Weapon','P':'Protector','A':'Accessory','G':'Goods','J':'Gem'}[k[0]]
 for field,suffix in [('desc','Caption'),('info','Info')]:
  v=names['en'][kind+suffix].get(i,'') or ''
  o[field+'EN']=v.strip() if not v.startswith(('[ERROR','<','%')) else ''
 p=row('EquipParam'+kind,i);x=b['items'].get(k,{})
 groups=[];seen=set()
 def sp(s,label='效果',en='Effect',depth=0):
  if s not in rows['SpEffectParam'] or s<=0 or s in seen or depth>2:return
  seen.add(s);a=row('SpEffectParam',s);values=stat(s)
  if values:groups.append([label,en,s,values])
  for field,zh,eng in [('applyIdOnGetSoul','击杀触发','On kill'),('replaceSpEffectId','替换效果','Replacement'),('cycleOccurrenceSpEffectId','条件效果','Conditional'),('atkOccurrenceSpEffectId','攻击触发','On attack')]:
   child=a.get(field,-1)
   if child>0 and child!=s and (field!='replaceSpEffectId' or s<501000 or s>501099):sp(child,zh,eng,depth+1)
 def bullet(j):
  for _ in range(8):
   if j not in rows['Bullet'] or j<=0:break
   a=row('Bullet',j);aid=a['atkId_Bullet'];attack=row('AtkParam_Pc',aid)
   values=[[z,en,num(attack[f])] for f,z,en in zip('atkPhys atkMag atkFire atkThun atkDark atkSuperArmor'.split(),'基础物理 基础魔力 基础火 基础雷 基础圣 基础削韧'.split(),['Base physical','Base magic','Base fire','Base lightning','Base holy','Flat stance damage']) if attack.get(f)]
   if i in [4630,4640,4650,6530,2020,2030,2050,2080,2140,2150,2002000,2003000,2003160]:
    values.append(['弹道寿命','Projectile lifetime',num(a['life'])+' s'])
    if a['hitRadius']>=1:values.append(['判定半径参数','Hit radius parameter',num(a['hitRadius'])])
    o['hint30']=['弹道寿命和半径是内部参数，不能直接等同于控制时间或有效距离。','Lifetime and radius are internal parameters, not verified control duration or range.']
   if values:groups.append(['弹道 '+str(j)+' · 攻击','Projectile '+str(j)+' · Attack',aid,values])
   for s in range(5):
    sp(a.get('spEffectId'+str(s)),'弹道效果','Projectile effect')
    sp(attack.get('spEffectId'+str(s)),'攻击效果','Attack effect')
   sp(a.get('spEffectIDForShooter'),'使用者效果','User effect')
   if a['HitBulletID']==j:break
   j=a['HitBulletID']
 if kind=='Goods':
  ref=p['refId_default']
  if i in (4630,4640,4650,6530):bullet(row('Magic',i)['refId1'])
  if i in tips:o['hint30']=tips[i]
  if i in (191,192,193,194,196):sp({191:600,192:610,193:620,194:630,196:651}[i])
  elif 1000<=i<=1025 or 1050<=i<=1075:
   linked=row('EquipParamGoods',i|1)['refId_default'];sp(linked,'对应强化等级','Matching upgrade')
  elif p['refCategory']==2 and i!=2008000:sp(ref)
  elif p['refCategory']==1 and not o.get('spell'):bullet(ref)
  if not o.get('spell'):
   costs=[[z,en,str(p[f])] for f,z,en in [('consumeMP','消耗专注','FP cost'),('consumeHP','消耗生命','HP cost')] if p.get(f,0)>0]
   if i==233000:costs=[['消耗专注','FP cost','0']]
   if costs:groups.append(['使用消耗','Cost',i,costs])
 if kind=='Protector':sp(p['residentSpEffectId'])
 if kind=='Accessory':
  sp(p['refId'])
  for j in {2080:[320804,320805,320806],2081:[320814,320815,320816],5040:[350401],8150:[19991],8210:[19986,19987],8220:[20382203,20382204],8230:[20382302]}.get(i,[]):sp(j,'条件分支','Conditional branch')
 if k in ('A4110','A6010','A8200','A8240','G11027','G2000800'):
  o['hint30']={
   'A4110':['社区资料称头部射击的伤害与冲击减轻 30%。本机状态 450 未直接列出比例，待核。','Community estimate: −30% headshot damage and impact. State 450 does not expose this percentage.'],
   'A6010':['社区测距约为 5 次中负重翻滚。蹲伏且远离敌人时生效，PvE 并非完全隐身。精确距离待核。','Community estimate: roughly 5 medium rolls while crouching. Partial concealment in PvE. Exact range unverified.'],
   'A8200':['社区记录使用圣杯瓶后强韧约提升 54%，持续 2 秒。状态 496 未直接列出倍率，待核。','Community estimate: about 54% more poise for 2 s when drinking a flask. State 496 does not establish the multiplier.'],
   'A8240':['本机候选效果 20382404 承伤增加 45%，20382402 致命攻击承伤降低 30%。社区记载翻滚增加 3 个无敌帧（30 帧/秒）。条件与叠加待核。','Candidate effects 20382404 and 20382402: +45% damage taken and −30% critical damage taken. Community reports 3 extra dodge frames at 30 fps. Stacking unverified.'],
   'G11027':['对应效果 511027、状态 440，针对鲜血君王倒数诅咒。无法从该行确定实际减免量或回血结果。','Effect 511027, state 440, counters the Lord of Blood’s curse. Actual damage reduction and healing are not specified by this row.'],
   'G2000800':['灵马效果持续 60 秒。状态 473 的实际强化幅度待核。','Torrent buff lasts 60 s. The magnitude of state 473 is unverified.']
  }[k]
 if o['t']=='骨灰':
  groups=[g for g in groups if g[0]=='使用消耗']
  o['hint30']=['列出基础召唤消耗。召唤物属性和强化成长待核。','Base summon cost. Spirit stats and upgrade scaling unverified.']
 if k=='G2100':o['hint30']=['只减免非致命坠落伤害，不能避免坠落死亡。','Prevents nonlethal fall damage only. Lethal falls still kill.']
 if groups:o['numbers30']=groups
 vals=any(any(v[0] not in ['效果时长','触发间隔','消耗专注','消耗生命'] for v in g[3])for g in groups)
 numeric=vals or bool(o.get('detail29') or o.get('effect') or any(x.get('values',[])) or x.get('segments') or x.get('procs') or o.get('base') or o.get('cuts'))
 if kind=='Goods' and i in tips:state='partial' if i in (135,190,195,196) else 'utility' if i in (10080,2008000) or i>=8148 else 'values'
 elif numeric:state='partial' if (kind=='Goods' and p.get('refCategory')==1 and not o.get('spell')) or (o.get('detail29') and '待核' in o['detail29']) else 'values'
 elif o['t'] in ('制作材料','强化材料') or (kind=='Goods' and p['goodsType'] in (1,12) and not groups):state='utility'
 else:state='pending'
 if o['t']=='道具' and state=='pending' and (i<190 or (i>=8000 and i<20000) or o['n'].startswith(('文件：','唤声泥颅')) or o['n'] in ['龟裂壶','仪式壶','调香瓶','大龟裂壶','望远镜','拟态面纱','携带照明灯','灵药圣杯瓶','玻璃碎片','赐福覆眼膜','黑暗覆眼膜']):state='utility'
 if o.get('spell') and (x.get('effects') or x.get('enchant') or o.get('effect')) and not x.get('segments'):state='partial'
 if o['t']=='骨灰' or k in ('A2080','A2081','A8210','A8220','A8230','A2110','A5040','A8150'):state='partial'
 if o['t']=='战灰' and str(x.get('skillId','')) in b['skills']:state='partial'
 if k in ('A6070','A6080','A6090','J30900','A6000'):state='utility'
 if k in ('G11016','G11017','G135','G190','A4100') or (o['t']=='护符' and not vals and not o.get('detail29') and state!='utility'):state='partial' if groups or o.get('effect') or o.get('hint30') else 'pending'
 if k in ('G4630','G4640','G4650','G6530','A4110','A6010','A8200','A8240','G2000800'):state='partial'
 if '待核' in o.get('detail29',''):state='partial'
 o['state30']=state
 results.append([k,o['t'],o['n'],o['en'],{'values':'有数值','pending':'效果待核','partial':'部分待核','utility':'功能或材料'}[state],o.get('hint30',[''])[0],' | '.join(str(g[2])+' '+' '.join(z+' '+v for z,en,v in g[3]) for g in groups)])
localized={fmt(k):v for k,v in D.items()}
def rootname(e):return re.split(r' \[| \(',e['n'])[0]
untranslated=sorted(set(rootname(e) for e in b['enemies'] if not e['z'] and not localized.get(fmt(rootname(e)))))
cn="""癫老 白金之子 白金射手 白金螃蟹 蛙形白金之子 祖灵之民 祖灵祭司 古龙 射手的狼 特大战灰粪金龟
大型战灰粪金龟 战灰粪金龟 鸟偶士兵 弩炮 气球 失乡骑士 咒蛙 战场魔法师 熊 黑蟹
黑骑士 黑骑士战马 血腐巨鸦 血腐野狗 血怪 猎犬骑士达瑞威尔 野猪 归树看门犬 卡利亚城寨沉默灵体 城堡流刑兵
地下墓地骷髅 地下墓地魔法师 特大蓝露滴粪金龟 蓝露滴粪金龟 泥人 超大型指虫 平民 螃蟹 大型红露滴粪金龟 红露滴粪金龟
熔炉骑士狄沃尼亚 结晶蜗牛 杜鹃骑士 咒剑士 鹿 战败的葛瑞克 亚人 亚人女王 亚人祭司 亚人剑圣
堕落调香师 腐败眷属 神鸟战士 多明努拉庆典舞者 龙 龙首喷火器 龙墓沉默灵体 蜻蜓 艾尔登之兽 黄金律法拉达冈
鹰 年老的白金之子 龙心教堂老龙桂奥尔 老狮 堕鹰士兵 法姆·亚兹拉野狗 肥胖角人拷问官 大型神谕使者 菲雅英雄的助战者 解指老妪
指虫 火焰骑士 火焰习武修士 火焰主教 火焰战车 癫火商人 柳条人 石像鬼 巨型白金螃蟹 巨蚁
巨兽骷髅 巨型黑蟹 巨蟹 巨型龙虾 巨鸦 巨犬 巨型陆生海鞘 巨鼠 巨型骷髅 巨型骷髅上身
巨龟 辉石龙 辉石矿工 辉石魔法师 战士荷莱·露 葛瑞克士卒 葛瑞克骑士 葛瑞克骑士战马 神皮修士 金面具
墓地鸟 魔法师球 巨型蜻蜓 守卫 海鸦 罪人 圣树士卒 圣树骑士 圣树士兵 强盗
河马 双河马 角人拷问官 角人祭司 人类 伊吉 小恶魔 祷告粪金龟 铁拳亚历山大 壶中人
幼年学徒 凯丹佣兵 凯丹佣兵战马 七鳃鳗 陆生章鱼 陆生海鞘 大型白金之子 大型大嘴小恶魔 大型血腐野狗 大型亚人
大型流刑兵 大型法姆·亚兹拉野狗 大型辉石矿工 大型壶中人 大型七鳃鳗 大型梅瑟莫蛇 大型腐尸 大型腐肉 大型腐败野狗 大型幽影平民
大型幽影野狗 大型蝎蜘蛛 大型野狗 大型蚯蚓脸 腐败幼虫 幼年陆生章鱼 罗德尔士卒 罗德尔骑士 罗德尔骑士战马 罗德尔士兵
活壶 壶战士 活熔岩 畸形星兽 蝙蝠人 苍蝇人 蛇人 人偶士兵 巨型大嘴小恶魔 亚兹勒大师
卢瑟特大师 灵庙骑士 灵庙骑士战马 灵庙士兵 商人的驴 邪蛇梅瑟莫 梅瑟莫士卒 梅瑟莫蛇 梅瑟莫士兵 矿工
小型米德拉 米兰达幼苗 混种 涅斐丽·露 黑夜骑兵战马 贵族侍从 诺克斯祭司 恶兆怪物 歌唱蝙蝠 猫头鹰
约定之王拉塔恩 米凯拉的王拉塔恩 调香师 腐尸 腐败结晶人 腐肉 拉塔恩士卒 拉塔恩士兵 公羊 老鼠
雷亚卢卡利亚士卒 雷亚卢卡利亚士兵 红狼 红狮子骑士 幽魂随从 失意少女罗德莉卡 腐败米兰达花 腐败米兰达幼苗 腐败野狗 拉卡德的尸体
憎恨拉卡德的灵体 粪金龟 哨兵石 幽影平民 幽影民兵 幽影野狗 银色泪滴巨球 百智爵士基甸·奥夫尼尔 骷髅 骷髅蜗牛
蛞蝓 小型指虫 小型飞龙 小型神谕使者 小型蝎蜘蛛 锻造魔像 蜗牛 雪原山妖 蝎蜘蛛 灵魂鳗鱼
灵魂水母 跳兔 特大锻造石粪金龟 大型锻造石粪金龟 锻造石粪金龟 风暴山丘竞技场沉默灵体 野狗 高大神谕使者 投石机 山妖
山妖骑士 乌龟 无名人类 恶兵 漫游贵族 战鹰 白面纱调香师 白狼 长翼混种 狼
黄色蜻蜓""".replace('龙心教堂老龙桂奥尔','老龙桂奥尔').split()
assert len(cn)==len(untranslated)==241
manual=dict(zip(untranslated,cn))
D.update(manual)
baseCount=0
for e in b['enemies']:
 u=rootname(e)
 if not e['z']:
  e['z']=localized.get(fmt(u)) or manual[u]
  e['translated30']=u in manual
 if e.get('chara') and 'hp29' not in e:
  v=row('CharaInitParam',e['chara'])['baseVit']
  g=list(row('CalcCorrectGraph',100).values())[:15]
  for j in range(4):
   if v<=g[j+1]:
    t=(v-g[j])/(g[j+1]-g[j]);p=g[10+j]
    val=int(g[5+j]+(t**p if p>0 else 1-(1-t)**-p)*(g[6+j]-g[5+j]))
    if val==e['hp']:
     baseCount+=1;e['hp29']=f'基础生命已核 · 生命力 {v} → {val}（曲线 100）。'
    break
print('Base HP',baseCount)
assert all(re.search('[一-龥]',e['z']) for e in b['enemies'])
for r in b['ledger29']:
 if r[1].startswith('艾珀莉亚 1h R2 1'):
  r[3]='普通重击 125%（1010100）。1010125 的 50% 属于跑动重击，已计入。外部差异原因待核。'
  b['items']['W10500000']['check29']['1h R2 1']=r[3]
pieces=sorted({p for e in b['enemies'] for p in re.split(r' - |, |; ',e['place'].replace('[DLC] ',''))if p not in D and fmt(p) not in localized})
places="""废弃洞窟入口 掳人少女人偶出口 雾谷上方 幽影城东侧坑道上方 学院结晶洞窟入口 雷亚卢卡利亚魔法学院入口 艾奥尼亚沼泽岸边东南悬崖 中部林地北侧凹地 亚坛坑道入口 灰城
亚雷萨副墓地入口 亚雷萨副墓地入口（灰城） 贝勒战场 面向海滩的石棺 结冰湖前 洛德大升降机前 隐居商人破屋前 贝瑞特 贝瑞特监牢入口 贝瑞特正门十字记号
分岔河瀑布与府邸之间 尖刺山中段至山顶 黑刀地下墓地入口 血怪洞穴 波尼监牢入口 波尼村北侧树木与瞭望处 波尼村西入口 首领 盖利德地下墓地入口 恩希斯城出口
摩恩城城墙前方北侧 摩恩城城墙前方西北悬崖 摩恩城城墙前方南侧 城底积水处东北 城底积水处东南 安身洞窟入口 谷底森林中央 拉塔恩战场中央 幽影亚坛中央 中部林地南缘
教区 断崖下的地下墓地入口 前往编指者的破屋 海岸洞窟入口 海岸洞窟出口 巨型指虫洞穴 盖乌斯战场 化圣雪原地下墓地入口 驱暗地下墓地出口 死亡降临的地下墓地入口
亚人海滩 神兽舞台 盖利德神授塔入口 利耶尼亚神授塔入口 艾拉克河洞窟下游 龙出没处 龙湖 龙洞入口 龙墓洞窟入口 排水后的教区
双飞龙区域 飞龙湖 垂穴洞窟入口 艾奥尼亚沼泽东侧 东侧钟楼 恩希斯城东侧 宁姆格福东部 宁姆格福东部（陨石后） 东侧遗迹洞穴出口 东侧遗迹赐福与洞口
蝎河东部 瑟利亚东部 风车村东侧 萨米尔废墟东侧 索尔城以东 分岔河瀑布以东 恩希斯城前方东侧 指岩山丘陨坑东侧 仪典镇东侧 城外幻影树东侧
眺望镇东侧 幽影城后门十字记号东侧 眠狼的破屋东侧 耶罗·亚尼斯废墟东侧 东边台地东南悬崖 八层 艾拉克河尽头 艾布雷菲尔 永恒之城 盖利德西北端
西南海岸尽头 拉塔恩战场西南端 青蓝海岸西南端 门前镇西端 五层 指岩山丘陨坑 一层 禁域中段 海德要塞西方（陨石后） 惩罚要塞
四层 结冰湖北侧悬崖 柳条人区域 盖尔坑道入口 牢狱洞窟入口 牢狱洞窟出口 门前镇西北 门前镇东南 门前镇西南 格密尔英雄墓地入口
巨人车队下方 巨人战争英雄墓地入口 大阶梯 墓地平原南侧悬崖 近林洞窟入口 悬钟 英雄墓地北侧悬崖 大道下的洞窟入口 大道岔路 双河马池塘
河马池塘 穿刺地下墓地入口 卡利亚城寨入口湖畔 湖旁结晶洞窟入口 罗德尔 宁姆格福竞技场入口 宁姆格福坑道入口 仪典镇 利耶尼亚 利耶尼亚大道北端
利耶尼亚大道南端 幽影城下层出口 波尼村中心 玛努斯·美特大教堂墓地与西侧悬崖 会合地点 小黄金树地下墓地入口 穆斯大道营地 摩恩坑道入口 蒙流地下墓地入口 蒙流洞窟入口
九层 诺克隆恩 诺克隆恩入口 诺克隆恩起点 亚坛高原北部 索尔城北侧 花蕾教堂北侧 利亚指头遗迹北侧 雾谷要塞北侧 隐匿之地北部
蔷薇教堂北侧 安堤废墟北侧 玛莉卡第四教堂北侧 门前镇大桥北侧 小黄金树北侧 远眺岛北侧 火吻废墟北侧 魔法师塔小岛北侧 风暴山丘破屋北侧 习战者破屋北侧
耶罗·亚尼斯废墟北侧 萨米尔废墟北侧 东北 熊林东北 王城外围东北 东北悬崖 雾区东北 结冰湖东北 巨人墓碑东北 巨人山顶东北
城外战场遗迹东北 西北 熊林西北 青蓝海岸西北 西北悬崖 法姆大桥西北 雾区西北 结冰湖西北 巨人墓碑西北 墓地平原西北
城外战场遗迹西北 结冰湖西北方 奥缇那 奥缇那外围 峡谷中段 前往利耶尼亚 前往风暴山丘 前往大洞 前往苍蝇村 调香师的藏身洞窟入口
柱坂东北悬崖 毒沼 眺望镇西侧悬崖 拉比斯魔法师塔 屋梁 劳弗古遗迹 劳弗古遗迹（解封） 峡谷东北 峡谷南部 雷亚卢卡利亚结晶坑道入口
红狮子城南侧悬崖 河尾洞窟入口 前往玛努斯·美特大教堂 绝路地下墓地入口 腐败区域 腐败废墟 王城 古遗迹断崖入口 古遗迹断崖出口 熔岩管锻造遗迹入口
古铁陨石锻造遗迹入口 贤者洞窟入口 尊贵者的英雄墓地入口 蝎子洞穴 蝎河地下墓地入口 封印树 二层 第二处柳条人区域 沸滚河洞窟入口 瑟利亚结晶坑道入口
瑟利亚隐藏洞窟入口 瑟涅桑克斯湖 七层 日荫城 幽影塔 希芙拉河起点 六层 魔法师塔小岛西部 熊林南部 南侧钟楼区域
索尔城南侧 中央湖区南部 花蕾教堂南侧 大壶区域南侧 隐匿之地南部 蔷薇教堂南侧 安堤废墟南侧 幽影树树脚南部 林中小径旁癫火河南段 卡利亚城寨南侧
慰借教堂南侧 盖利德神授塔南侧 龙湖南侧 雷亚卢卡利亚东门南侧 灵庙群南侧 小黄金树南侧 奥缇那南侧 城外幻影树南侧 远眺岛南侧 火吻废墟南侧
漂流墓地出口南侧 水唤村南侧 双大树守卫南侧 东南 盖利德东南 法姆大桥东南 雾区东南 结冰湖东南 墓地平原东南 唤声船区域东南
巨人山顶东南 城外战场遗迹东南 毒沼东南 峡谷东南 啜泣半岛东南海岸 奥缇那东南 西南 青蓝海岸西南 法姆大桥西南 指岩山丘西南
结冰湖西南 巨人墓碑西南 墓地平原西南 利耶尼亚西南 巨人山顶西南 城外战场遗迹西南 盖利德大道南方西南侧 海德要塞西南 迪可达斯大升降机西南 保藏库出口
唤灵洞窟入口 灵魂气流庭院 留水洞窟入口 石棺大洞入口 风暴根脚地下墓地入口 史东薇尔城入口 史东薇尔城出口 漂流墓地出口 大洞南侧 三层
灵庙原野地下墓地入口 灵庙原野洞窟入口 塔之镇 塔之镇沼泽 双大树守卫 丑恶地下墓地入口 火山洞窟入口 火山官邸入口 西部 谷底森林西部
艾奥尼亚沼泽西部 白金村西部 恩希斯城西部 指岩山丘西部 宁姆格福西部 利耶尼亚西部 西侧遗迹洞口及赐福 西侧遗迹洞穴上层 西侧遗迹洞穴上层（解封） 西侧遗迹东北悬崖
幽影亚坛西部 蝎河西部 瑟利亚西部 风车村西部 萨米尔废墟西部 盖利德大道南方西侧 索尔城西侧 伊利斯教堂西侧 安瑟尔河深井西侧 玛莉卡第一教堂西侧
会合地点西侧 穆斯大道南方西侧 奥缇那西侧 峡谷入口西侧 雷亚卢卡利亚结晶坑道西侧 远眺岛西侧 火吻废墟西侧 日荫城西侧 双大树守卫西侧 林中小径东缘
威达姆地下墓地入口 耶罗·亚尼斯坑道入口""".split()
assert len(places)==len(pieces)==332
loc=dict(zip(pieces,places))
for e in b['enemies']:
 z=e['place'].replace('[DLC] ','')
 e['place30']=('[DLC] ' if '[DLC]' in e['place'] else '')+''.join(p if p in (' - ',', ','; ') else loc.get(p) or D.get(p) or localized[fmt(p)] for p in re.split(r'( - |, |; )',z))
assert all(re.search('[一-龥]',e['place30']) for e in b['enemies'])
def write(name,rr):
 with Path('../2.8_'+name+'.tsv').open('w',encoding='utf-8-sig',newline='')as f:csv.writer(f,delimiter='\t').writerows(rr)
hdr=['编号','分类','中文','英文','数值状态','提示','本机新增参数（现有面板另列）']
write('全图鉴核查',[hdr]+results)
write('部分或待核',[hdr]+[r for r in results if '待核' in r[4]])
write('敌人双语对照',[['编号','中文','英文','中文位置','英文位置']]+[[e['id'],e['z'],e['n'],e['place30'],e['place']]for e in b['enemies']])
assert all(o['en'] and re.search('[一-龥]',o['n']) and (o['descEN']or o['infoEN']) and re.search('[一-龥]',o['desc']+o['info']) for o in items.values())
db['dict30']=D
for key,src in [('data',db),('battle',b)]:Path('site',key+'.json').write_text(json.dumps(src,ensure_ascii=False,separators=(',',':')),'utf8')
print(collections.Counter(r[4] for r in results),sum('numbers30'in o for o in items.values()))

