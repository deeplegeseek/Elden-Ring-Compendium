const EN30=localStorage.getItem('desk.locale')==='en'
const tx30=(zh,en)=>EN30?en:zh
function change30(){
 localStorage.setItem('desk.locale',EN30?'zh':'en')
 if(typeof page!=='undefined'&&location.pathname.startsWith('/book')){store();saveFight();sessionStorage.setItem('page30',page)}
 location.reload()
}
function mount30(data,atlas=false){
 const button=document.createElement('button')
 button.id='lang30';button.textContent=tx30('English','简体中文')
 button.setAttribute('aria-label','English / 简体中文');button.onclick=change30
 document.documentElement.lang=tx30('zh-CN','en')
 if(atlas){
  button.style.cssText='position:fixed;right:14px;top:calc(50% + 32px);z-index:101;color:#e0c284;background:#181818;border:1px solid #867351;border-radius:8px;padding:9px;cursor:pointer'
  document.body.append(button)
 }else{
  document.querySelector('header').append(button)
  document.title=tx30('法环研习录','Elden Ring Compendium')+' 1.01'
 }
 const labels=Object.fromEntries(WORDS30.trim().split('\n').map(s=>s.split('=')))
 labels['四层统计']='All layers';const exact=new Map(),reverse=new Map(),key=s=>s.trim().replace(/\s+/g,' ')
 for(const [en,zh] of Object.entries(data.dict30)){exact.set(key(zh),en);reverse.set(key(en),zh)}
 for(const o of Object.values(data.items)){
  exact.set(key(o.n),o.en)
  for(const k of ['info','desc'])if(o[k]&&o[k+'EN'])exact.set(key(o[k]),o[k+'EN'])
  if(o.detail29&&o.numbers30)exact.set(key(o.detail29),o.numbers30.flatMap(g=>g[3].map(a=>a[1]+' '+a[2])).join(' · '))
 }
 for(const [zh,en] of Object.entries(labels))exact.set(key(zh),en)
 const common={Locations:'地点',Landmarks:'地标',Items:'物品',Weapons:'武器',Armor:'防具',Talismans:'护符',Enemies:'敌人',Bosses:'首领',Boss:'首领',NPCs:'角色',Materials:'材料',Merchants:'商人',Collectibles:'收集品',Other:'其他',Miscellaneous:'其他',Search:'搜索','Show All':'全部显示','Hide All':'全部隐藏','Sites of Grace':'赐福','Site of Grace':'赐福',Dungeons:'地下城',Caves:'洞窟',Maps:'地图',Filter:'筛选',Filters:'筛选','Show all':'全部显示','Hide all':'全部隐藏',Completed:'已完成',Complete:'完成','Mark as Complete':'标记完成','Search...':'搜索…'}
 for(const [en,z]of Object.entries(common))reverse.set(en,z)
 const phrases=Object.entries(labels).filter(([k])=>k.length>4).sort((a,b)=>b[0].length-a[0].length)
 const parts=Object.keys(labels).filter(x=>x.length>1&&/^[一-龥]+$/.test(x)).sort((a,b)=>b.length-a.length)
 const token=new RegExp(parts.join('|'),'g')
 const translate=s=>{
  const t=key(s);if(!t)return s
  if(!EN30)return atlas&&reverse.has(t)&&!/[一-龥]/.test(t)?s.replace(s.trim(),reverse.get(t)):s
  if(!/[一-龥]/.test(t))return s
  let v=exact.get(t)
  if(!v){
    v=t
    if(t.length>4)for(const [a,b]of phrases)if(v.includes(a))v=v.replaceAll(a,' '+b+' ')
    v=v.replace(/[一-龥]+/g,m=>exact.get(m)||m.replace(token,k=>' '+labels[k]+' ')).replace(/\s+/g,' ').trim()
    if(/[一-龥]/.test(v))return s
  }
  return s.slice(0,s.indexOf(s.trim()))+v+s.slice(s.trimEnd().length)
 }
 const walk=el=>{
  if(el.nodeType===3){
   const p=el.parentElement
   if(!p||p.closest('script,style,textarea,[data-native],#lang30')||p.isContentEditable)return
   const s=el.data,t=translate(s)
   if(s!==t){if(p.tagName==='OPTION'&&!p.hasAttribute('value'))p.value=s;el.data=t}
   return
  }
  if(el.nodeType!==1||el.matches('script,style,textarea,[data-native],#lang30'))return
  for(const k of ['title','placeholder','aria-label'])if(el.hasAttribute(k)){
   const v=el.getAttribute(k),t=translate(v);if(v!==t)el.setAttribute(k,t)
  }
  for(const c of el.childNodes)walk(c)
 }
 if(EN30||atlas){
  walk(document.body)
  new MutationObserver(rs=>{for(const r of rs){if(r.type==='childList')r.addedNodes.forEach(walk);else walk(r.target)}}).observe(document.body,{subtree:true,childList:true,characterData:true})
 }
}


