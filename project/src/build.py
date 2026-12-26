"""Build from published parameter snapshots. Run --verify against an existing release."""
from pathlib import Path
import datetime,enemy_registry
import argparse,hashlib,subprocess,sys,os,json,tempfile,shutil
root=Path(__file__).resolve().parent
def sha(f):
 with f.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def digest(p):
 if p.is_file():return sha(p)
 if not p.is_dir():raise FileNotFoundError(p)
 return {f.relative_to(p).as_posix():sha(f) for f in sorted(p.rglob('*')) if f.is_file()}
def run(*a):subprocess.run(a,cwd=root,check=True)
inputs=['enemy_registry.py','tests/extra36.py','tests/requirements.txt','requirements.txt','BUILD.md','enemy-ids.json','app.py','elden_loot.py','desk.spec','build.py','elden_loot.ico','atlasUI','tests/run.py','tests/installed.py','tests/build_test.py']+['安装包工程/'+s for s in ['make.py','setup.iss','windows.spec','使用说明.txt','ChineseSimplified.isl']]
assets=['atlas.pack','er_save.py','resources/refresh.py','resources/markers','resources/atlas']
def collect(folder,keys):return {k:digest(folder/k) for k in keys}
inputs+=['history/'+k for k in ['data43.py','upgrade43.py','combat43.js','check43.txt','base43/site/battle.json','base43/site/data.json']]
inputs+=['localmotion.py','battle_data.py','extract.py','history/AttackElementCorrectParam.xml','history/base43','history/base44','history/deployed43.py','history/upgrade44.py','history/combat44.js','history/data44.py','history/check44.txt']
inputs+=['history/base45','history/upgrade45.py','history/data45.py','history/combat45.js','history/check45.txt','history/baseline.json','history/origdata.json','history/frame.json','history/moves','defs']+['cache/'+p.name for p in sorted((root/'cache').glob('*.xml'))]
inputs+=['history/base46','history/desktop314.py','history/data46.py','history/upgrade46.py','history/combat46.js','history/check46.txt','history/twins46.json']
inputs+=['history/base47','history/desktop315.py','history/desktop316.py','history/desktop317.py','history/desktop318.py','history/desktop319.py','history/desktop100.py','history/desktop101.py','history/audit101.py','history/SpEffectParam.json','history/buffs101.json','history/spells101.json','history/base100','history/release100.py','history/base51','history/upgrade51.py','history/layout51.css','history/check51.txt','history/base50','history/status50.js','history/combat50.js','history/upgrade50.py','history/check50.txt','history/base49','history/data49.py','history/upgrade49.py','history/combat49.js','history/check49.txt','history/base48','history/data48.py','history/upgrade48.py','history/combat48.js','history/check48.txt','history/data47.py','history/upgrade47.py','history/combat47.js','history/check47.txt','history/receipt47.txt','history/testbuild47.txt','tests/accept47.py']
inputs+=['history/buffs101.py','history/spells101.py','history/testspells101.txt']
inputs+=['history/desktop102.py','history/atk41.xml','history/tags102.py','history/tags102.json','history/rates102.py','history/rates102.json','history/update102.py','tests/save102.py']
suites=['tests/run.py','tests/extra36.py','tests/save102.py','tests/build_test.py']
def run_suites(folder):
 folder.mkdir()
 results={}
 for name in suites:
  log=folder/(Path(name).stem+'.log')
  start=datetime.datetime.now(datetime.timezone.utc).isoformat()
  with log.open('wb') as out:
   proc=subprocess.run([sys.executable,'-B','-X','utf8',name],cwd=root,stdout=out,stderr=subprocess.STDOUT,env={**os.environ,'PYTHONOPTIMIZE':'0'})
  if proc.returncode:
   print(log.read_text('utf8',errors='replace')[-2200:])
   proc.check_returncode()
  results[name]={'exit':proc.returncode,'startUTC':start,'sha256':sha(log)}
 return results
