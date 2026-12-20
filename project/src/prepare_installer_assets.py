from pathlib import Path
import os,re,zipfile,json,shutil,hashlib
base=Path(__file__).resolve().parent
dist=base/'安装包工程'
dist.mkdir(exist_ok=True)
stage=base.parents[1]/'work'/'release26'
stage.mkdir(exist_ok=True)
data=stage/'resources';data.mkdir(exist_ok=True)
src=Path(os.environ['LOCALAPPDATA'])/'EldenLoot'
atlas=src/'atlas'
eng=src/'loot_checker_data/engine'
def copy(p,to):
 assert p.is_file() and p.suffix.lower() in ('.html','.css','.js','.woff2','.json','.txt','.py')
 assert os.environ['USERNAME'].lower().encode('utf8') not in p.read_bytes().lower(),p
 to.parent.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(p,to)
for name in ['index.html','battle.js','battle.json','data.json','link.js','logic.js','ui.css','ui.js']:
 copy(base/'site'/name,data/'site'/name)
for name in ['index.html','coords.json','viewer.js',*['app/'+i for i in ['engine.js','frame.css','icons.woff2','layout.css','layout.js','mapA.js','mapB.js','mapC.js','mapD.js','maps.js','offline.css','offline.js','style.css']]]:
 p=base/'atlasUI'/name
 copy(p if p.is_file() else atlas/name,data/'atlas'/name)
for n in ['eventflag_bst.txt','items.json']:copy(eng/'data'/n,data/'markers'/n)
assert len(json.loads((data/'markers/items.json').read_bytes())['markers'])==3347
copy(eng/'tools/er_save.py',stage/'er_save.py')
copy(base/'elden_loot.py',data/'refresh.py')
raw=stage/'atlas.pack'
with zipfile.ZipFile(raw,'w',compression=zipfile.ZIP_STORED) as z:
 for folder in ['tiles','assets']:
  files=sorted(p for p in (atlas/folder).rglob('*') if p.is_file())
  assert len(files)=={'tiles':21844,'assets':627}[folder]
  for f in files:
   key=f.relative_to(atlas).as_posix()
   if folder=='tiles':assert re.fullmatch(r'tiles/[ABCD]/[0-6]/[0-9]+/[0-9]+\.png',key),key
   else:assert f.suffix.lower() in {'.jpg','.jpeg','.png','.svg','.woff2'} and os.environ['USERNAME'].lower() not in key.lower()
   z.writestr(zipfile.ZipInfo(key),f.read_bytes())
with zipfile.ZipFile(raw) as z:
 assert z.testzip() is None
 print(len(z.namelist()),raw.stat().st_size)
