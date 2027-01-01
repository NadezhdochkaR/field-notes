from lab import do
from s1 import M
from model import *
import json
print(do('note',text='Знак обхода не скачок: он гладкий, tanh(8*S), S = удвоенная площадь со знаком (почти прямая тройка: 0.214 при S=0.027, 0.796 при S=0.136)'))
print(do('task',text='Серия 9: площадь или угол стоит под tanh - почти прямые тройки другого размера и с другим атомом в середине, и при h=1'))
L=[{'atoms':[['вел',0,0],['дор',1.0,0],['сун',.5,.06]],'h':0},{'atoms':[['вел',.6,.07],['дор',1.25,0],['сун',0,0]],'h':1},{'atoms':[['вел',0,0],['дор',.6,.1],['сун',1.3,0]],'h':0}]
r=M(L)
for q,e in zip(L,r['E']): print(e,'E3 изм',round(e-E2(q['atoms']),3),'модель',round(E3(q['atoms'],q['h']),3))
print(r['left']); n=0;mx=0
for line in open('data.jsonl'):
    q=json.loads(line)
    if 'q' in q:
        for a,e in zip(q['q'],q['r']['E']): n+=1; d=abs(E(a['atoms'],a['h'])-e); mx=max(mx,d); d>.001 and print('РАСХ',a,e,d)
print('всего',n,'макс ошибка',mx)
