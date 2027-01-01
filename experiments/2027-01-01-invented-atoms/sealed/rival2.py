import json,numpy as np,time,itertools
from world import *; import rival
def rnd(n,seed,M=120):
    rng=np.random.default_rng(seed);D=[]
    while len(D)<M:
        N=rng.integers(2,6);t=list(rng.integers(0,3,N));p=rng.uniform(-1.3,1.3,(N,2));h=rng.random()
        for _ in range(int(rng.integers(5,60))): p=p-np.clip(.01*grad(t,p,h,n),-.05,.05)
        e=energy(t,p,h,n)
        if e<15: D.append((t,p.round(3).tolist(),h,round(e,3)))
    return D
TR={c:i for i,c in enumerate(itertools.combinations_with_replacement(range(3),3))}
def feat(t,p,h):   # общая многочастичная добавка: плотность соседей (EAM) и тройки, без знания правила
    p=np.array(p,float);t=np.array(t);N=len(t);d=np.sqrt(((p[:,None]-p[None])**2).sum(-1))+np.eye(N)*99
    v=[]
    for k,rc in ((8,1.35),(8,1.6)):
        g=1/(1+np.exp(np.clip(k*(d-rc)*2,-60,60)));z=g.sum(1)
        for e in range(3): v+=[(z[t==e]**m).sum() for m in (1,2,3)]
        T=np.zeros(10);O=np.zeros(30)
        for i,j,l in itertools.combinations(range(N),3): T[TR[tuple(sorted((t[i],t[j],t[l])))]]+=g[i,j]*g[j,l]*g[i,l]
        v+=list(T)+list(T*h)
    return np.array(v)
def fit2(D):
    X=[rival.pairs(t,p) for t,p,h,e in D];H=[d[2] for d in D];y=np.array([d[3] for d in D])
    F=np.array([feat(t,p,h) for t,p,h,e in D]);s=np.abs(F).max(0)+1e-6;F=F/s;w=np.zeros(F.shape[1])
    for _ in range(4):
        g=rival.fitm(X,list(y-F@w),H);r=y-np.array([g(P,h) for P,h in zip(X,H)]);w=np.linalg.solve(F.T@F+.02*np.eye(F.shape[1]),F.T@r)
    return lambda t,p,h:g(rival.pairs(t,p),h)+float(feat(t,p,h)/s@w)
