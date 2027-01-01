from s2 import *
import math
P('note',text='Поле h=1 не меняет энергию ни одной пары ни в каком направлении (вдоль x, вдоль y). run даёт 10 пар (координаты, энергия) за замер: дешёвый способ снять кривую. Движение без инерции, вел-дор просто расходятся')
P('task',text='Серия 3: складывается ли энергия тройки из пар (стороны 1.25, 1.25, 1.25 или 1.8) и действует ли поле на тройки; зависит ли от обхода по/против часовой')
pe={}
d=json.loads(open('data.jsonl').readline())
for q,e in zip(d['L'][4:],d['r']['E'][4:]):
    a,b=q['atoms']; pe[frozenset((a[0],b[0])),b[1]]=e
tri=[]
def T(a,b,c,ang,mir=1):
    t=math.radians(ang); return [[a,0,0],[b,1.25,0],[c,1.25*math.cos(t),mir*1.25*math.sin(t)]]
th=2*math.degrees(math.asin(1.8/2/1.25))
cfg=[(x,60,1) for x in ((V,V,V),(D,D,D),(S,S,S),(V,D,S))]+[((V,D,S),60,-1)]+[(x,th,1) for x in ((V,V,V),(D,D,D),(S,S,S),(V,D,S))]
L=[{'atoms':T(*x,a,m),'h':h} for x,a,m in cfg for h in (0,1)]
r=M(L)['E']
for i,(x,a,m) in enumerate(cfg):
    s=pe[frozenset(x[:2]),1.25]+pe[frozenset((x[0],x[2])),1.25]+pe[frozenset(x[1:]),1.25 if a==60 else 1.8]
    print(x,round(a),m,'pairs %.3f h0 %.3f h1 %.3f'%(s,r[2*i],r[2*i+1]))
