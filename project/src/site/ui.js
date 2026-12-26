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
 Object.assign(labels,{'四层统计':'All layers','已结束':'expired','原始战技':'Default skill','未触发':'inactive','整场试算 · 同一攻击':'Encounter estimate · same attack','沿用当前剩余生命，按阶段门槛分摊。':'Uses remaining HP split at phase thresholds.','候选武器':'Weapon candidates','默认限当前武器和收藏，不超过当前强化等级。全库模式按满强化比较。':'Current and favorite weapons up to your upgrade level. Full pool uses max upgrades.'})
 const exact=new Map(),reverse=new Map(),key=s=>s.trim().replace(/\s+/g,' ')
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


const WORDS30="法环研习录=Elden Ring Compendium\n物品图鉴=Items\n配装模拟=Build planner\n战斗模拟=Combat\n敌人图鉴=Enemies\n方案对比=Compare builds\n交界地拾遗=Maps & loot\n数据说明=Data notes\n全部=All\n收藏=Favorites\n已收藏=Saved\n武器=Weapons\n防具=Armor\n护符=Talismans\n灵药=Crystal tears\n战灰=Ashes of War\n魔法=Sorceries\n祷告=Incantations\n骨灰=Spirit ashes\n弹药=Ammunition\n强化材料=Upgrade materials\n制作材料=Crafting materials\n追忆=Remembrances\n大卢恩=Great Runes\n道具=Goods\n中文、英文、效果或编号=Search by name, effect or ID\n仅看可定位=Mapped only\n条记录=entries\n未找到物品，请清空搜索或切换分类。=No matches. Clear your search or change category.\n加入配装=Equip\n作为附魔加入配装=Apply coating\n游戏说明=In-game description\n获取位置=Locations\n原始战技=Default skill\n战技=Skill\n类型=Type\n属性=Attribute\n重量=Weight\n持续时间=Duration\n基础攻击=Base attack\n初始面板=Base stats\n动作削韧=Stance damage\n强韧度=Poise\n减伤率=Negation\n防御减伤=Guarded negation\n防御=Defense\n减伤=Negation\n需求=Required\n补正=Scaling\n头部=Head\n身体=Body\n手部=Hands\n腿部=Legs\n头=Head\n身=Body\n手=Hands\n腿=Legs\n手部防具=Gauntlets\n生命力=Vigor\n集中力=Mind\n耐力=Endurance\n力气=Strength\n灵巧=Dexterity\n智力=Intelligence\n信仰=Faith\n感应=Arcane\n生命上限=Max HP\n精力上限=Max stamina\n专注上限=Max FP\n负重上限=Equip load\n生命=HP\n专注=FP\n精力=Stamina\n物理=Physical\n魔力=Magic\n火=Fire\n雷=Lightning\n圣=Holy\n毒=Poison\n猩红腐败=Scarlet rot\n腐败=Rot\n出血=Bleed\n冻伤=Frost\n睡眠=Sleep\n永眠=Eternal sleep\n发狂=Madness\n咒死=Death blight\n打击=Strike\n斩击=Slash\n突刺=Pierce\n普通=Standard\n削韧=Stance damage\n永眠累积=Eternal sleep buildup\n初始异常累积（当前裸点）=Base status buildup at current stats\n握持=Grip\n单手=One-handed\n双手=Two-handed\n轻击首段=First light\n重击首段=First heavy\n蓄满重击=Charged heavy\n跳跃轻击=Jump light\n跳跃重击=Jump heavy\n防御反击=Guard counter\n基础数值=Base values\n初始面板=Base stats\n记忆格=Slots\n满强化基础攻击=Max-upgrade base attack\n高度=Height\n查拾取状态=Check loot\n攻略标记=Guide marker\n地表=Surface\n地下=Underground\n灰城=Ashen Capital\n幽影之地=Realm of Shadow\n暂未关联可靠坐标。商店、任务或随机掉落可能没有固定拾取点。=No verified coordinates. Check shops, quests or random drops.\n攻略标记与游戏固定点可能指向同一处。存档状态仅覆盖固定点。=Guide markers and fixed pickups can overlap. Save checks cover fixed pickups only.\n参数按 PvE 列示，触发条件见物品说明。只展示已识别字段。=PvE values. See the description for conditions. Only identified fields are shown.\n按所列攻击段全命中合计。展开逐段表查看来源。标有候选的动作仍需核实，空白表示缺少记录。=Totals assume all hits connect. Expand hit details for sources. Blank cells have no data.\n出身与加点=Origin and attributes\n出身=Origin\n流浪骑士=Vagabond\n剑士=Warrior\n勇者=Hero\n盗贼=Bandit\n观星者=Astrologer\n预言家=Prophet\n密探=Confessor\n武士=Samurai\n囚犯=Prisoner\n无用之人=Wretch\n右列含装备和限时加成。切换出身会重置加点。=The right column includes gear and temporary effects. Changing origin resets attributes.\n重置=Reset\n保存方案=Save build\n保存到本机=Save locally\n保存=Save\n重置当前配装？=Reset this build?\n主手与动作=Main hand and moves\n当前主手=Main hand\n质变=Affinity\n强化=Upgrade\n标准=Standard\n厚重=Heavy\n锋利=Keen\n优质=Quality\n火焰=Fire\n焰术=Flame Art\n雷电=Lightning\n神圣=Sacred\n寒冷=Cold\n血=Blood\n神秘=Occult\n固有=Unique\n附魔=Coating\n未装备=None\n动作=Move\n单属性补正=Single-stat scaling\n灵药与增益=Physick and buffs\n露滴=Tear\n光环=Aura\n已过时间=Elapsed time\n满血条件=Full HP\n低血量条件=Low HP\n附近出血=Nearby blood loss\n附近中毒或腐败=Nearby poison or rot\n泡状露滴首击=First hit with bubble\n连击档位=Successive hits tier\n瞬防层数=Deflect stacks\n附近睡眠 / 永眠已触发=Nearby sleep triggered\n档=tier\n层=stacks\n左右手六槽 · 当前主手为右一=Weapon slots · right 1 is active\n右二=Right 2\n右三=Right 3\n左一=Left 1\n左二=Left 2\n左三=Left 3\n当前质变或武器不接受常规附魔。=This weapon or affinity cannot take a standard coating.\n需求不足=Requirements not met\n增益折算=Buffed AR\n动作折算=Move-adjusted AR\n精力恢复加值=Stamina regen bonus\n增益后=Buffed\n施法补正=Spell scaling\n比较全部质变=Compare affinities\n同条件质变对比=Compare affinities at current stats\n负重=Load\n轻=Light\n中=Medium\n重=Heavy\n超重=Overloaded\n折算值不含招式倍率或敌人防御，不等同实际伤害。=AR excludes motion values and target defenses.\n条件与恢复=Conditional recovery\n有效击杀次数=Eligible kills\n有效致命触发次数=Critical triggers\n佩戴整秒数=Seconds equipped\n理论累计恢复=Total recovery\n按每次向下取整，不扣溢出。触发次数由你输入。=Rounded down per trigger. Overhealing included. Enter trigger count manually.\n名称、地区、NPC 或配置编号=Name, area, NPC or character ID\n只看标为 Boss 的记录=Bosses only\n条地区及阶段记录=area and phase records\n未找到匹配记录=No matching record\n配置=Character\n周目=Journey\n幽影树庇佑=Scadutree Blessing\n失衡阈值=Stance threshold\n恢复延迟（秒）=Recovery delay (s)\n本机地图与防具配置=Local map and armor\n部位=Slot\n装备=Gear\n编号=ID\n核验状态=Review status\n参数已核=Parameters checked\n减伤已核=Negation checked\n减伤核对=Negation review\n待核=Unverified\n已核=Checked\n仅待核=Unverified only\n机制待核=Mechanics pending\n来源待核=Source pending\n争议复核=Disputed entries\n数据核验=Data review\n原 36 项复核=Original 36 cases\n历版规则核对=Patch comparison\n调整配装=Edit build\n选择敌人=Choose enemy\n攻击类型=Attack type\n武器攻击=Weapon attack\n魔法与祷告=Spells\n当前战技与派生=Skill and variants\n动画参数=Animation data\n动作间隔（秒）=Interval (s)\n动作间隔=Move interval\n加点与装备建议=Stat and gear suggestions\n追加点数=Points to add\n按当前目标推荐加点=Optimize for target\n推荐护符与灵药=Suggest talismans and tears\n比较候选武器=Compare weapons\n预计直伤=Estimated damage\n预计击杀次数=Hits to kill\n每次失衡所需动作=Moves to stagger\n直伤=Direct damage\n单次直伤=Damage per move\n组合直伤=Combined damage\n组合削韧=Combined stance damage\n面板异常=Status buildup\n逐段核验=Hit breakdown\n规则=Regulation\n段=Hit\n帧=Frames\n倍率=Multiplier\n攻击=Attack\n命中=Hit\n命中次数=Hits\n本机参数=Local parameters\n本机动画事件=Local animation events\n按动作衔接帧估算间隔=Estimate interval from recovery\n自选命中组合=Custom hits\n来源=Source\n判定=Judge\n首帧=Start\n末帧=End\n次数=Count\n初击=Initial\n单次伤害=Damage per hit\n来源待核=Source pending\n分类=Category\n名称、编号或证据=Name, ID or evidence\n未设常规阈值=No standard threshold\n零值待核=Zero under review\n试算生命=Scenario HP\n共享血条=Shared HP bar\n独立血条=Separate bar\n阶段=Phase\n整场试算=Encounter estimate\n本次模拟生命占比=Starting HP percentage\n清空=Clear\n删除=Delete\n载入=Load\n选用=Use\n名称=Name\n全图攻略=Map guide\n存档查漏=Save checker\n研习录=Compendium\n共用本机高清地图，手动勾选和存档状态相互独立。=One offline HD map. Manual progress and save status are independent.\n读取已选择的存档，按角色定位未拾取白点。=Locate uncollected items for the selected character.\n搜索攻略标记，记录收集进度。=Search markers and track progress.\n地图指南=Map guide\n官网评论=Community\n筛选=Filters\n收起=Collapse\n隐藏标记=Hide markers\n恢复标记=Show markers\n角色=Character\n状态=Status\n类别=Category\n未拾取=Uncollected\n已拾取=Collected\n未知=Unknown\n重读存档=Reload save\n当前筛选点位=Filtered pickups\n导入进度=Import progress\n导出进度=Export progress\n地图层级=Map layers\n切换地图=Switch layer\n滚轮缩放，拖动平移；点击点位查看详情。=Scroll to zoom, drag to pan and click a marker for details.\n法术=Spell\n施法工具=Catalyst\n无=None\n法术学派=School\n免疫=Immune\n抗性=Resistance\n物=Physical\n魔=Magic\n受到的强韧伤害=Poise damage taken\n每秒=per second\n时长=Duration\n秒=s\n伤害=damage\n承伤=damage taken\n复核=Review\n攻击力=Attack power\n特效未计入=Effect excluded\n未触发=Inactive\n未定=Unknown\n总计=Total\n本机=Local\n单发=Single shot\n射击=Shot\n挥击=Strike\n基础=Base\n重击=Heavy\n轻击=Light\n蓄满=Charged\n跑动=Running\n翻滚=Rolling\n后撤=Backstep\n跳跃=Jumping\n全图=World\n使用说明=Help\n暂无说明=No description\n攻击提高=Attack up\n特殊动作=Unique moves\n效果时长=Duration\n效果=Effect\n战利品组=Item lot\n有效=Active\n攻击段=Hit\n详情=Details\n条=entries\n项=items\n次=times\n级=level\n第=No.\n最大生命=Max HP\n武器类型=Weapon class\n法术类型=Spell type\n防御力=Defense\n增加=Increase\n减少=Reduce\n生效=Active\n生命变化=HP change\n消耗=Cost\n能力加成=Scaling\n减伤已核=Negation checked\n继续配装=Edit build\n保存在当前浏览器与端口。点击载入后可调整并另存。=Builds are saved in this browser on this port. Load a build to edit and save a copy.\n在配装模拟中保存第一份方案=Save your first build in the build planner.\n已保存，可前往方案对比=Saved. Open Compare builds to review it.\n删除该方案？=Delete this build?\n操作=Actions\n等级=Level\n强韧=Poise\n异常=Status\n面板=Stats\n首轮阈值=Initial threshold\n参考命中=Estimated hits\n地图=Map\n搜索=Search\n物品名 / 地图编号=Item or map ID\n数据与边界=Data and limitations\n正在加载=Loading\n其他=Other\n首领=Boss\n标记=Marker\n赐福=Site of Grace\n武器 AR=Weapon AR\n特殊=Special\n重置当前配装=Reset current build\n每秒恢复=Recovery per second\n自动=Auto\n持续=Duration\n共=Total\n预估=Estimate\n效果或编号=Effect or ID\n精力恢复速度=Stamina recovery\n秒后=seconds later\n命中效果包（每段）=Hit effects per segment\n物理对敌承伤=Physical damage taken in PvE\n防御反击=Guard counter\n实际=Actual\n近战=melee\n生效时间=Time active\n基础生命已核=Base HP checked\n一周目生命已复算=NG HP recalculated\n曲线=Curve\n本机动画=Local animation\n参数=Parameters\n战技与派生=Skill and variants\n默认=Default\n动画=Animation\n攻击编号=Attack ID\n层数=Stacks\n范围=Range\n状态异常=Status\n攻击属性=Damage type\n战技名称=Skill name\n段序=Hit order\n挥击=Strike\n盾牌=Shield\n法术与祷告=Spells\n单次=Single\n直伤 / 秒=Damage per second\n削韧 / 秒=Stance damage per second\n按相同动作重复、目标普通部位、无恢复、无转阶段估算。状态爆发、持续掉血、增益到期和换招未纳入击杀次数。空白削韧表示没有对应动作数据。=Repeat hits on a normal body part. No healing, transitions, status bursts, damage over time or buff expiry. Blank stance data is unknown.\n先满足需求，再以当前目标直伤为优先进行逐点搜索。结果是局部建议。=Meets requirements first, then maximizes direct damage one point at a time. This is a local estimate.\n六槽计重。右一用于攻击，左一参与部分法术被动。战灰限制质变，不自动把技能倍率套入普通攻击。=Weight includes six slots. Right 1 attacks. Left 1 contributes some spell passives. Skills constrain affinity.\n六槽计重=All slots count toward load\n计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。露滴副作用、回血和持续伤害未模拟。=Includes all weapons, armor and talismans. Buffs start together. Conditional effects are only partially supported.\n计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。条件恢复独立估算，未模拟持续伤害和部分露滴副作用。=Includes six weapon slots, armor and talismans. Effects start together. Recovery is estimated separately. Some effects are excluded.\n按记录统计，同一对象可能涉及多个字段。已核限于列出的本机参数。76 条倍率总和差异与 14 条段序差异分列。来源为本机 1.17.3 和 Fextralife Motion Values。=Counts are per field. The 76 total differences and 14 hit-order differences are separate. Sources: local 1.17.3 and Fextralife Motion Values.\n使用者效果=User effect\n单属性补正=Single attribute scaling\n空=Empty\n简体中文=Simplified Chinese\n滚轮缩放，拖动平移；点击点位查看物品、高度和地图编号。=Scroll to zoom. Drag to pan. Click a marker for item, height and map ID.\n白：未拾取（含尚未到达的地区）　绿：已拾取　金：未知。统计只覆盖已成功建立映射的固定宝物。=White: uncollected. Green: collected. Gold: unknown. Only mapped fixed pickups are counted.\n用这件武器模拟=Simulate weapon\n动作特征=Moveset\n未确认专属动作=No unique move confirmed\n动作组=Move group\n查看当前战技与派生=View skill and variants\n展开单手、双手逐段攻击倍率=Show one-handed and two-handed motion values\n各段倍率=Motion values\n依据=Evidence\n一致=Match\n防御强度=Guard boost\n最高强化=Max upgrade\n经过秒数=Elapsed seconds\n击杀敌人=Enemy killed\n周围发狂=Nearby madness\n召唤灵魂死亡=Spirit death\n致命一击后=After critical\n目标已沾油=Oiled target\n身处魔法之境=Inside Terra Magica\n进入战斗模拟=Simulate combat\n按全部命中估算，帧号取自动画事件。=All hits assumed. Frames are from animation events.\n按一周目、每次 100% 状态倍率、不衰减估算。实际多段招式倍率及触发后的抗性会变化。=Assumes NG with 100% buildup and no decay. Multihits and later resistances vary.\n武器需求不足，按惩罚补正模拟。=Requirements not met. Scaling penalties applied.\n分阶段记录=Phase record\n切换形态=Form change\n异常抗性与失衡取自一周目表。后续周目只估算生命与防御，未转换异常阈值。不同阶段分列。=Status and stance values are from NG. Later journeys only scale HP and defense. Phases are listed separately.\n作为模拟目标=Set target\n按全部命中估算=All hits assumed\n帧号取自动画事件=Frames from animation events\n当前裸点=Current base attributes\n初始异常累积=Initial buildup\n施法补正=Spell scaling\n法术学派=Spell school\n独立攻击段=Attack segment\n该段命中数=Hits for this segment\n可蓄力且已蓄满（葛孚雷肖像）=Fully charged (Godfrey Icon)\n模拟施法伤害=Calculate spell damage\n查看施法与效果=View spell effects\n普通精力=Base stamina\n智=INT\n信=FAI\n感=ARC\n命中段=Segment\n本次精力=Stamina cost\n官网耗蓝（括号含追加消耗）=Wiki FP (additional cost in parentheses)\n施法属性不足。以下只展示公式预览，当前配装不能正常施放。=Requirements not met. Formula preview only.\n各属性为单段倍率 %。不同编号可能对应蓄力、爆炸或持续段，不能直接相加。=Values are percentages per hit. Different IDs may represent charged, explosion or recurring hits. Do not sum them automatically.\n与同类多数武器的动画编号不同=Animations differing from class majority\n与同类常见序列不同的段落=Sequences differing from class majority\n按同动作有记录的武器比较，超过半数使用同一编号才设为参照。编号差异不代表该武器独占。=The reference animation must appear on over half of comparable weapons. A different ID does not imply exclusivity.\n比较段数、倍率和物理属性。差异不一定代表独有动画。=Hit count, motion values and damage type are compared. Differences need not imply unique animations.\n本机动作组=Local move group\n本机动画与行为参数对应=Local animation and behavior mapping\n法术与祷告=Spells\n单次生命变化=HP per trigger\n单次专注变化=FP per trigger\n技能=Skill\n配置编号=Character ID\n效果参数=Effect values\n判断=Finding\n换用=Switch\n条件未满足=Condition not met\n条件减伤未计入=Conditional reduction excluded\n来自=From\n可用=Available\n说明=Notes\n本机规则=Local regulation\n上限=Limit\n命中组合=Hit selection\n列出=Listed\n选择=Choose\n查看=View\n进入=Open\n免疫=Immune\n角色配置=Character\n承受倍率=Incoming multiplier\n当前位置=Current location\n剩余=Remaining\n次动作=moves\n上次=Previous\n主手=Main hand\n武器与装备=Gear\n独立=Separate\n本机数据=Local data\n已结束=Expired\n未命中=Miss\n护符与灵药=Talismans and tears\n方案=Build\n攻击动作=Attack\n敌人=Enemy\n地图切换=Map selection\n角色等级=Character level\n当前筛选显示=Showing\n个点=markers\n对应固定点=Fixed pickups\n导入=Import\n导出=Export\n隐藏全部=Hide all\n显示全部=Show all\n地图与攻略=Map and guide\n重新加载=Reload\n全图攻略的手动进度与存档判定相互独立。切换模式时保留地图层，两边共用本机高清地图。=The modes share map layers but keep manual and save progress separate.\n两种模式=Two modes\n在线地图与完整攻略=Online map and guide\n进入评论区=Comments\n官网评论=Comments\n滤镜=Filters\n固定拾取点地图=Fixed loot map\n未拾取点=Uncollected\n类别筛选=Categories\n进度=Progress\n白点=Uncollected\n手动进度=Manual progress\n搜索标记=Search markers\n未分类=Uncategorized\n与罗蕾塔的战镰共享特殊轻击，重击沿用常规戟动作=Shares light attacks with Loretta's War Sickle. Standard halberd heavy attacks.\n具有区别于常规特大剑的轻击连段=Alternative colossal sword light chain\n双手轻击使用特殊连段=Special two-handed light chain\n轻击连段包含刺击和斩击=Light attacks mix thrusts and slashes\n重击及双手翻滚、蹲下攻击为刺击=Heavy and two-handed rolling or crouching attacks thrust\n重击快速连续突刺两次=Two quick thrusts on heavy attack\n重击挥出前带防御判定，蓄力可延长防御=Guards during heavy attack startup. Charging extends the guard.\n重击有独特突刺=Unique heavy thrust\n为当前右手武器装入战灰=Apply to current weapon\n当前主手不匹配该战灰。=Incompatible with the current weapon.\n施法工具单独选择，不自动变更配装负重。只支持部分流派被动。命中数按当前攻击编号计算，持续、分裂和爆炸需按阶段分别查看。=Catalyst selection does not affect equipment weight. Some school passives are supported. Inspect separate hits for splits, explosions or repeated damage.\n本机效果参数（可能含施法、命中及后续阶段）=Local effects (cast, impact and follow-ups)\n查看 35 项战技机制=Review 35 skill mechanics\n选中段直伤=Selected hit damage\n按实际命中填写次数。各行可能是不同派生、无 FP 分支或同一弹道的不同阶段。=Enter actual hit counts. Rows may be variants, no-FP attacks or stages of one projectile.\n同名战技需核对攻击编号。=Check attack IDs for shared names.\n倍率和基础值按物理、魔力、火、雷、圣排列。独立攻击按本机强化倍率、属性曲线及战技覆盖表估算，补正后基础攻击尚未计入增益和敌方防御。共用攻击 ID 的行名仅供参考。=Order: physical, magic, fire, lightning, holy. Scaled base damage excludes buffs and defense. Labels for shared IDs are approximate.\n行为=Behavior\n基础值=Base\n派生=Variant\n补正后基础攻击=Scaled base\n本体=Main\n观察力=Discovery\n按本机动画判定号检索。名称取自本机，按攻击编号和适用武器关联。同组推定仅供参考。=Look up animations by judge ID. Matches inferred from the same group are tentative.\n当前战技与此动画不匹配，以下只列动画参数。切换到相应武器或战灰可模拟。=Equip a matching weapon or skill to simulate this animation.\n攻击编号对应=Attack ID match\n触发与结束时间分列=Trigger and expiry shown separately\n单页=Page\n单页仍有差异=Page differs\n网站=Wiki\n延迟=Delay\n两份合用时延迟 2.9 秒，圣基础攻击 1750。单用为 800。弹道寿命均为 0.3 秒，不计入触发延迟。=Both tears: 2.9 s trigger delay, 1750 base holy damage. One tear: 800. Projectile lifetime (0.3 s) is separate.\n格=Slots\n物伤害=Physical damage\n物承伤=Physical taken\n魔伤害=Magic damage\n魔承伤=Magic taken\n火伤害=Fire damage\n火承伤=Fire taken\n雷伤害=Lightning damage\n雷承伤=Lightning taken\n圣伤害=Holy damage\n圣承伤=Holy taken\n精力恢复加值=Stamina recovery bonus\n材料=Materials\n条件分支=Conditional branch\n各属性为单段倍率=Motion value by damage type\n数值=Values\n普通重击 125%（1010100）。1010125 的 50% 属于跑动重击，已计入。外部差异原因待核。=Heavy attack 125% (1010100). The 50% hit 1010125 belongs to running heavy and is included. Wiki discrepancy unresolved.\n仅估算近战挥击，实际触发分支待核。卡利亚权杖使用通用法杖组。施法请另选魔法与祷告。=Melee estimate. Exact branches unverified. The Carian Regal Scepter uses the staff group. For casting, select Spells.\n单发估算 · 武器攻击加弹药基础攻击。削韧按弹药参数试算。射距衰减、额外爆炸、连发、状态触发和弹药补正待核。上方异常仅为武器面板。=One shot with base ammunition. Range falloff, explosions, volleys, status and ammo scaling are unverified.\n整场试算 · 同一武器动作=Encounter estimate · repeat one move\n仅展示该记录。阶段起始值及衔接待核。=Individual record only. Starting HP and phase transitions unverified.\n本机基础耐久字段为 −1，快照无有效阈值。停用常规失衡次数推算，不排除特殊事件。=Local durability is −1. No standard stagger count is estimated.\n当前战技与派生=Skill and follow-ups\n耗尽试算生命所需次数=Hits for scenario HP\n一次攻击=One hit\n目标=Target\n敌方=Enemy\n本机地图=Local map\n说明与限制=Notes\n本机效果=Local effects\n类型筛选=Filter\n当前地图=Current map\n模式=Mode\n所有=All\n未收集=Uncollected\n已收集=Collected\n独立判断=Independent check\n使用说明=Help\n"
let status30=sessionStorage.getItem('state30')||'all'
const statuses30={all:['全部数值状态','All coverage'],values:['有数值','Values listed'],partial:['部分待核','Partial'],pending:['效果待核','Unverified'],utility:['功能或材料','Utility or material']}
function select30(){
 return sel(tx30('效果收录状态','Effect coverage'),Object.entries(statuses30).map(([k,v])=>opt(k,tx30(...v)+' · '+(k==='all'?all.length:all.filter(o=>o.state30===k).length),status30)).join(''),'status30=this.value;sessionStorage.setItem("state30",status30);list()')
}
function numbers30(o){
 const pending=['partial','pending'].includes(o.state30)
 if(!pending&&!o.hint30&&!B.goods44[o.id]&&o.t!=='大卢恩'&&!o.numbers30?.length)return ''
 let s='<section class="facts30" data-native><div class="between"><b>'+tx30('效果与数值','Effect values')+'</b><strong class="'+(pending?'warn':'gold')+'">'+tx30(...statuses30[o.state30])+'</strong></div>'
 if(o.hint30)s+='<p>'+esc(tx30(...o.hint30))+'</p>'
 if(B.goods44[o.id])s+=btn(tx30('用此道具模拟','Simulate consumable'),"F.mode='goods';delete F.more46;delete F.bullet45;F.contacts45=1;F.goods44='"+o.id+"';F.buff41=false;go('fight')")
 if(o.t==='大卢恩')s+='<small>'+tx30('装备后使用卢恩弯弧激活，死亡后失效。','Equip and use a Rune Arc. The blessing expires on death.')+'</small>'+btn(tx30('模拟已激活的恩惠','Simulate blessing'),'b.rune30=selected;go("build")')
 for(const [z,en,id,fields] of o.numbers30||[]){
  s+='<h4>'+esc(tx30(z,en))+(research101?' · '+id:'')+'</h4><div class="metrics">'+fields.map(([a,b,v])=>metric(esc(tx30(a,b)),esc(v))).join('')+'</div>'
 }
 if(o.numbers30&&research101)s+='<small>'+tx30('本机规则 1.17.3。不同编号可能是替换或条件分支，请勿直接相加。弹道与内部效果时长不等于最终生效时长。','Local 1.17.3 parameters. Separate IDs can replace one another or require conditions. Do not sum them. Internal durations may differ from gameplay.')+'</small>'
 if(pending)s+='<p class="warn">'+tx30('效果、条件或实际结算尚未全部核实。未列出的数值不能按零处理。','Effect coverage is incomplete. Missing values do not mean zero.')+'</p>'


 return s+'</section>'
}
function rune30(r){
 const id=b.rune30,o=book[id]
 let s=sel(tx30('大卢恩','Great Rune'),opt('',tx30('未启用（需用弯弧）','Inactive (Rune Arc required)'),id||'')+opt('G190',tx30('仅弯弧 · 生命 +10%','Rune Arc only · HP +10%'),id)+all.filter(v=>v.t==='大卢恩').map(v=>opt(v.id,v.n,id)).join(''),'b.rune30=this.value;update()')+(id?'<small data-native>'+tx30('按已使用卢恩弯弧计算。','Assumes an active Rune Arc.')+'</small>':'')
 if(id==='G195')s+='<p data-native class="warn">'+tx30('蒙格大卢恩的条件效果未计入面板与直伤。','Mohg’s conditional effects are excluded from attack and damage.')+'</p>'
 if(o?.hint30){
  s+='<p data-native>'+esc(tx30(...o.hint30))+'</p>'
  if(id==='G194')s+='<p data-native>'+tx30('每次击杀预计恢复 ','Estimated HP per kill: ')+(80+Math.floor(r.hp*.07))+' HP</p>'
  if(id==='G196')s+='<p data-native>'+tx30('红瓶 +12 预计恢复 ','Crimson flask +12 estimate: ')+Math.floor(810*.85)+' HP</p>'
  if(['G194','G195','G196'].includes(id))s+='<small data-native>'+tx30('条件效果独立展示，不常驻叠加到攻击面板。','Conditional effects are shown separately from AR.')+'</small>'
 }
 return s
}
const classes30=Object.fromEntries("Axe|Backhand Blade|Ballista|Beast Claw|Bow|Claw|Colossal Sword|Colossal Weapon|Crossbow|Curved Greatsword|Curved Sword|Dagger|Fist|Flail|Glinstone Staff|Glintstone Staff|Great Hammer|Great Katana|Great Spear|Greataxe|Greatbow|Greatsword|Halberd|Hammer|Hand-to-Hand Art|Katana|Light Bow|Light Greatsword|Perfume Bottle|Reaper|Sacred Seal|Spear|Straight Sword|Throwing Blade|Thrusting Shield|Thrusting Sword|Torch|Twinblade|Whip".split('|').map((s,i)=>[s,"斧 反手剑 弩炮 兽爪 弓 爪 特大剑 特大武器 弩 大曲剑 曲剑 短剑 拳头 连枷 辉石杖 辉石杖 大槌 大刀 大矛 大斧 大弓 大剑 戟 槌 格斗术 刀 小弓 轻大剑 调香瓶 镰刀 圣印记 矛 直剑 投掷剑 突刺盾 刺剑 火把 双头剑 软鞭".split(" ")[i]]))

