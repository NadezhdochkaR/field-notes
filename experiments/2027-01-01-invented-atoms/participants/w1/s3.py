from lab import do
import json,numpy as np,math
from scipy.optimize import least_squares
D={('вел','дор'):(.444,-1.31,-.365),('вел','сун'):(-.374,-.53,-.136),('дор','дор'):(5.91,-.776,-.334),('дор','сун'):(3.916,-1.193,-.406),('сун','сун'):(1.09,-1.018,-.299)}
def m(r,D,r0,a):
    x=np.exp(-a*(r-r0)); return D*(x*x-2*x)
R=np.array([1,1.3,1.7])
for k,v in D.items():
    for a in (4,None):
        f=(lambda p:m(R,p[0],p[1],a)-v) if a else (lambda p:m(R,*p)-v)
        s=least_squares(f,[1,1.25] if a else [1,1.25,4]); print(k,a,s.x,s.fun)
do('note',text='Серия 2: все пары центральные, поле на пары не действует вовсе. Подгоняю Морзе. Значит поле проявляется только в тройках и больше')
do('task',text='Серия 3: тройки: есть ли трёхчастичная сила (отклонение от суммы пар), зависит ли от угла, от состава, и не там ли действует поле; зеркальные тройки')
def tri(a,b,c,ang,r1,r2):
    t=math.radians(ang); return [[a,r1,0],[b,0,0],[c,r2*math.cos(t),r2*math.sin(t)]]
L=[]
for ang in (60,90,120,180):
    for h in (0,1): L.append({'atoms':tri('вел','вел','вел',ang,1.04,1.04),'h':h})
L.append({'atoms':tri('вел','вел','вел',-90,1.04,1.04),'h':1})
L.append({'atoms':tri('вел','дор','сун',100,1.2,1.3),'h':0})
L.append({'atoms':tri('вел','дор','сун',100,1.2,1.3),'h':1})
L.append({'atoms':tri('вел','дор','сун',-100,1.2,1.3),'h':1})
r=do('measure',list=L)
json.dump([L,r],open('s3.json','w'))
for l,e in zip(L,r['E']): print(l['atoms'],l['h'],e)
print(r['left'])
