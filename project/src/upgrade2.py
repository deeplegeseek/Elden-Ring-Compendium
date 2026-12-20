from pathlib import Path
import shutil
p=Path('site')
old=Path('v1')
if not old.exists():
 old.mkdir()
 for f in [*p.glob('*.js'),p/'index.html',Path('app.py'),Path('elden_loot.py'),Path('desk.spec')]:shutil.copyfile(f,old/f.name)
def read(k):return (old/k).read_text('utf8')
s=read('elden_loot.py').replace('"/book/link.js")','"/book/link.js","/book/battle.json","/book/battle.js")')
Path('elden_loot.py').write_text(s,'utf8')
shutil.copytree('../双模式源码/web','atlasUI',dirs_exist_ok=True)
s=read('app.py').replace('1.0")','2.0")').replace('shutil.copyfile(SOURCE, SCRIPT)','shutil.copytree(SOURCE.parent/"atlasUI",APP_HOME/"atlas",dirs_exist_ok=True)\n            shutil.copyfile(SOURCE, SCRIPT)')
Path('app.py').write_text(s,'utf8')
Path('desk.spec').write_text(read('desk.spec').replace('datas=[',f"datas=[('{Path('atlasUI').resolve().as_posix()}','atlasUI'),"),'utf8')
s=read('index.html').replace('<button data-page="plans">','<button data-page="fight">战斗模拟</button><button data-page="enemy">敌人图鉴</button><button data-page="plans">').replace('<script src="/book/ui.js">','<script src="/book/battle.js"></script><script src="/book/ui.js">')
(p/'index.html').write_text(s,'utf8')
s=read('ui.js').replace('plans:compare,map:maps','plans:compare,map:maps,fight:fight,enemy:enemy').replace("fetch('/book/data.json').then(r=>r.json()).then(d=>{","Promise.all(['data','battle'].map(s=>fetch('/book/'+s+'.json').then(r=>r.json()))).then(([d,f])=>{B=f;")
s=s.replace("o.id,o.info,o.art,o.desc","o.id,o.info,o.art,o.desc,B.items[o.id]?.class,B.items[o.id]?.special")
s=s.replace(" if(o.weight||effect(o))"," h+=details(o)\n if(o.weight||effect(o))")
s=s.replace("if(o.w)setWeapon(o.id)","if(o.w)setWeapon(o.id)")
s=s.replace("function setWeapon(id){b.weapon=id;","function setWeapon(id){b.ash='';b.coat='';b.weapon=id;")
s=s.replace("function build(){","function build(){\\n syncGear();".replace('\\n','\n')).replace(" sel('质变',variants(o).map"," gearExtras(o)+sel('质变',affList(o).map").replace("rs=variants(o).map","rs=affList(o).map")
s=s.replace("b.aff=+this.value;update()","b.aff=+this.value;b.coat='';update()").replace("b.aff='+r.w.affinityId+';dlg","b.aff='+r.w.affinityId+';b.coat=\\'\\';dlg")
s=s.replace("'<h3>护符</h3>'","'<h3>护符</h3>'").replace('></label>\'+[[\'blood\'','></label>\'+buffExtra()+[[\'blood\'')
s=s.replace("return h\n}\nfunction savePlan", "return h+'<p>'+btn('进入战斗模拟',\"go('fight')\",'primary')+'</p>'\n}\nfunction savePlan")
s=s.replace("不模拟实际命中伤害。","战斗页按敌人逐段估算，未覆盖全部技能和条件。").replace("if(o.spell)h+=","if(o.spell)h+=")
s=s.replace("go('book')\n}).catch","prepare();go('book')\n}).catch")
(p/'ui.js').write_text(s,'utf8')
s=read('logic.js').replace("const ids=[...b.armor", """let coat=Array(12).fill(0)
 if(typeof B!=='undefined'&&B){
  for(const id of b.spares||[])if(id)weight+=DB.items[id].weight
  const c=coatValues(b,warnings);if(c)coat=c
 }
 const ids=[...b.armor""")
s=s.replace("const o=DB.items[id],e=o.effect||{};","""const o=DB.items[id],e={...o.effect};
  if(id==='A8160'){
   if(!b.sleep){warnings.push('托莉娜的微笑 未触发');continue}
   e.effectEndurance=30;for(let i=0;i<5;i++)e['atk'+i]=1.2
  }
  if(id==='P680000'&&b.blood&&b.time<20)atk=atk.map(v=>v*1.1)
  const series={A2080:[3,5,10],A2081:[6,8,13],A1250:[4,6,11],G11013:[9,13,20]}[id]
  if(series&&b.stack&&(id!=='G11013'||b.time<180))atk=atk.map(v=>v*(1+series[b.stack-1]/100))
  if(id==='A2040'&&b.low)atk=atk.map(v=>v*1.2)
  if(id==='A4080'&&b.low)for(let j=0;j<5;j++)def[j]*=e['def'+j]||1
  """)
s=s.replace("b.time>=e.effectEndurance","b.time>=e.effectEndurance*(b.tal.includes('A3060')&&['G6050','G6600'].includes(id)?1.3:1)")
s=s.replace("if(unconditional.has(id))","if(unconditional.has(id)||id==='A8160'||id.startsWith('P5160'))").replace("if(c===undefined)warnings","if(c===undefined&&!['A3000','A3001','A3040','A3050','A3090'].includes(id)&&!(id==='A2040'&&b.low))warnings")
s=s.replace("const dmg=result.data.slice", """result.data=result.data.map((v,i)=>v+coat[i])
 const dmg=result.data.slice""").replace("return {...result,stats,w,hp","return {...result,atk,extra,mul,stats,w,hp")
s=s.replace("const base=(attack[i]","const base=(attack[i]")
(p/'logic.js').write_text(s,'utf8')