'use strict';
const $=s=>document.querySelector(s),app=$('#app'),dlg=$('dialog'),esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
let DB,all,book,page='book',b,plans,fav,selected='W11010000',cat='全部',term='',only=false
const fmt=x=>String(x).normalize('NFKC').toLowerCase().replace(/[\s，！、·,!'’]/g,'')
const types=['全部','收藏','武器','防具','护符','灵药','战灰','魔法','祷告','骨灰','弹药','强化材料','制作材料','追忆','大卢恩','道具']
const slotNames=['头部','身体','手部','腿部'],names={A:'地表',B:'地下',C:'灰城',D:'幽影之地'}
// Historic builds could keep a catalyst after changing the spell. Repair the
// equipment fields in memory without dropping the whole build or sequence.
function normalizeSaved102(k,v){
 if(!v||typeof v!=='object')return v
 if(k==='b')normalizeCoats102(v)
 if(k==='plans'&&Array.isArray(v))for(const p of v)if(p?.b)normalizeCoats102(p.b)
 if(k==='combat2'&&Array.isArray(v.steps31))v.steps31.forEach(normalizeCoats102)
 if(k==='chains31'&&Array.isArray(v))for(const chain of v)if(Array.isArray(chain?.steps))chain.steps.forEach(normalizeCoats102)
 return v
}
const load=(k,f)=>{try{return normalizeSaved102(k,JSON.parse(localStorage.getItem('desk.'+k)))??f}catch{return f}}
function store(){try{for(const [k,v] of Object.entries({b,plans,fav,selected,cat,term,only}))localStorage.setItem('desk.'+k,JSON.stringify(v));schedule32()}catch{toast('浏览器存储不足，无法保存')}}
function toast(text){const o=$('output');o.textContent=text;o.hidden=false;clearTimeout(o.timer);o.timer=setTimeout(()=>o.hidden=true,3000)}
const btn=(title,code,cls='')=> '<button '+(code==='dlg.close()'?'aria-label="'+tx30('关闭','Close')+'" ':'')+'class="'+cls+'" onclick="'+esc(code)+'">'+title+'</button>'
const opt=(v,t,c)=>'<option value="'+esc(v)+'" '+(String(v)===String(c)?'selected':'')+'>'+esc(t)+'</option>'
const sel=(label,html,code,plain=false)=>'<label>'+label+'<select '+(plain?'data-plain ':'')+'onchange="'+esc(code)+'">'+html+'</select></label>'
const metric=metric31
const table=(labels,rows)=>'<div class="scroll"><table><thead><tr>'+labels.map(k=>'<th>'+k+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'
function pop(html){dlg.innerHTML=btn('×','dlg.close()','x')+html;if(!dlg.open)dlg.showModal()}
function go(p){page=p;document.querySelectorAll('nav button').forEach(e=>e.classList.toggle('on',e.dataset.page===p));({book:library,build:build,plans:compare,map:maps,fight:fight,enemy:enemy})[p]();store();window.scrollTo(0,0)}
function library(){
 app.innerHTML='<div class="library"><section class="catalog"><div class="search"><input id="q" type="search" placeholder="中文、英文、效果或编号" value="'+esc(term)+'">'+'<div class="between filters51">'+filter32()+btn(tx30('查战技来源','Find skill sources'),'skillIndex42()')+'</div><div class="chips">'+types.map(t=>btn(t,"cat='"+t+"';library()",t===cat?'on':'')).join('')+'</div>'+filters101()+'<div class="between"><small id="count"></small><label><input type="checkbox" '+(only?'checked':'')+' onchange="only=this.checked;list()">仅看可定位</label></div></div><div id="results"></div></section><section id="detail"></section></div>'
 $('#q').oninput=e=>{term=e.target.value;list()};list()
}
function list(){
 const q=fmt(term),matches=all.filter(o=>(status30==='all'||status30===o.state30)&&(cat==='全部'||cat===o.t||cat==='收藏'&&fav.includes(o.id))&&(!only||o.loc||o.fixed)&&(!sub101||String(o.slot??B.items[o.id]?.typ)===sub101)&&matches32(o,q))
 const best102=new Map(),scores101=rankList101(matches,best102)
 if(q)matches.sort((a,b)=>Number(fmt(b.n)===q||fmt(b.en)===q)-Number(fmt(a.n)===q||fmt(a.en)===q))
 if(q&&matches.length&&(fmt(matches[0].n)===q||fmt(matches[0].en)===q)&&fmt(book[selected]?.n)!==q&&fmt(book[selected]?.en)!==q)selected=matches[0].id;else if(!matches.some(o=>o.id===selected))selected=matches[0]?.id||''
 $('#count').textContent=matches.length+' 条记录'
 $('#results').innerHTML=matches.map(o=>'<button id="r'+o.id+'" onclick="show(\''+o.id+'\')"><span>'+itemIcon101(o)+esc(tx30(o.n,o.en))+'<small data-native>'+esc(tx30(o.en,o.n))+'</small></span><small>'+(o.loc||o.fixed?'⌖　':'')+(scores101.has(o.id)?scores101.get(o.id)+(best102.has(o.id)?' · '+esc(best102.get(o.id)):''):o.t)+'</small></button>').join('')||'<p>未找到物品，请清空搜索或切换分类。</p>'
 const buttons=$('#results').querySelectorAll('button')
 for(const x of buttons)x.tabIndex=x.id==='r'+selected?0:-1
 $('#results').onkeydown=e=>{if(!['ArrowUp','ArrowDown'].includes(e.key))return;const x=e.key==='ArrowUp'?e.target.previousElementSibling:e.target.nextElementSibling;if(x){e.preventDefault();x.focus();x.click()}}
 $('#results').scrollTop=0;show(selected);if(selected)locate101($('#r'+selected))
}
function resistanceNote102(o){
 const fx=B.resistGear102?.[o.id]
 if(!fx)return ''
 const labels=EN30?['Immunity','Robustness','Focus','Vitality']:['免疫力','健壮度','理智度','抗死度']
 const bonuses=fx.res.map((n,i)=>n?labels[i]+' '+(n>0?'+':'')+n:'').filter(Boolean)
 return '<p data-native>'+esc(bonuses.join(' · '))+' · '+(fx.duration>0?fx.duration+' s':tx30('当前手持','Active hand'))+(research101?' · SpEffect '+fx.id:'')+'</p>'
}
function effect(o){
 const labels={maxHpRate:'生命上限',maxMpRate:'专注上限',maxStaminaRate:'精力上限',equipWeightChangeRate:'负重上限',toughnessDamageCutRate:'受到的强韧伤害',saAttackPowerRate:'削韧'}
 return Object.entries(o.extra||{}).map(([k,v])=>metric(k,v)).join('')+Object.entries(o.effect||{}).map(([k,v])=>{
  if(k.endsWith('Rate')&&!(v>0))return ''
  if(k==='effectEndurance')return metric('持续时间',v+' 秒')
  if(k==='staminaRecoverChangeSpeed')return metric('精力恢复速度','+'+v)
  if(/^s\d$/.test(k))return metric(attributes[k[1]],(v>0?'+':'')+v)
  const t=labels[k]||elements[k[3]]+(k.startsWith('atk')?'伤害':'承伤')
  return metric(t,(v>1?'+':'')+round((v-1)*100)+'%')
 }).join('')
}
function show(id){
 selected=id;store();const prev=$('#results .on');if(prev){prev.tabIndex=-1;prev.classList.remove('on')}if($('#r'+id))$('#r'+id).tabIndex=0
 const o=book[id],d=$('#detail');if(!o){d.innerHTML='<h2>暂无匹配条目</h2>';return}
 $('#r'+id)?.classList.add('on')
 let h='<div class="between"><small>'+o.t+(research101?'　/　'+id:'')+(o.slot!=null?'　'+slotNames[o.slot]:'')+'</small>'+btn(fav.includes(id)?tx30('★ 取消收藏','★ Remove favorite'):'☆ 收藏','favorite()')+'</div><h1 data-native>'+esc(tx30(o.n,o.en))+'</h1><small data-native>'+esc(tx30(o.en,o.n))+'</small><p data-native class="lead">'+esc(tx30(o.info,o.infoEN))+'</p>'+numbers30(o)
 if(B.items[id]?.grease||B.items[id]?.enchant)h+=btn('作为附魔加入配装','applyCoating()')
 if(o.w||o.slot!=null||['护符','灵药'].includes(o.t)||B.buffCatalog[id])h+=btn('加入配装　→','equip()','primary')
 if(EN30&&o.fallback33)h+='<small data-native>English summary only. Full English description unavailable.</small>';h+=early32(o)
 h+=summary101(o)+resistanceNote102(o);if(effect(o))h+='<div class="metrics">'+effect(o)+'</div>'
 if(effect(o))h+='<small>参数按 PvE 列示，触发条件见物品说明。只展示已识别字段。</small>'
 if(o.spell)h+=table(['智力','信仰','感应','基础 FP','精力','记忆格'],[o.spell])

 if(o.w){
  const w=variants(o)[0],r=weaponStats(w,0,b.stats,false)
  h+='<h3>初始面板　·　+0</h3>'+table(['属性',...attributes.slice(3)],[['需求',...keys.map(k=>w.requirements[k]||'—')],['补正',...r.coeff.map(grade)]])+table(['类型',...elements.slice(0,5).map((n,i)=>attribute101(i,n))], [['基础攻击',...o.base],['防御减伤 %',...o.guard.slice(0,5)]])
  h+='<p>防御强度 '+o.guard[5]+'　·　最高强化 +'+r.max+'　·　'+variants(o).map(v=>affinities[v.affinityId]||'固有').join(' / ')+'</p>'
  const status=r.data.slice(5).map((v,i)=>v?(i===4&&eternal(id)?'永眠':elements[i+5])+' '+Math.floor(v):'').filter(Boolean);if(status.length)h+='<p>初始异常累积（当前裸点）　'+status.join('　')+'</p>'
  if(o.pose?.some(Boolean))h+='<h3>动作削韧　·　PvE</h3>'+table(['握持',...moves],[['单手',...o.pose.slice(0,6)],['双手',...o.pose.slice(6)]])+'<small>按所列攻击段全命中合计。展开逐段表查看来源。标有候选的动作仍需核实，空白表示缺少记录。</small>'
 }
 if(o.cuts)h+='<h3>减伤率 %　·　强韧度 '+o.poise+'</h3>'+table([...elements.slice(0,5),'打击','斩击','突刺'],[o.cuts.map(x=>round(100-x*100))])+table(['毒','腐败','出血','冻伤','睡眠','发狂','咒死'],[o.res])
 h+=(simple32||!research101?'<details><summary>'+tx30('展开参数与证据','Parameters and evidence')+'</summary>'+details(o)+'</details>':details(o))+'<h3>游戏说明</h3><p class="desc">'+esc(tx30(o.desc||o.info,o.descEN||o.infoEN))+'</p>'
 d.innerHTML=h;d.scrollTop=0
}
function locations(o){
 const links=(o.loc||[]).map(([k,id,t])=>'<a href="/?layer='+k+'&target='+id+'">'+names[k]+' · 攻略标记　'+esc(t)+' ↗</a>')
 for(const [k,lot,m,h,x,y] of o.fixed||[])links.push('<div><a href="/?layer='+k+'&target=pin&x='+x+'&y='+y+'&name='+encodeURIComponent(tx30(o.n,o.en))+'">'+names[k]+' · '+m+'　高度 '+h+' m ↗</a>　<a href="/loot?layer='+k+'&target='+lot+'">查拾取状态 ↗</a></div>')
 if(!links.length)return '<p>暂未关联可靠坐标。商店、任务或随机掉落可能没有固定拾取点。</p>'
 return '<div class="loc">'+links.join('')+'</div><small>攻略标记与游戏固定点可能指向同一处。存档状态仅覆盖固定点。</small>'
}
function favorite(){fav=fav.includes(selected)?fav.filter(x=>x!==selected):[...fav,selected];list()}
function grade(v){const g=DB.reg.scalingTiers.find(([t])=>v>=t)?.[1];return g?'<b class="grade101 g'+g+'">'+g+'</b>':'—'}
function equip(){
 const o=book[selected]
 if(o.w){setWeapon(o.id);F.move=''}
 else if(o.slot!=null)b.armor[o.slot]=o.id
 else if(['护符','灵药'].includes(o.t)){
  const a=o.t==='护符'?'tal':'mix',i=b[a].indexOf('')
  if(i<0){pop('<h2>选择替换位置</h2>'+b[a].map((id,j)=>btn(esc(book[id].n),"dlg.close();put('"+a+"',"+j+",selected);go('build')")).join(' '));return}
  if(!put(a,i,o.id))return
 }else if(B.buffCatalog[o.id]?.group==='aura')b.aura=o.id;else b.body=o.id
 go('build')
}
function put(a,i,id){
 if(id&&b[a].some((v,j)=>j!==i&&v&&(v===id||a==='tal'&&book[v].group===book[id].group))){toast('同组护符或相同物品不能重复装备');return false}
 b[a][i]=id;return true
}
function setWeapon(id){b.ash=id==='W9010000'?'J10200':'';clearCoat101(b);b.weapon=id;b.aff=variants(book[id])[0].affinityId;b.up=Math.min(b.up,compute(b).max)}
function choices(arr,val,empty=true){return (empty?opt('','未装备',val):'')+arr.map(o=>opt(o.id,o.n,val)).join('')}
function update(){const y=scrollY,opened=[...document.querySelectorAll('.build details')].map(d=>d.open);syncGear();store();build();document.querySelectorAll('.build details').forEach((d,i)=>d.open=!!opened[i]);window.scrollTo(0,y)}
function build(){
 syncGear();
 const r=compute(panel40(b)),o=book[b.weapon]
 const gear=(a,i,t,arr)=>sel(t,choices(arr,b[a][i]),"put('"+a+"',"+i+",this.value);update()")
 const by=t=>all.filter(o=>o.t===t)
 app.innerHTML='<div class="between title"><h2>配装模拟　<small>Lv. '+r.level+'</small></h2><div class="tools51">'+importSave101()+btn(tx30('分享与导入','Share / import'),'share101()')+btn(tx30('重置配装','Reset build'),'if(confirm(EN30?"Reset this build?":"重置当前配装？")){b=init();update()}')+' '+btn(tx30('保存配装','Save build'),'savePlan()')+' '+btn(tx30('用此配装模拟','Simulate this build'),"go('fight')",'primary')+'</div></div><div class="build"><div class="top39">'+rack39()+'</div><section><h3>出身与加点</h3>'+sel('出身',origins.map((x,i)=>opt(i,x,b.origin)).join(''),'b.origin=+this.value;b.stats=DB.stats[b.origin].slice();update()')+
 b.stats.map((v,i)=>'<label class="stat">'+attributes[i]+'<input type="number" min="'+DB.stats[b.origin][i]+'" max="99" value="'+v+'" onchange="b.stats['+i+']=Math.max(this.min,Math.min(99,Math.floor(+this.value)));update()"><b>→ '+r.stats[i]+'</b></label>').join('')+
 '<small>右列含装备和限时加成。切换出身会重置加点。</small>'+statsPanel101(r)+'<h3>防具</h3>'+slotNames.map((t,i)=>gear('armor',i,t,all.filter(o=>o.slot===i))).join('')+armourControls101()+'</section>'+
 '<section>'+
 '<h3>护符</h3>'+b.tal.map((v,i)=>gear('tal',i,'护符 '+(i+1),by('护符'))).join('')+
 '<h3>灵药与增益</h3><div class="buffInputs101">'+rune30(r)+b.mix.map((v,i)=>gear('mix',i,'露滴 '+(i+1),by('灵药'))).join('')+
 auraPicker101('aura')+auraPicker101('body')+
 '<label>经过秒数<input type="number" min="0" value="'+b.time+'" onchange="b.time=Math.max(0,+this.value);update()"></label></div>'+tear25(b.mix,b.time)+conditions101()+'</section><section id="output">'+report(r)+'</section></div>'
}
function auraPicker101(group){
 const t=tx30,cat=B.buffCatalog
 const name=id=>({G6600:t('黄金树立誓（祷告）','Golden Vow (spell)'),G2003170:t('黄金树立誓（道具）','Golden Vow (item)'),W18040000:t('老将的军旗 · 归于麾下','Rallying Standard'),W2070000:t('黄金墓碑 · 哀悼墓碑','Last Rites')})[id]||item31(id)
 const options=Object.keys(cat).filter(id=>cat[id].group===group).map(id=>opt(id,name(id)+' · '+cat[id].duration+'s',b[group])).join('')
 const u=cat[b[group]]
 let note=''
 if(u){
  const changes=(a,label)=>a.every(x=>x===a[0])?(a[0]===1?'':label+' ×'+a[0]):a.map((x,j)=>x===1?'':t(elements[j],['PHY','MAG','FIRE','LIT','HOLY'][j])+label+' ×'+x).filter(Boolean).join(' · ')
  note='<small>'+[changes(u.post,t('直伤',' damage')),changes(u.taken,t('承伤',' taken')),u.holy?t('圣攻击 +','Holy +')+u.holy:'',u.sp!==1?t('精力上限 ×','Stamina ×')+u.sp:'',u.regen?t('精力恢复 +','Stamina regen +')+u.regen:'',u.res[0]?t('四抗 +45，行动受限','Resists +45, movement impaired'):''].filter(Boolean).join(' · ')+'</small>'
 }
 return '<div data-native>'+sel(group==='aura'?t('光环','Aura'):t('身体','Body'),opt('',t('无','None'),b[group])+options,'b.'+group+'=this.value;update()')+note+'</div>'
}
function stanceNames102(){
 return stanceArts102.map(id=>{const n=B.skills[id][0];return tx30(n,Object.keys(DB.dict30).find(k=>DB.dict30[k]===n)||n)}).join(' · ')
}
function conditions101(){
 const ids=new Set([...b.tal,...b.armor,...b.mix,b.aura]),hot=[],rest=[]
 for(const [k,z,en,...needed] of [
  ['full','满血','Full HP','A2050','A4090'],['low','低血量','Low HP','A2040','A4080'],
  ['blood','附近出血','Bleed nearby','P680000','A2160'],['rot','附近中毒或腐败','Poison or rot nearby','A2170','P2010000'],
  ['madness','附近发狂','Madness nearby','A8060','P2020000'],['sleep','附近睡眠或永眠','Sleep nearby','A8160'],
  ['kill','击杀敌人','After a kill','A8050'],['spirit','召唤灵魂死亡','Spirit death','A8100'],
  ['crit','致命一击后','After critical','A8230'],['oil','目标已沾油','Oiled','G2011040'],
  ['bubble','泡状露滴首击','Bubble intact','G11008'],['perfume101','振奋香护盾未破（首击减伤 90%）','Aromatic shield intact (−90% once)','G3500'],
  ['stance101','架式保持满 1 秒（已支持的战技）','Stance held 1s (supported skills)','A8220'],
  ['zone','魔法之境内','Inside Terra Magica']
 ]){
  const toggle=k==='full'?'if(b.full)b.low=false;':k==='low'?'if(b.low)b.full=false;':''
  const html='<label'+(k==='stance101'?' title="'+esc(stanceNames102())+'"':'')+'><input type="checkbox" '+(b[k]?'checked':'')+' onchange="b.'+k+'=this.checked;'+toggle+'update()">'+tx30(z,en)+'</label>'
  ;(b[k]||needed.some(id=>ids.has(id))?hot:rest).push(html)
 }
 const group=arr=>'<div class="triggers101" data-native>'+arr.join('')+'</div>'
 return group(hot)+(ids.has('A8220')?'<details data-native><summary>'+tx30('适用架式战技','Supported stance skills')+'</summary><small>'+esc(stanceNames102())+'</small></details>':'')+(rest.length?'<details data-native><summary>'+tx30('更多战场条件','More combat conditions')+'</summary>'+group(rest)+'</details>':'')
}
function report(r){
 const g=leftGrip42(b)?{...leftBuild39(b),two:true}:b
 if(g!==b)r=compute(g)
 const o=book[g.weapon]
 let h='<small data-native>'+tx30('当前武器面板 · ','Weapon stats · ')+gripLabel42(b)+'</small><h2>'+esc(o.n)+' +'+g.up+'</h2>'
 if(r.lack.length)h+='<p class="warn">需求不足　'+r.lack.map(k=>attributes[keys.indexOf(k)+3]+' '+r.w.requirements[k]).join('　')+'</p>'
 const p=defensePanel101(b,r)
 h+='<div class="metrics main101">'+metric('武器 AR',r.ar)+metric('增益折算',r.power)+metric('生命',r.hp)+metric('专注',r.fp)+metric('精力',r.sp)+metric('强韧度',r.poise)+metric('精力恢复加值','+'+r.regen)+metric(tx30('施法有效灵巧','Cast DEX'),p.dex+' / 70')+'</div><small>折算值不含招式倍率或敌人防御，不等同实际伤害。</small>'
 h+='<h3>负重　'+r.weight+' / '+r.capacity+'　'+r.roll+' '+round(r.ratio*100)+'%</h3><div class="loadMeter101" data-load="'+[.3,.7,1,Infinity].findIndex(x=>r.ratio<x)+'"><progress max="1" value="'+r.ratio+'"></progress></div>'
 h+=table(['类型','武器','增益后',tx30('防御力','Defense'),'减伤 %'],elements.slice(0,5).map((name,i)=>[attribute101(i,name),Math.floor(r.data[i]),Math.floor(r.dmg[i]*r.post101[i]),p.flat[i],r.def[i]]))
 h+='<div data-native>'+table(EN30?['Immunity','Robustness','Focus','Vitality']:['免疫力','健壮度','理智度','抗死度'],[p.res])+'<small>'+tx30('防御与抗性按等级、属性和已收录装备估算，最终取整待核。','Defense and resistances use level, stats and modeled gear. Final rounding is provisional.')+'</small></div>'
 h+='<p>'+keys.map((k,i)=>attributes[i+3]+' '+grade(r.coeff[i])).join('　')+'</p>'
 if(r.spell.length)h+='<p>施法补正（最高通道） '+Math.max(...r.spell)+'</p>'
 h+='<p>'+r.data.slice(5).map((v,i)=>v?elements[5+i]+' '+Math.floor(v):'').join(' ')+'</p>'
 if([b.aura,b.body].some(id=>book[id]?.spell?.slice(0,3).some((v,j)=>v>r.stats[j+5])))h+='<p class="warn" data-native>'+tx30('施法属性不足，按已生效的增益预览。','Spell requirements unmet. Buff assumed active.')+'</p>'
 h+=timerPanel32()+skillBonus32()+'<details><summary>'+tx30('指标解释','Metric guide')+'</summary>'+gloss31()+'</details>';h+=benefit29(r);h+=r.warnings.map(t=>'<p class="warn">'+esc(t)+'</p>').join('')
 if(g===b&&variants(o).length>1)h+=btn('比较全部质变','rank()')
 h+='<small>计入左右手六槽、防具和护符重量。时限从同时生效起算，条件特效仅部分支持。条件恢复独立估算，未模拟持续伤害和部分露滴副作用。</small>'
 return h
}
function savePlan(){
 pop('<h2>保存到本机</h2><input id="pname" maxlength="48" value="'+esc(book[b.weapon].n+' +'+b.up+' · '+(plans.length+1))+'"> '+btn('保存','saveNow()','primary'))
 $('#pname').select()
}
function saveNow(){
 const name=$('#pname').value.trim();if(!name)return
 plans.push({name,b:structuredClone(panel40(b))});store();dlg.close();toast('已保存，可前往方案对比')
}
function compare(){plans42()}
function maps(){
 app.innerHTML='<h1>'+tx30('交界地拾遗','Maps & loot')+'</h1><div class="pair maps51">'+[tx30('全图攻略','Guide map'),tx30('存档查漏','Save checker')].map((t,i)=>'<section><h2>'+t+'</h2><p>'+(i?tx30('只读存档，按角色查看未拾取白点。','Open a save read-only to find uncollected items by character.'):tx30('搜索标记，手动记录进度。与存档互不影响。','Search markers and track progress independently of your save.'))+'</p>'+Object.entries(names).map(([k,n])=>'<a class="tile" href="'+(i?'/loot':'/')+'?layer='+k+'">'+n+'　→</a>').join('')+'</section>').join('')+'</div>'+checklists101()
}
$('#about').onclick=()=>pop('<h2>数据与边界</h2><p>本机游戏文本和 regulation.bin 提供物品说明、重量、装备参数和出身曲线。图鉴包括同名条目，编号区分不同记录。</p><p>本机规则 1.17.3 校核武器基础值与强化参数。曲线与异常数据参考 <a target="_blank" rel="noopener" href="https://github.com/ThomasJClark/elden-ring-weapon-calculator">Elden Ring Weapon Calculator</a> 的 1.17 数据。动画事件参考 <a href="https://github.com/AtomechLLC/game-animation-library" target="_blank" rel="noopener">Game Animation Library</a>，倍率与削韧优先使用本机攻击参数。未匹配动作参考 <a href="https://github.com/kideuler/Elden-Ring-Calculator" target="_blank" rel="noopener">社区 1.16 动作表</a>，一周目敌人数据及未匹配动作的削韧来自此前攻略交接包。AR 按未取整分量求和后截断。</p><p>限 PvE。攻击折算只处理已识别的增益，未覆盖所有装备联动、特殊招式、套装被动及 PvP 修正。战斗页按敌人逐段估算，未覆盖全部技能和条件。</p><p>地图沿用交界地拾遗志。存档只读，固定点不包含全部任务、商人或掉落。收藏与方案保存在当前浏览器，清理站点数据会丢失。</p>')
document.querySelectorAll('nav button').forEach(e=>e.onclick=()=>go(e.dataset.page))
Promise.all(['data','battle'].map(s=>fetch('/book/'+s+'.json').then(r=>r.json()))).then(([d,f])=>{B=f;
 DB=d;book=d.items;all=Object.values(book)
 for(const o of all)o.search=fmt([o.n,o.en,o.id,o.info,o.art,o.desc,o.infoEN,o.descEN,o.alias29,JSON.stringify(o.hint30||''),JSON.stringify(o.numbers30||''),B.items[o.id]?.class,B.items[o.id]?.special].join(' '))
 b=load('b',init());if(!localStorage.getItem('desk.before32')&&b.weapon==='W9000000'&&Object.entries(init()).every(([k,v])=>k==='weapon'||JSON.stringify(b[k])===JSON.stringify(v))&&Object.keys(b).every(k=>k in init()||['spares','stack','ash','coat'].includes(k))&&!(b.spares||[]).some(Boolean)&&!b.ash&&!b.coat&&!b.stack&&!load('plans',[]).length){localStorage.setItem('desk.before32',JSON.stringify(b));b=init()}plans=load('plans',[]);fav=load('fav',[]);selected=load('selected',selected);cat=load('cat',cat);term=load('term','');only=load('only',false)
 prepare();startup35();const next=sessionStorage.getItem('page30');sessionStorage.removeItem('page30');go(['build','enemy','map','plans','fight'].includes(next)?next:'book');mount30(d);init31();start32()
}).catch(e=>app.textContent='读取失败 '+e.message)


function rank(){
 const o=book[b.weapon],rs=affList(o).map(w=>compute(clearCoat101({...panel40(b),aff:w.affinityId}))).sort((a,b)=>b.power-a.power)
 pop('<h2>同条件质变对比</h2><p>'+tx30('按清除附魔后的攻击力排序。分属性攻击会受到不同减伤。','Sorted by buffed attack without a coating. Negation varies by damage type.')+'</p>'+table(['质变',tr31('面板攻击','Attack rating'),'增益后','出血','冻伤',''],rs.map(r=>[affinities[r.w.affinityId],r.ar,r.power,Math.floor(r.data[7]),Math.floor(r.data[8]),btn('选用','b.aff='+r.w.affinityId+';clearCoat101(b);dlg.close();update()')])))
}



// Search over the original options so native values and onchange handlers remain authoritative.
const tr31=tx30
let open31=null
function close31(){
 if(!open31)return
 const {box,menu,select}=open31
 box.value=select.selectedOptions[0]?.textContent||''
 box.setAttribute('aria-expanded','false')
 box.removeAttribute('aria-activedescendant')
 menu.remove();open31=null
}
function picker31(s){
 if(s.hasAttribute('data-plain')||s.options.length<7||s.dataset.search31||s.multiple||s.disabled||!s.options.length)return
 s.dataset.search31='1'
 const el=document.createElement('span'),box=document.createElement('input')
 el.className='picker31'
 const title=s.closest('label')?.firstChild?.textContent.trim()||tr31('选择','Select')
 box.placeholder=tr31('输入名称或编号','Name or ID')
 box.setAttribute('role','combobox');box.setAttribute('aria-expanded','false')
 box.setAttribute('aria-autocomplete','list');box.setAttribute('aria-label',title)
 box.autocomplete='off';box.spellcheck=false
 el.append(box);s.after(el)
 box.value=s.selectedOptions[0]?.textContent||''
 box.title=tr31('点开后直接输入中文、英文或编号','Type a Chinese or English name or ID')
 s.hidden=true;s.tabIndex=-1;s.setAttribute('aria-hidden','true')
 function show(){
  if(open31?.box===box)return
  close31()
  const menu=document.createElement('div')
  menu.id='list31';menu.className='list31';menu.setAttribute('role','listbox');menu.dataset.native=''
  ;(s.closest('dialog')||document.body).append(menu)
  open31={box,menu,select:s}
  box.setAttribute('aria-expanded','true');box.setAttribute('aria-controls',menu.id)
  const r=box.getBoundingClientRect(),width=Math.min(innerWidth-16,Math.max(315,r.width)),above=innerHeight-r.bottom<225&&r.top>innerHeight-r.bottom
  Object.assign(menu.style,{width:width+'px',left:Math.max(8,Math.min(innerWidth-width-8,r.left))+'px',maxHeight:Math.max(100,Math.min(360,above?r.top-12:innerHeight-r.bottom-12))+'px',[above?'bottom':'top']:(above?innerHeight-r.top+4:r.bottom+4)+'px'})
  const opts=Array.from(s.options,(o,i)=>{
   const item=book[o.value],enemy=s.id==="target32"?targets[+o.value]:null,label=(o.parentNode.tagName==='OPTGROUP'?o.parentNode.label+' · ':'')+o.textContent,alias=item?(EN30?item.n:item.en):''
   return {i,label,alias,id:o.value,disabled:o.disabled,key:fmt([label,alias,o.value,enemy?.search,item?.art,item?.alias29,item&&classes30[B.items[o.value]?.class],item&&B.items[o.value]?.class].join(' '))}
  }).filter(o=>!o.disabled)
  let rows=opts,pos=0
  function choose(j){
   if(!rows[j])return
   const old=s.selectedIndex
   s.selectedIndex=rows[j].i;close31();box.blur()
   if(old!==s.selectedIndex)s.dispatchEvent(new Event('change',{bubbles:true}))
  }
  function mark(j){
   if(!rows.length)return
   menu.querySelector('.active')?.classList.remove('active')
   pos=Math.max(0,Math.min(rows.length-1,j))
   const a=menu.children[pos];a.classList.add('active');box.setAttribute('aria-activedescendant',a.id)
   if(a.offsetTop<menu.scrollTop)menu.scrollTop=a.offsetTop
   if(a.offsetTop+a.offsetHeight>menu.scrollTop+menu.clientHeight)menu.scrollTop=a.offsetTop+a.offsetHeight-menu.clientHeight
  }
  function draw(q){
   const words=q.toLowerCase().split(/\s+/).map(fmt).filter(Boolean)
   rows=words.length?opts.filter(o=>words.every(w=>o.key.includes(w))):opts
   if(q)rows.sort((a,b)=>Number([b.label,b.alias,b.id].map(fmt).includes(fmt(q)))-Number([a.label,a.alias,a.id].map(fmt).includes(fmt(q))))
   menu.innerHTML=rows.map((o,j)=>'<div id="pick31-'+j+'" data-i="'+j+'" role="option" aria-selected="'+(s.selectedIndex===o.i)+'">'+esc(o.label)+(o.alias?'<small>'+esc(o.alias+' · '+o.id)+'</small>':'')+'</div>').join('')||'<small>'+tr31('无匹配项，按 Esc 取消','No matches · Esc to cancel')+'</small>'
   menu.scrollTop=0;mark(q?0:rows.findIndex(o=>o.i===s.selectedIndex))
  }
  menu.onmousedown=e=>e.preventDefault()
  menu.onclick=e=>{const hit=e.target.closest('[data-i]');if(hit)choose(+hit.dataset.i)}
  box.oninput=()=>draw(box.value)
  box.onkeydown=e=>{
   if(e.isComposing||e.keyCode===229)return
   if(e.key==='Escape'){e.stopPropagation();e.preventDefault();close31();box.blur()}
   if(e.key==='Enter'){e.preventDefault();choose(pos)}
   if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();mark(pos+(e.key==='ArrowUp'?-1:1))}
   if(e.key==='Tab')close31()
  }
  box.value='';draw('')
 }
 box.onfocus=show;box.onclick=show
 box.onblur=()=>{if(open31?.box===box)close31()}
}
function refresh31(){
 if(open31&&!open31.box.isConnected)close31()
 for(const s of document.querySelectorAll('main select, dialog select')){
  if(!s.dataset.search31&&s.options.length>=7)picker31(s)
  else if(open31?.select!==s&&s.nextElementSibling?.classList.contains('picker31'))s.nextElementSibling.firstChild.value=s.selectedOptions[0]?.textContent||''
 }
}
function init31(){
 let queued=false
 const schedule=()=>{if(!queued){queued=true;queueMicrotask(()=>{queued=false;refresh31()})}}
 new MutationObserver(schedule).observe(document.body,{childList:true,subtree:true,characterData:true})
 window.addEventListener('resize',()=>open31?.box.blur())
 document.addEventListener('scroll',e=>{if(open31&&e.target!==open31.menu)open31.box.blur()},true)
 document.addEventListener('pointerdown',e=>{if(open31&&!open31.menu.contains(e.target)&&e.target!==open31.box)open31.box.blur()},true)
 schedule()
}
const terms31={
 '直伤 / 秒':['直伤 / 秒','Damage per second','预计直伤除以重复间隔，不含异常爆发。','Direct damage divided by the repeat interval. Excludes status bursts.'],
 '削韧 / 秒':['削韧 / 秒','Stance per second','单次削韧除以重复间隔，未扣除架势恢复。','Stance damage divided by the repeat interval before recovery.'],
 '武器 AR':['武器面板攻击','Weapon AR','当前强化、质变和属性补正后的物理、魔力、火、雷、圣之和。尚未计入附魔、伤害增益、招式倍率和敌方防御。AR 是 Attack Rating 的缩写。','Sum of five damage types after upgrade, affinity and scaling. Excludes coating, attack buffs, motion values and target defense. AR means Attack Rating.'],
 '增益折算':['附魔与增益后攻击','Buffed attack','把可计入的附魔和通用增益分别应用到各属性，再相加取整。各属性仍会分别经过敌方防御。','Adds modeled coatings and general buffs by damage type, then sums and rounds down. Each damage type still faces defense.'],
 '动作折算':['含动作加成的攻击','Attack with move bonuses','在增益后攻击的基础上，计入仅限所选动作的加成，例如跳跃攻击护符。这里没有乘招式本身的倍率。想看敌人掉多少血，请到战斗模拟查看预计直伤。','Includes modeled bonuses specific to the selected move, such as jump attacks. Does not multiply by the motion value. See Combat for damage after defense.'],
 '强韧度':['装备强韧度','Equipment poise','影响自己被击中时能否继续动作。这里显示防具与已计入的护符折算值，不含攻击时的临时强韧。','Your resistance to being interrupted, from armor and modeled talismans. Excludes temporary attack poise.'],
 '动作削韧':['对敌削韧','Stance damage','命中会消耗敌人的架势。累计到阈值可能使其失衡。这里是配装页的参考值，逐段数值看战斗模拟。','Depletes the enemy stance meter. This is a build preview. See Combat for hit details.'],
 '削韧':['对敌削韧','Stance damage','消耗目标架势的数值，不是生命伤害，也不是自身的抗打断能力。','Damage to enemy stance, separate from HP damage and your own poise.'],
 '预计直伤':['预计直伤','Estimated direct damage','各命中段分别计算防御和减伤后，再把每段的整数伤害相加。未计入异常爆发、持续掉血或特殊部位。','Sums damage rounded down per hit after defense and negation. Excludes status bursts, damage over time and weak points.'],
 '失衡阈值':['敌人失衡阈值','Stance threshold','目标在没有恢复的情况下，通常需要累计这么多削韧才会失衡。特殊机制可能例外。','Stance damage required before recovery. Special enemies may have different mechanics.'],
 '恢复延迟（秒）':['架势恢复延迟（秒）','Stance recovery delay (s)','敌人停止受到削韧后，开始恢复架势前的等待时间。','Time before stance starts recovering after stance damage stops.'],
 '精力恢复加值':['每秒额外回复精力','Extra stamina per second','已计入的装备和增益额外提供的恢复速度，不含基础恢复。','Extra regeneration from modeled equipment and buffs, excluding base recovery.'],
 '预计击杀次数':['预计击杀动作数','Moves to defeat','按相同动作重复全中估算。一次动作可能打中多段。','Assumes the same action connects fully each time. A move can contain several hits.'],
 '每次失衡所需动作':['预计失衡动作数','Moves to stagger','失衡阈值除以本次削韧，向上取整。间隔太长可能触发架势恢复。','Stance threshold divided by stance damage, rounded up. Long gaps may allow recovery.'],
 '生命':['最大生命','Max HP','能承受的生命损失上限。','Maximum health.'],
 '专注':['最大专注','Max FP','施法和战技消耗的资源。','Resource spent on spells and skills.'],
 '精力':['最大精力','Max stamina','攻击、翻滚和格挡所用的资源。','Resource used by attacks, rolls and blocks.']
}
function metric31(k,v){
 const t=terms31[k]
 if(!t)return '<div><small>'+k+'</small><b>'+v+'</b></div>'
 const msg=tr31(t[2],t[3])
 return '<div data-native><button type="button" class="why31" title="'+esc(msg)+'" onclick="explain31(\''+k+'\')">'+esc(tr31(t[0],t[1]))+' ⓘ</button><b>'+v+'</b></div>'
}
function explain31(k){
 const t=terms31[k]
 pop('<article data-native><h2>'+esc(tr31(t[0],t[1]))+'</h2><p>'+esc(tr31(t[2],t[3]))+'</p>'+gloss31()+'</article>')
}
function gloss31(){
 return '<details data-native class="guide31"><summary>'+tr31('怎么看这些数字？','How to read these stats')+'</summary><p>'+tr31('先看自己的面板攻击，再看动作加成。战斗模拟会继续计算招式倍率和目标防御，得到预计直伤。','Start with attack rating, then apply move bonuses. Combat applies motion values and target defenses to estimate HP loss.')+'</p>'+Object.values(terms31).map(t=>'<p><strong>'+esc(tr31(t[0],t[1]))+'</strong><br>'+esc(tr31(t[2],t[3]))+'</p>').join('')+'</details>'
}


const T32=tx30
let field32='weight',lo32='',hi32='',simple32=load('simple32',false),safe32=load('safe32',false)
function filter32(){
 const t=T32
 return '<details data-native class="range32"><summary>'+t('范围筛选与显示','Ranges and display')+'</summary>'+select30()+sel(t('字段','Field'),[['weight','重量','Weight'],['poise','防具强韧','Armor poise'],['str','力气需求','STR required'],['dex','灵巧需求','DEX required'],['phys','基础物理','Base physical'],['fp','法术 FP','Spell FP']].map(([k,z,en])=>opt(k,t(z,en),field32)).join(''),'field32=this.value;list()')+
 '<div class="between">'+['lo','hi'].map((k,i)=>'<input type="number" step="any" placeholder="'+(i?t('最大','Max'):t('最小','Min'))+'" value="'+(i?hi32:lo32)+'" oninput="'+k+'32=this.value;list()">').join('')+'</div>'+
 [['simple32',t('简洁模式','Compact view'),simple32],['safe32',t('隐藏追忆、大卢恩和 Boss 列表（搜索可见）','Hide remembrances, Great Runes and boss lists until searched'),safe32]].map(([k,l,v])=>'<label>'+l+'<input type="checkbox" '+(v?'checked':'')+' onchange="'+k+'=this.checked;localStorage.setItem(&quot;desk.'+k+'&quot;,JSON.stringify(this.checked));list()"></label>').join('')+'</details>'
}
function matches32(o,q){
 if(!q&&safe32&&['追忆','大卢恩'].includes(o.t))return false
 if(lo32!==''||hi32!==''){
  const v=field32==='phys'?(o.w?o.base[0]:null):field32==='fp'?o.spell?.[3]:['str','dex'].includes(field32)?(o.w?variants(o)[0].requirements[field32]||0:null):o[field32]
  if(v==null||lo32!==''&&v<+lo32||hi32!==''&&v>+hi32)return false
 }
 return o.search.includes(q)||({'回血':['恢复hp','恢复血量','恢复生命','恢复血','restoreshp','恢复自身血量'],'回蓝':['恢复fp','恢复专注','restoresfp'],'法杖':['辉石杖','glintstonestaff'],'跳劈':['跳跃攻击','跳跃重击','jumpattack'],'削韧':['架势','失衡','stancedamage']}[q]||[]).some(x=>o.search.includes(x))
}
function early32(o){
 const t=T32,r=o.w?weaponStats(variants(o)[0],0,compute(b).stats,b.two):null
 return (r?'<p class="'+(r.lack.length?'warn':'gold')+'">'+(r.lack.length?t('当前缺少属性','Requirements unmet')+' · '+r.lack.map(k=>t(attributes[3+keys.indexOf(k)],k.toUpperCase())+' '+variants(o)[0].requirements[k]).join(' / '):t('当前属性满足需求','Requirements met'))+'</p>':'')+
 (!o.loc?.length&&!o.fixed?.length?'<p><small>'+t('暂无固定坐标','No mapped location')+'</small></p>':'<details '+(simple32?'':'open')+'><summary>'+t('获取位置','Locations')+' · '+((o.loc?.length||0)+(o.fixed?.length||0))+'</summary>'+locations(o)+'</details>')
}
function skillBonus32(){
 const v=b.tal.includes('A1231')?1.15:b.tal.includes('A1230')?1.1:1
 return v===1?'':'<p data-native>'+T32('战技专用倍率，不计入普通攻击','Skill multiplier only, excluded from normal attacks')+' × '+v+'</p>'
}
function start32(){
 const header=document.querySelector('header')
 header.insertAdjacentHTML('beforeend',researchButton101()+'<span data-native>'+btn(T32('备份与恢复','Backup & restore'),'vault32()')+'</span>')

 ready32=true
}
const status32={match:['参数交叉一致 · 未实测','Cross-checked, untested'],branch:['武器标记含义待核','Flag meaning pending'],noRef:['无外部数值','No reference'],frames:['帧或映射待核','Frame mapping pending'],legacy:['旧事件未匹配','Earlier event differs'],noEvent:['未找到事件','Event missing']}
function audit32(){
 const t=T32
 pop('<article data-native><h2>'+t('数据核验 · 出手韧性','Data audit · attack poise')+'</h2>'+btn(t('历史差异','Earlier differences'),'audit29()')+' '+btn(t('导出筛选结果','Export filtered CSV'),'export32()')+
 '<p>'+t('457 件武器共 13,223 个动作组合。159 件有记录，100 件至少一条参数一致。未收录不代表零。','457 weapons, 13,223 moves. 159 have records, 100 have at least one match. Missing is not zero.')+'</p><small>'+t('2,883 条记录中 1,663 条参数一致，1,220 条待核。乘积仅按武器系数 × 1000 × 动作系数计算。不能直接与装备强韧相加。','1,663 of 2,883 agree. 1,220 pending. The product is only the weapon factor × 1000 × move factor. Do not add armor poise.')+'</small><p><input id="auditQ32" placeholder="'+t('武器、动作、编号','Weapon, move, ID')+'" oninput="rows32()"> <select id="auditS32" onchange="rows32()">'+opt('',t('全部','All'),'')+opt('pending',t('全部待核','All pending'),'')+Object.entries(status32).map(([k,v])=>opt(k,t(...v),'')).join('')+'</select></p><div id="auditRows32"></div></article>')
 rows32()
}
let auditList32=[]
function rows32(offset=0){
 const q=fmt($('#auditQ32').value),status=$('#auditS32').value,t=T32
 const rows=[]
 for(const [id,x] of Object.entries(B.items))if(x.poise31){
  for(const [key,[code,add,ref,link,old]]of Object.entries(x.poise31)){
   if(status&&(status==='pending'?code==='match':status!==code))continue
   const m=B.moves[x.mv][key.slice(0,2)].find(z=>z[0]===key.slice(3)),anim=m[6][0],window=B.poise31[anim]?.[0]
   if(!fmt([id,book[id].n,book[id].en,key,friendly(key),anim].join(' ')).includes(q))continue
   rows.push([id,item31(id),EN30?key:friendly(key),anim,window?window[0]+'–'+window[1]:'—',x.flag32,window?.[6]!=null?Math.round(x.innate31*window[6]*1000)/1000:'—',typeof ref==='number'?ref:'—',t(...status32[code]),link?'✓':'—',old?'✓':'—'])
  }
 }
 const labels=['ID',t('武器','Weapon'),t('动作','Move'),t('动画','Animation'),t('帧','Frames'),'isValidTough_ProtSADmg',t('参数乘积','Product'),t('社区','Reference'),t('结论','Status'),t('帧表','Frames OK'),'1.14']
 auditList32=[labels,...rows]
 $('#auditRows32').innerHTML=(offset?btn('←','rows32('+(offset-50)+')'):'')+' '+Math.min(offset+1,rows.length)+'–'+Math.min(offset+50,rows.length)+' / '+rows.length+' '+(offset+50<rows.length?btn('→','rows32('+(offset+50)+')'):'')+table(labels,rows.slice(offset,offset+50).map(r=>r.map(esc)))
}
function download32(name,body,type){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([body],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
}
function export32(){download32('Poise-1.01.csv','\uFEFF'+auditList32.map(row=>row.map(v=>'"'+csv35(v).replaceAll('"','""')+'"').join(',')).join('\r\n'),'text/csv')}


let ready32=false,timer32,last32='',backupError32=false
const keys32=k=>/^desk\.(b|plans|fav|selected|cat|term|only|combat2|chains31|locale|safe32|simple32|check101)$/.test(k)||/^fextralife-offline-v1:[\w-]+$/.test(k)
function snapshot32(){
 const state=Object.fromEntries(Object.keys(localStorage).filter(keys32).map(k=>{
  const raw=localStorage.getItem(k)
  if(!/^desk\.(b|plans|combat2|chains31)$/.test(k))return [k,raw]
  return [k,JSON.stringify(normalizeSaved102(k.slice(5),JSON.parse(raw)))]
 }))
 return {...B.meta,scope:'PvE direct + optional status estimates / 主表直伤，异常伤害另列，不含敌人行为及联机',created:new Date().toISOString(),port:location.port,state}
}
async function write32(doc){
 const r=await fetch('/desk-snapshots',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(doc)})
 if(!r.ok)throw Error('HTTP '+r.status)
}
function schedule32(){
 if(!ready32)return
 clearTimeout(timer32)
 timer32=setTimeout(async()=>{
  const data=snapshot32(),sig=JSON.stringify(data.state)
  if(last32===sig)return
  try{await write32(data);last32=sig;backupError32=false}catch{if(!backupError32)toast(T32('本机快照失败，请导出备份','Snapshot failed. Export a backup.'));backupError32=true}
 },1800)
}
function exportVault32(){
 download32('RingDesk-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify(snapshot32()),'application/json')
}
async function vault32(){
 const t=T32
 pop('<article data-native><h2>'+t('备份与恢复','Backup & restore')+'</h2><p>'+t('当前端口','Port')+' '+location.port+' · '+plans.length+' '+t('套配装','builds')+' · '+fav.length+' '+t('件收藏','favorites')+' · '+load('chains31',[]).length+' '+t('套组合','sequences')+'</p><p>'+t('包含本端口的配装、战斗设置、组合、收藏、语言和攻略地图手动进度。游戏存档不会写入。地图操作后请回到研习录导出。','Includes local planner, combat, sequences, favorites, language and guide progress. No game saves. Return here after editing map progress.')+'</p>'+
 btn(t('导出备份文件','Export backup'),'exportVault32()','primary')+' '+btn(t('保存本机快照','Save local snapshot'),'manual32()')+' '+btn(t('从文件恢复','Restore from file'),'document.getElementById("file32").click()')+
 '<input id="file32" type="file" hidden accept=".json" onchange="import32(this.files[0])"><h3>'+t('本机最近 16 份快照 · 可跨端口恢复','Last 16 local snapshots · restore across ports')+'</h3><div id="snap32"></div></article>')
 try{
  const list=await (await fetch('/desk-snapshots')).json()
  if($('#snap32'))$('#snap32').innerHTML=list.map(k=>'<p>'+esc(k)+' '+btn(t('预览恢复','Preview'),"preview32('"+k+"')")+'</p>').join('')||t('尚无快照','No snapshots')
 }catch{if($('#snap32'))$('#snap32').textContent=t('无法读取本机快照，请使用文件备份。','Snapshots unavailable. Use file backups.')}
}
async function manual32(){
 try{await write32(snapshot32());vault32()}catch{alert(T32('快照失败，请导出文件','Snapshot failed. Export a file.'))}
}
async function preview32(name){
 try{const r=await fetch('/desk-snapshots?'+encodeURIComponent(name));await restore32(await r.json())}catch(e){alert(String(e))}
}
async function import32(file){
 if(!file)return
 try{if(file.size>4194304)throw Error('4 MB');await restore32(JSON.parse(await file.text()))}catch(e){alert(String(e))}
}
function validate32(doc){
 const fail=()=>{throw Error(T32('备份版本或内容无效','Invalid backup or schema'))}
 if(!((doc?.schemaVersion===32&&['3.0.0','3.1.0','3.2.0'].includes(doc.appVersion))||(doc?.schemaVersion===33&&['3.3.0','3.4.0'].includes(doc.appVersion))||(doc?.schemaVersion===34&&['3.5.0','3.6.0','3.7.0','3.8.0','3.9.0','3.10.0','3.11.0','3.12.0','3.13.0','3.14.0','3.15.0','3.16.0','3.17.0','3.18.0','3.19.0','1.0.0','1.0.1','1.0.2','1.01'].includes(doc.appVersion)))||doc.sha256!==B.meta.sha256||!doc.state?.['desk.b'])fail()
 const data={}
 for(const [k,s]of Object.entries(doc.state)){
  if(!keys32(k)||typeof s!=='string')fail()
  if(k==='desk.locale'){if(!['zh','en'].includes(s))fail();continue}
  const v=data[k]=JSON.parse(s,(key,val)=>{
   if(['__proto__','prototype','constructor'].includes(key)||typeof val==='string'&&/[<>]/.test(val)&&!['name','q','title'].includes(key)&&k!=='desk.term')fail()
   if(typeof val==='number'&&!Number.isFinite(val))fail()
   return val
  })
  if(doc.appVersion!=='1.01'&&/^desk\.(b|plans|combat2|chains31)$/.test(k)){
   normalizeSaved102(k.slice(5),v);doc.state[k]=JSON.stringify(v)
  }
  if(v==null||k==='desk.check101'&&!validChecklist101(v))fail()
 }
 function build(x){
  if(!book[x?.weapon]?.w||!Array.isArray(x.stats)||x.stats.length!==8||!x.stats.every(n=>Number.isInteger(n)&&n>=1&&n<=99)||!Array.isArray(x.armor)||x.armor.length!==4||x.tal?.length!==4||x.mix?.length!==2||!Number.isInteger(x.up)||!Number.isInteger(x.action))fail()
  for(const id of [...x.armor,...x.tal,...x.mix,...(x.spares||[]),x.ash,x.coat,x.aura,x.body,x.rune30])if(id&&!book[id])fail()
  if(x.spares&&(!Array.isArray(x.spares)||x.spares.length!==5||x.spares.some(id=>id&&!book[id]?.w)))fail()
  if(doc.appVersion==='1.01'&&[x,x.left39,...Object.values(x.reserve39||{})].some(g=>g&&!validCoatTool102(g)))fail()
  if(x.left39&&(x.left39.weapon!==x.spares?.[2]||!valid39(x.left39)))fail()
  for(const [i,g] of Object.entries(x.reserve39||{}))if(!['0','1','3','4'].includes(i)||x.spares?.[i]!==g.weapon||!valid39(g))fail()
  const r=compute(x);if(!Number.isFinite(r.power)||x.up<0||x.up>r.max)fail()
 }
 build(data['desk.b'])
 for(const p of data['desk.plans']||[])build(p.b)
 for(const id of data['desk.fav']||[])if(!book[id])fail()
 const f=data['desk.combat2']
 if(f&&doc.appVersion.startsWith('3.')&&Number(doc.appVersion.split('.')[1])<17&&f.whole44===undefined)f.whole44=false
 if(f&&!resolve35(f))fail()
 if(f?.ammo&&!Object.hasOwn(B.ammo29,f.ammo))fail()
 if(f)doc.state['desk.combat2']=JSON.stringify(f)
 if(f&&(!targets[f.target]||!book[f.spell]?.spell||!book[f.cast]?.w||!Number.isInteger(f.cycle)||f.cycle<1||f.cycle>8||!Number.isInteger(f.count)||f.count<1||f.count>99))fail()
 let steps36=0,reps36=0
 for(const a of [...(data['desk.chains31']||[]),{steps:f?.steps31||[]}]){
  if(!Array.isArray(a.steps)||(steps36+=a.steps.length)>10000)fail()
  for(const s of a.steps){
   if((reps36+=s.reps)>100000)fail()
   if(!['weapon','spell','skill','events','goods'].includes(s.kind)||!book[s.weapon]?.w||!Number.isInteger(s.reps)||s.reps<1||s.reps>99||!(s.gap>=.05&&s.gap<=60)||!Number.isInteger(s.up))fail()
   if(doc.appVersion==='1.01'&&(!validCoatTool102(s)||s.left39&&!validCoatTool102(s.left39)))fail()
   if(s.left39&&(!valid39(s.left39)||!s.spares||s.spares[2]!==s.left39.weapon||s.spares.length!==5||s.spares.some(id=>id&&!book[id]?.w)))fail()
   if(s.kind==='goods'&&(!valid45(s)||s.parts||s.ammo||s.buff41||s.art33!=null))fail()
   if(s.kind==='weapon'&&!s.ammo&&!motion33(s))fail()
   if(s.kind==='spell'){
    if(!book[s.spell]?.spell||!Number.isInteger(s.part)||!B.items[s.spell]?.segments?.[s.part]||!Number.isInteger(s.count)||s.count<1||s.count>99)fail()
    const tool=book[s.cast]?.w&&variants(book[s.cast])[0]
    if(!tool||!tool[book[s.spell].t==='魔法'?'sorceryTool':'incantationTool']||!Number.isInteger(s.level)||s.level<0||s.level>=DB.reg.reinforceTypes[tool.reinforceTypeId].length)fail()
    if(s.castHand101!=null&&!['R','L','both','auto'].includes(s.castHand101))fail()
   }
   if(s.cost37!=null&&(!['skill','events'].includes(s.kind)||!Number.isInteger(s.cost37)||!Number.isFinite(B.costs[s.cost37])||!s.parts?.some(([z])=>z[0]===s.cost37)||!(s.kind==='events'?Object.values(B.dlcEvents).some(rows=>rows.some(z=>z[0]===s.cost37)):B.skills[s.art33]?.[2].some(z=>z[0]===s.cost37))))fail()
   if(s.buff41&&(s.kind!=='skill'||!B.buffs41[s.art33]||art41(s)!==s.art33||s.low33))fail()
   if(s.ammo&&!Object.hasOwn(B.ammo29,s.ammo))fail()
   if(s.omit42&&(!Array.isArray(s.omit42)||s.omit42.length>30||s.omit42.some(j=>!Number.isInteger(j)||j<0||j>30)))fail()
   if(s.leftTwo42&&(!s.left39?.weapon||s.two))fail()
   stepTitle31(s);roll31(s,target(),0)
  }
 }
 return data
}
async function restore32(doc){
 const t=T32,d=validate32(doc)
 if(!confirm((doc.appVersion!==B.meta.appVersion?t('旧备份将按新版规则重算。3.16 及以前未选择的爆发公式保留仅百分比，3.17 起默认整笔。睡眠护符未选范围默认关闭，重力石共享段限一次。','Older backups recalculate. Unset burst option keeps HP-only through 3.16 and whole from 3.17. Unset sleep proximity is off. Shared gravity wave capped at one.')+'\n':'')+t('仅恢复可信备份。将替换当前数据，先自动备份。','Only restore trusted backups. Current data will be backed up and replaced.')+'\n'+doc.created+' · '+doc.port+'\n'+(d['desk.plans']||[]).length+t(' 套配装，',' builds, ')+(d['desk.fav']||[]).length+t(' 件收藏，',' favorites, ')+(d['desk.chains31']||[]).length+t(' 套组合',' sequences')))return
 clearTimeout(timer32)
 const old=snapshot32()
 await write32(old)
 function apply(state){for(const k of Object.keys(localStorage).filter(keys32))localStorage.removeItem(k);for(const [k,v]of Object.entries(state))localStorage.setItem(k,v)}
 try{apply(doc.state)}catch(e){apply(old.state);throw e}
 location.reload()
}

function csv35(v){const x=String(v);return /^\s*[=+@-]/.test(x)?"'"+x:x}

function startup35(){
 const key='desk.combat2'
 try{
  const raw=localStorage.getItem(key)
  if(raw==null)return
  const doc={...B.meta,state:{'desk.b':JSON.stringify(b),[key]:JSON.stringify(normalizeSaved102('combat2',JSON.parse(raw)))}}
  validate32(doc)
  localStorage.setItem(key,doc.state[key])
 }catch{
  try{localStorage.setItem('desk.invalid35',localStorage.getItem(key)||'')}catch{}
  F={target:defaultTarget38(),cycle:1,bless:0,spell:'G4000',cast:'W33000000',up:0,mode:'weapon',part:0,count:1,move:'',gap:1,stat:10}
  toast(tx30('旧战斗设置无法验证，已使用默认值','Invalid combat state. Defaults restored.'))
 }
}
