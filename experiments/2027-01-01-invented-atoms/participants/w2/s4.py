from s2 import *
import math
P('note',text='Тройки из одинаковых атомов складываются из пар точно. Тройка вел-дор-сун в тесном треугольнике на 0.663 ниже суммы пар, при стороне дор-сун 1.8 добавка почти нулевая: есть трёхчастичная связь. Поле h=1 не меняет энергию и троек')
P('task',text='Серия 4: есть ли трёхчастичная добавка у троек из двух сортов; что делает поле: пятёрки при h=0 и 1 и движение при T=0 в поле')
pe={}
d=json.loads(open('data.jsonl').readline())
for q,e in zip(d['L'][4:],d['r']['E'][4:]):
    a,b=q['atoms']; pe[frozenset((a[0],b[0])),b[1]]=e
h3=1.25*math.sqrt(3)/2
cfg=[(V,V,D),(V,V,S),(D,D,V),(D,D,S),(S,S,V),(S,S,D)]
r=M([{'atoms':[[x[0],0,0],[x[1],1.25,0],[x[2],.625,h3]],'h':1} for x in cfg])['E']
for x,e in zip(cfg,r): print(x,'pairs %.3f h1 %.3f'%(sum(pe[frozenset(p),1.25] for p in (x[:2],x[1:],x[::2])),e))
Q=[[V,0,0],[S,1.25,0],[D,.625,h3],[S,-.625,h3],[D,-1.25,0]]
R=[[V,0,0],[V,1.25,0],[V,.625,h3],[D,-.625,h3],[D,-1.25,0]]
print(M([{'atoms':q,'h':h} for q in (Q,R) for h in (0,.5,1)]))
P('place',atoms=[[V,0,0],[D,4,0],[S,0,4],[V,3,3],[S,4,3]]); P('field',h=1.0); P('run',T=0.0)
P('place',atoms=Q); P('run',T=0.0); P('place',atoms=Q); P('field',h=0.0); P('run',T=0.0)
