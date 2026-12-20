from pathlib import Path
base=Path('history/base50')
def extra(n):return Path('history/'+n).read_text('utf-8-sig')
for p in base.rglob('*'):
 if not p.is_file() or p.suffix=='.json':continue
 f=p.relative_to(base).as_posix().replace('desktop317','desktop318')
 s=p.read_text('utf-8-sig').replace('3.17','3.18').replace('release317','release318').replace('desk317','desk318').replace('desktop317','desktop318')
 if f=='site/ui.js':
  s=s.replace("'3.14.0','3.18.0'","'3.14.0','3.15.0','3.16.0','3.17.0','3.18.0'")
  s=s.replace(" if(f&&!resolve35(f))",""" if(f&&Number(doc.appVersion.split('.')[1])<17&&f.whole44===undefined)f.whole44=false
 if(f&&!resolve35(f))""")
  s=s.replace("if(!confirm(t('仅恢复可信备份。","""if(!confirm((doc.appVersion!==B.meta.appVersion?t('旧备份将按新版规则重算。3.16 及以前未选择的爆发公式保留仅百分比，3.17 起默认整笔。睡眠护符未选范围默认关闭，重力石共享段限一次。','Older backups recalculate. Unset burst option keeps HP-only through 3.16 and whole from 3.17. Unset sleep proximity is off. Shared gravity wave capped at one.')+'\\n':'')+t('仅恢复可信备份。""")
 if f=='site/battle.js':
  a=['']+s.splitlines()
  def r(i,x,y):
   assert x in a[i],(i,x)
   a[i]=a[i].replace(x,y)
  r(765,'distance49:F.distance49??0','distance49:F.distance49??30')
  r(2200,'F.distance49??0','F.distance49??30')
  a[1004]+='\n'+extra('status50.js')
  a[1019]='   drain50(elapsed)\n'+a[1019]
  for i in (1027,1038):r(i,'eternalWake49=null;', 'queue50.length=0;eternalWake49=null;')
  r(1080,'elapsed<smileEnd49','elapsed>=startSmile50&&elapsed<smileEnd49')
  a[1098]="""   if(eternalWake49!=null){
    if(eternalWake49===Infinity&&v?.[0]>0){
     eternalWake49=round(elapsed+5)
     trace50.push([elapsed,t('首次直伤，假设保护期至 ','First direct hit. Assumed protection until ')+eternalWake49+' s'])
    }
    if(Number.isFinite(eternalWake49))notes.push(t('假设保护期至 ','Protection scenario until ')+eternalWake49+' s')
    if(m?.crit41)notes.push(t('永眠不提供处决资格。此步仅假设另有处决条件。','Sleep does not establish eligibility. Separate critical opening assumed.'))
   }"""
  for i in range(1099,1106):a[i]=''
  a[1162]+=";if(k===4&&!u.v&&eternalWake49==null)delete u.sleep48"
  a[1181]+="""
       if(k===4||k===0&&s.kind==='goods'&&s.goods44==='G3580'){
        const side=m.hands39?.[seg]==='L'||m.left41?s.left39:s
        const eternal50=s.kind==='goods'?eternal(s.goods44):s.kind==='spell'?eternal(s.spell):eternal(side?.weapon)||eternal(side?.coat)
        const node=m.goods44&&B.goods44[s.goods44].graph[track?.[3]]
        const offset=node?.isEndlessHit?seg-m.tracking42.findIndex(x=>x[3]===track[3]):0
        const at=round(elapsed+(offset?offset*node.dmgHitRecordLifeTime:0))
        const x={at,start:elapsed,amount:added,k,phase,eternal50,max:active.maximum||active.hp,step:i+1,rep:n+1,hit:seg+1,id:source?.[1][k],notes}
        if(at>elapsed)queue50.push(x);else contact50(x)
        continue
       }"""
  for i in [1185,1186,1187,1188,1199,1200,1201,1202,1203]:a[i]=''
  a[1209]="   if(queue50.length)queue50.sort((a,b)=>a.at-b.at)\n"+a[1209]
  a[1215]=""" const tail50=queue50.at(-1)?.at
 if(tail50!=null)drain50(tail50)
 procs.sort((a,b)=>a.at-b.at)
 const proc43=procTotals43(procs,Math.max(elapsed,tail50??0))"""
  r(1216,'procs,elapsed','procs,Math.max(elapsed,tail50??0)')
  r(1217,'return {bars45','return {trace50,bars45')
  r(1827,'let h=smileUI49()',"""let h=timeline50(a)+smileUI49()""")
  a[1828]=" h+='<small>'+t('爆发公式 · ','Burst model · ')+(F.whole44!==false?t('整笔修正（3.17 起默认，非全部目标实证）','Whole (default since 3.17, not verified for every enemy)'):t('仅百分比修正（旧公式）','HP portion only (legacy)'))+'</small>'"
  r(1830,'默认整笔修正','采用整笔修正')
  r(1948,'h.travel>=B.spear49.life','h.expired')
  r(1975,'<input type="number"',"""<input '+(capped50(g)?'readonly ':'')+'type="number" """.strip())
  r(1966,'n=F.contacts45||1','n=count50(g,F.contacts45||1)')
  a[1980]=a[1980].split("+ '<label>")[0]
  r(2040,'s.contacts45||1','count50(first,s.contacts45||1)')
  r(2041,'[g,s.more46[g.bullet]]','[g,count50(g,s.more46[g.bullet])]')
  r(2055,"(s.distance49??0)+' m'","(s.distance49==null?tx30('旧档 · 30 米内','Legacy · within 30 m'):s.distance49+' m')")
  r(2067,"min=\"0\" max=\"200\"","min=\"0\" max=\"'+(capped50(x)?1:200)+'\"")
  r(2067,"(F.more46?.[x.bullet]||0)","count50(x,F.more46?.[x.bullet]||0)")
  r(2067,'Math.min(200,',"Math.min('+(capped50(x)?1:200)+',")
  a[2088]+="\n let visits50=0"
  a[2090]+="\n  if(++visits50>4096)throw new Error('Projectile path budget exceeded')"
  a[2144]=" if(rows.length>1&&g.bullet!==210313000){"
  r(2111,'镰刀第五段动画引用 404、405，缺少对应行为，仅列前四击。','镰刀动画 35040 引用 404、405，行为未匹配，第五段能否出手待核。')
  r(2111,'第二段引用的攻击 6400531 缺失。','后续事件引用 6400531，攻击表无记录，未计入。')
  a[2143]+="""
 if(capped50(g))return h+'<small>'+t('106 是路径引用合计。22 个节点共享命中记录，保留 99 秒。对当前目标按本段一次估算，旧组合也按此上限重算。','106 path references. 22 nodes share hit records for 99 s. Estimate one wave hit per target per use, including imported steps.')+'</small>'"""
  r(2157,"+gross:'')","+gross+window50(g,n,span):'')")
  r(2193,'const damp=travel>=p.life?','const expired=travel>=p.life-1e-8,damp=expired?')
  r(2195,'return {sec','return {expired,sec')
  r(2203,'p.travel>=B.spear49.life','p.expired')
  r(2202,'未计抛物线、地形与目标移动。','未计重力、地形、目标移动和格挡。斧护符对应 100 类，鱼叉仅 119 类，未计斧护符。')
  r(2202,'and target motion.','target motion and blocking. Axe Talisman (100) excluded. Harpoon has category 119 only.')
  r(2211,"F.farSleep49?'':'checked'","F.farSleep49===false?'checked':''")
  a[2212]="""  t('7 米是睡眠弹 1010 的半径，护符范围待核。默认关闭自动触发。勾选后按当前目标睡眠或永眠触发时点计 30 秒，对敌伤害 ×1.2，从随后起手的动作生效。同一动作内不拆段。自身或友军触发请用配装预触发。','7 m is bullet 1010 radius, not a confirmed talisman range. Off by default. Target sleep grants ×1.2 for 30 s from estimated proc, on subsequent moves only. Manually preactivate for self or allies.')+'</small></div>'"""
  r(2218,'同一目标可能只结算一次。手动输入的是去重后命中次数。','仅统计本攻击段的共享节点。保留期内同目标可能去重，连续命中弹可按短窗口续算。')
  r(2218,'Concurrent hits may count once. Enter hits after deduplication.','Counts cover this attack only. Shared hits may merge within retention. Repeating shots can recur after expiry.')
  s='\n'.join(a[1:])+'\n'+extra('combat50.js')
 if f=='build.py':s=s.replace("'history/desktop318.py'","'history/desktop317.py','history/desktop318.py','history/base50','history/status50.js','history/combat50.js','history/upgrade50.py','history/check50.txt'",1)
 if f=='tests/run.py':
  s=s[:s.index(' const fields=[...app.querySelectorAll(\'[data-contact47]')]+""" check(!app.querySelector('[data-contact47]')&&calculate31([{...draft31,contacts45:106}],target()).hp===throw44(b,target(),'G3060').hp,'fan dedup')
"""+s[s.index(" F.goods44='G2000740';cloud48(true)"):]
  s=s.replace('manual 106','dedup 106').replace('sleep={...draft31,gap:1},sequence=[sleep,{...z,gap:29}','sleep={...draft31,gap:3},sequence=[sleep,{...z,gap:30}').replace("includes('6 s')","includes('8 s')")
  i=s.index(' assert not errors',s.index('3.18 charge, distance'))
  s=s[:i]+extra('check50.txt')+'\n'+s[i:]
 if f=='tests/installed.py':
  s=s.replace("   assert 'desk.combat2' in data['state']", """   assert 'desk.combat2' in data['state']
   assert page.evaluate('''doc=>[15,16,17,18].every(n=>{
    const x=structuredClone(doc);x.appVersion='3.'+n+'.0'
    const c=JSON.parse(x.state['desk.combat2']);delete c.whole44;x.state['desk.combat2']=JSON.stringify(c)
    return (validate32(x)['desk.combat2'].whole44!==false)===(n>=17)
   })''',data)
   print('3.15-3.18 backup migration PASS',flush=True)""")
 if f=='BUILD.md':s=s.replace('history/base49 保存 3.16','history/base50 保存 3.17').replace('data49.py','data49.py 后将 battle.json 的 smile49.radius 改为 bulletRadius，更新两份数据版本为 3.18.0').replace('upgrade49.py','upgrade50.py')
 if f=='安装包工程/使用说明.txt':
  s=s.splitlines()[0]+'\n'+'\n'.join(x[4:].lstrip(' ·　') if x.startswith('3.18') else x for x in s.splitlines()[1:] if not x.startswith(('3.18 鱼叉','3.18 Legacy harpoon')))+'\n'
  s+="""
战斗模拟 · 3.18
支持导入 3.15、3.16、3.17 备份。3.16 及以前导入时未记录的爆发选项沿用仅修正百分比。3.17 起默认整笔修正，已保存的选择优先。无版本的本地状态以结果栏显示为准。
重力石共享波对单个目标只计算一次，旧组合自动重算。鱼叉未填距离的旧步骤按 30 米内计算。连续接触时点和自然恢复为估算。睡眠护符需手动开启附近假设，7 米为弹道半径。永眠保护实验不会自动判定处决资格。
Combat · 3.18
Backups through 3.16 retain HP-only burst scaling when unset. 3.17 and later default to whole scaling. Saved choices take priority. Shared gravity waves count once per target. Legacy harpoons assume within 30 m. Cloud timing and recovery are estimates. Sleep proximity requires opt-in. The wake experiment does not grant critical eligibility.
"""
 Path(f).write_text(s,'utf8')
