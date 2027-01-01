from lab import do
from s1 import M
from model import *
print(do('note',text='Добавка строго линейна по h: E3 = -chi*1.581*(1-h/0.6) при стороне 1.1; chi=+1 для обхода вел-дор-сун против часовой. Меняет знак при h=0.6'))
print(do('task',text='Серия 5: форма добавки тройки при h=0: размер треугольника, какая сторона важна, прямая линия, почти прямая, знак'))
def eq(s): return [['вел',0,0],['дор',s,0],['сун',s/2,s*3**.5/2]]
def sss(vd,vs,ds):
    x=(vd**2+vs**2-ds**2)/2/vd; return [['вел',0,0],['дор',vd,0],['сун',x,max(0,vs**2-x**2)**.5]]
L=[eq(s) for s in (.9,1.0,1.2,1.3,1.5,1.8,2.2)]
L+=[sss(1.5,1.1,1.1),sss(1.1,1.5,1.1),sss(1.1,1.1,1.5),sss(2.1,1.1,1.1),sss(1.1,2.1,1.1),sss(1.1,1.1,2.1),[['вел',0,0],['дор',1.1,0],['сун',2.2,0]],sss(.7,1.1,1.1),sss(1.5,1.5,1.1)]
L=[{'atoms':a,'h':0} for a in L]
if __name__=='__main__':
    r=M(L);print(r['left'])
    for q,e in zip(L,r['E']):
        a=q['atoms'];d=[math.dist(a[i][1:],a[j][1:]) for i,j in((0,1),(0,2),(1,2))]
        ar=(a[1][1]*a[2][2]-a[1][2]*a[2][1])/2
        x=e-E2(a); print([round(t,2) for t in d],round(ar,4),round(x,4),round(x/ar,4) if ar else '', round(x/ar*d[0]*d[1]*d[2],4) if ar else '')
