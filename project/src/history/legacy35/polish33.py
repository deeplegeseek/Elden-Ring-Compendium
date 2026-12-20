from pathlib import Path
p=Path('site/battle.js')
s=p.read_text('utf-8-sig')
s=s.replace('function audit29(){',"""const categories33={'防御':'Defense','失衡':'Stance','射击':'Shot','护符':'Talisman','图鉴':'Catalog','生命':'HP','周目':'NG scaling','段序':'Hit order','动作':'Move','阶段':'Phase','挥击':'Swing','已核':'Checked','待核':'Pending','全部':'All'}
function audit29(){""")
i=s.index(" pop('<h2>历史参数差异")
s=s[:i]+""" if(EN30)pop('<article data-native><h2>Earlier discrepancies · '+B.ledger29.length+'</h2><p>Local 1.17.3 vs. Fextralife · 76 motion totals and 14 hit orders. Expand for original evidence.</p>'+sel('Status',['待核','已核','全部'].map(k=>opt(k,categories33[k],'待核')).join(''),'filter29.state=this.value;rows29()')+sel('Category',['全部',...categories].map(k=>opt(k,categories33[k],'全部')).join(''),'filter29.kind=this.value;rows29()')+'<input type="search" placeholder="Original name or ID" oninput="filter29.q=this.value;rows29()"><div id="ledger29"></div></article>')
 else"""+s[i:]
s=s.replace("rows.length+' 条</p>'","rows.length+tx30(' 条',' records')+'</p>'").replace("esc(k+' · '+n+' · '+s)","esc(tx30(k,categories33[k])+' · '+n+' · '+tx30(s,categories33[s]))")
s=s.replace("if(!x)return ''\n const label=/^[12]h", """if(!x)return ''
 if(EN30)return '<details data-native><summary>'+(/已核/.test(x[0])?'Parameters checked':'Review required')+' · original note</summary>'+esc(x.join(' · '))+'</details>'
 const label=/^[12]h""")
s=s.replace("const phase=phase32(e,hp)","const phase=phase32(e,hp)").replace("const limit=limit33(e,k,u.n)","const limit=limit33(phase,k,u.n)")
s=s.replace("return '<details data-native '+(F.settings33", "return '<details data-native '+(F.settings33")
s=s.replace("if(s.low33)return null","if(s.low33)return null")
s=s.replace("const [code,x,rates,y]","const [code,x,rates,y]")
s=s.replace("s.parts.map(a=>'#'", "(s.branch33>=0?['L2','R1','R2','L1'][s.branch33]+' ':'')+s.parts.map(a=>'#'")
p.write_text(s,'utf-8-sig')

