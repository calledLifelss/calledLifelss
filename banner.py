"""Draw the sunset with Pillow, NumPy and Red Hat Display."""
from random import Random
from PIL import Image, ImageDraw, ImageFont
import numpy as np

r = Random(19)
rand = r.randint
Y, X = np.mgrid[:180, :500]
palette = [(18,14,55),(62,38,112),(178,70,143),(255,121,104),(255,182,97),(133,57,115),(38,27,80)]
sky = np.stack([np.interp(Y,[0,35,74,100,119,133,180],c) for c in zip(*palette)],axis=2)
light = np.exp(-((X-360)**2+(Y-99)**2)/5100)
sky += light[:,:,None]*[95,48,12]
im = Image.fromarray(np.clip(sky,0,255).astype('uint8'))
d = ImageDraw.Draw(im)
for _ in range(160):
    x,y = rand(0,500),rand(0,70)
    d.point((x,y),r.choice(['#9281c7','#fdb6c2','#ffead8']))
for x,y in [(29,22),(203,16),(258,47),(312,23),(423,38)]:
    d.line((x-2,y,x+2,y),'#ffbfac')
    d.line((x,y-3,x,y+3),'#fff4de')
for i in range(30):
    x,y = rand(0,500),rand(52,110)
    for j in range(rand(2,6)):
        a,b = x+rand(-20,20),y+j*2
        d.rectangle((a,b,a+rand(10,65),b+1),'#ff9291' if j==0 else '#c45691')
d.ellipse((326,59,394,127),'#fff2ac')
for y in range(91,121,5):
    d.line((323,y,397,y),'#ffb06f',1+(y-91)//15)
for base,col in [(108,'#b05584'),(117,'#733b78')]:
    heights = [rand(-7,6) for _ in range(26)]
    for x in range(500):
        y = base+np.interp(x%20,[0,20],heights[x//20:x//20+2])+rand(-1,1)-abs(x-360)*.09
        d.line((x,int(y),x,120),col)
for _ in range(1250):
    x,y = rand(0,500),rand(121,179)
    col = r.choice(['#994277','#ff8791','#652e66'])
    if abs(x-360)<rand(4,44):
        col = r.choice(['#fff3ac','#ffa16d','#ffcf80'])
    d.line((x,y,x+rand(1,13),y),col)
for depth,col in enumerate(['#4a2965','#2c1a50','#171331']):
    for x in range(-10,500,6+depth*4):
        if 237-depth*3 < x < 424-depth*7:
            continue
        top = rand(106,125)+depth*17-int(abs(x-337)*.078)
        w = rand(7,16)+depth*6
        d.rectangle((x,top,x+w,180),col)
        d.rectangle((x+2,top-3,x+6,top),col)
        if rand(0,3)==0:
            d.line((x+3,top,x+3,top-rand(5,16)),col)
        for j in range(x+2,x+w-1,4):
            for k in range(top+3,176,5):
                if rand(0,3)==0:
                    d.rectangle((j,k,j+1,k+1),r.choice(['#ffb881','#df6c89','#845191']))
ink = '#100e28'
for x,y in [(458,28),(407,105)]:
    d.rectangle((x-2,y,x+2,180),ink)
    for h in (y+5,y+15):
        d.rectangle((x-12,h,x+12,h+1),ink)
        for a in [-10,-6,6,10]:
            d.line((x+a,h-3,x+a,h),ink,2)
    d.rectangle((x+2,y+20,x+8,y+32),ink)
for offset,sag in [(0,25),(10,16),(12,19)]:
    for a,b,ya,yb in [(245,458,-29,31),(458,520,31,4),(458,407,31,108),(407,245,108,139)]:
        d.line([(a+(b-a)*i/100,ya+(yb-ya)*i/100+offset+sag*i*(100-i)/2500) for i in range(101)],ink)
for x,y in [(302,69),(311,65),(320,72),(393,54)]:
    d.line([(x-4,y-2),(x,y),(x+3,y-2)],ink)
d.rectangle((0,161,500,180),ink)
for x in range(0,500,29):
    d.rectangle((x,161,x+26,162),'#75356a')
# Cat on the rooftop, facing the sun
d.ellipse((280,138,299,162),ink)
d.polygon([(282,142),(281,127),(287,132),(294,132),(299,127),(298,141),(292,145)],ink)
d.line([(286,158),(277,159),(271,165),(262,165),(259,162)],ink,4)
d.line([(298,131),(298,139),(296,142)],'#ff9b73')
for x in range(500):
    if x<245 or x>432:
        h = rand(1,14)
        d.line((x,164,x+rand(-7,7),164-h),ink)
im = im.resize((1500,540),Image.Resampling.NEAREST)
d = ImageDraw.Draw(im)
font = ImageFont.truetype('/usr/share/fonts/redhat/RedHatDisplay-Black.otf',149)
d.text((72,113),'Mahdiyar',font=font,fill='#24163d')
d.text((72,104),'Mahdiyar',font=font,fill='#fff6dc')
mask = Image.new('L',im.size)
ImageDraw.Draw(mask).rounded_rectangle((0,0,1499,539),radius=44,fill=255)
im.putalpha(mask)
im.save('assets/sunset.png')
