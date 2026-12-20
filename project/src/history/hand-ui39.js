// Active equipment stays in the legacy right-hand fields and spares[2].
const jump39='Jumping L1'
function name39(id){return book[id]?.[EN30?'en':'n']||tx30('空位','Empty')}
function bare39(id){return {weapon:id,up:0,aff:id?variants(book[id])[0].affinityId:0,ash:'',coat:'',correction:100}}
function copy39(o){const {weapon,up,aff,ash='',coat='',correction=100}=o;return {weapon,up,aff,ash,coat,correction}}
function left39(c){
 const id=c.spares?.[2]||''
 return c.left39?.weapon===id?c.left39:bare39(id)
}
function leftBuild39(c,l=left39(c)){
 const spares=[...(c.spares||Array(5).fill(''))];spares[2]=c.weapon
 return {...c,...l,two:false,spares}
}
function shield39(id){return !!B.items[id]?.guards39}
function partner39(a,id){
 const x=B.items[a]?.dual39?.[jump39],y=B.items[id]?.dual39?.[jump39]
 return !!(x&&y&&x[0]===y[0]&&x[2]===y[2])
}
function pairMoves39(c){
 const left=left39(c)
 if(c.two||!partner39(c.weapon,left.weapon))return []
 const right=B.items[c.weapon].dual39,other=B.items[left.weapon].dual39,out=[]
 for(const raw of B.moves[B.items[c.weapon].mv].paired){
  const key=raw[0],a=right[key],l=other[key]
  if(!a||!l||a[0]!==l[0]||a[2]!==l[2]||a[1].some((z,i)=>z[4]!==l[1][i][4]))continue
  const src=[...a[2]].map(h=>h==='L'?l:a),parts=src.map((v,i)=>v[1][i])
  const m=[key,parts.map(z=>z[1][0]),parts[0][3],raw[3],raw[4],raw[5]||null,[a[0],parts,'双持全中试算'],src.map((v,i)=>v[3][i]),src.map((v,i)=>v[4][i])]
  m.hands39=a[2];out.push(m)
 }
 return out
}
function pairCalc39(c,e,m){
 const action=actionIndex(m[0]),r=compute({...c,action}),l=compute({...leftBuild39(c),action})
 const rows=[...m.hands39].map(h=>h==='L'?l:r)
 const hits=m[6][1].map((z,j)=>{
  const a=rows[j]
  const bonus=m[0].startsWith('Running')&&c.tal.includes('A8140')||/^(Rolling|Backstep)/.test(m[0])&&c.tal.includes('A8130')?1.15:1
  return damage(e,a.dmg.map((v,i)=>v*z[1][i]*.01*a.extra[i]*bonus*(c.factors36?.[j]??1)),phys(z[3]))
 })
 const st=round(m[6][1].reduce((v,z,i)=>v+z[2]*(rows[i].mul.saAttackPowerRate||1),0))
 return {hits,st,r:{...r,lack:[...new Set([...r.lack,...l.lack])]},rows39:rows,left39:l}
}
function pairDetails39(m,calc){
 const t=tx30
 return '<div data-native><h3>'+t('双持分段 · 按全部命中估算','Dual wield · all hits assumed')+'</h3><p>'+t('右手攻击力 ','Right attack ')+calc.r.ar+'　'+t('左手攻击力 ','Left attack ')+calc.left39.ar+'</p>'+
 table([t('出手','Hand'),t('帧窗','Frames'),t('物理倍率','Physical MV'),t('直伤','Damage'),t('削韧','Stance'),t('攻击编号','Attack ID')],m[6][1].map((z,i)=>[m.hands39[i]==='L'?t('左','Left'):t('右','Right'),z[5]+'–'+z[6],z[1][0]+'%',sumHits([calc.hits[i]]),round(z[2]*(calc.rows39[i].mul.saAttackPowerRate||1)),z[0]]))+
 '<small>'+t('按各手强化、质变和附魔分别结算。帧窗来自动作资料，攻击参数取自本机，实际命中及精力扣费待核。','Each hand uses its own upgrade, affinity and coating. Animation windows and local attack parameters are estimates. Contact and stamina remain unverified.')+'</small></div>'
}
function aff39(g){
 const o=book[g.weapon],ash=B.items[g.ash]
 return variants(o).filter(w=>!g.ash||ash?.affs?.includes(w.affinityId===-1&&[50,51,53].includes(B.items[g.weapon].typ)?0:w.affinityId))
}
function max39(g){
 const w=aff39(g).find(w=>w.affinityId===g.aff)
 return w?DB.reg.reinforceTypes[w.reinforceTypeId].length-1:-1
}
function valid39(g){
 if(!g?.weapon)return g?.weapon===''&&!g.ash&&!g.coat
 if(!book[g.weapon]?.w||!Number.isInteger(g.up)||g.up<0||g.up>max39(g))return false
 if(g.ash&&!ashes(book[g.weapon]).some(x=>x.id===g.ash))return false
 if(g.coat&&(!(B.items[g.coat]?.grease||B.items[g.coat]?.enchant)||!B.items[g.weapon].enh.includes(Math.max(0,g.aff))))return false
 return g.correction==null||Number.isFinite(g.correction)&&g.correction>=100&&g.correction<=999
}
function mode39(c){
 if(c.two)return 'two'
 const l=left39(c)
 return partner39(c.weapon,l.weapon)?'pair':shield39(l.weapon)?'shield':'one'
}
function sync39(){
 b.left39=left39(b)
 b.reserve39??={}
 if(b.jump39&&mode39(b)!=='pair')b.jump39=false
 if(b.two)b.filter39=''
}
function assign39(side,g){
 if(side==='R')Object.assign(b,copy39(g))
 else{b.left39=copy39(g);b.spares[2]=g.weapon}
}
function edit39(side,k,v){
 const g=copy39(side==='R'?b:left39(b))
 if(k==='weapon'){
  assign39(side,bare39(v))
  if(side==='L'&&v)b.two=false
  if(side==='R'||!v||b.filter39&&b.filter39!==mode39(b))b.filter39=''
  b.jump39=mode39(b)==='pair'
  if(b.jump39)b.action=3
  else if(mode39(b)==='shield')b.action=5
  else if(b.action===5||b.action===3)b.action=0
 }else{
  g[k]=v
  if(k==='ash'||k==='aff'){
   if(!aff39(g).some(w=>w.affinityId===g.aff))g.aff=aff39(g)[0].affinityId
   g.coat='';g.up=Math.min(g.up,max39(g))
  }
  assign39(side,g)
 }
 F.move='';update()
}
function reserve39(i,id){
 if(id!=null){b.spares[i]=id;b.reserve39[i]=bare39(id)}
 else{
  const side=i<2?'R':'L',old=copy39(side==='R'?b:left39(b)),g=b.reserve39[i]?.weapon===b.spares[i]?b.reserve39[i]:bare39(b.spares[i])
  if(!g.weapon)return
  assign39(side,g);b.reserve39[i]=old;b.spares[i]=old.weapon
  b.two=false;b.filter39='';b.jump39=mode39(b)==='pair';b.action=b.jump39?3:mode39(b)==='shield'?5:0;F.move=''
 }
 update()
}
function style39(mode){
 b.two=mode==='two';b.filter39=['pair','shield'].includes(mode)?mode:''
 b.jump39=mode==='pair'&&mode39(b)==='pair';b.action=mode==='shield'?5:mode==='pair'?3:0
 F.move='';update()
 if(b.filter39&&mode39(b)!==mode){
  document.querySelector('#left39')?.scrollIntoView({block:'nearest'})
 }
}
function match39(){
 if(!partner39(b.weapon,b.weapon))return
 b.two=false;b.filter39='pair';assign39('L',{...copy39(b),coat:''});b.jump39=true;b.action=3;F.move='';update()
}
function launch39(move){
 syncGear()
 if(move===jump39&&!pairMoves39(b).some(m=>m[0]===move))return toast(tx30('请先装备可双持的左右手武器','Equip compatible weapons first'))
 if(!available(b).some(m=>m[0]===move)){F.mode='weapon';F.move='';go('fight');toast(tx30('此动作未收录，已打开可用动作列表','Move unavailable. Showing available moves.'));return}
 F.mode='weapon';F.move=move;b.jump39=move===jump39;b.action=actionIndex(move);store();go('fight')
}
function guard39(g){
 const t=tx30,values=B.items[g.weapon]?.guards39?.[g.aff]?.[g.up]
 if(!values)return '<small>'+t('此强化等级的防御数据待核','Guard values unavailable')+'</small>'
 return '<div class="guard39"><b>'+t('防御强度 ','Guard boost ')+values[5]+'</b><small>'+t('防御减伤率 · 本机参数估算，未计临时增益','Guard negation · estimated before buffs')+'</small>'+
 '<div>'+values.slice(0,5).map((v,i)=>'<span>'+t(elements[i],['Physical','Magic','Fire','Lightning','Holy'][i])+'<strong>'+v+'%</strong></span>').join('')+'</div></div>'
}
function handCard39(side){
 const left=side==='L',g=left?left39(b):b,t=tx30,id=g.weapon,o=book[id],shield=shield39(id)
 const filtered=left&&b.filter39
 const weapons=all.filter(y=>y.w&&(!filtered||id===y.id||(filtered==='shield'?shield39(y.id):partner39(b.weapon,y.id))))
 const opts=(a,val,empty)=> (empty?opt('',t('未装备','Empty'),val):'')+a.map(y=>opt(y.id,name39(y.id),val)).join('')
 const input=(k,title,options,num=false)=>sel(title,options,"edit39('"+side+"','"+k+"',"+(num?'+':'')+"this.value)")
 let h='<section class="hand39" data-native id="'+(left?'left39':'right39')+'"><div class="between"><h3>'+t(left?'左手 · 副手':'右手 · 主手',left?'Left hand':'Right hand')+'</h3>'+
 (left?'<div class="filters39">'+[['','全部','All'],['pair','配对','Pairs'],['shield','盾牌','Shields']].map(([f,z,en])=>btn(t(z,en),"b.filter39='"+f+"';update()",(b.filter39||'')===f?'on39':'')).join('')+'</div>':(left39(b).weapon?btn(t('左右互换','Swap hands'),'swap39()','copy39'):''))+'</div>'
 h+=input('weapon',t('装备','Equipment'),opts(weapons,id,left))

 if(left&&b.filter39&&b.filter39!==mode39(b))h+='<small class="hint39">'+(b.filter39==='shield'?t('请从左手装备列表选择盾牌。','Select a shield in the left slot.'):partner39(b.weapon,b.weapon)?t('请从左手列表选择配对武器。','Select a compatible left weapon.'):t('当前主手没有可核对的双持跳劈，请更换主手。','No verified pairing for this right weapon.'))+'</small>'
 if(left&&!o&&partner39(b.weapon,b.weapon)&&b.filter39!=='shield')h+=btn(t('左手装备同款（需第二把）','Equip a second copy'),'match39()','copy39')
 if(left&&o&&b.filter39==='pair'&&!partner39(b.weapon,id)&&partner39(b.weapon,b.weapon))h+=btn(t('左手改为同款（需第二把）','Replace with second copy'),'match39()','copy39')
 if(!o)return h+'<p class="empty39">'+t('副手空着时，右手可单手或双手握持。左手装备后，可单独设置强化、质变和战灰。','Equip an offhand to set its upgrade, affinity and skill independently.')+'</p></section>'
 const v=aff39(g),max=max39(g),list=ashes(o),x=B.items[id]
 const r=compute(left?leftBuild39(b):b)
 h+='<div class="fields39">'+input('up',t('强化','Upgrade'),Array.from({length:max+1},(_,i)=>opt(i,'+'+i,g.up)).join(''),true)+input('aff',t('质变','Affinity'),v.map(w=>opt(w.affinityId,t(affinities[w.affinityId]||'固有',['Standard','Heavy','Keen','Quality','Fire','Flame Art','Lightning','Sacred','Magic','Cold','Poison','Blood','Occult'][w.affinityId]||'Unique'),g.aff)).join(''),true)+'</div>'
 h+=input('ash',t('战灰','Ash of War'),opt('',t(!o.art||/dummy/i.test(o.art)?'原配 · 未装战灰':o.art,Object.keys(DB.dict30).find(k=>DB.dict30[k]===o.art)||'Default skill'),g.ash)+opts(list,g.ash,false))
 if(x.enh.includes(Math.max(0,g.aff)))h+=input('coat',t('附魔','Coating'),opts(all.filter(y=>B.items[y.id]?.grease||B.items[y.id]?.enchant),g.coat,true))
 else h+='<label>'+t('附魔','Coating')+'<span class="locked39">'+t('当前装备或质变不适用','Unavailable with this affinity or equipment')+'</span></label>'
 if(B.items[g.coat]?.enchant)h+='<label>'+t('单属性补正','Single-stat scaling')+'<input type="number" min="100" max="999" value="'+(+g.correction||100)+'" onchange="edit39(\''+side+'\',\'correction\',Math.min(999,Math.max(100,+this.value)))"></label>'
 h+='<div class="stats39"><span>'+t('攻击力','Attack')+' <b>'+r.ar+'</b></span><span>'+t('增益后','Buffed')+' <b>'+r.power+'</b></span><span>'+t('重量','Weight')+' <b>'+o.weight+'</b></span></div>'
 if(r.lack.length)h+='<p class="warn">'+t('需求不足 ','Requires ')+r.lack.map(k=>t(attributes[3+keys.indexOf(k)],k.toUpperCase())+' '+r.w.requirements[k]).join(' · ')+'</p>'
 if(shield)h+=guard39(g)
 if(left&&!b.two&&!shield&&!partner39(b.weapon,id))h+='<small>'+t('这组武器没有匹配的双持跳劈记录。选择「配对」可筛选已收录组合。','No matching paired jump. Use Pairs to filter supported combinations.')+'</small>'
 if(left&&b.two)h+='<small>'+t('双手正握右手武器，左手只计负重。','Right weapon held in both hands. Offhand counts toward load.')+'</small>'
 return h+'</section>'
}
function rack39(){
 const t=tx30,mode=mode39(b),pair=mode==='pair',shield=mode==='shield',l=left39(b)
 const controls=[['one','单手轻击','One-hand R1'],['two','双手共握','Two-hand right'],['pair','双持跳劈','Dual jump'],['shield','持盾反击','Sword & shield']]
 const move=b.jump39&&pair?jump39:labels[b.action]||labels[0]
 const options=moves.map((n,i)=>opt(labels[i],t(n,labels[i]),move)).join('')+(pair?opt(jump39,t('双持跳劈 · 跳跃 L1','Dual jumping L1'),move):'')
 const info=b.filter39==='shield'&&!shield?t('请先在左手选择盾牌。','Pick a shield for the left hand.'):b.filter39==='pair'&&!pair?t('请先在左手选择配对武器。','Choose a compatible left weapon.'):b.two?t('双手握同一件右手装备，不使用左手攻击。','Both hands hold the right weapon.'):pair?t('双持已配对。跳跃 L1 分别计算左右手，R1 / R2 只算右手。','Paired. Jumping L1 uses both hands. R1/R2 use the right weapon.'):shield?t('盾牌负责格挡，防御反击由右手武器出招。','Block with the shield, then counter with the right weapon.'):l.weapon?t('两手独立装备，未匹配双持动作。','Independent weapons. No paired move matched.'):t('单手使用右手武器。','Right weapon in one hand.')
 const pending=(b.filter39==='pair'&&!pair)||(b.filter39==='shield'&&!shield)
 const r=compute(b)
 return '<div class="rack39" data-native><div class="toolbar39"><b>'+t('武器与握持','Weapons & grip')+'</b><span class="load39">'+t('总负重 ','Load ')+r.weight+' / '+r.capacity+' · '+t(r.roll,({轻:'Light',中:'Medium',重:'Heavy',超重:'Overloaded'})[r.roll])+'</span>'+controls.map(([k,z,en])=>btn(t(z,en),"style39('"+k+"')",(b.filter39&&mode!==b.filter39?b.filter39:b.two?'two':b.jump39?'pair':shield&&b.action===5?'shield':'one')===k?'on39':'')).join('')+'</div><div class="hands39">'+handCard39('R')+handCard39('L')+'</div>'+
 '<section class="move39"><div><b>'+info+'</b>'+sel(t('预览动作','Preview move'),options,"b.jump39=this.value==='Jumping L1';b.action=actionIndex(this.value);F.move=this.value;update()")+'</div>'+(pending?btn(t('取消筛选','Clear filter'),"style39('one')"):btn(t('模拟','Simulate')+' · '+(move===jump39?t('双持跳劈','Dual jump'):t(moves[b.action],move)),"launch39('"+move+"')",'primary'))+'</section>'+
 '<details class="reserve39"><summary>'+t('备用装备','Reserve weapons')+' · '+[0,1,3,4].filter(i=>b.spares[i]).length+'/4　'+t('仅计负重，换入后可编辑','Weight only until swapped in')+'</summary><div class="hands39">'+[0,1,3,4].map(i=>'<div>'+sel(t(['右二','右三','','左二','左三'][i],['Right 2','Right 3','','Left 2','Left 3'][i]),opt('',t('未装备','Empty'),b.spares[i])+all.filter(o=>o.w).map(o=>opt(o.id,name39(o.id),b.spares[i])).join(''),'reserve39('+i+',this.value)')+(b.spares[i]?btn(t('换入','Swap in'),'reserve39('+i+')'):'')+'</div>').join('')+'</div></details></div>'
}
function pairStance39(c,r){
 const m=pairMoves39(c).find(m=>m[0]===jump39)
 return m?round(m[6][1].reduce((v,z)=>v+z[2],0)*(r.mul.saAttackPowerRate||1)):'—'
}
function fightHands39(){
 const t=tx30,l=left39(b)
 return '<div data-native class="fightHands39"><div class="between"><span>'+t('左手 ','Left ')+esc(name39(l.weapon))+(l.weapon?' +'+l.up:'')+'</span>'+btn(t('调整左右手','Edit hands'),"go('build')")+'</div>'+
 (shield39(l.weapon)&&!b.two?guard39(l):'')+'</div>'+
 sel(t('右手','Right')+' +'+b.up,choices(all.filter(o=>o.w),b.weapon,false),'setWeapon(this.value);F.move="";fight()')+
 sel(t('握持','Grip'),opt(0,t('单手使用 / 左右手配合','One hand / paired'),+b.two)+opt(1,t('双手共握右手武器','Two-hand right'),+b.two),'b.two=!!+this.value;F.move="";fight()')
}

function swap39(){
 const l=left39(b),r=copy39(b)
 if(!l.weapon)return
 assign39('R',l);assign39('L',r);b.two=false;b.filter39=''
 b.jump39=mode39(b)==='pair';b.action=b.jump39?3:mode39(b)==='shield'?5:0;F.move='';update()
}

