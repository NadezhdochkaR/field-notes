# Мир из выдуманных атомов. Плоскость, три элемента, энергия в условных единицах.
import numpy as np
EL=['вел','дор','сун']
W={ # r0 = сумма размеров; D - глубина парной связи; a - крутизна; tw - странность мира
 1:dict(R=[0.52,0.67,0.61],D=[[1.0,1.5,0.7],[1.5,0.8,1.2],[0.7,1.2,1.1]],a=4.0,tw='crowd',P=1.15),
 2:dict(R=[0.58,0.49,0.70],D=[[0.6,0.55,1.0],[0.55,0.7,0.9],[1.0,0.9,0.5]],a=4.0,tw='medi',k=1.25,pair=(0,1),med=2),
 3:dict(R=[0.63,0.55,0.48],D=[[0.9,1.0,0.8],[1.0,0.7,1.1],[0.8,1.1,0.6]],a=4.0,tw='hand',K=1.6,h0=0.6),
}
def parts(t,p,w):
    t=np.asarray(t); p=np.asarray(p,float); R=np.array(w['R']); D=np.array(w['D'])
    d=np.sqrt(((p[:,None]-p[None])**2).sum(-1))+np.eye(len(t))*99
    r0=R[t][:,None]+R[t][None]; x=np.exp(-w['a']*(d-r0))
    c=1/(1+np.exp(np.clip((d/r0-1.3)/0.05,-60,60)))
    return t,p,d,r0,x,c,D[np.ix_(t,t)]
def energy(t,p,h,n,twist=True):
    w=W[n]; t,p,d,r0,x,c,D=parts(t,p,w); N=len(t); m=np.ones((N,N)); extra=0.
    if twist and w['tw']=='crowd':            # больше двух соседей - тесно
        extra=w['P']*(np.maximum(0,c.sum(1)-2)**2).sum()
    if twist and w['tw']=='medi':             # пара 0-1 крепнет только при посреднике, касающемся обоих
        a,b=w['pair']; M=(t==w['med']).astype(float); s=(c*M)@c.T
        q=((t[:,None]==a)&(t[None]==b))|((t[:,None]==b)&(t[None]==a))
        m=np.where(q,w['k']*s,1.)
    if twist and w['tw']=='hand':             # тройка 0-1-2: энергия зависит от направления обхода и поля
        I,J,Kk=[np.where(t==q)[0] for q in range(3)]
        for i in I:
            for j in J:
                for k in Kk:
                    u=p[j]-p[i]; v=p[k]-p[i]; A=u[0]*v[1]-u[1]*v[0]
                    extra+=-w['K']*(1-h/w['h0'])*np.tanh(8*A)*c[i,j]*c[j,k]*c[i,k]
    e=np.triu(D*(x*x-2*x*m),1).sum()+extra
    return float(e)
def grad(t,p,h,n,tw=True,eps=1e-5):
    p=np.array(p,float); g=np.zeros_like(p)
    for i in range(p.shape[0]):
        for k in range(2):
            p[i,k]+=eps; a=energy(t,p,h,n,tw); p[i,k]-=2*eps; b=energy(t,p,h,n,tw); p[i,k]+=eps; g[i,k]=(a-b)/(2*eps)
    return g
def relax(t,p,h,n,tw=True,steps=400):
    p=np.array(p,float); s=0.02; e=energy(t,p,h,n,tw)
    for _ in range(steps):
        g=grad(t,p,h,n,tw); q=np.abs(g).max()
        if q<1e-3: break
        st=-g*s; st*=min(1,0.1/max(np.abs(st).max(),1e-9)); e2=energy(t,p+st,h,n,tw)
        if e2<e: p+=st; e=e2; s*=1.2
        else: s*=0.5
        if s<1e-9: break
    return p,e
