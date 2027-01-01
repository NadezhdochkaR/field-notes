from s2 import *
from model import etot
import numpy as np
P('note',text='Все девять новых построек предсказаны до 0.001, включая сжатые с энергией до 2057; h=0 и h=1 совпали до шестого знака. Один сун обслуживает много пар без насыщения')
P('task',text='Серия 7: не прячется ли действие поля между 0 и 1 (порог, резонанс), далеко от центра, или в тепловом движении')
Q=[[V,0,0],[S,1.25,0],[D,.428,.832],[S,-.696,1.184],[D,-1.0,.042]]
far=[[e,x+15,y-20] for e,x,y in Q]; rot=[[e,-y,x] for e,x,y in Q]; mir=[[e,-x,y] for e,x,y in Q]
L=[{'atoms':Q,'h':h} for h in (0,.05,.15,.25,.35,.45,.6,.7,.8,.9,.95,1)]+[{'atoms':q,'h':1} for q in (far,rot,mir)]
print(M(L)['E'], etot([a[0] for a in Q],[a[1:] for a in Q]))
for h in (0.0,0.5,1.0):
    P('place',atoms=Q); P('field',h=h); r=P('run',T=1.0)
    x=np.array([f['xy'] for f in r['frames']]); el=[a[0] for a in Q]
    print('h',h,'E-модель',[round(f['E']-etot(el,f['xy']),3) for f in r['frames']],'центр масс',x.mean(1)[-1],'средняя E',np.mean([f['E'] for f in r['frames']]))
