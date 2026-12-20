from pathlib import Path
p=Path('site/ui.js')
s=p.read_text('utf8').replace("['G6050','G6600','G820','G1210'].includes(id)","[...bodyIds,'G6600'].includes(id)").replace("choices([book.G6050,book.G820,book.G1210],b.body)","choices(bodyIds.map(id=>book[id]),b.body)").replace("b.full=this.checked;update()", "b.full=this.checked;if(b.full)b.low=false;update()").replace('仅计主手、防具和护符重量。','计入左右手六槽、防具和护符重量。').replace("b.body==='G6050'&&r.stats[6]<15","b.body&&r.stats[6]<(book[b.body].spell?.[1]||0)").replace("function update(){store();build()}","function update(){const y=scrollY,opened=[...document.querySelectorAll('.build details')].map(d=>d.open);store();build();document.querySelectorAll('.build details').forEach((d,i)=>d.open=!!opened[i]);window.scrollTo(0,y)}")
s=s.replace('if(o.w||o.slot',"""if(B.items[id]?.grease||B.items[id]?.enchant)h+=btn('作为附魔加入配装','applyCoating()')
 if(o.w||o.slot""")
s=s.replace("'+elements[i+5]", "'+elements[i+5]").replace("v?elements[i+5]+' '","v?(i===4&&eternal(id)?'永眠':elements[i+5])+' '")
s=s.replace('动作削韧来自此前攻略交接包','逐段倍率取自 <a href="https://github.com/kideuler/Elden-Ring-Calculator" target="_blank" rel="noopener">社区 1.16 动作表</a>，一周目敌人数据、动作削韧来自此前攻略交接包')
p.write_text(s,'utf8')
p=Path('site/logic.js')
s=p.read_text('utf8').replace("if(id==='A8160'){","""if(id==='A8050'&&!b.kill||id==='A8060'&&!b.madness||id==='A8100'&&!b.spirit){warnings.push(o.n+' 未触发');continue}
  if(id==='A8230'&&b.crit&&b.time<20)atk=atk.map(x=>x*1.2)
  if(id==='A8160'){""").replace("||id==='A8160'||","||['A8050','A8060','A8100','A8160'].includes(id)||")
s=s.replace("!['A3000'","!['A3000'").replace("['G6050','G6600'].includes(id)","o.spell")
s=s.replace("if(id==='A4080'&&b.low)for(let j=0;j<5;j++)def[j]*=e['def'+j]||1","").replace("id==='A4080'||","id==='A4080'&&!b.low||")
s=s.replace("if(!Object.keys(e).length){","if(!Object.keys(e).length){if(series||['A2110','A8210','A8230','P680000'].includes(id))continue;")
s=s.replace("const result=weaponStats", """if(b.tal.includes('A2110'))atk[0]*=weight<8?1.15-weight*.001875:weight<16?1.135-(weight-8)*.005625:weight<20?1.09-(weight-16)*.013125:weight<30?1.0375-(weight-20)*.00375:1
 if(b.tal.includes('A8210'))def=def.map(v=>v*(weight>=capacity?.8:weight>=.7*capacity?.9:1))
 if(b.oil&&b.mix.includes('G2011040')&&b.time<30)atk[2]*=1.2
 if(b.zone)atk[1]*=1.225
 const result=weaponStats""")
s=s.replace("if(b.tal.includes('A8210'))def=def.map(v=>v*(weight>=capacity?.8:weight>=.7*capacity?.9:1))","if(b.tal.includes('A8210'))def=def.map(v=>v*(weight>=capacity ? .8 : weight>=.7*capacity ? .9 : 1))")
p.write_text(s,'utf8')
p=Path('site/battle.js')
s=p.read_text('utf8')+"""
function applyCoating(){
 if(!B.items[b.weapon].enh.includes(Math.max(0,b.aff)))return toast('当前武器或质变不接受附魔')
 b.coat=selected;go('build')
}
"""
p.write_text(s,'utf8')
