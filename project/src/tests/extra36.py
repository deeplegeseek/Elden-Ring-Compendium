from pathlib import Path
src=Path(__file__).with_name('run.py').read_text('utf-8-sig')
extra="""
  for(const [id,boundary] of [[21100072,5841],[52200089,29987],[51300099,19490]]){
   const q=pick(id)
   check(phase32(q,boundary+1).part32===1&&phase32(q,boundary).part32===2,'boundary '+id)
  }
  let multiCount=0
  for(const g of B.moves)for(const h of ['1h','2h'])for(const m of g[h]){
   const gains=m.at(-2),sum=gains.reduce((x,y)=>x+y,0)
   if(sum>Math.max(...gains)){multiCount++;check(points35(m)===sum,'points '+m[0])}
  }
  check(multiCount===945,'moves '+multiCount)
  const tal=b.tal,mix=b.mix;b.tal=[];b.mix=['G11013']
  const simulate38=(m,points,timers,t,time,compare,initial,gap)=>segments36(m,points,timers,t,time,compare,initial,gap,F.frames37,true,[...b.tal,...b.mix])
  const test=simulate38(motion33(s),60,[1,1,1],.2,.2,true,0)
  check(test.count===2&&test.factors.every(v=>Math.abs(v-1.773648)<1e-8),'tear')
  check(simulate38(motion33(s),60,[1,1,1],.2,180,true,0).factors.every(v=>v===1),'expired')
  const moves=B.moves.flatMap(g=>[...g['1h'],...g['2h']])
  const affected=moves.filter(m=>m[6][1].some(z=>B.point36[z[0]]!==100))
  const refs=affected.flatMap(m=>m[6][1])
  check(affected.length===439&&refs.length===983&&refs.filter(z=>B.point36[z[0]]!==100).length===555,'byPoint counts')
  for(const [id,v] of [[6400380,40],[6400382,65]]){
   const m=affected.find(m=>m[6][1].some(z=>z[0]===id)),i=m[6][1].findIndex(z=>z[0]===id)
   check(statusRates37(m,false)[i]===50&&statusRates37(m,true)[i]===v,'byPoint '+id)
  }
  const dup=moves.filter(m=>new Set(m[6][1].map(z=>z[0])).size<m[6][1].length)
  check(dup.length===66&&dup.every(m=>gains36(m).length===m[6][1].length),'distinct windows')
  check(!F.multi36&&!F.frames37&&!F.point37,'defaults')
  const mock=[0,0,0,0,0,0,[0,[[1,0,0,0,0,0,1]]],[18],[]]
  for(const [id,r] of [['A2080',[3,5,10]],['A2081',[6,8,13]],['A1250',[4,6,11]]]){
   b.tal=[id];b.mix=[]
   const timers=[1,1,0],v=simulate38(mock,42,timers,0,0,true,0)
   check(timers[2]===1.5&&v.count===1&&Math.abs(v.factors[0]-(1+r[0]/100)*(1+r[1]/100)*(1+r[2]/100)**2)<1e-8,'42 to 60 '+id)
   const later=simulate38(mock,60,timers,1.5,1.5,true,0)
   check(later.factors[0]===1+r[2]/100&&timers[2]===1.5,'expired tiers')
  }
  const real=B.moves[78]['1h'].find(m=>m[0]==='Charged R2 1')
  const disputed=segments36(real,42,[1,1,0],0,0,true,0,1,false,false,['A2080'])
  check(Math.abs(disputed.factors[0]-1.18965)<1e-8,'skip tier 3')
  for(const cross of [true,false]){
   const timers=[0,0,0]
   check(track35(timers,0,60,0,cross)&&timers[2]===(cross?1.5:0),'0 to 60')
   track35(timers,10,30,1,cross);check(timers[0]===0&&timers[1]===2.5,'10 to 30')
   const old=timers[2];check(track35(timers,45,60,1,cross)&&timers[2]===old,'45 to 60')
  }
  F.frames37=true;b.tal=['A2080']
  const sorted=gains36(motion33(s))
  check(sorted[0].start===11&&sorted[1].start===20,'frame order')
  const timed=simulate38(motion33(s),0,[.3,0,0],0,0,true,0,1)
  check(timed.offset===.3&&timed.factors.join()==='1,1.03','relative expiry')
  check(simulate38(motion33(s),0,[.3,0,0],0,0,true,0,.2).overlap,'overlap')
  const short=calculate31([{...s,reps:2,gap:.2}],e),long=calculate31([{...s,reps:2,gap:.6}],e)
  check(short.log[0][8].includes('重叠')&&long.log[0][8].includes('0.3')&&long.log[1][8].includes('24 (+12)'),'frame integration')
  F.frames37=false
  check(calculate31([{...s,reps:2,gap:.6}],e).log[1][8].includes('23 (+12)'),'no offset')
  for(const x of targets){
   const base={...F};delete base.targetKey36;delete base.targetKey35
   for(const state of [{targetKey36:x.key36},{targetKey36:x.legacy36},{targetKey35:x.key35},{target:+x.legacy36.split(':').at(-1)}]){
    const tmp={...base,...state};check(resolve35(tmp)&&targets[tmp.target]===x,'migration '+x.key36)
   }
  }
  check(!resolve35({...F,targetKey36:'bad'})&&!resolve35({...F,targetKey36:targets[0].key36,targetKey35:targets[1].key35}),'unknown/conflict')
  check(defaultTarget38()===targets.findIndex(x=>x.legacy36.endsWith(':2179')),'default target')
  check(pick(21200056).delay===6.15&&!pick(43114006).auto34&&!pick(33501920).auto34,'stance classes')
  pick(21200056)
  const parts=B.skills[114][2].map(z=>[z,1])
  check(sp33({parts,cost37:300000560})===24&&sp33({parts,cost37:300000565})===40&&sp33({parts})===null,'behavior cost')
  const original=targets[F.target],legacyKey=original.legacy36
  const migrated={...F,targetKey36:legacyKey,targetKey35:original.key35}
  targets.unshift({...original,key36:'test',legacy36:'test'})
  try{check(resolve35(migrated)&&targets[migrated.target]===original&&migrated.targetKey36===original.key36,'insert and migrate')}finally{targets.shift()}
  for(const ver of ['3.3.0','3.4.0']){
   const doc=snapshot32(),state={...F,targetKey36:legacyKey,targetKey35:original.key35}
   if(ver==='3.3.0'){delete state.targetKey36;state.targetKey35=original.key35}
   doc.schemaVersion=33;doc.appVersion=ver;doc.state['desk.combat2']=JSON.stringify(state)
   validate32(doc);check(JSON.parse(doc.state['desk.combat2']).targetKey36===original.key36,'schema 33 '+ver)
  }
  b.tal=tal;b.mix=mix
  const saved=structuredClone(b),oldFight=structuredClone(F)
  setWeapon('W64500000');b.two=true;b.aff=11;F.mode='weapon';F.move='Guard Counter';fight()
  const victim={...e,res:e.res.map(()=>99999)},power=compute(b).data[7]
  const normal=calculate31([{...draft31,reps:1}],victim)
  F.point37=true
  const alt=calculate31([{...draft31,reps:1}],victim)
  check(power>0&&Math.abs(normal.stat[2].v-power*2)<1e-6&&Math.abs(alt.stat[2].v-power*2.1)<1e-6,'substitution '+[power,normal.stat[2].v,alt.stat[2].v])
  Object.assign(b,saved);F=oldFight;delete F.point37;fight()
"""
assert src.count('  let timers=')==1
exec(src.replace('  let timers=',extra+'  let timers='))
