"""Strażnik v5: każda strona bez poziomego przewijania (320, 390, 1440 px) i bez błędów w konsoli.
Uruchom po każdej zmianie: python3 build/check_site.py"""
import os,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT))
threading.Thread(target=srv.serve_forever,daemon=True).start();port=srv.server_address[1]
bad=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for page in ['index','realizacje','strony','aplikacje','automatyzacje','widocznosc','cennik','pracownia']:
        for w in (320,390,1440):
            pg=b.new_page(viewport={'width':w,'height':800});err=[]
            pg.on('pageerror',lambda e:err.append(str(e)))
            pg.goto(f'http://127.0.0.1:{port}/{page}.html');pg.wait_for_timeout(500)
            H=pg.evaluate('document.documentElement.scrollHeight');sw=[]
            for y in range(0,H,1200):
                pg.evaluate(f'scrollTo(0,{y})');pg.wait_for_timeout(60);sw.append(pg.evaluate('document.documentElement.scrollWidth'))
            # formularz musi być naprawdę widoczny, nic nie może na nim leżeć
            pg.evaluate("()=>{const f=document.querySelector('#kontakt #form');if(f)f.scrollIntoView({block:'center',behavior:'instant'})}");pg.wait_for_timeout(900)
            if not pg.evaluate("()=>{const f=document.querySelector('#kontakt #form input');if(!f)return true;const r=f.getBoundingClientRect();return document.elementFromPoint(r.left+r.width/2,r.top+r.height/2)===f}"):err.append('formularz zasłonięty')
            ok=max(sw)<=w and not err;bad+=not ok
            print(f'{page:14}{w:5}', 'ok' if ok else f'FAIL scrollWidth={max(sw)} err={err[:2]}');pg.close()
    # przewijanie w dół nigdy nie może cofać strony ani treści slidera (odbicie) i musi dojść do końca; przerwa co 3 ząbki udaje zwykłe kółko
    for page in ['index','realizacje','strony','aplikacje','automatyzacje','widocznosc','cennik']:
        pg=b.new_page(viewport={'width':1440,'height':900});pg.goto(f'http://127.0.0.1:{port}/{page}.html');pg.wait_for_timeout(1200)
        pg.evaluate("()=>{window.B=0;let y=scrollY,l=null;const I=document.querySelector('.wheel .w-item');const t=()=>{if(scrollY<y-.5)B++;y=scrollY;if(I){const q=I.getBoundingClientRect().top-I.closest('.stage').getBoundingClientRect().top;if(l!==null&&q>l+.3)B++;l=q}requestAnimationFrame(t)};requestAnimationFrame(t)}");pg.mouse.move(700,450)
        end='scrollY+innerHeight>=document.documentElement.scrollHeight-5'
        for _ in range(160):
            if pg.evaluate(end):break
            pg.mouse.wheel(0,100);pg.wait_for_timeout(80 if _%3 else 420)
        pg.wait_for_timeout(400);ok=pg.evaluate('B')==0 and pg.evaluate(end);bad+=not ok
        print(f'{page:14}scroll','ok' if ok else f"FAIL cofnięć={pg.evaluate('B')} koniec={pg.evaluate(end)}");pg.close()
    b.close()
srv.shutdown();sys.exit(1 if bad else 0)