def inventory(stage):
 return sorted(p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.relative_to(stage).as_posix() not in ('manifest.json','manifest.sha256'))
def desktop_path(stage):
 return Path(os.environ.get('RING_DESKTOP',stage.parent/'desk101public/dist/法环研习录.exe'))
def sync_launchers(stage,out,pinned):
 # A failed or partial build must never replace either working launcher.
 m=read_manifest(stage)
 if not m.get('acceptance') or not m.get('desktop'):raise ValueError('Missing desktop acceptance')
 source=desktop_path(stage)
 if sha(source)!=m['desktop']:raise ValueError('Unverified desktop launcher')
 for dest in [out/'法环研习录.exe',pinned]:
  if not dest.parent.is_dir():continue
  if dest.exists() and sha(dest)==m['desktop']:continue
  with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
   candidate=Path(tmp)/dest.name
   shutil.copy2(source,candidate)
   if sha(candidate)!=m['desktop']:raise ValueError('Launcher staging failure')
   candidate.replace(dest)
  if sha(dest)!=m['desktop']:raise ValueError('Launcher sync failed')
  print('Verified launcher',dest)
def desktop48(stage):
 exe=desktop_path(stage)
 if not exe.is_file():raise ValueError('Desktop executable missing')
 return sha(exe)
def receipt47(stage,m):
 folder=stage.with_name(stage.name+'-smoke')
 try:
  logs=logs46(stage)
  for filename,token in [('desktop.log','1.01 installed site PASS'),('installed.log','Clean profile smoke tests passed'),('remove.log','Uninstall verified')]:
   content=(folder/filename).read_text('utf8')
   if token not in content or 'Traceback (most recent call last)' in content:raise ValueError('Failed run '+filename)
  if any(not (folder/name).stat().st_size for name in logs):raise ValueError('Empty log')
  record=json.loads((folder/'acceptance.json').read_bytes())
 except OSError as exc:raise ValueError('Missing smoke evidence') from exc
 if record!=dict(installer=m['installer'],site=m['site'],suite=sha(root/'tests/installed.py'),result='PASS'):raise ValueError('Acceptance mismatch')
 exe=desktop48(stage)
 if 'Verified executable and site '+exe not in (folder/'desktop.log').read_text('utf8'):raise ValueError('Desktop hash mismatch')
 return dict(desktop=exe,record=record,logs=logs,inputs=m['inputs']['tests/accept47.py'],desktopTest=m['inputs']['history/desktop102.py'])
def attach47(stage,out,source=None):
 # Refresh ignores superseded smoke hashes only. Everything else must still match.
 verify(stage,out,source,refresh=True)
 m=read_manifest(stage)
 ev=receipt47(stage,m)
 if json.loads((stage.with_name(stage.name+'-smoke')/'acceptance47.json').read_bytes())!=ev:raise ValueError('Changed logs or unrecorded run')
 old=m.copy()
 m.update(desktop=ev['desktop'],receipt48=sha(stage.with_name(stage.name+'-smoke')/'acceptance47.json'),acceptance=ev['record'],acceptanceLogs=ev['logs'])
 try:
  seal(stage,m)
  verify(stage,out,source)
 except Exception:
  seal(stage,old)
  raise


def logs46(stage):
 folder=stage.with_name(stage.name+'-smoke')
 return {name:sha(folder/name) for name in ['install.log','uninstall.log','desktop.log','installed.log','remove.log','acceptance.json']}
def seal(stage,m):
 path=stage/'manifest.json'
 path.write_text(json.dumps(m,ensure_ascii=False,indent=2,sort_keys=True),'utf8')
 (stage/'manifest.sha256').write_text(sha(path),'ascii')
