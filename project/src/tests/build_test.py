from pathlib import Path
import tempfile,sys,argparse,os,shutil,ast,json
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import build,enemy_registry
def reject(fn):
 try:fn()
 except ValueError:return
 raise AssertionError('Unexpected acceptance')
records=json.loads((build.root/'site/battle.json').read_bytes())['enemies']
ids=json.loads((build.root/'enemy-ids.json').read_bytes())
enemy_registry.validate(records[::-1],ids)
reject(lambda:enemy_registry.validate(records,{**ids,'extra':'bad'}))
reject(lambda:enemy_registry.validate([{**records[0],'legacy36':records[1]['legacy36']},*records[1:]],ids))
reject(lambda:enemy_registry.validate([{**records[0],'key36':'bad'},*records[1:]],ids))
assert enemy_registry.allocate('new')==enemy_registry.allocate('new')
def fixture(folder):
 # This test is itself a gate. Stub child gates only inside its private fixture.
 folder.mkdir()
 result={}
 for s in build.suites:
  log=folder/(Path(s).stem+'.log');log.write_bytes(b'fixture')
  result[s]=dict(exit=0,startUTC='2026-01-01T00:00:00+00:00',sha256=build.sha(log))
 return result
with tempfile.TemporaryDirectory() as td:
 base=Path(td);stage=base/'stage'
 a=argparse.Namespace(stage=stage,test=False,assets=None,iscc=None)
 with patch.object(build,'run_suites',side_effect=fixture):
  build.publish(a);build.publish(a)
 old=build.digest(stage)
 with patch.object(build,'run_suites',side_effect=ValueError('gate failed')) as gate:
  reject(lambda:build.publish(a));gate.assert_called_once()
 assert build.digest(stage)==old
 def fail(args,**kw):
  if any(token in str(v) for v in args):raise RuntimeError(token)
  if 'windows.spec' in str(args):
   p=Path(kw['env']['RING_STAGE']);(p/'dist/RingDesk').mkdir(parents=True)
   for f in ['launcher.py','service.py','elden_loot.ico']:(p/f).write_text('test')
 for k in build.assets:
  p=base/'assets'/k;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('fixture')
 a.assets=base/'assets';a.iscc=Path(__file__);a.pyinstaller='dummy'
 for token in ['make.py','windows.spec','setup.iss']:
  with patch.object(build,'run_suites',side_effect=fixture),patch.object(build.subprocess,'run',side_effect=fail),patch.object(build.subprocess,'check_output',return_value='mock'):
   try:build.publish(a)
   except RuntimeError as err:assert str(err)==token
   else:raise AssertionError(token)
  assert build.digest(stage)==old
 out=base/'public';out.mkdir()
 def verify():build.verify(stage,out)
 verify()
 for f in ['install.log','resources/extra']:
  extra=stage/f;extra.write_text('extra');reject(verify);extra.unlink()
 m=build.read_manifest(stage)
 for k in ('tools','command','tests','results'):
  p=stage/'manifest.json';original=p.read_bytes()
  p.write_text(json.dumps({**m,k:None}),'utf8');reject(verify);p.write_bytes(original)
 for f in ('checks/run.log','resources/site/ui.js'):
  p=stage/f;original=p.read_bytes();p.write_text('tamper');reject(verify);p.write_bytes(original)
 # A valid old bundle, with real executable bytes, remains verifiable after a locked replacement.
 name='法环研习录-'+m['meta']['appVersion']+'-Windows-x64-安装包.exe'
 for k in build.assets:
  shutil.copyfile(a.assets/k,stage/k)
 (stage/'dist/RingDesk').mkdir(parents=True)
 for k in ['launcher.py','service.py','elden_loot.ico']:(stage/k).write_text('fixture')
 for p in [stage/name,out/name,out/'second.exe']:shutil.copyfile(shutil.which('node'),p)
 m.update(assetRoot=str(a.assets),assets=build.collect(stage,build.assets),generated=build.collect(stage,['launcher.py','service.py','elden_loot.ico','resources','dist/RingDesk']),installer={name:build.sha(out/name)},inventory=build.inventory(stage))
 m['tools'].update(pyinstaller='fixture',iscc='fixture',iscc_sha256=build.sha(Path(shutil.which('node'))))
 build.seal(stage,m);verify()
 folder=stage.with_name(stage.name+'-smoke');folder.mkdir()
 exe=base/'desk101public/dist/法环研习录.exe';exe.parent.mkdir(parents=True);exe.write_bytes(b'fixture')
 def smoke(token):
  for n,v in {'install.log':'install','uninstall.log':'uninstall','desktop.log':'Verified executable and site '+build.sha(exe)+' 1.01 installed site PASS '+token,'installed.log':'Clean profile smoke tests passed','remove.log':'Uninstall verified'}.items():
   (folder/n).write_text(v,'utf8')
  record=dict(installer=m['installer'],site=m['site'],suite=build.sha(build.root/'tests/installed.py'),result='PASS')
  (folder/'acceptance.json').write_text(json.dumps(record),'utf8')
  (folder/'acceptance47.json').write_text(json.dumps(build.receipt47(stage,m)),'utf8')
 smoke('first');attach=lambda:build.attach47(stage,out)
 pinned=base/'AI 项目'/'法环研习录.exe'
 pinned.parent.mkdir();pinned.write_bytes(b'previous')
 reject(lambda:build.sync_launchers(stage,out,pinned))
 assert pinned.read_bytes()==b'previous'
 attach();verify()
 build.sync_launchers(stage,out,pinned)
 assert pinned.read_bytes()==(out/'法环研习录.exe').read_bytes()==exe.read_bytes()
 exe.write_bytes(b'untested')
 reject(lambda:build.sync_launchers(stage,out,pinned))
 assert pinned.read_bytes()==b'fixture'
 exe.write_bytes(b'fixture')
 smoke('second');reject(verify);attach();verify()
 exe.write_bytes(b'changed');reject(verify);reject(attach);exe.write_bytes(b'fixture')
 proof=folder/'acceptance47.json';saved=proof.read_bytes();proof.write_bytes(b'{}');reject(verify);reject(attach);proof.write_bytes(saved);verify()
 before=build.sha(stage/'manifest.json')
 for case in ['tamper','failed','missing']:
  path=folder/'desktop.log'
  if case=='missing':path.unlink()
  else:path.write_text('1.01 installed site PASS changed' if case=='tamper' else 'failed','utf8')
  reject(attach)
  assert build.sha(stage/'manifest.json')==before
  smoke('second')
 verify()

 new=base/'incoming';new.mkdir()
 release=base/'release';release.mkdir()
 for n in [name,'second.exe']:
  shutil.copyfile(shutil.which('node'),release/n)
  with (release/n).open('ab') as f:f.write(b'new')
 if os.name=='nt':
  with (out/'second.exe').open('rb') as lock:
   try:build.switch(stage,new,base/'old',release,out,[name,'second.exe'])
   except PermissionError:pass
   else:raise AssertionError('locked output replaced')
 else:
  (release/'second.exe').unlink()
  try:build.switch(stage,new,base/'old',release,out,[name,'second.exe'])
  except FileNotFoundError:pass
  else:raise AssertionError('missing output accepted')
 assert not (release/name).exists() and build.sha(out/'second.exe')==build.sha(Path(shutil.which('node')))
 verify()
module=ast.parse((build.root/'elden_loot.py').read_text('utf-8-sig'))
schema=json.loads((build.root/'site/battle.json').read_bytes())['meta']['schemaVersion']
guards=[ast.literal_eval(n.comparators[0]) for n in ast.walk(module) if isinstance(n,ast.Compare) and isinstance(n.ops[0],ast.NotIn) and 'schemaVersion' in ast.unparse(n.left)]
assert len(guards)==1 and {32,33,schema}.issubset(guards[0]),guards
print('Gate, identity, tamper and executable rollback PASS')
