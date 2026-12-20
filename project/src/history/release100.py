from pathlib import Path
import shutil,json
base=Path("history/base100")
if not base.exists():
 for p in Path("history/base51").rglob("*"):
  if p.is_file():
   f=p.relative_to("history/base51").as_posix().replace("desktop318","desktop319")
   (base/f).parent.mkdir(parents=True,exist_ok=True)
   shutil.copyfile(f,base/f)
for p in base.rglob("*"):
 if not p.is_file():continue
 f=p.relative_to(base).as_posix().replace('desktop319','desktop100')
 s=p.read_text('utf-8-sig')
 if f.endswith('.json'):
  d=json.loads(s);assert d['meta']['appVersion']=='3.19.0'
  d['meta']['appVersion']='1.0.0'
  s=json.dumps(d,ensure_ascii=False,separators=(',',':'))
 else:
  s=s.replace('3.19','1.0').replace('desktop319','desktop100').replace('desk319','desk100').replace('release319','release100')
 if f=='site/ui.js':
  s=s.replace("'3.18.0','1.0.0'","'3.18.0','3.19.0','1.0.0'").replace("if(f&&Number(doc.appVersion","if(f&&doc.appVersion.startsWith('3.')&&Number(doc.appVersion")
 if f=='build.py':
  s=s.replace("'history/desktop100.py'","'history/desktop319.py','history/desktop100.py','history/base100','history/release100.py'",1)
 if f=='tests/run.py':
  s=s.replace('3.5–1.0','3.5–3.19').replace(' for(let n=5;n<=19;n++){',""" const fresh=snapshot32()
 check(fresh.appVersion==='1.0.0','release version')
 const cf=JSON.parse(fresh.state['desk.combat2']);delete cf.whole44;fresh.state['desk.combat2']=JSON.stringify(cf)
 check(validate32(fresh)['desk.combat2'].whole44!==false,'1.0 is newer than 3.16')
 for(let n=5;n<=19;n++){""")
 if f=='tests/installed.py':s=s.replace('3.15-1.0','3.15-3.19')
 if f=='BUILD.md':s=s.replace('history/base51 保存 3.18','history/base100 保存 3.19').replace('history/upgrade51.py','history/release100.py')
 if f.endswith('使用说明.txt'):s=s.replace('3.17、3.18','3.17、3.18、3.19').replace('“争议复核”','“参数与核验”')
 Path(f).write_text(s,encoding='utf8')

