from bs4 import BeautifulSoup
from pathlib import Path
import urllib.request as u,concurrent.futures as cf,re
def get(name):
 host='https://eldenring.wiki.fextralife.com/'
 for n in range(3):
  try:
   r=u.urlopen(u.Request(host+name,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/132.0.0.0 Safari/537.36'}),timeout=14)
   s=BeautifulSoup(r.read(),'html.parser')
   a=s.select_one('.mw-parser-output')
   if not a:continue
   Path('cache/'+name+'.txt').write_text(a.get_text(' ',strip=True),'utf8')
   Path('cache/'+name+'.html').write_text(str(a),'utf8')
   print(name,len(str(a)));return
  except Exception as e:err=e
 print(name,'failed')
with cf.ThreadPoolExecutor(4) as p:list(p.map(get,["St._Trina%27s_Smile","Eternal_Sleep","Velvet_Sword_of_St._Trina","Uchigatana","Weapons_Comparison_Tables","Golden_Vow_(Spell)","Glintstone_Pebble","Bloodhound%27s_Fang","Rogier%27s_Rapier","Stonebarb_Cracked_Tear","Flame,_Grant_Me_Strength","Sleep","Weapons","Night_Comet","Rock_Sling","Catch_Flame"]))
