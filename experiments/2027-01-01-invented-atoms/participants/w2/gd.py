from model import *
from scipy.integrate import solve_ivp
def grad(el,z,e=1e-5):
    g=np.zeros_like(z)
    for i in range(len(z)):
        d=np.zeros_like(z); d[i]=e; g[i]=(etot(el,(z+d).reshape(-1,2))-etot(el,(z-d).reshape(-1,2)))/2/e
    return g
def relax(el,x,t=200):
    """плавный спуск без инерции - как в лаборатории"""
    s=solve_ivp(lambda _,z:-grad(el,z),(0,t),np.array(x,float).ravel(),method='LSODA',rtol=1e-6,atol=1e-7)
    z=s.y[:,-1]; return etot(el,z.reshape(-1,2)),z.reshape(-1,2)
if __name__=='__main__':
    for q,lab in (([[V,0,0],[D,1.3,0],[S,.6,1.2],[D,-.7,1.1],[V,.6,-1.2]],[[.217,.018],[1.204,.236],[.583,1.243],[-.489,.741],[.286,-1.137]]),
      ([[V,0,0],[D,1.4,0],[V,2.6,.3],[D,.7,1.2],[S,2.0,1.4]],[[-.184,-.227],[1.468,.369],[2.463,.197],[.897,1.155],[2.056,1.406]])):
        el=[a[0] for a in q]; E,x=relax(el,[a[1:] for a in q]); print(round(E,3),x.round(3).tolist(),'| модель в точке лаборатории',round(etot(el,lab),3),'|grad|',np.abs(grad(el,np.array(lab).ravel())).max().round(3))
