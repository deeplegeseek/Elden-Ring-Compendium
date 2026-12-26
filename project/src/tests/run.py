"""Regression suite. Run python tests/run.py with Playwright and Edge or Chromium."""
import os,threading,http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(root/'site'),**kwargs)
 def translate_path(self,path):return super().translate_path(path.replace('/book/','/'))
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 br=pw.chromium.launch(channel=os.getenv('RING_BROWSER','msedge' if os.name=='nt' else 'chromium'),headless=True)
 p=br.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(f'http://127.0.0.1:{server.server_port}/book/index.html');p.wait_for_selector('#lang30')
 ev=p.evaluate
 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)},pick=id=>{F.target=targets.findIndex(t=>+t.id===id);return target()}
  check(b.weapon==='W11010000','default')
  b.stats.fill(60);setWeapon('W110000');b.two=true;F.mode='weapon';F.move='R1 1';b.tal[0]='A2080';go('fight')
  const s={...draft31,gap:.2,reps:4},e=pick(21200056)
  const a=calculate31([s],e)
  check(a.log[3][3]===2&&a.log[2][8].includes('36'),'12+12+12')
  let timers=[0,0,0]
  track35(timers,0,30,0);track35(timers,30,45,.4)
  check(track35(timers,45,60,.8)&&timers.join()==='0,1.5,1.9','nonpersistent 60')
  check(track35(timers,60,60,1)&&timers.join()==='0,1.5,1.9','retrigger')
  const skip=[0,0,0];track35(skip,10,30,.1);check(skip.join()==='0,1.6,0','skip')
  F.multi36=true
  const multi=calculate31([{...s,reps:6}],e)
  check(multi.log[4][8].includes('1.30862')&&multi.log[5][8].includes('1.30862')&&multi.hp>calculate31([{...s,reps:6,stack32:0}],e).hp,'stack '+multi.log[4][8])
  check(calculate31([{...s,reps:2},{...s,gap:1.5,reps:2}],e).log[3][3]===0,'expiry')
  F.multi36=false
  check(targets.filter(x=>x.auto34).length===2943&&Object.values(B.point36).filter(x=>x!==100).length===209,'coverage')
  check(!bars34(pick(20300124))&&!bars34(pick(21900078)),'manual bars')
  check(points35([0,0,0,0,0,0,[0,[[1,0,0,0,0,3,7],[1,0,0,0,0,3,7]]],[6,6],[]])===6,'duplicate')
  check(sp33({parts:B.skills[100][2].map(z=>[z,1])})===45,'lion')
  check(sp33({parts:B.skills[114][2].map(z=>[z,1])})===null,'mixed')
  check(!pick(33501920).auto34,'crystal')
  check(limit33(e,2,6)===limit33(e,2,5)&&limit33({...e,chara:1},2,1)===null,'status')
  check(threshold34(pick(47100038))===304&&boundary34(pick(47200070),targets.find(o=>+o.id===47200070),1)===10073,'events')
  check(pick(47210070).part32===2,'second phase')
  check(!bars34(pick(20300024))&&!bars34(pick(52300096)),'manual')
  const shield=calculate31([{...s,reps:99}],pick(20300024));check(shield.hp===0&&shield.remaining===3493,'shield')
  setWeapon('W4000000');b.up=25;fight();const h={...draft31,reps:99,gap:.5}
  for(const [first,second] of B.rules34.shared){
   const t=pick(first),r=calculate31([h],t)
   check(+r.active.id===second&&r.active.hp===r.remaining&&+r.active.record35===second,'active '+first)
   check(r.active.res===targets.find(t=>+t.id===second).res,'threshold '+first)
  }
  for(const g of B.rules34.bars){
   const r=calculate31([h,h],pick(g[0]))
   check(+r.active.id===g[1],'real hit transition '+g[0])
  }
  check(mitigate(100,100)===40&&mitigate(250,100)===175,'defense')
  check(sumHits([[1.7],[1.7]])===2&&damage({cut:[0],d:[100],bless:2},[50],0)[0]===40,'rounding')
  const seen=new Set()
  for(const t of targets){F.target=t.i;seen.add(t.key35);const x=target();check(Number.isFinite(calculate31([s],x).hp),'enemy '+t.id)}
  check(seen.size===3222,'identity')
  pick(21100072);fight();const f={...F,target:0};check(resolve35(f)&&+targets[f.target].id===21100072,'migration')
  const row=targets[f.target],name=row.n;row.n='renamed';targets.reverse()
  try{check(resolve35(f)&&targets[f.target]===row,'stable key')}finally{targets.reverse();row.n=name}
  const backup=snapshot32();validate32(backup);check(csv35(' =1')[0]==="'",'csv')
  const legacy=structuredClone(backup),old={...F};delete old.targetKey35;delete old.targetKey36
  legacy.schemaVersion=32;legacy.appVersion='3.2.0';legacy.state['desk.combat2']=JSON.stringify(old);validate32(legacy)
  check(JSON.parse(legacy.state['desk.combat2']).targetKey36===targets[old.target].key36,'old index')
  return [a.log.map(x=>x[3]),seen.size,'PASS']
 }"""))
 ev("setWeapon('W9000000');F.mode='skill';go('fight');scenario[0]=1;fight()")
 select=p.locator('select[onchange*="cost37"]')
 assert select.count()==0
 ev('scenario[2]=1;fight()')
 select.select_option('300000565')
 assert ev('sp33(draft31)===40')
 ev('F.steps31=[];add31();saveFight()')
 assert ev("""()=>{
  const snap=snapshot32(),state=validate32(snap)['desk.combat2']
  if(state.steps31[0].cost37!==300000565||calculate31(state.steps31,target()).sp!==40)return false
  state.steps31[0].cost37=300000000;snap.state['desk.combat2']=JSON.stringify(state)
  try{validate32(snap);return false}catch{return true}
 }""")
 # Exercise equipment via the same searchable selectors used in the editor.
 ev("b=init();b.stats.fill(60);F.steps31=[];go('build')")
 def pick39(side,query):
  box=p.locator('#'+side+'39 [role=combobox]').first
  box.click();box.fill(query);box.press('Enter')
 pick39('right','山贼弯刀')
 assert ev("!app.innerText.match(/双持跳劈|预览动作|持盾反击|瞬防层数|动作削韧|配对/) && document.querySelector('#right39 select').length+1===document.querySelector('#left39 select').length")
 ev("F.move='R1 1';F.mode='weapon';b.two=false")
 pick39('left','剥尸曲剑')
 assert ev("F.move==='R1 1'&&!b.jump39&&b.weapon==='W7040000'&&b.left39.weapon==='W7080000'")
 ev("edit39('L','aff',11);edit39('L','up',25)")
 assert ev("b.up===0&&b.aff===0&&b.left39.aff===11&&b.left39.up===25")
 p.locator('.title .primary').click()
 assert ev("F.move==='R1 1'")
 p.locator('select[onchange*="F.move=this.value"]').first.select_option('Jumping L1',force=True)
 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  check(draft31.move===jump39&&draft31.left39.up===25,'draft')
  const dmg=(c)=>calcWeapon(c,target(),available(c).find(m=>m[0]===jump39))
  const a=dmg(b),c=dmg({...b,left39:{...b.left39,up:0}})
  check(a.hits.length===4&&a.hits[0][0]===c.hits[0][0]&&a.hits[1][0]>c.hits[1][0],'independent hands')
  add31();saveFight()
  const victim={...target(),res:Array(7).fill(99999)},q=calculate31(steps31(),victim)
  check(q.hp===sumHits(a.hits)&&q.st===a.st&&q.stat[2].v>0,'timeline')
  const build=structuredClone(b)
  const doc=snapshot32();validate32(doc)
  check(JSON.parse(doc.state['desk.b']).left39.up===25,'backup')
  go('build');reserve39(3,'W31130000');reserve39(3)
  check(shield39(left39(b).weapon)&&F.move===jump39&&b.reserve39[3].up===25,'swap left')
  check(calculate31(steps31(),victim).hp===q.hp,'frozen left hand')
  reserve39(3);check(b.left39.up===25&&b.left39.aff===11,'restore left')
  b.two=true;check(!pairMoves39(b).length&&!b.jump39,'grip')
  b.two=false;swap39();check(b.weapon==='W7080000'&&b.up===25&&b.spares[2]==='W7040000','swap')
  const legacy={...init(),spares:['','','W31130000','','']}
  check(left39(legacy).weapon==='W31130000'&&left39(legacy).up===0,'legacy')
  const weapons=all.filter(o=>o.w)
  let pairs=0,shields=0
  for(const o of weapons){
   if(shield39(o.id)){shields++;check(B.items[o.id].guards39[bare39(o.id).aff]?.length>0,'shield '+o.id)}
   if(!partner39(o.id,o.id))continue
   const cfg={...init(),...bare39(o.id),spares:['','',o.id,'','']}
   const m=pairMoves39(cfg).find(m=>m[0]===jump39)
   check(m&&m.hands39.includes('L')&&m.hands39.includes('R')&&Number.isFinite(sumHits(dmg(cfg).hits)),'dual '+o.id)
   pairs++
  }
  check(pairs===327&&shields===81,'coverage '+pairs+'/'+shields)
  b=init();go('build')
  return [pairs,shields,'Hands PASS']
 }"""))
 ev("F.move='R1 1'")
 pick39('left','巨剑')
 assert ev("b.spares[2]==='W4000000'&&b.weapon==='W11010000'&&!app.innerText.includes('配对')")
 pick39('left','黄铜盾')
 assert ev("b.spares[2]==='W31130000'&&F.move==='R1 1'&&app.innerText.includes('防御强度 61')")
 ev("edit39('L','up',25)")
 assert ev("app.innerText.includes('防御强度 75')&&compute(b).weight===10.5")
 p.locator('.title .primary').click()
 assert ev("F.move==='R1 1'")
 p.locator('select[onchange*="F.move=this.value"]').first.select_option('Guard Counter',force=True)
 assert ev("draft31.move==='Guard Counter'&&draft31.weapon==='W11010000'&&draft31.left39.up===25")
 ev("go('build')")
 p.click('#lang30');p.wait_for_selector('#left39')
 assert ev("app.innerText.includes('Guard boost 75')&&b.left39.up===25")
 ev("go('fight');audit28();rows28('全部')")
 assert ev("document.querySelectorAll('#reviewRows28>details').length===36")
 with p.expect_download(timeout=5000) as pending:ev('audit32();export32()')
 assert pending.value.suggested_filename=='Poise-1.01.csv' and pending.value.path().stat().st_size>100
 print(ev("""()=>{
  const check=(v,m)=>{if(!v)throw Error(m)},old=structuredClone(b),oldF=structuredClone(F)
  b=init();b.spares=Array(5).fill('');b.stats.fill(60);b.two=false;F.mode='weapon';F.steps31=[];F.cycle=1
  const e=target(),step=k=>{F.mode='weapon';F.move=k;fight();check(draft31?.move===k,k);return structuredClone(draft31)}
  assign39('L',bare39('W30000000'))
  const a=step('Left · Parry'),g=step('Guard Counter'),c=step('1h Crouch R1'),r=step('Riposte')
  check(calculate31([a,g,c,r],e).rows[0].hit===0,'parry')
  const hit=s=>calculate31([s],e).hp,j=step('Jumping R2'),h=step('Charged R2 1'),base=[hit(j),hit(h),hit(r)]
  b.tal[0]='A2180';check(hit(j)>base[0]&&hit(h)===base[1],'claw')
  b.tal[0]='A2130';check(hit(j)===base[0]&&hit(h)>base[1],'axe')
  b.tal[0]='A2090';check(hit(r)>base[2]&&hit(j)===base[0],'critical')
  b.tal[0]='';check(hit({...j,state41:'stagger',factor41:2})>=base[0]*2,'stagger')
  b.ash='J60700';pick41('@0');F.buff41=true;fight()
  check(draft31?.buff41,'cragblade')
  const u=structuredClone(draft31),v=step('R1 1'),z=calculate31([u,v],e),y=calculate31([v],e)
  check(z.rows[1].hit>y.hp&&z.st>y.st&&calculate31([{...u,gap:60},v],e).rows[1].hit===y.hp,'duration '+JSON.stringify(z.rows))
  assign39('L',{...bare39('W1030000'),ash:'J20100'})
  pick41('@1');F.buff41=true;fight()
  check(draft31?.side41==='L'&&draft31.weapon==='W1030000'&&b.weapon==='W11010000','left skill')
  const w=structuredClone(draft31),l=step('Left · Offhand L1 1'),q=step('R1 1'),mix=calculate31([w,q,l],e)
  check(mix.rows[1].hit===hit(q)&&mix.rows[2].hit>hit(l),'hand isolation')
  pick41('@1');check(skill31?.rows.length,'skill rows');scenario[0]=1;fight()
  check(draft31.parts.length===1&&calculate31([draft31],e).hp>0,'projectile')
  changeAsh41('R','J60100');pick41('@0');F.buff41=true;fight()
  const next=structuredClone(draft31),normal=step('R1 1'),once=calculate31([next,normal,normal],e)
  check(next.art33===601&&once.rows[1].hit>once.rows[2].hit&&once.rows[2].hit===hit(normal),'one hit')
  let n=0
  for(const o of all.filter(o=>o.w&&B.items[o.id].extra41)){
   const ctx={...b,...bare39(o.id),left39:bare39(''),spares:Array(5).fill('')}
   for(const m of available(ctx)){
    const val=calcWeapon(ctx,e,m)
    check(Number.isFinite(sumHits(val.hits))&&Number.isFinite(val.st),o.id+m[0]);n++
   }
  }
  const arts=new Set(),damaging=new Set(),allRows=new Set(),unrated=new Set(),issues=[]
  F.mode='skill';F.leftSkill41=false;F.buff41=false;F.lack25=null
  for(const o of all.filter(o=>o.w)){
   for(const ash of ['',...ashes(o).map(x=>x.id)]){
    const g={...bare39(o.id),ash},id=art41(g)
    if(!B.skills[id]||arts.has(id))continue
    g.aff=aff39(g)[0].affinityId;assign39('R',g);skill31=null
    try{
     skillView(e)
     if(!skill31){if(B.profiles[id]||B.buffs41[id])arts.add(id);continue}
     arts.add(id)
     const r=compute({...b,action:-1})
     for(const z of skill31.rows){
      const k=id+'/'+z[0]+'/'+z[1],v=skillAttack(b,r,z,e)
      allRows.add(k)
      if(v.hit==null)unrated.add(k)
      else check(Number.isFinite(v.hit)&&Number.isFinite(v.stance),k)
      if(v.hit>0||v.stance>0)damaging.add(id)
     }
    }catch(err){issues.push([id,String(err)])}
   }
  }
  check(!issues.length,JSON.stringify(issues.slice(0,4)))
  check(arts.size===267&&!arts.has(1181)&&unrated.size===0,'skill coverage')
  b=old;Object.assign(F,oldF);F.buff41=false;F.leftSkill41=false;go('fight')
  return [n,arts.size,damaging.size,allRows.size,unrated.size,Object.keys(B.skills).filter(k=>!arts.has(+k)),'1.0 combat PASS']
 }"""))


 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60);F.steps31=[];F.mode='weapon';F.target=0;F.cycle=1;F.buff41=false;F.leftSkill41=false
  setWeapon('W4000000');b.up=25;assign39('L',bare39('W9000000'));go('fight');setGrip42(1)
  check(!available(b).some(m=>m.left41||m.hands39)&&!skillOptions41().includes('@1'),'right locked')
  const ar=compute(b).ar;check(ar===compute(panel40(b)).ar&&ar>compute({...b,two:false}).ar,'grip panel')
  plans=[];b.stack=2;b.guard=1;savePlan();saveNow();setGrip42(0);go('plans')
  check(app.innerText.includes(String(ar)),'compare value')
  load42(0);check(b.two&&b.stack===2&&b.guard===1&&compute(b).ar===ar,'load')
  go('fight');setGrip42(2)
  check(available(b).every(m=>m.left41)&&!skillOptions41().includes('@0'),'left locked')
  pick41('@1');scenario[0]=1;fight()
  check(draft31?.side41==='L'&&draft31.two&&draft31.weapon==='W9000000'&&b.weapon==='W4000000','left snapshot')
  check(calculate31([draft31],target()).stat[2].v>0,'skill status')
  setGrip42(0);F.mode='weapon';setWeapon('W9000000');assign39('L',bare39('W1100000'));F.move=jump39;fight()
  const pair=motion33(draft31)
  check(pair[6][1][0][0]===110895&&pair[6][1][0][1][0]===127,'wakizashi')
  const both=calculate31([draft31],target());toggle42(0,false)
  check(motion33(draft31).hands39==='R'&&calculate31([draft31],target()).st<both.st,'partial pair')
  toggle42(0,true)
  check(!partner39('W1030000','W1100000'),'not dagger')
  setWeapon('W9010000');check(art41(b)===102,'piercing fang')
  setWeapon('W4000000');changeAsh41('R','J10000');pick41('@0')
  check(draft31?.parts?.length===1&&draft31.parts[0][0][1]===300300820,'lion normal')
  b.tal[0]='A6020';check(fp33(draft31)===15,'crest')
  const d0=structuredClone(draft31);F.steps31=[d0];saveFight();store();validate32(snapshot32())
  skillIndex42();findArt42('狮子斩');check(document.getElementById('arts42').textContent.includes('#100'),'index');dlg.close()
  setWeapon('W3090000');b.two=true;b.stack=0;b.tal.fill('')
  const z=B.skills[1008][2].find(x=>[100,120].every(tag=>B.tags41[x[1]].includes(tag)))
  const skill=()=>skillAttack(b,compute({...b,segment41:true}),z,target()).hit
  const h=skill();b.tal[0]='A2130';const axe=skill();b.tal[1]='A8040';check(h>0&&axe>h&&skill()>axe,'skill talismans')
  const v=bonus41({...b,tal:['A2060']},{state41:'counter'},{},[0,null,null,'pierce'])
  check(v.pre===1&&v.physicalOnly===1.15,'spear')
  check(apply41(Array(12).fill(0),B.buffs41[227],{})[8]===30,'frost')
  check(B.arrows41[402].W50550000[1][0][1]===5037810,'arrow')
  const frost={kind:'spell',spell:'G4431',part:0,count:1,cast:'W33000000',level:0,reps:1,gap:1,...copy39(b)}
  check(skillMotion42(frost).tracking42[0][0]===44310&&B.fixed42[44310][3]===120,'spell fixed')
  const bow={...b,...bare39('W40000000'),two:false,tal:['A2150']},arrow=shot31(bow,'W50000000')
  check(sumHits(calcWeapon(bow,target(),arrow).hits)>sumHits(calcWeapon({...bow,tal:[]},target(),arrow).hits),'arrow talisman')
  F.mode='weapon';F.move='R1 1';fight();go('plans')
  return [ar,h,axe,skill(),'grip, compare, skills, buffs PASS']
 }"""))

 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60)
  Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'weapon',ammo:'W50000000',proc43:false,move:'Shot',gap:1,leftSkill41:false,buff41:false})
  setWeapon('W40000000');go('fight');const bow=structuredClone(b)
  setWeapon('W42000000');fight();const e=target()
  check(F.ammo==='W51000000'&&draft31.ammo===F.ammo&&compareResult42(b,e)[0]===roll31(draft31,e,0)[0]&&!compareResult42(bow,e),'resolved ammo')
  const snap=snapshot32(),f=JSON.parse(snap.state['desk.combat2']);f.ammo='bad';snap.state['desk.combat2']=JSON.stringify(f)
  let invalid=false;try{validate32(snap)}catch{invalid=true}check(invalid,'reject bad ammo')
  setWeapon('W4000000');b.up=25;b.ash='J10000';pick41('@0')
  const one=compareResult42(b,e),two=compareResult42({...b,two:true},e)
  const great={...b,...bare39('W3180000'),ash:'J10000',up:25}
  check(one[0]===roll31(draft31,e,0)[0]&&two[0]>0&&two[1]===36&&compareResult42(great,e)[0]>0,'skill compare')
  F.full32=false;F.stat=1;recommend43();check(ranked.length>0,'skill candidates');dlg.close();optimize();dlg.close()
  F.lack25=100;fight();check(draft31.parts.length===1&&draft31.parts[0][0][1]===300300821,'low branch')
  F.lack25=null;fight()
  const left={...b,leftTwo42:true,left39:copy39(great),spares:['','','W3180000','','']}
  check(compareResult42(left,e)[0]>0,'left skill compare')
  F.mode='weapon';F.move='R1 1';fight()
  check(compareResult42(left,e)[0]===sumHits(calcWeapon(left,e,available(left).find(m=>m[0]==='Left 2H · R1 1')).hits),'left hit')
  for(const [id,part,k,n] of [['G4361',0,3,270],['G4431',2,3,35],['G4400',0,3,100],['G7030',0,1,65],['G7210',1,2,40],['G7020',0,3,110]]){
   chooseSpell(id);F.part=part;fight()
   const val=calculate31([draft31],e)
   check(val.built43[k]===n&&app.innerText.includes(String(n)),id+' '+val.built43)
  }
  const ice=structuredClone(draft31)
  const no=roll31(ice,e,0);b.tal[0]='A2190';const yes=roll31(ice,e,0)
  check(yes[0]>no[0]&&yes[0]>=Math.floor(no[0]*1.1),'breath '+yes[0]+'/'+no[0])
  b.tal[0]='';check(!B.skills[103][2].some(z=>z[0]===301811901)&&B.skills[1166][2].length===7,'dragon')
  changeAsh41('R','J50100');pick41('@0')
  for(const [aid,amt]of [[30300863,70],[30300862,110]]){
   scenario={[skill31.rows.findIndex(z=>z[1]===aid)]:1};fight()
   check(calculate31([draft31],e).built43[3]===amt,'stomp '+aid)
  }
  F.cycle=3;check(cycle43()[0]===.95&&limit33(target(),2,0)===Math.floor(316*1.091*1.015),'journey 3')
  F.cycle=8;check(stance43(10)===6&&cycle43()[3]===1.09&&calculate31([ice],target()).stat[3].v===110,'journey 8')
  F.cycle=1;F.proc43=true
  const demo={...e,hp:10000,res:['100','60','100','100','Immune','Immune','Immune']}
  const hit=calculate31([{...ice,reps:2,gap:1}],demo)
  check(hit.proc43.burst===721&&hit.proc43.events[0].pct===730&&hit.stat[3].n===1&&hit.hp===2*roll31(ice,demo,0)[0],'frost lock')
  chooseSpell('G7030');fight();const rot=calculate31([{...draft31,gap:5}],demo)
  check(rot.proc43.dot===230,'rot ticks '+rot.proc43.dot)
  F.steps31=[{...draft31,gap:5}];fight();check(app.innerText.includes('230'),'rot summary')
  b.mix[0]='G11025';b.time=9;const fp=calculate31([{...ice,reps:2,gap:1}],e)
  check(fp.log[0][4]===0&&fp.log[1][4]>0&&fp.fp===fp.log[1][4],'fp timing')
  b.mix[0]='';b.time=0;F.mode='weapon';F.move='L1 1';setWeapon('W9000000');b.up=25;b.aff=11;assign39('L',{...copy39(b)});fight()
  const combo={...draft31,reps:5,gap:1},bleed=calculate31([combo],e)
  check(bleed.proc43.burst>0&&bleed.proc43.events.every(ev=>ev.id===105050),'bleed')
  F.proc43=false;check(calculate31([combo],e).hp===bleed.hp,'direct isolation')
  recommend43(true);check(ranked.length>0&&ranked[0].hand.weapon==='W9000000','paired candidates');dlg.close()
  setWeapon('W4000000');b.ash='J60100';pick41('@0');F.buff41=true;fight();const once=structuredClone(draft31)
  changeAsh41('R','J10000');const lion=structuredClone(draft31)
  check(calculate31([once,lion],e).rows[1].hit===calculate31([lion],e).hp,'no coating transfer across ashes')
  return [one[0],two[0],bleed.hp,bleed.proc43.burst,bleed.stat[2].n,'1.0 regression PASS']
 }"""))

 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60)
  Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'goods',goods44:'G300',proc43:true,whole44:false,leftSkill41:false,buff41:false})
  go('fight');const e=target()
  const select=app.querySelector('select[onchange*="F.mode=this.value"]')
  check([...select.options].map(x=>x.value).join()==='weapon,skill,spell,goods','four options')
  advanced44('a858_040000');check(dlg.innerText.includes('600000130')&&draft31.goods44==='G300','advanced');dlg.close()
  const all=Object.keys(B.goods44)
  for(const id of all){
   F.goods44=id;fight()
   const a=calculate31([draft31],e),g=B.goods44[id]
   check(Number.isFinite(a.hp)&&a.st===g.sa&&a.built43.every((x,i)=>x===g.source[0][i]),'throw '+id)
  }
  const val=id=>throw44(b,e,id),fire=val('G300'),knife=val('G1710')
  b.tal[0]='A2210'
  check(val('G300').jar===1.2&&val('G300').hp>fire.hp&&val('G2000300').jar===1.1&&val('G1710').hp===knife.hp,'jar')
  const item=id=>({...draft31,goods44:id,bullet45:B.goods44[id].bullet,gap:1})
  const ice=item('G360'),hot=item('G300'),cold=item('G1710')
  const a=calculate31([ice,cold,hot,cold],e)
  check(a.proc43.burst===322&&a.frostBonus===Math.floor(knife.hp*.2),'frost '+JSON.stringify([a.proc43,a.frostBonus,knife.hp]))
  F.whole44=true
  check(calculate31([ice],e).proc43.burst===313&&assignProc43(e,2,105050,4174,0).unit===578,'flat')
  F.whole44=false;F.steps31=[ice,hot,cold];fight();saveFight();validate32(snapshot32())
  const s=snapshot32(),f=JSON.parse(s.state['desk.combat2']);f.proc43='false';s.state['desk.combat2']=JSON.stringify(f)
  let rejected=false;try{validate32(s)}catch{rejected=true}check(rejected,'bool')
  const noNG=targets.filter(x=>!x.ng),missing=targets.filter(x=>x.ng&&!x.res43)
  F.cycle=8;check(noNG.length===8&&noNG.every(x=>stance43(10,x)===10)&&missing.length===163&&missing.every(x=>limit33(x,3,0)==null),'no ng')
  check(calculate31([ice],missing[0]).built43[3]===380,'missing raw')
  F.mode='weapon';F.steps31=[];setWeapon('W22500000');b.two=true;F.move='R2 1';fight()
  check(app.innerText.includes('2.64'),'NG total')
  F.cycle=1;const test={...e,hp:10000,res:['100','60','100','100','Immune','Immune','Immune']}
  chooseSpell('G7030');fight();const rot=calculate31([{...draft31,gap:1}],test)
  check(rot.proc43.dot===46&&summary43(rot).includes('1 / 90'),'tick cap')
  return ['1.0 items PASS',all.length,fire.hp,val('G300').hp,a.frostBonus]
 }"""))

 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60)
  Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'goods',goods44:'G360',contacts45:1,proc43:false,whole44:false,leftSkill41:false,buff41:false})
  delete F.bullet45;go('fight');const e=target()
  const use=(id,n=1)=>({...draft31,kind:'goods',goods44:'G'+id,bullet45:B.goods44['G'+id].bullet,contacts45:n,gap:1})
  const ice=use(360),fire=use(300),bone=use(1710)
  const frost=()=>calculate31([{...ice,reps:3}],e)
  const off=frost();F.proc43=true;const on=frost()
  check(on.stat[3].n===1&&off.stat[3].n===1&&off.stat[3].v===0&&on.hp===off.hp,'lock')
  check(summary43(on).includes('322 / 313'),'side by side')
  const a=calculate31([ice,fire,bone],e),d=calculate31([ice,bone,fire,bone],e)
  check(!a.frostBonus&&d.frostBonus===Math.floor(roll31(bone,e,0)[0]*.2),'thaw')
  check(calculate31([use(380),fire,fire],e).oilBonus===Math.floor(roll31(fire,e,0)[0]/2),'oil')
  const first=[316,344,349,354,359,364,369,374]
  for(let i=1;i<=8;i++){F.cycle=i;for(const [k,extra]of [0,98,388,845].entries())check(limit33(target(),2,k)===first[i-1]+extra,'threshold '+i+' '+k)}
  F.cycle=1
  for(const id of [2000660,2000670,2000680,2000690,2000700,2000710,2000760,2000740,380,450,2000380,3030,3050,3051,3060,3070])check(B.goods44['G'+id],'missing '+id)
  for(const id of [340,470,2000340])check(calculate31([use(id,2)],e).built43[2]===140,'flies')
  for(const [id,n]of [[650,4],[2000650,8],[1750,5],[1831,5],[320,16]]){
   check(Math.max(...Object.values(B.goods44['G'+id].graph).map(x=>x.numShoot))===n,'graph '+id)
   const one=calculate31([use(id)],e),multi=calculate31([use(id,n)],e)
   check(multi.hp===one.hp*n&&one.fp===multi.fp,'per throw '+id)
  }
  const legacy=use(340);delete legacy.bullet45;delete legacy.contacts45
  check(calculate31([legacy],e).built43[2]===0,'preserve initial legacy hit')
  for(const [id,g]of Object.entries(B.goods44))for(const h of [g,...g.alts]){
   const z={...use(id.slice(1)),bullet45:h.bullet},a=calculate31([z],e)
   check(a.built43.every((v,k)=>h.source[0][k]===v)&&Number.isFinite(a.hp)&&a.st===h.sa,'branch '+id+' '+h.bullet)
  }
  const alt=B.goods44.G320.alts[0];F.goods44='G320';F.bullet45=alt.bullet;F.contacts45=3;fight();add31()
  check(draft31.bullet45===10032013&&roll31(draft31,e,0)[1]===9,'branch')
  validate32(snapshot32());go('plans');check(app.innerText.includes(item31('G320'))&&app.innerText.includes('FP'),'plan '+app.innerText.slice(0,220))
  go('fight')
  const snap=snapshot32()
  for(const [k,v]of [['whole44','false'],['contacts45',201],['bullet45',123]]){
   const copy=structuredClone(snap),data=JSON.parse(copy.state['desk.combat2']);data[k]=v;copy.state['desk.combat2']=JSON.stringify(data)
   let rejected=false;try{validate32(copy)}catch{rejected=true}check(rejected,'reject '+k)
  }
  const base=throw44(b,e,'G1700').hp,baseFire=throw44(b,e,'G300').hp
  b.tal[0]='A2081';b.stack=3
  check(throw44(b,e,'G1700').hp===base&&throw44(b,e,'G300').hp===baseFire,'no stack')
  b.tal[1]='A8110'
  check(throw44(b,e,'G1700').smith===1.1&&throw44(b,e,'G1700').hp>base&&throw44(b,e,'G300').hp===baseFire,'smith')
  b.tal=['A2190','','',''];b.stack=0
  check(B.skills[1039][2].length===8&&B.skills[1039][2].every(z=>bonus41(b,e,{},[z[1]]).pre===1)&&bonus41(b,e,{},[300405900]).pre===1.15&&bonus41(b,e,{},[300405910]).pre===1&&bonus41(b,e,{},[70200]).post===1.1,'roar')
  b.tal[0]='A6020';check(fpModel45(14,'skill',0).raw===10.5&&discount43(14,'skill',0)===11,'round')
  b.tal[0]='';b.armor[0]='P1900000';check(fpModel45(15,'skill',0).raw===12.75&&discount43(15,'skill',0)===13,'scarab')
  b.armor[0]='';b.mix[0]='G11025';check(discount43(15,'skill',9)===0&&discount43(15,'skill',10)===15,'free boundary');b.mix[0]=''
  F.mode='weapon';F.steps31=[];setWeapon('W1100000');assign39('L',bare39('W1100000'));F.move='L1 1';fight()
  const pair=motion33(draft31)
  check(pair[6][0]==='a029_034000'&&pair[6][1].map(z=>z[0]).join()==='110805,110800','dual wak')
  setWeapon('W2240000');b.ash='J60000';pick41('@0');F.buff41=true;fight()
  const buff=structuredClone(draft31)
  F.mode='weapon';F.move='R2 1';F.buff41=false;fight()
  const move=structuredClone(draft31),calc=()=>calculate31([buff,move,move],e)
  F.last45=false;const all=calc();F.last45=true;const last=calc()
  check(last.rows[1].hit<all.rows[1].hit&&last.rows[1].hit>last.rows[2].hit&&last.rows[2].hit===all.rows[2].hit,'last vs all '+JSON.stringify(last.rows))
  const led=ledger45(100,[[0,40,0],[4,60,0]],[{at:0,period:1,unit:20,k:1,count:4}],5)
  check(led.baseKill===4&&led.withKill===3,'ledger')
  return ['1.0 checks',base,first,last.rows[1].hit,all.rows[1].hit]
 }"""))




 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60)
  Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'goods',goods44:'G300',contacts45:1,proc43:false,whole44:false,last45:false,carry46:false})
  delete F.bullet45;delete F.more46;go('fight')
  const e=target(),row=(id,n=1)=>({...draft31,goods44:'G'+id,bullet45:B.goods44['G'+id].bullet,contacts45:n,more46:{}})
  for(const id of [300,301,302,2000300]){const g=B.goods44['G'+id];check(volley46(g,g)===1,'spawn '+id)}
  check(volley46(B.goods44.G650,B.goods44.G650)===4,'ancestor')
  check(volley46(B.goods44.G320,B.goods44.G320)===1&&volley46(B.goods44.G320,B.goods44.G320.alts[0])===16,'lightning count')
  for(const id of [1760,3000,3010,3011,3080,3510,3580,2001700,2001710,2002030,2003001,2003130,2003140,2003150,2003160,2003180,2003190,2003200,2020027])check(B.goods44['G'+id],'coverage '+id)
  const x=row(3011),z=B.goods44.G3011.alts[0],y={...x,bullet45:z.bullet},both={...x,more46:{[z.bullet]:3}}
  const combined=calculate31([both],e)
  check(combined.fp===50&&combined.hp===roll31(x,e,0)[0]+3*roll31(y,e,0)[0],'one cost')
  check(!valid45({...x,more46:{123:3}})&&!valid45({...x,more46:{[x.bullet]:1}}),'reject extra')
  const swarm=calculate31([{...row(340),more46:{10034002:1}}],e)
  check(swarm.st===1&&swarm.built43[2]===70,'swarm initial and subsequent')
  for(const id of [640,2000740])check(calculate31([row(id,15)],e).built43[4]===435,'cloud')
  b.tal[0]='A8110'
  for(const id of [1830,1831,1840,1841])check(throw44(b,e,'G'+id).smith===1,'stone')
  check(throw44(b,e,'G2001710').smith===1.1,'harpoon')
  const wheel=B.skills[1039][2],make=(idx,low33)=>({kind:'skill',art33:1039,branch33:0,low33,parts:idx.map(j=>[wheel[j],1])})
  check(!staleWheel45(make([0]))&&fp33(make([0]))===3&&staleWheel45(make([4]))&&fp33(make([4]))==null&&!staleWheel45(make([4],true))&&staleWheel45(make([0,4],true))&&staleWheel45(make([0,4],false)),'legacy wheel')
  b.tal[0]='A6020';check([3,15,20].map(x=>discount43(x,'skill',0)).join()==='3,12,15','ceiling')
  b.armor[0]='P1900000';check(discount43(15,'skill',0)===10,'combined')
  b.tal[0]='';b.armor[0]='';b.mix[0]='G11025'
  check(fp33({kind:'skill',art33:1002,branch33:0},9)===5&&fp33(make([0]),9)===0&&fp33(make([0]),10)===3,'tongues')
  b.mix[0]=''
  const boss={...targets.find(x=>+x.id===21200056),hp:2,bless:1,res:e.res}
  const seq=[row(360),row(300)]
  const reset=calculate31(seq,boss);F.carry46=true;const carry=calculate31(seq,boss)
  check(reset.bars45===2&&carry.bars45===2&&reset.stat[3].n===0&&carry.stat[3].n===1,'carry')
  const led=ledger45(100,[[0,50,0,1,1,1],[2,55,0,2,1,2]],[],3)
  check(led.baseAt.join()==='2,1,2','origin')
  F.steps31=[both];F.last45=true;F.whole44=true;fight();saveFight();validate32(snapshot32())
  setWeapon('W1100000');assign39('L',bare39('W1100000'))
  const paired=pairMoves39(b)
  for(const [k,id,hits,hands,cost]of TWIN_FIXTURE){
   const m=paired.find(x=>x[0]===k)
   check(m&&m[6][0]===id&&m.hands39===hands&&m[5]===cost&&JSON.stringify(m[6][1])===JSON.stringify(hits),'pair '+k)
  }
  return ['1.0 mixed hits, cost, migration, carry PASS',combined.hp,paired.length]
 }""".replace("TWIN_FIXTURE",(root/'history/twins46.json').read_text('utf8'))))


 print(ev("""()=>{
  const check=(v,k)=>{if(!v)throw Error(k)}
  b=init();b.spares=Array(5).fill('');b.stats.fill(60)
  Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'goods',goods44:'G300',contacts45:1,proc43:false,whole44:false,last45:false,carry46:false,resetShared47:false,autoBars34:true})
  delete F.bullet45;delete F.more46;go('fight')
  const e=target(),row=id=>({...draft31,goods44:'G'+id,bullet45:B.goods44['G'+id].bullet,contacts45:1,more46:{}})
  for(const [id,j,total] of [[300,0,1],[3010,1,7],[3011,1,14],[320,1,48],[3510,0,20],[2003180,0,13],[2003200,0,5]]){
   const g=B.goods44['G'+id],counts=[g,...g.alts].map(x=>branches47(g,x).reduce((n,r)=>n+r.count,0))
   check(counts[j]===total,id+' '+counts)
  }
  for(const [id,n] of [[3580,15],[3580,35],[490,10],[600,10],[2003140,2]]){
   F.goods44='G'+id;delete F.bullet45;fight()
   check(app.textContent.includes('×'+n),'window '+id+' '+n)
  }
  F.goods44='G300';delete F.bullet45;fight()
  for(const [id,k] of [[45000010,1.5],[45102030,1.2]]){
   F.target=targets.findIndex(y=>+y.id===id);fight();const x=target(),hit=t=>throw44(b,t,'G2001710').hp
   check(x.harpoon47===k&&Math.abs(hit(x)-k*hit({...x,harpoon47:1}))<2,'dragon '+[id,x.harpoon47,hit(x),hit({...x,harpoon47:1})])
  }
  const seq=[row(2000380),row(300)],boss={...targets.find(x=>+x.id===21200056),hp:2,bless:1,res:e.res}
  const oil=x=>calculate31(seq,x).oilBonus
  check(!oil(boss),'new bar reset');F.carry46=true;check(oil(boss)>0,'new bar carry')
  for(const [id,next] of B.rules34.shared){
   const x={...e,id,maximum:500,hp:500,boundary34:.998}
   F.resetShared47=false;check(oil(x)>0,'shared carry '+id)
   F.resetShared47=true;check(!oil(x),'shared reset '+id+' '+calculate31(seq,x).active.id)
  }
  F.mode='weapon';setWeapon('W23100000');pick41('@0');F.lack25=1039;fight();scenario[0]=1;fight()
  check(draft31.low33&&fp33(draft31)==null&&!app.textContent.includes('FP L2 3'),'low fp')
  setWeapon('W2240000');b.ash='J60000';pick41('@0');F.buff41=true;fight();F.steps31=[structuredClone(draft31)];fight()
  check(app.querySelectorAll('input[onchange*="F.last45="]').length===1,'duplicate control')
  return ['1.0 branches, contacts, dragon, phase oil, FP, UI PASS']
 }"""))





 print(ev("""()=>{
 const check=(v,k)=>{if(!v)throw Error(k)}
 b=init();b.stats.fill(60);Object.assign(F,{mode:'goods',goods44:'G300',steps31:[],contacts45:1,target:targets.findIndex(t=>+t.id===21300014)});delete F.more46;delete F.bullet45;go('fight')
 for(const [id,n] of [[3050,6],[3051,14],[2003160,12],[3060,106]]){
  const g=B.goods44['G'+id];check(branches47(g,g).reduce((a,r)=>a+r.count,0)===n,'paths '+id)
 }
 for(const id of [3000,2000600]){
  F.goods44='G'+id;fight();check(!app.textContent.includes(tx30('按窗口试算','Estimate window')),'no repeat '+id)
 }
 F.goods44='G3060';fight();check(draft31.contacts45===1,'one hit default')
 check(!app.querySelector('[data-contact47]')&&calculate31([{...draft31,contacts45:106}],target()).hp===throw44(b,target(),'G3060').hp,'fan dedup')
 F.goods44='G2000740';cloud48(true)
 check(draft31.bullet45===210074000&&calculate31([draft31],target()).built43[4]===29,'sleep preset')
 cloud48(false);F.contacts45=15;fight()
 const sleepy=targets.findIndex(t=>t.res[4]>0&&t.res[4]<=400)
 F.target=sleepy;fight()
 const zz=calculate31([draft31],target())
 check(zz.log[0][8].includes(tx30('永眠 #','Eternal sleep #'))&&zz.built43[4]===435,'eternal '+zz.log[0][8].slice(0,90))
 F.cycle=1;F.proc43=true;F.autoBars34=true
 const row=(id,n=1)=>({...draft31,goods44:'G'+id,bullet45:B.goods44['G'+id].bullet,contacts45:n,more46:{},gap:2})
 const runs=[],edges=[5841,29987,19490,20365,10073]
 for(const [id]of B.rules34.shared){
 F.target=targets.findIndex(t=>+t.id===id)
 const e=target(),edge=boundary34(e,targets[F.target],1)
 check(edge===edges.shift()&&phase32(e,edge).part32===2&&phase32(e,edge+1).part32===1,'boundary '+id)
 for(const flag of [false,true]){
 F.resetShared47=flag
 const run=z=>calculate31([z,row(300),row(300)],{...e,hp:edge+1})
 const a=run(row(2000370,12)),o=run(row(2000380))
 check(a.stat[0].n===+!flag&&!!a.stat[0].lock43===!flag&&a.proc43.events[0].count===(flag?2:6),'dot '+id)
 check((o.oilBonus>0)===!flag&&o.log[0][6]===5&&o.log[1][6]===3,'oil stance '+id)
  }}
 
 const boss={...targets.find(x=>+x.id===21200056),hp:2,bless:1,res:target().res,res43:target().res43}
 for(const flag of [false,true]){
  F.carry46=flag
  const a=calculate31([row(2000370,12),row(300),row(300)],boss)
  check(a.bars45===2&&a.stat[0].n===+flag&&!!a.stat[0].lock43===flag&&a.proc43.events[0].count===(flag?6:2),'new bar poison')
 }
 return '1.0 shared paths, dedup 106, repeat flags, eternal sleep, phase boundaries and locks PASS'
 }"""))



 print(ev("""()=>{
 const check=(v,k)=>{if(!v)throw Error(k)}
 b=init();b.stats.fill(60);b.tal=['','','',''];b.time=0;b.sleep=false
 Object.assign(F,{target:targets.findIndex(t=>+t.id===21300014),cycle:1,steps31:[],mode:'goods',goods44:'G2001710',contacts45:1,distance49:30,quick49:false,proc43:true,wake49:true,farSleep49:false})
 delete F.whole44;delete F.more46;delete F.bullet45;go('fight')
 const e=target(),z=structuredClone(draft31),shot=changes=>calculate31([{...z,...changes}],e)
 const slow=shot({}),fast=shot({quick49:true}),far=shot({distance49:65}),miss=shot({distance49:110})
 check(slow.hp>fast.hp&&slow.st===7&&slow.sp===24&&fast.st===4.9&&fast.sp===12,'charge')
 check(far.hp===fast.hp&&far.st===7&&!miss.st&&!miss.hp&&miss.sp===24,'falloff')
 check(!valid45({...z,quick49:1})&&!valid45({...z,distance49:151})&&valid45(z),'validate')
 F.quick49=true;F.distance49=65;fight()
 check(draft31.quick49&&draft31.distance49===65&&shot(draft31).hp<fast.hp,'draft')
 F.steps31=[z,structuredClone(draft31)];fight();saveFight();validate32(snapshot32());F.steps31=[]
 const rad=targets.find(x=>+x.id===52200089)
 check(assignProc43(rad,2,6402,46134,0).unit===4563&&assignProc43(rad,3,1436100,46134,0).unit===3018,'Radahn')
 F.whole44=false;check(assignProc43(rad,3,1436100,46134,0).unit===3028,'legacy flat')
 F.goods44='G2000740';F.contacts45=15;b.tal[0]='A8160'
 F.target=targets.findIndex(t=>t.res[4]>100&&t.res[4]<=400);fight()
 const sleep={...draft31,gap:3},sequence=[sleep,{...z,gap:30},z],r=calculate31(sequence,target())
 check(Math.abs(r.rows[1].hit-r.rows[2].hit*1.2)<2&&r.log[1][8].includes('8 s'),'period '+JSON.stringify(r.log))
 F.farSleep49=true;const off=calculate31(sequence,target())
 check(off.rows[1].hit===r.rows[2].hit,'far')
 F.farSleep49=false
 check(calculate31([{...sleep,contacts45:1},z],target()).rows[1].hit===off.rows[1].hit,'threshold')
 b.sleep=true;check(calculate31(sequence,target()).rows[1].hit===r.rows[1].hit,'no double')
 b.sleep=false;F.mode='weapon';setWeapon('W64520000');F.move='Backstab (Ground Stab, PvE) · Hit 1 only';fight()
 check(draft31.move===F.move&&motion33(draft31)[6][1][0][0]===6400530&&calculate31([draft31],target()).hp>0,'partial critical')
 check(Object.values(B.goods44).flatMap(g=>Object.values(g.graph)).filter(q=>q.shared49).length===127,'shared list')
 return ['1.0 charge, distance, critical, talisman, wake, Radahn PASS',slow.hp,fast.hp]
 }"""))


 print(ev("""()=>{
 const check=(v,k)=>{if(!v)throw Error(k)}
 b=init();b.stats.fill(60);b.tal[0]='A8160';b.sleep=false;b.time=0
 Object.assign(F,{cycle:1,mode:'goods',target:targets.findIndex(x=>+x.id===38001940),goods44:'G2000740',contacts45:15,wake49:true,steps31:[],autoDecay34:true})
 delete F.farSleep49;delete F.more46;delete F.bullet45;go('fight')
 const e=target(),sleep={...draft31,gap:1},item=(k,n=1)=>({...sleep,goods44:k,bullet45:B.goods44[k].bullet,contacts45:n}),hit=item('G2001710')
 check(calculate31([sleep],e).trace50.length===1,'opt in only')
 F.farSleep49=false
 const a=calculate31([sleep,hit,{...hit,gap:5},hit],e)
 check(a.trace50.some(x=>x[0]===1.6)&&a.trace50.some(x=>x[0]===2)&&a.trace50.some(x=>x[0]===7),'delayed proc and expiry')
 check(a.rows[1].hit<a.rows[2].hit&&a.stat[4].v===0&&!a.stat[4].sleep48,'smile timing reset')
 const noHit=calculate31([{...sleep,gap:12},item('G640',1)],e)
 check(!noHit.trace50.some(x=>x[0]>=5)&&noHit.stat[4].n===1,'no hit no wake')
 F.target=targets.findIndex(x=>x.n==='Red Bear [Boss]');fight()
 const bear=calculate31([sleep],target())
 check(bear.built43[4]===435&&bear.stat[4].v===421&&!bear.stat[4].n,'426 net')
 const mist=calculate31([item('G3580',15)],{...e,res:e.res.map(()=>9999)})
 check(mist.built43[0]===390&&mist.stat[0].v===376,'poison window')
 const edge=calculate31([{...hit,distance49:102.5}],e)
 check(edge.hp===0&&edge.st===0&&edge.sp===24&&spear49({distance49:102.5}).expired&&!spear49({distance49:102.49}).expired,'boundary')
 check(goodsName46(hit).includes('30')&&calculate31([item('G3060',106)],e).hp===calculate31([item('G3060')],e).hp,'legacy')
 b.tal[0]='A2130';check(calculate31([hit],e).hp===a.rows[1].hit,'axe excluded')
 F.mode='weapon';setWeapon('W9000000');b.coat='G2001450';F.move='R1 1';fight()
 check(calculate31([draft31],e).stat[4].sleep48===2,'grease')
 b.coat='';setWeapon('W21500000');F.move='R1 1';fight()
 check(calculate31([draft31],e).stat[4].sleep48===2,'weapon eternal')
 setWeapon('W64520000');F.move='Backstab (Ground Stab, PvE) · Hit 1 only';fight()
 const part=motion33(draft31)
 check(part.crit41===100&&part[6][1].length===1&&part[6][1][0][1].join()==='400,400,400,400,400'&&calculate31([draft31],e).st===0,'critical')
 F.steps31=[structuredClone(draft31)];saveFight()
 const fresh=snapshot32()
 check(fresh.appVersion==='1.01','release version')
 const cf=JSON.parse(fresh.state['desk.combat2']);delete cf.whole44;fresh.state['desk.combat2']=JSON.stringify(cf)
 check(validate32(fresh)['desk.combat2'].whole44!==false,'1.0 is newer than 3.16')
 for(let n=5;n<=19;n++){
  const doc=snapshot32();doc.appVersion='3.'+n+'.0'
  const c=JSON.parse(doc.state['desk.combat2']);delete c.whole44;doc.state['desk.combat2']=JSON.stringify(c)
  const restored=validate32(doc)['desk.combat2']
  check((restored.whole44!==false)===(n>=17)&&motion33(restored.steps31[0])[6][1][0][0]===6400530,'migration '+n)
  validate32(JSON.parse(JSON.stringify(doc)))
 }
 return '1.0 migration 3.5–3.19, cloud timing, sleep sources, partial critical, 102.5 m PASS'
 }"""))

 ev("b=init();F.mode='weapon';F.steps31=[];go('fight')")
 p.locator('.audit51 summary').click()
 assert p.locator('.audit51 button:visible').count()==4
 p.locator('.audit51 summary').click()
 p.locator('.add31 input[onchange*=nextGap32]').fill('2.5')
 p.locator('.add31 input[onchange*=nextGap32]').press('Tab')
 p.locator('[onclick="add31()"]').first.click()
 assert ev("F.steps31[0].gap===2.5 && !!document.querySelector('.combat51')")
 ev("go('map')")
 assert p.locator('.maps51 .tile').count()==8
 print('1.0 menus, sequence interval and maps PASS')

 print(ev("""()=>{
 const check=(v,k)=>{if(!v)throw Error(k)},near=(a,b)=>Math.abs(a-b)<1e-8
 const old=structuredClone(b),prev=structuredClone(F)
 try{
  b=init();syncGear();b.stats.fill(45);F.steps31=[];F.mode='spell';F.castHand101='auto'
  const test=(spell,cast,part=0)=>castSpell(b,target(),part,1,{spell,cast,up:0})
  for(const hood of ['P120000','P121000']){
   b.armor=[hood,'P120100','P120200','']
   check(near(test('G2004910','W33000000').factor,1.06**3),'thorn hood '+hood)
   check(near(test('G2004910','W33260000').factor,1.2*1.06**3),'thorn staff')
   check(test('G4000','W33000000').factor===1,'unrelated magic')
  }
  b.armor=['','P121100','','']
  check(test('G4900','W33000000').factor===1,'altered robe')
  b.armor=['','','','']
  check(test('G4600','W33280000').factor===1,'Ambush Shard lacks tag 12')
  check(test('G4610','W33280000').factor===1.3,'Night Shard')
  assign39('R',bare39('W33280000'));assign39('L',bare39('W33240000'))
  check(near(test('G4620','W33240000').factor,1.3),'left cast, actual right passive')
  assign39('L',bare39('W33280000'))
  check(near(test('G4620','W33280000').factor,1.69),'two staffs')
  b.two=true
  check(near(test('G4620','W33280000').factor,1.3),'no phantom offhand')
  assign39('L',bare39(''))
  for(const k of ['W34040000','W34090000']){
   assign39('R',bare39(k));b.two=false
   const first=test('G6800',k).res.spell[0]
   b.two=true;check(test('G6800',k).res.spell[0]>first,'two-hand STR '+k)
  }
  b.two=false;assign39('R',bare39('W33240000'));b.tal[0]='A3080'
  const cost=(spell,cast)=>fpModel45(20,'spell',0,b,null,{spell,cast}).raw
  check(cost('G4000','W33240000')===22.5,'Lusat staff × blade')
  check(cost('G4000','W33230000')===18,'Azur staff × blade')
  b.armor[0]='P581000'
  check(cost('G4000','W33230000')===20.7,'Azur crown')
  check(cost('G6800','W34040000')===15,'blade applies to incantations')
  b.armor[0]='P1901000';check(cost('G6800','W34040000')===12.75,'incantation scarab')
  b.armor[0]='';assign39('L',bare39('W34040000'))
  check(cost('G6800','W34040000')===15,'staff does not tax incantations')
  F.spell='G4000';F.cast='W33240000';F.count=1;F.part=0;F.up=0;go('fight')
  const saved=structuredClone(draft31),expected=Math.ceil(book.G4000.spell[3]*1.125)
  check(fp33(saved)===expected&&!!document.querySelector('.cast101'),'FP preview')
  F.cast='W33230000';check(fp33(saved)===expected,'step local FP')
  F.steps31=[saved];saveFight()
  for(const bad of [{cast:'W34000000'},{level:99},{castHand101:'bad'}]){
   const doc=snapshot32(),c=JSON.parse(doc.state['desk.combat2'])
   Object.assign(c.steps31[0],bad);doc.state['desk.combat2']=JSON.stringify(c)
   let denied=false;try{validate32(doc)}catch{denied=true}
   check(denied,'invalid spell backup')
  }
  validate32(snapshot32())
  return 'Spell tags, dual catalysts, STR, FP, snapshot validation PASS'
 }finally{b=old;F=prev;saveFight()}
 }"""))
 print(ev("""async()=>{
 const check=(a,k)=>{if(!a)throw Error(k)},near=(a,b)=>Math.abs(a-b)<1e-6
 b=init();syncGear();go('build');store()
 const snap=snapshot32()
 snap.appVersion='1.0.0'
 validate32(snap)
 for(const diff of [{appVersion:'1.1.0'},{sha256:'00'},{schemaVersion:999}]){
  let denied=false;try{validate32({...snap,...diff})}catch{denied=true}
  check(denied,'backup mismatch')
 }
 check(B.enemies.every(e=>e.res.length===7&&e.res.every((r,j)=>r!==''&&((r==='Immune')===!!e.immune101[j]))),'immunity flags')
 check(B.enemies.reduce((n,e)=>n+e.res.filter(r=>r==='Immune').length,0)===11117,'immunity count')
 check(B.bless.length===21&&[6,13,15,17,19].map(i=>B.bless[i]).join()==='1.425,1.875,1.925,1.975,2.025','DLC precision')
 check(compute({...b,rune30:'G190'}).hp===Math.floor(compute(b).hp*1.1),'Rune Arc')
 check(checklistRows101()[3].rows.length===51&&Object.values(B.remembrance101).flat().some(([id,items])=>id===101932&&items.join()==='W3500000,J400000'),'remembrance rewards')
 check(!B.combatModes101.pvp.enabled&&B.combatModes101.pvp.pvpScale===null,'PvE')
 check(Object.keys(B.buffCatalog).length===24,'aura/body catalog')
 for(const [id,u] of Object.entries(B.buffCatalog)){
  const x={...b,[u.group]:id}
  check(compute(x).active101.includes(id)&&!compute({...x,time:u.duration}).active101.includes(id),'duration '+id)
 }
 const x=compute({...b,aura:'G2003170',body:'G7330'})
 check(near(x.post101[0],1.127*1.25)&&x.active101.length===2,'aura and body')
 const z=defensePanel101({...b,tal:['A3070','','',''],spares:['','','W33230000','','']},compute(b))
 check(z.dex===70&&z.flat.length===5&&z.res.length===4&&[...z.flat,...z.res].every(Number.isFinite),'defense and cast cap')
 check(origins101().length===10&&origins101()[0].level===1&&origins101()[0].i===9,'Wretch')
 b.stats.fill(60);b.tal[0]='A2050';b.full=true;b.aura='G6600';b.body='G7330'
 assign39('L',bare39('W33230000'));update()
 check(document.querySelectorAll('.main101>div').length===8&&document.querySelectorAll('.gain101').length===8,'gains')
 const p={...armorPref101,goal:101}
 check(!solveArmor101(panel40(b),p),'armor alone cannot reach 101')
 b.tal[1]='A1210'
 const a=solveArmor101(panel40(b),p)
 check(a&&a.r.poise>=101&&a.r.ratio<.7,'101 poise')
 const y=solveArmor101({...panel40(b),armor:a.armor},{...p,goal:51,lock:[true,false,false,true]})
 check(y.r.poise>=51&&y.armor[0]===a.armor[0]&&y.armor[3]===a.armor[3],'51 poise locks')
 const share=await pack101({...b,name:'dont export',owned:['test']}),v=await unpack101(share)
 check(v.left39.weapon===b.left39.weapon&&v.full&&v.stats.join()===b.stats.join()&&!v.name&&!v.owned,'share whitelist')
 for(const code of ['ER1.D.abc',share.slice(0,-10),'ER1.J.'+btoa(JSON.stringify([B.meta.sha256,{...v,time:'100'}])).replaceAll('+','-').replaceAll('/','_').replaceAll('=','')]){
  let denied=false;try{await unpack101(code)}catch{denied=true}
  check(denied,'bad share')
 }
 b=init();syncGear();go('build')
 await share101();document.querySelector('#code101').value=share;await preview101()
 check(b.stats[0]===10,'preview only');document.querySelector('#preview101 button').click();check(b.stats[0]===60,'apply')
 for(const [kind,k] of [['武器','ar'],['武器','critical'],['防具','ratio'],['魔法','fp']]){
  const arr=all.filter(o=>o.t===kind);sort101=k;const scores=rankList101(arr)
  check(scores.size>10&&scores.get(arr[0].id)===(k==='fp'?Math.min:Math.max)(...scores.values()),'rank '+k)
 }
 sort101=''
 return '1.01 data, legacy SHA, buffs, defensive stats, progression, optimizer, share and sort PASS'
 }"""))
 with p.expect_download() as d:
  ev('card101()')
 assert d.value.path().read_bytes().startswith(bytes.fromhex('89504e470d0a1a0a'))
 for width in (1440,768):
  p.set_viewport_size({'width':width,'height':900})
  for route in ('book','build','fight','enemy','map'):
   ev('route=>go(route)',route)
   assert ev('document.documentElement.scrollWidth<=innerWidth'),(width,route)
 print('Build PNG and desktop/tablet widths PASS')
 print(ev("""()=>{
  const check=(ok,k)=>{if(!ok)throw Error(k)},cloak=DB.items.P310100
  for(const o of Object.values(DB.items))for(const [key,v] of Object.entries(o.effect||{})){
   if(key.endsWith('Rate'))check(Number.isFinite(v)&&v>0,'invalid rate '+o.id+' '+key)
  }
  check(!Object.hasOwn(cloak.effect,'equipWeightChangeRate')&&!effect(cloak).includes('-100%'),'Gravekeeper Cloak')
  const x={...init(),armor:['P5180000','P310100','',''],tal:['A1032','','','']}
  const orig=cloak.effect
  try{
   for(const value of [0,-1,NaN,Infinity]){
    cloak.effect={equipWeightChangeRate:value}
    check(Math.abs(compute(x).mul.equipWeightChangeRate-1.045*1.19)<1e-8,'invalid rate changed weight')
   }
  }finally{cloak.effect=orig}
  const panel=d=>{const c={...init(),...d};return defensePanel101(c,compute(c)).res}
  const base=panel({}),gain=d=>panel(d).map((v,i)=>v-base[i]).join()
  const tear={mix:['G11006',''],tal:['A3060','','','']}
  check(gain({...tear,time:179.99})==='90,90,90,90'&&gain({...tear,time:180})==='0,0,0,0','Speckled Hardtear timer')
  const left={spares:['W19010000','','W32240000','','W30140000']}
  check(gain(left)==='50,50,50,0'&&gain({...left,two:true})==='50,50,50,0','active shield and reserve exclusion')
  check(gain({...left,weapon:'W32240000'})==='50,50,50,0','duplicate resistance effect')
  check(gain({...tear,...left,weapon:'W19010000'})==='140,140,140,125','weapon, shield and tear')
  check(gain({body:'G3520',time:39.99})==='45,45,45,45'&&gain({body:'G3520',time:40,tal:['A3060','','','']})==='0,0,0,0','consumable duration')
  check(Object.keys(B.resistGear102).length===13,'resistance coverage')
  for(const [id,u] of Object.entries(B.resistGear102))if(id.startsWith('W')){
   check(gain({weapon:id})===u.res.join()&&gain({spares:['','',id,'','']})===u.res.join(),'resistance in either hand: '+id)
  }
  return '1.01 resistance and load checks PASS'
 }"""))
 print(ev("""()=>{
 const check=(v,k)=>{if(!v)throw Error(k)},near=(a,b)=>Math.abs(a-b)<1e-8
 const e=target(),axe='W14100000',death=['P5200000','P5200100','P5200200','P5200300']
 const setup=(w='W11010000',off='',armor=['','','',''])=>({...init(),...bare39(w),stats:Array(8).fill(60),spares:['','',off,'',''],left39:bare39(off),armor})
 const fx=(c,hit)=>bonus41(c,e,{},[hit])
 const x=setup('W11010000',axe),storm=setup('W11010000','',['P5252000','','',''])
 check(near(fx(x,300000840).pre,1.1)&&near(fx(x,302400950).pre,1.1),'Highland Axe 106 and 116')
 check(near(fx({...x,two:true},300000840).pre,1.1)&&near(fx(setup(axe,axe),300000840).pre,1.1),'active slot and duplicate axe')
 check(near(fx(setup(axe),300000840).pre,1.1)&&near(fx({...x,spares:[axe,'','','','']},300000840).pre,1),'main vs reserve')
 check(near(fx(x,300405910).pre,1)&&near(fx(x,300405900).pre,1.1),'separate Starcaller hits')
 check(near(fx(storm,300000460).pre,1.04)&&fx(storm,300000460).ids.length===1,'storm helm')
 check(near(fx({...storm,armor:['P5290000','','','']},300000460).pre,1.05),'storm head')
 check(near(fx({...storm,tal:['A8180','','','']},300000460).post,1.1),'storm talisman separate multiplier')
 const knight=setup('W14510000','W34030000',death)
 for(const art of [4130,5130,5140])for(const z of B.skills[art][2]){
  check(B.tags41[z[1]].includes(133)&&!B.tags41[z[1]].includes(22),'Blinkbolt actual tag')
  check(near(fx(knight,z[1]).pre,1.02**4)&&fx(knight,z[1]).ids.length===4,'Death Knight per piece, no gravel bonus')
 }
 const spell=castSpell(knight,e,0,1,{spell:'G6900',cast:'W34030000',castHand101:'L',up:0})
 check(near(spell.factor,1.02**4*1.15)&&bonus41(knight,e,{spell42:true,spell:'G6900'},[210690000]).pre===1,'spell counted once')
 const z=B.skills[5130][2][2],plain=setup('W14510000')
 const damageOf=c=>skillAttack(c,compute({...c,action:-1,segment41:true}),z,e)
 const a=damageOf(knight),d=damageOf(plain)
 check(a.hit>d.hit&&a.stance===d.stance,'attack rate changes damage only')
 check(fx(setup('W42000000'),5104870).physicalOnly===1.2&&fx(setup('W42000000'),5104870).pre===1,'physical-only arrow')
 check(fx({...x,armor:['P130000','','','']},300405910).magicOnly===1.02,'Spellblade magic only')
 check(fx(setup('W8510000'),300300820).post===1.1,'Freyja post-defense')
 for(const [hit,tags] of Object.entries(B.tags41)){
  check(near(fx(x,hit).pre,tags.some(t=>t===106||t===116)?1.1:1),'axe category '+hit)
  check(near(fx(storm,hit).pre,tags.includes(124)?1.04:1),'storm category '+hit)
 }
 return '1.01 equipment per hit, damage channels, stacked armor and spell separation PASS'
 }"""))
 print(ev("""()=>{
  const check=(v,msg)=>{if(!v)throw Error(msg)}
  b=init();syncGear();F.mode='weapon';F.steps31=[];go('build')
  const prep=()=>Object.assign(b,{coat:'G4460',coatCast101:'W33090000',coatLevel101:7,correction:240})
  const cleared=g=>g.coatCast101===''&&g.coatLevel101===0&&g.correction===100
  prep();check(validCoatTool102(b),'Carian tool')
  selected='G6960';applyCoating();check(cleared(b)&&b.coat==='G6960','catalog spell switch')
  prep();setWeapon('W1000000');check(cleared(b)&&!b.coat,'catalog weapon switch')
  prep();rank();dlg.querySelector('button[onclick*="b.aff="]').click()
  check(cleared(b)&&!b.coat,'affinity compare')
  setWeapon('W11010000');prep()
  const ash=ashes(book[b.weapon])[0].id
  changeAsh41('R',ash);check(cleared(b)&&!b.coat&&b.ash===ash,'combat ash')
  b=init();syncGear();prep();go('build')
  assign39('L',{...copy39(b)})
  edit39('L','coat','G6960')
  check(cleared(b.left39)&&b.coatCast101==='W33090000','left-hand reset isolated')
  const valid=cleanBuild101(panel40(b));checkBuild101(valid)
  for(const diff of [{coat:''},{coat:'G6960'},{coatCast101:''},{coatLevel101:999}]){
   let failed=false
   try{checkBuild101({...valid,...diff})}catch{failed=true}
   check(failed,'stale coating in share code')
  }
  checkBuild101({...valid,coat:'G6960',coatCast101:'W34040000',coatLevel101:0})
  const old=snapshot32();old.appVersion='1.0.1'
  const stale={...valid,coat:'G6960'}
  old.state['desk.b']=JSON.stringify(stale);old.state['desk.plans']=JSON.stringify([{name:'old',b:stale}])
  const migrated=validate32(old)
  check(cleared(migrated['desk.b'])&&cleared(migrated['desk.plans'][0].b)&&migrated['desk.b'].coat==='G6960','old build retains coating and drops incompatible tool')
  const savedSteps=normalizeSaved102('chains31',[{steps:[stale,valid]}])[0].steps
  check(savedSteps.length===2&&cleared(savedSteps[0])&&savedSteps[1].coatLevel101===7,'step migration')
  b=init();syncGear();b.stats[3]=80;go('build')
  const pool=all.filter(o=>o.t==='武器'),r=compute(panel40(b)),names=new Map()
  sort101='ar';const scores=rankList101(pool,names)
  let improved=0
  for(const o of pool){
   const ws=variants(o),values=ws.map(w=>weaponStats(w,DB.reg.reinforceTypes[w.reinforceTypeId].length-1,r.stats,false).ar)
   check(scores.get(o.id)===Math.max(...values)&&!!names.get(o.id),'best affinity '+o.id)
   if(scores.get(o.id)>values[0])improved++
  }
  check(improved>0,'best beats base')
  sort101='baseAR';const plain=rankList101(pool)
  check(pool.every(o=>plain.get(o.id)===weaponStats(variants(o)[0],99,r.stats,false).ar),'base affinity')
  sort101='';b.armor[0]='P120000';owned101=new Set(['P120100','P120200','W11010000'])
  const pref={...armorPref101,bag:true,goal:0,lock:[true,false,false,false]}
  const allowed=armorPool102(b,pref)
  check(allowed.length===3&&armorPool102(b,{...pref,bag:false})===all,'bag and currently worn')
  const set=solveArmor101(panel40(b),pref,allowed)
  check(set.armor[0]==='P120000'&&!set.armor[3]&&set.armor.every(id=>!id||allowed.includes(book[id])),'limited armor set')
  b.tal[0]='A8220';update();check(!!document.querySelector('.bag102 input')&&(EN30?['Unsheathe','Square Off','Night-and-Flame Stance','Transient Moonlight','Muleta','Overhead Stance','Wing Stance','Moon-and-Fire Stance']:stanceArts102.map(id=>B.skills[id][0])).every(name=>document.querySelector('.triggers101 label[title]').title.includes(name)),'stance and bag')
  owned101.clear();update();check(!document.querySelector('.bag102')&&armorPool102(b,pref)===all,'bag cleared')
  {
   cat='武器';term='';sub101='';go('book')
   const sort=document.querySelector('.filter101 label:last-of-type select')
   sort.value='ar';sort.dispatchEvent(new Event('change'))
   check(document.querySelector('#results button').classList.contains('on'),'first sorted result visible')
  }
  return ['1.01 coating, backup, inventory, best affinity and stance PASS',pool.length,improved]
 }"""))
 for width in (1440,774):
  p.set_viewport_size(dict(width=width,height=900))
  for route in ('book','build','fight','enemy','map'):
   ev("""route=>{if(route==='fight'){F.mode='spell';F.target=targets.findIndex(e=>e.place.includes('[DLC]'))}go(route);refresh31()}""",route)
   assert ev("""()=>Array.from(document.querySelectorAll('select')).filter(s=>s.offsetWidth).every(s=>{
    const css=getComputedStyle(s)
    return s.offsetHeight===36&&css.appearance==='none'&&css.whiteSpace==='nowrap'&&css.backgroundImage.includes('svg')
   })"""),(width,route)
   assert ev('document.documentElement.scrollWidth<=innerWidth'),(width,route)
   if route=='build':
    assert ev("""()=>{const inputs=[...document.querySelectorAll('.stat input')]
     const rune=document.querySelector('.buffInputs101 label'),text=document.createRange()
     text.selectNodeContents(rune.firstChild)
     return inputs.length===8&&new Set(inputs.map(x=>x.getBoundingClientRect().left)).size===1&&text.getClientRects().length===1&&!!document.querySelector('#right39 select[data-plain]:not([hidden])')&&!!document.querySelector('#right39 .picker31')
    }""")
   if route=='fight':
    assert ev("""['F.up=+','F.cycle=+','F.bless=+'].every(k=>[...document.querySelectorAll('select[data-plain]')].some(s=>s.getAttribute('onchange').startsWith(k)&&!s.hidden))""")
 print('1.01 desktop and narrow Edge layout PASS')
 assert not errors,errors
 br.close()
server.shutdown()

