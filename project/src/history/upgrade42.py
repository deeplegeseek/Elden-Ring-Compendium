from pathlib import Path
base=Path('history/base42')
def read(f):return (base/f).read_text('utf-8-sig')
def save(f,s):Path(f).write_text(s,encoding='utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','BUILD.md']:
 s=read(f).replace('3.9','3.10').replace('release39','release310')
 if f=='tests/run.py':s=s.replace('arts.size===262','arts.size===267').replace(' assert not errors,errors',Path('history/check42.txt').read_text('utf8')+'\n assert not errors,errors')
 if f=='site/ui.js':
  s=s.replace("'3.8.0','3.10.0'","'3.8.0','3.9.0','3.10.0'").replace('预计扣血','预计直伤').replace('Estimated HP damage','Estimated direct damage')
  s=s[:s.index('function compare(){')]+'function compare(){plans42()}\n'+s[s.index('function maps(){'):]
  s=s.replace("function setWeapon(id){b.ash='';","function setWeapon(id){b.ash=id==='W9010000'?'J10200':'';")
  s=s.replace("return {...B.meta,created:", "return {...B.meta,scope:'PvE direct damage only / 不含异常爆发、持续掉血、敌人行为及联机',created:")
  s=s.replace('   stepTitle31(s);','   if(s.leftTwo42&&(!s.left39?.weapon||s.two))fail()\n   stepTitle31(s);')
  s=s.replace("app.innerHTML='<div class=\"library\">","app.innerHTML=home42()+'<div class=\"library\">").replace("label=o.textContent,alias=", "label=(o.parentNode.tagName==='OPTGROUP'?o.parentNode.label+' · ':'')+o.textContent,alias=")
  s=s.replace("   if(s.leftTwo42&&","   if(s.omit42&&(!Array.isArray(s.omit42)||s.omit42.length>30||s.omit42.some(j=>!Number.isInteger(j)||j<0||j>30)))fail()\n   if(s.leftTwo42&&")
  s=s.replace("tx30('右手面板 · 按单手显示','Right weapon · one-handed stats')","tx30('当前武器面板 · ','Weapon stats · ')+gripLabel42(b)").replace("function report(r){\n const o=book[b.weapon]", "function report(r){\n const g=leftGrip42(b)?{...leftBuild39(b),two:true}:b\n if(g!==b)r=compute(g)\n const o=book[g.weapon]").replace("gripLabel42(b)+'</small><h2>'+esc(o.n)+' +'+b.up","gripLabel42(b)+'</small><h2>'+esc(o.n)+' +'+g.up").replace("if(variants(o).length>1)h+=btn('比较全部质变'","if(g===b&&variants(o).length>1)h+=btn('比较全部质变'")
 if f=='安装包工程/使用说明.txt':s+='\n3.10 按单目标 PvE 直伤估算，不含异常爆发、持续扣血、实际碰撞、敌人出招、PvP 或联机。步骤保留武器和握持，使用当前属性和护符。配装与战斗页均可切换握持。\n'
 save(f,s)
save('site/ui.css',read('site/ui.css')+'\n.scope42{padding:10px 14px;border-left:3px solid #b69c65;margin:8px 0 14px;background:#b89b6012;font-size:.91em;line-height:1.6}#arts42{max-height:58vh;overflow:auto}#query42{width:100%;margin-bottom:10px}\n')
save('site/logic.js',read('site/logic.js').replace("if(id==='A8230'&&(b.mercy41||b.crit&&b.time<20))","if(!b.segment41&&id==='A8230'&&(b.mercy41||b.crit&&b.time<20))").replace("if(b.segment41&&B.fx41[id])","if(id==='A6020'||b.segment41&&B.fx41[id])"))
f='site/battle.js';s=read(f)
def rep(a,v):
 global s
 assert a in s,a
 s=s.replace(a,v)
def cut(a,z,v):
 global s
 i=s.index(a);s=s[:i]+v+s[s.index(z,i):]
