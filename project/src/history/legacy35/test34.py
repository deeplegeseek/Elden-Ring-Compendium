exec(open('../../work/dom30.py',encoding='utf-8-sig').read().split(' p.click')[0]+"""
 ev=p.evaluate;errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 print(ev('''()=>{
  const check=(x,n)=>{if(!x)throw Error(n)}
  const select=id=>{F.target=targets.findIndex(e=>+e.id===id);return target()}
  setWeapon('W9000000');b.stats.fill(30);b.tal[0]='A2080';F.mode='weapon';F.move='R1 1';go('fight')
  const s={...draft31,reps:10,gap:.3}
  const e=select(21200056),result=calculate31([s],e)
  check(result.log[3][3]===1&&result.log[6][3]===3,'tier')
  const u=calculate31([{...s,reps:2,gap:1}],e),z=calculate31([{...s,reps:2,gap:9}],e)
  check(u.stat[2].v-z.stat[2].v===40,'decay')
  check(z.log[1][6]===z.log[0][6],'regen')
  for(const group of B.rules34.shared){
    const t=select(group[0]);check(phase32(t,t.hp).part32===1&&phase32(t,1).part32===2,'phase')
    for(const i of group){select(i);fight()}
  }
  for(const group of B.rules34.bars){
    const t=select(group[0]),r=calculate31([{...s,reps:2}],{...t,hp:group[0]===20300024?0:1})
    check(+r.active.id===group[1],'new bar '+group)
    for(const i of group){select(i);fight()}
  }
  let count=0
  for(const t of targets){F.target=t.i;const x=target();if(x.auto34)count++;check(Number.isFinite(x.hp),'hp')}
  return [count,result.log.map(v=>v[3]),u.stat[2].v,z.stat[2].v]
 }'''))
 p.click('#lang30');p.wait_for_selector('#lang30')
 ev("audit28();rows28('全部')")
 assert ev("document.querySelectorAll('#reviewRows28>details').length===36")
 print(errors);assert not errors
 br.close()
""")

