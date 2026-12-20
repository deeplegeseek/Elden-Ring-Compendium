 // Resolve delayed cloud contacts before the next action, and drain the final tail.
 const queue50=[],trace50=[]
 let startSmile50=-Infinity
 function expire50(now){
  if(eternalWake49!=null&&now>=eternalWake49&&Number.isFinite(eternalWake49)){
   trace50.push([eternalWake49,t('假设保护期结束，清空模拟睡眠量表。实际苏醒待核。','Modeled protection ended. Sleep gauge reset. Actual waking unknown.')])
   eternalWake49=null
   stat[4].v=0;delete stat[4].sleep48;delete stat[4].at
  }
 }
 function contact50(x){
  const {k,at,amount,eternal50,phase,id,max,step,rep,hit}=x,u=stat[k]
  expire50(at)
  if(k===4&&eternalWake49!=null||u.lock43>at)return
  const speed=decay50(k)
  u.v=Math.max(0,u.v-speed*Math.max(0,at-(u.tick??at)));u.tick=at
  if(!u.v)delete u.sleep48
  if(k===4)u.sleep48=(u.sleep48||0)|(eternal50?2:1)
  u.at=at
  const limit=limit33(phase,k,u.n)
  if(!limit){if(hit===1)trace50.push([at,t('免疫或阈值不明，仅计毛累积','Immune or unknown threshold. Gross only.')]);return}
  u.v+=amount
  if(u.v+1e-7<limit)return
  const name=k===4?sleep48(u):t('中毒','Poison')
  const msg=name+' #'+(u.n+1)+' ≥ '+round(limit)
  if(k===4){
   if(b.tal.includes('A8160')&&F.farSleep49===false){
    startSmile50=at;smileEnd49=round(at+B.smile49.seconds)
    trace50.push([at,t('托莉娜的微笑 ×1.2 至 ','St. Trina’s Smile ×1.2 until ')+smileEnd49+' s'])
   }
   if(F.wake49&&eternal50&&boss50(phase))eternalWake49=Infinity
  }else{
   const event=assignProc43(phase,k,id,max,at)
   if(event){Object.assign(event,{step,rep,hit});procs.push(event);u.lock43=event.end}
  }
  trace50.push([at,msg])
  const origin=log.findLast(r=>r[0]===step&&r[1]===x.start)
  if(origin)origin[8]+=' · '+at+' s '+esc(msg)
  else x.notes.push(at+' s '+msg)
  u.n++;u.v=0
 }
 function drain50(now){
  while(queue50.length&&queue50[0].at<=now+1e-7)contact50(queue50.shift())
  expire50(now)
 }
