"""法环研习录：Windows 启动窗口。地图和存档判定由 elden_loot.py 提供。"""

import json
import os
from pathlib import Path
import queue
import re
import shutil
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import urllib.request
import webbrowser


APP_HOME = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "EldenLoot"
SCRIPT = APP_HOME / "RingDesk" / "elden_loot.py"
READY = APP_HOME / "loot_checker_data" / "ready.json"
SOURCE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)) / "elden_loot.py"
CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
SOURCE_COMMIT = "48f42e570ada1dd28717d7ce56aaeb92ee14521b"


def installed_python():
    """Use the user's Python for setup; a frozen exe cannot create the venv."""
    candidates = [[path] for name in ("python", "python3.12", "python3.11")
                  if (path := shutil.which(name))]
    if launcher := shutil.which("py"):
        candidates += [[launcher, "-3.12"], [launcher, "-3.11"]]
    for candidate in candidates:
        try:
            p = subprocess.run(
                [*candidate, "-c", "import sys, tkinter, pip; print(sys.version_info[:2] in ((3,11),(3,12)) and sys.maxsize > 2**32)"],
                capture_output=True, text=True, timeout=8,
                creationflags=CREATE_NO_WINDOW,
            )
            if p.returncode == 0 and p.stdout.strip() == "True":
                return candidate
        except (OSError, subprocess.TimeoutExpired):
            continue
    return None


def suggested_game():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
            steam = Path(winreg.QueryValueEx(key, "SteamPath")[0])
        game = steam / "steamapps" / "common" / "ELDEN RING" / "Game"
        if (game / "eldenring.exe").is_file() and (game / "regulation.bin").is_file():
            return str(game)
    except (OSError, ImportError):
        pass
    return ""


def suggested_save():
    base = Path(os.environ.get("APPDATA", "")) / "EldenRing"
    saves = list(base.glob("*/ER0000.sl2")) if base.is_dir() else []
    return str(max(saves, key=lambda p: p.stat().st_mtime)) if saves else ""


