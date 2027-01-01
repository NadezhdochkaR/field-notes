from lab import do
from model import *
import json,math,random
do('note',text='Серия 8: кольца, зеркала, память, движение: поле ни на что не влияет; спуск при h=0 и h=1 совпал до тысячных')
do('task',text='Серия 9, последняя: насыщенные звёзды при h=1 и 0.3, насыщение у порога n чуть больше 2, случайные тесные пятёрки вслепую')
v,d,s='вел','дор','сун'
def star(c,ns,r):
    return [[c,0,0]]+[[n,round(r*math.cos(2*math.pi*i/len(ns)),3),round(r*math.sin(2*math.pi*i/len(ns)),3)] for i,n in enumerate(ns)]
L=[{'atoms':star(v,[v,d,s,d],1.15),'h':1},{'atoms':star(d,[d,s,v,d],1.3),'h':.3},{'atoms':star(s,[s,d,v],1.3),'h':1},{'atoms':star(v,[v]*3,1.33),'h':1},{'atoms':star(d,[d]*3,1.72),'h':0}]
random.seed(3)
for h in (1,.7,0):
    at=[]
    while len(at)<5:
        p=[random.choice([v,d,s]),round(random.uniform(-1.1,1.1),3),round(random.uniform(-1.1,1.1),3)]
        if all(math.hypot(p[1]-q[1],p[2]-q[2])>.85 for q in at): at.append(p)
    L.append({'atoms':at,'h':h})
r=do('measure',list=L); json.dump([L,r],open('s9.json','w'))
for l,e in zip(L,r['E']): print(''.join(a[0][0] for a in l['atoms']),l['h'],e,'остаток',round(e-F(l['atoms']),3),'n=',np.round(coord(l['atoms']),2))
print(r['left'])
