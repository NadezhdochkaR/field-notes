import re,sys
from model import etot,epair
import numpy as np
def parse(l): 
    a=re.findall(r'(вел|дор|сун)\(([-\d.]+),([-\d.]+)\)',l); return [q[0] for q in a],np.array([[float(q[1]),float(q[2])] for q in a])
for l in open(sys.argv[1]):
    if re.match(r'\w\d+\.',l): print(l.strip())
    el,x=parse(l)
    if el: print('  ',l.strip()[:2],round(etot(el,x),3),'только пары',round(epair(el,x),3))
