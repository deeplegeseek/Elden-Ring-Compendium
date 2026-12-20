from pathlib import Path
import shutil,sys,os
base=Path(__file__).resolve().parents[1]
dist=base/'安装包工程'
work=base.parents[1]/'work'
stage=Path(os.environ.get('RING_STAGE',work/'release314')).resolve()
def emit(name,s):
 compile(s,name,'exec')
 (stage/name).write_text(s,'utf8')
def splice(s,left,right,new):
 i=s.index(left);j=s.index(right,i+len(left))
 return s[:i]+new+s[j:]
s=(base/'app.py').read_text('utf-8-sig')
s=splice(s,'APP_HOME =','CREATE_NO_WINDOW =','''APP_HOME = Path(sys.executable).resolve().parent
SCRIPT = APP_HOME / "resources" / "refresh.py"
SERVICE = APP_HOME / "RingDeskService.exe"
''')
s=s.replace('图鉴与配装 · 3.14','图鉴与配装 · 3.14 安装版').replace('启动后自动打开物品图鉴。配装无需存档，交界地拾遗模块沿用本机高清地图。','内置图鉴、配装、四层高清地图与存档查漏。仅重新提取点位时需要选择游戏目录。').replace('游戏 Game 文件夹','游戏目录（可选）').replace('更新存档点位库','重新提取点位')
s=s.replace('self.python = installed_python()','self.python = [str(SERVICE)] if SERVICE.is_file() else None')
s=splice(s,'    def ready(self):','    def set_buttons','''    def ready(self):
        return (APP_HOME / "resources/markers/items.json").is_file() and (APP_HOME / "atlas.pack").is_file()

''')
s=s.replace('if not self.python:\n            messagebox.showerror("缺少 Python", "首次初始化需要 64 位 Python 3.11 或 3.12，且保留 pip 和 tkinter。")','external = installed_python()\n        if not external:\n            messagebox.showinfo("可选更新", "已内置 3,347 个点位，日常使用无需 Python。仅重新提取时需 64 位 Python 3.11 或 3.12（含 pip、tkinter），并能访问 GitHub 和 PyPI。")')
s=s.replace('[*self.python, "-u", str(SCRIPT), "setup"','[*external, "-u", str(SCRIPT), "setup"').replace('[*self.python,"-u",str(SCRIPT),"guide"','[*self.python,"guide"').replace('[*self.python, "-u", str(SCRIPT), "check"','[*self.python, "check"').replace('[*app.python,"-X","utf8",str(SCRIPT),"selftest"]','[*app.python,"selftest"]')
s=splice(s,'        SCRIPT.parent.mkdir','        env = dict(os.environ)','')
s=s.replace('env["PYTHONUTF8"] = "1"','env["PYTHONUTF8"] = "1"\n        env["PYINSTALLER_RESET_ENVIRONMENT"]="1"')
s=s.replace('已找到 Python；','内置运行环境已就绪。').replace('未找到 64 位 Python 3.11/3.12（含 pip、tkinter）。安装后重开应用。','未找到内置服务，请重新安装。').replace('请先初始化地图。','资源缺失，请重新安装。')
s=s.replace('self.events.put(("finished", (mode, code)))','self.events.put(("finished", (mode, code)))')
emit('launcher.py',s)
s=(base/'elden_loot.py').read_text('utf-8-sig')
s=s.replace('SITE=Path(__file__).resolve().parent/"site"','''if sys.stdout is not None:
    sys.stdout.reconfigure(encoding='utf-8',line_buffering=True)
    sys.stderr.reconfigure(encoding='utf-8',line_buffering=True)
INSTALL=Path(sys.executable).resolve().parent
SITE=INSTALL/"resources/site"''')
s=s.replace("atlas=(ROOT/'atlas').resolve()", """atlas=(INSTALL/'resources/atlas').resolve()
    archive=zipfile.ZipFile(INSTALL/'atlas.pack')
    pointdir=INSTALL/'resources/markers'
    try:
        if load_json(READY).get('commit')==COMMIT and (ENGINE/'data/items.json').is_file() and (ENGINE/'data/eventflag_bst.txt').is_file():
            pointdir=ENGINE/'data'
    except (OSError,ValueError,AttributeError):
        pass""")
s=splice(s,'        if not READY.exists()', '        tr=load_json', '''        import er_save as er
        markers=load_json(pointdir/"items.json")["markers"]
''')
s=s.replace('er.load_flag_groups(ENGINE/"data/eventflag_bst.txt")','er.load_flag_groups(pointdir/"eventflag_bst.txt")')
s=s.replace('            elif route == "/__health":','''            elif route.startswith(("/tiles/","/assets/")):
                try:
                    data=archive.read(route[1:])
                except KeyError:
                    return self.send_error(404)
                mime={".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg",".svg":"image/svg+xml",".woff2":"font/woff2"}[Path(route).suffix.lower()]
                self.send_bytes(200,data,mime,"private, max-age=86400")
            elif route == "/__health":''')
s=s.replace('except (BrokenPipeError, ConnectionResetError):','except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):')
s=s.replace('        threading.Timer(0.4, functools.partial(webbrowser.open, url+', '        if os.environ.get("RINGDESK_TEST_NO_BROWSER")!="1": threading.Timer(0.4, functools.partial(webbrowser.open, url+')
s=s.replace('choices=["setup", "check", "guide", "selftest"]','choices=["check", "guide", "selftest"]')
emit('service.py',s)
shutil.copyfile(base/'elden_loot.ico',stage/'elden_loot.ico')
assert (dist/'ChineseSimplified.isl').is_file()
lic=Path(sys.base_prefix)/'LICENSE.txt'
if lic.exists(): shutil.copyfile(lic,stage/'resources/Python-LICENSE.txt')

