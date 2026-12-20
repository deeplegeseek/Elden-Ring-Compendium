exec(open('audit27.py',encoding='utf-8-sig').read().split('seen=set()')[0].replace("site=root/'RingDesk/site'","site=Path('site')"))
dest=site/'battle.json';snap=d/'release25.json'
if not snap.exists():snap.write_bytes(dest.read_bytes())
b=json.loads(snap.read_bytes())
def num(s):
 try:return float(s.replace(',','').replace('%',''))
 except:return None
q=next(Path('../../work/handoff').rglob('enemy_ng_qa.csv'))
source=[r for r in list(csv.reader(q.open(encoding='utf-8-sig')))[1:] if len(r)>=46 and num(r[6]) and num(r[2]) and all(num(r[i])!=None for i in [*range(9,17),*range(18,26)])]
assert len(source)==len(b['enemies'])
for e,r in zip(b['enemies'],source):
 assert [e['id'],e['place'],e['n'],e['cut'],e['hp']]==[r[2],r[0],r[1],list(map(num,r[18:26])),num(r[6])]
 if r[3].isdigit() and int(r[3])>0:e['chara']=int(r[3])
from erlib import msb
maps={};cross=[];ledger=[]
outside=(d/'npc28.md').read_text('utf-8-sig')
for m,name,n,k in found:
 if m not in maps:
  f=msb.load(dcx.decompress(modfiles.read(dvd,None,'/map/mapstudio/'+m+'.msb.dcx'),oodle=helper))
  maps[m]={label:(f.i32(p+f.i64(p+104)+12),f.i32(p+f.i64(p+104)+24)) for p,label in f.entries('PARTS_PARAM_ST') if f.i32(p+12)==2}
 assert maps[m][name]==(n,k)
def emit(key,zh,label,status,why,proof,external,local):
 ledger.append([status,key,zh,label,why,external,local,proof])
 return [status,label,why]
for row in tab('359项多方核对'):
 old,cat,key,zh,label,ext,local,why,proof=row
 status='参数已核' if old=='参数已核' else '机制待核'
 if key.isdigit():
  es=[e for e in b['enemies'] if e['id']==key and e['place'] in label.split(' / ') and e['cut']==ast.literal_eval(ext)]
  assert es,(key,label)
  n=int(key);details=[]
  for e in es:
   k=e.get('chara',-1)
   pair=[(m,name) for m,name,i,j in found if i==n and j==k]
   if cat=='配置归属待核':
    assert pair
    gear=armor(k);v=ar(k);assert matches(v,e['cut'])
    m,name=pair[0];gist=any(line.startswith(m+' '+name+' ') and 'npc '+key+' chara '+str(k)+' ' in line+' ' for line in outside.splitlines())
    details.append(str(k)+' '+name)
    cross.append([key,e['n'],m,name,k,gear,v,e['cut'],'外部名单吻合' if gist else '仅本机地图与原始表'])
    status='参数已核';why='原表 Chara_ID 与本机地图、初始装备一致，八项减伤复算吻合。按配置区分，不推断剧情阶段。'
   if cat=='空装备待核':
    assert pair and armor(k)==[-1]*4 and abs(get('NpcParam',n)['thunderDamageCutRate']-1.25)<1e-6
    why='人形配置未穿防具，社区综合雷减伤为 0%，本机 NPC 基础雷减伤为 −25%。模拟沿用人形综合值，实际变身后继承关系待核。'
   if cat=='基础ID推算':
    why='本机防具 ID 末两位为 09，未找到对应行。按末两位 00 的基础装备复算吻合，引擎是否这样取值待核。'
   if cat=='缺防具行':
    why='本机初始配置引用 160200，但防具表无此行。跳过该手部装备可复算社区值，实际缺行处理待核。'
   e['audit28']=[status,'减伤核对',why]
   if pair and k>0:e['gear28']=[pair[0][0],pair[0][1],armor(k)]
  if details:proof+=' · '+' / '.join(details)
  if old=='待核':emit(key,zh,label,status,why,proof,ext,local)
  continue
 x=b['items'][key]
 if key.startswith('W'):
  action=next(r[3] for r in tab('仅争议项_动作与物品') if r[1]==key and label.startswith(r[3]+' '))
  if cat=='重叠判定':why+='。按事件起点排列，各段是否接触由目标位置决定。'
  if cat=='额外判定':
   assert get('AtkParam_Pc',2200141)['atkPhysCorrection']==0
   why='判定 141 的通用攻击行 2200141 物理倍率为 0，附带效果 1665。仅将判定 140 计作直伤，前段是否接触及触发效果待核。'
  if cat=='分支选择' and old=='待核':
   j=160 if 'Jumping' in action else 180
   h=101421000+j;assert not get('BehaviorParam_PC',h)
   common=get('BehaviorParam_PC',101400000+j)['refId'];alt=get('BehaviorParam_PC',h+200)['refId']
   why=f'本机判定 {j} 在专属组 1421 缺行，按通用攻击 {common} 估算。专属判定 {j+200} 对应 {alt} 可复现社区值，实际分支待核。'
  if cat=='资料来源':status='来源待核';why='末段固定采用本机 80% 和 8.25。社区 100% 和 5 的来源未确认。'+('该武器只见于本次核对的 1.17.2 表。' if key=='W64530000' else '从 1.12 到 1.17.2 核对的六版社区表均沿用此值。')
  x.setdefault('moves28',{})[action]=[status,action,why]
 else:
  if key in ('G6940','G6230'):status='来源待核'
  if key=='G11017':
   assert 'before the explosion happens' in (d/'fxG11017.html').read_text('utf8')
   why='Fextralife 将 3.2 秒写为爆炸前延迟。本机效果链从生效至触发为 2.9 秒，0.3 秒弹道寿命另计。网页起算点与差值原因待核。'
   status='来源待核';x['review'][1]=why
  if key=='G7500':why='本机普通精力 32、蓄满 42。Eldenpedia 标为两者均 42。模拟采用本机字段，实际扣除待核。'
  if key in ('A1021','A1022'):x['wiki'][-1]='本机与分级资料页一致'
  x['audit28']=[status,label,why]
 if old=='待核':emit(key,zh,label,status,why,proof,ext,local)
assert len(ledger)==36 and len(cross)==8
head='核验状态 编号 名称 项目 判定依据与限制 社区 本机或计算 证据'.split()
report('2.6原36项复核',head,ledger)
report('2.6仍待核',head,[r for r in ledger if r[0]!='参数已核'])
report('2.6角色配置对照','NPC 原表名称 地图 实体 角色配置 防具 本机复算 社区值 旁证'.split(),cross)
b['review28']=ledger
print(collections.Counter(r[0] for r in ledger),len(maps),len(cross))
dest.write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')