rep("return {...gear,two:false,action:0,stack:0,guard:0}","return {action:0,stack:0,guard:0,...gear,two:!!c.two,leftTwo42:leftGrip42(c)}")
rep('b.left39=left39(b);b.reserve39','b.left39=left39(b);if(!b.left39.weapon||b.two)b.leftTwo42=false;b.reserve39')
rep("function bare39(id){return {weapon:id,up:0,aff:id?variants(book[id])[0].affinityId:0,ash:''","function bare39(id){return {weapon:id,up:0,aff:id?variants(book[id])[0].affinityId:0,ash:id==='W9010000'?'J10200':''")
rep('compute(panel40(left?leftBuild39(b):b))','compute(left?{...leftBuild39(b),two:leftGrip42(b)}:panel40(b))')
rep("'<div class=\"rack39\" data-native>","gripUI42()+'<div class=\"rack39\" data-native>")
cut(" sel(t('握持','Grip'),opt(0","}\n\nfunction swap39"," gripUI42()+pairHint42()\n")
cut('function available(c){','function calcWeapon','function available(c){return moves42(c)}\n')
rep('return !!(x&&y&&x[0]','return katana42(a,id)||!!(x&&y&&x[0]')
rep('if(c.two||!partner39','if(c.two||leftGrip42(c)||!partner39')
rep('other=B.items[left.weapon].dual39','other=katana42(c.weapon,left.weapon)?B.wak42:B.items[left.weapon].dual39')
rep("&&F.leftSkill41&&!!left39(b).weapon","&&!b.two&&(F.leftSkill41||leftGrip42(b))&&!!left39(b).weapon")
rep("try{b={...leftBuild39(old),left39:copy39(old)}","try{b={...leftBuild39(old),two:leftGrip42(old)||!shield39(left39(old).weapon),leftTwo42:false,left39:copy39(old)}")
# the selected hand must be evaluated before the temporary swap
rep("const data={side41:leftSkill41()?'L':'R',","const data={side41:activeLeft42?'L':'R',leftTwo42:leftGrip42(b),")
rep("if(!leftSkill41())return fn()","if(!leftSkill41())return fn()\n activeLeft42=true")
rep("finally{b=old}","finally{b=old;activeLeft42=false}")
rep("g.weapon&&(B.skills[art41(g)]||B.items[g.weapon]?.gem)?opt","g.weapon&&(i?!b.two:!leftGrip42(b))&&B.skills[art41(g)]?opt")
rep("if(skills){\n  input=", """if(skills){
  if(b.two)F.leftSkill41=false
  else if(leftGrip42(b))F.leftSkill41=true
  else if(!B.skills[art41(F.leftSkill41?left39(b):b)]&&B.skills[art41(F.leftSkill41?b:left39(b))])F.leftSkill41=!F.leftSkill41
  input=""")
