"""v6: składa strony z src/ do katalogu głównego + samodzielne dist/*.html do podglądu.
Najpierw: python3 build/gen_v6.py"""
import base64,hashlib,re,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(HERE,".."))
B=lambda p,m:f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
V=lambda f:hashlib.md5(open(f,"rb").read()).hexdigest()[:8]
CSS={}
for name in ["indeks.css","real.css"]:
    src=open("src/"+name,encoding="utf-8").read();d=0
    for n,l in enumerate(src.split('\n'),1):
        d+=l.count('{')-l.count('}')
        if d<0: sys.exit(f'{name}: nadmiarowa klamra w linii {n}')
    if d: sys.exit(f'{name}: {d} niedomkniętych klamer')
    open(name,"w",encoding="utf-8").write(src)  # na serwer: fonty jako osobne pliki (szybszy pierwszy ekran)
    for f in sorted(set(re.findall(r"url\(fonts/([\w\-]+)\.woff2\)",src))):  # do dist/: wszystko w jednym pliku
        src=src.replace(f"url(fonts/{f}.woff2)",f"url({B('fonts/'+f+'.woff2','font/woff2')})")
    CSS[name]=src
PAGES=["index","realizacje","strony","aplikacje","automatyzacje","widocznosc","cennik","pracownia","404"]
os.makedirs("dist",exist_ok=True)
for p in PAGES:
    h=open(f"src/{p}.html",encoding="utf-8").read()
    if p=="index": h=h.replace('href="index.html#','href="#')
    # ?v=skrót treści: po zmianie stylów lub skryptu przeglądarka zawsze pobiera nową wersję
    open(f"{p}.html","w",encoding="utf-8").write(re.sub(r'(href|src)="((?:indeks|real|pracownia)\.(?:css|js))"',lambda m:f'{m[1]}="{m[2]}?v={V(m[2])}"',h))
    s=re.sub(r' (?:data-)?srcset="[^"]*"| sizes="[^"]*"','',h);s=re.sub(r'<link rel="preload"[^>]*>\n?','',s)
    for name,c in CSS.items(): s=s.replace(f'<link rel="stylesheet" href="{name}">',"<style>"+c+"</style>")
    for j in ["indeks.js","pracownia.js","real.js"]: s=s.replace(f'<script src="{j}" defer></script>',"<script>"+open(j,encoding="utf-8").read()+"</script>")
    clips=[k for k in re.findall(r'data-(?:k|clip)="([a-z]+)"',h) if os.path.exists(f"img/clip/{k}.mp4")]
    if clips: s=s.replace("</head>","<script>window.CLIPS={"+",".join(f'"{k}":"{B(f"img/clip/{k}.mp4","video/mp4")}"' for k in sorted(set(clips)))+"}</script>\n</head>",1)
    for im in sorted(set(re.findall(r'img/[\w\-./]+\.(?:webp|svg)',s))):
        if os.path.exists(im): s=s.replace(im,B(im,{"webp":"image/webp","svg":"image/svg+xml"}[im.rsplit('.',1)[1]]))
    open(f"dist/{p}.html","w",encoding="utf-8").write(s)
print("built",len(PAGES),"pages")
