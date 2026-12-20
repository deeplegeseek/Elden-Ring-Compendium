from pathlib import Path
import json
def read(f):return (Path('history/base40')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def block(a,b,x):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+x+s[j:]
for f in ['site/data.json','site/battle.json']:
 d=json.loads(read(f));d['meta']['appVersion']='3.8.0'
 Path(f).write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),'utf8')
for f in ['app.py','build.py','安装包工程/make.py','安装包工程/setup.iss','安装包工程/windows.spec','安装包工程/使用说明.txt','site/link.js','site/index.html','BUILD.md']:
 s=read(f).replace('release37','release38').replace('3.7','3.8')
 if f.endswith('.txt'):s=s.split('3.8 左右手单独')[0]+'3.8 配装页自由选择左右手装备，握持与动作在战斗模拟中选择。\nChoose equipment in Build. Select grip and moves in Combat.\n'
 write(f,s)
f='site/battle.js';s=read(f)
block("function mode39(c){","function assign39(side", """function panel40(c){
 const {jump39,filter39,...gear}=c
 return {...gear,two:false,action:0,stack:0,guard:0}
}
function sync39(){
 b.left39=left39(b);b.reserve39??={}
 delete b.jump39;delete b.filter39
}
""")
block("  if(side==='L'&&v)b.two=false"," }else{\n  g[k]=v","")
rep(" F.move='';update()\n}\nfunction reserve39"," update()\n}\nfunction reserve39")
block("  b.two=false;b.filter39='';b.jump39=", "function guard39(g)", " }\n update()\n}\n")
block(" const filtered=left&&b.filter39"," const opts=", " const weapons=all.filter(y=>y.w)\n")
block(" (left?'<div class=\"filters39\">"," const v=aff39(g)", """ '</div>'
 h+=input('weapon',t('装备','Equipment'),opts(weapons,id,left))
 if(!o)return h+'</section>'
""")
rep("const r=compute(left?leftBuild39(b):b)","const r=compute(panel40(left?leftBuild39(b):b))")
block(" if(left&&!b.two&&!shield"," return h+'</section>'","")
block("function rack39(){"," '<details class=\"reserve39\"", """function rack39(){
 const t=tx30,r=compute(panel40(b))
 return '<div class="rack39" data-native><div class="toolbar39"><b>'+t('手持装备','Equipment')+'</b><span class="load39">'+t('总负重 ','Load ')+r.weight+' / '+r.capacity+' · '+t(r.roll,({轻:'Light',中:'Medium',重:'Heavy',超重:'Overloaded'})[r.roll])+'</span>'+(left39(b).weapon?btn(t('左右互换','Swap hands'),'swap39()','copy39'):'')+'</div><div class="hands39">'+handCard39('R')+handCard39('L')+'</div>'+
""")
block('function pairStance39(', 'function fightHands39()', '')
block(" assign39('R',l);assign39('L',r);",'\n}'," assign39('R',l);assign39('L',r);update()")
rep("||(b.jump39&&list.find(m=>m[0]===jump39))||list.find(m=>m[0]===labels[b.action])||list[0]","||list[0]")
block("'</label>'+\n sel('连击档位'", "\n}\nconst phys", "'</label>'") if "'</label>'+\n sel('连击档位'" in s else None
if " sel('连击档位'" in s:
 i=s.index(" sel('连击档位'");s=s[:i].rstrip().removesuffix('+')+s[s.index('\n}\nconst phys',i):]
rep("  input=fightHands39()", """  input=fightHands39()
  if([...b.tal,...b.mix].some(id=>series36[id]))input+=sel(tx30('连击档位','Stack tier'),[0,1,2,3].map(n=>opt(n,n,b.stack)).join(''),'b.stack=+this.value;fight()')
  if(F.move==='Guard Counter'&&b.mix.includes('G2011070'))input+=sel(tx30('瞬防层数','Deflect stacks'),[0,1,2,3,4].map(n=>opt(n,n,b.guard||0)).join(''),'b.guard=+this.value;fight()')""")
write(f,s)
f='site/ui.js';s=read(f)
rep("+' 3.7'","+' 3.8'");rep('Poise-3.7','Poise-3.8')
rep("['3.5.0','3.6.0','3.7.0']","['3.5.0','3.6.0','3.7.0','3.8.0']")
rep("if(p==='fight'&&page==='build')F.move='';","")
rep("b.jump39=false;b.filter39='';","")
rep("const r=compute(b),o=book[b.weapon]\n const gear=","const r=compute(panel40(b)),o=book[b.weapon]\n const gear=")
rep("btn('保存方案','savePlan()','primary')","btn('保存方案','savePlan()')+' '+btn(tx30('战斗模拟','Combat'),\"go('fight')\",'primary')")
rep("+metric('动作折算',r.actionPower)","")
block("+metric(b.jump39?", "+metric('精力恢复加值'",'')
rep("右手面板 · 不含左手伤害","右手面板 · 按单手显示")
rep("Right weapon · excludes left damage","Right weapon · one-handed stats")
rep("return h+'<p>'+btn('进入战斗模拟',\"launch39(b.jump39?jump39:labels[b.action])\",'primary')+'</p>'","return h")
rep("plans.push({name,b:structuredClone(b)})","plans.push({name,b:structuredClone(panel40(b))})")
rep("const rows=plans.map(p=>compute(p.b))","const rows=plans.map(p=>compute(panel40(p.b)))")
rep("compute({...b,aff:w.affinityId})","compute({...panel40(b),aff:w.affinityId})")
rep("tr31('含动作加成','With bonuses'),tr31('选定动作','Move'),'削韧',","")
block("r.level,r.ar,r.power,r.actionPower,p.b.jump39?", "r.hp,r.poise", "r.level,r.ar,r.power,")
rep("b=structuredClone(plans[\"+i+\"].b);go('build')","b={...structuredClone(panel40(plans[\"+i+\"].b)),two:b.two,guard:b.guard,stack:b.stack};go('build')")
write(f,s)
f='tests/run.py';s=read(f).replace('Poise-3.7','Poise-3.8')
rep(""" p.get_by_role('button',name='双持跳劈',exact=True).click()""",""" assert ev("!app.innerText.match(/双持跳劈|预览动作|持盾反击|瞬防层数|动作削韧|配对/) && document.querySelector('#right39 select').length+1===document.querySelector('#left39 select').length")
 ev("F.move='R1 1';F.mode='weapon';b.two=false")""")
rep("b.jump39&&b.weapon","F.move==='R1 1'&&!b.jump39&&b.weapon")
rep(" p.locator('.move39 button').click()", """ p.locator('.title .primary').click()
 assert ev("F.move==='R1 1'")
 p.locator('select[onchange*="F.move=this.value"]').first.select_option('Jumping L1',force=True)""")
rep("mode39(b)==='shield'&&b.action===5","shield39(left39(b).weapon)&&F.move===jump39")
rep("style39('two');","b.two=true;");rep("style39('one');","b.two=false;")
rep(" p.get_by_role('button',name='持盾反击',exact=True).click()", """ ev("F.move='R1 1'")
 pick39('left','巨剑')
 assert ev("b.spares[2]==='W4000000'&&b.weapon==='W11010000'&&!app.innerText.includes('配对')")""")
rep("b.action===5&&app.innerText","F.move==='R1 1'&&app.innerText")
i=s.rindex("select_option('Jumping L1'");s=s[:i]+s[i:].replace("select_option('Jumping L1'", "select_option('Guard Counter'")
write(f,s)