rep("skillOptions41()+list.map(m=>opt(m[0],friendly(m[0]),F.move)).join('')","options42(list)")
rep("if(!raw)html+=btn('查看 35 项战技机制','profileBook('+(B.profiles[id]?id:301)+')')","if(!raw&&B.profiles[id])html+=btn(tx30('本战技机制','Skill details'),'profileBook('+id+')')")
rep("skill?.[0]||book[b.weapon].art||'未匹配战技'","skill?.[0]||tx30('无可用战技','No skill available')")
rep("const label=B.stageLabels[aid]?.[0]","const label=stage42(rows[i],id)")
rep("const filter=([h])=>id===305?","const filter=([h])=>[1165,1166,8000,4990,5590].includes(id)?true:id===305?")
rep("app.innerHTML='<div class=\"between title\"><h2>战斗模拟","app.innerHTML=limits42()+'<div class=\"between title\"><h2>战斗模拟")
rep("+input+stateUI41()", "+(magic?'':skillHint42())+input+stateUI41()")
rep("const c={...b,...s.effects41,left39:","const c={...b,leftTwo42:!!s.leftTwo42,...s.effects41,left39:")
rep("const m=s.ammo?shot31(c,s.ammo):available(c).find(m=>m[0]===s.move)","const m=s.ammo?shot31(s.leftTwo42?leftBuild39(c):c,s.ammo):motion33(s);if(m&&s.ammo&&s.leftTwo42)m.left41=m.two41=m.special41=true")
rep("return available(s).find(m=>m[0]===s.move)","return available(s).find(m=>m[0]===s.move)??(s.leftTwo42==null?extras41(s).find(m=>m[0]===s.move):null)")
rep("let pre=(m.crit41||100)/100,post=1","let pre=(m.crit41||100)/100,post=1,physicalOnly=1")
rep("if(!f||id==='A8230'||f[0]===112","if(!f||f[0]===112")
rep("if(!(id==='A2090'?","if(id==='A8040'&&!c.two)continue\n  if(!(id==='A8230'?(c.mercy41||c.crit&&c.time<20):id==='A2090'?")
rep("if(f[2])post*=f[1];else pre*=f[1]","if(id==='A2060')physicalOnly*=f[1];else if(f[2])post*=f[1];else pre*=f[1]")
rep("return {pre,post,ids}","return {pre,post,ids,physicalOnly}")
rep("if(u?.once&&(m.crit41||j===(m.hands39?m.hands39.indexOf(m.hands39[j]):0)))","if(u?.once)")
rep("r.extra[i]*f.pre*","r.extra[i]*f.pre*(i===0?f.physicalOnly:1)*")
rep("const r=compute({...b,action:-1}),boost=", "const r=compute({...b,action:-1,segment41:true}),boost=")
rep("const r=compute(c),boost=", "c.segment41=true;const r=compute(c),boost=")
rep("c={...b,two:false,action:-1},r=compute(c)","c={...b,two:false,action:-1,segment41:true},r=compute(c)")
rep("compute({...c,two:false,action:-1}):r","compute({...c,two:false,action:-1,segment41:true}):r")
rep("const vec=mv.map((m,i)=>(hand.dmg[i]*m*.01+power[i]*r.atk[i])*boost)","""const f42=bonus41(c,e,{},[aid,null,null,type===3?'pierce':''])
 const vec=mv.map((m,i)=>(hand.dmg[i]*m*.01+power[i]*r.atk[i])*boost*f42.pre*(i===0?f42.physicalOnly:1))""")
rep("sumHits([damage(e,vec,type??0)])","sumHits([damage(e,vec,type??0).map(v=>v*f42.post)])")
rep('return html+\'<p class="gold">选中段直伤',"""return html+skillStats42(total,st,e,unknown)+'<p class="gold">选中段直伤""")
rep("skill31={title,rows,id,low:!!lowRows&&F.lack25===id}","""skill31={title,rows,id,low:!!lowRows&&F.lack25===id}
 if(!raw&&!skill31.low&&!B.buffs41[id]&&!Object.keys(scenario).length){
  const normal=rows.map((z,i)=>[z,i]).filter(([z])=>!B.noFP25[id]?.includes(z[0])&&!/Lacking FP|Insufficient FP/i.test(B.stageLabels[z[1]]?.[0]||''))
  if(normal.length===1)scenario[normal[0][1]]=1
  else html+='<small data-native>'+tx30('存在多段或互斥派生，请按实际命中填写次数。','Multiple possible hits. Enter actual counts.')+'</small>'
 }""")
