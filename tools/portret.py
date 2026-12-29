"""Portret do „O mnie” i okrągłe zdjęcie. Postać zostaje bez retuszu, zmienia się tylko ściana (na kolor strony).
Użycie: python3 tools/portret.py zdjecie.jpg   (wymaga rembg, model isnet-general-use)
Współrzędne poniżej są dla kadru 2576x1717 (_6__5180.JPG); większy plik jest do niego skalowany w kodzie."""
import sys,io,os
import numpy as np,cv2
from PIL import Image,ImageCms
from rembg import new_session,remove
WALL=np.array([233,228,218],'float32')   # --bg jasnych sekcji (#e9e4da)
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'img')
im=Image.open(sys.argv[1]);icc=im.info.get('icc_profile')
if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'),outputMode='RGB')
im=im.convert('RGB');S=im.width/2576
m=remove(im,session=new_session('isnet-general-use'),only_mask=True)
a=np.asarray(im).astype('float32');m=np.asarray(m).astype('float32')/255;H,W=m.shape
P=lambda pts:(np.array(pts,'float32')*S).astype('int32')
def poly(pts,blur):
    z=np.zeros((H,W),'float32');cv2.fillPoly(z,[P(pts)],1,cv2.LINE_AA);return cv2.GaussianBlur(z,(0,0),blur*S)
# krawędź blatu: szukamy skoku jasności blisko prostej odczytanej ze zdjęcia, osobno po obu stronach narożnika
g=cv2.GaussianBlur(a.mean(2),(0,0),1.5*S)
def edge(xs,p,q,r=26):
    pts=[]
    for x in xs:
        y=p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0]);lo=int((y-r)*S);c=g[lo:int((y+r)*S),int(x*S)];d=c[6:]-c[:-6];pts.append((x*S,lo+3+int(d.argmax())))
    pts=np.array(pts,'float64');k=np.polyfit(pts[:,0],pts[:,1],1)
    for _ in range(4):
        e=np.abs(np.polyval(k,pts[:,0])-pts[:,1]);ok=e<=max(1.5,np.median(e)*2);k=np.polyfit(pts[ok,0],pts[ok,1],1)
    print('krawędź',k.round(3),'odchyłka',np.median(e).round(2));return k
kl=edge(list(range(8,190,6))+list(range(1620,2000,8)),(0,1500),(2283,1122));kr=edge(range(2310,2565,6),(2283,1122),(2576,1184))
X=np.arange(W);line=np.maximum(np.polyval(kl,X),np.polyval(kr,X))-2.5*S*np.clip((X/S-900)/300,0,1)  # po prawej jasny rant należy do blatu
desk=np.clip(np.arange(H)[:,None]-line[None,:]+.5,0,1).astype('float32')
# ściana: dzielimy przez jej własne, rozmyte światło, więc znika liliowy odcień i ciemne rogi, a krawędzie zostają prawdziwe
arm=poly([(180,1330),(700,1330),(700,1500),(180,1500)],1)
solid=np.clip(cv2.dilate(m,np.ones((int(25*S),)*2))+cv2.dilate(desk,np.ones((int(21*S),)*2))+arm,0,1)
w=(solid<.02).astype('float32');F=np.zeros_like(a);done=np.zeros((H,W),'float32')
for s in(25,70,200):
    k=cv2.GaussianBlur(w,(0,0),s*S);f=cv2.GaussianBlur(a*w[...,None],(0,0),s*S)/(k[...,None]+1e-6);t=np.clip(k*6,0,1)*(1-done);F+=f*t[...,None];done+=t
F+=cv2.GaussianBlur(F,(0,0),200*S)*(1-done)[...,None]
wall=WALL*(1+.45*(a/np.maximum(F,1)-1))
near=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((int(9*S),)*2)),(0,0),4*S)*1.3,0,1)[...,None]
wall=wall*(1-near)+np.clip(a*WALL/np.maximum(F,1),0,255)*near      # przy postaci pełna korekta, bez wygładzania
wall=np.minimum(wall,WALL*1.02)
# blat i fotel: tylko cieplejszy odcień
wd=(desk>.99)*(cv2.dilate(m,np.ones((int(31*S),)*2))<.02).astype('float32');fd=cv2.GaussianBlur(a*wd[...,None],(0,0),170*S)/(cv2.GaussianBlur(wd,(0,0),170*S)[...,None]+1e-4)
dsk=np.minimum(a*(np.array([245,241,233],'float32')/np.maximum(fd,60)),250)   # blat wyrównany, cienie pod sprzętem zostają
chair=poly([(200,300),(870,300),(870,640),(640,800),(640,1500),(200,1500)],14)[...,None]
sub=a*(1+chair*(np.array([1.03,1.075,1.02],'float32')-1))
out=wall*(1-desk[...,None])+dsk*desk[...,None]
out=np.clip(out*(1-m[...,None])+sub*m[...,None],0,255)
Image.fromarray(out.astype('uint8')).save('/tmp/portret-pelny.png')
# kadr z miękkim wejściem w tło strony: góra, prawa i odrobina lewej
x0,y0,x1,y1=[int(v*S) for v in(110,90,2530,1660)]
c=out[y0:y1,x0:x1];h,ww=c.shape[:2];sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
xx=np.arange(ww)[None,:]/ww;yy=np.arange(h)[:,None]/h
A=sm((1-xx)/.13)*sm(yy/.06)
q=Image.fromarray(np.dstack([c,np.broadcast_to(A*255,(h,ww))]).round().astype('uint8'),'RGBA')
for n,wd in(('adrian-biurko.webp',2420),('adrian-biurko-m.webp',1400),('adrian-biurko-s.webp',800)):
    q.resize((wd,round(h*wd/ww)),Image.LANCZOS).save(f'{D}/{n}',quality=90,method=6,alpha_quality=95)
f=Image.fromarray(out.astype('uint8')).crop([int(v*S) for v in(790,130,1430,770)]).resize((400,400),Image.LANCZOS);f.save(f'{D}/adrian.webp',quality=90,method=6)
for n in('adrian-biurko.webp','adrian-biurko-m.webp','adrian-biurko-s.webp','adrian.webp'):print(n,Image.open(f'{D}/{n}').size,os.path.getsize(f'{D}/{n}')//1024,'KB')
