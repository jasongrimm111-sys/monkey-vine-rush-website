# the big picture of Monkey Vine Rush 2 on the home page (and Grimmitt's channel), from cut-outs made by mvr2/test/pickart.mjs
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance
import random, math
W,H=2400,1350; P='C:/Users/jason/mvr2/prev/pick/'; R='C:/Users/jason/monkey-vine-rush-website/'
bg=Image.open(R+'img/g2-bg.webp').convert('RGB'); k=max(W/bg.width,H/bg.height); bg=bg.resize((int(bg.width*k)+1,int(bg.height*k)+1),3); x=(bg.width-W)//2; bg=bg.crop((x,bg.height-H,x+W,bg.height)).filter(ImageFilter.GaussianBlur(5)); im=ImageEnhance.Color(bg).enhance(1.15).convert('RGBA')
def screen(im,layer): return ImageChops.screen(im.convert('RGB'),layer.convert('RGB')).convert('RGBA')
def glow(im,cx,cy,r,col,a=1):
    s=256; g=Image.radial_gradient('L').resize((s,s)); g=ImageChops.invert(g).point(lambda v:int(max(0,(v-75)/180)**1.5*255*a)); g=g.resize((2*r,2*r),3); l=Image.new('RGB',im.size); l.paste(Image.new('RGB',(2*r,2*r),col),(cx-r,cy-r),g); return screen(im,l)
im=glow(im,W//2,int(H*.42),1000,(255,140,50),.75)
def put(im,name,cx,foot,h,flip=False,rot=0,rim=(255,150,60)):
    a=Image.open(P+name+'.png').convert('RGBA'); a=a.crop(a.getbbox()); 
    if flip:a=a.transpose(0)
    if rot:a=a.rotate(rot,3,expand=True)
    w=int(a.width*h/a.height); a=a.resize((w,int(h)),1); al=a.getchannel('A'); x,y=int(cx-w/2),int(foot-h)
    sh=Image.new('RGBA',im.size); ImageDraw.Draw(sh).ellipse((cx-w*.42,foot-h*.055,cx+w*.42,foot+h*.045),fill=(20,4,6,190)); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(18)))
    # a warm edge of light from the volcano behind
    e=ImageChops.subtract(al,al.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,int((v-110)*1.9))))); lit=Image.new('RGBA',a.size,rim+(0,)); lit.putalpha(e.point(lambda v:int(v*.75)))
    a=Image.alpha_composite(ImageEnhance.Contrast(ImageEnhance.Color(a).enhance(1.12)).enhance(1.06),lit); a.putalpha(al); l=Image.new('RGBA',im.size); l.paste(a,(x,y)); return Image.alpha_composite(im,l)
def bubble(im,cx,cy,r):
    im=glow(im,cx,cy,int(r*1.5),(30,150,255),.2); l=Image.new('RGBA',im.size); m=Image.radial_gradient('L').resize((2*r,2*r),3).point(lambda v:int(min(1,(v/181)**9)*95)); c=Image.new('L',(2*r,2*r)); ImageDraw.Draw(c).ellipse((0,0,2*r-1,2*r-1),fill=255); m=ImageChops.multiply(m,c)
    l.paste(Image.new('RGBA',(2*r,2*r),(120,235,255,255)),(cx-r,cy-r),m); d=ImageDraw.Draw(l); d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(190,250,255,235),width=9); im=Image.alpha_composite(im,l)
    h=Image.new('RGBA',im.size); d=ImageDraw.Draw(h); q=int(r*.86); d.arc((cx-q,cy-q,cx+q,cy+q),195,250,fill=(255,255,255,235),width=24); d.arc((cx-q,cy-q,cx+q,cy+q),258,268,fill=(255,255,255,235),width=24); d.arc((cx-q,cy-q,cx+q,cy+q),25,62,fill=(255,255,255,110),width=14); return Image.alpha_composite(im,h.filter(ImageFilter.GaussianBlur(3)))
im=put(im,'eli-royal',W*.335,H*.80,H*.60); im=put(im,'dino-flip',W*.665,H*.80,H*.57,flip=True)
im=put(im,'wizard',W*.17,H*.83,H*.66); im=put(im,'pirate-cheer',W*.83,H*.83,H*.62,flip=True)
im=put(im,'luna-uni',W*.17,H*.965,H*.52,flip=True); im=put(im,'hero-run',W*.835,H*.965,H*.54)
im=put(im,'knight-cheer',W*.5,H*.955,H*.80,rim=(150,235,255)); im=bubble(im,int(W*.5),int(H*.555),int(H*.435))
random.seed(7); sp=Image.new('RGB',im.size); d=ImageDraw.Draw(sp)
for i in range(150):
    x,y,r=random.random()*W,random.random()*H,random.choice([2,3,3,4,6]); d.ellipse((x-r,y-r,x+r,y+r),fill=random.choice([(255,190,80),(255,120,40),(255,230,160)]))
im=screen(im,ImageChops.screen(sp,sp.filter(ImageFilter.GaussianBlur(12))))
# soft light from what is bright, then darker corners
b=im.convert('RGB').resize((W//4,H//4)).point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(16)).resize((W,H)); im=screen(im,b.point(lambda v:int(v*.35)))
v=Image.radial_gradient('L').resize((W,H)).point(lambda q:255-int(max(0,q-120)*.9)); im=ImageChops.multiply(im.convert('RGB'),Image.merge('RGB',(v,v,v)))
im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.16)).enhance(1.18).resize((1200,675),1); im.save(R+'img/pick2.webp',quality=86,method=6); im.save('C:/Users/jason/AppData/Local/Temp/claude/s/508838698673/scratchpad/k2.png')
