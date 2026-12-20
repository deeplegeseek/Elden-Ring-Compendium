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
 p.click('#lang30');p.wait_for_selector('#lang30');ev("audit28();rows28('全部')")
 assert ev("document.querySelectorAll('#reviewRows28>details').length===36")
 with p.expect_download(timeout=5000) as pending:ev('audit32();export32()')
 assert pending.value.suggested_filename=='Poise-3.6.csv' and pending.value.path().stat().st_size>100
 assert not errors,errors
 br.close()
server.shutdown()

