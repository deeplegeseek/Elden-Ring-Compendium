from pathlib import Path
import json,shutil
base=Path('history/base30')
def read(f):return (base/f).read_text('utf-8-sig')
def site(name,s):Path('site',name).write_text(s,'utf8')
lang=Path('language30.js').read_text('utf-8-sig')+'\nconst WORDS30='+json.dumps(Path('labels30.txt').read_text('utf-8-sig'),ensure_ascii=False)+'\n'
u=read('site/ui.js')
def sub(a,b):
 global u
 assert a in u,a
 u=u.replace(a,b,1)
sub("'<div class=\"library\"><section class=\"catalog\"><div class=\"search\"><input", """'<div class="library"><section class="catalog"><div class="search">'+select30()+'<input""")
sub("matches=all.filter(o=>","matches=all.filter(o=>(status30==='all'||status30===o.state30)&&")
sub("esc(o.n)+'</span>'" if False else "esc(o.n)+'<small>'+esc(o.en)","esc(tx30(o.n,o.en))+'<small data-native>'+esc(tx30(o.en,o.n))")
sub("<h1>'+esc(o.n)+'</h1><small>'+esc(o.en)+'</small><p class=\"lead\">'+esc(o.info)+'</p>'","<h1 data-native>'+esc(tx30(o.n,o.en))+'</h1><small data-native>'+esc(tx30(o.en,o.n))+'</small><p data-native class=\"lead\">'+esc(tx30(o.info,o.infoEN))+'</p>'+numbers30(o)")
sub("esc(o.desc||o.info||'暂无说明')","esc(tx30(o.desc||o.info,o.descEN||o.infoEN))")
sub("encodeURIComponent(o.n)","encodeURIComponent(tx30(o.n,o.en))")
sub("'<h3>灵药与增益</h3>'+","'<h3>灵药与增益</h3>'+rune30(r)+")
sub("o.id,o.info,o.art,o.desc","o.id,o.info,o.art,o.desc,o.infoEN,o.descEN,o.alias29,JSON.stringify(o.hint30||''),JSON.stringify(o.numbers30||'')")
sub("prepare();go('book')","prepare();const next=sessionStorage.getItem('page30');sessionStorage.removeItem('page30');go(['build','enemy','map','plans','fight'].includes(next)?next:'book');mount30(d)")
sub("if(confirm(\"重置当前配装？\"))","if(confirm(EN30?\"Reset this build?\":\"重置当前配装？\"))")
sub("if(confirm(\"删除该方案？\"))","if(confirm(EN30?\"Delete build?\":\"删除该方案？\"))")
site('ui.js',lang+Path('ui30.js').read_text('utf-8-sig')+'\n'+u)
site('link.js',lang+"""\nfetch('/book/data.json').then(r=>r.json()).then(d=>mount30(d,true));\n"""+read('site/link.js'))
u=read('site/battle.js')
sub("({...e,i,search:fmt(e.n+e.z+e.place+e.id","({...e,i,place:tx30(e.place30,e.place),search:fmt(e.n+e.z+e.place+e.place30+e.id")
u=u.replace("esc(e.z||e.n)","esc(tx30(e.z||e.n,e.n))").replace("'<p>'+esc(e.n)+'</p>'","'<p data-native>'+esc(tx30(e.n,e.z))+'</p>'")
sub("</h2><p>'+esc(e.n)+'</p>","</h2><p data-native>'+esc(tx30(e.n,e.z))+'</p>")
u=u.replace("esc(x.class||'本机动作组')","esc(EN30?x.class||'Local move group':(classes30[x.class]||'本机动作组'))")
site('battle.js',u)
u=read('site/logic.js')
sub(" const ids=[...b.armor",""" if(b.rune30==='G191')stats=stats.map(v=>v+5)
 if(b.rune30==='G192')Object.assign(mul,{maxHpRate:1.15,maxMpRate:1.15,maxStaminaRate:1.15})
 if(b.rune30==='G193')mul.maxHpRate=1.25
 if(b.rune30==='G190')mul.maxHpRate=1.10
 const ids=[...b.armor""")
site('logic.js',u)
site('index.html',read('site/index.html').replace('2.7','2.8'))
site('ui.css',read('site/ui.css')+"""
.facts30{background:#202720;border:1px solid #555039;border-radius:10px;padding:14px;margin:15px 0}.facts30 h4{font-size:13px;color:#c6af77;margin:12px 0 5px}.facts30 small{display:block;line-height:1.6;margin:7px 0}.facts30 .metrics{grid-template-columns:repeat(auto-fit,minmax(122px,1fr))}.facts30 .metrics>*{overflow-wrap:anywhere}.search select{max-width:100%;margin:0 0 8px}#lang30{color:#ebce86;border:1px solid #82704a;white-space:nowrap}html[lang=en] header{flex-wrap:wrap;height:auto}html[lang=en] button{line-height:1.35}html[lang=en] .metrics{grid-template-columns:repeat(auto-fit,minmax(120px,1fr))}html[lang=en] label{overflow-wrap:anywhere}
""")

