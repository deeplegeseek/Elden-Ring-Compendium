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
  b.tal=tal;b.mix=mix
"""
exec(src.replace('  let timers=',extra+'  let timers='))
