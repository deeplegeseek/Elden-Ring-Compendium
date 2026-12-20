import json
from pathlib import Path
base=Path('history/base30')
for name in ['app.py','make.py','setup.iss','使用说明.txt']:
 dest=Path(name) if name=='app.py' else Path('安装包工程',name)
 s=(base/name).read_text('utf-8-sig').replace('2.7','2.8')
 if name=='app.py':
  s=s.replace('        self.set_buttons()\n        root.protocol',Path('launcher30.txt').read_text('utf-8-sig')+'        self.set_buttons()\n        root.protocol').replace('    def _path_row',Path('method30.txt').read_text('utf-8-sig')+'    def _path_row').replace('850x650','950x680')
  assert 'self.langbtn=ttk.Button' in s
 if name=='setup.iss':s=s.replace('[Tasks]','Name: "en"; MessagesFile: "compiler:Default.isl"\n[Tasks]').replace('Description: "创建桌面快捷方式"', 'Description: "{cm:CreateDesktopIcon}"')
 if name=='使用说明.txt':
  s+='\n2.8 在图鉴中增加数值筛选与大卢恩试算。点击顶部 English 切换网页。启动窗口单独切换。游戏内说明使用本机双语文本，部分社区原文、核查笔记与日志保留原语言。\n\nElden Ring Compendium 2.8 · Windows x64\nLaunch from Start. Keep the launcher open. Use English in the top bar of the compendium or the map. The launcher has a separate language control. No Python required for ordinary use. To scan loot, select a copy of ER0000.sl2. User progress is stored in the browser. Some community notes and diagnostics retain their source language. Figures marked partial or unverified are estimates. This build is unsigned.\n'
 dest.write_text(s,'utf-8-sig')

