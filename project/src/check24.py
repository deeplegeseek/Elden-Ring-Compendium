from pathlib import Path
f=Path('../../work/verify24.py')
s=f.read_text('utf8').replace("4210:'W42000000'","4210:'W42500000'").replace("  for(const key in B.profiles[id].ammo){","""  F.mode='skill';b.ash=id==='4210'?'J548000':'';fight()
  if(!document.body.innerText.includes('弹药基础攻击'))throw Error(id+' '+b.weapon+' '+b.ash+' '+b.aff)
  profileBook(+id);if(!dlg.innerText.includes(B.skills[id][0]))throw Error('modal');dlg.close()
  for(const key in B.profiles[id].ammo){""").replace("if(/NaN|undefined|Infinity/.test(html)","if(!/选中段直伤 [1-9]/.test(html)||/NaN|undefined|Infinity/.test(html)")
f.write_text(s,'utf8')
