from pathlib import Path
f=Path('site/battle.js')
base=Path('history/ui21.js')
if not base.exists():base.write_bytes(f.read_bytes())
s=base.read_text('utf8')
s=s.replace(" if(magic){"," const skills=F.mode==='skill'||F.mode==='events'\n if(skills){details=skillView(e)}else if(magic){",1).replace("opt('spell','魔法与祷告',F.mode)","opt('spell','魔法与祷告',F.mode)+opt('skill','当前战技与派生',F.mode)+opt('events','DLC 动画参数',F.mode)").replace("  calc=castSpell(b,e)","  calc=castSpell(b,e)").replace("   details+=statusReport(e,calc.r)","   details+=extraHits(move,e,calc)+statusReport(e,calc.r)")
s=s.replace(" app.innerHTML='<div class=\"between title\"><h2>战斗模拟"," if(magic)details+=cyclePanel(e,calc.r)\n app.innerHTML='<div class=\"between title\"><h2>战斗模拟")
s=s.replace(" '<h3>加点与装备建议</h3>"," (skills?'':'<h3>加点与装备建议</h3>").replace("结果是局部建议。</small></p></section>","结果是局部建议。</small></p>')+'</section>")
s=s.replace("   if(move[6]){","   if(move[6]){")
s=s.replace("  if(x.mv!=null)h+=","  if(B.skills[x.skillId])h+=btn('查看当前战技与派生',\"setWeapon(selected);F.mode='skill';go('fight')\")\n  if(x.mv!=null)h+=")
s=s.replace('function castSpell(c,e){','function castSpell(c,e,part=F.part,count=F.count){').replace('s=x.segments[F.part]\n const r=compute(c)','s=x.segments[part]\n const r=compute(c)').replace('hits:Array(F.count).fill(hit),st:round(s[2]*F.count','hits:Array(count).fill(hit),st:round(s[2]*count')
s=s.replace('if(magic)details+=cyclePanel(e,calc.r)','if(magic)details+=cyclePanel(e,calc.r)+spellGroup(e,x)')
s=s.replace("  if(x.review){", """  if(x.individual){
   const [url,label,val]=x.individual
   h+='<p><a target="_blank" rel="noopener" href="'+esc(url)+'">Fextralife 单页 ↗</a>　'+esc(label)+'　'+esc(val)+'</p>'
  }
  if(x.review){""")
s+='\n'+Path('site/extensions22.js').read_text('utf-8-sig')
f.write_text(s,'utf8')
p=Path('app.py');p.write_text(p.read_text('utf8').replace('图鉴与配装 · 2.1','图鉴与配装 · 2.2'),'utf8')

