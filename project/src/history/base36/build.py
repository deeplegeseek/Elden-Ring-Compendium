"""Build from published parameter snapshots. Does not read saves or launch the game."""
from pathlib import Path
import argparse,hashlib,subprocess,sys,os,json,tempfile,shutil
root=Path(__file__).resolve().parent
def sha(f):
 with f.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def hashes(folder):
 return {p.relative_to(folder).as_posix():sha(p) for p in sorted(folder.rglob('*')) if p.is_file()}
def run(*a):subprocess.run(a,cwd=root,check=True)
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--assets',type=Path,help='directory containing atlas.pack, er_save.py and resources/')
 ap.add_argument('--stage',type=Path,default=root/'dist35')
 ap.add_argument('--iscc',type=Path)
 ap.add_argument('--pyinstaller',default='pyinstaller')
 ap.add_argument('--test',action='store_true')
 a=ap.parse_args()
 site=root/'site';stage=a.stage.resolve()
 if stage.is_relative_to(site) or site.is_relative_to(stage):raise ValueError(stage)
 meta=json.loads((site/'battle.json').read_bytes())['meta']
 assert meta==json.loads((site/'data.json').read_bytes())['meta']
 for f in site.glob('*.js'):run('node','--check',str(f))
 if a.test:run(sys.executable,'tests/run.py')
 stage.mkdir(parents=True,exist_ok=True)
 dest=stage/'resources';dest.mkdir(exist_ok=True)
 installed=dest/'site'
 source=hashes(site)
 if not installed.exists() or hashes(installed)!=source:
  with tempfile.TemporaryDirectory(dir=dest) as td:
   tmp=Path(td)/'site';shutil.copytree(site,tmp)
   if hashes(tmp)!=source:raise ValueError('copy differs')
   old=stage/('site-previous-'+Path(td).name)
   if installed.exists():installed.rename(old)
   try:tmp.rename(installed)
   except BaseException:
    if old.exists():old.rename(installed)
    raise
 manifest={'meta':meta,'site':source,'inputs':{k:sha(root/k)for k in ['app.py','elden_loot.py','desk.spec','build.py','安装包工程/make.py','安装包工程/setup.iss','安装包工程/windows.spec']}}
 if a.assets:
  assets=a.assets.resolve()
  if stage==assets:raise ValueError('Use separate build and input directories')
  for k in ('atlas.pack','er_save.py','resources/refresh.py','resources/markers','resources/atlas'):
   src=assets/k;out=stage/k
   if src.is_dir():
    if out.exists() and hashes(out)!=hashes(src):raise ValueError('Changed assets require a fresh stage')
    if not out.exists():shutil.copytree(src,out)
    manifest['inputs'][k]=hashes(src)
   else:
    if not out.exists() or sha(out)!=sha(src):shutil.copyfile(src,out)
    manifest['inputs'][k]=sha(src)
  os.environ['RING_STAGE']=str(stage)
  run(sys.executable,'安装包工程/make.py')
  run(a.pyinstaller,'--noconfirm','--distpath',str(stage/'dist'),'--workpath',str(stage/'build'),'安装包工程/windows.spec')
  if a.iscc:
   run(str(a.iscc),'/Q','/DPackageRoot='+str(stage),'安装包工程/setup.iss')
   exe=root.parent/('法环研习录-'+meta['appVersion']+'-Windows-x64-安装包.exe')
   manifest['installer']={exe.name:sha(exe)}
 out=stage/'manifest.json'
 tmp=stage/'manifest.tmp'
 tmp.write_text(json.dumps(manifest,ensure_ascii=False,indent=2,sort_keys=True),'utf8')
 tmp.replace(out)
 print(out)
if __name__=='__main__':main()

