"""Run independent smoke tests after publication and bind six logs to this build."""
import sys,os,subprocess,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build
stage=Path(os.environ["RING_STAGE"]).resolve()
folder=stage.with_name(stage.name+"-smoke")
folder.mkdir(exist_ok=True)
m=build.read_manifest(stage)
build.verify(stage,build.root.parent,refresh=True)
def run(log,*args):
 with (folder/log).open('wb') as f:
  proc=subprocess.run([sys.executable,'-B','-X','utf8',*args],cwd=build.root,stdout=f,stderr=subprocess.STDOUT)
 print((folder/log).read_text('utf8',errors='replace')[-900:],flush=True)
 proc.check_returncode()
run('desktop.log','history/desktop319.py')
try:
 run('installed.log','tests/installed.py')
finally:
 if (folder/'全新安装 测试').is_dir():
  run('remove.log','tests/installed.py','remove')
# The Inno uninstaller can return before its temporary process finishes writing.
import time
for name in ('install.log','uninstall.log'):
 deadline=time.monotonic()+45
 while True:
  try:
   if (folder/name).read_bytes().replace(b'\x00',b'').rstrip().endswith(b'Log closed.'):break
  except (FileNotFoundError,PermissionError):
   pass
  if time.monotonic()>deadline:raise RuntimeError('Incomplete Inno log: '+name)
  time.sleep(.2)
evidence=build.receipt47(stage,m)
tmp=folder/'acceptance47.tmp'
tmp.write_text(json.dumps(evidence,ensure_ascii=False,indent=2),'utf8')
tmp.replace(folder/'acceptance47.json')
print('Complete acceptance recorded')

