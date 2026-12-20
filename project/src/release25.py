exec(open('history25.py',encoding='utf-8-sig').read())
assert len(history)==35 and sum(n for v,c,n in verify)==0 and len(verify)==5
assert hashlib.sha256((game/'regulation.bin').read_bytes()).hexdigest()==b['localRules']['sha256']
dest=Path('site/battle.json');snap=d/'release24.json'
if not snap.exists():snap.write_bytes(dest.read_bytes())
b=json.loads(snap.read_bytes())
report('25历史规则字段快照',['表','行','字段',*sorted(history)],[[*k,*[history[v][k] for v in sorted(history)]] for k in sorted(keys)])
report('25差分来源',['区间','Git对象SHA1','SHA256','源文件'],[[f.stem,refs[f.name],hashlib.sha256(f.read_bytes()).hexdigest(),'https://raw.githubusercontent.com/vawser/Smithbox/'+loadjson('smith')['sha']+'/src/Smithbox.Data/Assets/PARAM/ER/Upgrader%20Diffs/'+f.name] for f in reversed(diffs)])
b['audit25']=[[r[0],r[3],r[4],r[5],r[6],r[7],r[8],r[9],r[-1],r[1]] for r in out]
proof=[]
for r in spells:
 key=r[0];i=int(key[1:]);x=b['items'][key];m=get(M,i)
 charge=m['stamina_charge'];base=m['stamina']
 note=f"普通精力 {base}"+(f"，蓄满 {charge}" if charge else '')+'。'
 if i==6230:note+='35 个规则快照的普通与蓄力字段均未出现 36，按网页字段冲突处理。'
 else:
  prev=history['10330078'][M,i,'stamina']
  assert int(prev)==int(re.search('精力 (\\d+)',r[3])[1])
  note+=f'1.04 将普通精力从 {int(prev)} 调至 {base}。'
  if i==7500:note+='单页的 42 也等于当前蓄力值，不能确定网页取值口径。'
  if i==6940:note+='单页 31 与总表 41 不同，历版普通精力未见 31。'
  note+=f"1.07 将 FP 从 {int(history['10601000'][M,i,'mp'])} 调至 {m['mp']}。"
 x['review']=[r[3],note,[] if i==6230 else ['1.04','1.07']]
 x['wiki'][-1]='精力字段冲突' if i==6230 else '总表符合旧版数值'
 x['charge25']=charge
 proof.append([key,r[1],r[3],r[5],base,charge or '—',changes((M,i,'stamina')),changes((M,i,'stamina_charge')),changes((M,i,'mp')),note,r[8]])
report('25祷告精力','编号 名称 总表到本机 单页 普通 蓄满 普通沿革 蓄力沿革 FP沿革 结论 单页链接'.split(),proof)
tears=[]
for label,chain in [('11016 单用',[511070,511072,511074,511076]),('11017 单用',[511078,511079,511080,511081]),('同时使用',[511071,511073,511075,511077])]:
 assert all(get(S,u)['replaceSpEffectId']==v for u,v in zip(chain,chain[1:]))
 secs=[round(get(S,u)['effectEndurance'],3) for u in chain[:-1]]
 behavior=get(S,chain[-1])['behaviorId'];bullet=get(H,behavior)['refId'];aid=get('Bullet',bullet)['atkId_Bullet']
 life=round(get('Bullet',bullet)['life'],3)
 tears.append([label,chain,secs,round(sum(secs),2),behavior,bullet,aid,get(A,aid)['atkDark'],life,round(sum(secs)+life,2)])
