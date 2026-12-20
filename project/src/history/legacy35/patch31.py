from pathlib import Path
import re
base=Path('history/base31')
def read(p):return Path(p).read_text('utf-8-sig')
def put(p,s):Path(p).write_text(s,'utf-8-sig')
def change(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
for f in ('app.py','setup.iss','make.py','使用说明.txt','site/index.html'):
 s=read(base/f).replace('2.8','2.9')
 if f.endswith('.txt'):s+='\n2.9 选单可输入名称或编号，点击带 ⓘ 的指标查看解释。战斗模拟可添加动作组合并在本机保存。出手韧性为参数核对结果，未实测。\nSearch dropdowns by name or ID. Select ⓘ for help. Save sequences under Combat. Attack poise is parameter-based, not playtested.\n'
 put(f if f.startswith(('app','site')) else '安装包工程/'+f,s)
put('site/ui.css',read(base/'site/ui.css')+'\n'+read('style31.css'))
s=read(base/'site/ui.js')
change(re.search('const metric=.*',s)[0],'const metric=metric31')
change(';mount30(d)',';mount30(d);init31()')
change('h+=benefit29(r)','h+=gloss31();h+=benefit29(r)')
s=s.replace(",'AR',",",tr31('面板攻击','Attack rating'),").replace(",'增益后','动作','削韧'",",'增益后',tr31('含动作加成','Move bonuses'),'削韧'")
put('site/ui.js',s+'\n'+read('search31.js'))
s=read(base/'site/battle.js')
a=s.index('function castSpell(');b=s.index('const sumHits',a)
s=s[:a]+'function castSpell(c,e,part=F.part,count=F.count,cast=F){'+s[s.index('{',a)+1:b].replace('F.','cast.')+s[b:]
a=s.index('function shot29(c)');b=s.index('function benefit29',a)
s=s[:a]+'function shot29(c){return shot31(c,F.ammo)}\n'+s[a:b].replace('shot29(c)','shot31(c,ammo)').replace('F.ammo','ammo')+s[b:]
change("if(x.mv!=null)h+='<details><summary>展开单手", "if(x.mv!=null)h+=summaryPoise31(id,x)+'<details><summary>展开单手")
change('function fight(){','function fight(){\n skill31=null')
change("input='<h2>'+esc(book[b.weapon].n)","input=sel('武器',choices(all.filter(o=>o.w),b.weapon,false),'setWeapon(this.value);F.move=\"\";fight()')+'<h2>'+esc(book[b.weapon].n)")
change('const audit=B.items[b.weapon].check29',"if(!move.ammo)details+=poise31(b.weapon,b.two?'2h':'1h',move)\n   const audit=B.items[b.weapon].check29")
change('if(magic&&x.charge25!=null)',"if(F.mode==='events')details+=poise31(b.weapon,'',null,F.anim)\n if(magic&&x.charge25!=null)")
change("!!lowRows&&F.lack25===id].join('/'))","!!lowRows&&F.lack25===id].join('/'))\n skill31={title,rows}")
change('r.dmg=r.dmg.map((x,i)=>x+flat','skill31={title:B.skills[id][0],rows:segs,ammo:key,flat}\n r.dmg=r.dmg.map((x,i)=>x+flat')
change("+input+\n '<label>动作间隔","+setup31_placeholder+\n '<label>动作间隔")
s=s.replace('setup31_placeholder','input+setup31(calc)')
change("encounter29(e):'')+'</section></div>'\n saveFight()", """encounter29(e):'')+'</section></div><section id="chain31" data-native></section>'
 render31()""")
put('site/battle.js',s+'\n'+read('poise31.js')+'\n'+read('combo31.js').replace('在下方','在上方').replace('actions below','actions above'))
put('../../work/test_package29.py',read('../../work/test_package28.py').replace('2.8.0','2.9.0'))

