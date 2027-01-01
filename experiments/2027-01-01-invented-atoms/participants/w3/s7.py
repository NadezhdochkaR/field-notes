from lab import do
from s1 import M
from model import *
import random
print(do('note',text='16 случайных построек: модель точна до 0.001, но почти везде тройная добавка была около нуля, это слабая проверка сложения троек'))
print(do('task',text='Серия 7: плотные куски решётки из 5 атомов, где 2-4 замкнутые тройки вдс сразу, одного и разного обхода: складываются ли они'))
s=1.08;h3=s*3**.5/2
fan=lambda n:[(0,0)]+[(s*math.cos(k*math.pi/3),s*math.sin(k*math.pi/3)) for k in range(4)]
strip=[(0,0),(s/2,h3),(s,0),(1.5*s,h3),(2*s,0)]
random.seed(3)
def mk(pts,names): return [[n,round(x+random.uniform(-.05,.05),3),round(y+random.uniform(-.05,.05),3)] for n,(x,y) in zip(names,pts)]
n={'в':'вел','д':'дор','с':'сун'}
L=[]
for w,pts in (('вдсдс',fan(0)),('свдвд',fan(0)),('двсвс',fan(0)),('вдсвд',strip),('свдсв',strip),('дсвсд',strip),('вдсдв',strip)):
    for h in (0.1,0.9): L.append({'atoms':mk(pts,[n[c] for c in w]),'h':h})
r=M(L);print(r['left'])
for q,e in zip(L,r['E']):
    a,h=q['atoms'],q['h']; print(''.join(t[0][0] for t in a),h,e,'E3',round(E3(a,h),3),'разн',round(e-E(a,h),4))
