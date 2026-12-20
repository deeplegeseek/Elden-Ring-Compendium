const assert=require('node:assert/strict')
const {mitigate,damage}=require('./damage.js')
for(const [a,d,v] of [[0,0,0],[10,80,1],[100,100,40],[250,100,175],[800,100,720],[50,0,45]])
 assert.ok(Math.abs(mitigate(a,d)-v)<1e-8)
const target={d:Array(8).fill(100),cut:[0,0,0,0,50,100,0,-25],bless:1}
assert.deepEqual(damage(target,Array(5).fill(100),0),[40,20,0,40,50])
console.log("damage checks passed")