report('25爆裂计时','配方 效果链 分段秒 触发秒 行为 弹道 攻击 圣基础 弹道寿命秒 理论终点秒'.split(),tears)
for i,r in enumerate(tears[:2]):b['items']['G'+str(11016+i)]['raw']={'爆炸触发延迟（秒）':r[3]}
x=b['items']['G11017'];x['wiki'][-1]='触发与结束时间分列'
x['review']=['单页 3.2 秒，效果触发 2.9 秒','2.9 秒后生成爆炸，弹道寿命 0.3 秒，两者之和为 3.2 秒。网页未说明计时终点。',[]]
guard=[]
for wid in [64500000,64520000,64530000]:
 key='W'+str(wid);x=b['items'][key]
 move=next(a for a in b['moves'][x['mv']]['2h'] if a[0]=='Guard Counter')
 for j,(i,t,start,end,p) in enumerate(sorted([r for r in evt(58) if r[0]==32700 and r[1]==1],key=lambda r:r[2])):
  w=get(W,wid);h=100000000+w['behaviorVariationId']*1000+p[2];aid=get(H,h)['refId'];a=get(A,aid)
  sa=round(w['saWeaponDamage']*a['atkSuperArmorCorrection']/100+a['atkSuperArmor'],4)
  assert [aid,a['atkPhysCorrection'],sa]==[move[6][1][j][0],move[1][j],move[6][1][j][2]]
  guard.append([items[key]['n'],j+1,start,end,p[2],h,aid,a['atkPhysCorrection'],sa])
 hist=[]
 for ver,state in sorted(history.items()):
  v=state[W,wid,'behaviorVariationId']
  if v==None:continue
  attack=state[H,int(v)*1000+100000382,'refId']
  if attack==None:continue
  mv=state[A,int(attack),'atkPhysCorrection'];sa=state[W,wid,'saWeaponDamage']*state[A,int(attack),'atkSuperArmorCorrection']/100
  assert (mv,sa)==(80,8.25),(ver,mv,sa)
  hist.append(ver)
 note=f'双持防御反击四段合计倍率 352%，基础削韧 33。判定 382 末段为 80% 和 8.25，{len(hist)} 个可比规则快照均未出现社区的 100% 和 5。'
 if wid==64520000:note+='1.14 改用独立行为组 6402，末段数值不变。'
 x['guard25']=note;move[6][2]=note
report('25双持防御反击','名称 段 起点帧0 终点不含 判定 行为 攻击 倍率 基础削韧'.split(),guard)
proof=[]
aliases={x['ID'][6:]:x['Name'] for x in loadjson('data24Animations') if x['ID'].startswith('c0000_')}
b['noFP25']={}
for sid,sec in [(214,663),(501,710),(502,711),(509,718),(4160,883),(5140,915)]:
 skill=b['skills'][str(sid)];low=set();normal=set()
 for i,t,start,end,p in evt(sec):
  if t not in (1,2,307) or i<40000:continue
  anim='a%03d_%06d'%(sec,i);judge=p[2];h=judge//1000*100000000+judge%1000
  lack='No MP' in aliases.get(anim,'')
  (low if lack else normal).add(h)
  if not lack:continue
  aid=get(H,h)['refId'];a=get(A,aid)
  assert get(H,h)['refType']==0 and any(z[:2]==[h,aid] for z in skill[2])
  ov=a['overwriteAttackElementCorrectId']
  if aid==300000885:
   text='FP 不足时的近身判定，面板倍率 100%，基础削韧 10。未启用追加基础攻击，不再加 100 物理。首段与追击分开计次。'
  else:
   if not a['isAddBaseAtk']:continue
   assert a['isDisableBothHandsAtkBonus'] and not a['atkPhysCorrection']
   rate='、'.join(['力气','灵巧','智力','信仰','感应'][j]+str(pct)+'%' for j,pct,q in b['element'][str(ov)][0])
   text=f"FP 不足，基础物理 {a['atkPhys']}，覆盖补正 {rate}，不计双持力气加成。"
  proof.append([skill[0],anim,aliases.get(anim),start,end,judge,h,aid,round(a['hit0_Radius'],2),a['hit0_DmyPoly1'],ov,text])
  b['specialNotes'][str(aid)]=text+' '+' / '.join(f'{r[1]} 第 {int(r[3])+1}–{int(r[4])} 帧' for r in proof if r[7]==aid)
 assert not low&normal
 b['noFP25'][sid]=sorted(low)
report('25特殊补正与判定','战技 动画 动作 起点帧0 终点不含 判定 行为 攻击 半径 挂点 覆盖表 规则'.split(),proof)
assert len(set(r[7] for r in proof))==7
print('noFP',b['noFP25'])
print('guard',x['guard25'],tears)
dest.write_text(json.dumps(b,ensure_ascii=False,separators=(',',':')),'utf8')
