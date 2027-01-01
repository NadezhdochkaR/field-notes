from s2 import *
from model import etot
import numpy as np
from scipy.optimize import minimize
P('note',text='Двенадцать значений поля от 0 до 1, сдвиг на (15,-20), поворот, зеркало: энергия та же -8.623. При T=1 в поле 0, 0.5, 1 энергия кадров равна модели в пределах округления координат. В доступной области поле энергию не меняет')
P('task',text='Серия 8: совпадает ли место покоя (relax) с минимумом моей модели')
for q in ([[V,0,0],[D,1.3,0],[S,.6,1.2],[D,-.7,1.1],[V,.6,-1.2]],[[V,0,0],[D,1.4,0],[V,2.6,.3],[D,.7,1.2],[S,2.0,1.4]]):
    P('place',atoms=q); P('field',h=1.0); r=P('relax')
    el=[a[0] for a in q]; s=minimize(lambda z:etot(el,z.reshape(-1,2)),np.array([a[1:] for a in q],float).ravel(),method='BFGS')
    print('МОДЕЛЬ',round(s.fun,3),s.x.reshape(-1,2).round(3).tolist())
