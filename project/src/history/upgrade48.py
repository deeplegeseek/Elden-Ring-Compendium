from pathlib import Path
base=Path('history/base48')
def extra(n):return Path('history/'+n).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf8')
for path in base.rglob('*'):
 if not path.is_file() or path.suffix=='.json':continue
 f=path.relative_to(base).as_posix().replace('desktop315','desktop316')
 s=path.read_text('utf-8-sig').replace('3.15','3.16').replace('release315','release316').replace('desk315','desk316').replace('desktop315','desktop316')
 if f=='site/battle.js':
  a=['']+s.splitlines()
  def r(i,x,y):
   assert x in a[i],(i,x)
   a[i]=a[i].replace(x,y)
  a[257]+="+gap48(b.weapon)+(left39(b).weapon===b.weapon?'':gap48(left39(b).weapon))"
  a[1169]+="""
       if(k===4){
        const id=s.kind==='goods'?s.goods44:s.kind==='weapon' || s.kind==='skill'?(m.hands39?.[seg]==='L'||m.left41?s.left39?.weapon:s.weapon):s.spell
        u.sleep48=(u.sleep48||0)|(eternal(id)?2:1)
       }"""
  for i in (1011,1012,1013,1025,1036):
   a[i]=a[i].replace('delete u.lock43','delete u.sleep48;delete u.lock43')
  for i in (1170,1180,1201):r(i,'t(elements[k+5],names33[k])','(k===4?sleep48(u):t(elements[k+5],names33[k]))')
  r(1819,'t(elements[k+5],names33[k])','(k===4?sleep48(a.stat[k]):t(elements[k+5],names33[k]))')
  r(1803,'let h=',"let h=ruleUI46(a)+")
  r(1185,"esc(notes.join","esc([...new Set(notes)].join")
  a[1804]=''
  a[1807]+="""+"<small>"+t('同一时刻假设直伤先于异常结算，顺序待核。','Simultaneous hits assume direct damage before status. Order unverified.')+"</small>" """
  for i in (1935,1948,2009,2040,2088,2100,2106):a[i]=a[i].replace('99','200')
  r(1942,'t(elements[i+5],names33[i])',"(i===4&&eternal(key)?t('永眠','Eternal sleep'):t(elements[i+5],names33[i]))")
  a[1944]+="\n h+=context48(key,base)"
  r(1955,"'Atk',","'Atk',t('连续命中标志','Repeated hit flag'),t('附加效果编号','Effect IDs'),")
  r(1955,'id,x.atkId_Bullet,',"id,x.atkId_Bullet,x.isEndlessHit,x.effects47.join(', ')||'—',")
  a[2087]=a[2087].replace('分支生成数和实际命中','分支生成数和假设命中').replace('手填','手填').replace('可填各支命中','每段最多 200 次。可填各支命中').replace('Only the combined','Max 200 per segment. Only the combined')
  a[2094]="  if(!q.isEndlessHit||!(span>0&&q.life>span))continue"
  a[2095]="  const n=Math.ceil(q.life/span-1e-7)"
  r(2098,'t(elements[i+5],names33[i])',"(i===4&&base===B.goods44.G2000740?t('永眠','Eternal sleep'):t(elements[i+5],names33[i]))")
  r(2099,'按寿命与命中记录保留时间推算','仅对连续命中弹，假设从 0 秒起按记录保留时间接触，不含到期时刻')
  r(2099,'Lifetime divided by hit record duration.','Repeated hits only. Start at zero, step by record duration, exclude expiry.')
  s='\n'.join(a[1:])+'\n'
  s=s[:s.index('// Each reachable node')]+extra('combat48.js')+'\n'+s[s.index('function hitValue47'):]
  s=s.replace('stat.forEach(u=>{delete u.lock43','stat.forEach(u=>{delete u.sleep48;delete u.lock43')
 if f=='tests/installed.py':
  s=s.replace("&&B.goods44.G2001710&&","&&branches47(B.goods44.G3051,B.goods44.G3051).reduce((a,x)=>a+x.count,0)===14&&B.goods44.G3000.graph[10300002].isEndlessHit===0&&B.goods44.G2001710&&")
 if f=='history/desktop316.py':s=s.replace('分支生成数和实际命中','分支生成数和假设命中')
 if f=='tests/run.py':
  s=s.replace("['contacts45',100]","['contacts45',201]").replace('[2000600,11],[3000,13]','[2003140,2]')
  i=s.index(' print(ev(',s.index('3.16 branches, contacts')) if ' print(ev(' in s[s.index('3.16 branches, contacts'):] else s.index(' assert not errors',s.index('3.16 branches, contacts'))
  s=s[:i]+extra('check48.txt')+'\n'+s[i:]
 if f=='BUILD.md':
  s=s.replace('release314','release316').replace('history/base47 保存 3.14','history/base48 保存 3.15').replace('data47.py','data48.py').replace('upgrade47.py','upgrade48.py')
  s+='\n桌面程序摘要在验收时写入 acceptance47.json 和发布清单。验收和校验使用同一份 desk316/dist/法环研习录.exe，可设置 RING_DESKTOP 指向已复制的桌面程序复核。\n'
 if f=='安装包工程/使用说明.txt':
  s+="""
3.16 在战斗模拟的消耗道具中选择命中段，默认一次。分支可以手动合并，单段上限 200 次。连续命中窗口假设从零开始且不含到期时刻。永眠可选择仅云雾或初击加云雾。低 FP 消耗待核时请重选对应分支。决心与侍王的末段对照在战技或组合结果中。缺失动作在动作旁提示。
3.16 Combat > Consumables defaults to one hit. Combine branches manually up to 200 hits per segment. Repeat windows start at zero and exclude expiry. Eternal sleep supports cloud or impact plus cloud. Reselect low FP branches with unknown cost. Last-hit options appear in skill or combo results. Missing attacks are marked by the move selector.
"""
 if f=='build.py':
  s=s.replace("'history/desktop316.py'","'history/desktop315.py','history/desktop316.py','history/base48','history/data48.py','history/upgrade48.py','history/combat48.js','history/check48.txt'",1)
  s=s.replace('def receipt47(stage,m):',"""def desktop48(stage):
 exe=Path(os.environ.get('RING_DESKTOP',stage.parent/'desk316/dist/法环研习录.exe'))
 if not exe.is_file():raise ValueError('Desktop executable missing')
 return sha(exe)
def receipt47(stage,m):""")
  s=s.replace(' return dict(record=record,logs=logs,',""" exe=desktop48(stage)
 if 'Verified executable and site '+exe not in (folder/'desktop.log').read_text('utf8'):raise ValueError('Desktop hash mismatch')
 return dict(desktop=exe,record=record,logs=logs,""")
  s=s.replace("m.update(acceptance=ev","m.update(desktop=ev['desktop'],receipt48=sha(stage.with_name(stage.name+'-smoke')/'acceptance47.json'),acceptance=ev")
  s=s.replace("  if not refresh:check('acceptanceLogs',logs46(stage))","""  check('desktop',desktop48(stage))
  if not refresh:
   check('acceptanceLogs',logs46(stage))
   check('receipt48',sha(stage.with_name(stage.name+'-smoke')/'acceptance47.json'))""")
 if f=='tests/build_test.py':
  s=s.replace(' def smoke(token):',""" exe=base/'desk316/dist/法环研习录.exe';exe.parent.mkdir(parents=True);exe.write_bytes(b'fixture')
 def smoke(token):""").replace("'desktop.log':'3.16 installed site PASS '","'desktop.log':'Verified executable and site '+build.sha(exe)+' 3.16 installed site PASS '")
  s=s.replace(" before=build.sha(stage/'manifest.json')",""" exe.write_bytes(b'changed');reject(verify);reject(attach);exe.write_bytes(b'fixture')
 proof=folder/'acceptance47.json';saved=proof.read_bytes();proof.write_bytes(b'{}');reject(verify);reject(attach);proof.write_bytes(saved);verify()
 before=build.sha(stage/'manifest.json')""")
 write(f,s)
