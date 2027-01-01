from lab import do
from model import E
import json,math
do('note',text='Серия 4: тройки и цепь из пяти = точно сумма пар. Но где у атома 3-4 соседа, энергия выше суммы пар на 2.3-6.7. Похоже на насыщение: лишний сосед сверх двух стоит дорого. Поле опять 0')
do('task',text='Серия 5: звёзды: центр и 3 или 4 соседа. От чего зависит штраф: от типа центра, типа соседей, расстояния, угла, числа')
def star(c,ns,r,angs):
    return [[c,0,0]]+[[n,r*math.cos(math.radians(a)),r*math.sin(math.radians(a))] for n,a in zip(ns,angs)]
v,d,s='вел','дор','сун'; T=(0,120,240); Q=(0,90,180,270)
L=[star(v,[v]*3,1.1,T),star(v,[d]*3,1.1,T),star(v,[v]*3,1.3,T),star(v,[v]*3,1.5,T),star(v,[v]*3,1.1,(0,90,220)),
star(d,[v]*3,1.1,T),star(d,[v]*3,1.3,T),star(s,[v]*3,1.1,T),star(s,[v]*3,1.3,T),
star(v,[v]*4,1.1,Q),star(d,[v]*4,1.1,Q),star(s,[v]*4,1.1,Q)]
L=[{'atoms':a,'h':0} for a in L]
r=do('measure',list=L); json.dump([L,r],open('s5.json','w'))
for l,e in zip(L,r['E']): print(''.join(a[0][0] for a in l['atoms']),l['atoms'][1][1],e,round(e-E(l['atoms']),3))
print(r['left'])
