from pathlib import Path
p=Path('site/battle.js');snap=Path('history/battle25.js')
if not snap.exists():snap.write_bytes(p.read_bytes())
s=snap.read_text('utf-8-sig')
def sub(a,z):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,z)
sub(' if(x.guard25)',""" h+=note28(x.audit28)+Object.values(x.moves28||{}).map(note28).join('')
 if(x.guard25)""")
sub('fmt(e.n+e.z+e.place+e.id)',"fmt(e.n+e.z+e.place+e.id+' '+(e.chara||''))")
sub('名称、地区或 NPC 编号','名称、地区、NPC 或配置编号')
sub("esc(e.place)+'</small>','selectEnemy","esc(e.place+enemy28(e))+'</small>','selectEnemy")
sub("esc(e.place)+'　/　'+e.id+'</small>","esc(e.place)+'　/　'+e.id+esc(enemy28(e))+'</small>")
sub("['减伤 %',...e.cut]])","['减伤 %',...e.cut]])+gear28(e)")
sub("btn('历版规则核对','auditBook25()')","btn('争议复核','audit28()')+' '+btn('历版规则核对','auditBook25()')")
sub('   if(move[6]){',"""   details+=note28(B.items[b.weapon]?.moves28?.[(b.two?'2h ':'1h ')+move[0]])
   if(move[6]){""")
sub("if(magic)details+=cyclePanel","if(magic)details+=note28(x.audit28)+cyclePanel")
sub("return '<p class=\"gold\">爆裂结晶露滴", """return (r?note28(B.items.G11017.audit28):'')+'<p class="gold">爆裂结晶露滴""")
p.write_text(s+'\n'+Path('review28.js').read_text('utf-8-sig'),'utf8')
p=Path('app.py');p.write_text(p.read_text('utf-8-sig').replace('图鉴与配装 · 2.5','图鉴与配装 · 2.6'),'utf8')
p=Path('../../work/verify25.py')
s=p.read_text('utf8').replace('2.5 PASS','2.6 PASS').replace(' return {combos,named',""" audit28()
 for(const [label,count] of [['仅待核',29],['机制待核',23],['来源待核',6],['参数已核',7],['全部',36]]){
  rows28(label)
  if(dlg.querySelectorAll('details').length!==count)throw Error(label)
 }
 dlg.close()
 for(const e of targets.filter(e=>e.audit28)){
  let text=enemyPanel({...e,bless:1})
  if(!text.includes(e.audit28[0])||(e.chara&&!text.includes(String(e.chara))))throw Error('npc '+e.id)
 }
 for(const [id,x] of Object.entries(B.items)){
  for(const [key,note] of Object.entries(x.moves28||{})){
   b=init();b.weapon=id;b.two=key.startsWith('2h');b.aff=variants(book[id])[0].affinityId
   F.move=key.slice(3);F.mode='weapon';fight()
   if(!document.body.innerText.includes(note[2]))throw Error(id+' '+key)
  }
  if(x.audit28&&!details(book[id]).includes(x.audit28[2]))throw Error('item '+id)
 }
 if(!tear25(['G11017'],0).includes('来源待核'))throw Error('tear')
 b=previous;F.mode='weapon';F.move='R2 1';fight()
 return {review:B.review28.length,contexts:targets.filter(e=>e.audit28).length,combos,named""")
p.with_name('verify28.py').write_text(s,'utf8')
