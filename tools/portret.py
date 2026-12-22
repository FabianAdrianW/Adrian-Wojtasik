# portret bez tła, z miękkim cieniem na ścianie; światło okna do tła sekcji
from PIL import Image,ImageFilter
import numpy as np,cv2
im=np.asarray(Image.open('/home/claude/adrian-wojtasik/img/omnie-1400.webp').convert('RGB')).astype('float32')
a=np.asarray(Image.open('mask.png')).astype('float32')/255
a=np.clip((a-.06)/.88,0,1)
# krawędź: kolor tła wycięty z półprzezroczystych pikseli
bg=cv2.GaussianBlur(im*(1-a[...,None]),(0,0),25)/(cv2.GaussianBlur(1-a,(0,0),25)[...,None]+1e-3)
fg=np.where(a[...,None]>.02,(im-bg*(1-a[...,None]))/np.maximum(a[...,None],.25),im);fg=np.clip(fg,0,255)
fg=np.where(a[...,None]>.97,im,fg)
# lekkie rozjaśnienie całości, żeby zdjęcie pasowało do jasnej ściany
fg=255*np.power(fg/255,.9);fg=np.clip(fg*np.array([1.02,1.01,1.0]),0,255)
H,W=a.shape
sh=np.zeros_like(a);dx,dy=46,18;sh[dy:,dx:]=a[:H-dy,:W-dx]
sh=cv2.GaussianBlur(sh,(0,0),34)*.20
A=a+sh*(1-a);C=np.where(A[...,None]>1e-3,(fg*a[...,None]+np.array([58,46,32],'float32')*(sh*(1-a))[...,None])/np.maximum(A[...,None],1e-3),0)
out=np.dstack([np.clip(C,0,255),A*255]).astype('uint8')
im2=Image.fromarray(out,'RGBA')
# kadr: od czubka głowy z oddechem do bioder; prawa krawędź z miejscem na cień
box=(120,205,1360,1408);c=im2.crop(box);print(c.size)
D='/home/claude/adrian-wojtasik/img/'
c.save(D+'adrian-postac.webp',quality=88,method=6,alpha_quality=92);c.resize((620,int(c.height*620/c.width)),Image.LANCZOS).save(D+'adrian-postac-s.webp',quality=86,method=6,alpha_quality=90)
# okrągłe zdjęcie: twarz i ramiona na jasnej ścianie
wall=Image.new('RGBA',im2.size,(222,214,201,255));wall.alpha_composite(im2);f=wall.crop((640,150,1220,730)).convert('RGB');f.resize((320,320),Image.LANCZOS).save(D+'adrian.webp',quality=86,method=6)
# światło z okna: 2x2 szyby, pochylone, miękkie
w,h=1200,900;L=np.zeros((h,w),'float32')
for i in range(2):
    for j in range(2):
        x0,y0=230+i*330,90+j*330
        pts=np.array([[x0,y0],[x0+290,y0],[x0+290,y0+290],[x0,y0+290]],'float32')
        pts[:,0]+= (h/2-pts[:,1])*.30; pts[:,1]+=(pts[:,0]-w/2)*.05
        cv2.fillPoly(L,[pts.astype('int32')],1.0,cv2.LINE_AA)
L=cv2.GaussianBlur(L,(0,0),16)
g=np.linspace(1,.55,w)[None,:]*np.linspace(1,.8,h)[:,None];L*=g
Image.fromarray(np.dstack([np.full((h,w),255,'uint8')]*3+[(L*255).astype('uint8')]),'RGBA').resize((600,450)).save(D+'okno.webp',quality=70,method=6,alpha_quality=80)
import os;[print(f,os.path.getsize(D+f)//1024,'KB') for f in('adrian-postac.webp','adrian-postac-s.webp','adrian.webp','okno.webp')]
T=Image.new('RGBA',(1500,760),(232,227,217,255));L2=Image.open(D+'okno.webp').resize((1100,825));T.alpha_composite(L2,(-60,-40));c3=c.resize((int(c.width*720/c.height),720));T.alpha_composite(c3,(60,40));T.alpha_composite(Image.open(D+'adrian.webp').convert('RGBA'),(1100,100));T.convert('RGB').save('/home/claude/shots/portret.jpg',quality=92)
