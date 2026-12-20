import unittest
from enemy_registry import allocate,validate

class Check(unittest.TestCase):
 def test_registry(self):
  key='123-0123456789abcdef'
  row=dict(id=123,key35=key,key36=allocate(key),legacy36='er:123:0')
  ids={key:allocate(key)}
  validate([row],ids)
  for bad in [[row,row],[dict(row,legacy36='er:123:2')],[dict(row,key36=allocate('other'))]]:
   with self.assertRaises(ValueError):validate(bad,ids)

if __name__=='__main__':unittest.main()
