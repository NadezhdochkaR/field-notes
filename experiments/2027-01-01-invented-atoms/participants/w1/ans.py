import re,json,sys
from model import *
out={};cur=None;single=False
def ats(t): return [[a,float(x),float(y)] for a,x,y in re.findall(r'(вел|дор|сун)\((-?[\d.]+),(-?[\d.]+)\)',t)]
B={}
for l in open(sys.argv[1]):
    m=re.match(r'([A-Z]\d+)\.',l)
    if m: cur=m[1];B[cur]={};
    o=re.match(r'\s+([ABC]): ',l); a=ats(l)
    if a: B[cur][o[1] if o else 'x']=(round(F(a),3),round(E(a),3))
for k,b in B.items(): print(k,b); out[k]=b['x'][0] if 'x' in b else min(b,key=lambda z:b[z][0])
json.dump(out,open(sys.argv[2],'w'));print(out)
