import json, hashlib, urllib.request, concurrent.futures
from pathlib import Path
p=Path('history/defs27');p.mkdir(exist_ok=True)
s=json.loads(Path('history/smith.json').read_bytes())
def get(r):
 f=p/Path(r['path']).name
 for _ in range(3):
  try:
   v=f.read_bytes() if f.exists() else urllib.request.urlopen('https://raw.githubusercontent.com/vawser/Smithbox/'+s['sha']+'/'+r['path'],timeout=16).read()
   assert hashlib.sha1(b'blob '+str(len(v)).encode()+b'\0'+v).hexdigest()==r['sha']
   f.write_bytes(v);return
  except Exception as e:err=e
 print(f,err)
names={f.name for folder in ['defs','cache'] for f in Path(folder).glob('*.xml')}|{'AttackElementCorrectParam.xml','MagicParam.xml','SpEffect.xml'}
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,[x for x in s['tree'] if '/PARAM/ER/Defs/' in x['path'] and Path(x['path']).name in names]))
print(len(list(p.glob('*'))))

