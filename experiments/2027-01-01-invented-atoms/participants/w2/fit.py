import json,numpy as np,itertools
from scipy.optimize import least_squares
def load():
    out=[];st=None;h=0
    for l in open('data.jsonl'):
        o=json.loads(l)
        if 'L' in o:
            for q,e in zip(o['L'],o['r']['E']): out.append(([a[0] for a in q['atoms']],np.array([a[1:] for a in q['atoms']],float),e,q['h']))
        elif o['op']=='place': el=[a[0] for a in o['k']['atoms']]
        elif o['op']=='run':
            for f in o['r']['frames']: out.append((el,np.array(f['xy']),f['E'],o['r']['h']))
        elif o['op']=='relax' and 'xy' in o['r']: out.append((el,np.array(o['r']['xy']),o['r']['E'],o['r']['h']))
    return out
dat=load()
def pairdata(a,b):
    return np.array([(np.linalg.norm(x[0]-x[1]),e) for el,x,e,h in dat if len(el)==2 and sorted(el)==sorted((a,b))])
morse=lambda p,r:p[0]*(np.exp(-2*p[1]*(r-p[2]))-2*np.exp(-p[1]*(r-p[2])))
lj=lambda p,r:4*p[0]*((p[2]/r)**(2*p[1])-(p[2]/r)**p[1])
if __name__=='__main__':
    for a,b in (('вел','вел'),('дор','дор'),('сун','сун'),('вел','сун'),('дор','сун')):
        d=pairdata(a,b)
        for n,f,p0 in (('morse',morse,[1,4,1.2]),('lj',lj,[1,6,1.1])):
            s=least_squares(lambda p:f(p,d[:,0])-d[:,1],p0); print(a,b,len(d),d[:,0].min(),d[:,0].max(),n,s.x.round(4),'max',abs(s.fun).max().round(4))
    d=pairdata('вел','дор'); s=least_squares(lambda p:p[0]*np.exp(-p[1]*(d[:,0]-1))-d[:,1],[1,8]); print('VD exp',s.x,abs(s.fun).max())
