import json,sys,numpy as np; from world import *; import rival,rival2
K=json.load(open('key.json')); SEEDS=(101,102,103)
for n in (1,2,3):
    qs=K[f'{n}A']+K[f'{n}B']; r=[[],[]]
    for s in SEEDS:
        D=rival2.rnd(n,s)
        for i,f in enumerate((rival.train(D)[0],rival2.fit2(D))): r[i].append(sum(rival.ok(q,rival.answer(f,q)) for q in qs))
    print(n,'парная',r[0],'многочастичная',r[1],'учебник с точными параметрами',sum(rival.ok(q,q['plain']) for q in qs),'строгих чисел',sum(q.get('strog',False) for q in qs),[q['ans'] for q in qs])
