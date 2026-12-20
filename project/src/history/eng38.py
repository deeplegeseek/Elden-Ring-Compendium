from pathlib import Path
def read(f):return (Path('history/base38')/f).read_text('utf-8-sig')
def write(f,s):Path(f).write_text(s,'utf-8-sig')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
f='build.py';s=read(f)
rep('import argparse,','import datetime,enemy_registry\nimport argparse,')
rep("inputs=['tests/extra36.py'", "inputs=['enemy_registry.py','tests/extra36.py'")
a=s.index('def verify(')
s=s[:a]+'''def run_suites(folder):
 folder.mkdir()
 results={}
 for name in suites:
  log=folder/(Path(name).stem+'.log')
  start=datetime.datetime.now(datetime.timezone.utc).isoformat()
  with log.open('wb') as out:
   proc=subprocess.run([sys.executable,'-X','utf8',name],cwd=root,stdout=out,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONOPTIMIZE':'0'})
  if proc.returncode:
   print(log.read_text('utf8',errors='replace')[-2200:])
   proc.check_returncode()
  results[name]={'exit':proc.returncode,'startUTC':start,'sha256':sha(log)}
 return results
def inventory(stage):
 return sorted(p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.relative_to(stage).as_posix() not in ('manifest.json','manifest.sha256'))
def seal(stage,m):
 path=stage/'manifest.json'
 path.write_text(json.dumps(m,ensure_ascii=False,indent=2,sort_keys=True),'utf8')
 (stage/'manifest.sha256').write_text(sha(path),'ascii')
def read_manifest(stage):
 if sha(stage/'manifest.json')!=(stage/'manifest.sha256').read_text('ascii'):raise ValueError('Manifest digest mismatch')
 m=json.loads((stage/'manifest.json').read_bytes())
 if m.get('inventory')!=inventory(stage):raise ValueError('Unexpected or missing release files')
 return m
'''+s[a:]
rep(" m=json.loads((stage/'manifest.json').read_bytes())", """ m=read_manifest(stage)""")
# Restore the reader (only the verifier delegates to it).
rep(" m=read_manifest(stage)\\n if m.get('inventory')".replace('\\n','\n')," m=json.loads((stage/'manifest.json').read_bytes())\n if m.get('inventory')")
rep(" check('inputs',collect(root,inputs))",""" check('tests',suites)
 if set(m['results'])!=set(suites) or not m.get('command'):raise ValueError('Missing test metadata')
 for name in suites:
  r=m['results'][name]
  if r['exit']!=0 or not datetime.datetime.fromisoformat(r['startUTC']).tzinfo or r['sha256']!=sha(stage/'checks'/(Path(name).stem+'.log')):raise ValueError('Test record: '+name)
 expected={'python','node'}|({'pyinstaller'} if 'assets' in m else set())|({'iscc','iscc_sha256'} if 'installer' in m else set())
 if set(m['tools'])!=expected or not all(m['tools'].values()):raise ValueError('Tool record')
 check('inputs',collect(root,inputs))""")
rep(" if 'installer' in m and ('assets' not in m or m.get('tests')!=suites):raise ValueError('Incomplete package')"," if 'installer' in m and 'assets' not in m:raise ValueError('Incomplete package')")
rep(" if len(set(x['key36'] for x in records))!=len(records) or any(ids[x['key35']]!=x['key36'] for x in records):raise ValueError('ID registry')\n tests=getattr(a,'passed',[])"," enemy_registry.validate(records,ids)\n results=run_suites(stage/'checks')")
rep(" m={'tests':tests,", " m={'tests':suites,'results':results,")
rep(" stage=stage"," stage=stage") if ' stage=stage' in s else None
rep("   name='法环研习录-'", "   name='法环研习录-'")
a=s.index(" (stage/'manifest.json').write_text")
z=s.index("def publish(a):",a)
s=s[:a]+""" m['inventory']=sorted(inventory(stage)+list(m.get('installer',{})))
 return m
def switch(stage,new,old,release,out,names):
 import contextlib
 # Keep recovery copies outside managed temporary directories until rollback succeeds.
 with contextlib.ExitStack() as recovery:
  if stage.exists():
   stage.rename(old);recovery.callback(old.rename,stage)
  new.rename(stage);recovery.callback(stage.rename,new)
  for name in names:
   src=release/name;dst=out/name;backup=release/('previous-'+name)
   if dst.exists():
    try:os.link(dst,backup)
    except OSError:shutil.copyfile(dst,backup)
    src.replace(dst);recovery.callback(backup.replace,dst)
   else:
    src.replace(dst);recovery.callback(dst.unlink)
  recovery.pop_all()
""" +s[z:]
rep("previous=json.loads((target/'manifest.json').read_bytes())","previous=read_manifest(target)")
rep("{'manifest.json','resources'","{'manifest.json','manifest.sha256','checks','resources'")
rep("  m=assemble(a,new,release)","  new.mkdir()\n  m=assemble(a,new,release)")
rep("  switch(target,new,old,release,root.parent,names)","  seal(new,m)\n  verify(new,release,a.assets)\n  switch(target,new,old,release,root.parent,names)")
rep("default=root/'dist36'","default=root.parents[1]/'work/release36'")
a=s.index(' a.passed=[]');s=s[:a]+s[s.index(' publish(a)',a):]
rep(" # Keep recovery copies outside managed temporary directories until rollback succeeds."," # ExitStack restores published files in reverse order on errors.")
write(f,s)

