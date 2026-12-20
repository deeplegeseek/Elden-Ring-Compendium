exec(open('audit27.py',encoding='utf-8-sig').read())
assert not errors
result=[]
for row0 in records:
 status,n,zh,en,place,ys,paths,match,missing=row0
 if status=='字段复现' and not any(ast.literal_eval(ys)):status='空装备待核'
 reason={'字段复现':'本机配置及效果可复算全部八项，精度按社区表。','空装备待核':'空装备按零计算可吻合，未排除变身状态影响。','缺防具行':'配置引用160200，本机缺该行。跳过后可复算，不作为已验证。','基础ID推算':'维克四件防具末位为9，按基础ID计算吻合，未证实引擎回退规则。','配置归属待核':'同一NPC有多组初始装备，至少一组吻合，尚不能唯一对应阶段。'}[status]
 result.append(['参数已核' if status=='字段复现' else '待核',status,n,zh or en,place,ys,str(match),reason,str(paths)])
ext={r['id']:r for r in loadjson('frame')['moves']}
for cat,key,zh,action,field,x,y,note,ref in tab('仅争议项_动作与物品'):
 status='待核'
 if key.startswith('W'):
  anim,ids=ref.split(' ',1);sec,i=map(int,anim[1:].split('_'));raw=ev(sec,i)
  clock=frame_clock(raw);events=sorted((clock(u)+1,clock(v),struct.unpack_from('<iii',p)[2]) for t,u,v,p in raw if t in (1,2))
  frame=ext.get(anim,{});mv=frame.get('damage',{}).get('mv')
  source=ref+' · 本机事件 '+str(events)+' · 外部帧表 '+str(frame.get('active','未收录'))+' · 首段倍率 '+str(mv)
  if cat=='分支选择':
   w=val('EquipParamWeapon',int(key[1:]),'behaviorVariationId')
   bh=[100000000+w*1000+j for u,v,j in events]
   if all(h in reg['BehaviorParam_PC'].off for h in bh):
    assert [val('BehaviorParam_PC',h,'refId') for h in bh]==ast.literal_eval(ids)
    assert val(A,ast.literal_eval(ids)[0],'atkPhysCorrection')==mv
    status='参数已核';note='对应动画判定直接关联本机行为 '+str(bh)+'。外部帧表支持首段，后续段按本机行为表。'
   else:note='专属行为组无直接行。通用行为组和帧表首段支持本机值，引擎回退机制仍待验证。'
  if cat=='额外判定':
   assert val(A,2200141,'atkPhysCorrection')==0 and mv==0
   note='动画另有判定141，通用行2200141为普通属性、物理倍率0、附带效果1665。不能按额外一次直伤处理，是否实际接触仍待核。'
  if cat=='资料来源':note='本机判定382为80%与8.25，外部帧表仅提供首段，社区末段100%与5的来源未证实。'
 else:
  path={'G6940':'Ancient_Dragons%27_Lightning_Spear','G7500':'Aspects_of_the_Crucible%3A_Tail','G6230':'Scouring_Black_Flame','G11017':'Ruptured_Crystal_Tear','A1021':'Viridian_Amber_Medallion_%2B1','A1022':'Viridian_Amber_Medallion_%2B2'}[key]
  source=ref+' | https://eldenring.wiki.gg/wiki/'+path
  if key.startswith('A'):
   assert round(val('EquipParamAccessory',int(key[1:]),'weight'),4)==.3
   status='参数已核';note='Eldenpedia 独立等级页及本机均为0.3。'
  else:
   note={'G6940':'本机与Eldenpedia均为29，Fextralife单页31的依据不明。','G7500':'本机普通32、蓄满42。Eldenpedia称两者均42，实际扣除未验证。','G6230':'本机与Eldenpedia均为29/38，Fextralife的36来源不明。','G11017':'本机与Eldenpedia支持2.9秒触发。另有0.3秒弹道寿命，Fextralife计时终点未注明。'}[key]
 result.append([status,cat,key,zh,action+' '+field,x,y,note,source])
head='状态 类别 编号 名称 场景或动作 社区值 本机值或复算记录 核验说明 证据'.split()
pending=[r for r in result if r[0]=='待核']
assert len(result)==359
report('359项多方核对',head,result)
report('多方复核后仅争议项',head,pending)
print(len(pending),collections.Counter(r[1] for r in pending))
