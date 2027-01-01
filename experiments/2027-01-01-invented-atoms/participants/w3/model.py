import math
P={('вел','вел'):(.9,1.26),('вел','дор'):(1.,1.18),('вел','сун'):(.8,1.11),('дор','дор'):(.7,1.10),('дор','сун'):(1.1,1.03),('сун','сун'):(.6,.96)}
for k in list(P): P[k[::-1]]=P[k]
def pair(a,b,r,A=4.):
    e,r0=P[a,b]; return e*((1-math.exp(-A*(r-r0)))**2-1)
def E2(at): return sum(pair(at[i][0],at[j][0],math.dist(at[i][1:],at[j][1:])) for i in range(len(at)) for j in range(i))
W,H0,C,K=1.6,.6,1.3,20.
def sw(a,b,r): return 1/(1+math.exp(min(700,K*(r/P[a,b][1]-C))))
def E3(at,h):
    s=0;I={n:[a for a in at if a[0]==n] for n in('вел','дор','сун')}
    for v in I['вел']:
        for d in I['дор']:
            for c in I['сун']:
                ar=(d[1]-v[1])*(c[2]-v[2])-(d[2]-v[2])*(c[1]-v[1])
                chi=math.tanh(8*ar)
                s-=chi*W*(1-h/H0)*sw('вел','дор',math.dist(v[1:],d[1:]))*sw('вел','сун',math.dist(v[1:],c[1:]))*sw('дор','сун',math.dist(d[1:],c[1:]))
    return s
def E(at,h): return E2(at)+E3(at,h)
