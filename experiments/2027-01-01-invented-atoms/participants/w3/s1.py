from lab import do
import json
def M(L):
    r=do('measure',list=L); open('data.jsonl','a').write(json.dumps({'q':L,'r':r},ensure_ascii=False)+'\n'); return r
if __name__=="__main__": print(do('task',text='Серия 1: одиночные атомы и пары. Действует ли поле на одиночку, зависит ли от места; глубина и расстояние пары; точность замера'))
L=[{'atoms':[['вел',0,0]],'h':1},{'atoms':[['дор',2,1]],'h':1},{'atoms':[['сун',-1,3]],'h':1}]
L+=[{'atoms':[['вел',0,0],['дор',1.15,0]],'h':0},{'atoms':[['вел',0,0],['дор',1.15,0]],'h':0},{'atoms':[['вел',0,0],['дор',1.15,0]],'h':1},{'atoms':[['вел',0,0],['дор',0,1.15]],'h':1}]
if __name__=="__main__": print(M(L))
