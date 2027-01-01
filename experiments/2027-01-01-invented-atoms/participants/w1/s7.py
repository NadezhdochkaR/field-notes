from lab import do
from model import F
import json,random,math
do('note',text='Серия 6: движение вязкое, при T=0 просто спуск к минимуму; поле ни одиночку, ни пару никуда не сносит. Модель F=Морзе+насыщение воспроизводит все 44 неподвижных замера до 0.001')
do('task',text='Серия 7: искать поле шире: изогнутые пятёрки со всеми ещё не бывшими соседствами при h=1 и h=0.5, плюс дальняя пара r=4 и очень близкая. Заодно слепая проверка модели')
random.seed(5)
N={'в':'вел','д':'дор','с':'сун'}
L=[]
for k,(w,h) in enumerate([('ввдсс',1),('вдддс',1),('ввссв',1),('дссдв',1),('сдсвв',1),('вдвсд',1),('ддвдс',.5),('сссвд',.5)]):
    x=y=0;ang=0;at=[]
    sg=1
    for c in w:
        at.append([N[c],round(x,3),round(y,3)]); ang=sg*random.choice([35,50,60]) if k%2 else ang+random.choice([40,60]); sg=-sg
        x+=1.2*math.cos(math.radians(ang)); y+=1.2*math.sin(math.radians(ang))
    L.append({'atoms':at,'h':h})
L+=[{'atoms':[['дор',0,0],['сун',4,0]],'h':1},{'atoms':[['сун',0,0],['дор',.7,.3]],'h':1}]
r=do('measure',list=L); json.dump([L,r],open('s7.json','w'))
for l,e in zip(L,r['E']): print(''.join(a[0][0] for a in l['atoms']),l['h'],e,'остаток',round(e-F(l['atoms']),3),l['atoms'])
print(r['left'])
