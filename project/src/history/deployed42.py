from pathlib import Path
import os
__file__=str(Path("tests/run.py").resolve())
src=Path("tests/run.py").read_text("utf8").split(' print(ev(')[0]
src=src.replace("str(root/'site')","str(Path(os.environ['LOCALAPPDATA'])/'EldenLoot/RingDesk/site')")
exec(src+"""
 assert ev("B.meta.appVersion==='3.10.0'&&document.title.includes('3.10')")
 p.set_default_timeout(3800)
 ev("syncGear();b.stats=[60,20,30,30,55,10,10,10];setWeapon('W9000000');b.up=25;b.two=false;assign39('L',{...bare39('W9000000'),up:25});F.mode='weapon';F.target=targets.findIndex(t=>+t.id===21300014);go('fight')")
 sel=p.locator('select[onchange*="F.move=this.value"]').first
 sel.select_option('L1 1',force=True)
 assert ev("draft31.move==='L1 1'&&motion33(draft31).hands39==='LR'")
 print(ev("JSON.stringify([target().z,target().hp,calculate31([draft31],target()).hp,calculate31([{...draft31,left39:{...draft31.left39,up:0}}],target()).hp])"))
 p.locator('button[onclick="add31()"]').first.click()
 sel.select_option('@0',force=True)
 assert ev("skill31.id===114&&F.mode==='skill'")
 p.locator('select[onchange*=changeAsh41]').first.select_option('J60700',force=True)
 p.locator('input[onchange*="F.buff41"]').first.check(force=True)
 p.locator('button[onclick="add31()"]').first.click()
 p.locator('select[onchange*="pick41(this.value)"]').first.select_option('@1',force=True)
 assert ev('skill31.id===114&&F.leftSkill41')
 p.locator('input[aria-label="命中次数 2"]').first.fill('1')
 p.locator('input[aria-label="命中次数 2"]').first.press('Tab')
 assert ev("draft31.side41==='L'&&draft31.branch33===2&&fp33(draft31)===15")
 p.locator('button[onclick="add31()"]').first.click()
 ev("F.mode='weapon';F.move='L1 1';fight();go('build');savePlan();saveNow();store()")
 p.reload();p.wait_for_selector('#lang30')
 ev("go('fight');validate32(snapshot32())")
 print(ev("JSON.stringify([B.meta.appVersion,plans.length,F.steps31.map(s=>s.kind),calculate31(F.steps31,target()).rows])"))
 assert ev("F.steps31.length===3&&plans.length===1")
 ev("go('plans')")
 assert ev("app.innerText.includes('岩石剑')&&app.innerText.includes('居合')")
 assert not errors,errors
 br.close()
server.shutdown()
""")