def read_manifest(stage):
 if sha(stage/'manifest.json')!=(stage/'manifest.sha256').read_text('ascii'):raise ValueError('Manifest digest mismatch')
 m=json.loads((stage/'manifest.json').read_bytes())
 if m.get('inventory')!=inventory(stage):raise ValueError('Unexpected or missing release files')
 return m
def verify(stage,release,source=None,preparing=False,refresh=False):
 m=read_manifest(stage)
 def check(key,value):
  if m[key]!=value:raise ValueError('Mismatch: '+key)
 check('tests',suites)
 if set(m['results'])!=set(suites) or not m.get('command'):raise ValueError('Missing test metadata')
 for name in suites:
  r=m['results'][name]
  if r['exit']!=0 or not datetime.datetime.fromisoformat(r['startUTC']).tzinfo or r['sha256']!=sha(stage/'checks'/(Path(name).stem+'.log')):raise ValueError('Test record: '+name)
 expected={'python','node'}|({'pyinstaller'} if 'assets' in m else set())|({'iscc','iscc_sha256'} if 'installer' in m else set())
 if set(m['tools'])!=expected or not all(m['tools'].values()):raise ValueError('Tool record')
 check('inputs',collect(root,inputs))
 check('site',digest(root/'site'))
 check('site',digest(stage/'resources/site'))
 check('meta',json.loads((root/'site/battle.json').read_bytes())['meta'])
 if 'acceptance' in m:
  check('desktop',desktop48(stage))
  if not refresh:
   check('acceptanceLogs',logs46(stage))
   check('receipt48',sha(stage.with_name(stage.name+'-smoke')/'acceptance47.json'))
  check('acceptance',dict(installer=m['installer'],site=m['site'],suite=sha(root/'tests/installed.py'),result='PASS'))
 if 'installer' in m and 'assets' not in m:raise ValueError('Incomplete package')
 if 'assets' in m:
  if source is None:source=Path(m['assetRoot'])
  check('assets',collect(source,assets))
  check('assets',collect(stage,assets))
  check('generated',collect(stage,['launcher.py','service.py','elden_loot.ico','resources','dist/RingDesk']))
 if 'installer' in m:
  name='法环研习录-'+m['meta']['appVersion']+'-Windows-x64-安装包.exe'
  check('installer',{name:sha(release/name)})
  if not preparing:check('installer',{name:sha(stage/name)})
def assemble(a,stage,release):
 site=root/'site'
 meta=json.loads((site/'battle.json').read_bytes())['meta']
 if meta!=json.loads((site/'data.json').read_bytes())['meta']:raise ValueError('metadata')
 for f in site.glob('*.js'):run('node','--check',str(f))
 records=json.loads((site/'battle.json').read_bytes())['enemies']
 ids=json.loads((root/'enemy-ids.json').read_bytes())
 enemy_registry.validate(records,ids)
 results=run_suites(stage/'checks')
 m={'tests':suites,'results':results,'command':subprocess.list2cmdline(sys.argv),'meta':meta,'site':digest(site),'inputs':collect(root,inputs),'tools':{'python':sys.version,'node':subprocess.check_output(['node','--version'],text=True).strip()}}
 shutil.copytree(site,stage/'resources/site')
 if a.assets:
  m['assetRoot']=str(a.assets)
  m['assets']=collect(a.assets,assets)
  for k in assets:
   src=a.assets/k
   (shutil.copytree if src.is_dir() else shutil.copyfile)(src,stage/k)
  env=dict(os.environ,RING_STAGE=str(stage))
  subprocess.run([sys.executable,'安装包工程/make.py'],cwd=root,env=env,check=True)
  m['tools']['pyinstaller']=subprocess.check_output([a.pyinstaller,'--version'],text=True).strip()
  subprocess.run([a.pyinstaller,'--noconfirm','--distpath',stage/'dist','--workpath',stage/'build','安装包工程/windows.spec'],cwd=root,env=env,check=True)
  m['generated']=collect(stage,['launcher.py','service.py','elden_loot.ico','resources','dist/RingDesk'])
  if a.iscc:
   m['tools']['iscc_sha256']=sha(a.iscc)
   m['tools']['iscc']='Inno Setup'
   with (stage/'compiler.txt').open('wb') as log:
    subprocess.run([str(a.iscc),'/O'+str(release),'/DPackageRoot='+str(stage),'安装包工程/setup.iss'],cwd=root,stdout=log,check=True)
   banner=(stage/'compiler.txt').read_bytes().decode(errors='replace').splitlines()
   m['tools']['iscc']=' '.join(x for x in banner[:20] if 'Compiler' in x or 'version' in x.lower())
   (stage/'compiler.txt').unlink()
   name='法环研习录-'+meta['appVersion']+'-Windows-x64-安装包.exe'
   m['installer']={name:sha(release/name)}
 m['inventory']=sorted(inventory(stage)+list(m.get('installer',{})))
 return m