class App:
    def __init__(self, root):
        self.root = root
        self.events = queue.Queue()
        self.process = None
        self.mode = None
        self.python = None
        self.game = tk.StringVar(value=suggested_game())
        self.save = tk.StringVar(value=suggested_save())
        self.status = tk.StringVar(value="正在检查环境……")
        self.summary = tk.StringVar(value="")

        root.title("法环研习录 · 图鉴与配装 · 1.01")
        root.geometry("950x680")
        root.minsize(730, 540)
        root.configure(bg="#1c211e")
        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("TFrame", background="#1c211e")
        style.configure("TLabel", background="#1c211e", foreground="#eee9dc", font=("Microsoft YaHei UI", 10))
        style.configure("Title.TLabel", font=("Microsoft YaHei UI", 21, "bold"), foreground="#e6c47e")
        style.configure("Hint.TLabel", foreground="#b9c3b6", font=("Microsoft YaHei UI", 9))
        style.configure("TButton", font=("Microsoft YaHei UI", 10), padding=(10, 7))
        style.configure("TEntry", fieldbackground="#f4f1e9", foreground="#171a16", padding=5)

        body = ttk.Frame(root, padding=22)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="法环研习录", style="Title.TLabel").pack(anchor="w")
        ttk.Label(body, text="启动后自动打开物品图鉴。配装无需存档，交界地拾遗模块沿用本机高清地图。", style="Hint.TLabel").pack(anchor="w", pady=(2, 18))

        self._path_row(body, "游戏 Game 文件夹", self.game, True)
        self._path_row(body, "存档或备份文件", self.save, False)

        actions = ttk.Frame(body)
        actions.pack(fill="x", pady=(15, 10))
        self.setup_btn = ttk.Button(actions, text="更新存档点位库", command=self.start_setup)
        self.setup_btn.pack(side="left", padx=(0, 8))
        self.scan_btn = ttk.Button(actions, text="存档查漏", command=self.start_check)
        self.scan_btn.pack(side="left", padx=(0, 8))
        self.guide_btn=ttk.Button(actions,text="打开研习录",command=lambda:self.start_check(True))
        self.guide_btn.pack(side="left",padx=(0,8))
        self.set_initial=True
        self.home_url=None
        self.reopen=ttk.Button(actions,text="返回主页",command=lambda:webbrowser.open(self.home_url+"book/"))
        self.reopen.pack(side="left",padx=(0,8))
        self.reopen.configure(state="disabled")
        self.stop_btn = ttk.Button(actions, text="停止本地服务", command=self.stop_process)
        self.stop_btn.pack(side="left")

        ttk.Label(body, textvariable=self.status).pack(anchor="w", pady=(4, 2))
        ttk.Label(body, textvariable=self.summary, style="Hint.TLabel", wraplength=790).pack(anchor="w", pady=(0, 8))
        ttk.Label(body, text="运行记录", style="Hint.TLabel").pack(anchor="w")
        self.log = scrolledtext.ScrolledText(body, height=8, wrap="word", bg="#111612", fg="#d9e4d3",
                                             insertbackground="white", font=("Consolas", 9), relief="flat")
        self.log.pack(fill="both", expand=True, pady=(4, 10))
        self.log.configure(state="disabled")
        ttk.Label(body, text="白：未拾取（含未到达地区）　绿：已拾取　金：无法独立判断。只覆盖能定位并关联事件标记的固定拾取点。",
                  style="Hint.TLabel", wraplength=790).pack(anchor="w")

        self.eng=False
        self.captions=[]
        def labels(widget):
            for child in widget.winfo_children():
                if isinstance(child,(ttk.Label,ttk.Button)) and not child.cget('textvariable'):
                    self.captions.append((child,child.cget('text')))
                labels(child)
        labels(body)
        self.langbtn=ttk.Button(body,text='English',command=self.toggle_language)
        self.langbtn.place(relx=1.0,y=0,anchor='ne')
        self.root.after(350,self.translate_status)

        self.set_buttons()
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(100, self.poll)
        threading.Thread(target=self.check_environment, daemon=True).start()

    def toggle_language(self):
        self.eng=not self.eng
        self.langbtn.configure(text='简体中文' if self.eng else 'English')
        self.root.title('Elden Ring Compendium 1.01' if self.eng else '法环研习录 1.01')
        words={'法环研习录':'Elden Ring Compendium','游戏 Game 文件夹':'Game folder','存档或备份文件':'Save or backup','浏览…':'Browse…','更新存档点位库':'Refresh pickups','存档查漏':'Check save','打开研习录':'Open compendium','返回主页':'Home','停止本地服务':'Stop service','运行记录':'Activity log'}
        for child,t in self.captions:
            en=words.get(t,t)
            if t.startswith(('启动后','内置图鉴')):en='Offline compendium, builds and maps. Select a save for loot checks. Use the language button on the web page separately.'
            if t.startswith('白：'):en='White: uncollected. Green: collected. Gold: unknown. Only mapped fixed pickups are included.'
            child.configure(text=en if self.eng else t)
        if not self.eng and hasattr(self,'last_zh'):self.status.set(self.last_zh)

    def translate_status(self):
        t=self.status.get()
        if self.eng and re.search('[一-龥]',t):
            self.last_zh=t
            self.status.set(('Local service: '+self.home_url+'book/   Keep this window open.') if self.home_url and t.startswith('主页') else ('Service stopped.' if '停止' in t else 'See activity log for details.' if any(v in t for v in ['失败','未找到']) else 'Checking local data…' if '正在' in t else 'Ready. Open the compendium or choose a save.'))
        self.root.after(350,self.translate_status)


    def _path_row(self, parent, label, value, directory):
        ttk.Label(parent, text=label).pack(anchor="w", pady=(0, 4))
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=(0, 11))
        ttk.Entry(row, textvariable=value).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="浏览…", command=lambda: self.choose(value, directory)).pack(side="left", padx=(8, 0))

    def choose(self, target, directory):
        if directory:
            path = filedialog.askdirectory(title="选择含 eldenring.exe 和 regulation.bin 的 Game 文件夹")
        else:
            path = filedialog.askopenfilename(title="选择 ER0000.sl2 或备份", filetypes=[("Elden Ring 存档", "*.sl2 *.bak"), ("所有文件", "*.*")])
        if path:
            target.set(path)

    def check_environment(self):
        self.python = installed_python()
        self.events.put(("environment", self.python))

    def append_log(self, line):
        self.log.configure(state="normal")
        self.log.insert("end", line.rstrip() + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def ready(self):
        try:
            obj = json.loads(READY.read_text(encoding="utf-8"))
            return obj.get("commit") == SOURCE_COMMIT and obj.get("markers", 0) > 0
        except (OSError, ValueError):
            return False

    def set_buttons(self):
        running = self.process is not None and self.process.poll() is None
        self.setup_btn.configure(state="disabled" if running or not self.python else "normal")
        self.guide_btn.configure(state="disabled" if running or not self.python else "normal")
        self.scan_btn.configure(state="disabled" if running or not self.python or not self.ready() else "normal")
        self.stop_btn.configure(state="normal" if running and self.mode == "check" else "disabled")

    def start_setup(self):
        game = Path(self.game.get().strip())
        if not (game / "eldenring.exe").is_file() or not (game / "regulation.bin").is_file():
            messagebox.showerror("游戏目录不正确", "请选择同时含 eldenring.exe 和 regulation.bin 的 Game 文件夹。")
            return
        if not self.python:
            messagebox.showerror("缺少 Python", "首次初始化需要 64 位 Python 3.11 或 3.12，且保留 pip 和 tkinter。")
            return
        self.start_process("setup", [*self.python, "-u", str(SCRIPT), "setup", str(game)])
        self.status.set("正在下载固定提交的源码并从本机游戏生成地图；首次运行可能需要几分钟。")

    def start_check(self,guide=False):
        save = Path(self.save.get().strip())
        if guide:
            self.start_process("check",[*self.python,"-u",str(SCRIPT),"guide",str(save)])
            return
        if not save.is_file():
            messagebox.showerror("找不到存档", "请选择 ER0000.sl2 或它的备份副本。")
            return
        if not self.ready():
            messagebox.showerror("尚未初始化", "请先点击‘更新存档点位库’。")
            return
        self.start_process("check", [*self.python, "-u", str(SCRIPT), "check", str(save)])
        self.status.set("正在检查存档并打开本机地图……")

    def start_process(self, mode, cmd):
        if self.process and self.process.poll() is None:
            messagebox.showinfo("任务仍在运行", "请先等待初始化完成，或停止现有本地服务。")
            return
        SCRIPT.parent.mkdir(parents=True, exist_ok=True)
        try:
            shutil.copytree(SOURCE.parent / "site", SCRIPT.parent / "site", dirs_exist_ok=True)
            shutil.copytree(SOURCE.parent/"atlasUI",APP_HOME/"atlas",dirs_exist_ok=True)
            shutil.copyfile(SOURCE, SCRIPT)
        except OSError as exc:
            messagebox.showerror("地图界面更新失败", str(exc))
            return
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        try:
            self.process = subprocess.Popen(cmd, cwd=APP_HOME, env=env,
                                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                            text=True, encoding="utf-8", errors="replace",
                                            bufsize=1, creationflags=CREATE_NO_WINDOW)
        except OSError as exc:
            messagebox.showerror("启动失败", str(exc))
            self.process = None
            return
        self.summary.set("")
        self.mode = mode
        self.append_log("\n━━ " + ("初始化地图" if mode == "setup" else "打开研习录" if "guide" in cmd else "检查存档") + " ━━")
        self.set_buttons()
        threading.Thread(target=self.read_output, args=(self.process, mode), daemon=True).start()

    def read_output(self, process, mode):
        try:
            for line in process.stdout:
                self.events.put(("log", line.rstrip()))
                match = re.search(r"http://127\.0\.0\.1:\d+/", line)
                if match:
                    self.events.put(("map_url", match.group(0)))
            code = process.wait()
            self.events.put(("finished", (mode, code)))
        except Exception as exc:
            self.events.put(("log", "读取运行记录失败：" + str(exc)))

    def fetch_summary(self, url):
        try:
            with urllib.request.urlopen(url + "scan", timeout=30) as r:
                data = json.load(r)
            from collections import Counter
            lines = []
            for p in data["profiles"]:
                counts = Counter(p["states"])
                lines.append(f"槽 {p['slot']} · {p['name']} Lv.{p['level']}：未拾取 {counts['未拾取']} · 已拾取 {counts['已拾取']} · 未知 {counts['未知']}")
                if p["error"]:
                    lines.append(p["error"])
            self.events.put(("summary", "　｜　".join(lines)))
        except Exception as exc:
            self.events.put(("summary", "地图已启动；请在浏览器查看存档解析结果。"))
            self.events.put(("log", "读取概览失败：" + str(exc)))

    def poll(self):
        try:
            while True:
                kind, value = self.events.get_nowait()
                if kind == "environment":
                    if value and self.set_initial:
                        self.set_initial=False
                        self.root.after(100,lambda:self.start_check(True))
                    if value:
                        self.status.set("已找到 Python；" + ("地图已初始化，可直接检查存档。" if self.ready() else "请先初始化地图。"))
                    else:
                        self.status.set("未找到 64 位 Python 3.11/3.12（含 pip、tkinter）。安装后重开应用。")
                    self.set_buttons()
                elif kind == "log":
                    self.append_log(value)
                elif kind == "map_url":
                    self.home_url=value
                    self.reopen.configure(state="normal")
                    self.status.set("主页 " + value + "book/　请保持窗口运行。可在配装或存档查漏页切换存档。")
                    if self.process and "guide" not in self.process.args: threading.Thread(target=self.fetch_summary, args=(value,), daemon=True).start()
                elif kind == "summary":
                    self.summary.set(value)
                elif kind == "finished":
                    self.reopen.configure(state="disabled")
                    mode, code = value
                    self.process = None
                    self.mode = None
                    if mode == "setup":
                        self.status.set("初始化成功，可以检查存档。" if code == 0 and self.ready() else "初始化失败；查看运行记录中的错误。")
                    elif code != 0:
                        self.status.set("本地服务已停止；如未成功打开，请查看运行记录。")
                    else:
                        self.status.set("本地服务已停止。")
                    self.set_buttons()
        except queue.Empty:
            pass
        self.root.after(100, self.poll)

    def stop_process(self):
        if self.process and self.process.poll() is None and self.mode == "check":
            self.process.terminate()
            self.status.set("正在停止本机本地服务……")

    def close(self):
        if self.process and self.process.poll() is None and self.mode == "check":
            self.process.terminate()
        self.root.destroy()


def main():
    root = tk.Tk()
    if "--verify" in sys.argv:
        root.withdraw()
        app = App(root)
        app.verifier = None
        def check(guide):
            app.start_process("check",[*app.python,"-X","utf8",str(SCRIPT),"selftest"])
            app.verifier=app.process
        app.start_check=check
        def finish():
            if app.verifier is None or app.verifier.poll() is None:
                root.after(100,finish)
                return
            root.destroy()
        root.after(100,finish)
        root.after(30000,root.destroy)
        root.mainloop()
        sys.exit(0 if app.verifier and app.verifier.poll()==0 else 1)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()

