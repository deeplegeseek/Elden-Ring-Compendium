exec(open('battle_data.py',encoding='utf8').read().split('atk=read')[0])
from erlib import dcx,bnd4
import struct,ast,functools
d=Path('history')
src=(d/'er_files.py').read_text('utf8')
exec(src[src.index('def read_tae('):])
a=bnd4.BND4(dcx.decompress(modfiles.read(dvd,None,'/chr/c0000.anibnd.dcx'),oodle=helper))
taes=dict(read_tae(a.read(e)) for e in a.entries if e.name.endswith('.tae'))
def ev(sec,i,path=()):
 if (sec,i) in path or i not in taes.get(sec,{}):return []
 events,imp=taes[sec][i]
 return events+(ev(*divmod(imp,1000000),path+((sec,i),)) if imp else [])
b=json.loads(Path('site/battle.json').read_bytes())
get=functools.lru_cache(None)(row)
mapping=ast.literal_eval((d/'import.py').read_text('utf8').split('MOVE_NAMES = ')[1].split('\ndef fetch')[0].strip())
ids={v.removesuffix(' Release'):int(k) for k,v in mapping.items()}
def localhits(w,g,u):
 i=ids[g+' '+u[0]]
 sec=next((s for s in (w['spAtkcategory'],w['wepmotionCategory']) if i in taes.get(s,{})),None)
 events=ev(sec,i);clock=frame_clock(events)
 hits=sorted((clock(s)+1,max(clock(s)+1,clock(e)),struct.unpack_from('<i',p,8)[0],t) for t,s,e,p in events if t in (1,2,307) and e<1e6)
 return sec,i,hits
def actions():
 for k,x in b['items'].items():
  if x.get('mv') is None:continue
  w=get('EquipParamWeapon',int(k[1:]))
  for g in ('1h','2h'):
   for u in b['moves'][x['mv']][g]:yield k,x,w,g,u

with open('../特殊动作逐段核验.tsv','w',encoding='utf-8-sig',newline='') as f:
 t=csv.writer(f,delimiter='\t');t.writerow('名称 英文 动作 核验 动画 攻击ID 物理% 魔力% 火% 雷% 圣% 削韧 物理类型 判定 起帧 末帧'.split())
 for k,x,w,g,u in actions():
  sec,i,hits=localhits(w,g,u);anim,ss,note=u[6][:3]
  assert anim==f'a{sec:03d}_{i:06d}'
  for aid,mv,sa,typ,j,start,end in ss:
   assert (j,start) in {(z[2],z[0]) for z in hits}
   assert aid in rows['AtkParam_Pc']
   t.writerow([items[k]['n'],items[k]['en'],g+' '+u[0],note,anim,aid,*mv,sa,typ,j,start,end])
with open('../战技参数覆盖.tsv','w',encoding='utf-8-sig',newline='') as f:
 t=csv.writer(f,delimiter='\t');t.writerow(['战技编号','名称','FP L2 / R1 / R2 / L1','具名行为数','状态'])
 for i,(n,cost,ss,dup) in b['skills'].items():
  t.writerow([i,n,' / '.join(str(z) if z>=0 else '—' for z in cost),len(set(z[0] for z in ss)),'同名需核对' if dup and ss else '有具名参数' if ss else '无具名攻击段或非直伤技能'])
p=Path('../法环研习录_架构与使用说明.md')
s=p.read_text('utf-8-sig').replace('# 法环研习录 2.0','# 法环研习录 2.2')
if '## 2.2 核验范围' not in s:
 s=s.replace('## 维护','''## 2.2 核验范围

- [特殊动作逐段核验](特殊动作逐段核验.tsv)列出 13,021 个动作组合。按本机规则 11730034 和 c0000.anibnd.dcx 核验所列动画、判定编号和起帧。265 个原候选中，248 个已补齐动画证据，17 个仍需核实判定分支。相同攻击编号的多个弹道事件只按选定次数累加。
- [本机动画与弹道复核](本机动画与弹道复核.tsv)记录新增的事件和替代分支。战斗模拟中，196 个动作提供后续弹道。自选组合独立统计，右侧显示标准动作。后续弹的实际触发、碰撞位置及共用命中限制无法只凭参数确定。
- [战技参数覆盖](战技参数覆盖.tsv)列出 263 条有名称的记录，148 条在社区行名与本机参数之间找到攻击段关联，另 115 条含防御、移动、增益和未匹配技能。按当前武器和战灰筛选。战技按实际命中分别填次数。独立基础伤害的最终补正没有确定时只显示原值。DLC 页列出 304 个动画的候选行为，动画到战技名称的映射仍需核实。动画编号不能证明当前装备可用该战技。
- 法术页有 102 个多段法术可组合计算，17 个持续效果可估算单次生效期间的恢复或扣血。多次施法覆盖、持续刷新和每跳的游戏取整尚未实测。
- [Fextralife 单页复核](Fextralife单页复核.tsv)列出 85 条总表差异。对照 83 个单页，66 条所查字段与本机一致，14 条仍有差异，3 条无常规时长，2 条共用页面没有分等级重量。蓝秘密露滴的单页支持 10 秒。爆裂结晶露滴单页用 3.2 秒，总表用 3 秒，应用展示效果链自身时长，未测饮用动作起点。网站单页一致不代表能确定总表对应的历史版本。
- 动画文件的读取参考 [Game Animation Library](https://github.com/AtomechLLC/game-animation-library/blob/main/tools/frame_data/er_files.py)，事件和战技标签参考 [Smithbox](https://github.com/vawser/Smithbox/tree/5b0374f4d0ceb205d771442589f92d6307a4955b/src/Smithbox.Data/Assets)。核验属于文件与应用测试，未进行游戏内逐招实验。

## 维护''')
 s+='\n2.2 的补充数据脚本为 release22.py、single22.py、report22.py。patch22.py 从 2.1 界面快照和 extensions22.js 合并生成 battle.js。使用其他规则版本前要重新建立基准及历史对照。\n'
p.write_text(s,'utf-8-sig')

