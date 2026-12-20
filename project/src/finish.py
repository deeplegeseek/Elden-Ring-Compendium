from pathlib import Path
p=Path('app.py')
s=p.read_text('utf8').replace('import urllib.request','import urllib.request\nimport webbrowser')
s=s.replace('self.set_initial=True','''self.set_initial=True
        self.home_url=None
        self.reopen=ttk.Button(actions,text="返回主页",command=lambda:webbrowser.open(self.home_url+"book/"))
        self.reopen.pack(side="left",padx=(0,8))
        self.reopen.configure(state="disabled")''')
s=s.replace('elif kind == "map_url":','''elif kind == "map_url":
                    self.home_url=value
                    self.reopen.configure(state="normal")''').replace('elif kind == "finished":','''elif kind == "finished":
                    self.reopen.configure(state="disabled")''')
s=s.replace('else "检查存档")','else "打开研习录" if "guide" in cmd else "检查存档")')
s=s.replace('self.status.set("本地服务已启动：" + value + "（应用保持运行，浏览器中的‘重读存档’可刷新结果）")','self.status.set("主页 " + value + "book/　请保持本窗口运行。换存档前先停止本地服务。")')
p.write_text(s,'utf8')
p=Path('site/ui.js')
s=p.read_text('utf8').replace('scrollTop=0;show(selected)','scrollTop=0;show(selected);if(selected)$("#results").scrollTop=Math.max(0,$("#r"+selected).offsetTop-$("#results").offsetTop-96)')
s=s.replace('if(!matches.some(o=>o.id===selected))','if(q&&matches.length&&(fmt(matches[0].n)===q||fmt(matches[0].en)===q)&&fmt(book[selected]?.n)!==q&&fmt(book[selected]?.en)!==q)selected=matches[0].id;else if(!matches.some(o=>o.id===selected))')
p.write_text(s,'utf8')
p=Path('fetch.py')
s=p.read_text('utf8').replace("ER/Defs/'+k+'.xml'","ER/Defs/'+{'SpEffectParam':'SpEffect','Magic':'MagicParam'}.get(k,k)+'.xml'").replace("'EquipParamGem']","'EquipParamGem','Magic']")
p.write_text(s,'utf8')

