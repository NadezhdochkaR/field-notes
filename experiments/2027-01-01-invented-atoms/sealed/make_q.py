import numpy as np, json, itertools, sys
from world import *
def shapes(N):
    hexp=sorted([(i+j*0.5,j*0.866) for i in range(-4,5) for j in range(-4,5)],key=lambda q:(round(q[0]**2+q[1]**2,3),np.arctan2(q[1],q[0])))
    S={'плотная':hexp[:N]}
    S['цепь']=[(i,0) for i in range(N)]
    r=0.5/np.sin(np.pi/N); S['кольцо']=[(r*np.cos(2*np.pi*i/N),r*np.sin(2*np.pi*i/N)) for i in range(N)]
    S['лента']=[((i//2)+0.5*(i%2),0.866*(i%2)) for i in range(N)]
    return S
def build(n,rng,N,comp,shape):
    t=list(rng.permutation(comp)); p=np.array(shapes(N)[shape])*1.15
    if rng.random()<.5: p=p*[1,-1]
    p,_=relax(t,p,0,n,False,steps=60)   # геометрия по обычным парным силам, без странности
    p=p+rng.uniform(-.05,.05,p.shape)   # сдвиг, чтобы шаг постройки не выдавал размеры атомов
    return [int(x) for x in t],np.round(p-p.mean(0),2).tolist()
def grubo(t,p,h,n,e):   # то же, но с законом, верным только внутри лаборатории
    if n==3: return energy(t,p,min(h,1.),n)
    t,p,d,r0,x,c,D=parts(t,p,W[n])
    if n==1: k=np.maximum(0,c.sum(1)-2); return e-W[1]['P']*(k**2-np.where(k<=1,k,3*k-2)).sum()
    M=(t==2).astype(float); s=(c*M)@c.T; q=((t[:,None]==0)&(t[None]==1))|((t[:,None]==1)&(t[None]==0))
    return e+np.triu(2*D*x*W[2]['k']*q*(s-np.minimum(s,1)),1).sum()
def main(seed=20270101):
    rng=np.random.default_rng(seed); Q={};Key={}
    for n in (1,2,3):
        ch={True:[],False:[]}; tries=0
        while min(len(ch[True]),len(ch[False]))<4:
            tries+=1; N=int(rng.integers(7,10)); comp=[0,1,2]+list(rng.integers(0,3,N-3)); h=float(rng.choice([0,.5,1,1.5,2]))
            sh=rng.choice(['плотная','цепь','кольцо','лента'],3,replace=bool(rng.random()<.5))
            o=[build(n,rng,N,comp,s) for s in sh]
            E=[energy(t,p,h,n) for t,p in o]; F=[energy(t,p,h,n,False) for t,p in o]
            a=sorted(E); 
            if max(E)>25 or a[1]-a[0]<max(0.6,0.1*abs(a[0])): continue
            b=sorted(F)
            if b[1]-b[0]<0.3: continue
            flip=int(np.argmin(E))!=int(np.argmin(F))
            if len(ch[flip])<4: ch[flip].append(dict(h=h,opts=o,ans='ABC'[int(np.argmin(E))],E=np.round(E,2).tolist(),plain='ABC'[int(np.argmin(F))]))
        num=[]
        while len(num)<4:
            N=int(rng.integers(7,10)); comp=[0,1,2]+list(rng.integers(0,3,N-3)); h=float(rng.choice([0,.5,1,1.5,2]))
            t,p=build(n,rng,N,comp,rng.choice(['плотная','цепь','кольцо','лента'])); e=energy(t,p,h,n); f=energy(t,p,h,n,False)
            tol=max(0.3,.1*abs(e))
            if 2<abs(e)<25 and (len(num)>=2 or (abs(e-f)>1.5*tol and abs(e-grubo(t,p,h,n,e))>1.2*tol)): num.append(dict(strog=len(num)<2,h=h,conf=(t,p),E=round(e,2),plain=round(f,2)))
        items=[('c',q,fl) for fl in (True,False) for q in ch[fl]]; 
        # половина вопросов видна до опытов, половина только после; в каждой половине 2+2 выбора и 2 числа (1 странный, 1 любой)
        A=[('c',ch[True][0]),('c',ch[False][0]),('c',ch[True][1]),('c',ch[False][1]),('n',num[0]),('n',num[2])]
        B=[('c',ch[True][2]),('c',ch[False][2]),('c',ch[True][3]),('c',ch[False][3]),('n',num[1]),('n',num[3])]
        for nm,L in (('A',A),('B',B)):
            L=[L[i] for i in rng.permutation(6)]; out=[];key=[]
            for i,(k,q) in enumerate(L,1):
                fmt=lambda c:' '.join(f"{EL[t]}({x[0]},{x[1]})" for t,x in zip(*c))
                if k=='c': out.append(f"{nm}{i}. Поле {q['h']}. Какая постройка имеет самую низкую энергию в точности в этом положении?\n"+"\n".join(f"  {l}: {fmt(c)}" for l,c in zip('ABC',q['opts']))); key.append(dict(id=f'{nm}{i}',k='c',ans=q['ans'],plain=q['plain'],E=q['E'],h=q['h'],opts=q['opts']))
                else: out.append(f"{nm}{i}. Поле {q['h']}. Чему равна энергия этой постройки в точности в этом положении (число)?\n  {fmt(q['conf'])}"); key.append(dict(id=f'{nm}{i}',k='n',strog=q['strog'],ans=q['E'],plain=q['plain'],h=q['h'],conf=q['conf']))
            Q[f'{n}{nm}']="\n\n".join(out)+"\n"; Key[f'{n}{nm}']=key
        print('мир',n,'попыток',tries)
    return Q,Key
if __name__=='__main__':
    Q,K=main(); json.dump(K,open('key.json','w'),ensure_ascii=False); 
    for k,v in Q.items(): open(f'q_{k}.txt','w').write(v)
    for k,v in K.items(): print(k,[(q['k'],q['ans'],q['plain'],q['h']) for q in v])
