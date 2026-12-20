exec(open('../../work/dom30.py',encoding='utf-8-sig').read().split(' for tab')[0]+"""
 for cmd in ["F.target=targets.findIndex(e=>+e.id===21100072);go('fight');add31()","F.mode='skill';setWeapon('W3180000');fight();scenario[0]=1;fight();add31()","F.mode='spell';fight()","go('build');b.crit=true;b.time=25;b.tal[0]='A8230';update()","go('book');show('W3000000')","show('A2080')","audit28()"]:
  ev(cmd)
  print(ev('''()=>{let w=document.createTreeWalker(document.querySelector('dialog[open]')||app,NodeFilter.SHOW_TEXT),a=[];while(w.nextNode()){const t=w.currentNode;if(/[一-龥]/.test(t.data)&&!t.parentElement.closest('option,#results,details:not([open])'))a.push(t.data.trim().slice(0,100))}return [...new Set(a)].slice(0,8)}'''))
 br.close()
""")

