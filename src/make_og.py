from PIL import Image, ImageDraw, ImageFont
import numpy as np, random
W,H=1200,630
yy,xx=np.mgrid[0:H,0:W]; a=np.zeros((H,W,3))
for cx,cy,r,c in [(900,80,520,(125,107,255)),(80,400,480,(74,123,255)),(700,620,420,(94,231,255))]:
    d=np.sqrt((xx-cx)**2+(yy-cy)**2); a+=(np.clip(1-d/r,0,1)**2*0.28)[...,None]*np.array(c)
bg=Image.fromarray(np.clip(np.full((H,W,3),(5,5,11),float)+a,0,255).astype('uint8'))
random.seed(4); d=ImageDraw.Draw(bg)
for _ in range(120):
    x,y=random.randint(0,W),random.randint(0,H); v=random.randint(90,220); d.point((x,y),fill=(v,v,255))
lg=Image.open('assets/img/logo.png').convert('RGBA').resize((460,460),Image.LANCZOS); bg.paste(lg,(80,85),lg)
G='/usr/share/fonts/truetype/sand-box/google/'
f1=ImageFont.truetype(G+'Instrument Serif/InstrumentSerif-Regular.ttf',74); f2=ImageFont.truetype(G+'Instrument Sans/InstrumentSans-VariableFont_wdth,wght.ttf',28)
d=ImageDraw.Draw(bg)
d.text((590,190),"The pharmacist",font=f1,fill=(240,242,255)); d.text((590,270),"who builds.",font=f1,fill=(140,230,255))
d.text((592,380),"Apps · Games · Books · Music",font=f2,fill=(170,176,205)); d.text((592,425),"Anuj Budhwar — Desrein Studios",font=f2,fill=(125,130,165))
bg.save('assets/img/og.jpg',quality=88)
