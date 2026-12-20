from pathlib import Path
def original(name):
 f=Path('site/'+name+'.js');snap=Path('history/'+name+'24.js')
 if not snap.exists():snap.write_bytes(f.read_bytes())
 return f,snap.read_text('utf-8-sig')
f,s=original('battle')
def swap(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
swap("if(specials[id])","""if(x.guard25)h+='<p class="gold">'+esc(x.guard25)+'</p>'
 if(id==='G11016'||id==='G11017')h+='<p>两份合用时延迟 2.9 秒，圣基础攻击 1750。单用为 800。弹道寿命均为 0.3 秒，不计入触发延迟。</p>'
 if(specials[id])""")
swap('return triggerChecks()+','return tear25(b.mix,b.time)+triggerChecks()+')
swap("['智','信','感','FP','精力','记忆格'],[o.spell]", """['智','信','感','FP','普通精力','记忆格'],[o.spell]""")
swap("if(magic)details+=cyclePanel", """if(magic&&x.charge25!=null)details+='<p class="gold">本次精力 '+(F.charged&&x.charge25?x.charge25:o.spell[4])+'</p><small>'+esc(x.review[1])+'</small>'
 if(magic)details+=cyclePanel""")
swap("btn('调整配装',", """btn('历版规则核对','auditBook25()')+' '+btn('调整配装',""")
swap(' const applicable=allRows.filter(filter)',""" const lowRows=!raw&&B.noFP25[id]
 if(lowRows)html+=sel('施放分支',opt(0,'FP 充足',+(F.lack25===id))+opt(1,'FP 不足',+(F.lack25===id)),'F.lack25=+this.value?'+id+':null;fight()')+'<small>每个动作单独选择 FP 状态。只填写实际命中的次数，蓄力与未蓄力分开计算。帧号从 1 开始，每秒 30 帧。</small>'
 const applicable=allRows.filter(filter).filter(z=>!lowRows||lowRows.includes(z[0])===(F.lack25===id))""")
swap("raw?F.anim:id].join('/')","raw?F.anim:id,!!lowRows&&F.lack25===id].join('/')")
swap('8600 强化表的独立攻击倍率异常','1.17 新增的 8600 强化表独立倍率异常')
f.write_text(s+'\n'+Path('audit25.js').read_text('utf-8-sig'),'utf8')
f,s=original('logic')
s=s.replace("if(e.effectEndurance&&", """if(id==='G11016'||id==='G11017')continue
  if(e.effectEndurance&&""")
f.write_text(s,'utf8')
p=Path('app.py');p.write_text(p.read_text('utf-8-sig').replace('图鉴与配装 · 2.4','图鉴与配装 · 2.5'),'utf8')
v=Path('../../work/verify24.py')
s=v.read_text('utf8').replace('2.4 PASS','2.5 PASS').replace(' return {combos,named',""" auditBook25()
 if(!dlg.innerText.includes('7586'))throw Error('audit')
 document.getElementById('auditQuery25').value='300000290 1.03.2';auditRows25(0)
 if(!dlg.innerText.includes('10701000=215'))throw Error('history')
 dlg.close()
 if(!tear25(['G11016','G11017'],2.8).includes('尚未触发')||!tear25(['G11017'],3.1).includes('弹道寿命内'))throw Error('tears')
 b=init();b.stats=Array(8).fill(50)
 for(const id of ['W64500000','W64520000','W64530000']){
  b.weapon=id;b.two=true;F.mode='weapon';F.move='Guard Counter';fight()
  if(!document.body.innerText.includes('352%'))throw Error(id)
 }
 F.mode='spell';chooseSpell('G6230');F.charged=true;fight()
 if(!document.body.innerText.includes('本次精力 38'))throw Error('charged')
 for(const [id,low] of Object.entries(B.noFP25)){
  b=init();b.stats=Array(8).fill(50)
  const gear=all.find(o=>o.w&&B.items[o.id].skillId==id)
  if(gear)b.weapon=gear.id
  else{
   b.ash=all.find(o=>o.t==='战灰'&&B.items[o.id].skillId==id).id
   b.weapon=all.find(o=>o.w&&ashes(o).some(j=>j.id===b.ash)).id
  }
  b.aff=affList(book[b.weapon])[0].affinityId;F.mode='skill';F.lack25=null;fight()
  if(!document.body.innerText.includes('施放分支')||low.some(h=>document.body.innerText.includes(String(h))))throw Error('normal '+id)
  scenario[0]=1;F.lack25=+id;fight()
  if(!low.every(h=>document.body.innerText.includes(String(h)))||scenario[0])throw Error('low '+id)
  for(const z of B.skills[id][2].filter(z=>low.includes(z[0]))){
   const value=skillAttack(b,compute(b),z,target())
   if(!Number.isFinite(value.hit))throw Error('hit '+z[1])
   if(z[1]===300000885&&(value.power.some(Boolean)||value.stance!==10))throw Error('slam')
  }
 }
 b=previous;F.mode='weapon';F.move='R2 1';fight()
 return {combos,named""")
v.with_name('verify25.py').write_text(s,'utf8')
