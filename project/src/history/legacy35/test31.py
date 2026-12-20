exec(open('../../work/dom30.py',encoding='utf-8-sig').read().split(' p.click')[0]+"""
 ev=p.evaluate
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 ev("go('build')")
 print(ev("Array.from(document.querySelectorAll('.picker31 input')).slice(0,6).map(x=>x.ariaLabel)"))
 box=p.locator('input[role=combobox][aria-label=武器]').first
 box.click();box.fill("Bastard Sword");box.press("Enter")
 print(ev('b.weapon'))
 assert ev("b.weapon==='W3000000'")
 p.locator('.why31').first.click();assert p.locator('dialog').is_visible();ev('dlg.close()')
 ev("b.two=true;F.move='R1 1';go('fight')")
 print(p.locator('.armor31').inner_text()[:140])
 assert '59' in p.locator('.armor31').inner_text()
 p.locator('.add31 button').first.click()
 ev("changeStep31(0,'reps',2);changeStep31(0,'gap',1.5);chooseSpell('G4000');fight();add31();F.mode='skill';fight();scenario[0]=1;fight();add31()")
 print(ev("[steps31().map(s=>s.kind),calculate31(steps31(),target())]"))
 ev("changeStep31(0,'duplicate');changeStep31(1,'move',1);changeStep31(2,'remove')")
 p.once('dialog',lambda d:d.accept('ABC'));ev("keep31('save')")
 p.click('#lang30');p.wait_for_function("document.querySelector('#chain31')!=null")
 print(p.locator('#chain31').inner_text()[:300],errors)
 assert ev('steps31().length===3 && load("chains31",[]).length===1')
 assert not errors
 br.close()
""")
