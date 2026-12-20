"""Build from published parameter snapshots. Run --verify against an existing release."""
from pathlib import Path
import argparse,hashlib,subprocess,sys,os,json,tempfile,shutil
root=Path(__file__).resolve().parent
def sha(f):
 with f.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def digest(p):
 if p.is_file():return sha(p)
 if not p.is_dir():raise FileNotFoundError(p)
 return {f.relative_to(p).as_posix():sha(f) for f in sorted(p.rglob('*')) if f.is_file()}
def run(*a):subprocess.run(a,cwd=root,check=True)
inputs=['tests/extra36.py','tests/requirements.txt','requirements.txt','BUILD.md','enemy-ids.json','app.py','elden_loot.py','desk.spec','build.py','elden_loot.ico','atlasUI','tests/run.py','tests/installed.py','tests/build_test.py']+['安装包工程/'+s for s in ['make.py','setup.iss','windows.spec','使用说明.txt','ChineseSimplified.isl']]
assets=['atlas.pack','er_save.py','resources/refresh.py','resources/markers','resources/atlas']
def collect(folder,keys):return {k:digest(folder/k) for k in keys}
suites=['tests/run.py','tests/extra36.py','tests/build_test.py']
def verify(stage,release,source=None,preparing=False):
 m=json.loads((stage/'manifest.json').read_bytes())
 def check(key,value):
  if m[key]!=value:raise ValueError('Mismatch: '+key)
 check('inputs',collect(root,inputs))
 check('site',digest(root/'site'))
 check('site',digest(stage/'resources/site'))
 check('meta',json.loads((root/'site/battle.json').read_bytes())['meta'])
 if 'installer' in m and ('assets' not in m or m.get('tests')!=suites):raise ValueError('Incomplete package')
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
 if len(set(x['key36'] for x in records))!=len(records) or any(ids[x['key35']]!=x['key36'] for x in records):raise ValueError('ID registry')
 tests=getattr(a,'passed',[])
 m={'tests':tests,'command':subprocess.list2cmdline(sys.argv),'meta':meta,'site':digest(site),'inputs':collect(root,inputs),'tools':{'python':sys.version,'node':subprocess.check_output(['node','--version'],text=True).strip()}}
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
 (stage/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2,sort_keys=True),'utf8')
 verify(stage,release,a.assets,preparing=True)
 return m
def switch(stage,new,old,release,out,names):
 # One canonical directory contains the matching installer and manifest.
 if stage.exists():stage.rename(old)
 try:
  new.rename(stage)
  for name in names:(release/name).replace(out/name)
 except BaseException:
  if stage.exists():stage.rename(new)
  if old.exists():old.rename(stage)
  raise
def publish(a):
 target=a.stage
 if target.exists() and any(target.iterdir()):
  if not (target/'manifest.json').is_file():raise ValueError('Use an empty stage or a managed release')
  previous=json.loads((target/'manifest.json').read_bytes())
  if not previous.get('site') or 'assets' in previous and not a.assets or 'installer' in previous and not a.iscc:raise ValueError('Cannot downgrade build')
  if any(p.name not in previous.get('installer',{}) and p.name not in {'manifest.json','resources','build','dist','atlas.pack','elden_loot.ico','er_save.py','launcher.py','service.py'} for p in target.iterdir()):raise ValueError('Stage contains unrelated files')
 target.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=target.parent) as tmp,tempfile.TemporaryDirectory(dir=root.parent if a.iscc else target.parent) as output:
  new=Path(tmp)/'new';old=Path(tmp)/'old';release=Path(output)
  m=assemble(a,new,release)
  names=m.get('installer',{})
  for name in names:
   try:os.link(release/name,new/name)
   except OSError:shutil.copyfile(release/name,new/name)
   if sha(new/name)!=names[name]:raise ValueError('Installer stage hash')
  switch(target,new,old,release,root.parent,names)
 print(target/'manifest.json')
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--assets',type=Path)
 ap.add_argument('--stage',type=Path,default=root/'dist36')
 ap.add_argument('--iscc',type=Path)
 ap.add_argument('--pyinstaller',default='pyinstaller')
 ap.add_argument('--test',action='store_true')
 ap.add_argument('--verify',action='store_true')
 a=ap.parse_args();a.stage=a.stage.resolve()
 if a.verify:
  verify(a.stage,root.parent,a.assets);print('Verified');return
 if a.iscc and not a.assets:ap.error('--iscc needs --assets')
 if a.assets:a.assets=a.assets.resolve()
 for p in [root/'site',root/'atlasUI',root/'tests',root/'history',root/'安装包工程']+([a.assets] if a.assets else []):
  if a.stage.is_relative_to(p) or p.is_relative_to(a.stage):raise ValueError(a.stage)
 a.passed=[]
 if a.test or a.iscc:
  for suite in suites:
   run(sys.executable,suite)
   a.passed.append(suite)
 publish(a)
if __name__=='__main__':main()

