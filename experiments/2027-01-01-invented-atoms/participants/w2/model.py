from tri import *
sg=lambda z:1/(1+np.exp(np.clip(z,-60,60)))
def near(a,b,r): return sg(20*(r/(R[a]+R[b])-1.3))
def etot(el,x,mode='sum'):
    x=np.asarray(x,float); E=epair(el,x); n=np.linalg.norm
    for i in range(len(el)):
        if el[i]!=V: continue
        for j in range(len(el)):
            if el[j]!=D: continue
            s=[near(V,S,n(x[i]-x[k]))*near(D,S,n(x[j]-x[k])) for k in range(len(el)) if el[k]==S]
            if not s: continue
            g={'sum':sum(s),'max':max(s),'union':1-np.prod([1-q for q in s]),'sq':sum(s)**2,'min1':min(1,sum(s))}[mode]
            E-=1.375*np.exp(-4*(n(x[i]-x[j])-1.07))*g
    return E
if __name__=='__main__':
    seen=set()
    for el,x,e,h in dat:
        if len(set(el))==3 and len(el)>3 and (e,tuple(x[2])) not in seen:
            seen.add((e,tuple(x[2]))); print(''.join(q[0] for q in el),h,e,{m:round(float(etot(el,x,m)),3) for m in ('sum','max','union','sq')})
    print(max(abs(etot(el,x)-e) for el,x,e,h in dat if len(el)<4))
