exec(open('../../work/dom30.py',encoding='utf-8-sig').read().split(' p.click')[0]+"""
 ev=p.evaluate
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 ev("show('W3000000')")
 p.locator('#detail .guide31 summary').first.click();p.locator('#detail .guide31 button').first.click()
 assert ev("page==='fight'&&b.weapon==='W3000000'")
 for word,expected in [('打刀','W9000000'),('W4000000','W4000000')]:
  box=p.locator('input[role=combobox][aria-label=武器]').first
  box.click();box.fill(word);p.locator('#list31 [data-i]').first.click()
  assert ev("b.weapon")==expected
 ev("b.two=false;F.move='R1 1';fight()")
 print(p.locator('.armor31').inner_text()[:98])
 print(ev("""+repr("""()=>{let n=0,matched=0,checked=0;for(const w of all.filter(x=>x.w)){
 const x=B.items[w.id];if(x.mv==null)continue;
 summaryPoise31(w.id,x);n++;
 for(const h of ['1h','2h'])for(const a of B.moves[x.mv][h]){
 const result=poise31(w.id,h,a);checked++;
 if(result.includes('多源参数一致'))matched++
 if(/NaN|undefined/.test(result))throw Error(w.id)
 }
 }return [n,matched,checked]}""")+"""))
 ev("add31();F.move='R1 2';fight();add31();changeStep31(1,'reps',3)")
 assert ev("calculate31(steps31(),target()).hp===sumHits(calcWeapon(b,target(),available(b)[0]).hits)+3*sumHits(calcWeapon(b,target(),available(b).find(a=>a[0]===F.move)).hits)")
 p.once('dialog',lambda d:d.accept('roundtrip'));ev("keep31('save');F.steps31=[];render31();keep31('load')")
 assert ev("steps31().length===2&&steps31()[1].reps===3")
 p.click('#lang30');p.wait_for_selector('#chain31');print(ev("document.querySelector('.picker31 input').value"))
 box=p.locator("select:has(option[value=W4000000]) + span input").first
 box.click();box.fill('打刀');box.press('Enter');assert ev("b.weapon==='W9000000'")
 print(errors);assert not errors
 br.close()
""")