rep("function fp33(s){","""function fp33(s){
 const cost=baseFP42(s)
 return cost!=null&&s.kind!=='spell'&&b.tal.includes('A6020')?Math.round(cost*B.crest42):cost
}
function baseFP42(s){""")
rep("function sp33(s,m){","function sp33(s,m){\n if(s.art33===801)return s.low33?18:12")
rep("if(!raw&&skill)html+=costTable37(skill)","if(!raw&&skill)html+=id===801?'<small data-native>'+tx30('精力 12，FP 不足时 18（社区参考，未实测）。','Stamina 12, low FP 18 (community estimate).')+'</small>':costTable37(skill)")
rep("u.status||u.value","u.value")
rep("冻伤基础','Base frost')+' +60'","冻伤基础','Base frost')+' +30'")
rep("毒基础','Base poison')+' +60'","毒基础','Base poison')+' +30'")
rep("tip+' · '+u.duration","tip+(u.status?t('（命中关联值 60，未叠加）',' (linked hit value 60 excluded)'):'')+' · '+u.duration")
rep("m=raw41?.parry41?null:raw41,", "m=raw41?.parry41?null:raw41||skillMotion42(s),")
rep("const compare=!!(m&&autoChain", "const compare=!!(raw41&&m&&autoChain")
rep("if(m)for(const h of m.hands39?", "if(raw41&&m)for(const h of m.hands39?")
rep("if(!m)notes.push(t('本步不计连击点与异常'","if(m&&!raw41)notes.push(t('本体战技按武器异常与连击参数试算','Melee skill buildup and chain estimate'));if(!m)notes.push(t('本步不计连击点与异常'")
rep("按当前目标、加点和增益重新计算","按当前目标、加点、护符、灵药和增益重新计算")
rep("return '<div data-native class=\"add31\">'", """return '<small data-native>'+tx30('每步保存武器和握持。加点、护符和灵药随当前配装重算。','Steps store weapons and grip. Stats, talismans and tears use the current build.')+'</small><div data-native class="add31">'""")
rep("const move=list.find(m=>m[0]===F.move)||list[0]", "const selectedMove42=list.find(m=>m[0]===F.move)||list[0],move=partial42(selectedMove42,mask42(selectedMove42))||selectedMove42")
rep("if(move.ammo)input+=", "input+=hitChoice42(selectedMove42)\n   if(move.ammo)input+=")
rep("if(m)draft31={...data,move:F.move,ammo:m.ammo}","if(m)draft31={...data,move:F.move,ammo:m.ammo,omit42:mask42(m)}")
rep("return available(s).find(m=>m[0]===s.move)??(s.leftTwo42==null?extras41(s).find(m=>m[0]===s.move):null)","return partial42(available(s).find(m=>m[0]===s.move)??(s.leftTwo42==null?extras41(s).find(m=>m[0]===s.move):null),s.omit42)")
rep('双持分段 · 按全部命中估算','双持分段 · 按勾选命中估算')
rep('Dual wield · all hits assumed','Dual wield · selected hits')
rep("m.hands39?['L','R']:[m.left41?'L':'R']","m.hands39?[...new Set(m.hands39)]:[m.left41?'L':'R']")
rep("app.innerHTML=limits42()+","app.innerHTML=limits42()+warnings42()+")
rep("263 项中 58 项同耗按一次估算，170 项异耗，35 项未匹配行为。","相同精力消耗按一次估算。")
rep("Of 263 skills, 58 use one estimated cost, 170 have mixed costs and 35 lack behaviors.","Equal stamina costs counted once.")
rep("const label=stage42(rows[i],id)","const f=bonus41(b,e,{},[aid]);const label=[stage42(rows[i],id),...f.ids].filter(Boolean).join(' · ')")
rep("const k=s.buff41&&s.art33===214?2:c.filter", """const labels42=[...new Set(s.parts.map(([z])=>B.stageLabels[z[1]]?.[0]?.match(/\\b[RL][12]\\b/)?.[0]))]
 const input42=labels42.length===1?['L2','R1','R2','L1'].indexOf(labels42[0]):-1
 const k=s.buff41&&s.art33===214?2:c[input42]>=0?input42:c.filter""")
