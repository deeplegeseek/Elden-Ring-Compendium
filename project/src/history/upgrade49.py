from pathlib import Path
base=Path('history/base49')
def extra(n):return Path('history/'+n).read_text('utf-8-sig')
for path in base.rglob('*'):
 if not path.is_file() or path.suffix=='.json':continue
 f=path.relative_to(base).as_posix().replace('desktop316','desktop317')
 s=path.read_text('utf-8-sig').replace('3.16','3.17').replace('release316','release317').replace('desk316','desk317').replace('desktop316','desktop317')
 if f=='site/battle.js':
  a=['']+s.splitlines()
  def r(i,x,y):
   assert x in a[i],(i,x)
   a[i]=a[i].replace(x,y)
  r(190,'compute(c)','compute({...c,casting49:true})')
  r(765,'goods44:F.goods44','goods44:F.goods44,...(F.goods44==="G2001710"?{quick49:!!F.quick49,distance49:F.distance49??0}:{})')
  a[972]+="\n if(s.kind==='goods'&&s.goods44==='G2001710')return spear49(s).sp"
  a[999]+="\n let smileEnd49=0,eternalWake49=null"
  a[1090]+="""
   if(F.wake49&&eternalWake49!=null){
    if(elapsed>=eternalWake49){notes.push(t('按假设已苏醒','Awake under selected assumption'));eternalWake49=null}
    else{
     if(eternalWake49===Infinity&&v?.[0]>0)eternalWake49=elapsed+5
     if(Number.isFinite(eternalWake49))notes.push(t('永眠受击后假设苏醒时刻 ','Estimated wake after eternal sleep hit at ')+round(eternalWake49)+' s')
     if(m?.crit41)notes.push(t('永眠本身不保证可处决，仅按有其他处决条件计算','Eternal sleep alone does not grant a critical. Assumes separate eligibility.'))
    }
   }"""
  for i in [1025,1036]:
   if 'stat.forEach' in a[i]:a[i]='     eternalWake49=null;'+a[i]
  a[1184]="        if(k===4&&F.wake49&&u.sleep48===2)eternalWake49=Infinity\n"+a[1184]
  a[1077]+="""
   if(b.tal.includes('A8160')&&elapsed<smileEnd49){
    effects41.nearSleep49=true
    notes.push(t('托莉娜的微笑 ×1.2 · 剩余 ','St. Trina’s Smile ×1.2 · remaining ')+round(smileEnd49-elapsed)+' s')
   }
   if(s.move?.includes('Hit 1 only'))notes.push(t('仅计第一段，第二段缺参数','First hit only. Missing second attack record.'))"""
  a[1184]="""        if(k===4&&b.tal.includes('A8160')&&!F.farSleep49){
         smileEnd49=elapsed+B.smile49.seconds
         notes.push(t('触发托莉娜的微笑 · 后续动作 30 秒','St. Trina’s Smile triggered · 30 s for subsequent actions'))
        }
"""+a[1184]
  r(1283,"'whole44',","'wake49','whole44',")
  r(1283,"'proc43',","'farSleep49','proc43',")
  r(1496,'return k.replace','return k.replace("Hit 1 only","仅第一段").replace')
  r(1527,'post=1','post=smileRate49(c)')
  for i in [1794,1810,1811]:r(i,'F.whole44?','F.whole44!==false?')
  r(1784,'5 把镰刀副手第 5 击、咒剑士圆刃刀倒地刺击未匹配。','5 把镰刀副手第 5 击缺少行为记录。咒剑士圆刃刀倒地刺击仅第一段可算。')
  r(1784,'Unmatched: fifth offhand strike of five reapers, Curseblade’s Cirque ground stab.','Unavailable: fifth offhand strike of five reapers and second ground stab hit of Curseblade’s Cirque.')
  r(1807,'let h=ruleUI46(a)','let h=smileUI49()+ruleUI46(a)')
  r(1810,'争议对照 · 采用整笔修正（默认仅修正百分比，固定值是否受影响待核）','默认整笔修正 · 取消勾选仅修正百分比。拉塔恩一周目社区样本支持整笔，其余目标仍可对照。')
  r(1810,'Alternative model · also scale flat damage (default scales HP fraction only)','Scale entire burst (default, matches NG Radahn community sample). Uncheck for HP part only.')
  a[1814]+="\n h+=burstUI49(p.events)"
  r(1919,'g=B.goods44[key]','g=B.goods44[key],step={}')
  a[1925]=""" const h=key==='G2001710'?spear49(step):null
 const hit=damage(e,h?vec.map(x=>x*h.attack):vec,g.type).map(x=>x*smith*smileRate49(c)*(h?(e.harpoon47||1):1))"""
  r(1926,'g.sa*','g.sa*(h?(h.travel>=B.spear49.life?0:h.rate):1)*')
  r(1939,'return extraValid46(s)',"return (s.quick49===undefined||typeof s.quick49==='boolean')&&(s.distance49===undefined||Number.isFinite(s.distance49)&&s.distance49>=0&&s.distance49<=150)&&extraValid46(s)")
  r(1943,'delete F.more46','delete F.distance49;delete F.quick49;delete F.more46')
  r(1944,'throw44(b,e,key,g)','throw44(b,e,key,g,F)')
  r(1959,'未计库存、精力、','未计库存、鱼叉以外道具精力、')
  r(1959,'Inventory, stamina,','Inventory, non-harpoon stamina,')
  r(1960,"'Atk',","'Atk',t('共享命中记录','Shared hit list'),")
  r(1960,'id,x.atkId_Bullet,','id,x.atkId_Bullet,x.shared49,')
  r(2025,'s.goods44,g)','s.goods44,g,s)')
  r(2033,'return item31(s.goods44)',"""return item31(s.goods44)+(s.goods44==='G2001710'?(s.quick49?tx30(' · 提前投出',' · Early'):tx30(' · 蓄满',' · Full'))+' · '+(s.distance49??0)+' m':'')""")
  r(2089,'镰刀副手第 5 击未匹配，暂不计入。','镰刀第五段动画引用 404、405，缺少对应行为，仅列前四击。')
  r(2089,'Fifth offhand reaper hit unavailable.','Reaper animation 5 lacks behaviors 404 and 405. Hits 1–4 available.')
  r(2089,'咒剑士圆刃刀倒地刺击未匹配。','咒剑士圆刃刀倒地刺击仅计算第一段。第二段引用的攻击 6400531 缺失。')
  r(2089,'Ground stab unavailable for Curseblade’s Cirque.','Cirque ground stab includes hit 1 only. Attack 6400531 is missing.')
  a[1958]+="""+ '<label><input type="checkbox" '+(F.wake49?'checked':'')+' onchange="F.wake49=this.checked;fight()">'+t('社区假设 · 易睡 Boss 永眠后首次受到直伤，再过 5 秒苏醒。仅标记时间轴，不改变伤害或处决资格。','Community scenario · susceptible boss wakes 5 s after first direct hit following eternal sleep. Timeline only, no damage or critical override.')+'</label>'"""
  a[2108]=" if(key==='G2001710')h+=spearUI49()+'<small>'+t('未收录的弱点 NPC 编号数 ','Weakness NPC IDs outside target list ')+Object.keys(B.weakMissing48).length+'</small>'"
  a[2121]+="+sharedUI49(base,g)"
  a[2136]+="""
  h+='<label>'+t('估算持续接触秒数（最少一次）','Estimated contact seconds (minimum one hit)')+'<input type="number" min="0" max="'+q.life+'" step="0.01" placeholder="0–'+q.life+'" onchange="contactSeconds49(this,'+g.bullet+','+q.life+','+span+')"></label>'"""
  r(2147,'throw44(b,e,key,x)','throw44(b,e,key,x,F)')
  r(2152,'蓄力和距离衰减未计。','按所选出手和飞行距离试算。')
  r(2152,'Charge and distance excluded.','Charge and flight distance estimated.')
  a[2154]=" if(['G640','G2000740'].includes(key))h+=t('托莉娜的微笑需实际触发睡眠或永眠，单纯累积不生效。可在时间轴切换范围假设。','St. Trina’s Smile needs a sleep proc, not just buildup. Adjust proximity on the timeline.')"
  s='\n'.join(a[1:])+'\n'+extra('combat49.js')
 if f=='site/logic.js':s=s.replace("if(id==='A8160'){","if(id==='A8160'){\n   if(b.segment41||b.casting49)continue")
 if f=='build.py':s=s.replace("'history/desktop317.py'","'history/desktop316.py','history/desktop317.py','history/base49','history/data49.py','history/upgrade49.py','history/combat49.js','history/check49.txt'",1)
 if f=='tests/run.py':
  s=s.replace("hit.proc43.burst===730","hit.proc43.burst===721&&hit.proc43.events[0].pct===730")
  i=s.index(' assert not errors',s.index('3.17 shared paths'))
  s=s[:i]+extra('check49.txt')+'\n'+s[i:]
 if f in ('tests/installed.py','history/desktop317.py'):s=s.replace('proc43.burst===322','proc43.burst===313')
 if f=='history/desktop317.py':
  s=s.replace(" print('3.17 installed site PASS')",""" p.locator('select[onchange*="F.goods44=this.value"]').first.select_option('G2001710',force=True)
 p.locator('select[onchange*="F.quick49"]').first.select_option('1',force=True)
 dist=p.locator('input[onchange*="F.distance49"]').first
 dist.fill('65');dist.press('Tab')
 assert ev("draft31.quick49&&draft31.distance49===65&&calculate31([draft31],target()).sp===12")
 ev("F.steps31=[structuredClone(draft31)];saveFight()")
 p.reload();p.wait_for_selector('#lang30')
 assert ev("()=>{go('fight');validate32(snapshot32());return F.steps31[0].quick49&&F.steps31[0].distance49===65}")
 print('3.17 installed site PASS')""")
 if f=='BUILD.md':s=s.replace('history/base48 保存 3.15','history/base49 保存 3.16').replace('data48.py','data49.py').replace('upgrade48.py','upgrade49.py')
 if f=='安装包工程/使用说明.txt':
  s+="""
3.17 鱼叉旧组合沿用蓄满、30 米以内。飞行距离按直线估算。睡眠护符可按时间轴触发，默认假定在 7 米内。异常爆发默认整笔修正，保留旧选项和双列。咒剑士倒地刺击只算第一段。
3.17 Legacy harpoon steps assume full charge within 30 m. Linear flight estimate. Sleep talisman assumes proximity within 7 m by default. Burst estimates now scale the whole amount unless explicitly set otherwise. Cirque ground stab includes hit 1 only.
"""
 Path(f).write_text(s,'utf8')
