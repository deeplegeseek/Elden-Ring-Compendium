from pathlib import Path
base=Path('history/base44')
def read(f):return (base/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','BUILD.md']:
 s=read(f).replace('release311','release312')
 if f in ['app.py','安装包工程/make.py','BUILD.md','安装包工程/使用说明.txt']:
  for p in ['图鉴与配装 · ','Elden Ring Compendium ','法环研习录 ']:s=s.replace(p+'3.11',p+'3.12')
 else:s=s.replace('3.11','3.12')
 if f=='安装包工程/使用说明.txt':s=s.replace('3.11 ','3.12 ').replace('Python 3.12 或 3.12','Python 3.11 或 3.12')
 if f=='build.py':s=s.replace("suites=['tests/run.py'", """inputs+=['localmotion.py','battle_data.py','extract.py','history/AttackElementCorrectParam.xml','history/base43','history/base44','history/deployed43.py','history/upgrade44.py','history/combat44.js','history/data44.py','history/check44.txt']
suites=['tests/run.py'""")
 if f=='tests/run.py':s=s.replace(' assert not errors,errors',Path('history/check44.txt').read_text('utf-8-sig')+'\n assert not errors,errors')
 if f=='site/ui.js':
  s=s.replace(" if(o.t==='大卢恩')s+=", """ if(B.goods44[o.id])s+=btn(tx30('用此道具模拟','Simulate consumable'),"F.mode='goods';F.goods44='"+o.id+"';F.buff41=false;go('fight')")
 if(o.t==='大卢恩')s+=""")
  s=s.replace("'3.10.0','3.12.0'","'3.10.0','3.11.0','3.12.0'").replace("'weapon','spell','skill','events'","'weapon','spell','skill','events','goods'").replace("   if(s.kind==='weapon'&&!s.ammo","   if(s.kind==='goods'&&(!Object.hasOwn(B.goods44,s.goods44)||s.parts||s.ammo||s.buff41||s.art33!=null))fail()\n   if(s.kind==='weapon'&&!s.ammo")
 if f=='BUILD.md':s+='\n3.12 使用 history/base44 为输入，先运行 history/data44.py 读取本机规则，再运行 history/upgrade44.py 更新界面、版本和回归测试。\n'
 write(f,s)
f='site/battle.js'
a=['']+read(f).splitlines()
def r(i,x,y):
 assert x in a[i],(i,x)
 a[i]=a[i].replace(x,y)
a[219]+="""
 if(F.mode==='events')F.mode='skill'
 const goods=F.mode==='goods'
 if(goods&&!Object.hasOwn(B.goods44,F.goods44))F.goods44='G300'"""
a[224]=" if(goods){input=goodsUI44(e)}else if(skills){"
r(278,'!magic','!goods&&!magic')
r(282,"btn(tx30('数据核验'","btn(tx30('高级数据查询','Advanced data'),'advanced44()')+' '+btn(tx30('数据核验'")
r(282,"opt('spell','魔法与祷告',F.mode)+opt('skill','当前战技与派生',F.mode)+opt('events','DLC 动画参数',F.mode)","opt('skill',tx30('战技及派生','Skills and follow-ups'),F.mode)+opt('spell','魔法与祷告',F.mode)+opt('goods',tx30('消耗道具攻击','Consumable attacks'),F.mode)")
r(282,"(magic?'':skillHint42())","(magic||goods?'':skillHint42())")
r(284,'(skills&&','(goods||skills&&')
a[459]="  if(group.length)html+=btn(tx30('高级数据查询 · 对应动画','Advanced data · linked animations'),\"advanced44('\"+group[0]+\"')\")"
a[748]+="\n if(s.kind==='goods')return item31(s.goods44)"
r(760,"if(F.mode===","if(F.mode==='goods')draft31={...data,goods44:F.goods44}\n else if(F.mode===")
a[800]+="""
 if(s.kind==='goods'){
  const v=throw44(c,e,s.goods44)
  return [v.hp,v.st,false,true,v.r,null,v.fire]
 }"""
r(805,'a.rows39]','a.rows39,a.hits.some(x=>x[2]>0)]')
r(809,'true,a.r]','true,a.r,null,a.hits.some(x=>x[2]>0)]')
r(539,'return {power','return {fire:valid&&vec[2]>0,power')
r(815,'estimate=false','estimate=false,fire=false')
a[817]+=";fire||=v.fire"
r(822,'s.ammo,r]','s.ammo,r,null,fire]')
r(854,"+esc(item31(","+(s.kind==='goods'?t('单次接触','One hit'):esc(item31(")
r(854,"s.left39.up:s.up)","s.left39.up:s.up))")
r(924,"kind==='spell'","kind==='goods'||kind==='spell'")
a[927]+="\n if(s.kind==='goods')return B.goods44[s.goods44].fp"
r(1214,"'events'","'events','goods'")
r(1215,"'point37'","'proc43','whole44','point37'")
a[1215]+="\n if(f.goods44!=null&&!Object.hasOwn(B.goods44,f.goods44))return false"
a[1615]+="""
 if(s.kind==='goods'){
  const g=B.goods44[s.goods44]
  if(!g.source[0].some(Boolean))return null
  const m=['Goods',[1],'',null,null,null,['',[[g.id,null,0,'',0,null,0]]],[0],[0]]
  m.tracking42=[[g.id,[0,0],false,g.bullet]];m.goods44=g;return m
 }"""
r(1223,'return alt?', 'return m.goods44?[0]:alt?')
s='\n'.join(a[1:])
def rep(x,y):
 global s
 assert x in s,x
 s=s.replace(x,y)
rep("if(m&&autoChain){","if(m&&!m.goods44&&autoChain){")
rep("}else if(m)prev=elapsed","}else if(m&&!m.goods44)prev=elapsed")
rep("if(m&&!raw41)notes","if(m?.goods44)notes.push(t('单次接触，不计连击点','One contact, no chain credit'));else if(m&&!raw41)notes")
rep("chain+=m[1].length","if(!m.goods44)chain+=m[1].length")
rep("const source=source43(track)","const source=m.goods44?.source||source43(track)")
rep("source?.[1][k]||B.weaponProc43","source?.[1][k]||!m.goods44&&B.weaponProc43")
rep("if(!limit){if(u.n)notes.push(t('后续抗性待核','Further thresholds unknown'));break}","if(!limit){notes.push(t(elements[k+5],names33[k])+t(' · 免疫或阈值缺失，仅列原始累积 ',' · immune or unknown threshold, raw only ')+round(added));continue}")
rep("if(F.cycle<=1)return 1","if(F.cycle<=1||!e.ng)return 1")
rep("function stance43(v){return v==null?null:round(v*cycle43()[0])}","function stance43(v,e=targets[F.target]){return v==null?null:round(v*(e?.ng?cycle43()[0]:1))}")
rep("stance43(st),r","stance43(st,e),r")
rep("round(stance*(calc.r.mul.saAttackPowerRate||1))","stance43(stance*(calc.r.mul.saAttackPowerRate||1),e)")
rep("const x=cycle43()","if(!e.ng)return '<p data-native>'+t('目标无周目记录，沿用一周目数值。','No journey data. Using first journey values.')+'</p>'\n const x=cycle43()")
rep("固定异常已关联 ","固定异常来源记录（非可用动作数） ")
rep(" · fixed buildup "," · fixed buildup records, not usable moves ")
rep("有阶段资料的 Boss","5 条同编号弹道效果未套给普通盾击或格斗术。有阶段资料的 Boss")
rep("Boss phase records","Five projectile effects excluded from same-ID melee hits. Boss phase records")
rep("katana42(c.weapon,left.weapon)&&m[5]","katana42(c.weapon,left.weapon)&&/^L1 /.test(key)&&m[5]")
rep("chosen=base.find(m=>m[0]===F.move)||base[0]","chosen=base.find(m=>m[0]===F.move)")
rep("if(F.mode!=='skill'||draft31?.kind","if(F.mode==='goods'){const v=throw44(c,e,F.goods44);return {values:[v.hp,v.st,false,true]}}\n if(F.mode!=='skill'||draft31?.kind")
rep("live&&(!u.once||m)","live&&(!u.once||raw41&&m)")
rep("return {at,k,id,rate,unit:Math.floor(max*p[1]*rate/100+1e-7)+p[2]","return {at,k,id,rate,unit:Math.floor((max*p[1]/100+(F.whole44?p[2]:0))*rate+1e-7)+(F.whole44?0:p[2])")
rep("const coats41={}","let frostBonus=0;const coats41={}")
rep("   if(s.buff41&&s.kind", """   if(F.proc43&&stat[3].lock43>elapsed&&v?.[0]>0){
    if(v[6]){delete stat[3].lock43;notes.push(t('火伤先解冻（估算）','Fire thaws first (estimate)'))}
    else {const extra=Math.floor(v[0]*(B.frost44[0]-1)+1e-7);frostBonus+=extra;notes.push(t('另算冻伤易伤 +','Frost bonus +')+extra)}
   }
   if(s.buff41&&s.kind""")
rep('return {built43,proc43:', 'return {frostBonus,built43,proc43:')
rep(" h+=table([t('直伤','Direct'),t('出血", """ h+='<label><input type="checkbox" '+(F.whole44?'checked':'')+' onchange="F.whole44=this.checked;fight()"> '+t('争议算法对照 · 目标倍率也作用于固定值（默认只修正百分比）','Alternative model · also scale flat damage (default scales HP fraction only)')+'</label>'
 h+=table([t('直伤','Direct'),t('冻伤易伤','Frost bonus'),t('出血""")
rep("a.hp,p.burst,p.dot","a.hp,a.frostBonus,p.burst,p.dot")
rep("a.hp+p.burst+p.dot","a.hp+a.frostBonus+p.burst+p.dot")
rep("t('次数','Ticks'),t('伤害','Damage')","t('已计 / 到期跳数','Ticks / full duration'),t('伤害','Damage')")
rep("v.unit,v.count,v.damage","v.unit,v.k<2?v.count+' / '+Math.floor(v.duration/v.period):v.count,v.damage")
rep("未计火焰解冻、冻伤易伤、过量扣血截断及事件免疫。","冻伤后 30 秒内后续动作直伤另加 20%，含火伤动作按先解冻估算。同一步不拆帧，未计过量扣血截断及事件免疫。")
rep("Thaw, vulnerability, overkill and scripted immunity excluded.","For 30s after frost, subsequent actions get +20% direct damage. Fire assumed to thaw first. No intra-step timing, overkill cap or scripted immunity.")
rep("不计异常伤害、换装耗时或资源耗尽","主结果不计异常伤害、换装耗时或资源耗尽")
rep("No proc damage, swaps or resource limits.","Main totals exclude proc damage, swaps and resource limits.")
rep("异常仅估算常规累积和匀速衰减，不含延迟、锁定、持续或触发伤害。","异常按匀速衰减估算，爆发与持续伤害见单独试算。")
rep("Normal buildup and uniform decay only. No delay, lockout, damage over time or proc damage.","Uniform decay estimate. Proc damage is shown separately.")
rep("tip+(u.status?", """tip+(u.once?t(' · 同手同武器下一次普通攻击。精力攻击倍率不计入削韧，战技继承未确认。',' · Next regular hit with this weapon. Stamina damage does not count as stance. Skill transfer unconfirmed.'):'')+(u.status?""")
rep("saAttackPowerRate||1)),r,res,lack,factor","saAttackPowerRate||1),e),r,res,lack,factor")
rep("stance43((sa*rate*.01+flat)*(r.mul.saAttackPowerRate||1))","stance43((sa*rate*.01+flat)*(r.mul.saAttackPowerRate||1),e)")
write(f,s+'\n'+Path('history/combat44.js').read_text('utf-8-sig'))



