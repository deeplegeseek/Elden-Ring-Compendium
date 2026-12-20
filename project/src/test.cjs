const fs=require("fs"),assert=require('assert/strict'),DB=JSON.parse(fs.readFileSync('site/data.json','utf8'))
eval(fs.readFileSync("site/logic.js","utf8")+`
let n=0
for(const w of DB.reg.weapons){
 const levels=DB.reg.reinforceTypes[w.reinforceTypeId]
 for(let up=0;up<levels.length;up++){
  const r=weaponStats(w,up,DB.stats[9],false),r2=weaponStats(w,up,Array(8).fill(99),true)
  assert([...r.data,...r2.data,...r.coeff,...r.spell,...r2.spell].every(Number.isFinite),w.name)
  n++
 }
}
const b=init()
assert.equal(compute(b).hp,414)
assert.equal(compute(b).capacity,48.2)
assert.equal(compute(b).level,1)
assert.equal(compute(b).ar,69)
b.tal[0]='A1051'
assert.equal(compute(b).lack.length,0)
b.mix[0]='G11026';b.action=2
assert.equal(compute(b).stance,39)
b.time=30
assert.equal(compute(b).stance,30)
b.aura='G6600'
assert.equal(compute(b).power,Math.floor(compute(b).data[0]*1.15))
b.time=80
assert.equal(compute(b).power,compute(b).ar)
for(const o of Object.values(DB.items)){
 let x=init()
 if(o.w)x.weapon=o.id
 if(o.slot!=null)x.armor[o.slot]=o.id
 if(o.t==='护符')x.tal[0]=o.id
 if(o.t==='灵药')x.mix[0]=o.id
 const r=compute(x)
 assert([r.weight,r.hp,r.ar,r.fp,r.sp,r.power,r.capacity,...r.def].every(Number.isFinite),o.id)
}
console.log(n,'levels passed;',DB.reg.weapons.length,'variants;',Object.keys(DB.items).length,'rows')
`)
