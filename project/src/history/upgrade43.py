from pathlib import Path
base=Path('history/base43')
def read(f):return (base/f).read_text('utf-8-sig')
def save(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','BUILD.md']:
 s=read(f).replace('3.10','3.11').replace('release310','release311')
 if f=='tests/run.py':s=s.replace(' assert not errors,errors',Path('history/check43.txt').read_text('utf8')+'\n assert not errors,errors')
 if f=='site/ui.js':
  s=s.replace("'3.9.0','3.11.0'","'3.9.0','3.10.0','3.11.0'").replace(" if(f)doc.state"," if(f?.ammo&&!Object.hasOwn(B.ammo29,f.ammo))fail()\n if(f)doc.state")
  s=s.replace('   if(s.omit42','   if(s.ammo&&!Object.hasOwn(B.ammo29,s.ammo))fail()\n   if(s.omit42')
 if f=='BUILD.md':s+='\n3.11 额外数据脚本为 history/data43.py 与 history/upgrade43.py，依赖原 3.10 快照和本机游戏。先执行 tests/installed.py 全新安装验证，随后 python -X utf8 build.py --attach-acceptance 将安装核验结果写入 manifest，最后 tests/installed.py remove。--test 不指定打包输入时只运行三套测试。\n'
 if f=='安装包工程/使用说明.txt':s+='\n可在组合中另开异常伤害试算，独立于直伤和转阶段。对比按当前动作与各自握持，跨武器战技要求同一战技与可用分支。\n'
 if f=='build.py':
  s=s.replace("suites=['tests/run.py'", "inputs+=['history/'+k for k in ['data43.py','upgrade43.py','combat43.js','check43.txt','base43/site/battle.json','base43/site/data.json']]\nsuites=['tests/run.py'")
  s=s.replace(" if 'installer' in m and 'assets' not in m:", """ if 'acceptance' in m:
  check('acceptance',dict(installer=m['installer'],site=m['site'],suite=sha(root/'tests/installed.py'),result='PASS'))
 if 'installer' in m and 'assets' not in m:""")
  s=s.replace(" a=ap.parse_args();a.stage=a.stage.resolve()", """ ap.add_argument('--attach-acceptance',action='store_true')
 a=ap.parse_args();a.stage=a.stage.resolve()
 if a.attach_acceptance:
  verify(a.stage,root.parent,a.assets)
  m=read_manifest(a.stage);r=json.loads((a.stage.with_name(a.stage.name+'-smoke')/'acceptance.json').read_bytes())
  if r!=dict(installer=m['installer'],site=m['site'],suite=sha(root/'tests/installed.py'),result='PASS'):raise ValueError('Acceptance mismatch')
  m['acceptance']=r;seal(a.stage,m);verify(a.stage,root.parent,a.assets);print('Verified with acceptance');return""")
  s=s.replace("  proc=subprocess.run([sys.executable,'-X'","  proc=subprocess.run([sys.executable,'-B','-X'")
  s=s.replace("ap.add_argument('--test',action='store_true')","ap.add_argument('--test',action='store_true',help='Run regression suites only when no packaging paths are provided. Packages always run suites.')")
  s=s.replace(' if a.verify:\n  verify',' if a.test and not a.assets and not a.iscc and not a.verify:\n  for suite in suites:run(sys.executable,"-B","-X","utf8",suite)\n  return\n if a.verify:\n  verify')
 save(f,s)
f='site/battle.js';s=read(f)
def rep(a,v):
 global s
 assert a in s,a
 s=s.replace(a,v)
def cut(a,z,v):
 global s
 i=s.index(a);s=s[:i]+v+s[s.index(z,i):]
rep("F.move=move?.[0]||''","F.move=move?.[0]||'';if(move?.ammo)F.ammo=move.ammo")
rep("const key=ids.includes(F.ammo)?F.ammo:ids[0]","const key=ids.includes(F.ammo)?F.ammo:ids[0];F.ammo=key")
cut("function compareResult42(g,e){","function plans42(){","")
rep("const v=compareResult42(g,e),gear=","const result=result43(g,e),v=result.values,gear=")
rep("const out=v?v[0]??'—':'—'","const out=v?v[0]??'—':'— '+(result.why||'')")
rep("out+(v?.[2]?' ⚠':'')","out+(v?.[2]?' ⚠':'')+(v?.[3]?t(' · 估算',' · estimate'):'')")
rep("app.innerHTML='<div data-native><h2>'+t('方案对比'","app.innerHTML=limits42()+warnings42()+'<div data-native><h2>'+t('方案对比'")
rep("const t=tx30,e=target41(target(),F),step=", "if(F.mode==='weapon'&&!available(b).some(m=>m[0]===F.move))F.move=available(b)[0]?.[0]||''\n const t=tx30,e=target41(target(),F),step=")
rep("战技要求同手、同武器与同战技，法术共用当前施法工具。","基础动作按各自握持比较。跨武器战技要求战技编号和分支兼容。法术共用当前施法工具。")
rep("Skills require matching hand, weapon and skill.","Actions follow saved grip. Skills require a compatible ID and branch.")
rep("const filter=([h])=>[1165,1166,8000,4990,5590].includes(id)?true:id===305?h===2140||h===2141:weapon.typ===89?Math.floor(h/1000)%10000===v:[0,v,Math.floor(v/100)*100].includes(Math.floor(h/1000)%10000)", "const filter=([h])=>allows43(id,weapon,v,h)")
cut(" const rows=Object.entries(B.skills).map(([id,v])=>{","  return [esc((EN30&&en?", """ const needle=q.trim().toLowerCase()
 const rows=artIndex43().map(({id,v,gear,en,key})=>{
  if(!key.includes(needle))return null
""")
rep("if(id==='A8040'&&!c.two", """const plus=B.resident43[id]
  if(plus&&cats.includes(plus[1])){
   pre*=plus[2];post*=plus[3];ids.push(item31(id)+' ×'+(plus[2]*plus[3]));continue
  }
  if(id==='A8040'&&!c.two""")
rep("function fp33(s){\n const cost=baseFP42(s)\n return cost!=null&&s.kind!=='spell'&&b.tal.includes('A6020')?Math.round(cost*B.crest42):cost", """function fp33(s,time=+b.time||0){
 const cost=baseFP42(s)
 return cost==null?null:discount43(cost,s.kind,time)
}
function discount43(cost,kind,time=+b.time||0){
 if(b.mix.includes('G11025')&&time<B.fp43[1])return 0
 if(kind==='spell')return cost
 return Math.round(cost*(b.tal.includes('A6020')?B.crest42:1)*(b.armor.includes('P1900000')?B.fp43[0]:1))""")
rep("b.tal.includes('A6020')?Math.round(x*B.crest42):x","discount43(x,s.kind)")
rep("b.tal.includes('A6020')?'<small>'+t('卡利亚徽章按 75% 试算，取整待核。','Crest ×0.75, rounding provisional.')","(b.tal.includes('A6020')||b.armor.includes('P1900000')||b.mix.includes('G11025'))?'<small>'+t('按起手时点应用 FP 减耗，取整和叠加顺序待核。','FP modifiers use action start. Stacking and rounding provisional.')")
rep(",f=fp33(s),p=sp33(s,m)",",p=sp33(s,m)")
rep("  if(f==null)partialFP=true;else fp+=f*s.reps","")
rep("   const notes=[]\n   if(s.parts)","   const f=fp33(s,(+b.time||0)+elapsed);if(f==null)partialFP=true;else fp+=f\n   const notes=[]\n   if(s.parts)")
rep("m.hands39=a[2];out.push(m)","if(katana42(c.weapon,left.weapon)&&m[5]){m[5]=round(m[5]*.8);m.wak43=true}\n  m.hands39=a[2];out.push(m)")
rep("return '<div data-native><h3>'+t('双持分段","return '<div data-native>'+(m.wak43?'<small>'+t('胁差配太刀精力按社区约八折试算，实际扣费待核。','Katana with Wakizashi: stamina ×0.8, community estimate.')+'</small>':'')+'<h3>'+t('双持分段")
rep("return {hits,st,r}","return {hits,st:stance43(st),r}")
rep("return {hits,st,r:{...r,lack:","return {hits,st:stance43(st),r:{...r,lack:")
rep("st:round(s[2]*count*","st:stance43(s[2]*count*")
rep("stance:round((sa*rate*.01+flat)*","stance:stance43((sa*rate*.01+flat)*")
rep("round(z[2]*(calc.rows39[i].mul.saAttackPowerRate||1))","stance43(z[2]*(calc.rows39[i].mul.saAttackPowerRate||1))")
rep("round(sa*(calc.r.mul.saAttackPowerRate||1))","stance43(sa*(calc.r.mul.saAttackPowerRate||1))")
rep("if(F.cycle!==1)return null\n const first=Number(String(e.res[k]).replaceAll(',',''))","const scale=resist43(e,k);if(scale==null)return null\n const first=Math.floor(Number(String(e.res[k]).replaceAll(',',''))*scale+1e-7)")
rep("&&rates.length===m[1].length&&F.cycle===1","&&rates.length===m[1].length")
rep("const raw=e.res[j],th=Number(String(raw).replaceAll(',',''))","const raw=e.res[j],th=limit33(e,j,0)")
rep("raw==='Immune'?'免疫':esc(raw||'—')","raw==='Immune'?'免疫':th??'—'")
rep("异常抗性与失衡取自一周目表。后续周目只估算生命与防御，未转换异常阈值。","此表为一周目基准，组合按周目修正。")
cut("return (F.cycle>1?'<p data-native class=\"warn\">'","+(items.length?'<details data-native>", "return cycleHint43(target())")
cut(" '<small data-native>'+t('2,661"," choice('point37'"," coverage43()+\n")
rep("战技精力仅 58/263 可估算，","")
rep("未计资源恢复或减耗。","已计部分 FP 减耗，未计资源恢复。")
rep("No discounts or resource regeneration.","Partial FP discounts. No resource regeneration.")
cut(" t('异常仅估算一周目近战"," '<details><summary>'+t('对照记录",""" t('按本机攻击与弹道试算，人物型仅首阈值，缺记录停算。架势达到阈值后清零。','Local attack and projectile estimates. Character records stop after one threshold. Stance resets on break.')+'</small>'+
""")
rep("function push(id,n,weapon){","function push(id,n,weapon,bullet){")
rep("rows.push([id,val,weapon])","rows.push([id,val,weapon,bullet])")
rep("!s.flat&&!z[7]&&z[2].some(Boolean)))","!s.flat&&!z[7]&&z[2].some(Boolean),z[7]))")
rep("if(!rows.some(([id,v,w])=>v[1]||w||B.fixed42[id]))","if(!rows.some(([id,v,w])=>v[1]||w||B.sources43[id]))")
rep("const stat=names33.map(()=>({n:0,v:0})),log=[]","const stat=names33.map(()=>({n:0,v:0})),log=[],built43=names33.map(()=>0),procs=[]")
rep("delete groups41.mist;delete groups41.debuff;stat.forEach(u=>{u.n=0;","for(const ev of procs)ev.end=Math.min(ev.end,elapsed);delete groups41.mist;delete groups41.debuff;stat.forEach(u=>{delete u.lock43;u.n=0;")
rep("const fixed42=track?(B.fixed42[track[0]]?.[k]||0):0","""const source=source43(track)
       const fixed42=source?.[0][k]||0""")
rep("       u.at=elapsed","""       const added=amount39*rate/100+fixed42
       built43[k]+=added
       if(F.proc43&&u.lock43>elapsed)continue
       u.at=elapsed""")
rep("u.v+=amount39*rate/100+fixed42","u.v+=added")
rep("if(u.v>=limit){u.n++;u.v=0;notes.push", """if(u.v>=limit){
        if(F.proc43&&k<4){
         const g=m.hands39?.[seg]==='L'||m.left41?s.left39:s
         const id=source?.[1][k]||B.weaponProc43[g.weapon]?.[Math.max(0,g.aff)]?.[k]||[6500,6600,6402,880][k]
         const event=assignProc43(phase,k,id,active.hp,elapsed)
         if(event){procs.push(event);if(k!==2)u.lock43=event.end;notes.push('#'+id+' ×'+event.rate)}
         else notes.push(t('异常伤害未计','Unknown proc damage'))
        }
        u.n++;u.v=0;notes.push""")
rep("return {active:missing?current:","return {built43,proc43:procTotals43(procs,elapsed),active:missing?current:")
rep("return '<h3>'+t('组合时间轴","return summary43(a)+'<h3>'+t('组合时间轴")
rep("return '<small data-native>'+tx30('每步保存武器","return preview43()+'<small data-native>'+tx30('每步保存武器")
rep("仅算直伤。异常另列累积，不含爆发和持续扣血。","主结果只算直伤。可在组合中另算异常爆发和持续扣血。")
rep("Direct damage only. Buildup excludes bursts and damage over time.","Direct damage first. Optional proc and periodic estimates in the sequence.")
rep("assignProc43(phase,k,id,active.hp,elapsed)","assignProc43(phase,k,id,active.maximum||active.hp,elapsed)")
rep("const id=source?.[1][k]||B.weaponProc43[g.weapon]?.[Math.max(0,g.aff)]?.[k]||[6500,6600,6402,880][k]","""const id=source?.[1][k]||B.weaponProc43[g.weapon]?.[Math.max(0,g.aff)]?.[k]""")
rep("按一周目、每次 100% 状态倍率、不衰减估算。","按当前周目、每次 100% 状态倍率、不衰减估算。")
rep("const lowRows=!raw&&B.noFP25[id]","const lowRows=!raw&&(id===100?[300000001]:B.noFP25[id])")
rep("if(s.flat)c.two=false", """if(s.art33===103&&s.parts?.some(([z])=>z[0]===301811901))return [null,null,false,true,compute(c)]
 if(s.flat)c.two=false""")
rep("if(s.parts)notes.push(s.cost37", """if(s.art33===103&&s.parts?.some(([z])=>z[0]===301811901))notes.push(t('旧版误配龙戟专属段，请重选','Old Dragon Halberd hit, reselect'))
   if(s.parts)notes.push(s.cost37""")
rep("return '<div class=\"metrics\" data-native>'+metric(t('直伤 / 秒','Direct DPS')","return '<small data-native>'+t('按当前自定间隔试算，非实际动作耗时 ','Uses specified interval, not animation length ')+F.gap+'s</small><div class=\"metrics\" data-native>'+metric(t('直伤 / 秒','Direct DPS')")
rep("(skills||calc?.parry41||F.move?.startsWith('Left')?'':'<h3>","(skills&&(!draft31?.parts?.length||F.mode==='events')||calc?.parry41?'':'<h3>")
rep("(magic||F.move?.includes('L1')?'':btn('比较候选武器','recommend()'))","candidateButtons43()")
cut('function recommend(){','const moreNotes=',"function recommend(){return recommend43()}\n")
cut(" const c=structuredClone(b),magic=F.mode==='spell',move="," let left=F.stat",""" const c=structuredClone(b),magic=F.mode==='spell',skill=F.mode==='skill',move=available(c).find(a=>a[0]===F.move),e=target41(target(),F)
 const hand=skillSide43()?left39(c):c
 if(!compareResult42(c,e))return toast(tx30('请先选择攻击','Select an attack'))
 const w=magic?variants(book[F.cast])[0]:aff39(hand).find(w=>w.affinityId===hand.aff)
 const score=o=>compareResult42(o,e)?.[0]??0
""")
rep("if(!magic&&!c.two&&left39(c).weapon&&(move.hands39||shield39(left39(c).weapon)))","if(!magic&&!skill&&!c.two&&left39(c).weapon&&(move?.hands39||!skillSide43()&&shield39(left39(c).weapon)))")
rep("if(!magic&&!j&&c.two&&!w.paired)","if(!magic&&!j&&(skill?draft31.two:move?.two41??c.two)&&!w.paired)")
cut(" const c=structuredClone(b),e=target(),mage="," const before=score(c)", """ const c=structuredClone(b),e=target41(target(),F)
 const score=x=>{
  const v=compareResult42(x,e)
  return !v||v[2]||compute(x).ratio>=.7?-1:v[0]??-1
 }
""")
rep("if(!raw&&!skill31.low&&!B.buffs41[id]", "if(!raw&&(!skill31.low||id===100)&&!B.buffs41[id]")
rep("if(normal.length===1)scenario[normal[0][1]]=1","if(id===100&&rows.length===1)scenario[0]=1\n  else if(normal.length===1)scenario[normal[0][1]]=1")
rep("仅对一周目普通近战计算，","对可识别的命中计算，")
rep("NG melee only. Continuous decay","For identified hits. Continuous decay")
rep("if(!g||rec.key!==[g.weapon,g.aff,g.ash,g.up].join('/')){delete coats41[h];return {}}","if(!g||rec.key!==[g.weapon,g.aff,g.ash,g.up].join('/')){if(elapsed<rec.end)notes.push(t('武器、战灰或强化变更，原增益不继承','Weapon, ash or upgrade changed. Buff cleared.'));delete coats41[h];return {}}")
save(f,s+'\n'+Path('history/combat43.js').read_text('utf8'))

