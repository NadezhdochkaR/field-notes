from lab import do
from s1 import M
from model import *
import json,random
for line in open('data.jsonl'):
    q=json.loads(line)
    if isinstance(q['q'] if 'q' in q else 0,list):
        for a,e in zip(q['q'],q['r']['E']):
            m=E(a['atoms'],a['h'])
            if abs(m-e)>.0015: print('РАСХОЖДЕНИЕ',a,e,m)
print(do('note',text='Добавка тройки: -chi*1.6*(1-h/0.6)*произведение трёх ступенек 1/(1+exp(20(r/r0-1.3))); от угла и площади не зависит, только замкнутый треугольник'))
print(do('task',text='Серия 6: предсказать моделью случайные постройки из 4-5 атомов при разных h: складываются ли тройки, нет ли четверных сил, насыщения'))
random.seed(5)
def rnd(n,R=1.15):
    at=[]
    while len(at)<n:
        p=[random.uniform(-R,R),random.uniform(-R,R)]
        if all(math.dist(p,a[1:])>.93 for a in at): at.append([random.choice(('вел','дор','сун'))]+[round(t,3) for t in p])
    return at
L=[]
while len(L)<16:
    a=rnd(4 if len(L)<6 else 5)
    if len({t[0] for t in a})==3 or len(L) in(3,7,11): L.append({'atoms':a,'h':random.choice((0,.3,.6,1))})
r=M(L);print(r['left'])
for q,e in zip(L,r['E']): print([a[0][0] for a in q['atoms']],q['h'],e,round(E(q['atoms'],q['h']),3),'E3',round(E3(q['atoms'],q['h']),2),'разн',round(e-E(q['atoms'],q['h']),3))
