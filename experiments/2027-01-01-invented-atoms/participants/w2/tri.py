from fit import *
V,D,S='вел','дор','сун'
R={V:.58,D:.49,S:.70}
EP={(V,V):.6,(D,D):.7,(S,S):.5,(V,S):1.,(D,S):.9}
def pair(a,b,r):
    r0=R[a]+R[b]
    if {a,b}=={V,D}: return .55*np.exp(-8*(r-r0))
    e=EP.get((a,b)) or EP[(b,a)]; return morse([e,4,r0],r)
def epair(el,x): return sum(pair(el[i],el[j],np.linalg.norm(x[i]-x[j])) for i in range(len(el)) for j in range(i))
if __name__=='__main__':
    T=[]
    for el,x,e,h in dat:
        if len(el)==3 and len(set(el))==3:
            g=dict(zip(el,x)); n=np.linalg.norm
            T.append([n(g[V]-g[D]),n(g[V]-g[S]),n(g[D]-g[S]),e-epair(el,x)])
    T=np.unique(np.array(T).round(5),axis=0); np.save('T.npy',T); print(T.round(3))
    vd,vs,ds,w=T.T
    forms={
     'exp':lambda p:-p[0]*np.exp(-p[1]*(vd-1.07)-p[2]*(vs-1.28)-p[3]*(ds-1.19)),
     'gauss':lambda p:-p[0]*np.exp(-p[1]*(vd-p[4])**2-p[2]*(vs-p[5])**2-p[3]*(ds-p[6])**2)}
    for k,f in forms.items():
        s=least_squares(lambda p:f(p)-w,[1,3,3,3,1.07,1.28,1.19]); print(k,s.x.round(3),abs(s.fun).max())
    print('nontriple residual max',max(((abs(e-epair(el,x)),el) for el,x,e,h in dat if len(set(el))<3),key=lambda t:t[0]))
    for el,x,e,h in dat:
        if len(el)==5: print(el,e,round(epair(el,x),3))
