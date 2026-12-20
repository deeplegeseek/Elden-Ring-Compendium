exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
import csv,html,hashlib
base=Path('history/base29/site')
dest=Path('site')
b,db=[json.loads((base/(z+'.json')).read_bytes()) for z in ('battle','data')]
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['localRules']['sha256']
items=db['items']
ledger=[]
def note(group,name,status,detail):
 ledger.append([group,name,status,detail])
def dump(name,records):
 with Path('../2.7_'+name+'.tsv').open('w',newline='',encoding='utf-8-sig') as f:csv.writer(f,delimiter='\t').writerows(records)
def f32(v):return struct.unpack('<f',struct.pack('<f',v))[0]
def graph(i,v):
 g=list(get('CalcCorrectGraph',i).values())[:15]
 for j in range(4):
  if v<=g[j+1]:
   x=max(0,(v-g[j])/(g[j+1]-g[j]));p=g[10+j]
   return g[5+j]+(x**p if p>0 else 1-(1-x)**(-p))*(g[6+j]-g[5+j])
hp=[['NPC','配置','名称','生命力','基础HP','倍率来源','原单槽结果','合并后','快照']]
for e in b['enemies']:
 n=get('NpcParam',int(e['id']));name=(e['z'] or e['n'])+' '+e['id']
 if not e['ng']:
  assert n['GameClearSpEffectID']==-1
  e['ng29']='本机 GameClearSpEffectID 为 −1，未绑定专属周目效果。是否受其他倍率影响待核，后续周目仅显示一周目参考。'
  note('周目',name,'待核',e['ng29'])
 if e['poise'] in (None,0):
  sa=n['superArmorDurability']
  zero=[s for j in range(32) if (s:=n['spEffectID'+str(j)]) in rows['SpEffectParam'] and get('SpEffectParam',s)['saReceiveDamageRate']==0]
  if e['poise']==0:
   config=e['chara']
   gear=[i for i in armor(config) if i in rows['EquipParamProtector']]
   ap=sum(get('EquipParamProtector',i)['toughnessCorrectRate']*1000 for i in gear)
   e['saLabel']='零值待核'
   e['sa29']=f'配置 {config} · 快照为零，防具强韧合计 {ap:.2f}。人形失衡规则待核，不能据此推断一击失衡。'
  elif sa==-1:
   e['saLabel']='未设常规阈值'
   e['sa29']='本机基础耐久字段为 −1，快照无有效阈值。停用常规失衡次数推算，不排除特殊事件。'
  else:
   assert zero
   e['saLabel']='承受倍率 0'
   e['sa29']=f'基础耐久 {sa:g}，常驻效果 {"/".join(map(str,zero))} 的 saReceiveDamageRate 为 0，快照承受倍率同为 0。未推断特殊部位破坏。'
  note('失衡',name+' · '+str(e.get('chara') or e['place']),'待核' if e['poise']==0 else '已核',e['sa29'])
 if e.get('chara') not in rows['CharaInitParam']:continue
 c=get('CharaInitParam',e['chara']);v=c['baseVit']
 if n['spEffectID3'] not in rows['SpEffectParam'] or not 1<=v<=99:continue
 sp=get('SpEffectParam',n['spEffectID3']);r=sp['maxHpRate']
 if r==1:continue
 x=int(graph(100,v));a=int(x*r)
 mult=[(s,get('SpEffectParam',s)['maxHpRate'])for j in range(32) if (s:=n['spEffectID'+str(j)]) in rows['SpEffectParam'] and get('SpEffectParam',s)['maxHpRate']!=1]
 y=int(f32(x*math.prod(vv for s,vv in mult)))
 assert y==e['hp'],(name,y,e['hp'])
 chain=' × '.join(f'{val:.8g}（效果 {s}）' for s,val in mult)
 hp.append([e['id'],e['chara'],name,v,x,chain,a,y,e['hp']])
 e['hp29']=f'一周目生命已复算 · 生命力 {v} → {x} × {chain} → {y}。曲线 100，合并后按单精度截断。'
 if a!=y:note('生命',name,'已核',e['hp29'])
 if e['id'] in ('524230091','524070081','524220083'):
  e['def29']=f"物防待核 · 当前采用快照 {int(e['d'][0])}。本机 def_phys {n['def_phys']} × 区域倍率 {sp['physicsDiffenceRate']:.4g} 无法复现，角色属性和取整规则未确定。减伤核对不含防御。"
  note('防御',name,'待核',e['def29'])
