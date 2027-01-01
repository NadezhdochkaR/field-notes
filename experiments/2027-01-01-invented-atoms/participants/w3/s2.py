from lab import do
import json,itertools
P=[('вел','вел'),('вел','дор'),('вел','сун'),('дор','дор'),('дор','сун'),('сун','сун')]
print(do('note',text='Одиночки: 0 при h=1 в любых местах. Пара вел-дор r=1.15: -0.984, от поля и поворота не зависит, шума нет'))
print(do('task',text='Серия 2: минимумы шести пар при h=0 и зависит ли каждая пара от поля (h=1, r=1.05)'))
do('field',h=0)
for a,b in P:
    do('place',atoms=[[a,0,0],[b,1.15,0]]); r=do('relax'); print(a,b,r)
    open('data.jsonl','a').write(json.dumps({'relax':[a,b],'r':r},ensure_ascii=False)+'\n')
from s1 import M
L=[{'atoms':[[a,0,0],[b,1.05,0]],'h':h} for a,b in P for h in (0,1)]
print(M(L))
