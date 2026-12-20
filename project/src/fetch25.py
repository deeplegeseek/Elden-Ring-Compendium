import json,hashlib,concurrent.futures,urllib.request,urllib.parse
from pathlib import Path
root=Path('history/diffs25');root.mkdir(exist_ok=True)
s=json.load(open('history/smith.json',encoding='utf8'))
def fetch(r):
 f=root/Path(r['path']).name
 for t in range(3):
  try:
   data=f.read_bytes() if f.exists() else urllib.request.urlopen('https://raw.githubusercontent.com/vawser/Smithbox/'+s['sha']+'/'+urllib.parse.quote(r['path']),timeout=30).read()
   assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==r['sha']
   f.write_bytes(data);return
  except Exception as ex:print(f,ex)
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(fetch,[r for r in s['tree'] if 'ER/Upgrader Diffs/' in r['path']]))
print(len(list(root.glob('*.json'))))
