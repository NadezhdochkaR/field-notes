from lab import do
import json
do('note',text='Серия 5: штраф = 1.15*(n-2)^2 при n>2 для любого центра; n - плавный счёт соседей f=1/(1+exp(20(r/r0-1.3))), угол не важен')
do('task',text='Серия 6: поле в покое нигде не видно. Проверяю движение: одиночка, пара и тройка в run при T=0.3 и T=0, поле 0 и 1')
v,d,s='вел','дор','сун'
for atoms,T in (([[v,0,0]],.3),([[v,0,0],[d,1.3,0]],0),([[v,0,0],[d,1.3,0],[s,1.5,1.2]],.3)):
    for h in (0,1):
        do('place',atoms=atoms);do('field',h=h);r=do('run',T=T);print(atoms,T,h,json.dumps(r,ensure_ascii=False))
