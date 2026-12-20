from pathlib import Path
__file__=str(Path("tests/run.py").resolve())
src=Path("tests/run.py").read_text("utf8").split(' print(ev(')[0]
exec(src+'''
 ev("go('fight')")
 sel=p.locator('select[onchange*="F.move=this.value"]').first
 sel.select_option('@0',force=True)
 print(ev("[F.mode,art41(b),!!document.querySelector('select[onchange*=changeAsh41]')]"))
 p.locator('select[onchange*=changeAsh41]').first.select_option('J60700',force=True)
 p.locator('input[onchange*=\\'F.buff41\\']').first.check(force=True)
 p.locator('button[onclick="add31()"]').first.click(force=True)
 ev("F.mode='weapon';F.move='Jumping R2';fight();add31()")
 assert ev("F.steps31[0].buff41&&F.steps31[1].move==='Jumping R2'&&calculate31(F.steps31,target()).rows[1].hit>calculate31([F.steps31[1]],target()).hp")
 p.reload();p.wait_for_selector('#lang30');ev("go('fight')")
 print(ev("F.steps31.map(x=>[x.kind,x.art33,x.move])"))
 assert ev("F.steps31.length===2&&!!F.steps31[0].buff41")
 assert not errors,errors
 br.close()
server.shutdown()
''')