rep("return pick+sel(t('本步消耗分支'", """return (b.tal.includes('A6020')?'<small>'+t('卡利亚徽章按 75% 试算，取整待核。','Crest ×0.75, rounding provisional.')+'</small>':'')+pick+sel(t('本步消耗分支'""")
rep("['L2','R1','R2','L1'][i]+' · '+x+' FP'","['L2','R1','R2','L1'][i]+' · '+(b.tal.includes('A6020')?Math.round(x*B.crest42):x)+' FP'")
rep("if(id==='A8040'&&!c.two)continue","if(id==='A8040'&&!c.two||id==='A8150'&&!c.aim42||id==='A3090'&&m.spell42)continue")
rep(":cats.includes(f[0])",":(B.categories42[id]||[f[0]]).some(tag=>cats.includes(tag))")
rep("if(!B.tags41[aid]?.includes(112))boost=1","if(!B.tags41[aid]?.some(k=>k===112||k===111))boost=1")
rep("if(id==='A3090'&&cast.charged)factor*=1.15","if(id==='A3090'&&cast.charged&&B.tags41[s[0]]?.includes(110))factor*=1.15")
rep("const vec=s[1].map((v,i)=>v*.01*(res.spell[i]||0)*r.atk[i]*factor)","const fx=bonus41({...c,tal:c.tal.filter(id=>!['A8230','A2060'].includes(id))},e,{spell42:true},[s[0]])\n const vec=s[1].map((v,i)=>v*.01*(res.spell[i]||0)*r.atk[i]*factor*fx.pre)")
rep("const hit=damage(e,vec,[3,1,2,0][s[3]]??0)","const hit=damage(e,vec,[3,1,2,0][s[3]]??0).map(v=>v*fx.post)")
rep("syncGear();saveFight()","syncGear();b.aim42=!!F.aim42;saveFight()")
rep("const data={side41:","const data={aim42:!!F.aim42,side41:")
rep("const c={...b,leftTwo42:!!s.leftTwo42","const c={...b,aim42:!!s.aim42,leftTwo42:!!s.leftTwo42")
rep("if(F.mode==='events')details+=poise31","""if(!magic&&b.tal.includes('A8150'))input+='<label data-native>'+tx30('本步精密瞄准（狙击弓护符）','Precision aim this step')+'<input type="checkbox" '+(F.aim42?'checked':'')+' onchange="F.aim42=this.checked;fight()"></label>'
 if(F.mode==='events')details+=poise31""")
rep("const amount39=v[5]?.[seg].data[k+5]??power","""const track=m.tracking42?.[seg]
       const amount39=track?(track[2]?power:0):(v[5]?.[seg].data[k+5]??power)
       const fixed42=track?(B.fixed42[track[0]]?.[k]||0):0""")
rep("if(!(amount39>0))continue","if(!(amount39>0||fixed42>0))continue")
rep("u.v+=amount39*rate/100","u.v+=amount39*rate/100+fixed42")
rep("本体战技按武器异常与连击参数试算","按本机命中参数试算连击及已识别异常，独立弹道不继承武器异常")
rep("Melee skill buildup and chain estimate","Local buildup and chain estimate. Projectiles exclude weapon buildup")
rep("if(s.kind==='weapon'&&motion33(s)?.hands39)return friendly(s.move)", "if(s.kind==='weapon'&&motion33(s)?.hands39)return friendly(s.move)+(s.omit42?.length?tr31(' · 部分命中',' · partial hits'):'')")
rep("if(F.mode==='events')details+=poise31(b.weapon,'',null,F.anim)", "if(F.mode==='events')details+=poise31(leftSkill41()?left39(b).weapon:b.weapon,'',null,F.anim)")
rep("const audit=B.items[b.weapon].check29","const audit=move.left41?null:B.items[b.weapon].check29")
rep("poise31(b.weapon,b.two?'2h':'1h',move)", "(move.special41?'':poise31(b.weapon,b.two?'2h':'1h',move))")
save(f,s+'\nlet activeLeft42=false\n'+Path('history/combat42.js').read_text('utf8'))

