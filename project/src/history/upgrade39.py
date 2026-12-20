from pathlib import Path
def read(f):return (Path('history/base39')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
for f in ['app.py','build.py','安装包工程/make.py','安装包工程/setup.iss','安装包工程/windows.spec','安装包工程/使用说明.txt','site/link.js','site/index.html','tests/run.py','BUILD.md']:
 s=read(f).replace('release36','release37').replace('3.6','3.7')
 if f.endswith('.txt'):s+='\n3.7 左右手单独选择装备、强化和质变。双持跳劈使用跳跃 L1，持盾选择防御反击。双手共握只使用右手装备。\nSeparate hand settings. Select Jumping L1 for paired attacks or Guard Counter with a shield. Two-handing uses the right weapon.\n'
 write(f,s)
f='site/ui.js';s=read(f)
rep("+' 3.6'","+' 3.7'");rep("Poise-3.6","Poise-3.7");rep("['3.5.0','3.6.0']","['3.5.0','3.6.0','3.7.0']")
rep("metric('动作削韧',esc(r.stance))","metric(b.jump39?tx30('双持跳劈削韧','Dual jump stance'):'动作削韧',esc(b.jump39?pairStance39(b,r):r.stance))")
rep("function setWeapon(id){","function setWeapon(id){b.jump39=false;b.filter39='';")
rep('store();build();document','syncGear();store();build();document')
rep('<div class="build"><section><h3>出身与加点',"""<div class="build"><div class="top39">'+rack39()+'</div><section><h3>出身与加点""")
a=s.index(" '<section><h3>主手与动作");z=s.index(" '<h3>护符</h3>'",a)
s=s[:a]+" '<section>'+\\n".replace('\\n','\n')+s[z:]
rep("'<small>当前主手　/　PvE</small>","'<small data-native>'+tx30('右手面板 · 不含左手伤害','Right weapon · excludes left damage')+'</small>")
rep("timerPanel32()+skillBonus32()+gloss31()","timerPanel32()+skillBonus32()+'<details><summary>'+tx30('指标解释','Metric guide')+'</summary>'+gloss31()+'</details>'")
rep("btn('进入战斗模拟',\"go('fight')\",'primary')","btn('进入战斗模拟',\"launch39(b.jump39?jump39:labels[b.action])\",'primary')")
rep("+(affinities[p.b.aff]||'固有'),r.level","+(affinities[p.b.aff]||'固有')+(p.b.spares?.[2]?'<br>'+tx30('左手 ','Left ')+esc(name39(p.b.spares[2]))+' +'+left39(p.b).up:''),r.level")
rep("moves[p.b.action],esc(r.stance)","p.b.jump39?tx30('双持跳劈','Dual jump'):moves[p.b.action],esc(p.b.jump39?pairStance39(p.b,r):r.stance)")
rep(" const r=compute(x);if(!Number.isFinite", """ if(x.spares&&(!Array.isArray(x.spares)||x.spares.length!==5||x.spares.some(id=>id&&!book[id]?.w)))fail()
  if(x.left39&&(x.left39.weapon!==x.spares?.[2]||!valid39(x.left39)))fail()
  for(const [i,g] of Object.entries(x.reserve39||{}))if(!['0','1','3','4'].includes(i)||x.spares?.[i]!==g.weapon||!valid39(g))fail()
  const r=compute(x);if(!Number.isFinite""")
rep("   if(s.kind==='spell'&&", """   if(s.left39&&(!valid39(s.left39)||!s.spares||s.spares[2]!==s.left39.weapon||s.spares.length!==5||s.spares.some(id=>id&&!book[id]?.w)))fail()
   if(s.kind==='weapon'&&s.move?.includes('L1')&&(!s.left39||!motion33(s)?.hands39))fail()
   if(s.kind==='spell'&&""")
write(f,s)
f='site/battle.js';s=read(f)
rep(" b.spares??=Array(5).fill('')"," b.spares??=Array(5).fill('');sync39()")
a=s.index('function gearExtras(');z=s.index('function coatValues',a);s=s[:a]+s[z:]
rep("function friendly(n){","function friendly(n){if(n.includes('L1'))return EN30?'Dual · '+n:n===jump39?'双持跳劈 · 跳跃 L1':'双持 · '+n.replace('Running','跑动').replace('Rolling','翻滚').replace('Backstep','后撤');")
rep("function actionIndex(n){return","function actionIndex(n){if(n===jump39)return 3;return")
rep("return B.moves[B.items[c.weapon].mv]?.[c.two?'2h':'1h']||[]","return [...(B.moves[B.items[c.weapon].mv]?.[c.two?'2h':'1h']||[]),...pairMoves39(c)]")
rep("  const move=list.find(m=>m[0]===F.move)","  const move=list.find(m=>m[0]===F.move)")
rep("function calcWeapon(c,e,move){","function calcWeapon(c,e,move){\n if(move.hands39)return pairCalc39(c,e,move)")
rep("for(const id of [cast.cast,c.spares?.[2]])","for(const id of [cast.cast,c.two?'':c.spares?.[2]])")
rep("  const move=list.find(m=>m[0]===F.move)||list.find","  const move=list.find(m=>m[0]===F.move)||(b.jump39&&list.find(m=>m[0]===jump39))||list.find")
a=s.index("  input=sel('武器',choices",s.index('function fight()'));z=s.index('  if(move){',a)
s=s[:a]+"""  input=fightHands39()
"""+s[z:]
rep("   details='<p>'+[...new Set(move[6]", """   if(move.hands39)details=pairDetails39(move,calc)
   else{
   details='<p>'+[...new Set(move[6]""")
rep("  }else details='<p>当前装备没有", "   }\n  }else details='<p>当前装备没有")
rep(" if(s.kind==='weapon')return hand+"," if(s.kind==='weapon'&&s.move.includes('L1'))return friendly(s.move)+' · '+name39(s.weapon)+' +'+s.up+' / '+name39(s.left39.weapon)+' +'+s.left39.up\n if(s.kind==='weapon')return hand+")
rep("const data={weapon,up,aff,two,ash,coat,correction,kind:F.mode","const data={weapon,up,aff,two,ash,coat,correction,left39:copy39(left39(b)),spares:[...b.spares],kind:F.mode")
rep("const c={...b,factors36:s.factors36","const c={...b,left39:s.left39||bare39(''),spares:s.spares||['','','','',''],factors36:s.factors36")
rep("return [sumHits(a.hits),a.st,a.r.lack.length>0,uncertain32(c,m),a.r]","return [sumHits(a.hits),a.st,a.r.lack.length>0,uncertain32(c,m),a.r,a.rows39]")
rep("function uncertain32(c,m){","function uncertain32(c,m){\n if(m?.hands39)return true")
rep(" if(s.kind!=='weapon'||s.ammo)return null"," if(s.kind!=='weapon'||s.ammo)return null\n if(s.move.includes('L1'))return pairMoves39(s).find(m=>m[0]===s.move)")
rep('B.point36[z[0]]','(B.point36[z[0]]??B.point39[z[0]])')
rep('      if(!(power>0))return\n      const u=stat[k]\n      u.at=elapsed\n      for(const rate of rates){',"""      const u=stat[k]
      for(const [seg,rate] of rates.entries()){
       const amount39=v[5]?.[seg].data[k+5]??power
       if(!(amount39>0))continue
       u.at=elapsed""")
rep('u.v+=power*rate/100','u.v+=amount39*rate/100')
rep("  if(magic&&j>=2)v=Math.max", """  if(!magic&&!c.two&&left39(c).weapon&&(move.hands39||shield39(left39(c).weapon))){
   const l=left39(c),lw=aff39(l).find(x=>x.affinityId===l.aff)
   v=Math.max(v,lw?.requirements[keys[j]]||0)
  }
  if(magic&&j>=2)v=Math.max""")
rep("function recommend(){","function recommend(){\n if(F.move.includes('L1'))return toast(tx30('双持请在配装中切换右手后对比','Compare pairs in the build editor'))")
rep("+(magic?'':btn('比较候选武器'", "+(magic||F.move?.includes('L1')?'':btn('比较候选武器'")
rep("if(m?.hands39)return true","if(m?.hands39)return true")
rep("'<small data-native>'+tx30('预计直伤", "'<small data-native>'+tx30('预计直伤")
write(f,s+'\n'+Path('history/hand-ui39.js').read_text('utf-8-sig'))
write('site/ui.css',read('site/ui.css')+'\n'+Path('history/hand39.css').read_text('utf-8-sig'))

f='tests/run.py';s=Path(f).read_text('utf-8-sig')
rep(""" p.click('#lang30');p.wait_for_selector('#lang30');ev("audit28();rows28('全部')")""",Path('history/tests39.txt').read_text('utf-8-sig').rstrip())
write(f,s)

