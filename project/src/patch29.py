from pathlib import Path
base=Path('history/base29')
def rd(n):return (base/'site'/n).read_text('utf8')
def save(n,s):Path('site',n).write_text(s,'utf8')
s=rd('battle.js')
def sub(a,z):
 global s
 assert a in s,a
 s=s.replace(a,z,1)
sub('return {...e,hp:ng?Math.floor(e.hp*ng[0]*c[0]):e.hp,','return {...e,...(e.phase29?stage29(e,ng?ng[0]*c[0]:1):{hp:ng?Math.floor(e.hp*ng[0]*c[0]):e.hp}),')
sub("metric('生命',e.hp)","metric(e.phase29?'试算生命':'生命',e.hp)")
sub("e.poise||'—'","e.saLabel??e.poise??'未知'")
sub("+gear28(e)","+evidence29(e)+gear28(e)")
sub("metric('预计击杀次数',n||'—')","metric(e.phase29?'耗尽试算生命所需次数':'预计击杀次数',F.cycle>1&&!e.ng?'待核':n||'—')")
sub("let s=e.chara?", "let s=e.chara?")
sub("if(e.audit28&&","if(e.phase29)s+=' · '+e.phase29[0];if(e.audit28&&")
sub("btn('争议复核','audit28()')","btn('2.7 数据核验','audit29()')+' '+btn('原 36 项复核','audit28()')")
sub("let h=''","let h=[o.alias29,o.detail29].filter(Boolean).map(t=>'<p class=\"gold\">'+esc(t)+'</p>').join('')+Object.entries(x.check29||{}).map(([a,t])=>'<p>'+esc(friendly(a)+' · '+t)+'</p>').join('')")
sub("function available(c){return","function available(c){if(B.items[c.weapon].ammo29)return [shot29(c)];return")
sub("let bonus=1","let bonus=1")
sub("v*(segments?.","(v+(move.ammo?book[move.ammo].base[i]*r.atk[i]:0))*(segments?.")
sub("function friendly(n){return","function friendly(n){if(n==='Shot')return '射击 · 单发';return")
sub("calc=calcWeapon(b,e,move)","""if(move.ammo)input+=sel('弹药',choices(move.options.map(k=>book[k]),move.ammo,false),'F.ammo=this.value;fight()')
   calc=calcWeapon(b,e,move)""")
sub("details+=note28(B.items[b.weapon]", """if(move.ammo)details+='<p class="warn">单发估算 · 武器攻击加弹药基础攻击。削韧按弹药参数试算。射距衰减、额外爆炸、连发、状态触发和弹药补正待核。上方异常仅为武器面板。</p>'
   const audit=B.items[b.weapon].check29?.[(b.two?'2h ':'1h ')+move[0]]
   if(audit)details+='<p>'+esc(audit)+'</p>'
   details+=note28(B.items[b.weapon]""")
sub("esc(x[0])+'</strong>'","esc(x[0])+'</strong>'")
sub("let s=note28(e.audit28)","let s=note28(e.audit28?.[0]==='参数已核'?['减伤已核',...e.audit28.slice(1)]:e.audit28)")
sub("x[0]==='参数已核'?", "['参数已核','减伤已核'].includes(x[0])?")
sub("const max=kind==='恢复'?r.hp:e.hp","const max=kind==='恢复'?r.hp:(e.maximum||e.hp)")
sub("(calc?.hits?.length?hitReport(e,calc):'')", "(calc?.hits?.length?hitReport(e,calc)+encounter29(e):'')")
sub("if(move.ammo)details+=", "if([33,57,61].includes(B.items[b.weapon].typ))details+='<p class=\"warn\">仅估算近战挥击，实际触发分支待核。卡利亚权杖使用通用法杖组。施法请另选魔法与祷告。</p>';if(move.ammo)details+=")
save('battle.js',s+'\n'+Path('ui29.js').read_text('utf-8-sig'))
save('ui.js',rd('ui.js').replace('h+=r.warnings.map','h+=benefit29(r);h+=r.warnings.map').replace('露滴副作用、回血和持续伤害未模拟','条件恢复独立估算，未模拟持续伤害和部分露滴副作用'))
save('logic.js',rd('logic.js').replace('if(series||','if(o.detail29||series||'))
save('index.html',rd('index.html').replace('法环研习录</strong>','法环研习录 2.7</strong>'))
for name in ['app.py','make.py','setup.iss','使用说明.txt']:
 dest=Path(name) if name=='app.py' else Path('安装包工程',name)
 s=(base/name).read_text('utf-8-sig').replace('2.6','2.7')
 if name=='使用说明.txt':s+='\n2.7 数据核验位于战斗模拟，默认仅显示待核。模拟值不等于实机测量结果。\n'
 dest.write_text(s,'utf-8-sig')

