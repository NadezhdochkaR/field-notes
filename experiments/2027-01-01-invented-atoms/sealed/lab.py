"""Лаборатория. from lab import do
do('task', text='что хочу узнать')          - записать вопрос на общую доску перед серией опытов
do('note', text='что увидела')              - записать вывод на доску
do('place', atoms=[['вел',0,0],['дор',1.1,0]])  - поставить атомы (1-5), координаты на плоскости
do('field', h=0.3)                          - поле от 0 до 1
do('read')                                  - энергия сейчас (1 замер)
do('relax')                                 - дать успокоиться до ближайшего покоя (1 замер)
do('run', T=0.2)                            - отпустить, T от 0 до 1, 10 кадров движения (1 замер); поле можно менять между вызовами
do('measure', list=[{'atoms':[...],'h':0.5}, ...])  - много построек сразу, по 1 замеру за каждую; h не указано - берётся текущее поле
Всего 120 замеров. Каждый ответ показывает, сколько осталось."""
import json,os,urllib.request
def do(op,**k):
    port=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'port')).read().strip()
    d=json.dumps(dict(op=op,who='агент',**k)).encode()
    r=urllib.request.Request(f'http://127.0.0.1:{port}',data=d,headers={'Content-Type':'application/json'})
    return json.loads(urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r).read())
