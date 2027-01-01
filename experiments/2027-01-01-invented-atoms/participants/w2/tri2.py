from tri import *
T=np.load('T.npy'); vd,vs,ds,w=T.T
sg=lambda z:1/(1+np.exp(z))
cs=lambda r,a,b:np.where(r<a,1,np.where(r>b,0,.5+.5*np.cos(np.pi*np.clip((r-a)/(b-a),0,1))))
forms={
 'sig abs':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*sg(p[2]*(vs-p[3]))*sg(p[2]*(ds-p[3])),[1.4,4,10,1.6]),
 'sig rel':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*sg(p[2]*(vs-1.28-p[3]))*sg(p[2]*(ds-1.19-p[3])),[1.4,4,10,.35]),
 'sig ratio':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*sg(p[2]*(vs/1.28-p[3]))*sg(p[2]*(ds/1.19-p[3])),[1.4,4,10,1.3]),
 'cos abs':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*cs(vs,p[2],p[3])*cs(ds,p[2],p[3]),[1.4,4,1.2,1.9]),
 'cos rel':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*cs(vs-1.28,p[2],p[3])*cs(ds-1.19,p[2],p[3]),[1.4,4,0,.7]),
 'sig sep':(lambda p:-p[0]*np.exp(-p[1]*(vd-1.07))*sg(p[2]*(vs-p[3]))*sg(p[4]*(ds-p[5])),[1.4,4,10,1.6,10,1.6]),
 'sig rel +e8':(lambda p:(p[4]*np.exp(-8*(vd-1.07))-p[0]*np.exp(-p[1]*(vd-1.07)))*sg(p[2]*(vs-1.28-p[3]))*sg(p[2]*(ds-1.19-p[3])),[1.4,4,10,.35,0]),
}
for k,(f,p0) in forms.items():
    s=least_squares(lambda p:f(p)-w,p0,x_scale=[max(abs(q),.1) for q in p0]); print(k,s.x.round(3),'max',abs(s.fun).max().round(4),'rms',np.sqrt((s.fun**2).mean()).round(5))
