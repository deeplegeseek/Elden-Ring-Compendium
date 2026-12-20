function poise31(id,side,move,anim){
 const x=B.items[id],key=anim||move?.[6]?.[0],a=B.poise31[key]||[],check=x.poise31?.[side+' '+move?.[0]]
 const t=tr31
 if(!a.length&&typeof check?.[2]==='number')return '<div data-native class="armor31"><b>'+t('出手韧性 · 待核','Attack poise · pending')+'</b><p>'+t('社区同类参考值为 ','Class reference value ')+check[2]+t('，本机对应动画未找到 795 事件，暂不采用该数值。',' lacks a matching local 795 event. Value excluded.')+'</p></div>'
 if(!a.length)return '<div data-native class="armor31"><b>'+t('出手韧性','Attack poise')+'</b> · '+t('未核到附加强韧窗口','No verified poise window')+'<br><small>'+t('没有匹配到 795 事件，不能据此认定为零或全程能被打断。','No matching 795 event. This does not establish zero poise or guaranteed interruption.')+'</small></div>'
 const [code,add,ref,linked,prior]=check||['branch']
 const ok=code==='match'
 const lines={match:t('多源参数一致','Cross-checked parameters'),conflict:t('社区值不同','Source mismatch'),branch:t('触发条件待核','Activation unverified'),frames:t('动作映射或帧数待核','Frame mapping unverified'),legacy:t('旧版事件未对齐','Earlier event differs or is missing'),noRef:t('没有可比的社区数值','No matching reference value')}
 const name=lines[code]||t('待核','Unverified')
 const first=move?.[6]?.[1]?.[0]?.[5]
 return '<section data-native class="armor31"><div class="between"><b>'+t('出手韧性 · 自身抗打断','Attack poise · interruption resistance')+'</b><small class="'+(ok?'gold':'warn')+'">'+name+'</small></div>'+
 a.map(([f,g,j,typ,src,ratio,m,old])=>'<p>'+t('候选窗口','Event window')+' <b>'+f+'–'+g+'</b> '+t('帧','frames')+'　'+(ok?t('动作附加强韧','Extra attack poise')+' <b class="gold">+'+add+'</b>':t('附加量待核','Bonus unverified'))+'</p>').join('')+
 (first?'<small>'+t('首次攻击判定在第 ','First attack check: frame ')+first+t(' 帧。','.')+'</small> ':'')+
 '<small>'+t('从第 1 帧开始，按 30 帧/秒换算。仅在窗口内可能生效，不是无敌帧，也不是对敌削韧。','30 fps, starting at frame 1. Only applies in the listed window. Not invulnerability or stance damage.')+'</small>'+
 '<details><summary>'+t('查看证据和限制','Evidence and limits')+'</summary><p>'+esc(key)+' · TAE 795</p>'+
 a.map(([f,g,j,typ,src,ratio,m,old])=>'<p>ToughnessParam '+j+' · type '+typ+' / source '+src+' · '+t('动作系数','Move factor')+' '+(m??'—')+' · 1.14 '+(old?'✓':'—')+'</p>').join('')+
 (check?'<p>'+t('武器系数 × 1000','Weapon coefficient × 1000')+' = '+x.innate31+(add!=null?' · '+t('本机参数乘积','Local product')+' '+add:'')+'<br>'+t('社区同类动作参考','Class reference')+' '+(typeof ref==='number'?ref:'—')+' · '+t('同版本帧表','Same-version frame data')+' '+(linked?'✓':'—')+'</p>':'')+
 '<small>'+t('本机 1.17.3 动画与规则、同版帧表、旧版事件及社区同类动作表交叉比较。帧表也源于游戏文件，不能替代实战。角色剩余强韧、特殊硬直、抓取和适用分支均可能改变结果。不将 PvP 倍率套入 PvE，不推断一定扛得住。','Local 1.17.3 data, a game-derived frame table, earlier events and a community class table. No gameplay verification. Remaining poise, reactions, grabs and branch conditions matter. PvP factors are excluded.')+'</small><p><a target="_blank" rel="noopener" href="https://docs.google.com/spreadsheets/d/1pVyZi-Do3NAcfyMzwE2cTzHc5Yp99fSLuKt-X71JAss/edit">Innate Poise ↗</a> · <a target="_blank" rel="noopener" href="https://github.com/EldenRingDatabase/er-animation-data-diff/tree/d26d510738cde477eb27275d803f68b4f2c7b997">TAE 1.14 ↗</a> · <a target="_blank" rel="noopener" href="https://github.com/AtomechLLC/game-animation-library">Frame data ↗</a></p></details></section>'
}

function summaryPoise31(id,x){
 const t=tr31,rows=[]
 for(const side of ['1h','2h'])for(const a of B.moves[x.mv][side]||[]){
  const check=x.poise31?.[side+' '+a[0]]
  if(!check)continue
  const frames=(B.poise31[a[6][0]]||[]).map(z=>z[0]+'–'+z[1]).join(', ')
  rows.push([side==='1h'?t('单手','1H'):t('双手','2H'),esc(EN30?a[0]:friendly(a[0])),frames||'—',check[0]==='match'?'+'+check[1]:t('待核','Pending'),btn(t('核对','Inspect'),"setWeapon('"+id+"');b.two="+(side==='2h')+";F.move="+JSON.stringify(a[0])+";F.mode='weapon';go('fight')")])
 }
 return '<details data-native class="guide31"><summary>'+t('出手韧性与生效窗口','Attack poise and timing')+' · '+rows.length+'</summary><small>'+t('仅列有事件或有社区数值的动作。每秒 30 帧。加值表示自身抗打断的候选增量，未列出不代表为零。点核对查看依据，会切换当前武器。','Moves with events or reference values only. At 30 fps. Added poise is provisional. Missing does not mean zero. Inspect switches your weapon.')+'</small>'+(rows.length?table([t('握持','Grip'),t('动作','Move'),t('候选帧','Frames'),t('附加强韧','Extra poise'),''],rows):'')+'</details>'
}
