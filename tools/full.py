"""Zrzuty: pierwszy ekran 2x, cała strona, telefon. Te same strony co w rec.py."""
import sys,io
sys.argv=['rec.py','none',''] if len(sys.argv)<2 else sys.argv
from rec import *
from PIL import Image
OUT='/home/claude/work/img';os.makedirs(OUT,exist_ok=True)
FIX="""()=>{for(const e of document.querySelectorAll('*')){const p=getComputedStyle(e).position;if(p==='fixed'){const r=e.getBoundingClientRect();if(r.top>innerHeight*.5||r.height>innerHeight*.9&&!e.querySelector('main,section'))e.style.setProperty('display','none','important');else e.style.setProperty('position','absolute','important')}else if(p==='sticky')e.style.setProperty('position','relative','important')}}"""
INNER="""()=>{const sc=window.__sc;if(!sc||sc===window)return 0;let e=sc;while(e&&e!==document.documentElement){e.style.setProperty('height','auto','important');e.style.setProperty('max-height','none','important');e.style.setProperty('overflow','visible','important');e.style.setProperty('position','relative','important');e.style.setProperty('inset','auto','important');e=e.parentElement}document.documentElement.style.overflow='visible';return document.documentElement.scrollHeight}"""
names=sys.argv[2].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--autoplay-policy=no-user-gesture-required','--hide-scrollbars'])
    for n in names:
        path,plan,vs,init=JOBS[n]
        ctx=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='pl-PL',timezone_id='Europe/Warsaw')
        pg=setup(ctx,n,init);pg.clock.install(time='2026-12-22T11:00:00');pg.goto(A(n))
        for _ in range(12): pg.clock.run_for(250);pg.wait_for_timeout(120)
        for _ in range(25): pg.evaluate(STEP,[150,0,vs+.25]);pg.clock.run_for(150)
        im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im.save(f'{OUT}/{n}@2x.webp',quality=82,method=6);im.resize((1440,900),Image.LANCZOS).save(f'{OUT}/{n}.webp',quality=84,method=6)
        ctx.close()
        ctx=b.new_context(viewport={'width':W,'height':H},locale='pl-PL',timezone_id='Europe/Warsaw')
        pg=setup(ctx,n,init);pg.clock.install(time='2026-12-22T11:00:00');pg.goto(A(n))
        for _ in range(12): pg.clock.run_for(250);pg.wait_for_timeout(120)
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        pg.evaluate(STEP,[100,0,vs]);Hh=pg.evaluate("(window.__sc===window?document.documentElement:window.__sc).scrollHeight")
        for y in range(0,Hh,300):
            for _ in range(5): pg.evaluate(STEP,[250,y,vs+.25]);pg.clock.run_for(250)
        pg.wait_for_timeout(3500)
        print(n,'niezaładowane:',pg.evaluate("[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src.slice(-50))"))
        for _ in range(12): pg.evaluate(STEP,[250,0,vs+.25]);pg.clock.run_for(250)
        # na stronie to zdjęcie „przylatuje” z hero jako osobna warstwa; w zrzucie stoi od razu na miejscu
        if n=='tattoo': pg.evaluate("()=>{const e=document.querySelector('.ss-room');e.innerHTML='<img src=/img/studio-room-1200.webp style=\"width:100%;height:100%;object-fit:cover;display:block\">'}");pg.wait_for_timeout(800)
        pg.evaluate(INNER);pg.evaluate(FIX);pg.wait_for_timeout(300)
        im=Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB')
        if im.height>16000: im=im.crop((0,0,im.width,16000))
        im.save(f'{OUT}/{n}-cala.webp',quality=74,method=6);print(n,im.size,os.path.getsize(f'{OUT}/{n}-cala.webp')//1024,'KB');ctx.close()
        if n in('brama','tattoo','eskander','qmala','alan'):
            ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,locale='pl-PL',timezone_id='Europe/Warsaw')
            pg=setup(ctx,n,init);pg.clock.install(time='2026-12-22T11:00:00');pg.goto(A(n))
            for _ in range(12): pg.clock.run_for(250);pg.wait_for_timeout(120)
            for _ in range(25): pg.evaluate(STEP,[150,0,vs+.25]);pg.clock.run_for(150)
            im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im.save(f'{OUT}/{n}-tel.webp',quality=82,method=6);ctx.close()
    b.close()