def switch(stage,new,old,release,out,names):
 import contextlib
 # ExitStack restores published files in reverse order on errors.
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
def publish(a):
 target=a.stage
 if target.exists() and any(target.iterdir()):
  if not (target/'manifest.json').is_file():raise ValueError('Use an empty stage or a managed release')
  previous=read_manifest(target)
  if not previous.get('site') or 'assets' in previous and not a.assets or 'installer' in previous and not a.iscc:raise ValueError('Cannot downgrade build')
  if any(p.name not in previous.get('installer',{}) and p.name not in {'manifest.json','manifest.sha256','checks','resources','build','dist','atlas.pack','elden_loot.ico','er_save.py','launcher.py','service.py'} for p in target.iterdir()):raise ValueError('Stage contains unrelated files')
 target.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=target.parent) as tmp,tempfile.TemporaryDirectory(dir=root.parent if a.iscc else target.parent) as output:
  new=Path(tmp)/'new';old=Path(tmp)/'old';release=Path(output)
  new.mkdir()
  m=assemble(a,new,release)
  names=m.get('installer',{})
  for name in names:
   try:os.link(release/name,new/name)
   except OSError:shutil.copyfile(release/name,new/name)
   if sha(new/name)!=names[name]:raise ValueError('Installer stage hash')
  seal(new,m)
  verify(new,release,a.assets)
  switch(target,new,old,release,root.parent,names)
 print(target/'manifest.json')
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--assets',type=Path)
 ap.add_argument('--stage',type=Path,default=root.parents[1]/'work/release101public')
 ap.add_argument('--iscc',type=Path)
 ap.add_argument('--pyinstaller',default='pyinstaller')
 ap.add_argument('--test',action='store_true',help='Run regression suites only when no packaging paths are provided. Packages always run suites.')
 ap.add_argument('--verify',action='store_true')
 ap.add_argument('--attach-acceptance',action='store_true')
 a=ap.parse_args();a.stage=a.stage.resolve()
 if a.attach_acceptance:
  attach47(a.stage,root.parent,a.assets)
  pinned=Path(os.environ.get('RING_PINNED',Path.home()/'Desktop/AI 项目/法环研习录.exe'))
  sync_launchers(a.stage,root.parent,pinned)
  print('Verified with acceptance');return
 if a.test and not a.assets and not a.iscc and not a.verify:
  for suite in suites:run(sys.executable,"-B","-X","utf8",suite)
  return
 if a.verify:
  verify(a.stage,root.parent,a.assets);print('Verified');return
 if a.iscc and not a.assets:ap.error('--iscc needs --assets')
 if a.assets:a.assets=a.assets.resolve()
 for p in [root/'site',root/'atlasUI',root/'tests',root/'history',root/'安装包工程']+([a.assets] if a.assets else []):
  if a.stage.is_relative_to(p) or p.is_relative_to(a.stage):raise ValueError(a.stage)
 publish(a)
if __name__=='__main__':main()

