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
  const test=segments36(motion33(s),60,[1,1,1],.2,.2,true,0)
  check(test.count===2&&test.factors.every(v=>Math.abs(v-1.773648)<1e-8),'tear')
  check(segments36(motion33(s),60,[1,1,1],.2,180,true,0).factors.every(v=>v===1),'expired')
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
   const timers=[1,1,0],v=segments36(mock,42,timers,0,0,true,0)
   check(timers[2]===1.5&&v.count===1&&Math.abs(v.factors[0]-(1+r[0]/100)*(1+r[1]/100)*(1+r[2]/100)**2)<1e-8,'42 to 60 '+id)
   const later=segments36(mock,60,timers,1.5,1.5,true,0)
   check(later.factors[0]===1+r[2]/100&&timers[2]===1.5,'expired tiers')
  }
  F.frames37=true;b.tal=['A2080']
  const sorted=gains36(motion33(s))
  check(sorted[0].start===11&&sorted[1].start===20,'frame order')
  const timed=segments36(motion33(s),0,[.3,0,0],0,0,true,0,1)
  check(timed.offset===.3&&timed.factors.join()==='1,1.03','relative expiry')
  check(segments36(motion33(s),0,[.3,0,0],0,0,true,0,.2).overlap,'overlap')
  F.frames37=false
  const parts=B.skills[114][2].map(z=>[z,1])
  check(sp33({parts,cost37:300000560})===24&&sp33({parts,cost37:300000565})===40&&sp33({parts})===null,'behavior cost')
  const original=targets[F.target],legacyKey=original.legacy36
  const migrated={...F,targetKey36:legacyKey}
  targets.unshift({...original,key36:'test',legacy36:'test'})
  try{check(resolve35(migrated)&&targets[migrated.target]===original&&migrated.targetKey36===original.key36,'insert and migrate')}finally{targets.shift()}
  for(const ver of ['3.3.0','3.4.0']){
   const doc=snapshot32(),state={...F,targetKey36:legacyKey}
   if(ver==='3.3.0'){delete state.targetKey36;state.targetKey35=original.key35}
   doc.schemaVersion=33;doc.appVersion=ver;doc.state['desk.combat2']=JSON.stringify(state)
   validate32(doc);check(JSON.parse(doc.state['desk.combat2']).targetKey36===original.key36,'schema 33 '+ver)
  }
  b.tal=tal;b.mix=mix
"""
assert src.count('  let timers=')==1
exec(src.replace('  let timers=',extra+'  let timers='))
