import xml.etree.ElementTree as ET
import struct,re
from pathlib import Path
class Reader27:
 def __init__(self,p):
  self.buf=p.raw
  self.layout={}
  name=struct.unpack_from('<Q',self.buf,16)[0]
  typ=self.buf[name:self.buf.index(b'\x00',name)].decode()
  xml=next(x for x in schema27 if x.findtext('ParamType')==typ)
  pos=bits=0;prev=''
  for x in xml.find('Fields'):
   if not int(x.get('FirstVersion',0))<=11730034<int(x.get('RemovedVersion',99999999)):continue
   spec=x.get('Def').split('=')[0].strip()
   ty,field=spec.split(None,1);f=re.split(r'[:\[]',field)[0].strip()
   fmt=dict(u8='B',s8='b',dummy8='B',u16='H',s16='h',s32='i',u32='I',f32='f',fixstr='B',fixstrW='H',b32='i',u64='Q',s64='q',f64='d',angle32='f')[ty]
   n=struct.calcsize('<'+fmt)
   if ':' in field:
    width=int(field.split(':')[1])
    if prev!=fmt.upper() or width+bits>n*8:bits=0
    if bits==0:pos+=n
    self.layout[f]=(pos-n,fmt,bits,width)
    bits=(bits+width)%(n*8);prev=fmt.upper()
   else:
    prev='';bits=0;self.layout[f]=(pos,fmt,0,0)
    pos+=n*(int(field.split('[')[1].split(']')[0]) if '[' in field else 1)
  nr=int.from_bytes(self.buf[10:12],'little')
  self.off=dict(struct.iter_unpack('<i4xQ8x',self.buf[64:64+24*nr]))
  assert pos==p.row_size and len(self.off)==nr,(pos,p.row_size,nr,len(self.off))
 def __call__(self,i,f):
  delta,fmt,skip,width=self.layout[f]
  n=struct.unpack_from('<'+fmt,self.buf,self.off[i]+delta)[0]
  return n if not width else (n>>skip)&((1<<width)-1)
schema27=[ET.parse(f).getroot() for f in Path('history/defs27').glob('*.xml')]


