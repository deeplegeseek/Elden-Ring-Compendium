exec(open('history25.py',encoding='utf-8-sig').read())
print('1.12 extra',collections.Counter(sum(eq(history[v][A,int(r[3]),r[5]],r[6]) for v in ['11210015','11220021','11240023']) for r in out if r[-1]=='其他版本吻合'))
for r in out:
 if '待证' in r[-2] and float(r[6])!=float(r[7]):print(r)
for r in spells:print(r[1],changes((M,int(r[0][1:]),'stamina_charge')))
for i in [511070,511071,511072,511073,511074,511075,511078,511079,511080]:print(i,changes((S,i,'effectEndurance')))
for i in [11101600,11101700]:
 for j,aid,n in bulletchain(i):
  print(j,aid,n,vals(get('AtkParam_Pc',aid),'atkDark atkPhys atkMag'),vals(get('Bullet',j),'life dist shootInterval'))
for i in [6400382,6402382]:
 print(i,[(aid,vals(get(A,aid),'atkPhysCorrection atkSuperArmorCorrection'))for aid in range(i-2,i+5) if get(A,aid)])
for i in [300000885,300200826,30300864,30300871,600000201,600000203,600000753]:print(i,changes((A,i,'overwriteAttackElementCorrectId')),changes((A,i,'atkPhys')))

