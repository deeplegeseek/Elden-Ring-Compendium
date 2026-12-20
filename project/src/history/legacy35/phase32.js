function phase32(e,remaining){
 if(!e.phase29?.[0].includes('共享')||remaining==null)return e
 const [i,j]=shared32(e.id),first=targets.find(t=>+t.id===i),scale=F.cycle>1&&first.ng?first.ng[0]*B.ng[F.cycle-2][0]:1
 const boundary=e.maximum-Math.floor(first.hp*scale)+(i===47200070?1:0)
 const part=remaining<=boundary?2:1
 const t=part===1?first:targets.find(t=>+t.id===j)
 const def=F.cycle>1&&t.ng?t.ng[1]*B.ng[F.cycle-2][1]:1
 return {...e,part32:part,cut:t.cut,d:t.d.map(v=>Math.round(v*def))}
}
function stack32(i,s){
 return '<select aria-label="'+tx30('连击档位','Stack tier')+'" onchange="changeStep31('+i+',&quot;stack32&quot;,this.value)">'+[-1,0,1,2,3].map(k=>opt(k,k<0?tx30('随配装','Build'):k,s.stack32??-1)).join('')+'</select>'
}
function timerPanel32(){
 const t=tx30,items=[...b.armor,...b.tal,...b.mix,b.aura,b.body,b.coat].filter(Boolean)
 const out=items.map(id=>{
 const o=book[id],x=B.items[id],seconds=['A8230','P680000'].includes(id)?20:o.effect?.effectEndurance||x?.duration
 if(!seconds||id==='A8230'&&!b.crit||id==='P680000'&&!b.blood)return ''
 const remain=round(seconds*(b.tal.includes('A3060')&&(o.spell||x?.enchant)?1.3:1)-b.time)
 return esc(item31(id))+' · '+(remain>0?remain+' s':t('已结束','Expired'))
 }).filter(Boolean)
 return out.length?'<p data-native>'+t('起手时限时效果剩余','Timed effects at start')+' · '+out.join(' / ')+'</p>':''
}
