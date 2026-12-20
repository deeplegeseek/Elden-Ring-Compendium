from pathlib import Path
def edit(name,pairs):
 f=Path(name);s=f.read_text('utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 f.write_text(s,'utf8')
edit('site/battle.js',[
("o.id.startsWith('G1101')&&o.id!=='G11013'?3.2:180","o.id==='G11016'?2.7:o.id==='G11017'?2.9:180"),
("G11016:'饮用约 3.2 秒后爆炸。',G11017:'饮用约 3.2 秒后爆炸。'","G11016:'效果生效后至触发爆炸行为的参数时长 2.7 秒（0.1 + 0.2 + 2.4）。',G11017:'效果生效后至触发爆炸行为的参数时长 2.9 秒（0.2 + 0.2 + 2.5）。'"),
("+status+'</small>'","""+status+'</small>'
  if(x.review){
   const [diff,note,versions]=x.review
   h+='<p>网站 → 本机 1.17.3　'+esc(diff)+'</p><small>'+esc(note)+'　'+versions.map(v=>'<a href="'+B.patches[v]+'" target="_blank" rel="noopener">公告 '+v+' ↗</a>').join('　')+'</small>'
  }"""),
("const hits=move[1].map(m=>damage(e,r.dmg.map((v,i)=>v*m*.01*r.extra[i]*guard*bonus),phys(move[2])))","""const segments=move[6]?.[1]
 const hits=move[1].map((m,j)=>damage(e,r.dmg.map((v,i)=>v*(segments?.[j][1][i]??m)*.01*r.extra[i]*guard*bonus),phys(segments?.[j][3]??move[2])))"""),
("const st=labels.includes(move[0])","const st=segments?round(segments.reduce((s,z)=>s+z[2],0)*(r.mul.saAttackPowerRate||1)):labels.includes(move[0])"),
("   details+=statusReport(e,calc.r);", """   if(move[6]){
    const [anim,parts,note]=move[6]
    details+='<h3>逐段核验 · 规则 1.17.3</h3><small>'+note+'　'+anim+'　按全部命中估算，帧号取自动画事件。</small>'
    details+=table(['段','帧','属性','倍率 %','直伤','削韧','攻击 ID'],parts.map(([id,mv,sa,t,j,start,end],i)=>[i+1,start+'–'+end,physical[phys(t)],new Set(mv).size===1?mv[0]:mv.join('/'),sumHits([calc.hits[i]]),round(sa*(calc.r.mul.saAttackPowerRate||1)),id]))
    if(parts.some(z=>new Set(z[1]).size>1))details+='<small>倍率顺序为物理、魔力、火、雷、圣。</small>'
   }else details+='<p class="warn">未唯一对应本机攻击段。此处使用社区倍率及可用的旧削韧记录，结果仅供参考。</p>'
   details+=statusReport(e,calc.r);""")])
edit('site/ui.js',[('来自交接包动作表，保留多段写法。空格表示缺少记录。','战斗页可查逐段来源。优先显示本机参数的全命中合计，未匹配时沿用旧表，空白表示缺少记录。'),('武器强化、补正与异常使用','本机规则 1.17.3 校核武器基础值与强化参数。曲线与异常数据参考'),('逐段倍率取自','动画事件参考 <a href="https://github.com/AtomechLLC/game-animation-library" target="_blank" rel="noopener">Game Animation Library</a>，倍率与削韧优先使用本机攻击参数。未匹配动作参考'),('一周目敌人数据、动作削韧来自此前攻略交接包，未逐项核对补丁。','一周目敌人数据及未匹配动作的削韧来自此前攻略交接包。')])
edit('app.py',[('图鉴与配装 · 2.0','图鉴与配装 · 2.1')])

