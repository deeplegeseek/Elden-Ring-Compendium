function profileBook(id=301){
 pop('<h2>战技机制 · 35 项</h2>'+sel('选择战技',Object.keys(B.profiles).map(k=>opt(k,B.skills[k][0]+' · '+B.profiles[k].kind,id)).join(''),'profileBook(+this.value)')+profileUI(id,null,false))
}
function profileUI(id,e,active){
 const p=B.profiles[id]
 let html='<h3>'+esc(B.skills[id][0])+' · '+esc(p.kind)+'</h3><p>'+esc(p.desc)+'</p><small>本机依据　'+esc(p.ref)+'</small>'
 const metrics=[]
 if(p.dur>0)metrics.push(['持续时间',p.dur+' 秒'])
 if(p.atk!==1)metrics.push(['攻击倍率','× '+p.atk])
 if(p.cut!==1)metrics.push([+id===1013?'目标承伤':'承伤倍率','× '+p.cut])
 if(metrics.length)html+=table(['效果','数值'],metrics)
 if(p.atk!==1||p.cut!==1)html+='<small>单项效果预览，未自动叠加到配装。</small>'
 if(p.frames.length)html+='<p>每秒 30 帧，按动画起点计时。不同派生分开查看。</p>'+table(['动画','事件','开始','结束','动作别名'],p.frames.map(x=>x.map(y=>esc(String(y)))))
 if(!p.ammo)return html
 const ids=Object.keys(p.ammo)
 if(!active)return html+'<p>支持 '+ids.length+' 种弹药，装备对应武器与战技后可计算伤害。</p>'
 const key=ids.includes(F.ammo)?F.ammo:ids[0]
 html+=sel('弹药',ids.map(k=>opt(k,book[k].n,key)).join(''),'F.ammo=this.value;fight()')
 selectScenario(['ammo',b.weapon,id,key].join('/'))
 const [flat,segs]=p.ammo[key],c={...b,two:false,action:-1},r=compute(c)
 r.dmg=r.dmg.map((x,i)=>x+flat[i]*r.atk[i])
 const boost=b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 let total=0,st=0,unknown=false
 const body=segs.map((z,i)=>{
  const x=skillAttack(c,r,z,e,boost),n=scenario[i]??0,j=z[0]%1000
  const name=[886,895,505,885,901].includes(j)?'FP 不足':+id===5360?(j===880?'主箭':'分散'):'射击'
  if(n&&x.hit==null)unknown=true
  total+=n*(x.hit||0);st+=n*x.stance
  return [name+' · '+j,z[1],z[2].join('/'),x.hit??'待核',x.stance,hitInput(i)]
 })
 return html+'<p class="gold">选中段直伤 '+(unknown?'含未定项，已知 ':'')+total+'　削韧 '+round(st)+'</p><small>按命中次数输入，互斥分支请分开计算。弹药基础攻击按物理、魔力、火、雷、圣排列为 '+flat.join('/')+'。未计异常触发、距离衰减和爆炸重叠。</small>'+table(['分支','攻击 ID','倍率 %','单次直伤','削韧','次数'],body)
}
