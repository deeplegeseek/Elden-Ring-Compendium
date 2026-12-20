exec(open('diff26.py',encoding='utf-8-sig').read().split("print(len(dif)")[0])
import csv
def take(name):
 with open('../'+name+'.tsv',encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter='\t'))[1:]
sp={r[0]:r[9] for r in take('25祷告精力')}
allrows=[]
for k,n,en,diff,label,page,old,note,url,why in take('24网站差异归因'):
 if label=='无常规时长':continue
 if k in sp:why=sp[k]
 elif k=='G11017':why='单页 3.2 秒等于本机触发 2.9 秒加弹道寿命 0.3 秒。网页计时口径未说明。'
 elif label=='单页与本机一致':why='总表与单页不一致，单页支持本机。'+(note if old=='旧值吻合' else '总表来源版本未确定。')
 elif old=='旧值吻合':why=note
 elif '共享' in label:why='总表与本机不符，共享页面未区分强化等级。'
 allrows.append(['Fextralife',k,n,'总表 → 本机',diff,'单页 '+page,why,url])
for r in take('24动作差异归因'):
 why=r[-1]
 if '旧样本未复现' in why:why='判定 382 末段在可比规则中均为 80% 和 8.25，未见社区的 100% 和 5。'
 elif why=='显示精度或属性差':why='11.2125 保留三位小数为 11.213。'
 elif why=='属性标注冲突':why='属性顺序相反' if '2h' in r[2] else '外表多列一种属性，未证明两个判定均触发。'
 elif r[-2]:why=r[-2]
 allrows.append(['社区动作表',r[13],r[0],r[2]+' · '+r[3],' / '.join(r[4:10:2]),' / '.join(r[5:10:2]),why,r[10]+' '+r[11]])
for r in take('25全部历史核对'):
 if r[0]=='1.17.2':allrows.append(['社区战技法术表',r[3],r[4],r[5],r[6],r[8],r[-1],r[0]])
report('本机与资料库差异清单',['来源','编号','名称','项目','外表值或总表→本机','本机值或网页单页','原因或证据边界','出处或动画及攻击号'],allrows)
npc=[]
for e in b['enemies']:
 a=get('NpcParam',int(e['id']));rates=cuts(a)
 if rates==e['cut']:continue
 note='基础行和综合值口径不同，装备、阶段或常驻效果尚未拆分'
 if 'Crystalian' in e['n']:note='与结晶人未破壳减伤相符，不能直接用裸参数覆盖'
 if 'Bubble DR' in e['n']:note='社区记录含护罩阶段'
 npc.append([e['id'],e['z'],e['n'],e['place'],e['cut'],rates,note])
report('敌人减伤口径差异',['NPC','名称','记录','区域','社区综合减伤% 普通打击斩击突刺魔火雷圣','本机基础行% 同序','说明'],npc)
print(collections.Counter(r[0] for r in allrows),len(npc))
