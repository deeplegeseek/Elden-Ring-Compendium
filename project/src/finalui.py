from pathlib import Path
p=Path('site/battle.js')
s=p.read_text('utf8').replace("start+'–'+end","start==null?'—':start+'–'+end").replace("n==='Jumping R2'?4","n.startsWith('Jumping R2')?4").replace("return n.replace('Charged'","return n.replace('Landing','落地判定').replace('Charged'").replace("['握持','动作','各段倍率 %','属性']","['握持','动作','各段倍率 %','属性','基础削韧','依据']").replace("a[0],a[1].join(' + '),physical[phys(a[2])]","friendly(a[0]),a[1].join(' + '),a[6][1].map(z=>physical[phys(z[3])]).join(' / '),a[6][1].map(z=>z[2]).join(' + '),a[6][2]").replace("details='<p>'+physical[phys(move[2])]","details='<p>'+[...new Set(move[6][1].map(z=>physical[phys(z[3])]))].join(' / ')").replace("+'　'+anim+'　按全部命中估算，帧号取自动画事件。'","+'　'+anim+'　按全部命中估算，帧号取自动画事件。'")
s=s.replace("+'%　·　精力 '+(move[5]??'—')","+'%　·　精力 '+(move[5]||'—')")
p.write_text(s,'utf8')
p=Path('site/ui.js');s=p.read_text('utf8').replace('战斗页可查逐段来源。优先显示本机参数的全命中合计，未匹配时沿用旧表，空白表示缺少记录。','按所列攻击段全命中合计。展开逐段表查看来源。标有候选的动作仍需核实，空白表示缺少记录。');p.write_text(s,'utf8')

