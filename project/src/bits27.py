exec(open('npc27.py',encoding='utf-8-sig').read().split('idx=collections')[0])
from reader27 import Reader27
for k in defs:
 try:
  rd=Reader27(params[k])
  diff=[f for f,a in defs[k].by_name.items() if f in rd.layout and (a.offset!=rd.layout[f][0] or (a.bits and a.bit_offset!=rd.layout[f][2])) and 'pad' not in f.lower()]
  print(k,len(diff),diff[:3])
 except Exception as exc:print(k,repr(exc))

