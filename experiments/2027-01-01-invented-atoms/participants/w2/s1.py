from lab import do
import json
log=open('data.jsonl','a')
def M(L):
    r=do('measure',list=L); 
    log.write(json.dumps({'L':L,'r':r},ensure_ascii=False)+'\n'); log.flush(); return r
V,D,S='вел','дор','сун'
if __name__=='__main__':
    do('task',text='Серия 1: действует ли поле на одиночный атом и зависит ли от места; как энергия шести пар зависит от расстояния при h=0')
    L=[{'atoms':[[e,0.7,0.4]],'h':1.0} for e in (V,D,S)]+[{'atoms':[[V,-1.5,2]],'h':1.0}]
    for a,b in ((V,V),(D,D),(S,S),(V,D),(V,S),(D,S)):
        for d in (1.0,1.25,1.8): L.append({'atoms':[[a,0,0],[b,d,0]],'h':0})
    r=M(L); print(json.dumps(r,ensure_ascii=False))
