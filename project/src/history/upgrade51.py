from pathlib import Path
base=Path('history/base51')
def extra(n):return Path('history/'+n).read_text('utf-8-sig')
for p in base.rglob('*'):
 if not p.is_file() or p.suffix=='.json':continue
 f=p.relative_to(base).as_posix().replace('desktop318','desktop319')
 s=p.read_text('utf-8-sig').replace('3.18','3.19').replace('release318','release319').replace('desk318','desk319').replace('desktop318','desktop319')
 a=['']+s.splitlines()
 def r(i,x,y):
  assert x in a[i],(i,x)
  a[i]=a[i].replace(x,y)
 if f=='site/ui.js':
  a[407]= ''
  for i in (406,463):r(i,"'我的数据','My data'","'备份与恢复','Backup & restore'")
  r(464,"'导出全部','Export all'","'导出备份文件','Export backup'")
  r(464,"'立即备份','Back up now'","'保存本机快照','Save local snapshot'")
  r(464,"'导入文件','Import file'","'从文件恢复','Restore from file'")
  r(113,"'<button class=",''' '<button '+(code==='dlg.close()'?'aria-label="'+tx30('关闭','Close')+'" ':'')+'class=''')
  r(121,"home42()+","")
  r(121,"'+select30()+filter32()+'<input","<input")
  r(121,'<div class="chips">',"""'+select30()+'<div class="between filters51">'+filter32()+btn(tx30('查战技来源','Find skill sources'),'skillIndex42()')+'</div><div class="chips">""")
  a[77]=" if(!pending&&!o.hint30&&!B.goods44[o.id]&&o.t!=='大卢恩'&&!o.numbers30?.length)return ''\n"+a[77]
  a[86]=a[87]=''
  r(149,"'★ 已收藏'","tx30('★ 取消收藏','★ Remove favorite')")
  r(398,"'<details '+(simple32?","!PLACEHOLDER")
  r(398,"!PLACEHOLDER","(!o.loc?.length&&!o.fixed?.length?'<p><small>'+t('暂无固定坐标','No mapped location')+'</small></p>':'<details '+(simple32?")
  a[398]+=')'
  r(199,"btn('重置',","btn(tx30('重置配装','Reset build'),")
  r(199,"btn('保存方案',","btn(tx30('保存配装','Save build'),")
  r(199,"'战斗模拟','Combat'","'用此配装模拟','Simulate this build'")
  a[236]=""" app.innerHTML='<h1>'+tx30('交界地拾遗','Maps & loot')+'</h1><div class="pair maps51" data-native>'+[tx30('全图攻略','Guide map'),tx30('存档查漏','Save checker')].map((t,i)=>'<section><h2>'+t+'</h2><p>'+(i?tx30('只读存档，按角色查看未拾取白点。','Open a save read-only to find uncollected items by character.'):tx30('搜索标记，手动记录进度。与存档互不影响。','Search markers and track progress independently of your save.'))+'</p>'+Object.entries(names).map(([k,n])=>'<a class="tile" href="'+(i?'/loot':'/')+'?layer='+k+'">'+n+'　→</a>').join('')+'</section>').join('')+'</div>'"""
  r(236,' maps51" data-native',' maps51"')
  s='\n'.join(a[1:])+'\n'
  s=s.replace("'3.17.0','3.19.0'","'3.17.0','3.18.0','3.19.0'")
 if f=='site/battle.js':
  r(139,"enemyPanel(e)+","""btn(tx30('用此敌人模拟','Simulate against this enemy'),"go('fight')",'primary')+enemyPanel(e)+""")
  a[139]=a[139].split("+btn('作为模拟目标'")[0]
  r(1815,"limits42()+warnings42()","warnings42()")
  r(1815,"'继续配装','Edit build'","'编辑当前配装','Edit current build'")
  r(1815,"</p><small>","</p><details><summary>'+t('对比条件与符号说明','Comparison assumptions and symbols')+'</summary><small>")
  r(1815,"</small>'+table","</small>'+limits42()+'</details>'+table")
  a[1896]=''
  a[1897]=" if(!F.proc43)return h+'</div>'"

  r(1333,"+limits36(e)+'<p", "+'<details><summary>'+t('架势与连击规则','Stance and combo rules')+'</summary>'+limits36(e)+'<p")
  r(1333,"</p><details data-native","</p></details><details data-native")
  a[219]+=";let estimate51=''"
  a[276]=a[276].replace('details+=btn(\'按动作衔接帧估算间隔\'',"estimate51=btn(tx30('按衔接帧填入间隔','Use recovery frames')")
  a[285]=""" const t51=tx30
 const audit51='<details class="audit51" data-native><summary>'+t51('参数与核验','Data & checks')+'</summary><div>'+btn(t51('查 DLC 动画参数','DLC animation lookup'),'advanced44()')+btn(t51('查看核验结果','View data audit'),'audit32()')+btn(t51('查看争议记录','Review disputed entries'),'audit28()')+btn(t51('对比历版规则','Compare patches'),'auditBook25()')+'</div></details>'
 app.innerHTML='<div class="between title"><h2>战斗模拟　<small>'+t51('PvE 单目标试算','PvE single target')+'</small></h2><div class="tools51">'+btn(t51('调整配装','Edit build'),"go('build')")+btn(t51('浏览敌人图鉴','Browse enemies'),"go('enemy')")+audit51+'</div></div>'+warnings42()+'<div class="pair combat51"><section class="controls"><h3>'+t51('选择动作','Choose action')+'</h3>'+sel('攻击类型'"""+a[285].split("+sel('攻击类型'")[1]
  r(285,'<details class="audit51" data-native>',"""<details class="audit51" data-native onfocusout="if(event.relatedTarget&&!this.contains(event.relatedTarget))this.open=false" onkeydown="if(event.key===\\'Escape\\'){this.open=false;this.firstElementChild.focus()}">""")
  r(285,"(magic||goods?'':skillHint42())","(skills?skillHint42():'')")
  timing=a[286].split("'+details+")[0].replace("'<label>动作间隔（秒）","'<label data-native>'+t51('重复同一动作的间隔（秒）','Repeat interval (s)')+'")+"' +estimate51+"
  a[286]=""" (details&&F.mode==='weapon'&&!calc?.parry41&&calc?.hits?.length&&!/class="warn"|<input|<select/.test(details)?'<details><summary>'+t51('动作倍率、削韧与命中段','Motion values, stance and hits')+'</summary>'+details+'</details>':details)+"""
  r(287,"'<h3>加点与装备建议</h3>","'<details><summary>'+t51('推荐加点与装备','Build suggestions')+'</summary>")
  a[288]=""" '<small>'+t51('按当前目标的直伤逐点推荐。','Based on direct damage to this target.')+'</small></details>')+'</section><section class="controls"><h3>'+t51('目标与伤害','Target & damage')+'</h3>'+pick32(e)+enemyPanel(e,true)+"""
  a[289]=""" (!calc?.parry41&&calc?.hits?.length?hitReport(e,calc)+"""+timing+"""encounter29(e):'')+'<details><summary>'+t51('敌人防御、抗性与阶段','Defenses, resistances and phases')+'</summary>'+enemyPanel(e,false,true)+'</details><details><summary>'+t51('试算范围与限制','Estimate assumptions')+'</summary>'+limits42()+'</details></section></div><section id="chain31" data-native></section>'"""
  a[141]="""function enemyPanel(e,compact=false,info=false){
 const stats51="""+''.join(a[143:147]).rstrip('+')+"""
 if(compact)return (e.part32?'<small>'+tx30('当前阶段 ','Current phase ')+e.part32+'</small>':'')+stats51"""
  a[143]=" (info?'':stats51)+"
  a[144]=a[145]=a[146]=''
  a[216]=""" '<small>'+tx30('击杀次数仅按重复直伤估算，忽略恢复、阶段切换与增益到期。','Kill count uses repeated direct hits without recovery, phase changes or buff expiry.')+'</small>'"""
  r(211,'预计直伤按参数计算，未实测。','单次直伤估算')
  a[784]=" return preview43()+'<div data-native class=\"add31\">'+"+a[784].split('class="add31">\'+')[1]
  r(858,"'清空','Clear'","'清空组合','Clear sequence'")
  r(859,"'删除','Delete'","'删除已存组合','Delete saved sequence'")
  a[861]=" if(!arr.length)html+='<p>'+t('尚未添加动作','No actions added')+'</p>'"
  for x,y in [("btn('↑',","btn(t('上移','Up'),"),("btn('↓',","btn(t('下移','Down'),"),("'换为当前','Replace'","'用所选动作替换','Replace with selection'")]:r(866,x,y)
  r(869,"html+='<small>","html+='<details><summary>'+t('组合计时与伤害假设','Timing and damage assumptions')+'</summary><small>")
  r(869,"</small></p>'","</small></p></details>'")
  r(1813,"'载入','Load'","'载入配装','Load build'")
  r(1813,"'删除','Delete'","'删除配装','Delete build'")
  s='\n'.join(a[1:])+'\n'
  s=s.replace("""+btn(t('调整左右手','Edit hands'),"go('build')")""","").replace("'新增步骤间隔（秒）','New step gap (s)'","'到下一步起手（秒）','Next start (s)'")
  s=s.replace(" return '<small data-native>'+t('单次累积"," if(!out.length)return ''\n return '<small data-native>'+t('单次累积")
  s+="""
document.addEventListener('click',ev=>{
 const menu=document.querySelector('.audit51[open]')
 if(menu&&(!menu.contains(ev.target)||ev.target.closest('button')))menu.open=false
})
"""
 if f=='site/ui.css':s+='\n'+extra('layout51.css')
 if f=='build.py':s=s.replace("'history/desktop319.py'","'history/desktop318.py','history/desktop319.py','history/base51','history/upgrade51.py','history/layout51.css','history/check51.txt'",1)
 if f=='history/desktop319.py':s=s.replace(" p.locator('button[onclick=\"advanced44()\"]')"," p.locator('.audit51 summary').click()\n p.locator('button[onclick=\"advanced44()\"]')")
 if f=='tests/run.py':
  s=s.replace('n<=18;n++','n<=19;n++')
  i=s.rindex(' assert not errors')
  s=s[:i]+extra('check51.txt')+'\n'+s[i:]
 if f=='tests/installed.py':s=s.replace('[15,16,17,18]','[15,16,17,18,19]')
 if f=='BUILD.md':s=s.replace('history/base50 保存 3.17','history/base51 保存 3.18').replace('upgrade50.py','upgrade51.py')
 if f.endswith('使用说明.txt'):s=s.replace('3.15、3.16、3.17','3.15、3.16、3.17、3.18')
 Path(f).write_text(s,'utf8')

