from lab import do
from s1 import M
from model import *
import itertools
print(do('note',text='Пары: Морзе, a=4; глубины вв .9 вд 1.0 вс .8 дд .7 дс 1.1 сс .6; r0 1.26 1.18 1.11 1.10 1.03 0.96. Поле на пары не действует'))
print(do('task',text='Серия 3: хвост Морзе (1.5-3) и сжатие; тройки: есть ли добавка сверх суммы пар, зависит ли она от поля, состава, порядка обхода'))
L=[{'atoms':[['вел',0,0],['дор',r,0]],'h':0} for r in (.8,1.5,2.,3.)]+[{'atoms':[['сун',0,0],['сун',1.6,0]],'h':0}]
s=1.1;h3=s*3**.5/2
for c in itertools.combinations_with_replacement(('вел','дор','сун'),3):
    for h in (0,1): L.append({'atoms':[[c[0],0,0],[c[1],s,0],[c[2],s/2,h3]],'h':h})
L.append({'atoms':[['вел',0,0],['сун',s,0],['дор',s/2,h3]],'h':1})
r=M(L);print(r['left'])
for q,e in zip(L,r['E']):
    print(''.join(a[0][0] for a in q['atoms']),q['atoms'][1][1],q['h'],e,round(e-E2(q['atoms']),3))
