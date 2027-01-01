from s1 import *
def P(op,**k):
    r=do(op,**k); log.write(json.dumps({'op':op,'k':k,'r':r},ensure_ascii=False)+'\n'); log.flush(); print(op,k,json.dumps(r,ensure_ascii=False)); return r
if __name__=='__main__':
    P('note',text='Поле на одиночный атом энергии не даёт. При h=0: вел-сун и дор-сун притягиваются (около -1 и -0.9 при 1.25), вел-вел и дор-дор слабее, вел-дор отталкиваются на всех трёх расстояниях')
    P('task',text='Серия 2: даёт ли run энергии по кадрам (дешёвая кривая пары) и зависит ли энергия пары от направления в поле h=1')
    P('place',atoms=[[V,0,0],[S,1.25,0]]); P('field',h=0.0); P('run',T=0.5)
    P('place',atoms=[[V,0,0],[D,1.05,0]]); P('run',T=0.0)
    L=[]
    for a,b,d in ((V,V,1.25),(D,D,1.0),(S,S,1.5),(V,D,1.1),(V,S,1.25),(D,S,1.25)):
        for x,y in ((d,0),(0,d)): L.append({'atoms':[[a,0,0],[b,x,y]],'h':1.0})
    print(M(L))
