from pathlib import Path
import json
def read(f):return (Path('history/base38')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
for f in ['site/data.json','site/battle.json']:
 d=json.loads(read(f));d['meta'].update(appVersion='3.6.0',generated='2026-12-16')
 Path(f).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
for f in ['app.py','安装包工程/make.py','安装包工程/setup.iss','安装包工程/windows.spec','安装包工程/使用说明.txt','site/link.js','site/index.html','tests/run.py','BUILD.md']:
 s=read(f).replace('release35','release36').replace('3.5','3.6')
 if f=='BUILD.md':
  s=s.replace('3.3、3.4','3.3、3.4').replace('指定 --iscc 自动启用','所有发布入口均执行，包括仅站点与仅资产构建')
  s+="""
默认发布目录为 ../../work/release36。所有发布均先通过三套测试，结果、日志、工具版本和调用参数列入清单。校验同时检查清单摘要及目录清单。摘要可发现意外改动，不能替代数字签名。
安装测试使用同级独立目录 release36-smoke，卸载后保留日志。安装测试须在构建后单独运行，结果与对应安装器哈希保存在外部验收记录中。校验时无需重装。
新敌人分配方式见 python enemy_registry.py --help。既有 UUID、历史键及旧下标须保留。
"""
 if f.endswith('.txt'):s+="""
3.6 按两列是否相等判断异常补正差异。连击跳到 60 点是否补第三档可以单独试算，默认不补。仅开启帧差不会按段重算伤害。架势 13 点/秒为未实测估值。
3.6 Compares both status columns. Granting tier 3 on a jump to 60 is optional and off by default. Frame timing alone does not rescale each hit. Stance recovery at 13/s is unverified.
"""
 write(f,s)
f='site/ui.js';s=read(f)
rep("+' 3.5'","+' 3.6'");rep("Poise-3.5","Poise-3.6")
rep("doc.appVersion==='3.5.0'","['3.5.0','3.6.0'].includes(doc.appVersion)")
rep('F={target:2179,','F={target:defaultTarget38(),')
rep("if(s.cost37!=null&&(!Number.isInteger(s.cost37)||!s.parts?.some(([z])=>z[0]===s.cost37)))fail()", """if(s.cost37!=null&&(!['skill','events'].includes(s.kind)||!Number.isInteger(s.cost37)||!Number.isFinite(B.costs[s.cost37])||!s.parts?.some(([z])=>z[0]===s.cost37)||!(s.kind==='events'?Object.values(B.dlcEvents).some(rows=>rows.some(z=>z[0]===s.cost37)):B.skills[s.art33]?.[2].some(z=>z[0]===s.cost37))))fail()""")
write(f,s)
f='site/battle.js';s=read(f)
rep("const initial35={target:2179,","const initial35={target:defaultTarget38(),")
rep("F=load('combat2',initial35)","F=load('combat2',null)??{...initial35,targetKey36:B.enemies[initial35.target].key36}")
rep("function resolve35(f){","""function defaultTarget38(){
 const i=B.enemies.findIndex(e=>e.key36==='16bb5e21-0390-4fbd-a2ee-fed430d06a76')
 return i<0?0:i
}
function resolve35(f){""")
rep("['point37','frames37','multi36']","['point37','frames37','multi36','cross38','autoStance34']")
rep(" if(!Number.isInteger(f.target)||!targets[f.target])return false"," if(!Number.isInteger(f.target)||!targets[f.target]||(f.targetKey35!=null&&f.targetKey35!==targets[f.target].key35))return false")
rep("function track35(until,prior,value,time){","function track35(until,prior,value,time,cross=false){")
rep("if(prior<45)until","if(cross&&prior<45)until")
rep('initial,gap=Infinity){','initial,gap=Infinity,frames=false,cross=false,gear=[]){')
rep('const timed=F.frames37===true','const timed=frames===true')
rep("if(track35(until,prior,points,elapsed+dt)){if(prior<45","if(track35(until,prior,points,elapsed+dt,cross)){if(cross&&prior<45")
rep("if(compare)for(const id of [...b.tal,...b.mix])","if(compare)for(const id of gear)")
rep('prev==null?b.stack:0,s.gap)','prev==null?b.stack:0,s.gap,F.frames37,compare&&F.cross38===true,[...b.tal,...b.mix])')
rep("低于45直达60时同时开第三档","低于45直达60时默认不补第三档")
rep('Below 45→60 starts tier 3 too.', 'Jumping to 60 skips tier 3 by default.')
rep(" choice('multi36'", """ '<small data-native>'+t('帧差单开只调整连击计时与衰减。要按段改变当次伤害，需同时开启叠乘。','Frame timing alone adjusts chain timers and decay. Enable stacking for per-segment damage.')+'</small>'+
 choice('multi36'""")
rep(" '<small>'+t('17 / 30", """ (F.multi36?choice('cross38','额外假设 · 从不足 45 直达 60 时补第三档（有争议）','Disputed · grant tier 3 when jumping from below 45 to 60',false):'')+
 '<small>'+t('17 / 30""")
rep("近战实验叠乘，可能高估或低估。","近战叠乘与第四档当击均为争议试算，可能高估或低估。")
rep('Experimental stacking may over- or underestimate.', 'Stacking and instant tier 4 are unverified and may over- or underestimate.')
rep(">'+model+'</p><details", """>'+model+(F.multi36&&(F.autoChain34??!F.hits33)?(F.cross38?t(' · 跳至60补第三档',' · Grant skipped tier 3'):t(' · 跳至60不补第三档',' · Skip tier 3 on jump')):'')+(F.frames37&&!F.multi36?t(' · 帧差仅计时与衰减',' · Frame timing and decay only'):'')+'</p><details""")
rep("e.auto34?'≈13'", "e.auto34?t('未实测 ≈13','Untested ≈13')")
rep(" choice('point37'", """ '<small data-native>'+t('2,661 个攻击编号中两列不同 520 个，其中 512 个 byPoint 为 100，另 8 个非 100。替代会改变 639 个动作的 1,263 段补正，实际累积还取决于武器和目标。','520 of 2,661 attack IDs differ. 512 have byPoint 100 and 8 do not. Substitution changes rates for 1,263 segments across 639 moves. Actual buildup depends on gear and target.')+'</small>'+
 choice('point37'""")
rep(" return tx30('异常补正 常规", """ const diff=m[6][1].filter((z,i)=>m.at(-1)[i]!==B.point36[z[0]]).length
 return (diff?tx30('两列不同的段数 ','Segments with different rates ')+diff:tx30('两列一致','Rates agree'))+' · '+tx30('异常补正 常规""")
write(f,s)
f='tests/installed.py';s=read(f)
a=s.index('target=stage/');s=s[:a]+"""work=stage.with_name(stage.name+'-smoke')
work.mkdir(exist_ok=True)
target=work/'全新安装 测试'
manifest=json.loads((stage/'manifest.json').read_bytes())
setup=stage/next(iter(manifest['installer']))
with setup.open('rb') as stream:assert hashlib.file_digest(stream,'sha256').hexdigest()==manifest['installer'][setup.name]
"""+s[s.index('key=r'):];rep("stage/'install26.log'","work/'install.log'");rep("profile=stage/'fresh-profile'","import tempfile\nprofile=Path(tempfile.mkdtemp(prefix='profile-',dir=work))")
rep("assert sha(stage/'atlas.pack')", """assert {f.relative_to(target/'resources/site').as_posix():sha(f) for f in (target/'resources/site').rglob('*') if f.is_file()}==manifest['site']
assert sha(stage/'atlas.pack')""")
rep("document.title.includes('3.5')","document.title.includes(B.meta.appVersion.split('.').slice(0,2).join('.'))")
s+="\n(work/'acceptance.json').write_text(json.dumps(dict(installer=manifest['installer'],site=manifest['site'],suite=sha(Path(__file__)),result='PASS'),ensure_ascii=False,indent=2),'utf8')\n"
write(f,s)
f='tests/extra36.py';s=read(f)
rep("  const test=segments36", """  const simulate38=(m,points,timers,t,time,compare,initial,gap)=>segments36(m,points,timers,t,time,compare,initial,gap,F.frames37,true,[...b.tal,...b.mix])
  const test=segments36""")
rep("segments36(motion33","simulate38(motion33");rep("v=segments36(mock","v=simulate38(mock");rep("later=segments36(mock","later=simulate38(mock")
rep("  F.frames37=true;b.tal", """  const real=B.moves[78]['1h'].find(m=>m[0]==='Charged R2 1')
  const disputed=segments36(real,42,[1,1,0],0,0,true,0,1,false,false,['A2080'])
  check(Math.abs(disputed.factors[0]-1.18965)<1e-8,'skip tier 3')
  for(const cross of [true,false]){
   const timers=[0,0,0]
   check(track35(timers,0,60,0,cross)&&timers[2]===(cross?1.5:0),'0 to 60')
   track35(timers,10,30,1,cross);check(timers[0]===0&&timers[1]===2.5,'10 to 30')
   const old=timers[2];check(track35(timers,45,60,1,cross)&&timers[2]===old,'45 to 60')
  }
  F.frames37=true;b.tal""")
rep('  F.frames37=false',"""  const short=calculate31([{...s,reps:2,gap:.2}],e),long=calculate31([{...s,reps:2,gap:.6}],e)
  check(short.log[0][8].includes('重叠')&&long.log[0][8].includes('0.3')&&long.log[1][8].includes('24 (+12)'),'frame integration')
  F.frames37=false
  check(calculate31([{...s,reps:2,gap:.6}],e).log[1][8].includes('23 (+12)'),'no offset')
  for(const x of targets){
   const base={...F};delete base.targetKey36;delete base.targetKey35
   for(const state of [{targetKey36:x.key36},{targetKey36:x.legacy36},{targetKey35:x.key35},{target:+x.legacy36.split(':').at(-1)}]){
    const tmp={...base,...state};check(resolve35(tmp)&&targets[tmp.target]===x,'migration '+x.key36)
   }
  }
  check(!resolve35({...F,targetKey36:'bad'})&&!resolve35({...F,targetKey36:targets[0].key36,targetKey35:targets[1].key35}),'unknown/conflict')
  check(defaultTarget38()===targets.findIndex(x=>x.legacy36.endsWith(':2179')),'default target')
  check(pick(21200056).delay===6.15&&!pick(43114006).auto34&&!pick(33501920).auto34,'stance classes')
  pick(21200056)""")
rep('  const migrated={...F,targetKey36:legacyKey}',"  const migrated={...F,targetKey36:legacyKey,targetKey35:original.key35}")
rep('  b.tal=tal;b.mix=mix',"""  b.tal=tal;b.mix=mix
  const saved=structuredClone(b),oldFight=structuredClone(F)
  setWeapon('W64500000');b.two=true;b.aff=11;F.mode='weapon';F.move='Guard Counter';fight()
  const victim={...e,res:e.res.map(()=>99999)},power=compute(b).data[7]
  const normal=calculate31([{...draft31,reps:1}],victim)
  F.point37=true
  const alt=calculate31([{...draft31,reps:1}],victim)
  check(power>0&&Math.abs(normal.stat[2].v-power*2)<1e-6&&Math.abs(alt.stat[2].v-power*2.1)<1e-6,'substitution '+[power,normal.stat[2].v,alt.stat[2].v])
  Object.assign(b,saved);F=oldFight;delete F.point37;fight()""")
rep('state={...F,targetKey36:legacyKey}',"state={...F,targetKey36:legacyKey,targetKey35:original.key35}")
write(f,s)
f='tests/run.py';s=Path(f).read_text('utf-8-sig')
rep(" p.click('#lang30');",''' ev("setWeapon('W9000000');F.mode='skill';go('fight');scenario[0]=1;fight()")
 select=p.locator('select[onchange*="cost37"]')
 assert select.count()==0
 ev('scenario[2]=1;fight()')
 select.select_option('300000565')
 assert ev('sp33(draft31)===40')
 ev('F.steps31=[];add31();saveFight()')
 assert ev("""()=>{
  const snap=snapshot32(),state=validate32(snap)['desk.combat2']
  if(state.steps31[0].cost37!==300000565||calculate31(state.steps31,target()).sp!==40)return false
  state.steps31[0].cost37=300000000;snap.state['desk.combat2']=JSON.stringify(state)
  try{validate32(snap);return false}catch{return true}
 }""")
 p.click('#lang30');''')
write(f,s)

