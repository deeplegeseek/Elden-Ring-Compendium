"""Generate reproducible parameter cases. No game process, save or screen access."""
from pathlib import Path
import csv,json
__file__=str(Path('tests/run.py').resolve())
exec(Path(__file__).read_text('utf-8-sig').split(' print(ev("""')[0]+"""
 cases=ev('''()=>{
 const out=[]
 for(const [id,aff,two,move,boss,bless] of [
 ['W11010000',0,false,'R1 1',21200056,0],['W110000',0,true,'R1 1',21200056,0],
 ['W64500000',11,true,'Guard Counter',21200056,0],['W9000000',5,true,'R1 1',51300099,0],
 ['W9000000',5,true,'R1 1',51300099,10],['W9000000',0,false,'R1 1',33501920,0],
 ['W9000000',0,false,'R1 1',43114006,0]]){
  b.stats.fill(id==='W11010000'?10:60);setWeapon(id);b.up=0;b.aff=aff;b.two=two
  F.mode='weapon';F.move=move;F.cycle=1;F.bless=bless;F.target=targets.findIndex(t=>+t.id===boss);fight()
  const e=target(),m=motion33(draft31),v=calcWeapon(b,e,m)
  if(m[0]!==move||b.aff!==aff||b.weapon!==id)throw Error(id)
  out.push([b.stats.join('/'),id,book[id].n,b.up,aff,two?'双手':'单手',move,boss,e.z,bless,e.bless,m[6][1].map(z=>z[0]+' ['+z[5]+'-'+z[6]+']').join(' / '),JSON.stringify(v.hits),sumHits(v.hits),v.st,e.delay,e.auto34?'13（估算）':'不自动恢复'])
 }
 return out
}''')
 assert not errors,errors
 br.close()
server.shutdown()
""")
with open('../3.6_engine_cases.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f)
 w.writerow(['八维（游戏顺序）','武器ID','武器','强化','质变ID','持握','动作','敌人ID','一周目目标','幽影树庇佑等级','应用庇佑倍率','攻击ID与参数帧窗','各段属性伤害试算','合计伤害试算','削韧试算','架势延迟参数','恢复每秒','实际命中部位','实际帧','实测伤害','误差','证据'])
 for c in cases:w.writerow(c+['','','','','未实测'])
print([(c[2],c[8],c[10],c[13]) for c in cases])
