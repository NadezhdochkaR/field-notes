from lab import do
from model import F
import json,math
N={'в':'вел','д':'дор','с':'сун'}
do('note',text='Серия 7: слепая проверка 10 построек, остаток 0.000 везде; поле 0.5 и 1 ничего не дало и тут')
do('task',text='Серия 8: последние места, где поле могло спрятаться: замкнутые кольца из 4 и 5, пятно с полным насыщением, память (поле включено, потом движение при T=1, потом чтение), спуск без шума из кривой пятёрки при h=0 и 1')
def ring(w,r,sg=1):
    return [[N[c],round(r*math.cos(2*math.pi*i/len(w)),3),round(sg*r*math.sin(2*math.pi*i/len(w)),3)] for i,c in enumerate(w)]
L=[{'atoms':ring('вдсд',.88),'h':1},{'atoms':ring('вдвс',.82),'h':.5},{'atoms':ring('вдсвд',1.02),'h':1},{'atoms':ring('вдсвд',1.02,-1),'h':1},{'atoms':ring('ссддс',1.08),'h':1},{'atoms':ring('ссддс',1.08),'h':.5},
{'atoms':[['дор',0,0],['сун',1.28,0],['сун',-.64,1.1],['вел',-.6,-1.03],['вел',.6,-1.0]],'h':1}]
r=do('measure',list=L); json.dump([L,r],open('s8.json','w'))
for l,e in zip(L,r['E']): print(''.join(a[0][0] for a in l['atoms']),l['h'],e,round(e-F(l['atoms']),3))
S=[['вел',0,0],['дор',1.3,.2],['сун',1.5,1.5],['сун',.2,1.4],['вел',-1,1]]
ty=[a[0] for a in S]
def chk(r):
    fr=r['frames']; return [round(f['E']-F([[t,*p] for t,p in zip(ty,f['xy'])]),2) for f in fr],fr[-1]
for h in (0,1):
    do('place',atoms=S);do('field',h=h);r=do('run',T=0);print('T0',h,r['frames'][0],chk(r))
r=do('run',T=1);print('T1',chk(r));r=do('read');print(r);r=do('relax');print(r)
do('place',atoms=S);do('field',h=0);r=do('relax');print(r)
