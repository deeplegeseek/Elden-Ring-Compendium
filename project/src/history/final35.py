from pathlib import Path
import re,shutil
def read(f):return Path(f).read_text('utf-8-sig')
def put(f,s):Path(f).write_text(s,'utf-8-sig')
s=read('site/ui.js').replace('prepare();const next=', 'prepare();startup35();const next=')
s=s.replace("const f=data['desk.combat2']","const f=data['desk.combat2']").replace("if(!book[s.weapon]?.w||!Number.isInteger(s.reps)","if(!['weapon','spell','skill','events'].includes(s.kind)||!book[s.weapon]?.w||!Number.isInteger(s.reps)")
s+="""
function startup35(){
 const key='desk.combat2'
 try{
  const raw=localStorage.getItem(key)
  if(raw==null)return
  const doc={...B.meta,state:{'desk.b':JSON.stringify(b),[key]:raw}}
  validate32(doc)
  localStorage.setItem(key,doc.state[key])
 }catch{
  try{localStorage.setItem('desk.invalid35',localStorage.getItem(key)||'')}catch{}
  F={target:2179,cycle:1,bless:0,spell:'G4000',cast:'W33000000',up:0,mode:'weapon',part:0,count:1,move:'',gap:1,stat:10}
  toast(tx30('旧战斗设置无法验证，已使用默认值','Invalid combat state. Defaults restored.'))
 }
}
"""
put('site/ui.js',s)
s=read('site/battle.js').replace("if(!f||typeof f!=='object'||","if(!f||typeof f!=='object'||!Number.isFinite(f.gap)||f.gap<=0||!Number.isInteger(f.part)||f.part<0||!Number.isInteger(f.bless)||B.bless[f.bless]==null||!Number.isInteger(f.up)||f.up<0||(f.steps31!=null&&!Array.isArray(f.steps31))||")
s=s.replace("if(!group)return ''\n const move=available", "if(!group)return ''\n const move=available")
s=s.replace("t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3>'","t('组合时间轴 · 参数估算','Timeline · parameter estimate')+'</h3>'")
s=s.replace("+'</h3><p class=\"gold\">'+t('异常衰减 '","+'</h3><p class=\"gold\">'+t('最后结算记录 ','Last resolved record ')+esc(e.record35||e.id)+' · '+t('异常衰减 '")
s=s.replace("if(!e.phase29?.[0].includes('共享')||remaining==null)return e","if(!e.phase29?.[0].includes('共享')||remaining==null)return e")
s=s.replace("if(+e.id===47100038)msg+=", "if(+e.id===47100038)msg+=")
put('site/battle.js',s)
s=re.sub(r"'C:/Users/[^']+/法环研习录源码/([^']+)'",r"str(Path(SPECPATH)/'\1')",read('desk.spec'))
put('desk.spec',"from pathlib import Path\n"+s if 'from pathlib import Path' not in s else s)
s=read('安装包工程/make.py').replace("stage=work/'release26'","stage=Path(os.environ.get('RING_STAGE',work/'release26')).resolve()").replace("shutil.copyfile(work/'zh643.isl',dist/'ChineseSimplified.isl')","assert (dist/'ChineseSimplified.isl').is_file()")
put('安装包工程/make.py',s)
s=read('安装包工程/windows.spec').replace("root=Path(SPECPATH).parents[2]/'work/release26'","import os\nroot=Path(os.environ.get('RING_STAGE',Path(SPECPATH).parents[2]/'work/release26')).resolve()")
put('安装包工程/windows.spec',s)
s=read('安装包工程/setup.iss').replace('[Setup]','#endif\n[Setup]')
put('安装包工程/setup.iss','#ifndef PackageRoot\n'+s)
s=read('../../work/test_full32.py').replace('3.2.0','3.3.0').replace("includes('3.2')","includes('3.3')").replace("sys.path.insert(0,'work/browserlib')","").replace("stage=Path('work/release26').resolve()","stage=Path(os.environ['RING_STAGE']).resolve()").replace("Path('outputs')","Path(__file__).resolve().parents[2]").replace("next(Path('work').glob('save25_*.sl2')).resolve()","Path(os.environ['RING_TEST_SAVE']).resolve()")
s=s.replace("exec(Path('work/migrate.py').read_text('utf8'))",'\n    '.join(read('../../work/migrate.py').splitlines()))
s=s.replace("if not target.exists():","if 'remove' in sys.argv and not target.exists():sys.exit('Test installation missing')\nif not target.exists():")
s=s.replace("fight();if(!app.textContent.includes('整场试算'))throw Error('phase')","fight();if(id==='52300396'?!!bars34(target()):!app.textContent.includes('整场试算'))throw Error('phase')")
put('tests/installed.py',s)

