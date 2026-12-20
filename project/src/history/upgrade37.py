from pathlib import Path
import json,uuid,csv
def read(f):return (Path('history/base37')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
for f in ['site/data.json','site/battle.json']:
 d=json.loads(read(f));d['meta'].update(appVersion='3.5.0',schemaVersion=34,generated='2026-12-16')
 if 'enemies' in d:
  table=Path('enemy-ids.json')
  keys=json.loads(table.read_bytes()) if table.exists() else {e['key35']:str(uuid.uuid4()) for e in d['enemies']}
  if not table.exists():table.write_text(json.dumps(keys,sort_keys=True,indent=1),'utf8')
  for e in d['enemies']:
   e['legacy36']=e['key36'];e['key36']=keys[e['key35']]
  with open('../3.5_战技行为精力.csv','w',encoding='utf-8-sig',newline='')as out:
   w=csv.writer(out);w.writerow(['战技ID','名称','行为ID','引用ID','精力参数','判断'])
   for k,(name,_,rows,_) in d['skills'].items():
    costs={d['costs'][str(z[0])]for z in rows}
    if not rows:w.writerow([k,name,'','','','未匹配行为，消耗未知'])
    for i,j in sorted(set((z[0],z[1])for z in rows)):w.writerow([k,name,i,j,d['costs'][str(i)],'同耗按一次估算' if len(costs)==1 else '异耗，需分辨分支'])
 Path(f).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
for f in ['app.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/setup.iss','安装包工程/windows.spec','tests/installed.py','site/index.html','site/ui.js','site/link.js','tests/run.py']:
 s=read(f).replace('release34','release35')
 if f.endswith('.js'):
  s=s.replace("+' 3.4'","+' 3.5'").replace('Poise-3.4','Poise-3.5')
  if f.endswith('ui.js'):
   rep("['3.3.0','3.4.0'].includes(doc.appVersion)))","['3.3.0','3.4.0'].includes(doc.appVersion))||(doc?.schemaVersion===34&&doc.appVersion==='3.5.0'))")
   rep("   stepTitle31(s);roll31", """   if(s.cost37!=null&&(!Number.isInteger(s.cost37)||!s.parts?.some(([z])=>z[0]===s.cost37)))fail()
   stepTitle31(s);roll31""")
 else:s=s.replace('3.4','3.5')
 if f.endswith('.txt'):s+='\n3.5 叠乘和 byPoint 替代均为可选假设。战技行为参数不保证对应实际扣费。\\nOptional tier stacking and byPoint substitution are hypotheses. Behavior costs are estimates.\\n'.replace('\\n','\n')
 write(f,s)
f='site/battle.js';s=read(f)
rep('targets.findIndex(t=>t.key36===f.targetKey36)','targets.findIndex(t=>t.key36===f.targetKey36||t.legacy36===f.targetKey36)')
rep(" if(!Number.isInteger(f.target)||!targets[f.target])return false",""" else if(Number.isInteger(f.target))f.target=targets.findIndex(t=>t.legacy36?.endsWith(':'+f.target))
 if(!Number.isInteger(f.target)||!targets[f.target])return false""")
rep('缺少事件触发阈值','未核到事件触发阈值')
rep(" if(!raw)html+=btn('查看 35", """ if(!raw&&skill)html+=costTable37(skill)
 if(!raw)html+=btn('查看 35""")
rep('function choose33(s){',"""function costTable37(skill){
 const t=tx30,ids=[...new Set(skill[2].map(z=>z[0]))],rates=new Set(ids.map(id=>B.costs[id]))
 if(!ids.length)return '<p data-native>'+t('未匹配行为段，精力未知，不能按零处理。','No matching behavior. Stamina unknown, not zero.')+'</p>'
 return '<details data-native><summary>'+t('本机行为精力 · ','Local behavior stamina · ')+[...rates].join(' / ')+t('（实际扣费待核）',' (actual cost pending)')+'</summary>'+t('同耗按一次估算。异耗可在添加动作前选一个行为试算，FP 分支单独选择。','Equal costs count once. Choose one behavior to estimate mixed costs. FP branch is independent.')+table([t('行为编号','Behavior ID'),t('精力','Stamina')],ids.map(id=>[id,B.costs[id]??'—']))+'</details>'
}
function choose33(s){""")
rep(" return sel(t('本步消耗分支'", """ const ids=[...new Set(s.parts.map(([z])=>z[0]))].filter(id=>Number.isFinite(B.costs[id]))
 const pick=new Set(ids.map(id=>B.costs[id])).size>1?sel(t('精力试算 · 选择一次行为','Stamina estimate · one behavior'),opt(-1,t('待核，不计入','Unknown, excluded'),-1)+ids.map(id=>opt(id,'#'+id+' · '+B.costs[id],-1)).join(''),'draft31.cost37=+this.value<0?null:+this.value'):''
 return pick+sel(t('本步消耗分支'""")
rep(' const costs=new Set(ids.map(id=>B.costs[id]));',""" if(s.cost37!=null&&ids.includes(s.cost37))return B.costs[s.cost37]??null
 const costs=new Set(ids.map(id=>B.costs[id]));""")
rep('   const notes=[]\n   if(!missing','''   const notes=[]
   if(s.parts)notes.push(s.cost37!=null?t('精力行为试算 #','Stamina assumption #')+s.cost37:p==null?t('异耗或缺行为，精力未计','Mixed or missing stamina, excluded'):t('同耗按一次试算','Equal cost counted once'))
   if(!missing''')
rep('prev==null?b.stack:0)','prev==null?b.stack:0,s.gap)')
rep('points=result.points;prev=elapsed',"""points=result.points;prev=elapsed+result.offset
     if(result.overlap)notes.push(t('帧窗重叠，本步连击按同时命中估算','Overlapping windows, simultaneous chain estimate'))
     if(result.offset)notes.push(t('段间计时至 +','Segment timing to +')+round(result.offset)+'s')
     if(new Set(m[6][1].map(z=>z[0])).size<m[6][1].length)notes.push(t('同编号不同帧窗，假定全中','Same ID in separate windows, all assumed to hit'))""")
rep("if(m[6][1].some(z=>B.point36[z[0]]!==100))notes.push(rates36(m))","if(m[6][1].some((z,j)=>B.point36[z[0]]!==m.at(-1)[j]))notes.push(rates36(m,F.point37))")
rep('    const rates=m.at(-1)','    const rates=statusRates37(m,F.point37)')
rep('function rates36(m){',"""function statusRates37(m,alt){return alt?m[6][1].map(z=>B.point36[z[0]]):m.at(-1)}
function rates36(m,alt=false){
 if(alt)return tx30('实验 · byPoint 替代常规，未核实 ','Experimental · byPoint instead of normal ')+statusRates37(m,true).join('% / ')+'%'""")
rep(" choice('multi36'", """ choice('point37','异常试算 · 用 byPoint 替代常规列（作用待核）','Experimental buildup · substitute byPoint',false)+
 choice('frames37','连击按段间帧差试算（30 帧/秒）','Estimate chain timing from relative frames (30 fps)',false)+
 choice('multi36'""")
rep('近战叠乘试算，尚未实测。','近战实验叠乘，可能高估或低估。')
rep('Experimental melee stacking.','Experimental stacking may over- or underestimate.')
rep(" return limits36(e)+"," return (F.point37?'<p data-native class=\"gold\">'+t('实验 · 异常累计按 byPoint 替代常规列，不重复相乘','Experimental · byPoint replaces the normal rate')+'</p>':'')+limits36(e)+")
rep('只刷新落入的档位','只刷新落入的档位（10→30 不开首档，低于45直达60时同时开第三档）')
rep('同一动作共用时间。','默认同时计时。开启帧差后以首段为零点，跨度达到动作间隔时退回同时计时。')
rep('Ordered by start frame at one action time.', '10→30 skips tier 1. Below 45→60 starts tier 3 too. Default simultaneous. Frame mode uses first contact as zero, falling back to simultaneous if span reaches input gap.')
rep('延迟后按 13 点/秒估算','延迟后按 13 点/秒估算，未实测')
rep('Estimated 13/s after delay','Estimated 13/s after delay, untested')
rep("notes.push(t('架势恢复 ','Recovered ')", "notes.push(((F.autoStance34??!F.regen33)?t('未实测 13/s · ','Untested 13/s · '):'')+t('架势恢复 ','Recovered ')")
rep(" if(value===60)return true",""" if(value===60){
  if(prior<45)until[2]=time+1.5
  return true
 }""")
rep('until[tier-1]=round(time+1.5)','until[tier-1]=time+1.5')
rep('time,compare,initial){','time,compare,initial,gap=Infinity){')
rep(' let count=0,award=0\n for(const {i,gain} of gains36(m)){\n  const tiers=until.map((end,j)=>elapsed<end?j+1:0).filter(Boolean)',""" const groups=gains36(m),first=groups[0]?.start
 const timed=F.frames37===true&&groups.every(x=>Number.isFinite(x.start))
 const overlap=timed&&groups.length>0&&(groups.at(-1).start-first)/30>=gap
 let count=0,award=0,offset=0
 for(const {i,gain,start} of groups){
  const dt=timed&&!overlap?(start-first)/30:0
  const tiers=until.map((end,j)=>elapsed+dt+1e-8<end?j+1:0).filter(Boolean)""")
rep('   const prior=points\n   points=Math.min',"""   points=drain34(points,dt-offset);offset=dt
   const prior=points
   points=Math.min""")
rep('if(track35(until,prior,points,elapsed)){count++;tiers.push(4)}','if(track35(until,prior,points,elapsed+dt)){if(prior<45&&!tiers.includes(3))tiers.push(3);count++;tiers.push(4)}')
rep("id!=='G11013'||time<180","id!=='G11013'||time+dt<180")
rep('return {points,count,award,factors}','return {points,count,award,factors,offset,overlap}')
rep('elapsed<end?j+1:level','elapsed+1e-8<end?j+1:level')
write(f,s)

f='site/battle.js';s=Path(f).read_text('utf-8-sig')
rep(" const reason=e.auto34?", """ const reason=!(F.autoStance34??!F.regen33)?tx30('手动设置 ','Manual ')+(+F.regen33||0)+'/s':e.auto34?""")
rep("+'<br>'+t('异常仅估算", """+'<br>'+t('异常仅估算""")
rep("核对本机 superArmorRecoverCorrection。","核对本机 superArmorRecoverCorrection。279 条不自动恢复，其中 263 条缺延迟或上限、14 条速率为 0、2 条为特殊值 99。")
rep("t('本机 PlayerCommonParam","t('本机 PlayerCommonParam")
rep("+'<p>'+t('架势延迟" if "+'<p>'+t('架势延迟" in s else "'</p><p>'+t('架势延迟","'</p><p>'+(EN30?'279 excluded from automatic stance recovery (263 missing delay or threshold, 14 with rate 0, 2 with rate 99). ':'')+t('架势延迟")
rep(" if(!raw&&skill)html+=costTable37(skill)"," if(!raw&&skill)html+=costTable37(skill)")
rep("return '<details data-native><summary>'+t('本机行为精力", "return '<details data-native><summary>'+t('本机行为精力")
rep("t('同耗按一次估算。异耗可在添加动作前选一个行为试算，FP 分支单独选择。','Equal costs count once. Choose one behavior to estimate mixed costs. FP branch is independent.')","t('263 项中 58 项同耗按一次估算，170 项异耗，35 项未匹配行为。若本步包含多种成本，可单选一个行为试算，FP 分支单独选择。','Of 263 skills, 58 use one estimated cost, 170 have mixed costs and 35 lack behaviors. Choose one behavior for mixed steps. FP is independent.')")
rep('if(f.targetKey36!=null)',"if(['point37','frames37','multi36'].some(k=>f[k]!=null&&typeof f[k]!=='boolean'))return false\n if(f.targetKey36!=null)")
write(f,s)

