from pathlib import Path
def read(f):return (Path('history/base37')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
f='tests/extra36.py';s=read(f)
rep('  b.tal=tal;b.mix=mix',"""  const moves=B.moves.flatMap(g=>[...g['1h'],...g['2h']])
  const affected=moves.filter(m=>m[6][1].some(z=>B.point36[z[0]]!==100))
  const refs=affected.flatMap(m=>m[6][1])
  check(affected.length===439&&refs.length===983&&refs.filter(z=>B.point36[z[0]]!==100).length===555,'byPoint counts')
  for(const [id,v] of [[6400380,40],[6400382,65]]){
   const m=affected.find(m=>m[6][1].some(z=>z[0]===id)),i=m[6][1].findIndex(z=>z[0]===id)
   check(statusRates37(m,false)[i]===50&&statusRates37(m,true)[i]===v,'byPoint '+id)
  }
  const dup=moves.filter(m=>new Set(m[6][1].map(z=>z[0])).size<m[6][1].length)
  check(dup.length===66&&dup.every(m=>gains36(m).length===m[6][1].length),'distinct windows')
  check(!F.multi36&&!F.frames37&&!F.point37,'defaults')
  const mock=[0,0,0,0,0,0,[0,[[1,0,0,0,0,0,1]]],[18],[]]
  for(const [id,r] of [['A2080',[3,5,10]],['A2081',[6,8,13]],['A1250',[4,6,11]]]){
   b.tal=[id];b.mix=[]
   const timers=[1,1,0],v=segments36(mock,42,timers,0,0,true,0)
   check(timers[2]===1.5&&v.count===1&&Math.abs(v.factors[0]-(1+r[0]/100)*(1+r[1]/100)*(1+r[2]/100)**2)<1e-8,'42 to 60 '+id)
   const later=segments36(mock,60,timers,1.5,1.5,true,0)
   check(later.factors[0]===1+r[2]/100&&timers[2]===1.5,'expired tiers')
  }
  F.frames37=true;b.tal=['A2080']
  const sorted=gains36(motion33(s))
  check(sorted[0].start===11&&sorted[1].start===20,'frame order')
  const timed=segments36(motion33(s),0,[.3,0,0],0,0,true,0,1)
  check(timed.offset===.3&&timed.factors.join()==='1,1.03','relative expiry')
  check(segments36(motion33(s),0,[.3,0,0],0,0,true,0,.2).overlap,'overlap')
  F.frames37=false
  const parts=B.skills[114][2].map(z=>[z,1])
  check(sp33({parts,cost37:300000560})===24&&sp33({parts,cost37:300000565})===40&&sp33({parts})===null,'behavior cost')
  const original=targets[F.target],legacyKey=original.legacy36
  const migrated={...F,targetKey36:legacyKey}
  targets.unshift({...original,key36:'test',legacy36:'test'})
  try{check(resolve35(migrated)&&targets[migrated.target]===original&&migrated.targetKey36===original.key36,'insert and migrate')}finally{targets.shift()}
  for(const ver of ['3.3.0','3.4.0']){
   const doc=snapshot32(),state={...F,targetKey36:legacyKey}
   if(ver==='3.3.0'){delete state.targetKey36;state.targetKey35=original.key35}
   doc.schemaVersion=33;doc.appVersion=ver;doc.state['desk.combat2']=JSON.stringify(state)
   validate32(doc);check(JSON.parse(doc.state['desk.combat2']).targetKey36===original.key36,'schema 33 '+ver)
  }
  b.tal=tal;b.mix=mix""")
rep("exec(src.replace", "assert src.count('  let timers=')==1\nexec(src.replace")
write(f,s)
f='build.py';s=read(f)
rep("inputs=['app.py'", "inputs=['tests/extra36.py','tests/requirements.txt','requirements.txt','BUILD.md','enemy-ids.json','app.py'")
rep(" if a.test or a.iscc:run(sys.executable,'tests/run.py')", """ records=json.loads((site/'battle.json').read_bytes())['enemies']
 ids=json.loads((root/'enemy-ids.json').read_bytes())
 if len(set(x['key36'] for x in records))!=len(records) or any(ids[x['key35']]!=x['key36'] for x in records):raise ValueError('ID registry')
 tests=getattr(a,'passed',[])""")
rep(" m={'meta':meta", " m={'tests':tests,'command':subprocess.list2cmdline(sys.argv),'meta':meta")
rep(" if 'assets' in m:", """ if 'installer' in m and ('assets' not in m or m.get('tests')!=suites):raise ValueError('Incomplete package')
 if 'assets' in m:""")
rep("def verify(stage", "suites=['tests/run.py','tests/extra36.py','tests/build_test.py']\ndef verify(stage")
rep("  if source:check('assets',collect(source,assets))","  if source is None:source=Path(m['assetRoot'])\n  check('assets',collect(source,assets))")
rep("  m['assets']=collect", "  m['assetRoot']=str(a.assets)\n  m['assets']=collect")
rep("   m['tools']['iscc']=subprocess.check_output(['powershell.exe','-NoProfile','-Command','(Get-Item -LiteralPath $env:RING_COMPILER).VersionInfo.FileVersion'],env=dict(env,RING_COMPILER=str(a.iscc)),text=True).strip()", """   m['tools']['iscc']='Inno Setup'""")
rep("   run(str(a.iscc),'/Q',", "   run(str(a.iscc),'/Qp',")
rep("   run(str(a.iscc),'/Qp','/O'+str(release),'/DPackageRoot='+str(stage),'安装包工程/setup.iss')", """   with (stage/'compiler.txt').open('wb') as log:
    subprocess.run([str(a.iscc),'/O'+str(release),'/DPackageRoot='+str(stage),'安装包工程/setup.iss'],cwd=root,stdout=log,check=True)
   banner=(stage/'compiler.txt').read_bytes().decode(errors='replace').splitlines()
   m['tools']['iscc']=' '.join(x for x in banner[:20] if 'Compiler' in x or 'version' in x.lower())
   (stage/'compiler.txt').unlink()""")
rep("def publish(a):", """def switch(stage,new,old,release,out,names):
 # One canonical directory contains the matching installer and manifest.
 if stage.exists():stage.rename(old)
 try:
  new.rename(stage)
  for name in names:(release/name).replace(out/name)
 except BaseException:
  if stage.exists():stage.rename(new)
  if old.exists():old.rename(stage)
  raise
def publish(a):""")
a=s.index('  if target.exists():target.rename(old)');s=s[:a]+"""  names=m.get('installer',{})
  for name in names:
   try:os.link(release/name,new/name)
   except OSError:shutil.copyfile(release/name,new/name)
   if sha(new/name)!=names[name]:raise ValueError('Installer stage hash')
  switch(target,new,old,release,root.parent,names)
"""+s[s.index(' print(target/',a):]
rep("if any(p.name not in {", "if any(p.name not in previous.get('installer',{}) and p.name not in {")
rep(" verify(stage,release,a.assets)"," verify(stage,release,a.assets,preparing=True)")
rep('def verify(stage,release,source=None):','def verify(stage,release,source=None,preparing=False):')
rep("  check('installer',{name:sha(release/name)})","  check('installer',{name:sha(release/name)})\n  if not preparing:check('installer',{name:sha(stage/name)})")
rep(" publish(a)\nif __name__", """ a.passed=[]
 if a.test or a.iscc:
  for suite in suites:
   run(sys.executable,suite)
   a.passed.append(suite)
 publish(a)
if __name__""")
write(f,s)
f='tests/build_test.py';s=read(f)
rep(' build.verify(stage,Path(td))',""" # Simulate an OS error on the last external installer replacement.
 out=Path(td)/'public';out.mkdir();(out/'app.exe').write_bytes(b'old')
 new=Path(td)/'incoming';new.mkdir();(new/'app.exe').write_bytes(b'new')
 with patch.object(Path,'replace',side_effect=PermissionError('locked')):
  try:build.switch(stage,new,Path(td)/'previous',Path(td),out,['app.exe'])
  except PermissionError:pass
  else:raise AssertionError('replace failure')
 assert build.digest(stage)==old and (out/'app.exe').read_bytes()==b'old'
 build.verify(stage,Path(td))""")
write(f,s)
write('requirements.txt','-r tests/requirements.txt\\npyinstaller==6.22.3\\n'.replace('\\n','\n'))
f='BUILD.md';s=read(f).replace('3.3','3.5').replace('dist35','dist36').replace('release33','release35').replace('tests/requirements.txt','requirements.txt')
a=s.index('这会');s=s[:a]+"""测试门禁依次执行 tests/run.py、tests/extra36.py、tests/build_test.py。指定 --iscc 自动启用。清单记录通过的脚本、命令、工具和输入哈希。发布目录随安装包和清单一起切换，外部安装包用同卷文件替换，普通失败会回滚目录。断电或文件锁妨碍回滚仍应重新校验。测试日志请放在构建目录之外。
快照 schema 34，兼容 schema 32 的 3.0 至 3.2 和 schema 33 的 3.3、3.4。enemy-ids.json 是历史标识与永久 UUID 的对应表。重排、改名或更新数据时保留既有 key35、legacy36、key36，新记录分配新 UUID，不能重新编号。

运行 python -X utf8 build.py --verify --stage D:/RingStage --assets D:/RingInputs 可校验源文件、资产和产物。工具信息为构建记录，不要求校验机器安装相同工具。
安装包使用 PyInstaller 6.22.3 与 Inno Setup 6.4.3，构建示例为

"""+s[s.index('~~~powershell' if '~~~powershell' in s else chr(96)*3+'powershell',a):]
write(f,s)

