from model import *; import json
from scipy.optimize import least_squares
X=[];Y=[]
for f in ('s3.json','s4.json','s5.json'):
    L,r=json.load(open(f)); X+=[l['atoms'] for l in L];Y+=r['E']
s=least_squares(lambda p:[F(a,*p)-y for a,y in zip(X,Y)],[1.15,20,1.3,2]);print(s.x);print(np.round(s.fun,3))
print('n0=2',np.round([F(a)-y for a,y in zip(X,Y)],3))
