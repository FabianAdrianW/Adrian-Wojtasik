"""Nagrywa prawdziwe strony klatka po klatce (deterministycznie): film w hero, animacje, przewijanie."""
import sys,os,subprocess,threading,http.server,functools,time,json
from playwright.sync_api import sync_playwright
FPS=60;W,H=1440,900  # 60 kl./s: równo z odświeżaniem ekranu, bez powtórzonych klatek
# Film w hero Bramy: najpierw rozbity na klatki 60 kl./s (źródło ma 24), potem każda klatka nagrania dostaje swoją klatkę filmu:
# ffmpeg -i srv/brama/img/v2/hero.mp4 -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -q:v 2 srv/brama/_f/%04d.jpg
FRAMES={'brama':('#hero-vid','_f')}
JOBS={ # adres, [(czas trwania s, przewinięcie docelowe px)], start filmu, przygotowanie
 'brama':('brama/index.html',[(3.4,0),(2.2,900),(1.0,900),(1.9,1890),(1.2,1890)],0.2,"sessionStorage.setItem('bo-intro','1')"),
 'alan':('alan/index.html',[(3.6,0),(3.0,2085),(1.4,2085)],0,"localStorage.setItem('dialUsed','1')"),
 'qmala':('qmala/index.html',[(2.4,0),(2.2,880),(1.1,880),(2.0,2000),(1.1,2000)],0,""),
 'eskander':('eskander/index.html',[(2.4,0),(2.2,880),(1.1,880),(2.0,1850),(1.1,1850)],0,"sessionStorage.setItem('esk-tip','1');sessionStorage.setItem('esk-mode','day')"),
 'tattoo':('tattoo/index.html',[(3.2,0),(2.2,900),(1.8,900)],14.05,""),
 'eyelingo':('eyelingo/index.html',[(4.2,0),(2.4,900),(1.8,900)],0,""),
}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/work/srv'));threading.Thread(target=srv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{srv.server_address[1]}/'
srt=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/fabianadrianw/tattoo_website/dist'));threading.Thread(target=srt.serve_forever,daemon=True).start()
BT=f'http://127.0.0.1:{srt.server_address[1]}/'
A=lambda n:(BT if n=='tattoo' else B+JOBS[n][0])
STEP="""async ([dt,y,vt])=>{const sc=window.__sc||(window.__sc=document.documentElement.scrollHeight>innerHeight+50?window:([...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight+300&&e.clientHeight>innerHeight*.7&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0]||window));sc.scrollTo({top:y,behavior:'instant'});
 for(const a of document.getAnimations()){if(a.__s===undefined){a.__s=1;try{a.pause()}catch(e){}}
   else{try{const e=a.effect&&a.effect.getComputedTiming().endTime;let t=(a.currentTime||0)+dt;if(isFinite(e)&&t>=e){a.finish()}else a.currentTime=t}catch(e){}}}
 await Promise.all([...document.querySelectorAll('video')].map(v=>{if(!v.duration||v.readyState<1)return;v.pause();const t=vt%v.duration;if(Math.abs(v.currentTime-t)<.005)return;return new Promise(r=>{const f=()=>r();v.addEventListener('seeked',f,{once:true});setTimeout(f,700);v.currentTime=t})}))}"""
# podmienia <video> na obraz z dokładnie wskazaną klatką (przewijanie wideo do czasu gubiło i powtarzało klatki)
FRAME="""async ([sel,dir,n])=>{let im=window.__fi;if(!im){const v=document.querySelector(sel);im=window.__fi=new Image();im.className='hero__vid is-on';im.style.transition='none';im.alt='';v.replaceWith(im);im.parentElement.classList.add('has-vid')}
 im.src=dir+'/'+String(n).padStart(4,'0')+'.jpg';await im.decode()}"""
def frame(pg,name,t):
    if name in FRAMES:
        sel,d=FRAMES[name];tot=len(os.listdir(f'/home/claude/work/srv/{name}/{d}'));pg.evaluate(FRAME,[sel,d,round(t*FPS)%tot+1])
