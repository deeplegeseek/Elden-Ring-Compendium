from pathlib import Path
import os, subprocess as sp,sys,json,hashlib,urllib.request,zipfile,re,winreg

from playwright.sync_api import sync_playwright
stage=Path(os.environ['RING_STAGE']).resolve()
work=stage.with_name(stage.name+'-smoke')
work.mkdir(exist_ok=True)
target=work/'全新安装 测试'
manifest=json.loads((stage/'manifest.json').read_bytes())
setup=stage/next(iter(manifest['installer']))
with setup.open('rb') as stream:assert hashlib.file_digest(stream,'sha256').hexdigest()==manifest['installer'][setup.name]
key=r'Software\Microsoft\Windows\CurrentVersion\Uninstall\{10C170A9-3980-4FB8-AD56-34CC70B9F9E0}_is1'
def registered():
 try:
  with winreg.OpenKey(winreg.HKEY_CURRENT_USER,key) as k:return winreg.QueryValueEx(k,'InstallLocation')[0]
 except FileNotFoundError:return ''
hidden=sp.CREATE_NO_WINDOW
if 'remove' in sys.argv and not target.exists():sys.exit('Test installation missing')
if not target.exists():
 assert not registered(),registered()
 sp.run([setup,'/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART','/NOICONS','/DIR='+str(target),'/LOG='+str(work/'install.log')],check=True,timeout=150,creationflags=hidden)
assert Path(registered()).resolve()==target and target.is_dir()
if 'remove' in sys.argv:
 un=target/'unins000.exe'
 assert un.is_file() and un.resolve().parent==target
 sp.run([un,'/LOG='+str(work/'uninstall.log'),'/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART'],check=True,timeout=90,creationflags=hidden)
 import time
 for _ in range(60):
  if not registered() and not (target/'法环研习录.exe').exists():break
  time.sleep(.5)
 assert not registered() and not (target/'法环研习录.exe').exists()
 print('Uninstall verified');sys.exit()
import tempfile
profile=Path(tempfile.mkdtemp(prefix='profile-',dir=work))
env=os.environ.copy()
for k in ['APPDATA','LOCALAPPDATA','USERPROFILE']:
 p=profile/k;p.mkdir(parents=True,exist_ok=True);env[k]=str(p)
env['PATH']=os.environ['SystemRoot']+'\\System32;'+os.environ['SystemRoot']
env['RINGDESK_TEST_NO_BROWSER']='1'
env.pop('PYTHONPATH',None)
def sha(f):
 with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
