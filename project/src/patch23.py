from pathlib import Path
p=Path('site/battle.js')
base=Path('history/ui22.js')
if not base.exists():base.write_bytes(p.read_bytes())
s=base.read_text('utf8')
s=s.replace(" const keys=Object.keys(B.dlcEvents)"," const keys=Object.keys(B.dlcEvents).sort((a,b)=>B.eventNames[a][1].localeCompare(B.eventNames[b][1],'zh-CN'))")
s=s.replace("const title=raw?'DLC 动画事件'","const title=raw?B.eventNames[F.anim][1]+' · '+B.eventNames[F.anim][2]")
s=s.replace("opt(k,k,F.anim)","opt(k,B.eventNames[k][1]+' · '+k,F.anim)").replace("未确认动画名称与当前装备的关联，仅供参数对照。","名称取自本机，按攻击编号和适用武器关联。同组推定仅供参考。")
s=s.replace(" const allRows=raw?", """ if(raw&&B.eventNames[F.anim][0]!==id)return html+'<p class="warn">当前战技与此动画不匹配，以下只列动画参数。切换到相应武器或战灰可模拟。</p>'+table(['帧','行为','攻击','倍率 %','基础值'],B.dlcEvents[F.anim].map(z=>[z[9],z[0],z[1],z[2].join('/'),z[3].join('/')]))
 if(!raw){
  const group=keys.filter(k=>B.eventNames[k][0]===id)
  if(group.length)html+=sel('查看对应动画','<option value="">全部派生</option>'+group.map(k=>opt(k,k+' · '+B.eventNames[k][2],'')).join(''),"if(this.value){F.anim=this.value;F.mode='events';fight()}")
 }
 const allRows=raw?""")
s=s.replace("boost=raw?1:b.tal","boost=b.tal")
a=s.index('  const type=[2,1,3,0][at');b=s.index('  const n=scenario[i]',a)
s=s[:a]+"""  const {hit,stance,power,rate0,correction,note}=skillAttack(b,r,rows[i],e,boost)
  const can=hit!=null
  const label=B.stageLabels[aid]?.[0]
  const explain=(label?esc(label)+'<br>':'')+(power.some(Boolean)?'× '+rate0+' · 补正 '+correction+'<br>'+power.map(round).join('/'):'—')+(note?'<br>'+note:'')
"""+s[b:]
s=s.replace("hit??'待核',stance,hitInput(i)","explain,hit??'待核',stance,hitInput(i)").replace("'基础值','直伤','削韧','次数'","'基础值','派生 / 补正后基础攻击','直伤','削韧','次数'")
s=s.replace('仅纯面板倍率段估算直伤，独立基础值的强化与补正待核。战技标签参考 Smithbox，数值取自本机。','独立攻击按本机强化倍率、属性曲线及战技覆盖表估算，补正后基础攻击尚未计入增益和敌方防御。共用攻击 ID 的行名仅供参考。')
s=s.replace(" if(alts.length)html+=", """ if(move[6][6]){
  const [mv,sa,ty]=move[6][6]
  html+='<h3>1.17.2 社区表对照</h3>'+table(['来源','倍率 %','削韧','物理'],[['社区表',esc(mv),esc(sa),esc(ty)],['本机动画',parts.map(s=>s[1][0]).join(' + '),parts.map(s=>s[2]).join(' + '),parts.map(s=>physical[phys(s[3])]).join(' + ')]])
 }
 if(alts.length)html+=""").replace('分支触发条件未证实，可单独比较。此组不加入默认伤害。','以下为其他判定的单独试算。仅在本机动画中出现的判定可作为当前动作证据，不叠加到默认值。')
s=s.replace("function segments(x){return table(", """function segments(x){return x.segments.map(z=>B.localDiff[z[0]]?'<small>#'+z[0]+' 削韧显示精度差　社区表 '+B.localDiff[z[0]][0][1]+'，本机 '+z[2]+'</small>':'').join('')+table(""")
s+='\n'+Path('skill23.js').read_text('utf-8-sig')
p.write_text(s,'utf8')
p=Path('app.py');p.write_text(p.read_text('utf8').replace('图鉴与配装 · 2.2','图鉴与配装 · 2.3'),'utf8')
