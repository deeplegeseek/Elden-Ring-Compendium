from pathlib import Path
import shutil
s=Path('../双模式源码')
a=(s/'app.py').read_text('utf8').replace('交界地拾遗志','法环研习录').replace('高清双模式 · 2026.12','图鉴与配装 · 1.0').replace('全图攻略可手动记录进度，存档查漏按角色标出白点。两种模式共用高清底图。','启动后自动打开物品图鉴。配装无需存档，交界地拾遗模块沿用本机高清地图。')
a=a.replace('APP_HOME / "elden_loot.py"','APP_HOME / "RingDesk" / "elden_loot.py"').replace('APP_HOME.mkdir','SCRIPT.parent.mkdir').replace('SOURCE.parent / "web", APP_HOME / "atlas"','SOURCE.parent / "site", SCRIPT.parent / "site"').replace('text="全图攻略"','text="打开研习录"').replace('地图服务','本地服务')
a=a.replace('self.set_initial=True','self.set_initial=True').replace('if kind == "environment":','if kind == "environment":\n                    if value and self.set_initial:\n                        self.set_initial=False\n                        self.root.after(100,lambda:self.start_check(True))')
Path('app.py').write_text(a,'utf8')
a=(s/'elden_loot.py').read_text('utf8').replace('ROOT = Path(__file__).resolve().parent','SITE=Path(__file__).resolve().parent/"site"\nROOT=Path(os.environ["LOCALAPPDATA"])/"EldenLoot"')
a=a.replace('url+("" if guide else "loot")','url+("book/" if guide else "loot")')
a=a.replace('if route == "/loot":','''if route in ("/book","/book/","/book/index.html","/book/ui.js","/book/logic.js","/book/ui.css","/book/data.json","/book/link.js"):
                name=route.split("/")[-1] if route not in ("/book","/book/") else "index.html"
                self.send_bytes(200,(SITE/name).read_bytes(),{".html":"text/html; charset=utf-8",".js":"text/javascript",".json":"application/json",".css":"text/css"}[Path(name).suffix])
            elif route == "/loot":''')
a=a.replace('self.send_bytes(200, page,','self.send_bytes(200, page.replace(b"</body>",b\'<script src="/book/link.js"></script></body>\'),')
a=a.replace('self.send_bytes(200,f.read_bytes(),mime,','data=f.read_bytes()\n                    if f.name=="index.html": data=data.replace(b"</body>",b\'<script src="/book/link.js"></script></body>\')\n                    self.send_bytes(200,data,mime,')
Path('elden_loot.py').write_text(a,'utf8')
shutil.copyfile(s/'elden_loot.ico','elden_loot.ico')
a=Path('../../work/modern.spec').read_text('utf8').replace('双模式源码','法环研习录源码').replace('/web\', \'web','/site\', \'site').replace('交界地拾遗志','法环研习录')
Path('desk.spec').write_text(a,'utf8')
