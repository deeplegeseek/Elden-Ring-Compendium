from pathlib import Path
base=Path('history/base45')
def read(f):return (base/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','tests/installed.py','BUILD.md']:
 s=read(f).replace('release312','release313')
 if f in ['app.py','安装包工程/make.py','BUILD.md','安装包工程/使用说明.txt']:
  for p in ['图鉴与配装 · ','Elden Ring Compendium ','法环研习录 ']:s=s.replace(p+'3.12',p+'3.13')
 else:s=s.replace('3.12','3.13')
 if f=='安装包工程/使用说明.txt':
  s='\n'.join(('3.13'+l[4:] if l.startswith(('3.11','3.12')) else l)for l in s.splitlines())+'\n3.13 异常伤害开关只控制显示。一次使用可选择命中段、指定命中次数，发射数不等于实际命中数。\n'
 if f=='build.py':s=s.replace("suites=['tests/run.py'", """inputs+=['history/base45','history/upgrade45.py','history/data45.py','history/combat45.js','history/check45.txt','history/baseline.json','history/origdata.json','history/frame.json','history/moves','defs']+['cache/'+p.name for p in sorted((root/'cache').glob('*.xml'))]
suites=['tests/run.py'""")
 if f=='tests/run.py':s=s.replace('goods44:id,gap:1','goods44:id,bullet45:B.goods44[id].bullet,gap:1').replace(' assert not errors,errors',Path('history/check45.txt').read_text('utf-8-sig')+'\n assert not errors,errors')
 if f=='tests/installed.py':s=s.replace("&&B.meta.appVersion==='3.13.0'","&&B.meta.appVersion==='3.13.0'&&B.goods44.G340.source[0][2]===70&&calculate31([{...draft31,reps:3}],target()).stat[3].n===1")
 if f=='site/ui.js':
  s=s.replace("'3.11.0','3.13.0'","'3.11.0','3.12.0','3.13.0'").replace('!Object.hasOwn(B.goods44,s.goods44)','!valid45(s)').replace("F.goods44='"+'"', "delete F.bullet45;F.contacts45=1;F.goods44='"+'"').replace('PvE direct damage only / 不含异常爆发、持续掉血、敌人行为及联机','PvE direct + optional status estimates / 主表直伤，异常伤害另列，不含敌人行为及联机')
 if f=='BUILD.md':s+='\n3.13 使用 history/base45 为输入。用游戏提取环境运行 history/data45.py 后，运行 history/upgrade45.py。打包后用 tests/installed.py 验收，保留独立安装与卸载记录。\n'
 write(f,s)
f='site/battle.js'
a=['']+read(f).splitlines()
def r(i,x,y):
 assert x in a[i],(i,x)
 a[i]=a[i].replace(x,y)
def block(i,j,s):
 a[i]=s
 for n in range(i+1,j+1):a[n]=''
r(752,'item31(s.goods44)',"item31(s.goods44)+' ×'+(s.contacts45||1)+(B.goods44[s.goods44].alts.length?' · #'+good45(s).bullet:'')")
r(764,'goods44:F.goods44','goods44:F.goods44,bullet45:good45(F).bullet,contacts45:F.contacts45||1')
block(807,808,"""  const g=good45(s),n=s.contacts45||1,v=throw44(c,e,s.goods44,g)
  return [v.hp*n,round(v.st*n),false,true,v.r,null,v.fire,Array(n).fill([v.hp,v.firePower])]""")
for i in [814,818]:r(i,'a.hits.some(x=>x[2]>0)]','a.hits.some(x=>x[2]>0),a.hits.map(x=>[sumHits([x]),x[2]])]')
r(824,'let hp=','const segments45=[];let hp=')
a[826]+=';for(let j=0;j<n;j++)segments45.push([v.hit||0,v.firePower])'
r(831,'null,fire]','null,fire,segments45]')
r(542,'return {fire:', 'return {firePower:valid?damage(e,vec,type??0)[2]*f42.post:0,fire:')
r(863,"t('单次接触','One hit')","t('一次使用','One use')")
block(932,934,' return fpModel45(cost,kind,time).rounded')
r(981,"const first=Math.floor(Number(String(e.res[k]).replaceAll(',',''))*scale+1e-7)","""const raw=Number(String(e.res[k]).replaceAll(',',''))
 const first=F.cycle>1&&e.ng?Math.floor(Math.floor(raw*e.res43[k+1]+1e-7)*cycle43()[1+k]+1e-7):Math.floor(raw)""")
a[991]+='\n let oilBonus=0,oilUntil=0,oilRate=1,bars45=1;const entries45=[]'
a[1003]+="""
   const cost45=baseFP42(s)
   if(cost45!=null){const z=fpModel45(cost45,s.kind,(+b.time||0)+elapsed);if(z.raw!==z.rounded)notes.push('FP '+cost45+' → '+z.raw+' ≈ '+z.rounded+t(' 取整待核',' rounding pending'))}"""
a[1010]+=';oilUntil=0;bars45++'
a[1049]="""    const rule=B.inherit45[rec.id]?.[s.kind]
    if(live&&rule?.pending)notes.push(t('该战技强化继承未确认，暂不应用或消耗','Skill inheritance unknown, no application or consumption'))
    return {over41:true,buffData41:live&&(!u.once||rule?.apply&&raw41&&m)?u:null}"""
block(1065,1068,"""   const hits45=v?.[7]||[[v?.[0]||0,0]]
   function contact45(seg){
    const [direct,fire]=hits45[seg]||[0,0]
    let add=0
    if(fire>0&&stat[3].lock43>elapsed){delete stat[3].lock43;notes.push(t('火伤解冻，命中段 ','Fire thaw, hit ')+(seg+1))}
    else if(stat[3].lock43>elapsed&&direct>0){
     add=Math.floor(direct*(B.frost44[0]-1)+1e-7);frostBonus+=add
     if(F.proc43&&add)notes.push(t('冻伤易伤 +','Frost bonus +')+add)
    }
    if(fire>0&&oilUntil>elapsed){
     const bonus=Math.floor(fire*(oilRate-1)+1e-7);oilBonus+=bonus;add+=bonus;oilUntil=0
     if(F.proc43)notes.push(t('油膜火伤 +','Oil bonus +')+bonus)
    }
    entries45.push([elapsed,direct,add])
   }
   if(s.kind==='goods'&&good45(s).oil){
    const [rate,duration]=B.oil45[good45(s).oil]
    oilRate=rate;oilUntil=elapsed+duration;notes.push(t('油膜生效 ','Oiled ')+duration+'s')
   }""")
r(1077,'B.buffs41[rec.id].once','B.inherit45[rec.id]?.[s.kind]?.consume')
r(1105,"if(m?.goods44)","if(s.kind==='goods')");r(1105,"'单次接触，不计连击点','One contact, no chain credit'","'投掷不计武器连击档','Throw excludes weapon chain tiers'")
r(1105,';if(!m)notes',';if(!m&&s.kind!==\'goods\')notes')
a[1105]='   if(!m)hits45.forEach((_,j)=>contact45(j))\n'+a[1105]
block(1109,1111,"""     for(const [seg,rate] of rates.entries()){
      contact45(seg)
      for(const [k,u] of stat.entries()){
       const power=v?.[4]?.data?.[k+5]||0""")
r(1119,'F.proc43&&','')
r(1125,'F.proc43&&','')
r(1129,"notes.push('#'","if(F.proc43)notes.push('#'")
a[1134]='     }'
a[1135]="    }else {hits45.forEach((_,j)=>contact45(j));notes.push(t('异常未计','Buildup excluded'))}"
r(1143,"return {frostBonus,built43,proc43:procTotals43(procs,elapsed)","""const proc43=procTotals43(procs,elapsed)
 const ledger=bars45===1&&!missing?ledger45(e.hp,entries45,procs,elapsed):null
 return {ledger45:ledger,oilBonus,frostBonus,built43,proc43""")
r(1151,"round(u.v)+' / '+(limit33(a.active,k,u.n)??'—')","(limit33(a.active,k,u.n)==null?t('原始累积 ','raw buildup ')+round(a.built43[k]):round(u.v)+' / '+limit33(a.active,k,u.n))")
r(1230,'!Object.hasOwn(B.goods44,f.goods44)','!valid45(f)')
r(1238,'m.goods44?[0]','m.goods44?m.at(-1)')
r(1313,'const right=B.items[c.weapon].dual39,other=','const pair=c.weapon===left.weapon?B.pair45[c.weapon]:null,right=pair?.moves||B.items[c.weapon].dual39,other=pair?.moves||')
r(1313,'other=pair?.moves||katana42','other=pair?.moves||(katana42');r(1313,'dual39,out=[]','dual39),out=[]')
r(1314,'B.items[c.weapon]','B.items[pair?.model||c.weapon]')
r(1320,'m.hands39=',"m.dualWak45=!!pair;m.hands39=")
r(1336,'+(m.wak43?',"""+(m.dualWak45?'<small>'+t('双胁差按太刀动作重查两手攻击参数，精力沿用太刀估算。','Twin Wakizashi use katana motion with both attacks resolved separately. Stamina estimated.')+'</small>':'')+(m.wak43?""")
r(1490,'if(u?.once)',"if(u?.once&&(!F.last45||j===(m.hands39?m.hands39.lastIndexOf(m.hands39[j]):m[1].length-1)))")
r(1229,"'whole44'","'whole44','last45'")
block(1632,1635,"""  const g=good45(s),n=s.contacts45||1
  if(!g.source[0].some(Boolean))return null
  const m=['Goods',Array(n).fill(1),'',null,null,null,['',Array(n).fill([g.id,null,0,'',0,null,0])],Array(n).fill(0),Array(n).fill(0)]
  m.tracking42=Array(n).fill([g.id,[0,0],false,g.bullet]);m.goods44=g;return m""")
r(1660,"draft31?.title","F.mode==='goods'?item31(F.goods44)+' ×'+(F.contacts45||1):draft31?.title")
a[1665]+="""
  const cost=F.mode==='goods'?B.goods44[F.goods44].fp:F.mode==='spell'?book[F.spell].spell[3]:draft31?.kind===F.mode?baseFP42(draft31):null"""
r(1666,"v?.[1]??'—',","v?.[1]??'—',v&&cost!=null?fpModel45(cost,F.mode,+g.time||0,g).rounded:'—',")
r(1668,"'Stance','DPS'","'Stance','FP','DPS'");r(1668,"'削韧','秒伤'","'削韧','FP','秒伤'")
r(1721,"先按目标游戏通关效果与周目表换算首次阈值，后加各档抗性。取整顺序待核。","目标倍率和周目倍率分步向下取整，后加各档固定值。与合并取整可能相差 1，后档缩放待核。")
r(1721,"Target and journey rates applied before later flat increases. Rounding is provisional.","Floor after each multiplier, then add flat increases. Single rounding can differ by 1. Later scaling provisional.")
r(1735,"return {at,k,id,rate,unit:","return {at,k,id,rate,pct:Math.floor(max*p[1]*rate/100+1e-7)+p[2],whole:Math.floor((max*p[1]/100+p[2])*rate+1e-7),unit:")
r(1749,"默认仅统计直伤和异常累积。","折叠伤害明细不影响异常锁定与火伤解冻。")
r(1749,'Direct damage and buildup only by default.','Status locks and fire thaw remain active when hidden.')
r(1751,"t('冻伤易伤','Frost bonus')","t('冻伤易伤','Frost bonus'),t('油膜','Oil')")
r(1751,'a.frostBonus,p.burst','a.frostBonus,a.oilBonus,p.burst');r(1751,'a.hp+a.frostBonus','a.hp+a.oilBonus+a.frostBonus')
r(1752,"t('单次','Each')","t('仅百分比 / 整笔','HP part / whole')");r(1752,"v.rate,v.unit","v.rate,v.pct+' / '+v.whole")
r(1753,"return h+","return h+ledgerUI45(a)+")
r(1753,"后续动作直伤另加 20%，含火伤动作按先解冻估算。同一步不拆帧","后续命中直伤另加 20%，含火命中按先解冻估算。按列表段序，同步内不拆帧")
r(1753,"subsequent actions","subsequent hits")
r(1786,"throw44(c,e,F.goods44);return {values:[v.hp,v.st","throw44(c,e,F.goods44,good45(F)),n=F.contacts45||1;return {values:[v.hp*n,round(v.st*n)")
r(1856,'key)','key,g=B.goods44[key])')
r(1857,"const g=B.goods44[key],r=compute({...c,","const r=compute({...c,stack:0,")
block(1861,1862,""" const [cat,boost]=B.fx41.A8110,smith=c.tal.includes('A8110')&&g.cats.includes(cat)?boost:1
 const hit=damage(e,vec,g.type).map(x=>x*smith)
 return {hp:sumHits([hit]),st:stance43(g.sa*(r.mul.saAttackPowerRate||1),e),r,jar,smith,fire:hit[2]>0,firePower:hit[2]}""")
r(1527,"return '<label data-native>'","""return (u.once?'<label data-native><input type="checkbox" '+(F.last45?'checked':'')+' onchange="F.last45=this.checked;fight()"> '+t('争议对照 · 只强化同手末段（默认整招强化，末段消耗）','Alternative: boost only the last hit per hand. Default boosts the move, consumed on final hit.')+'</label>':'')+'<label data-native>'""")
a[1794]=" if(staleWheel45(from))return fail(t('请重选旋转刺轮','Reselect Spinning Wheel'))\n"+a[1794]
a[820]=" if(staleWheel45(s))return [null,null,false,true,compute(c)]\n"+a[820]
a[1004]="   if(staleWheel45(s))notes.push(t('旧版旋转刺轮命中段不匹配，请重新选择','Legacy Spinning Wheel mismatch. Reselect hits.'))\n"+a[1004]
a[1630]+="\n if(staleWheel45(s))return null"
r(1725,'5 条同编号弹道效果','其中 5 条同编号弹道效果')
r(1725,'普通盾击或格斗术。','普通盾击或格斗术。其余 109 条包含战技与法术，不能视为普通近战覆盖数。')
r(1725,'same-ID melee hits.','same-ID melee hits. The other 109 include skills and spells.')
write(f,'\n'.join(a[1:1864])+'\n'+Path('history/combat45.js').read_text('utf-8-sig'))






