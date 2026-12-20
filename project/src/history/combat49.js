// Flight-time approximation in a straight line, beyond the attenuation threshold.
function spear49(s){
 const p=B.spear49,d=s.distance49??0,over=Math.max(0,d-p.dist),a=-p.accel
 const span=(p.speed-p.minimum)/a,brake=(p.speed+p.minimum)*span/2
 const sec=over<=brake?(p.speed-Math.sqrt(Math.max(0,p.speed*p.speed-2*a*over)))/a:span+(over-brake)/p.minimum
 const travel=Math.min(p.dist,d)/p.speed+sec
 const damp=travel>=p.life?0:Math.max(0,1-sec*p.damp/100)
 const rate=s.quick49?p.quick:1
 return {sec,travel,damp,rate,attack:damp*rate,sp:p.sp[+!!s.quick49]}
}
function spearUI49(){
 const t=tx30,p=spear49(F)
 return '<div class="scope42" data-native>'+sel(t('鱼叉出手','Harpoon throw'),opt(0,t('蓄满','Full charge'),+!!F.quick49)+opt(1,t('提前投出','Early release'),+!!F.quick49),'F.quick49=!!+this.value;fight()')+
 '<label>'+t('估算飞行距离（米）','Estimated travel (m)')+'<input type="number" min="0" max="150" step="0.5" value="'+(F.distance49??0)+'" onchange="F.distance49=Math.max(0,Math.min(150,+this.value));fight()"></label>'+
 '<p>'+t('攻击力与削韧 ×','Attack and stance ×')+p.rate+' · '+t('基础精力 ','Base stamina ')+p.sp+' · '+t('距离攻击力倍率 ×','Distance attack ×')+round(p.damp)+'</p>'+
 '<small>'+t('旧组合按蓄满、30 米内处理。30 米后物理攻击每秒衰减 30%。按初速 45 米/秒、超程减速 20 米/秒²、最低 15 米/秒、寿命 4 秒估算。未计抛物线、地形与目标移动。','Legacy steps use full charge within 30 m. Physical attack decays 30%/s beyond 30 m. Straight-line estimate at 45 m/s, slowing by 20 m/s² to 15 m/s, lifetime 4 s. Ignores gravity, terrain and target motion.')+'</small>'+
 (p.travel>=B.spear49.life?'<p class="warn">'+t('预计超过弹道寿命，仅计消耗。','Beyond estimated lifetime. Costs only.')+'</p>':'')+'</div>'
}
function smileRate49(c){
 return c.tal.includes('A8160')&&(c.nearSleep49||c.sleep&&(+c.time||0)<B.smile49.seconds)?B.smile49.mult:1
}
function smileUI49(){
 if(!b.tal.includes('A8160'))return ''
 const t=tx30
 return '<div class="scope42" data-native><label><input type="checkbox" '+(F.farSleep49?'':'checked')+' onchange="F.farSleep49=!this.checked;fight()">'+t('托莉娜的微笑 · 假定在触发范围内','St. Trina’s Smile · assume within trigger range')+'</label><small>'+
 t('本机触发半径参数 7 米。睡眠或永眠达到阈值后，从下一动作起按对敌伤害 ×1.2 计算 30 秒。按起手计时，重复触发刷新，不叠加。远程可关闭，配装中手动预触发独立保留。','Trigger radius parameter 7 m. Sleep or eternal sleep procs give ×1.2 PvE damage on subsequent moves for 30 s from action start. Refreshes without stacking. Disable for distant targets. Manual preactivation stays available.')+'</small></div>'
}
function sharedUI49(base,g){
 const t=tx30,rows=branches47(base,g).filter(r=>r.q.shared49)
 if(!rows.length)return ''
 const intervals=[...new Set(rows.map(r=>r.q.dmgHitRecordLifeTime))].map(x=>x>0?x+' s':'∞')
 return '<small>'+t('本段启用共享命中记录的节点数 ','Nodes sharing hit records ')+rows.length+' · '+t('记录保留 ','Retention ')+intervals.join(' / ')+t('。同一目标可能只结算一次。手动输入的是去重后命中次数。',' per target. Concurrent hits may count once. Enter hits after deduplication.')+'</small>'
}
function contactSeconds49(el,bullet,life,span){
 const v=Math.min(life,Math.max(0,+el.value))
 hitValue47(bullet,Math.max(1,Math.min(200,Math.ceil(v/span-1e-7))))
}
function burstUI49(events){
 const t=tx30
 const bursts=events.filter(v=>v.k>=2)
 if(!bursts.length)return ''
 const a=bursts.reduce((x,y)=>x+y.pct,0),b=bursts.reduce((x,y)=>x+y.whole,0)
 if(a===b)return ''
 return '<p>'+t('本组合异常爆发合计 · 仅修正百分比 ','Combined bursts · HP portion only ')+a+t('，整笔修正 ',' · whole amount ')+b+t('，差值 ',' · gap ')+Math.abs(a-b)+'</p>'
}
