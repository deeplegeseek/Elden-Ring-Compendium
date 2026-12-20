from pathlib import Path
p=Path('site/battle.js')
s=p.read_text('utf8').replace("  if(x.diff?.length)", """  if(x.animDiff?.length)h+='<p>与同类多数武器的动画编号不同　'+x.animDiff.map(v=>esc(friendly(v))).join('、')+'</p><small>按同动作有记录的武器比较，超过半数使用同一编号才设为参照。编号差异不代表该武器独占。</small>'
  if(x.diff?.length)""").replace('x.diff.map(esc)','x.diff.map(v=>esc(friendly(v)))').replace("['握持','动作','各段倍率 %','属性','基础削韧','依据']","['握持','动作','各段倍率 %','属性','基础削韧','动画','依据']").replace("z=>z[2]).join(' + '),a[6][2]","z=>z[2]).join(' + '),a[6][0]||'待核',a[6][2]").replace("return n.replace('Landing'","return n.replace('1h ','单手 ').replace('2h ','双手 ').replace('Landing'")
p.write_text(s,'utf8')

