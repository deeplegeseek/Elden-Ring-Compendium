from pathlib import Path
import re,urllib.request as u,json,concurrent.futures as cf,sys
d=Path('history');d.mkdir(exist_ok=True)
def get(p):
 n,url=p
 dest=d/n
 if dest.exists():return
 for _ in range(2):
  try:
   with u.urlopen(u.Request(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/132.0.0.0 Safari/537.36'}),timeout=16) as r:
    data=r.read()
    dest.write_bytes(data);print(n,len(data));return
  except Exception as e:err=e
 print(n,str(err)[:80])
def fetch(pairs):
 with cf.ThreadPoolExecutor(5) as t:list(t.map(get,pairs))
base='https://raw.githubusercontent.com/AtomechLLC/game-animation-library/main/'
fetch([('import.py',base+'tools/frame_data/import_er_game.py'),('katana.json',base+'frame-data/models/elden-ring/moves/katana.json'),('erdbtree.json','https://api.github.com/repos/EldenRingDatabase/erdb/git/trees/master?recursive=1'),('ertags.json','https://api.github.com/repos/EldenRingDatabase/erdb/releases?per_page=100'),('commits.json','https://api.github.com/repos/ThomasJClark/elden-ring-weapon-calculator/commits?path=public&per_page=100')])
