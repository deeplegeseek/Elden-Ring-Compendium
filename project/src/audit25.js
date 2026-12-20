function auditBook25(){
 pop('<h2>历版规则核对</h2><p>35 个规则快照 · 14 版社区表 · 7,586 条字段差异</p><small>以本机 11730034 为起点，按 Smithbox 的 34 份差分反推。五份旧文件抽查 8,633 个字段，均吻合。内部版本号用于标记规则变化。1.12 系列部分数据仅与后续规则相符。</small><label>检索名称、攻击 ID、字段或版本<input id="auditQuery25" oninput="auditRows25(0)" placeholder="例如 300000290 或 1.06"></label><div id="auditBody25"></div>')
 auditRows25(0)
}
function auditRows25(page){
 const q=document.getElementById('auditQuery25').value.trim().toLowerCase().split(/\s+/)
 const data=B.audit25.filter(r=>q.every(t=>[r[0],r[1],r[2],r[3],r[8],r[9],r[7]].join(' ').toLowerCase().includes(t)))
 const offset=page*30,nav='<p>共 '+data.length+' 条　'+(page?btn('上一页','auditRows25('+(page-1)+')'):'')+' '+(offset+30<data.length?btn('下一页','auditRows25('+(page+1)+')'):'')+'</p>'
 document.getElementById('auditBody25').innerHTML=nav+(data.length?table(['表版本 / 内部号','攻击 / 字段','社区 / 对照 / 本机','核验依据'],data.slice(offset,offset+30).map(([v,id,en,f,x,y,z,path,note,num])=>[esc(v)+'<br>'+num,esc(en)+'<br>'+id+'<br>'+esc(f),[x,y,z].join(' / '),esc(note)+'<br><small>'+esc(path)+'</small>'])):'没有符合条件的记录')
}
function tear25(mix,time){
 const l=mix.includes('G11016'),r=mix.includes('G11017')
 if(!l&&!r)return ''
 const delay=r?2.9:2.7,lifeEnd=r?3.2:3
 const phase=time<delay?'尚未触发':time<lifeEnd?'处于弹道寿命内':'理论寿命已结束'
 return '<p class="gold">爆裂结晶露滴 · '+(l&&r?'双份':'单份')+' · '+phase+'</p><small>从效果生效计时，'+delay+' 秒触发，弹道寿命 0.3 秒，理论终点 '+lifeEnd+' 秒。基础圣攻击 '+(l&&r?1750:800)+'，实际命中另计。</small>'
}