const WORDS30="法环研习录=Elden Ring Compendium\n物品图鉴=Items\n配装模拟=Build planner\n战斗模拟=Combat\n敌人图鉴=Enemies\n方案对比=Compare builds\n交界地拾遗=Maps & loot\n数据说明=Data notes\n全部=All\n收藏=Favorites\n已收藏=Saved\n武器=Weapons\n防具=Armor\n护符=Talismans\n灵药=Crystal tears\n战灰=Ashes of War\n魔法=Sorceries\n祷告=Incantations\n骨灰=Spirit ashes\n弹药=Ammunition\n强化材料=Upgrade materials\n制作材料=Crafting materials\n追忆=Remembrances\n大卢恩=Great Runes\n道具=Goods\n中文、英文、效果或编号=Search by name, effect or ID\n仅看可定位=Mapped only\n条记录=entries\n未找到物品，请清空搜索或切换分类。=No matches. Clear your search or change category.\n加入配装=Equip\n作为附魔加入配装=Apply coating\n游戏说明=In-game description\n获取位置=Locations\n原始战技=Default skill\n战技=Skill\n类型=Type\n属性=Attribute\n重量=Weight\n持续时间=Duration\n基础攻击=Base attack\n初始面板=Base stats\n动作削韧=Stance damage\n强韧度=Poise\n减伤率=Negation\n防御减伤=Guarded negation\n防御=Defense\n减伤=Negation\n需求=Required\n补正=Scaling\n头部=Head\n身体=Body\n手部=Hands\n腿部=Legs\n头=Head\n身=Body\n手=Hands\n腿=Legs\n手部防具=Gauntlets\n生命力=Vigor\n集中力=Mind\n耐力=Endurance\n力气=Strength\n灵巧=Dexterity\n智力=Intelligence\n信仰=Faith\n感应=Arcane\n生命上限=Max HP\n精力上限=Max stamina\n专注上限=Max FP\n负重上限=Equip load\n生命=HP\n专注=FP\n精力=Stamina\n物理=Physical\n魔力=Magic\n火=Fire\n雷=Lightning\n圣=Holy\n毒=Poison\n猩红腐败=Scarlet rot\n腐败=Rot\n出血=Bleed\n冻伤=Frost\n睡眠=Sleep\n永眠=Eternal sleep\n发狂=Madness\n咒死=Death blight\n打击=Strike\n斩击=Slash\n突刺=Pierce\n普通=Standard\n削韧=Stance damage\n永眠累积=Eternal sleep buildup\n初始异常累积（当前裸点）=Base status buildup at current stats\n握持=Grip\n单手=One-handed\n双手=Two-handed\n轻击首段=First light\n重击首段=First heavy\n蓄满重击=Charged heavy\n跳跃轻击=Jump light\n跳跃重击=Jump heavy\n防御反击=Guard counter\n基础数值=Base values\n初始面板=Base stats\n记忆格=Slots\n满强化基础攻击=Max-upgrade base attack\n高度=Height\n查拾取状态=Check loot\n攻略标记=Guide marker\n地表=Surface\n地下=Underground\n灰城=Ashen Capital\n幽影之地=Realm of Shadow\n暂未关联可靠坐标。商店、任务或随机掉落可能没有固定拾取点。=No verified coordinates. Check shops, quests or random drops.\n攻略标记与游戏固定点可能指向同一处。存档状态仅覆盖固定点。=Guide markers and fixed pickups can overlap. Save checks cover fixed pickups only.\n参数按 PvE 列示，触发条件见物品说明。只展示已识别字段。=PvE values. See the description for conditions. Only identified fields are shown.\n按所列攻击段全命中合计。展开逐段表查看来源。标有候选的动作仍需核实，空白表示缺少记录。=Totals assume all hits connect. Expand hit details for sources. Blank cells have no data.\n出身与加点=Origin and attributes\n出身=Origin\n流浪骑士=Vagabond\n剑士=Warrior\n勇者=Hero\n盗贼=Bandit\n观星者=Astrologer\n预言家=Prophet\n密探=Confessor\n武士=Samurai\n囚犯=Prisoner\n无用之人=Wretch\n右列含装备和限时加成。切换出身会重置加点。=The right column includes gear and temporary effects. Changing origin resets attributes.\n重置=Reset\n保存方案=Save build\n保存到本机=Save locally\n保存=Save\n重置当前配装？=Reset this build?\n主手与动作=Main hand and moves\n当前主手=Main hand\n质变=Affinity\n强化=Upgrade\n标准=Standard\n厚重=Heavy\n锋利=Keen\n优质=Quality\n火焰=Fire\n焰术=Flame Art\n雷电=Lightning\n神圣=Sacred\n寒冷=Cold\n血=Blood\n神秘=Occult\n固有=Unique\n附魔=Coating\n未装备=None\n动作=Move\n单属性补正=Single-stat scaling\n灵药与增益=Physick and buffs\n露滴=Tear\n光环=Aura\n已过时间=Elapsed time\n满血条件=Full HP\n低血量条件=Low HP\n附近出血=Nearby blood loss\n附近中毒或腐败=Nearby poison or rot\n泡状露滴首击=First hit with bubble\n连击档位=Successive hits tier\n瞬防层数=Deflect stacks\n附近睡眠 / 永眠已触发=Nearby sleep triggered\n档=tier\n层=stacks\n左右手六槽 · 当前主手为右一=Weapon slots · right 1 is active\n右二=Right 2\n右三=Right 3\n左一=Left 1\n左二=Left 2\n左三=Left 3\n当前质变或武器不接受常规附魔。=This weapon or affinity cannot take a standard coating.\n需求不足=Requirements not met\n增益折算=Buffed AR\n动作折算=Move-adjusted AR\n精力恢复加值=Stamina regen bonus\n增益后=Buffed\n施法补正=Spell scaling\n比较全部质变=Compare affinities\n同条件质变对比=Compare affinities at current stats\n负重=Load\n轻=Light\n中=Medium\n重=Heavy\n超重=Overloaded\n折算值不含招式倍率或敌人防御，不等同实际伤害。=AR excludes motion values and target defenses.\n条件与恢复=Conditional recovery\n有效击杀次数=Eligible kills\n有效致命触发次数=Critical triggers\n佩戴整秒数=Seconds equipped\n理论累计恢复=Total recovery\n按每次向下取整，不扣溢出。触发次数由你输入。=Rounded down per trigger. Overhealing included. Enter trigger count manually.\n名称、地区、NPC 或配置编号=Name, area, NPC or character ID\n只看标为 Boss 的记录=Bosses only\n条地区及阶段记录=area and phase records\n未找到匹配记录=No matching record\n配置=Character\n周目=Journey\n幽影树庇佑=Scadutree Blessing\n失衡阈值=Stance threshold\n恢复延迟（秒）=Recovery delay (s)\n本机地图与防具配置=Local map and armor\n部位=Slot\n装备=Gear\n编号=ID\n核验状态=Review status\n参数已核=Parameters checked\n减伤已核=Negation checked\n减伤核对=Negation review\n待核=Unverified\n已核=Checked\n仅待核=Unverified only\n机制待核=Mechanics pending\n来源待核=Source pending\n争议复核=Disputed entries\n数据核验=Data review\n原 36 项复核=Original 36 cases\n历版规则核对=Patch comparison\n调整配装=Edit build\n选择敌人=Choose enemy\n攻击类型=Attack type\n武器攻击=Weapon attack\n魔法与祷告=Spells\n当前战技与派生=Skill and variants\n动画参数=Animation data\n动作间隔（秒）=Interval (s)\n动作间隔=Move interval\n加点与装备建议=Stat and gear suggestions\n追加点数=Points to add\n按当前目标推荐加点=Optimize for target\n推荐护符与灵药=Suggest talismans and tears\n比较候选武器=Compare weapons\n预计直伤=Estimated damage\n预计击杀次数=Hits to kill\n每次失衡所需动作=Moves to stagger\n直伤=Direct damage\n单次直伤=Damage per move\n组合直伤=Combined damage\n组合削韧=Combined stance damage\n面板异常=Status buildup\n逐段核验=Hit breakdown\n规则=Regulation\n段=Hit\n帧=Frames\n倍率=Multiplier\n攻击=Attack\n命中=Hit\n命中次数=Hits\n本机参数=Local parameters\n本机动画事件=Local animation events\n按动作衔接帧估算间隔=Estimate interval from recovery\n自选命中组合=Custom hits\n来源=Source\n判定=Judge\n首帧=Start\n末帧=End\n次数=Count\n初击=Initial\n单次伤害=Damage per hit\n来源待核=Source pending\n分类=Category\n名称、编号或证据=Name, ID or evidence\n未设常规阈值=No standard threshold\n零值待核=Zero under review\n试算生命=Scenario HP\n共享血条=Shared HP bar\n独立血条=Separate bar\n阶段=Phase\n整场试算=Encounter estimate\n本次模拟生命占比=Starting HP percentage\n清空=Clear\n删除=Delete\n载入=Load\n选用=Use\n名称=Name\n全图攻略=Map guide\n存档查漏=Save checker\n研习录=Compendium\n共用本机高清地图，手动勾选和存档状态相互独立。=One offline HD map. Manual progress and save status are independent.\n读取已选择的存档，按角色定位未拾取白点。=Locate uncollected items for the selected character.\n搜索攻略标记，记录收集进度。=Search markers and track progress.\n地图指南=Map guide\n官网评论=Community\n筛选=Filters\n收起=Collapse\n隐藏标记=Hide markers\n恢复标记=Show markers\n角色=Character\n状态=Status\n类别=Category\n未拾取=Uncollected\n已拾取=Collected\n未知=Unknown\n重读存档=Reload save\n当前筛选点位=Filtered pickups\n导入进度=Import progress\n导出进度=Export progress\n地图层级=Map layers\n切换地图=Switch layer\n滚轮缩放，拖动平移；点击点位查看详情。=Scroll to zoom, drag to pan and click a marker for details.\n法术=Spell\n施法工具=Catalyst\n无=None\n法术学派=School\n免疫=Immune\n抗性=Resistance\n物=Physical\n魔=Magic\n受到的强韧伤害=Poise damage taken\n每秒=per second\n时长=Duration\n秒=s\n伤害=damage\n承伤=damage taken\n复核=Review\n攻击力=Attack power\n特效未计入=Effect excluded\n未触发=Inactive\n未定=Unknown\n总计=Total\n本机=Local\n单发=Single shot\n射击=Shot\n挥击=Strike\n基础=Base\n重击=Heavy\n轻击=Light\n蓄满=Charged\n跑动=Running\n翻滚=Rolling\n后撤=Backstep\n跳跃=Jumping\n全图=World\n使用说明=Help\n暂无说明=No description\n攻击提高=Attack up\n特殊动作=Unique moves\n效果时长=Duration\n效果=Effect\n战利品组=Item lot\n有效=Active\n攻击段=Hit\n详情=Details\n条=entries\n项=items\n次=times\n级=level\n第=No.\n最大生命=Max HP\n武器类型=Weapon class\n法术类型=Spell type\n防御力=Defense\n增加=Increase\n减少=Reduce\n生效=Active\n生命变化=HP change\n消耗=Cost\n能力加成=Scaling\n减伤已核=Negation checked\n继续配装=Edit build\n保存在当前浏览器与端口。点击载入后可调整并另存。=Builds are saved in this browser on this port. Load a build to edit and save a copy.\n在配装模拟中保存第一份方案=Save your first build in the build planner.\n已保存，可前往方案对比=Saved. Open Compare builds to review it.\n删除该方案？=Delete this build?\n操作=Actions\n等级=Level\n强韧=Poise\n异常=Status\n面板=Stats\n首轮阈值=Initial threshold\n参考命中=Estimated hits\n地图=Map\n搜索=Search\n物品名 / 地图编号=Item or map ID\n数据与边界=Data and limitations\n正在加载=Loading\n其他=Other\n首领=Boss\n标记=Marker\n赐福=Site of Grace\n武器 AR=Weapon AR\n特殊=Special\n重置当前配装=Reset current build\n每秒恢复=Recovery per second\n自动=Auto\n持续=Duration\n共=Total\n预估=Estimate\n效果或编号=Effect or ID\n精力恢复速度=Stamina recovery\n秒后=seconds later\n命中效果包（每段）=Hit effects per segment\n物理对敌承伤=Physical damage taken in PvE\n防御反击=Guard counter\n实际=Actual\n近战=melee\n生效时间=Time active\n基础生命已核=Base HP checked\n一周目生命已复算=NG HP recalculated\n曲线=Curve\n本机动画=Local animation\n参数=Parameters\n战技与派生=Skill and variants\n默认=Default\n动画=Animation\n攻击编号=Attack ID\n层数=Stacks\n范围=Range\n状态异常=Status\n攻击属性=Damage type\n战技名称=Skill name\n段序=Hit order\n挥击=Strike\n盾牌=Shield\n法术与祷告=Spells\n单次=Single\n直伤 / 秒=Damage per second\n削韧 / 秒=Stance damage per second\n按相同动作重复、目标普通部位、无恢复、无转阶段估算。状态爆发、持续掉血、增益到期和换招未纳入击杀次数。空白削韧表示没有对应动作数据。=Repeat hits on a normal body part. No healing, transitions, status bursts, damage over time or buff expiry. Blank stance data is unknown.\n先满足需求，再以当前目标直伤为优先进行逐点搜索。结果是局部建议。=Meets requirements first, then maximizes direct damage one point at a time. This is a local estimate.\n六槽计重。右一用于攻击，左一参与部分法术被动。战灰限制质变，不自动把技能倍率套入普通攻击。=Weight includes six slots. Right 1 attacks. Left 1 contributes some spell passives. Skills constrain affinity.\n六槽计重=All slots count toward load\n计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。露滴副作用、回血和持续伤害未模拟。=Includes all weapons, armor and talismans. Buffs start together. Conditional effects are only partially supported.\n计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。条件恢复独立估算，未模拟持续伤害和部分露滴副作用。=Includes six weapon slots, armor and talismans. Effects start together. Recovery is estimated separately. Some effects are excluded.\n按记录统计，同一对象可能涉及多个字段。已核限于列出的本机参数。76 条倍率总和差异与 14 条段序差异分列。来源为本机 1.17.3 和 Fextralife Motion Values。=Counts are per field. The 76 total differences and 14 hit-order differences are separate. Sources: local 1.17.3 and Fextralife Motion Values.\n使用者效果=User effect\n单属性补正=Single attribute scaling\n空=Empty\n简体中文=Simplified Chinese\n滚轮缩放，拖动平移；点击点位查看物品、高度和地图编号。=Scroll to zoom. Drag to pan. Click a marker for item, height and map ID.\n白：未拾取（含尚未到达的地区）　绿：已拾取　金：未知。统计只覆盖已成功建立映射的固定宝物。=White: uncollected. Green: collected. Gold: unknown. Only mapped fixed pickups are counted.\n用这件武器模拟=Simulate weapon\n动作特征=Moveset\n未确认专属动作=No unique move confirmed\n动作组=Move group\n查看当前战技与派生=View skill and variants\n展开单手、双手逐段攻击倍率=Show one-handed and two-handed motion values\n各段倍率=Motion values\n依据=Evidence\n一致=Match\n防御强度=Guard boost\n最高强化=Max upgrade\n经过秒数=Elapsed seconds\n击杀敌人=Enemy killed\n周围发狂=Nearby madness\n召唤灵魂死亡=Spirit death\n致命一击后=After critical\n目标已沾油=Oiled target\n身处魔法之境=Inside Terra Magica\n进入战斗模拟=Simulate combat\n按全部命中估算，帧号取自动画事件。=All hits assumed. Frames are from animation events.\n按一周目、每次 100% 状态倍率、不衰减估算。实际多段招式倍率及触发后的抗性会变化。=Assumes NG with 100% buildup and no decay. Multihits and later resistances vary.\n武器需求不足，按惩罚补正模拟。=Requirements not met. Scaling penalties applied.\n分阶段记录=Phase record\n切换形态=Form change\n异常抗性与失衡取自一周目表。后续周目只估算生命与防御，未转换异常阈值。不同阶段分列。=Status and stance values are from NG. Later journeys only scale HP and defense. Phases are listed separately.\n作为模拟目标=Set target\n按全部命中估算=All hits assumed\n帧号取自动画事件=Frames from animation events\n当前裸点=Current base attributes\n初始异常累积=Initial buildup\n施法补正=Spell scaling\n法术学派=Spell school\n独立攻击段=Attack segment\n该段命中数=Hits for this segment\n可蓄力且已蓄满（葛孚雷肖像）=Fully charged (Godfrey Icon)\n模拟施法伤害=Calculate spell damage\n查看施法与效果=View spell effects\n普通精力=Base stamina\n智=INT\n信=FAI\n感=ARC\n命中段=Segment\n本次精力=Stamina cost\n官网耗蓝（括号含追加消耗）=Wiki FP (additional cost in parentheses)\n施法属性不足。以下只展示公式预览，当前配装不能正常施放。=Requirements not met. Formula preview only.\n各属性为单段倍率 %。不同编号可能对应蓄力、爆炸或持续段，不能直接相加。=Values are percentages per hit. Different IDs may represent charged, explosion or recurring hits. Do not sum them automatically.\n与同类多数武器的动画编号不同=Animations differing from class majority\n与同类常见序列不同的段落=Sequences differing from class majority\n按同动作有记录的武器比较，超过半数使用同一编号才设为参照。编号差异不代表该武器独占。=The reference animation must appear on over half of comparable weapons. A different ID does not imply exclusivity.\n比较段数、倍率和物理属性。差异不一定代表独有动画。=Hit count, motion values and damage type are compared. Differences need not imply unique animations.\n本机动作组=Local move group\n本机动画与行为参数对应=Local animation and behavior mapping\n法术与祷告=Spells\n单次生命变化=HP per trigger\n单次专注变化=FP per trigger\n技能=Skill\n配置编号=Character ID\n效果参数=Effect values\n判断=Finding\n换用=Switch\n条件未满足=Condition not met\n条件减伤未计入=Conditional reduction excluded\n来自=From\n可用=Available\n说明=Notes\n本机规则=Local regulation\n上限=Limit\n命中组合=Hit selection\n列出=Listed\n选择=Choose\n查看=View\n进入=Open\n免疫=Immune\n角色配置=Character\n承受倍率=Incoming multiplier\n当前位置=Current location\n剩余=Remaining\n次动作=moves\n上次=Previous\n主手=Main hand\n武器与装备=Gear\n独立=Separate\n本机数据=Local data\n已结束=Expired\n未命中=Miss\n护符与灵药=Talismans and tears\n方案=Build\n攻击动作=Attack\n敌人=Enemy\n地图切换=Map selection\n角色等级=Character level\n当前筛选显示=Showing\n个点=markers\n对应固定点=Fixed pickups\n导入=Import\n导出=Export\n隐藏全部=Hide all\n显示全部=Show all\n地图与攻略=Map and guide\n重新加载=Reload\n全图攻略的手动进度与存档判定相互独立。切换模式时保留地图层，两边共用本机高清地图。=The modes share map layers but keep manual and save progress separate.\n两种模式=Two modes\n在线地图与完整攻略=Online map and guide\n进入评论区=Comments\n官网评论=Comments\n滤镜=Filters\n固定拾取点地图=Fixed loot map\n未拾取点=Uncollected\n类别筛选=Categories\n进度=Progress\n白点=Uncollected\n手动进度=Manual progress\n搜索标记=Search markers\n未分类=Uncategorized\n与罗蕾塔的战镰共享特殊轻击，重击沿用常规戟动作=Shares light attacks with Loretta's War Sickle. Standard halberd heavy attacks.\n具有区别于常规特大剑的轻击连段=Alternative colossal sword light chain\n双手轻击使用特殊连段=Special two-handed light chain\n轻击连段包含刺击和斩击=Light attacks mix thrusts and slashes\n重击及双手翻滚、蹲下攻击为刺击=Heavy and two-handed rolling or crouching attacks thrust\n重击快速连续突刺两次=Two quick thrusts on heavy attack\n重击挥出前带防御判定，蓄力可延长防御=Guards during heavy attack startup. Charging extends the guard.\n重击有独特突刺=Unique heavy thrust\n为当前右手武器装入战灰=Apply to current weapon\n当前主手不匹配该战灰。=Incompatible with the current weapon.\n施法工具单独选择，不自动变更配装负重。只支持部分流派被动。命中数按当前攻击编号计算，持续、分裂和爆炸需按阶段分别查看。=Catalyst selection does not affect equipment weight. Some school passives are supported. Inspect separate hits for splits, explosions or repeated damage.\n本机效果参数（可能含施法、命中及后续阶段）=Local effects (cast, impact and follow-ups)\n查看 35 项战技机制=Review 35 skill mechanics\n选中段直伤=Selected hit damage\n按实际命中填写次数。各行可能是不同派生、无 FP 分支或同一弹道的不同阶段。=Enter actual hit counts. Rows may be variants, no-FP attacks or stages of one projectile.\n同名战技需核对攻击编号。=Check attack IDs for shared names.\n倍率和基础值按物理、魔力、火、雷、圣排列。独立攻击按本机强化倍率、属性曲线及战技覆盖表估算，补正后基础攻击尚未计入增益和敌方防御。共用攻击 ID 的行名仅供参考。=Order: physical, magic, fire, lightning, holy. Scaled base damage excludes buffs and defense. Labels for shared IDs are approximate.\n行为=Behavior\n基础值=Base\n派生=Variant\n补正后基础攻击=Scaled base\n本体=Main\n观察力=Discovery\n按本机动画判定号检索。名称取自本机，按攻击编号和适用武器关联。同组推定仅供参考。=Look up animations by judge ID. Matches inferred from the same group are tentative.\n当前战技与此动画不匹配，以下只列动画参数。切换到相应武器或战灰可模拟。=Equip a matching weapon or skill to simulate this animation.\n攻击编号对应=Attack ID match\n触发与结束时间分列=Trigger and expiry shown separately\n单页=Page\n单页仍有差异=Page differs\n网站=Wiki\n延迟=Delay\n两份合用时延迟 3.3 秒，圣基础攻击 1750。单用为 800。弹道寿命均为 0.3 秒，不计入触发延迟。=Both tears: 3.3 s trigger delay, 1750 base holy damage. One tear: 800. Projectile lifetime (0.3 s) is separate.\n格=Slots\n物伤害=Physical damage\n物承伤=Physical taken\n魔伤害=Magic damage\n魔承伤=Magic taken\n火伤害=Fire damage\n火承伤=Fire taken\n雷伤害=Lightning damage\n雷承伤=Lightning taken\n圣伤害=Holy damage\n圣承伤=Holy taken\n精力恢复加值=Stamina recovery bonus\n材料=Materials\n条件分支=Conditional branch\n各属性为单段倍率=Motion value by damage type\n数值=Values\n普通重击 125%（1010100）。1010125 的 50% 属于跑动重击，已计入。外部差异原因待核。=Heavy attack 125% (1010100). The 50% hit 1010125 belongs to running heavy and is included. Wiki discrepancy unresolved.\n仅估算近战挥击，实际触发分支待核。卡利亚权杖使用通用法杖组。施法请另选魔法与祷告。=Melee estimate. Exact branches unverified. The Carian Regal Scepter uses the staff group. For casting, select Spells.\n单发估算 · 武器攻击加弹药基础攻击。削韧按弹药参数试算。射距衰减、额外爆炸、连发、状态触发和弹药补正待核。上方异常仅为武器面板。=One shot with base ammunition. Range falloff, explosions, volleys, status and ammo scaling are unverified.\n整场试算 · 同一武器动作=Encounter estimate · repeat one move\n仅展示该记录。阶段起始值及衔接待核。=Individual record only. Starting HP and phase transitions unverified.\n本机基础耐久字段为 −1，快照无有效阈值。停用常规失衡次数推算，不排除特殊事件。=Local durability is −1. No standard stagger count is estimated.\n当前战技与派生=Skill and follow-ups\n耗尽试算生命所需次数=Hits for scenario HP\n一次攻击=One hit\n目标=Target\n敌方=Enemy\n本机地图=Local map\n说明与限制=Notes\n本机效果=Local effects\n类型筛选=Filter\n当前地图=Current map\n模式=Mode\n所有=All\n未收集=Uncollected\n已收集=Collected\n独立判断=Independent check\n使用说明=Help\n"

