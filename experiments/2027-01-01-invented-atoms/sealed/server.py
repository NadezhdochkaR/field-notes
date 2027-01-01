import json,os,sys,threading,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from world import *
LIM=120
class S: pass
def mk(n,port,logp):
    st=S(); st.t=[];st.p=[];st.v=None;st.h=0.0;st.used=0;st.k=0; lock=threading.Lock()
    if os.path.exists(logp):
        for l in open(logp,encoding='utf-8'): r=json.loads(l); st.used=r['res']['used']; st.k=r['i']
    def log(**k):
        open(logp,'a').write(json.dumps(k,ensure_ascii=False)+'\n')
    def parse(a):
        t=[EL.index(x[0]) for x in a]; p=[[float(x[1]),float(x[2])] for x in a]; assert np.isfinite(p).all(),'координаты должны быть числами'
        assert 1<=len(t)<=5,'не больше пяти атомов'; return t,p
    def show(): return [[EL[t],round(float(x),3),round(float(y),3)] for t,(x,y) in zip(st.t,st.p)]
    def need(): assert st.t,'сначала поставьте атомы (place)'
    def spend(k=1):
        if st.used+k>LIM: raise Exception(f'замеры кончились ({st.used} из {LIM})')
        st.used+=k
    def fld(h): h=float(h); assert 0<=h<=1,'поле в лаборатории от 0 до 1'; return h
    def do(c):
        op=c['op']
        if op=='task' or op=='note': return dict(ok=True)
        if op=='place': st.t,st.p=parse(c['atoms']); return dict(atoms=show(),h=st.h)
        if op=='field': st.h=fld(c['h']); return dict(h=st.h)
        if op=='read': need(); spend(); return dict(E=round(energy(st.t,st.p,st.h,n),3),atoms=show(),h=st.h)
        if op=='measure':
            L=c['list']; L=[(parse(x['atoms']),fld(x.get('h',st.h))) for x in L]; spend(len(L)); return dict(E=[round(energy(t,p,h,n),3) for (t,p),h in L],h=[h for _,h in L])
        if op=='relax':
            need(); spend(); st.p,e=relax(st.t,st.p,st.h,n); st.p=[list(map(float,q)) for q in st.p]; return dict(E=round(e,3),atoms=show(),h=st.h)
        if op=='run':   # вязкое движение с теплом, 10 кадров за замер; между вызовами можно менять поле
            need(); T=float(c.get('T',0)); assert 0<=T<=1,'T от 0 до 1'; spend(); rng=np.random.default_rng(st.used); p=np.array(st.p,float); fr=[]
            for i in range(200):
                g=grad(st.t,p,st.h,n); s=-0.005*g; s=np.clip(s,-.05,.05); p=p+s+np.sqrt(2*0.005*T)*rng.normal(size=p.shape)*0.3
                if i%20==19: fr.append(dict(E=round(energy(st.t,p,st.h,n),3),xy=np.round(p,3).tolist()))
            st.p=p.tolist(); return dict(frames=fr,h=st.h)
        raise Exception('нет такой команды')
    class H(BaseHTTPRequestHandler):
        def log_message(s,*a): pass
        def do_POST(s):
            b=json.loads(s.rfile.read(int(s.headers['Content-Length']))); 
            with lock:
                try: r=do(b)
                except Exception as e: r=dict(error=str(e))
                r['used']=st.used; r['left']=LIM-st.used; st.k+=1; log(i=st.k,who=b.get('who','?'),cmd=b,res=r)
            d=json.dumps(r,ensure_ascii=False).encode(); s.send_response(200); s.send_header('Content-Length',str(len(d))); s.end_headers(); s.wfile.write(d)
    ThreadingHTTPServer(('127.0.0.1',port),H).serve_forever()
if __name__=='__main__':
    n,port,logp=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; mk(n,port,logp)