assert len(hp)==300
dump('NPC生命复算',hp)
# Local map events
em=json.loads(Path('history/er29.json').read_text('utf-8-sig'))
cmd={(c['index'],x['index']):x['name'] for c in em['main_classes'] for x in c['instrs']}
def script(m):
 q=dcx.decompress(modfiles.read(dvd,None,'/event/'+m+'.emevd.dcx'),oodle=helper)
 ne,eo,ni,io,*_,sz,data,_,_=struct.unpack_from('<16Q',q,16)
 for j in range(ne):
  id,n,o=struct.unpack_from('<QQq',q,eo+48*j)
  for l in range(n):
   a,c,size,off=struct.unpack_from('<IIQq',q,io+o+32*l)
   yield id,cmd.get((a,c),str((a,c))),list(struct.unpack_from('<%di'%(size//4),q,data+off))
events=[u for m in ('m60_52_52_00','m11_05_00_00','m15_00_00_00','m61_50_48_00') for u in script(m)]
assert (1052522810,'Create Referred Damage Pair',[1052520801,1052520800]) in events
assert (11052810,'Create Referred Damage Pair',[11050801,11050800]) in events
assert (15002811,'Set SpEffect',[15000800,18400]) in events
assert (2050482820,'Set SpEffect',[2050480801,4403]) in events and (2050482821,'Set SpEffect',[2050480800,4403]) in events
assert get('SpEffectParam',4403)['changeHpRate']==30
def phase(ids,typ,why,values):
 for i in ids:
  e=next(x for x in b['enemies'] if x['id']==str(i))
  n=get('NpcParam',i)
  assert int(f32(n['hp']*get('SpEffectParam',n['spEffectID3'])['maxHpRate']))==e['hp']
  e['phase29']=[typ,why,values]
  note('阶段',e['z']+' '+str(i),'待核' if '待核' in why else '已核',why)
for i,j,total,evn in [(47600050,47601050,43263,1052522810),(47200070,47210070,21903,11052810)]:
 for ix,k in enumerate([i,j]):
  phase([k],f'第{ix+1}阶段 · 共享血条',f'事件 {evn} 将一阶段伤害转交二阶段主体。按一周目显示血条 {total} 计算，不相加。转阶段溢出、剩余量待核。',[total,ix])
for ix,k in enumerate([21200056,21202056]):
 phase([k],f'第{ix+1}阶段 · 切换形态','事件 15002811 在生命 ≤1 等条件下切换，效果 18400 的生命变化率字段为 −1.5，无法据此确定完整恢复量。二阶段实际起始比例待核，80% 仅供试算。',[18473,ix])
for ix,ids in enumerate([[52300096,52300196],[52300296,52300496],[52300396,52300596]]):
 phase(ids,f'第{ix+1}阶段 · 独立血条','事件 2050482810–2812 依次显示三条血条。后两阶段可由前阶段条件触发效果 4403，扣减 30%。实际触发及取整待核。',[[7560,13608,12403][ix],ix])
for e in b['enemies']:
 if e['id'] in ('20300124','20300024','20310024','50200087','50200187'):
  e['phase29']=['分阶段记录','仅展示该记录。阶段起始值及衔接待核。',[e['hp'],0]]
  note('阶段',e['z']+' '+e['id'],'待核',e['phase29'][1])
tr=json.loads((root/'atlas/coords.json').read_bytes())
ld=paramdef.load(engine/'data/paramdefs/ItemLotParam.xml')
for m in json.loads((engine/'data/items.json').read_bytes())['markers']:
 lot=m['lot']
 if lot not in (12020070,12050630):continue
 row0=next(r.data for r in params['ItemLotParam_map'].rows if r.id==lot)
 iid=ld.get(row0,'lotItemId01')
 assert iid=={12020070:3000600,12050630:2000400}[lot]
 item=items['W'+str(iid//10000*10000)]
 scale,u,v=tr['B2' if m['px']+m['py']>=9120 else 'B']
 item.setdefault('fixed',[]).append(['B',lot,m['map'],m['h'],round(m['px']*scale*2+8*u),round(m['py']*scale*2+8*v)])
 item['alias29']=m['names']['zh']+' · 战利品组 '+str(lot)
 note('图鉴',item['n'],'已核',item['alias29'])
assert sum(len(x.get('fixed',[])) for x in items.values())==3347
s=Path('history/wiki29.html').read_text('utf8')
idx={norm(i['en']):k for k,i in items.items() if k.startswith('W') and b['items'][k].get('mv')!=None}
diff=[]
for h,t in zip(['1h','2h','paired'],re.findall('<table.*?</table>',s,re.S)):
 a=[[html.unescape(re.sub('<[^>]*>','',x)).strip() for x in re.findall('<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in re.findall('<tr[^>]*>(.*?)</tr>',t,re.S)]
 z=0
 for r in a[1:]:
  if not r or norm(r[0]) not in idx:continue
  k=idx[norm(r[0])];moves=b['moves'][b['items'][k]['mv']].get(h,[])
  if not moves:continue
  for title,cell in zip(a[0][2:],r[2:]):
   name=title[3:];m=next((m for m in moves if m[0]==name),None)
   if not m or not re.fullmatch(r'[0-9+ ]+',cell):continue
   v=list(map(int,re.findall('[0-9]+',cell)));z+=1
   if m[1]!=v:diff.append((k,h,m,cell,sum(v)==sum(m[1])))
 assert z=={'1h':5194,'2h':5169,'paired':2440}[h]
assert len(diff)==90 and sum(not x[-1] for x in diff)==76

for k,h,m,cell,same in diff:
 title=items[k]['n']+' '+h+' '+m[0]
 if h=='paired':
  assert k=='W1500000' and m[0]=='Backstep L1'
  ids=[get('BehaviorParam_PC',100120000+j)['refId'] for j in (885,880)]
  assert [get('AtkParam_Pc',i)['atkPhysCorrection']for i in ids]==m[1]
  proof='行为组 120 · 判定 885/880 → 500885/500880。配对武器、左右手命中顺序待核。'
  pending=True
 else:
  anim,parts=m[6][:2];sec,animid=map(int,anim[1:].split('_'))
  js=[struct.unpack_from('<i',p,8)[0] for t,a,end,p in ev(sec,animid) if t in (1,2,307) and len(p)>=12]
  assert all(z[4] in js for z in parts)
  assert [get('AtkParam_Pc',z[0])['atkPhysCorrection']for z in parts]==m[1]
  proof=anim+' · '+', '.join(f'{z[4]}→{z[0]}' for z in parts)
  pending=same or len(m[1])!=cell.count('+')+1 or bool(b['items'][k].get('moves28',{}).get(h+' '+m[0]))
  proof+=('。接触先后待核。' if same else '。额外段、投射物或分支实际命中待核。' if pending else '。当前段倍率已核，外部差异原因未定。')
 msg='Fextralife '+cell+'% ／ 应用 '+' + '.join(map(str,m[1]))+'% · '+proof
 note('段序' if same else '动作',title,'待核' if pending else '已核',msg)
 b['items'][k].setdefault('check29',{})[h+' '+m[0]]=msg
def segment(aid,sa,j,t1=None,t2=None):
 a=get('AtkParam_Pc',aid)
 return [aid,[a['atk'+t+'Correction'] for t in ('Phys','Mag','Fire','Thun','Dark')],round(a['atkSuperArmorCorrection']*sa/100+a['atkSuperArmor'],3),['standard','strike','slash','pierce'][a['atkAttribute']%4],j,t1,t2]
ammo={}
for k,i in items.items():
 if i['t']!='弹药':continue
 w=get('EquipParamWeapon',int(k[1:]));bid=100000300+w['behaviorVariationId']*1000
 bullet=get('BehaviorParam_PC',bid)['refId'];aid=get('Bullet',bullet)['atkId_Bullet']
 ammo[k]=[w['wepType'],bid,bullet,segment(aid,w['saWeaponDamage'],300)]
b['ammo29']=ammo
for k,o in b['items'].items():
 if items[k]['t']!='武器' or o.get('mv')!=None:continue
 typ=o['typ'];w=get('EquipParamWeapon',int(k[1:]));var=w['behaviorVariationId']
 if typ in (50,51,53,55,56):
  o['ammo29']={50:81,51:81,53:83,55:85,56:86}[typ]
  note('射击',items[k]['n'],'待核','按匹配弹药判定 300 试算单发。射距衰减、连射、爆炸和特殊倍率待核。')
  continue
 sec=w['wepmotionCategory'];group={}
 for side,offset in [('1h',30000),('2h',32000)]:
  ms=[]
  for extra,label in [(0,'R1 1'),(10,'R1 2'),(20,'R1 3'),(505,'R2 1'),(500,'Charged R2 1')]:
   if typ!=33 and extra>20:continue
   seq=offset+extra;parts=[]
   for i,t,st,end,p in evt(sec):
    if i!=seq or t!=1:continue
    j=p[2];ref=get('BehaviorParam_PC',100000000+var*1000+j) or get('BehaviorParam_PC',100000000+3300*1000+j)
    if not ref or ref['refType']!=0:continue
    parts.append(segment(ref['refId'],w['saWeaponDamage'],j,round(st),round(end)))
   if parts:ms.append([label,[z[1][0] for z in parts],parts[0][3],None,None,None,[f'a{sec:03}_{seq:06}',parts,'本机近战判定 · 挥击试算，实际输入分支待核']])
  group[side]=ms
 assert all(group.values()),(k,group)
 group['paired']=[]
 o['mv']=len(b['moves']);b['moves'].append(group)
 note('挥击',items[k]['n'],'待核','近战动作按本机动画和攻击行模拟。施法、战技不计入挥击。'+('卡利亚权杖按法杖通用组 3300 预览。' if var==3309 else '实际触发分支待核。'))
effects={
 5020:'每 1 秒恢复 2 HP。效果 350200。',
 5030:'每次符合条件的击杀恢复最大 HP 的 3% ＋ 30。效果 350301。',
 6110:'每次符合条件的击杀恢复 3 FP。效果 361101。',
 5050:'每次有效致命触发恢复最大 HP 的 10% ＋ 85。效果 350502。',
 5060:'每次有效致命触发恢复 15 FP。效果 350602。',
 1100:'寻获力增加 75。效果 311000，itemDropRate 0.75。实际掉率另受掉落表限制。',
 6050:'目标优先级参数增加 0.1。效果 360500，不代表仇恨概率。',
 4100:'效果 341000，状态 158。guardStaminaCutRate 为 1，格挡实际减耗公式待核。'}
for i,msg in effects.items():
 k='A'+str(i);items[k]['detail29']=msg
 note('护符',items[k]['n'],'待核' if '待核' in msg else '已核',msg)
assert get('SpEffectParam',350200)['changeHpPoint']==-2 and get('SpEffectParam',350200)['motionInterval']==1
assert [(eff(i).get('changeHpRate'),eff(i).get('changeHpPoint'),eff(i).get('changeMpPoint')) for i in (350301,361101,350502,350602)]==[(-3,-30,None),(None,None,-3),(-10,-85,None),(None,None,-15)]
assert get('SpEffectParam',311000)['itemDropRate']==.75 and eff(360500)['targetPriority']==.1
b['ledger29']=ledger
for name,rr in [('核验明细',ledger),('仅待核',[r for r in ledger if r[2]=='待核']),('动作差异',[r for r in ledger if r[0] in ('动作','段序')])]:
 dump(name,[['分类','条目','状态','依据']]+rr)
print(collections.Counter((r[0],r[2]) for r in ledger))
for name,data in [('data',db),('battle',b)]:
 (dest/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')

