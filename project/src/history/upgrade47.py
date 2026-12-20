from pathlib import Path
base=Path('history/base47')
def read(f):return (base/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf8')
def extra(n):return Path('history/'+n).read_text('utf-8-sig')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','tests/installed.py','tests/build_test.py','BUILD.md']:
 s=read(f).replace('release314','release315').replace('3.14','3.15')
 if f=='安装包工程/使用说明.txt':s+="""
3.15 同攻击节点折算按每条路径触发一次展示，不代表实际命中数。持续接触按命中记录保留时间试算。共享血条默认沿用异常，独立血条默认重置。
3.15 Projectile counts assume each link triggers once. They do not guarantee hits. Repeated contacts use hit record duration as an estimate. Status carries across shared phases and resets on new bars by default. Extra branches per item use share one FP cost.
"""
 if f=='site/ui.js':s=s.replace("'3.13.0','3.15.0'","'3.13.0','3.14.0','3.15.0'")
 if f=='tests/run.py':s=s.replace(' assert not errors,errors',extra('check47.txt')+'\n assert not errors,errors')
 if f=='tests/build_test.py':s=s.replace(" new=base/'incoming'",extra('testbuild47.txt')+"\n new=base/'incoming'")
 if f=='tests/installed.py':s=s.replace("&&B.goods44.G2001710","&&branches47(B.goods44.G3011,B.goods44.G3011.alts[0]).reduce((a,x)=>a+x.count,0)===14&&B.goods44.G2001710")
 if f=='build.py':
  s=s.replace("suites=['tests/run.py'", """inputs+=['history/base47','history/desktop315.py','history/data47.py','history/upgrade47.py','history/combat47.js','history/check47.txt','history/receipt47.txt','history/testbuild47.txt','tests/accept47.py']
suites=['tests/run.py'""").replace('def logs46(stage):',extra('receipt47.txt')+'\ndef logs46(stage):')
  s=s.replace('source=None,preparing=False','source=None,preparing=False,refresh=False').replace("  check('acceptanceLogs',logs46(stage))","  if not refresh:check('acceptanceLogs',logs46(stage))")
  s=s[:s.index('  verify(a.stage',s.index(' if a.attach_acceptance:'))]+"""  attach47(a.stage,root.parent,a.assets);print('Verified with acceptance');return
"""+s[s.index(' if a.test and not a.assets'):]
 if f=='BUILD.md':
  s=read(f).replace('法环研习录 3.14','法环研习录 3.15').replace('3.14 使用 history/base45','3.13 使用 history/base45')
  s=s[:s.index('3.14 使用 history/base46')]+"""3.14 使用 history/base46 快照和 data46、upgrade46 脚本。

## 3.15 验收流程

history/base47 保存 3.14 快照。需要重新提取时，使用有 erlib 依赖和本机规则文件的环境执行 history/data47.py，再执行 history/upgrade47.py。日常打包直接使用 site。

先运行三套构建回归并打包。如已指定 --assets 和 --iscc，打包自动运行回归。独立构建 desk.spec，将桌面程序放在 work/desk315/dist 或以 RING_DESKTOP 指明路径。将 RING_STAGE 设为本次 release315 绝对路径，RING_TEST_SAVE 设为用于查漏的存档副本。使用未安装同产品的测试环境。

1. 运行 python -B -X utf8 tests/accept47.py。它启动桌面程序 --verify，比对源码、实际运行目录与发布目录，再测试临时安装和卸载。
2. 运行 python -B -X utf8 build.py --stage <发布目录> --assets <资产目录> --attach-acceptance。
3. 以相同路径运行 --verify。保留同级 release315-smoke 目录中的 desktop.log、installed.log、install.log、uninstall.log、remove.log、acceptance.json 与 acceptance47.json。重新验收按以上顺序重复。刷新时仍校验源码、资源、安装器和新日志记录。
"""
 write(f,s)
f='site/battle.js'
a=['']+read(f).splitlines()
def r(i,x,y):
 assert x in a[i],(i,x)
 a[i]=a[i].replace(x,y)
a[451]=""" else if(skill&&F.lack25===id&&(B.noFP25[id]||id===100))html+='<p data-native>'+tx30('FP 不足 · 实际消耗待核','Low FP · actual cost unknown')+'</p>'
"""+a[451]
r(757,'return (s.side41',"""return (staleWheel45(s)?tr31('需重选 · ','Reselect · '):s.low33?tr31('FP 不足 · ','Low FP · '):'')+(s.side41""")
a[1013]="   if(staleWheel45(s))notes.push(wheelHint47(s));else if(s.low33)notes.push(t('FP 不足，实际扣费未知','Low FP, cost unknown'))"
a[1032]="""   if(phase.part32===2&&previousPhase===1&&shared32(active.id)){
    if(F.resetShared47){
     for(const ev of procs)ev.end=Math.min(ev.end,elapsed)
     stat.forEach(u=>{delete u.lock43;u.n=0;u.v=0;delete u.at});oilUntil=0
     notes.push(t('共享血条换阶段，按选择重置异常和油膜','Shared phase reset by choice'))
    }else notes.push(t('共享血条默认沿用异常和油膜','Shared phase retains status and oil by default'))
   }
"""+a[1032]
r(1177,"f??'—'","f??t('待核','Unknown')")
r(1190,'meter(a.fp,r.fp,a.partialFP)',"""(a.partialFP?(a.fp?t('已知 ','Known ')+a.fp+t('，另有未知消耗',' plus unknown cost'):t('消耗待核','Unknown cost'))+' / '+r.fp:meter(a.fp,r.fp,false))""")
r(1271,"'carry46'","'carry46','resetShared47'")
# One global toggle. Keep it in the skill pane while editing a one-hit coating.
r(2039,"if(steps31().some(s=>B.inherit45[s.art33])||F.last45)","if((steps31().some(s=>B.inherit45[s.art33])||F.last45)&&!app.querySelector('.controls input[onchange*=\"F.last45=\"]'))")
a[2041]+="""
 if(shared32(target().id))h+='<label><input type="checkbox" '+(F.resetShared47?'checked':'')+' onchange="F.resetShared47=this.checked;fight()">'+t('共享血条换阶段时重置异常和油膜（实验）','Reset status and oil at shared phase change (experimental)')+'</label><small>'+t('共享血条默认沿用，独立血条默认重置。各敌人规则待核。','Shared phases retain effects by default. New bars reset them. Boss rules provisional.')+'</small>'"""
r(1801,"t('仅百分比 / 整笔','HP part / whole')","t('仅百分比','HP part'),t('整笔','Whole')")
r(1801,"v.pct+' / '+v.whole","v.pct,v.whole")
a[1801]+="""
 if(p.events.some(v=>v.k>=2&&v.pct!==v.whole))h+='<small>'+t('固定值是否随目标倍率变化仍有分歧。按两种公式对照（仅百分比 / 整笔） ','Flat component disputed. HP part / whole estimates ')+[...new Set(p.events.filter(v=>v.k>=2&&v.pct!==v.whole).map(v=>v.pct+' / '+v.whole))].join(' · ')+'</small>'"""
r(1912,'x*smith',"x*smith*(key==='G2001710'?(e.harpoon47||1):1)")
a[1933]+="+ ' · '+volleyLabel47(base,x)"
r(1938,'命中记录间隔','命中记录保留时间');r(1938,'hit record interval','hit record duration')
r(1941,'每次命中直伤','所选段每次直伤');r(1941,'Damage per hit','Selected hit damage')
r(1941,'本次直伤','本次合计直伤');r(1941,"'友好壶','Companion Jar'","'所选段 · 友好壶','Selected · Jar'");r(1941,"'锻造术护符','Smithing Talisman'","'所选段 · 锻造术','Selected · Smithing'")
a[1941]+="\n h+=detail47(e,key)"
r(1944,'未计库存、精力、自身异常、异常感应补正和特殊种族加成。','未计库存、精力、自身异常、异常感应补正及未列出的种族加成。')
r(1944,'and species bonuses excluded','and unlisted species bonuses excluded')
r(1945,"'命中间隔','Hit interval'","'记录保留 s','Record life s'")
r(1945,"x.hitRadius+' / '+x.hitRadiusMax,x.dist,x.life,x.dmgHitRecordLifeTime","x.hitRadius+' / '+(x.hitRadiusMax===-1?t('同初始值','Same'):x.hitRadiusMax),x.dist,x.life===-1?'∞':x.life,x.dmgHitRecordLifeTime<=0?'∞':x.dmgHitRecordLifeTime")
a[2021]=" const t=tx30"
a[2022]=" let h=branchesUI47(base,g,true)"
for i in range(2023,2028):a[i]=''
r(2030,"</label>').join","</label>'+branchesUI47(base,x,false)).join")
write(f,'\n'.join(a[1:])+'\n'+extra('combat47.js'))

