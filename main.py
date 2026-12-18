#!/usr/bin/env python3
"""Sleepy owl barista, crooked heart latte art. 1024 PNG via PIL."""

from PIL import Image, ImageDraw, ImageFont
import math, os
S=2
def canvas(bg):
    im=Image.new("RGB",(1024*S,1024*S),bg); return im,ImageDraw.Draw(im,"RGBA")
def save(im):
    os.makedirs("/output",exist_ok=True)
    im.resize((1024,1024),Image.LANCZOS).save("/output/entry.png",optimize=True)
def E(d,box,**k): d.ellipse([x*S for x in box],**k)
def R(d,box,**k): d.rounded_rectangle([x*S for x in box],radius=k.pop("r",20)*S,**k)
def P(d,pts,**k): d.polygon([(x*S,y*S) for x,y in pts],**k)
def L(d,pts,w=8,**k): d.line([(x*S,y*S) for x,y in pts],width=int(w*S),joint="curve",**k)
def font(sz,bold=True):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p,int(sz*S))
        except Exception: pass
    return ImageFont.load_default()
def txt(d,xy,s,sz,fill,anchor="mm"):
    d.text((xy[0]*S,xy[1]*S),s,font=font(sz),fill=fill,anchor=anchor,stroke_width=int(2*S),stroke_fill=fill)

def main():
    im,d=canvas((43,28,46))
    # cafe wall, window glow, hanging lamps
    R(d,[0,0,1024,720],r=0,fill=(74,44,62))
    E(d,[610,60,980,430],fill=(255,196,110,70))
    for x in (180,512,844):
        L(d,[(x,0),(x,120)],6,fill=(30,20,30)); P(d,[(x-70,190),(x+70,190),(x+35,115),(x-35,115)],fill=(255,176,66),outline=(30,20,30))
        E(d,[x-28,175,x+28,225],fill=(255,240,190))
    # shelves + cups
    R(d,[60,300,420,322],r=8,fill=(52,32,28))
    for i,c in enumerate([(240,120,90),(120,200,190),(250,210,120),(170,150,230)]):
        x=90+i*82; R(d,[x,252,x+52,302],r=8,fill=c,outline=(30,20,30),width=4*S)
    # counter
    R(d,[0,720,1024,1024],r=0,fill=(92,55,38)); R(d,[0,720,1024,762],r=0,fill=(150,94,58))
    for x in range(60,1024,120): L(d,[(x,790),(x-30,1024)],5,fill=(70,40,28))
    # OWL body (left-center, tiny vs mug)
    E(d,[205,430,545,800],fill=(146,98,64),outline=(35,22,24),width=7*S)          # body
    E(d,[275,560,475,790],fill=(244,220,180))                                       # belly
    for yy in (610,660,710):
        for xx in (320,375,430): L(d,[(xx-22,yy),(xx,yy+16),(xx+22,yy)],6,fill=(190,145,100))
    P(d,[(235,470),(300,380),(330,480)],fill=(110,70,44),outline=(35,22,24))        # ear tufts
    P(d,[(515,470),(450,380),(420,480)],fill=(110,70,44),outline=(35,22,24))
    E(d,[240,430,510,650],fill=(196,142,92))                                        # face disc
    E(d,[262,462,378,578],fill=(250,238,210)); E(d,[372,462,488,578],fill=(250,238,210))
    # sleepy half-closed eyes: heavy lids
    E(d,[292,492,348,548],fill=(35,22,24)); E(d,[402,492,458,548],fill=(35,22,24))
    E(d,[282,470,358,522],fill=(196,142,92)); E(d,[392,470,468,522],fill=(196,142,92))
    L(d,[(288,520),(352,520)],9,fill=(35,22,24)); L(d,[(398,520),(462,520)],9,fill=(35,22,24))
    P(d,[(352,545),(398,545),(375,580)],fill=(255,150,50),outline=(35,22,24))       # beak, slight yawn
    E(d,[358,568,392,592],fill=(120,50,50))
    E(d,[268,560,322,600],fill=(255,150,140,170)); E(d,[428,560,482,600],fill=(255,150,140,170))
    # crooked nightcap / barista cap
    P(d,[(260,455),(375,330),(520,440),(470,475),(300,485)],fill=(46,120,130),outline=(35,22,24))
    E(d,[492,408,548,464],fill=(255,240,200),outline=(35,22,24),width=4*S)
    # apron
    P(d,[(300,640),(450,640),(485,800),(265,800)],fill=(46,120,130),outline=(35,22,24))
    R(d,[335,705,415,765],r=10,fill=(35,95,105),outline=(255,240,200),width=4*S)
    # wing reaching to pitcher
    P(d,[(470,600),(650,520),(680,575),(510,690)],fill=(110,70,44),outline=(35,22,24))
    P(d,[(250,610),(180,720),(240,750),(300,670)],fill=(110,70,44),outline=(35,22,24))
    # feet on counter
    for x in (300,430):
        for dx in (-28,0,28): L(d,[(x,800),(x+dx,832)],9,fill=(255,150,50))
    # Zzz drifting
    txt(d,(575,360),"z",54,(210,225,255)); txt(d,(625,305),"z",72,(210,225,255)); txt(d,(690,235),"Z",96,(210,225,255))
    # PITCHER tilted, milk stream
    P(d,[(610,470),(745,430),(770,565),(640,600)],fill=(205,215,225),outline=(35,22,24))
    P(d,[(735,445),(800,470),(745,500)],fill=(205,215,225),outline=(35,22,24))     # spout
    d.arc([560*S,470*S,660*S,590*S],90,270,fill=(35,22,24),width=12*S)              # handle
    L(d,[(770,485),(760,640)],13,fill=(255,252,240))                                # milk stream
    L(d,[(770,485),(760,640)],5,fill=(235,225,200))
    # BIG MUG foreground right
    R(d,[585,640,955,945],r=55,fill=(238,84,74),outline=(35,22,24),width=8*S)
    d.arc([900*S,690*S,1030*S,880*S],-80,80,fill=(35,22,24),width=26*S)
    d.arc([905*S,695*S,1025*S,875*S],-80,80,fill=(238,84,74),width=16*S)
    E(d,[600,625,940,725],fill=(122,72,40),outline=(35,22,24),width=7*S)           # coffee surface
    # crooked heart: parametric heart, skewed + flattened on coffee surface
    pts=[]
    for i in range(61):
        a=2*math.pi*i/60
        hx=16*math.sin(a)**3
        hy=13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)
        pts.append((772+hx*7.2+hy*1.6, 678-hy*3.1))  # shear = crooked, squash = perspective
    P(d,pts,fill=(255,248,228),outline=(210,180,140))
    E(d,[700,642,762,672],fill=(255,248,228))  # one lobe deliberately too big
    # steam curls
    for x in (680,770,860):
        pts=[(x+28*math.sin(t/38),610-t) for t in range(0,120,8)]; L(d,pts,9,fill=(255,255,255,190))
    # saucer + beans
    E(d,[560,925,980,985],fill=(250,238,210),outline=(35,22,24),width=6*S)
    for x,y in [(120,900),(180,935),(90,950)]:
        E(d,[x-34,y-22,x+34,y+22],fill=(92,55,35),outline=(35,22,24),width=4*S); L(d,[(x-26,y),(x+26,y)],5,fill=(50,30,20))
    save(im)
if __name__=="__main__": main()
