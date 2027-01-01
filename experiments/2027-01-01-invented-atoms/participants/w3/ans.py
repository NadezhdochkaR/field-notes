import re,sys,json
from model import *
res={}
for q in re.split(r'\n\s*\n',open(sys.argv[1]).read()):
    k=re.match(r'\s*(\w+)\.',q)
    if not k: continue
    h=float(re.search(r'Поле (\d+(?:\.\d+)?)',q)[1]);o={}
    for l in q.splitlines():
        a=[[n,float(x),float(y)] for n,x,y in re.findall(r'(вел|дор|сун)\(([-\d.]+),\s*([-\d.]+)\)',l)]
        if a: m=re.match(r'\s*([A-Z]):',l); o[m[1] if m else '#']=round(E(a,h),3); print(k[1],h,m and m[1],'E',round(E(a,h),3),'E2',round(E2(a),3),'E3',round(E3(a,h),3))
    res[k[1]]=o['#'] if '#' in o else min(o,key=o.get)
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False);print(res)
