from pathlib import Path
base=Path('history/base46')
def read(f):return (base/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf8')
for f in ['site/index.html','site/ui.js','site/link.js','app.py','build.py','安装包工程/make.py','安装包工程/使用说明.txt','安装包工程/windows.spec','安装包工程/setup.iss','tests/run.py','tests/installed.py','BUILD.md']:
 s=read(f).replace('release313','release314').replace('3.13','3.14')
 if f=='安装包工程/使用说明.txt':
  s=s.replace('不含异常爆发、持续扣血、实际碰撞','可另算异常爆发和持续扣血，不含实际碰撞')+'\n3.14 同次使用可加选其他命中段，FP 只扣一次。独立血条默认重置异常，沿用选项为实验对照。\n'
 if f=='site/ui.js':
  s=s.replace("'3.12.0','3.14.0'","'3.12.0','3.13.0','3.14.0'").replace('delete F.bullet45;','delete F.more46;delete F.bullet45;')
 if f=='tests/run.py':s=s.replace(' assert not errors,errors',Path('history/check46.txt').read_text('utf-8-sig')+'\n assert not errors,errors')
 if f=='tests/installed.py':
  s=s.replace("sp.run([un,'/VERYSILENT'","sp.run([un,'/LOG='+str(work/'uninstall.log'),'/VERYSILENT'").replace("&&B.goods44.G340","&&B.goods44.G2001710&&discount43(15,'skill',0)===15&&B.goods44.G340")
 if f=='build.py':
  s=s.replace("suites=['tests/run.py'", """inputs+=['history/base46','history/desktop314.py','history/data46.py','history/upgrade46.py','history/combat46.js','history/check46.txt','history/twins46.json']
suites=['tests/run.py'""")
  s=s.replace("def seal(stage,m):","""def logs46(stage):
 folder=stage.with_name(stage.name+'-smoke')
 return {name:sha(folder/name) for name in ['install.log','uninstall.log','desktop.log','installed.log','remove.log','acceptance.json']}
def seal(stage,m):""")
  s=s.replace("  check('acceptance',dict(","  check('acceptanceLogs',logs46(stage))\n  check('acceptance',dict(").replace("m['acceptance']=r;seal","m['acceptanceLogs']=logs46(a.stage);m['acceptance']=r;seal")
 if f=='BUILD.md':s+='\n3.14 使用 history/base46 快照。先执行 history/data46.py 和 history/upgrade46.py。安装与卸载在打包后测试，桌面自检后运行 history/desktop314.py。验收前在同级 release314-smoke 保存 installed.log、remove.log 和 desktop.log，完成卸载后再 --attach-acceptance。保留该目录以供 --verify 校验。\n'
 write(f,s)
f='site/battle.js'
a=['']+read(f).splitlines()
def r(i,x,y):
 assert x in a[i],(i,x)
 a[i]=a[i].replace(x,y)
a[752]=" if(s.kind==='goods')return goodsName46(s)"
r(764,'goods44:F.goods44','goods44:F.goods44,more46:{...F.more46}')
a[807]="  const v=batch46(c,e,s)"
a[808]="  return [v.hp,v.st,false,true,v.r,null,v.hits.some(x=>x[1]>0),v.hits,v.oil]"
r(868,'独立血条不继承溢出、架势或异常','独立血条不继承溢出和架势，默认重置异常')
r(868,'New bars reset stance and buildup','New bars reset stance and, by default, buildup')
r(931,'discount43(cost,s.kind,time)','fpModel45(cost,s.kind,time,b,s.art33).rounded')
a[938]+="\n if(staleWheel45(s))return null"
r(964,'discount43(x,s.kind)','fpModel45(x,s.kind,+b.time||0,b,s.art33).rounded')
r(964,'取整和叠加顺序待核。','合并倍率后向上取整试算，叠加顺序待核。')
a[970]+="\n if(staleWheel45(s))return null"
r(1009,'+elapsed)','+elapsed,b,s.art33)')
r(1009,' 取整待核',' 向上取整估算')
r(1009,' rounding pending',' ceiling estimate')
a[1009]+="""\n   if(s.art33===1002&&b.mix.includes('G11025')&&(+b.time||0)+elapsed<B.fp43[1])notes.push(t('火焰舌柱按不免耗估算','Tongues of Fire assumed not free'))"""
a[1017]="""     delete groups41.mist;delete groups41.debuff;bars45++
     if(F.carry46)notes.push(t('实验沿用异常与油膜','Experimental status and oil carry'))
     else{
      for(const ev of procs)ev.end=Math.min(ev.end,elapsed)
      stat.forEach(u=>{delete u.lock43;u.n=0;u.v=0;delete u.at});oilUntil=0
      notes.push(t('独立血条默认重置异常和油膜','Independent bar resets status and oil by default'))
     }"""
r(1087,'elapsed,direct,add','elapsed,direct,add,i+1,n+1,seg+1')
r(1089,'good45(s).oil','v?.[8]')
r(1090,'good45(s).oil','v[8]')
r(1104,"h+t(' 下一击强化已消耗',' next-hit buff consumed')","h+' · '+onceText46()")
r(1145,'m.goods44?.source','m.sources46?.[seg]')
r(1160,'procs.push(event)','event.step=i+1;event.rep=n+1;event.hit=seg+1;procs.push(event)')
r(1176,'{ledger45:ledger','{bars45,ledger45:ledger')
r(1262,"'last45'","'last45','carry46'")
r(1559,"t('下一击 ×','Next hit ×')","onceText46()+' ×'")
a[1666]="  const g=good45(s),hits=groups46(s).flatMap(([h,n])=>Array(n).fill(h)),n=hits.length"
a[1667]="  if(!hits.some(h=>h.source[0].some(Boolean)))return null"
a[1668]="  const m=['Goods',Array(n).fill(1),'',null,null,null,['',hits.map(h=>[h.id,null,0,'',0,null,0])],Array(n).fill(0),Array(n).fill(0)]"
a[1669]="  m.tracking42=hits.map(h=>[h.id,[0,0],false,h.bullet]);m.goods44=g;m.sources46=hits.map(h=>h.source);return m"
r(1697,"item31(F.goods44)+' ×'+(F.contacts45||1)","goodsName46(F)")
r(1704,'+g.time||0,g)',"+g.time||0,g,F.mode==='skill'?draft31?.art33:null)")
a[1786]+="\n h+=ruleUI46(a)"
r(1788,"争议算法对照 · 目标倍率也作用于固定值（默认只修正百分比）","争议对照 · 采用整笔修正（默认仅修正百分比，固定值是否受影响待核）")
a[1789]=" h+='<small>'+t('当前合计采用','Total uses ')+(F.whole44?t('整笔修正','whole amount'):t('仅百分比修正','percentage only'))+'</small>'\n"+a[1789]
r(1791,'、到期或换血条','、到期或重置')
r(1791,'expiry, new bar','expiry, reset')
a[1824]=" if(F.mode==='goods'){const v=batch46(c,e,F);return {values:[v.hp,v.st,false,true]}}"
r(1915,'return Object.hasOwn','return extraValid46(s)&&Object.hasOwn')
r(1919,'delete F.bullet45','delete F.more46;delete F.bullet45')
r(1920,'v=throw44(b,e,key,g)','v=throw44(b,e,key,g),total=batch46(b,e,F)')
a[1921]=" const graph=Object.entries(base.graph),q=base.graph[g.bullet]"
r(1923,'delete F.bullet45','delete F.more46;delete F.bullet45')
r(1924,'F.bullet45=+','delete F.more46;F.bullet45=+')
a[1926]=" h+='<small>'+t('已收录 ','Includes ')+Object.keys(B.goods44).length+t(' 种攻击及辅助道具，尚未覆盖全部道具和骨灰。',' attack and utility items. Partial coverage, no spirit summons.')+"
a[1928]+="\n h+=contactUI46(base,g,label)"
r(1929,'n*v.hp','total.hp');r(1929,'round(n*v.st)','total.st')
r(1930,'if(g.oil)','if(total.oil)');r(1930,'B.oil45[g.oil]','B.oil45[total.oil]')
r(1931,'未推断敌人是否会被唤醒','受击唤醒时点与能否处决待核')
r(1932,'分支不自动相加','仅计已填命中段')
r(1932,'Select one branch.','Only entered hits count.')
r(1932,'负数编号表示未指定','负数编号未指定，半径和距离为原始值，非实测范围')
r(1932,'negative IDs are unset','negative IDs unset, radius and distance are raw parameters')
r(1933,"'Atk',t('发射','Shots')","'Atk',t('生成数','Spawn count'),t('半径 / 最大值','Radius / max'),t('距离参数','Distance')")
r(1933,"x.numShoot,x.life","x.numShoot,x.hitRadius+' / '+x.hitRadiusMax,x.dist,x.life")
r(1935,"time,g=b","time,g=b,art=null")
r(1936,"const free=","const free=art!==1002&&")
r(1938,"Math.round(raw)","Math.ceil(raw-1e-8)")
r(1943,'ev.at,0,ev.unit','ev.at,0,ev.unit,ev.step,ev.rep,ev.hit')
r(1944,'ev.period,0,ev.unit','ev.period,0,ev.unit,ev.step,ev.rep,0')
a[1947]+=";let baseAt,withAt"
r(1948,'time,x,y','time,x,y,step,rep,hit')
r(1951,'baseKill=round(time)','{baseKill=round(time);baseAt=[step,rep,hit]}')
r(1952,'withKill=round(time)','{withKill=round(time);withAt=[step,rep,hit]}')
r(1954,'return {direct','return {baseAt,withAt,direct')
a[1959]=""" const show=(v,time,at)=>time==null?t('剩余 ','Remaining ')+v:t('约 ','~')+time+' s · '+t('来源步骤 ','Source step ')+at[0]+' ×'+at[1]+(at[2]?t(' 命中段 ',' hit ')+at[2]:t(' 持续扣血',' periodic tick'))"""
r(1960,'x.baseKill)','x.baseKill,x.baseAt)');r(1960,'x.withKill)','x.withKill,x.withAt)')
a[1963]=""" if(s?.art33!==1039)return false
 return !Array.isArray(s.parts)||!s.parts.length||s.parts.some(([z])=>!B.skills[1039][2].some(row=>row[0]===z[0]&&row[1]===z[1])||B.noFP25[1039].includes(z[0])!==(s.low33===true))"""
write(f,'\n'.join(a[1:])+'\n'+Path('history/combat46.js').read_text('utf-8-sig'))


