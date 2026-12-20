import urllib.request as u,concurrent.futures as cf
from pathlib import Path
def download(pair):
 name,url=pair
 for i in range(3):
  try:
   data=u.urlopen(u.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=14).read()
   Path(name).write_bytes(data); print(name,len(data));return
  except Exception as e:err=e
 print(name,err)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(8) as t:
  list(t.map(download,[('defs/'+k+'.xml','https://raw.githubusercontent.com/soulsmods/Paramdex/master/ER/Defs/'+{'SpEffectParam':'SpEffect','Magic':'MagicParam'}.get(k,k)+'.xml') for k in ['EquipParamWeapon','EquipParamProtector','EquipParamGoods','EquipParamAccessory','SpEffectParam','CalcCorrectGraph','CharaInitParam','EquipParamGem','Magic']]+[('tree.json','https://api.github.com/repos/ThomasJClark/elden-ring-weapon-calculator/git/trees/master?recursive=1')]))