assert {f.relative_to(target/'resources/site').as_posix():sha(f) for f in (target/'resources/site').rglob('*') if f.is_file()}==manifest['site']
assert sha(stage/'atlas.pack')==sha(target/'atlas.pack')
assert not any(x.suffix.lower() in ['.sl2','.bak','.bin','.log'] for x in target.rglob('*'))
print('Installation and resource hash OK',flush=True)
sp.run([target/'法环研习录.exe','--verify'],cwd=target,env=env,creationflags=hidden,check=True,timeout=40)
save=Path(os.environ['RING_TEST_SAVE']).resolve()
digest=sha(save)
for mode in ['guide','check']:
 p=sp.Popen([target/'RingDeskService.exe',mode]+([str(save)] if mode=='check' else []),cwd=target,env=env,creationflags=hidden,stdout=sp.PIPE,stderr=sp.STDOUT,text=True,encoding='utf8')
 try:
  for line in p.stdout:
   m=re.search('http://127[.]0[.]0[.]1:[0-9]+',line)
   if m:root=m[0];break
   if '已选择' not in line:print(line.strip()[:140])
  else:raise Exception('service did not start')
  def read(path):return urllib.request.urlopen(root+path,timeout=8).read()
  assert read('/__health')==b'ok'
  for k in 'ABCD':
   assert read('/tiles/'+k+'/6/31/31.png').startswith(b'\x89PNG')
  if mode=='check':
   info=json.loads(read('/scan'));assert len(info['markers'])==3347 and any(not r['error'] for r in info['profiles'])
  with sync_playwright() as pw:
   br=pw.chromium.launch(channel='msedge',headless=True)
   page=br.new_page(viewport=dict(width=1440,height=880));page.set_default_timeout(10000)
   errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
   page.goto(root+'/book/');page.wait_for_selector('#q')
   ev=page.evaluate
   assert ev('all.length')==2845 and ev('B.review28.length')==36 and ev('targets.length')==3222
   page.wait_for_selector('#lang30')
   assert ev("all.every(o=>o.n&&o.en&&(o.info||o.desc)&&(o.infoEN||o.descEN)) && targets.every(e=>e.z&&e.n&&e.place30)")
   assert ev("b.weapon==='W11010000' && !compute(b).lack.length && document.title.includes(B.meta.appVersion.split('.').slice(0,2).join('.'))")
   assert ev("""()=>{Object.assign(F,{mode:'goods',goods44:'G360',cycle:1,proc43:true,target:targets.findIndex(t=>+t.id===21300014)});go('fight');advanced44('a858_040000');const linked=dlg.innerText.includes('600000130');dlg.close();const x=calculate31([draft31],target());F.mode='weapon';F.proc43=false;return linked&&x.built43[3]===380&&x.proc43.burst===313&&B.meta.appVersion==='1.01'&&branches47(B.goods44.G3011,B.goods44.G3011.alts[0]).reduce((a,x)=>a+x.count,0)===14&&branches47(B.goods44.G3051,B.goods44.G3051).reduce((a,x)=>a+x.count,0)===14&&B.goods44.G3000.graph[10300002].isEndlessHit===0&&B.goods44.G2001710&&discount43(15,'skill',0)===15&&B.goods44.G340.source[0][2]===70&&calculate31([{...draft31,reps:3}],target()).stat[3].n===1}""")
   print('1.0 throw and animation lookup PASS',flush=True)
   ev("go('fight');add31();store()")
   ev("write32(snapshot32())")
   names=ev("fetch('/desk-snapshots').then(r=>r.json())")
   assert names
   data=json.loads(read('/desk-snapshots?'+names[0]))
   assert 'desk.combat2' in data['state']
   assert page.evaluate('''doc=>[15,16,17,18,19].every(n=>{
    const x=structuredClone(doc);x.appVersion='3.'+n+'.0'
    const c=JSON.parse(x.state['desk.combat2']);delete c.whole44;x.state['desk.combat2']=JSON.stringify(c)
    return (validate32(x)['desk.combat2'].whole44!==false)===(n>=17)
   })''',data)
   print('3.15-3.19 backup migration PASS',flush=True)
   ev("F.steps31=[];saveFight()")
   page.once('dialog',lambda dialog:dialog.accept())
   with page.expect_navigation():
    ev("k=>{preview32(k)}",names[0])
   page.wait_for_selector('#lang30')
   assert ev("steps31().length===1")
   ev("F.steps31=[];saveFight();go('book')")
   print('Wretch / snapshot restore PASS',flush=True)
   ev("show('G191');b.rune30='G191';store()")
   assert ev("compute(b).stats.every(i=>i===15)")
   page.click('#lang30');page.wait_for_function("document.documentElement.lang==='en'&&!!document.querySelector('#lang30')")
   assert ev("selected==='G191' && b.rune30==='G191' && document.querySelector('#detail h1').textContent.includes('Godrick')")
   assert ev("document.querySelector('nav').textContent.includes('Combat')")
   for id in ['G194','G196','G300','G1051','G2900','G2950','G207000','G2008000']:
    ev('id=>show(id)',id)
    assert ev("document.querySelector('.facts30')!==null")
   ev("go('build');b.rune30='G193';update()")
   assert ev("compute(b).hp===Math.floor(compute({...b,rune30:''}).hp*1.25)")
   page.click('#lang30');page.wait_for_function("document.documentElement.lang==='zh-CN'&&!!document.querySelector('#lang30')")
   assert ev("page==='build'&&b.rune30==='G193'")
   ev("b=init();go('book')")
   print('Bilingual data, language persistence and Great Runes PASS',flush=True)
   if mode=='check':
    page.click('[data-page=map]')
    page.click('.tile')
    page.wait_for_selector('#eye')
    ev("localStorage.setItem('fextralife-offline-v1:'+OFFLINE_ACTIVE_MAP_ID,JSON.stringify({markers:{846:{status:'complete'}}}))")
    page.reload()
    page.wait_for_function("window[window.OFFLINE_ACTIVE_MAP_ID]?.getMarkerByUid('846')?.status==='complete'")
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    requests=[]
    page.on('request',lambda r:requests.append(r.url))
    click=page.click
    for k in 'ABCD':
     if k!='A':click('[data-key='+k+']')
     page.wait_for_function('document.querySelector("#eye")?.disabled===false && !!window[OFFLINE_ACTIVE_MAP_ID]?.forge?.markerContainer')
     assert ev('currentKey=>window[OFFLINE_ACTIVE_MAP_ID].id===OFFLINE_MAPS[currentKey].id',k)
     click('#eye')
     assert not ev("window[OFFLINE_ACTIVE_MAP_ID].forge.markerContainer.visible")
     click('#eye')
     click('.valnet-map-zoom-in')
     print('guide',k)
    click('#openGuide')
    with page.expect_download() as file:click('#export')
    print(file.value.suggested_filename)
    click('#dismiss');click('#switchMode')
    page.wait_for_selector('.point')
    assert ev('layer.value')=='D'
    for k in 'DCBA':
     click('[data-key='+k+']')
     print('loot',k,ev('visible.length'))
     assert ev('layer.value')==k
     click('#eye');assert ev('markersOff')
     click('#eye');assert not ev('markersOff')
     if ev('visible.length'):
      click('.point')
      page.wait_for_timeout(220)
      assert ev('selected>=0')
      assert any('/tiles/'+k+'/6/' in x for x in requests)
    page.select_option('#filter',label='全部')
    page.fill('#query','石')
    click('#reload');page.wait_for_function('!document.querySelector("#reload").disabled')
    assert ev('filter.value==="全部" && query.value==="石"')
    click('#switchMode')
    page.wait_for_selector('.valnet-map-zoom-in')
    assert not errors,errors
    print('external',len([r for r in requests if r.startswith('https:')]))
    print('PASS')
    
    page.click('#lang30')
    page.wait_for_function("document.documentElement.lang==='en' && !!document.querySelector('#lang30')")
    page.wait_for_selector('.valnet-map-zoom-in')
    page.click('#switchMode')
    page.wait_for_selector('.point')
    page.wait_for_function("document.documentElement.lang==='en' && !!document.querySelector('#lang30')")
    assert ev("filter.value==='未拾取' && visible.length>0")
    page.click('#totals32')
    assert ev("document.querySelector('#ledger32 table tr:nth-child(2) td:nth-child(2)').textContent==='3347'")
    ev("document.getElementById('ledger32').close()")
    print('Loot ledger PASS',flush=True)
    page.select_option('#filter',label='All')
    assert ev("filter.value==='全部'")
    print('English map and filters PASS',flush=True)
   else:
    ev("""()=>{
      if(all.reduce((n,o)=>n+(o.fixed?.length||0),0)!==3347)throw Error('fixed')
      const before=structuredClone(b),old=structuredClone(F)
      F.cycle=1;F.mode='weapon'
      for(const [id,hp] of [['21202056',14778],['47600050',43263],['47200070',21903],['52300396',12403]]){
       F.target=targets.findIndex(e=>e.id===id);fight();if(id==='52300396'?!!bars34(target()):!app.textContent.includes('整场试算'))throw Error('phase')
       if(target().hp!==hp)throw Error(id+' HP '+target().hp)
      }
      audit29(); if(!$('#ledger29 details'))throw Error('audit');dlg.close()
      let count=0,ammo=new Set()
      for(const [id,x] of Object.entries(B.items)){
       if(!x.ammo29&&!(book[id].t==='武器'&&[33,57,61].includes(x.typ)))continue
       setWeapon(id);count++
       for(const two of [true,false]){
        b.two=two;fight()
        for(const m of available(b)){
          const val=calcWeapon(b,target(),m)
          if(!Number.isFinite(sumHits(val.hits)))throw Error(id)
          for(const key of m.options||[]){
            F.ammo=key;ammo.add(key)
            const shot=available(b)[0]
            if(!Number.isFinite(sumHits(calcWeapon(b,target(),shot).hits)))throw Error(key)
          }
        }
       }
      }
      if(count!==64||ammo.size!==68)throw Error([count,ammo.size].join('/'))
      b.tal=['A5020','A5030','A6110','A5050'];b.secs29=10;b.kills29=1
      go('build');if(!app.textContent.includes('FP +3'))throw Error('recovery')
      Object.assign(b,before);Object.assign(F,old);go('fight')
    }""")
    print("2.7 phase / 64 weapons / 68 ammo / recovery PASS",flush=True)

    page.click('[data-page=fight]');ev('audit28()');assert ev("document.querySelectorAll('#reviewRows28 details').length")==29
    ev("dlg.close();go('map')")
    assert ev("checklistRows101().slice(0,2).map(g=>g.rows.reduce((n,r)=>n+r.n,0))")==[50,25]
    ev("document.querySelector('#lists101 input').click();validate32(snapshot32())")
    assert ev("JSON.parse(localStorage.getItem('desk.check101')).length===1")
    ev("go('build')")
    page.click('button[onclick="characterDialog101()"]')
    page.wait_for_selector('#save101 input:enabled')
    page.set_input_files('#save101 input',save)
    page.wait_for_selector('#save101 section .primary')
    record=next(o for o in json.loads(read('/api/save/characters'))['profiles'] if o.get('stats'))
    assert len(record['stats'])==8 and record['level']==sum(record['stats'])-79
    assert all(k not in record for k in ('steam_id','states','path'))
    page.locator('#save101 section .primary').first.click()
    assert ev("b.stats")==record['stats'] and ev("b.origin")==record['origin']
    assert ev("owned101.size")>0 or not record.get('owned')
    if ev("owned101.size"):
     assert ev("""()=>{F.mode='weapon';F.move='R1 1';go('fight');onlyOwned101=true;recommend43(false);const ok=ranked.every(r=>owned101.has(r.hand.weapon));dlg.close();return ok}""")
    assert page.request.post(root+'/api/select-save',headers={'Origin':'https://example.invalid','Content-Type':'application/octet-stream'},data=b'no').status==403
    assert ev("""async()=>{const r=await fetch('/api/select-save',{method:'POST',headers:{'Content-Type':'application/octet-stream'},body:new Uint8Array(512)});return r.status===422}""")
    assert record in json.loads(read('/api/save/characters'))['profiles']
    page.goto(root+'/loot')
    page.wait_for_function('doc?.profiles?.length && !!doc.snapshot')
    assert ev("!!document.querySelector('#deskNav101 #selectSave101')")
    print("Character import, local save switch, invalid save rollback, and checklist PASS",flush=True)
   assert not errs,errs[:3]
   br.close()
  print('PASS',mode,flush=True)
 finally:
  p.terminate();p.wait(timeout=10)
assert digest==sha(save)
print('Clean profile smoke tests passed')


(work/'acceptance.json').write_text(json.dumps(dict(installer=manifest['installer'],site=manifest['site'],suite=sha(Path(__file__)),result='PASS'),ensure_ascii=False,indent=2),'utf8')