fetch('/book/data.json').then(r=>r.json()).then(d=>mount30(d,true));
(()=>{
 const q=new URLSearchParams(location.search),dest=q.get('target')
 const t=tx30,loot=location.pathname==='/loot',bar=document.createElement('nav'),style=document.createElement('style')
 bar.id='deskNav101';bar.setAttribute('data-native','');bar.setAttribute('aria-label',t('研习录导航','Compendium'))
 style.textContent=`
 :root{--panel:#101715;--gold:#e6c489}
 #deskNav101{position:fixed;top:4px;left:50%;transform:translateX(-50%);z-index:16;max-width:calc(100% - 660px);white-space:nowrap;overflow:auto;display:flex;align-items:center;background:#101715f5;border:1px solid #4c5b50;border-radius:9px;font:13px/1.5 "Microsoft YaHei",sans-serif;scrollbar-width:thin}
 #deskNav101 a,#deskNav101 button{display:inline-flex;align-items:center;min-height:32px;padding:4px 9px;border:none;font:inherit;background:none;color:#e6e4dd;text-decoration:none;cursor:pointer}
 #deskNav101 a[aria-current],#deskNav101 button,#deskNav101 a:hover{color:#e6c489;background:#29372e}
 #deskNav101 input[hidden]{display:none!important}
 #chrome #fex-top{top:48px}
 .loot #summary{top:108px}
 @media(max-width:999px){
 #deskNav101{left:6px;right:6px;max-width:none;transform:none}
 #chrome #filters,.atlas:not(.fold) #chrome #filters,.loot:not(.fold) #chrome #filters{top:48px}
 .loot #summary,.atlas #card{top:96px}
 .loot #side{top:98px}
 }`
 document.head.append(style)
 for(const [page,z,en] of [['book','图鉴','Items'],['build','配装','Build'],['fight','战斗','Combat'],['enemy','敌人','Enemies'],['guide','全图攻略','Guide'],['loot','存档查漏','Loot']]){
  const a=document.createElement('a')
  a.textContent=t(z,en)
  if(['guide','loot'].includes(page)){
   const isLoot=page==='loot'
   const path=()=> (isLoot?'/loot':'/')+'?layer='+(new URLSearchParams(location.search).get('layer')||'A')
   a.href=path();a.onclick=()=>{a.href=path()}
   if(loot===isLoot)a.setAttribute('aria-current','page')
  }else{
   a.href='/book/?page='+page
   a.onclick=()=>sessionStorage.setItem('page30',page)
  }
  bar.append(a)
 }
 if(loot){
  const select=document.createElement('input'),button=document.createElement('button')
  select.type='file';select.hidden=true;select.accept='.sl2,.bak';select.id='selectSave101'
  button.textContent=t('换存档','Select save')
  button.onclick=()=>select.click()
  select.onchange=async()=>{
   const file=select.files[0]
   if(!file)return
   button.disabled=true
   try{
    if(!file.size||file.size>64*1024*1024)throw Error()
    const res=await fetch('/api/select-save',{method:'POST',headers:{'Content-Type':'application/octet-stream'},body:file})
    if(!res.ok)throw Error()
    char.replaceChildren();await reload()
   }catch{
    alert(t('未切换，当前结果未变。请选择有效的原版 PC 存档副本。','Save unchanged. Choose a valid PC save copy.'))
   }finally{select.value='';button.disabled=false}
  }
  bar.prepend(select,button)
 }
 document.body.append(bar)
 if(!dest)return
 if(location.pathname==='/loot'){
  let tries=0
  const t=setInterval(()=>{
   if(++tries>100){clearInterval(t);return}
   if(!doc||!map)return
   clearInterval(t);filter.value='全部';query.value=dest;update()
   const r=visible.find(x=>String(x.m.lot)===dest);if(r)showMarker(r)
  },120)
  return
 }
 let tries=0
 const timer=setInterval(()=>{
  const m=window[window.OFFLINE_ACTIVE_MAP_ID]
  if(++tries>100){clearInterval(timer);return}
  if(!m?.forge?.markerContainer||!m.panzoom||!m.markerClickEvent)return
  clearInterval(timer)
  const marker=m.getMarkerByUid(dest)
  let point=marker?{x:marker.x,y:marker.y}:{x:Number(q.get('x'))/16384,y:Number(q.get('y'))/16384}
  if(!marker&&(!point.x||!point.y))return
  setTimeout(()=>{
   m.setState({point,zoom:Math.min(48,m.getMaxScale())})
   if(marker){
    m.visibilityController.setIsolatedMarkerUid(marker.uid);m.hideLayersForDeepLink();m.updateMarkers()
    m.selectedMarker=marker;m.markerClickEvent.trigger(marker)
   }else{
    if(!window.markersOff)document.getElementById('eye').click()
    const pin=document.createElement('div');pin.textContent=q.get('name')||'固定拾取点'
    pin.style.cssText='position:absolute;pointer-events:none;background:#171612;color:#fff4d2;padding:6px 11px;border:1px solid #e8c16e;border-radius:5px;z-index:2;transform:translate(-50%,calc(-100% - 10px));white-space:nowrap'
    const dot=document.createElement('i');dot.style.cssText='position:absolute;left:50%;bottom:-18px;transform:translateX(-50%);width:15px;height:15px;border-radius:50%;background:white;border:3px solid #ad7426;box-shadow:0 0 0 2px black'
    pin.append(dot);m.element.append(pin)
    function draw(){let {x,y,scale}=m.state;pin.style.left=x+256*point.x*scale+'px';pin.style.top=y+256*point.y*scale+'px';requestAnimationFrame(draw)}
    draw()
   }
  },400)
 },80)
})()