def setup(ctx,name,init):
    pg=ctx.new_page()
    pg.add_init_script("try{%s}catch(e){}"%init)
    pg.add_init_script("addEventListener('DOMContentLoaded',()=>{document.documentElement.style.scrollbarGutter='auto'})")
    if name=='brama': pg.add_init_script("addEventListener('DOMContentLoaded',()=>{document.querySelectorAll('.todo').forEach(t=>{(t.closest('li,details,p')||t.parentElement).style.visibility='hidden'})})")
    vm={'tattoo':'vid/tattoo.webm'}.get(name)
    if vm: pg.route('**/*.mp4',lambda r:r.fulfill(path='/home/claude/work/'+vm,headers={'Content-Type':'video/webm','Accept-Ranges':'bytes'}))
    ext={'brama':[('Josefin Sans','josefin-sans',[400,600,700],['normal']),('Playfair Display','playfair-display',[400,500,600],['normal','italic'])],
         'alan':[('Anton','anton',[400],['normal']),('Inter','inter',[400,500],['normal'])],'eyelingo':[('Inter','inter',[400,500,600,700],['normal']),('JetBrains Mono','jetbrains-mono',[400,500],['normal'])]}.get(name)
    if ext:
        import base64
        N='/home/claude/work/npm/node_modules/@fontsource/';css=''
        U={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212','latin-ext':'U+0100-02AF,U+1E00-1E9F,U+20A0-20AB'}
        for fam,pk,ws,sts in ext:
            for w in ws:
                for st in sts:
                    for sub,u in U.items():
                        f=f'{N}{pk}/files/{pk}-{sub}-{w}-{st}.woff2'
                        if os.path.exists(f): css+=f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f,'rb').read()).decode()}) format('woff2');unicode-range:{u}}}"
        pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=css,content_type='text/css'))
    pg.route('**/supabase.min.js',lambda r:r.fulfill(path='/home/claude/work/npm/node_modules/@supabase/supabase-js/dist/umd/supabase.js',content_type='text/javascript'))
    OK=('fonts.googleapis.com','supabase.min.js')
    pg.route(lambda u:not any(k in u for k in OK) and not u.startswith(B) and not u.startswith(BT) and not u.startswith('data:') and not u.startswith('blob:'),lambda r:r.abort())
    return pg
if __name__=='__main__':
    mode=sys.argv[1];names=sys.argv[2].split(',')
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--autoplay-policy=no-user-gesture-required','--hide-scrollbars'])
        for n in names:
            path,plan,vs,init=JOBS[n];t0=time.time()
            ctx=b.new_context(viewport={'width':W,'height':H},locale='pl-PL',timezone_id='Europe/Warsaw')
            pg=setup(ctx,n,init)
            if mode=='look':
                pg.goto(A(n));pg.wait_for_timeout(5000)
                Hh=pg.evaluate('document.documentElement.scrollHeight');print(n,Hh,pg.evaluate("[...document.querySelectorAll('video')].map(v=>[v.readyState,v.duration,v.className])"))
                for i,y in enumerate(sorted({s[1] for s in plan})):
                    pg.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');pg.wait_for_timeout(1800);pg.screenshot(path=f'/home/claude/shots/look_{n}_{i}.jpg',type='jpeg',quality=80)
                ctx.close();continue
            pg.clock.install(time='2026-12-22T11:00:00')
            pg.goto(A(n));
            for _ in range(12): pg.clock.run_for(250);pg.wait_for_timeout(120)
            out=f'/home/claude/work/fr/{n}';subprocess.run(['rm','-rf',out]);os.makedirs(out)
            # animacje wejścia do końca, film na właściwy moment
            for _ in range(30): pg.evaluate(STEP,[120,0,vs]);pg.clock.run_for(120)
            f=0;y0=0;T=0;ms=0
            frame(pg,n,vs)
            for dur,y1 in plan:
                k=int(dur*FPS)
                for i in range(k):
                    e=(i+1)/k;e=e*e*e*(e*(6*e-15)+10);y=y0+(y1-y0)*e
                    pg.evaluate(STEP,[1000/FPS,y,vs+T]);frame(pg,n,vs+T);nx=round((T+1/FPS)*1000);pg.clock.run_for(nx-ms);ms=nx
                    pg.screenshot(path=f'{out}/{f:04d}.jpg',type='jpeg',quality=93);f+=1;T+=1/FPS
                y0=y1
            print(n,f,'klatek',round(time.time()-t0),'s');ctx.close()
        b.close()
