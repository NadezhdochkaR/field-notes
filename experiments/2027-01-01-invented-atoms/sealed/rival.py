# Соперник: простая подгонка. Энергия = сумма по парам; кривая каждой пары подбирается по ТЕМ ЖЕ замерам. Три вида кривой, берётся лучший по перекрёстной проверке.
import json,numpy as np,sys
from scipy.optimize import least_squares
from world import EL
PT={(0,0):0,(0,1):1,(0,2):2,(1,1):3,(1,2):4,(2,2):5}
def data(logp):
    D=[];cur=None
    for l in open(logp):
        r=json.loads(l); c,o=r['cmd'],r['res']
        if 'error' in o: continue
        if c['op']=='measure': D+=[([EL.index(a[0]) for a in x['atoms']],[a[1:] for a in x['atoms']],h,e) for x,h,e in zip(c['list'],o['h'],o['E'])]
        elif c['op'] in('read','relax'): D.append(([EL.index(a[0]) for a in o['atoms']],[a[1:] for a in o['atoms']],o['h'],o['E'])); cur=D[-1][0]
        elif c['op']=='place': cur=[EL.index(a[0]) for a in o['atoms']]
        elif c['op']=='run': D+=[(cur,f['xy'],o['h'],f['E']) for f in o['frames']]
    return [d for d in D if len(d[0])>1 and d[3]<30]
def pairs(t,p):
    p=np.array(p,float); return [(PT[tuple(sorted((t[i],t[j])))],np.hypot(*(p[i]-p[j]))) for i in range(len(t)) for j in range(i)]
def morse(th,P,h):
    D,r,a,b=th.reshape(6,4).T; return sum((D[k]+b[k]*h)*(np.exp(-2*a[k]*(d-r[k]))-2*np.exp(-a[k]*(d-r[k]))) for k,d in P)
def fitm(X,y,H):
    best=None
    for s in range(3):
        rng=np.random.default_rng(s); th=np.tile([1,1.1,4,0.],(6,1))*(1+.2*rng.normal(size=(6,4)))
        f=least_squares(lambda q:np.r_[[morse(q,P,h)-e for P,h,e in zip(X,H,y)],0.02*(q-np.tile([1,1.1,4,0.],6))],th.ravel(),loss='soft_l1',max_nfev=200)
        if best is None or f.cost<best.cost: best=f
    return lambda P,h:morse(best.x,P,h)
def fitb(X,y,H,deg):
    c=np.arange(.8,2.6,.15)
    def ph(P,h):
        v=np.zeros((6,len(c)))
        for k,d in P: v[k]+=np.exp(-((max(d,.75)-c)/.15)**2)
        return np.concatenate([v.ravel()*h**g for g in range(deg+1)])
    A=np.array([ph(P,h) for P,h in zip(X,H)]); w=np.linalg.solve(A.T@A+.01*np.eye(A.shape[1]),A.T@np.array(y)); return lambda P,h:float(ph(P,h)@w)
def train(D):
    X=[pairs(t,p) for t,p,h,e in D];H=[d[2] for d in D];y=[d[3] for d in D]
    ms={'Морзе':lambda X,y,H:fitm(X,y,H),'свободная кривая':lambda X,y,H:fitb(X,y,H,0),'свободная с полем':lambda X,y,H:fitb(X,y,H,1)}; u=np.unique([id(d[0]) for d in D],return_inverse=True)[1]; fold=np.random.default_rng(0).permutation(u.max()+1)[u]%4; sc={}   # кадры одной постройки не делим между частями
    for k,m in ms.items():
        er=[]
        for f in range(4):
            te=np.where(fold==f)[0]; tr=np.where(fold!=f)[0]; g=m([X[i] for i in tr],[y[i] for i in tr],[H[i] for i in tr]); er+=[abs(g(X[i],H[i])-y[i]) for i in te]
        sc[k]=float(np.median(er))
    b=min(sc,key=sc.get); g=ms[b](X,y,H); return (lambda t,p,h:g(pairs(t,p),h)),b,sc
def ok(q,a):
    if q['k']=='c': return str(a).strip().upper().translate(str.maketrans('АВС','ABC'))==q['ans']
    try: a=float(str(a).replace(',','.').replace('−','-'))
    except ValueError: return False
    return abs(a-q['ans'])<=max(.3,.1*abs(q['ans']))
def answer(f,q):
    if q['k']=='c': return 'ABC'[int(np.argmin([f(t,p,q['h']) for t,p in q['opts']]))]
    return round(f(*q['conf'],q['h']),2)
