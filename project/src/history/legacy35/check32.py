from pathlib import Path
s=Path('../../work/test_package30.py').read_text('utf-8-sig')
s=s.replace('   ev("show(\'G191\')', '''   assert ev("b.weapon==='W11010000' && !compute(b).lack.length && document.title.includes('3.0')")
   ev("go('fight');add31();store()")
   ev("write32(snapshot32())")
   names=ev("fetch('/desk-snapshots').then(r=>r.json())")
   assert names
   data=json.loads(read('/desk-snapshots?'+names[0]))
   assert 'desk.combat2' in data['state']
   ev("F.steps31=[];saveFight()")
   page.once('dialog',lambda dialog:dialog.accept())
   with page.expect_navigation():
    ev("k=>{preview32(k)}",names[0])
   page.wait_for_selector('#lang30')
   assert ev("steps31().length===1")
   ev("F.steps31=[];saveFight();go('book')")
   print('Wretch / snapshot restore PASS',flush=True)
   ev("show('G191')''')
s=s.replace("    page.select_option('#filter'", """    page.click('#totals32')
    assert ev("document.querySelector('#ledger32 table tr:nth-child(2) td:nth-child(2)').textContent==='3347'")
    ev("document.getElementById('ledger32').close()")
    print('Loot ledger PASS',flush=True)
    page.select_option('#filter'""")
Path('../../work/test_full30.py').write_text(s,'utf8')

