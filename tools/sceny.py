"""Zdjęcia scen z Google Flow -> img/sceny/. Użycie: python3 tools/sceny.py <katalog z plikami 2K>
Prompty: projekt „my websitev4”, claude/image_prompts.md (09-14). W telefon na „dumie” wchodzi prawdziwa strona Bramy Oleśnickiej."""
import sys,os
from PIL import Image,ImageEnhance,ImageChops
import numpy as np
from scipy import ndimage as nd
SRC=sys.argv[1];ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..");OUT=ROOT+"/img/sceny";os.makedirs(OUT,exist_ok=True)
SAT={"pewnosc":.72,"kontrola":.88,"wieczor":.95}
def telefon(im):
    a=np.asarray(im).astype(int);h,w,_=a.shape
    m=(a.min(2)>170)&((a.max(2)-a.min(2))<16)
    l,_n=nd.label(m);k=l[h//2,w//2];m=nd.binary_fill_holes(l==k);m=nd.binary_dilation(m,iterations=2)
    ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    s=Image.open(ROOT+"/img/clip/brama-tel.webp").convert("RGB")
    s=s.resize((x1-x0,round(s.height*(x1-x0)/s.width)),Image.LANCZOS)
    c=Image.new("RGB",(x1-x0,y1-y0),s.getpixel((5,s.height-3)));c.paste(s,(0,0));c=ImageEnhance.Brightness(c).enhance(.95)
    lay=im.copy();lay.paste(c,(x0,y0))
    mask=Image.fromarray((nd.gaussian_filter(m.astype(float),1.1)*255).astype("uint8"))
    return Image.composite(lay,im,mask)
for n,ws in {"spokoj":(1280,800),"duma":(1280,800),"pewnosc":(1280,800),"kontrola":(1280,800),"wieczor":(1280,800),"praca":(1440,800)}.items():
    im=Image.open(f"{SRC}/{n}.jpg").convert("RGB")
    if n=="duma": im=telefon(im)
    im=ImageEnhance.Color(im).enhance(SAT.get(n,1))
    for w in ws:
        p=f"{OUT}/{n}{'' if w==ws[0] else '-s'}.webp";im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(p,quality=76,method=6);print(p[-24:],os.path.getsize(p)//1024,"KB")
