import json,rival,rival2
from world import *
K=json.load(open('key.json')); N=json.load(open('../answers/no_lab.json')); tot={}
for n in (1,2,3):
    A,B=K[f'{n}A'],K[f'{n}B']; J=lambda f:json.load(open(f))
    be,aA,aB=J(f'../answers/before_{n}.json'),J(f'../answers/afterA_{n}.json'),J(f'../answers/afterB_{n}.json'); af={**aA,**aB}
    c=lambda ans,Q:sum(rival.ok(q,ans.get(q['id'])) for q in Q)
    D=rival.data(f'../lab-logs/w{n}.jsonl'); f1=rival.train(D); f2=rival2.fit2(D)
    s1=sum(rival.ok(q,rival.answer(f1[0],q)) for q in A+B); s2=sum(rival.ok(q,rival.answer(f2,q)) for q in A+B)
    r1=[];r2=[]
    for s in (101,102,103):
        d=rival2.rnd(n,s); g=rival.train(d)[0]; h=rival2.fit2(d)
        r1.append(sum(rival.ok(q,rival.answer(g,q)) for q in A+B)); r2.append(sum(rival.ok(q,rival.answer(h,q)) for q in A+B))
    row=dict(до=c(be,A),послеA=c(aA,A),послеB=c(aB,B),строгие=c(af,[q for q in A+B if q.get('strog')]),без_опытов=c(N[str(n)],A+B),парная=max(s1,*r1),многочаст=max(s2,*r2),парная_те_же=s1,многочаст_те_же=s2)
    print(n,row); print('   числа',[(q['id'],q['ans'],af[q['id']]) for q in A+B if q['k']=='n'])
    for k,v in row.items(): tot[k]=tot.get(k,0)+v
print('сумма',tot)
