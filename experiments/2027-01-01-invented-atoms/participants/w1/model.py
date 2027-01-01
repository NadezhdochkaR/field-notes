import numpy as np
P={'вв':(1,1.04),'вд':(1.5,1.19),'вс':(.7,1.13),'дд':(.8,1.34),'дс':(1.2,1.28),'сс':(1.1,1.22)}
def E(at):
    t=0
    for i in range(len(at)):
        for j in range(i):
            k=''.join(sorted(at[i][0][0]+at[j][0][0])); D,r0=P[k]
            x=np.exp(-4*(np.hypot(at[i][1]-at[j][1],at[i][2]-at[j][2])-r0)); t+=D*(x*x-2*x)
    return t
A,K,C=1.15,20.,1.3
def coord(at,K=K,C=C):
    n=[0]*len(at)
    for i in range(len(at)):
        for j in range(i):
            r0=P[''.join(sorted(at[i][0][0]+at[j][0][0]))][1]
            f=1/(1+np.exp(K*(np.hypot(at[i][1]-at[j][1],at[i][2]-at[j][2])/r0-C)));n[i]+=f;n[j]+=f
    return n
def F(at,A=A,K=K,C=C,n0=2): return E(at)+A*sum(max(0,x-n0)**2 for x in coord(at,K,C))
