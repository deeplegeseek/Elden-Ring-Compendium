
// One branch per throw. A repeated hit is not a new cast.
function good45(s){
 const g=B.goods44[s.goods44]
 // Legacy steps stored the initial swarm, not the later bleed projectile.
 const legacy=s.kind==='goods'&&s.bullet45==null?({G340:10034002,G470:10047002,G2000340:210034002})[s.goods44]:null
 return g?.alts.find(x=>x.bullet===(legacy??s.bullet45))||g
}
function valid45(s){
 const g=B.goods44[s.goods44]
 return Object.hasOwn(B.goods44,s.goods44)&&(!('contacts45'in s)||Number.isInteger(s.contacts45)&&s.contacts45>=1&&s.contacts45<=99)&&(!('bullet45'in s)||[g,...g.alts].some(x=>x.bullet===s.bullet45))
}
function goodsUI44(e){
 const t=tx30,key=F.goods44,base=B.goods44[key]
 if(!valid45(F)){delete F.bullet45;F.contacts45=1}
 const g=good45(F),n=F.contacts45||1,v=throw44(b,e,key,g)
 const graph=Object.entries(base.graph),shots=Math.max(...graph.map(([,x])=>x.numShoot)),q=base.graph[g.bullet]
 const label=x=>(x.oil?t('油膜 · ','Oil · '):'')+t('基础攻击力 ','Base ')+x.vec.reduce((a,v)=>a+v,0)+' · '+t('削韧 ','Stance ')+x.sa+x.source[0].map((a,i)=>a?' · '+t(elements[i+5],names33[i])+' '+a:'').join('')+' · #'+x.bullet
 let h='<div data-native>'+sel(t('消耗道具','Consumable'),Object.keys(B.goods44).map(k=>opt(k,item31(k),key)).join(''),'F.goods44=this.value;delete F.bullet45;F.contacts45=1;fight()')
 if(base.alts.length)h+=sel(t('本次采用的命中段','Hit to model'),[base,...base.alts].map(x=>opt(x.bullet,label(x),g.bullet)).join(''),'F.bullet45=+this.value;F.contacts45=1;fight()')
 const cloud=q.life>0&&q.dmgHitRecordLifeTime>0&&q.life>q.dmgHitRecordLifeTime
 h+='<small>'+t('收录 ','Includes ')+Object.keys(B.goods44).length+t(' 种投掷道具，不含骨灰。',' throwable items. No spirit summons.')+(shots>1?t(' 弹道链单批最大发射数 ',' Largest volley in chain ')+shots:'')+
 (cloud?t(' · 持续 ',' · Lifetime ')+q.life+' s / '+t('命中记录间隔 ','hit record interval ')+q.dmgHitRecordLifeTime+' s':'')+'</small>'
 h+='<label>'+t('一次使用中该段命中次数','Hits of this segment per use')+'<input type="number" min="1" max="99" value="'+n+'" onchange="F.contacts45=Math.max(1,Math.min(99,Math.floor(+this.value)));fight()"></label>'
 h+='<div class="metrics">'+metric(t('每次命中直伤','Damage per hit'),v.hp)+metric(t('本次直伤','Direct per use'),n*v.hp)+metric(t('本次削韧','Stance per use'),round(n*v.st))+metric('FP',fp33({kind:'goods',goods44:key}))+metric(t('友好壶','Companion Jar'),'×'+v.jar)+metric(t('锻造术护符','Smithing Talisman'),'×'+v.smith)+'</div>'
 if(g.oil)h+='<p>'+t('油膜 · 下次火伤倍率 ','Oil · next fire damage ×')+B.oil45[g.oil][0]+' · '+B.oil45[g.oil][1]+' s '+t('（另算，需命中）','(separate estimate on hit)')+'</p>'
 if(key==='G2000740')h+='<p>'+t('永眠仅按睡眠抗性估算累积，未推断敌人是否会被唤醒。','Eternal sleep uses sleep resistance. Wake-up behavior unknown.')+'</p>'
 return h+'<small>'+t('默认命中一次。发射数不等于实际命中数，分支不自动相加。一次使用只扣一次 FP。未计库存、精力、自身异常、异常感应补正和特殊种族加成。','One hit by default. Volley size does not guarantee hits. Select one branch. FP charged once. Inventory, stamina, self-buildup, Arcane status scaling and species bonuses excluded.')+'</small><details><summary>'+t('弹道参数 · 负数编号表示未指定','Projectile data · negative IDs are unset')+'</summary>'+
 table(['Bullet','Atk',t('发射','Shots'),t('寿命 s','Life s'),t('命中间隔','Hit interval'),t('命中生成','On hit'),t('周期生成','Periodic'),t('生成间隔','Interval'),t('角度 / 间距','Angle / spread')],graph.map(([id,x])=>[id,x.atkId_Bullet,x.numShoot,x.life,x.dmgHitRecordLifeTime,x.HitBulletID,x.intervalCreateBulletId,x.intervalCreateTimeMin+'–'+x.intervalCreateTimeMax,x.shootAngle+' / '+x.shootAngleInterval]))+'</details></div>'
}
function fpModel45(cost,kind,time,g=b){
 const free=g.mix.includes('G11025')&&time<B.fp43[1]
 const raw=free?0:['spell','goods'].includes(kind)?cost:cost*(g.tal.includes('A6020')?B.crest42:1)*(g.armor.includes('P1900000')?B.fp43[0]:1)
 return {raw:round(raw),rounded:Math.round(raw)}
}
function ledger45(hp,entries,events,end){
 const rows=entries.slice()
 for(const ev of events){
  if(ev.k>=2)rows.push([ev.at,0,ev.unit])
  else for(let j=1;j<=ev.count;j++)rows.push([ev.at+j*ev.period,0,ev.unit])
 }
 rows.sort((x,y)=>x[0]-y[0])
 let direct=hp,all=hp,baseKill=null,withKill=null
 for(const [time,x,y]of rows){
  if(time>end+1e-7)continue
  direct=Math.max(0,direct-x);all=Math.max(0,all-x-y)
  if(!direct&&baseKill==null)baseKill=round(time)
  if(!all&&withKill==null)withKill=round(time)
 }
 return {direct,all,baseKill,withKill}
}
function ledgerUI45(a){
 const t=tx30,x=a.ledger45
 if(!x)return '<p>'+t('跨血条或直伤不完整，暂不比较击杀时点。','Kill comparison unavailable across bars or with missing direct damage.')+'</p>'
 const show=(v,time)=>time==null?t('剩余 ','Remaining ')+v:t('约 ','~')+time+' s'
 return '<p>'+t('当前血条 · 仅直伤 ','Current bar · direct only ')+show(x.direct,x.baseKill)+t('　计入已知异常及油膜 ',' · With known procs and oil ')+show(x.all,x.withKill)+'</p>'
}
function staleWheel45(s){
 return s?.art33===1039&&s.parts?.some(([z])=>!B.skills[1039][2].some(row=>row[0]===z[0]&&row[1]===z[1]))
}

