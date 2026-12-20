from pathlib import Path
import tempfile,sys,argparse
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build
with tempfile.TemporaryDirectory() as td:
 stage=Path(td)/'stage'
 a=argparse.Namespace(stage=stage,test=False,assets=None,iscc=None)
 build.publish(a)
 old=build.digest(stage)
 def fail(args,**kw):
  if any(token in str(v) for v in args):raise RuntimeError(token)
  if 'windows.spec' in str(args):
   p=Path(kw['env']['RING_STAGE']);(p/'dist/RingDesk').mkdir(parents=True)
   for f in ['launcher.py','service.py','elden_loot.ico']:(p/f).write_text('test')
 for k in build.assets:
  p=Path(td)/'assets'/k;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('fixture')
 a.assets=Path(td)/'assets';a.iscc=Path(__file__);a.pyinstaller='dummy'
 for token in ['make.py','windows.spec','setup.iss']:
  with patch.object(build.subprocess,'run',side_effect=fail),patch.object(build.subprocess,'check_output',return_value='mock'):
   try:build.publish(a)
   except RuntimeError as err:assert str(err)==token
   else:raise AssertionError(token)
  assert build.digest(stage)==old
 build.verify(stage,Path(td))
 (stage/'resources/site/ui.js').write_text('tamper')
 try:build.verify(stage,Path(td))
 except ValueError:pass
 else:raise AssertionError('tamper')
 print('Build failure isolation and tamper checks PASS')

