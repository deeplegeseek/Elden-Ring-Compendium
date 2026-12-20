from pathlib import Path
p=Path('site/logic.js')
s=p.read_text('utf8').replace("Math.floor((v*m+1e-6)*10)/10","Math.round(v*m*10)/10")
s=s.replace("if(id==='A2051'||id==='A2041')","if(id==='A4060'||id==='A4080'||id==='A4090'&&!b.full||id==='G11008'&&!b.bubble)")
s=s.replace("if(e.effectEndurance&&", """if((id==='A2160'&&!b.blood)||(id==='A2170'&&!b.rot)){warnings.push(o.n+' 未触发');continue}
  if(e.effectEndurance&&""").replace("'G1210'","'G1210','A2160','A2170'")
s=s.replace("const ratio=round(weight)/capacity","const ratio=round(weight)/(derived[3]*(mul.equipWeightChangeRate||1))")
s=s.replace("c==='two'?b.two&&!w.paired&&w.weaponType<50","c==='two'?b.two&&!w.paired&&w.weaponType<50")
p.write_text(s,'utf8')
p=Path('site/ui.js')
s=p.read_text('utf8').replace("return Object.entries(o.effect||{})","return Object.entries(o.extra||{}).map(([k,v])=>metric(k,v)).join('')+Object.entries(o.effect||{})")
s=s.replace(' if(o.w){',""" if(o.spell)h+=table(['智力','信仰','感应','基础 FP','精力','记忆格'],[o.spell])
 if(o.art)h+='<p>原始战技　'+esc(o.art)+'</p>'
 if(o.w){""").replace("o.id,o.info,o.desc","o.id,o.info,o.art,o.desc")
s=s.replace('></label></section><section id="output">','></label>\'+[[\'blood\',\'附近出血\'],[\'rot\',\'附近中毒或腐败\'],[\'bubble\',\'泡状露滴首击\']].map(([k,v])=>\'<label>\'+v+\'<input type="checkbox" \'+(b[k]?\'checked\':\'\')+\' onchange="b.\'+k+\'=this.checked;update()"></label>\').join(\'\')+\'</section><section id="output">')
s=s.replace(" h+='<small>仅计主手", """ if(variants(o).length>1)h+=btn('比较全部质变','rank()')
 h+='<small>仅计主手""")
s+="""
function rank(){
 const o=book[b.weapon],rs=variants(o).map(w=>compute({...b,aff:w.affinityId})).sort((a,b)=>b.power-a.power)
 pop('<h2>同条件质变对比</h2><p>按增益折算排序。分属性攻击会受到不同减伤。</p>'+table(['质变','AR','增益后','出血','冻伤',''],rs.map(r=>[affinities[r.w.affinityId],r.ar,r.power,Math.floor(r.data[7]),Math.floor(r.data[8]),btn('选用','b.aff='+r.w.affinityId+';dlg.close();update()')])))
}
"""
p.write_text(s,'utf8')
