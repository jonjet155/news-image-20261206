#!/usr/bin/env python3
"""Sunday 6 December 2026 — The World in One Day. Original flat vector art in code."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
SANS = "DejaVuSans.ttf"; BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif.ttf"; SERIFB = "DejaVuSerif-Bold.ttf"

CREAM=(247,241,227); NAVY=(16,36,62); INK=(28,34,44); RED=(198,40,40)
CORAL=(232,106,78); MUSTARD=(222,164,38); TEAL=(18,130,130); WHITE=(255,255,252)
GREY=(92,98,108); LINE=(196,186,166); OLIVE=(126,150,92); SEA=(186,216,226)

img = Image.new("RGB",(W,H),CREAM)
d = ImageDraw.Draw(img)

def tw(text,font):
    b=d.textbbox((0,0),text,font=font); return b[2]-b[0]
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if tw(t,font)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def block(x,y,text,font,maxw,lh,color=INK,maxlines=None):
    lines=wrap(text,font,maxw)
    if maxlines and len(lines)>maxlines:
        print("OVERFLOW",text[:60],len(lines),">",maxlines)
    for ln in lines[:maxlines] if maxlines else lines:
        d.text((x,y),ln,font=font,fill=color); y+=lh
    return y
def rrect(box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def pill(x_right,y,text,fill):
    f=F(BOLD,9); w=tw(text,f)+14
    rrect([x_right-w,y,x_right,y+16],8,fill)
    d.text((x_right-w+7,y+3),text,font=f,fill=WHITE)
    return w
def num_circle(x,y,n,r=13):
    d.ellipse([x-r,y-r,x+r,y+r],fill=RED,outline=WHITE,width=2)
    f=F(BOLD,13 if n<10 else 11)
    d.text((x-tw(str(n),f)/2,y-8),str(n),font=f,fill=WHITE)

# ---------- MASTHEAD ----------
d.rectangle([0,0,W,108],fill=NAVY)
d.rectangle([0,108,W,112],fill=MUSTARD)
d.text((18,10),"THE WORLD IN ONE DAY  ·  EVERY STORY DATED 6 DEC 2026",font=F(BOLD,12),fill=(240,205,130))
bx=846
rrect([bx,8,1006,40],6,(24,54,90),(240,205,130),1)
d.text((bx+12,12),"34 DATED STORIES",font=F(BOLD,13),fill=WHITE)
d.text((bx+38,27),"Midday edition",font=F(SANS,10),fill=(200,214,232))
d.text((18,30),"Sunday 6 December 2026",font=F(SERIFB,44),fill=WHITE)
d.text((20,84),"Hamas chief struck  ·  Gambia counts marbles  ·  Eisenkot's midnight deadline  ·  Hadjar on pole for the F1 finale",
       font=F(SERIF,14),fill=(238,228,205))

# ---------- RED UTC STRIP ----------
d.rectangle([0,112,W,136],fill=RED)
strip="SUNDAY IN UTC   overnight Gaza strike  ·  10:00 Gambia 64% counted  ·  13:00 F1 lights out  ·  14:00 Chess Game 10  ·  16:30 Spurs–Arsenal  ·  21:59 Eisenkot deadline"
f=F(BOLD,10.5)
print("strip width",tw(strip,f))
d.text(((W-tw(strip,f))/2,117),strip,font=f,fill=WHITE)

# ---------- BIG NUMBERS ----------
nums=[("4 / 9","killed / wounded, Gaza City"),("49.9%","Barrow share, 64% counted"),
      ("48/61","Eisenkot seats needed"),("5","tankers ablaze, Iran claims"),
      ("227,642","Cyprus voters, 50 seats"),("58","laps, F1 finale 13:00 UTC")]
nw=(988-5*8)/6
for i,(big,small) in enumerate(nums):
    x=18+i*(nw+8); y=142
    rrect([x,y,x+nw,y+42],6,WHITE,LINE,1)
    d.rectangle([x,y,x+5,y+42],fill=[RED,TEAL,MUSTARD,CORAL,TEAL,RED][i])
    d.text((x+12,y+3),big,font=F(BOLD,21),fill=NAVY)
    block(x+12,y+27,small,F(SANS,9),nw-16,10,GREY,1)

# ---------- SCENES ----------
def _scene_body(n,x,y,w,h):
    bgs={1:(24,34,64),2:(252,240,205),3:(214,232,240),4:(170,212,226),5:(36,44,74),
         6:(200,224,238),7:(170,205,220),8:(226,222,210),9:(165,210,228),10:(250,238,205),
         11:(30,42,72),12:(238,226,200),13:(250,232,200),14:(252,226,170)}
    d.rectangle([x,y,x+w,y+h],fill=bgs[n])
    if n==1:
        for i,(bw,bh) in enumerate([(34,52),(28,68),(38,44),(30,60),(36,50)]):
            bx=x+10+i*(w-20)/5
            d.rectangle([bx,y+h-bh,bx+bw,y+h],fill=(52,64,96),outline=(16,22,40))
            for wy in range(int(y+h-bh+7),int(y+h-6),12):
                for wx in range(int(bx+5),int(bx+bw-6),11):
                    if (wx+wy)%3: d.rectangle([wx,wy,wx+5,wy+6],fill=(250,214,120))
        # rooftop tanks, cracked facade, rubble and smoke for depth
        for tx in (x+18,x+w*0.42,x+w-52):
            d.rectangle([tx,y+6,tx+14,y+14],fill=(38,48,78),outline=(16,22,40))
            d.line([tx,y+6,tx+14,y+6],fill=(120,140,180),width=2)
        d.line([x+w*0.30,y+18,x+w*0.36,y+34,x+w*0.32,y+50],fill=(16,22,40),width=2)
        d.rectangle([x,y+h-5,x+w,y+h],fill=(30,38,62))
        for rx in range(int(x+8),int(x+w-10),18):
            d.polygon([(rx,y+h-3),(rx+7,y+h-10),(rx+14,y+h-3)],fill=(86,98,128),outline=(16,22,40))
        for sx,sy,sr in [(0.66,10,9),(0.73,6,12),(0.81,11,8)]:
            d.ellipse([x+w*sx-sr,y+sy-sr//2,x+w*sx+sr,y+sy+sr//2],fill=(110,118,140))
        ex,ey=x+w*0.62,y+h*0.34
        for a in range(12):
            ang=a*math.pi/6; r1=8; r2=30 if a%2 else 20
            d.line([ex+math.cos(ang)*r1,ey+math.sin(ang)*r1,ex+math.cos(ang)*r2,ey+math.sin(ang)*r2],fill=(255,170,40),width=4)
        d.ellipse([ex-13,ey-13,ex+13,ey+13],fill=(255,205,70),outline=CORAL,width=3)
        d.ellipse([x+w-34,y+8,x+w-16,y+26],fill=(245,240,215))
    elif n==2:
        cols=[(30,140,70),(205,45,45),(235,185,30)]
        for i,c in enumerate(cols):
            bx=x+18+i*(w-36)/3; bw=(w-52)/3
            d.ellipse([bx+2,y+h-11,bx+bw+5,y+h-2],fill=(214,192,150))  # drum shadow
            d.rectangle([bx,y+h-52,bx+bw,y+h-6],fill=c,outline=INK,width=2)
            d.rectangle([bx+5,y+h-48,bx+10,y+h-10],fill=(255,255,255))  # sheen
            d.line([bx+3,y+h-38,bx+bw-3,y+h-38],fill=INK,width=1)
            d.line([bx+3,y+h-16,bx+bw-3,y+h-16],fill=INK,width=1)
            d.ellipse([bx,y+h-60,bx+bw,y+h-44],fill=WHITE,outline=INK,width=2)
            d.ellipse([bx+bw/2-6,y+h-57,bx+bw/2+6,y+h-45],fill=INK)
            for j in range(4):
                mx=bx+8+j*13; my=y+h-34+(j%2)*12
                d.ellipse([mx,my,mx+9,my+9],fill=WHITE,outline=INK)
        d.line([x+8,y+h-6,x+w-8,y+h-6],fill=INK,width=2)
    elif n==3:
        d.rectangle([x+16,y+h-14,x+w-70,y+h-8],fill=(120,110,90))
        for i in range(6):
            bx=x+24+i*22
            d.rectangle([bx,y+30,bx+11,y+h-14],fill=(240,234,218),outline=(120,110,90))
            d.rectangle([bx-2,y+38,bx+13,y+43],fill=(205,190,155),outline=(120,110,90))  # capital
            d.rectangle([bx-2,y+h-19,bx+13,y+h-14],fill=(205,190,155),outline=(120,110,90))  # base
            d.line([bx+8,y+45,bx+8,y+h-20],fill=(190,178,150),width=2)  # column shading
        d.rectangle([x+12,y+h-12,x+w-66,y+h-8],fill=(150,138,112),outline=(120,110,90))  # step
        d.polygon([(x+12,y+32),(x+w-78,y+32),(x+(w-66)/2,y+12)],fill=(170,150,110),outline=INK)
        d.polygon([(x+30,y+29),(x+w-96,y+29),(x+(w-66)/2,y+17)],outline=(120,100,70),width=2)
        d.rectangle([x+16,y+30,x+w-70,y+38],fill=(200,180,140),outline=INK)
        kx,ky=x+w-42,y+36
        d.ellipse([kx-26,ky-26,kx+26,ky+26],fill=WHITE,outline=NAVY,width=3)
        d.line([kx,ky,kx,ky-18],fill=NAVY,width=3); d.line([kx,ky,kx-13,ky+4],fill=RED,width=3)
        d.ellipse([kx-3,ky-3,kx+3,ky+3],fill=RED)
    elif n==4:
        d.rectangle([x,y+h-26,x+w,y+h],fill=(40,120,160))
        for i in range(3):
            bx=x+12+i*(w-24)/3; bw=(w-40)/3; by=y+h-38
            d.polygon([(bx,by),(bx+bw,by),(bx+bw-8,by+16),(bx+8,by+16)],fill=(70,80,95),outline=INK)
            d.rectangle([bx+8,by-12,bx+bw-16,by],fill=(150,60,45),outline=INK)
            d.rectangle([bx+bw-20,by-24,bx+bw-8,by],fill=WHITE,outline=INK)
            fx=bx+bw/2
            for sx,sy,sr in [(11,-25,7),(19,-30,9),(28,-33,7)]:  # smoke plume drifting right
                d.ellipse([fx+sx-sr,by+sy-sr//2,fx+sx+sr,by+sy+sr//2],fill=(105,112,125))
            d.polygon([(fx-10,by-12),(fx,by-38),(fx+4,by-20),(fx+11,by-12)],fill=(245,120,30),outline=RED)
            d.polygon([(fx-5,by-12),(fx,by-27),(fx+6,by-12)],fill=(255,205,70))
            d.line([bx+8,by+20,bx+bw-8,by+20],fill=(120,180,205),width=2)  # hull reflection
        for i in range(6):
            wx=x+10+i*(w-20)/6
            d.arc([wx,y+h-14,wx+26,y+h-2],0,180,fill=WHITE,width=2)
            d.arc([wx+12,y+h-22,wx+34,y+h-12],0,180,fill=(170,220,240),width=2)
    elif n==5:
        d.rectangle([x,y+h-12,x+w,y+h],fill=(60,64,80))
        for i in range(5): d.rectangle([x+8+i*38,y+h-8,x+28+i*38,y+h-5],fill=WHITE)
        by=y+h-30
        d.polygon([(x+18,by),(x+70,by-6),(x+96,by-20),(x+128,by-20),(x+146,by-4),(x+w-14,by)],fill=CORAL,outline=INK)
        d.rectangle([x+14,by-22,x+30,by-2],fill=NAVY,outline=INK)
        d.rectangle([x+w-34,by-8,x+w-12,by-2],fill=NAVY)
        d.ellipse([x+98,by-30,x+122,by-14],fill=(250,210,60),outline=INK,width=2)
        for wx in (x+42,x+w-52):
            d.ellipse([wx,by-4,wx+30,by+26],fill=(18,18,22),outline=WHITE,width=2)
            d.ellipse([wx+9,by+5,wx+21,by+17],fill=(170,175,185))
    elif n==6:
        for i,(mx,mh) in enumerate([(0,30),(55,26),(105,32)]):
            d.polygon([(x+mx,y+h),(x+mx+62,y+h-mh),(x+mx+124,y+h)],fill=(140,105,80) if i%2 else (165,130,95),outline=INK)
            d.polygon([(x+mx+48,y+h-mh+8),(x+mx+62,y+h-mh),(x+mx+76,y+h-mh+8),(x+mx+66,y+h-mh+13),(x+mx+57,y+h-mh+12)],fill=WHITE)
        d.ellipse([x+w-36,y+5,x+w-16,y+25],fill=(250,205,70),outline=MUSTARD)
    elif n==7:
        for i in range(3):
            hx=x+16+i*58
            d.rectangle([hx,y+12,hx+34,y+30],fill=WHITE,outline=INK)
            d.polygon([(hx-3,y+13),(hx+17,y+2),(hx+37,y+13)],fill=CORAL,outline=INK)
        d.rectangle([x,y+h-18,x+w,y+h],fill=(45,130,175))
        for r in range(2):
            for i in range(5):
                wx=x+6+i*38
                d.arc([wx,y+h-22+r*9,wx+32,y+h-8+r*9],0,180,fill=WHITE,width=3)
        for i in range(8):
            rx=x+12+i*22; d.line([rx,y+2,rx-5,y+14],fill=(70,120,170),width=2)
    elif n==8:
        d.rectangle([x+18,y+h-26,x+110,y+h],fill=(150,145,135),outline=INK)
        d.rectangle([x+92,y+h-40,x+106,y+h],fill=(120,115,105),outline=INK)
        d.polygon([(x+70,y+h-26),(x+82,y+h-44),(x+90,y+h-30),(x+96,y+h-26)],fill=(245,120,30),outline=RED)
        dx,dy=x+w-52,y+16
        d.rectangle([dx-14,dy-5,dx+14,dy+5],fill=NAVY)
        for ox,oy in [(-22,-10),(22,-10),(-22,10),(22,10)]:
            d.line([dx,dy,dx+ox,dy+oy],fill=NAVY,width=3)
            d.ellipse([dx+ox-9,dy+oy-3,dx+ox+9,dy+oy+3],outline=NAVY,width=2)
        d.line([dx-8,dy+8,x+88,y+h-36],fill=RED,width=1)
    elif n==9:
        d.rectangle([x,y+h-14,x+w,y+h],fill=(45,130,175))
        for bx,c in [(x+10,(90,100,115)),(x+w-78,WHITE)]:
            d.polygon([(bx,y+h-24),(bx+64,y+h-24),(bx+54,y+h-10),(bx+10,y+h-10)],fill=c,outline=INK)
            d.rectangle([bx+22,y+h-38,bx+44,y+h-24],fill=c,outline=INK)
        for i in range(3):
            d.arc([x+52,y-6+i*7,x+w-58,y+40+i*7],300,55,fill=(120,200,240),width=3)
    elif n==10:
        for i in range(2):
            bx=x+34+i*78
            d.rectangle([bx,y+16,bx+56,y+h-4],fill=TEAL if i==0 else MUSTARD,outline=INK,width=2)
            d.rectangle([bx+10,y+12,bx+46,y+18],fill=INK)
            d.rectangle([bx+16,y-2,bx+40,y+14],fill=WHITE,outline=INK)
            d.line([bx+20,y+6,bx+26,y+11],fill=RED,width=3); d.line([bx+26,y+11,bx+37,y+0],fill=RED,width=3)
    elif n==11:
        d.rectangle([x,y+h-10,x+w,y+h],fill=(20,28,52))
        for i,bh in enumerate([14,20,16,26,22]):
            bx=x+12+i*34; d.rectangle([bx,y+h-10-bh,bx+22,y+h-10],fill=(70,90,130))
            for wy in range(int(y+h-8-bh),int(y+h-14),7):
                d.rectangle([bx+4,wy,bx+8,wy+4],fill=(250,214,120)); d.rectangle([bx+13,wy,bx+17,wy+4],fill=(250,214,120))
        pts=[(x+12,y+h-16),(x+52,y+h-26),(x+88,y+h-20),(x+124,y+h-34),(x+w-16,y+h-40)]
        d.line(pts,fill=(90,230,160),width=3)
        d.polygon([(x+w-16,y+h-40),(x+w-28,y+h-38),(x+w-20,y+h-30)],fill=(90,230,160))
        d.ellipse([x+w-34,y+4,x+w-16,y+22],fill=(245,240,215))
        d.ellipse([x+w-28,y+2,x+w-12,y+20],fill=bgs[11])
    elif n==12:
        for i in range(8):
            for j in range(2):
                if (i+j)%2==0: d.rectangle([x+i*w/8,y+h-16+j*8,x+(i+1)*w/8,y+h-8+j*8],fill=(150,110,70))
        px=x+w*0.32
        d.ellipse([px-10,y+6,px+10,y+26],fill=WHITE,outline=INK,width=2)
        d.polygon([(px-13,y+h-16),(px-6,y+24),(px+6,y+24),(px+13,y+h-16)],fill=WHITE,outline=INK)
        kx=x+w*0.68
        d.rectangle([kx-3,y+2,kx+3,y+16],fill=INK); d.rectangle([kx-8,y+6,kx+8,y+11],fill=INK)
        d.polygon([(kx-14,y+h-16),(kx-7,y+16),(kx+7,y+16),(kx+14,y+h-16)],fill=INK)
        d.rectangle([kx-16,y+h-18,kx+16,y+h-14],fill=INK); d.rectangle([px-15,y+h-18,px+15,y+h-14],fill=WHITE,outline=INK)
    elif n==13:
        for i,bh in enumerate([24,36,20,30]):
            bx=x+8+i*30; d.rectangle([bx,y+h-bh,bx+20,y+h],fill=(200,170,130),outline=INK)
        dx=x+w-58
        d.rectangle([dx-26,y+h-24,dx+26,y+h],fill=(240,230,210),outline=INK)
        d.pieslice([dx-26,y+h-52,dx+26,y+h],180,360,fill=TEAL,outline=INK,width=2)
        d.line([dx,y+h-52,dx,y+h-60],fill=INK,width=2); d.ellipse([dx-3,y+h-64,dx+3,y+h-58],fill=MUSTARD,outline=INK)
        d.rectangle([dx-6,y+h-18,dx+6,y+h],fill=NAVY)
    elif n==14:
        sx,sy=x+44,y+24
        for a in range(8):
            ang=a*math.pi/4
            d.line([sx+math.cos(ang)*20,sy+math.sin(ang)*20,sx+math.cos(ang)*28,sy+math.sin(ang)*28],fill=(240,150,30),width=4)
        d.ellipse([sx-18,sy-18,sx+18,sy+18],fill=(252,195,60),outline=(240,150,30),width=2)
        tx=x+w-48
        rrect([tx-7,y+4,tx+7,y+h-16],7,WHITE,INK,2)
        d.rectangle([tx-3,y+16,tx+3,y+h-14],fill=RED)
        d.ellipse([tx-11,y+h-24,tx+11,y+h-2],fill=RED,outline=INK,width=2)
        for i in range(4): d.line([tx+8,y+10+i*9,tx+16,y+10+i*9],fill=INK,width=2)
        d.rectangle([x,y+h-6,x+w,y+h],fill=(215,165,95))
    d.rectangle([x,y,x+w,y+h],outline=LINE,width=1)

def scene(n,x,y,w,h):
    """Draw each scene on its own layer so shapes clip to the scene box."""
    global d
    main_d=d
    design_h=72 if h>40 else 46
    temp=Image.new("RGB",(int(w),design_h),CREAM)
    d=ImageDraw.Draw(temp)
    _scene_body(n,0,0,w,design_h)
    d=main_d
    img.paste(temp.resize((int(w),int(h)),Image.LANCZOS),(int(x),int(y)))

# ---------- HERO PANELS ----------
heroes=[
 (1,"GAZA STRIP · CONFLICT","Israel says Hamas chief killed in Gaza",
  "Overnight strike on al-Quds Tower flats kills four, wounds nine, Shifa Hospital says; Hamas has not confirmed.",
  "Tests the US-brokered ceasefire.","AP · Al Jazeera — 6 Dec","REPORTED",RED),
 (2,"THE GAMBIA · ELECTION","Barrow leads Gambia marble count",
  "Incumbent on 49.9% with 64% reporting at 10:00 GMT; Darboe 27.9%. No official declaration yet.",
  "A third term is within reach.","Alkamba Times tally — 6 Dec","COUNTING",TEAL),
 (3,"ISRAEL · POLITICS","Eisenkot's midnight deadline",
  "Mandate ends 23:59 Israel time (21:59 UTC). His bloc holds 48 of 61 seats needed; extension possible.",
  "Could end the Netanyahu era.","Reuters · Al Jazeera","DEADLINE",MUSTARD),
 (4,"GULF · STRAIT OF HORMUZ","Iran claims five tankers ablaze",
  "IRGC says explosions hit crude carriers on an 'unauthorised route' Saturday; AP could not verify.",
  "A fifth of world oil transits Hormuz.","IRGC via IRNA · AP","CLAIM",CORAL),
]
hw=(988-3*10)/4; hy=190; hh=194
for i,(n,tag,head,deck,why,src,pilltxt,accent) in enumerate(heroes):
    x=18+i*(hw+10)
    rrect([x,hy,x+hw,hy+hh],7,WHITE,LINE,1)
    scene(n,x+5,hy+5,hw-10,48)
    num_circle(x+18,hy+18,n,13)
    yy=hy+57
    d.text((x+10,yy),tag,font=F(BOLD,9.5),fill=accent if accent!=MUSTARD else (170,125,20)); yy+=13
    yy=block(x+10,yy,head,F(BOLD,16.5),hw-20,18,NAVY,2)
    yy=block(x+10,yy+1,deck,F(SANS,11),hw-20,13,INK,4)
    wy=hy+hh-42
    d.line([x+10,wy-4,x+hw-10,wy-4],fill=LINE,width=1)
    d.text((x+10,wy),"WHY IT MATTERS  ",font=F(BOLD,8.5),fill=RED)
    wlen=tw("WHY IT MATTERS  ",F(BOLD,8.5))
    block(x+10+wlen,wy-1,why,F(SANS,9.5),hw-20-wlen,11,INK,2)
    fy=hy+hh-16
    d.text((x+10,fy),src,font=F(SANS,8.5),fill=GREY)
    pill(x+hw-8,fy-1,pilltxt,accent if accent!=MUSTARD else (170,125,20))

# ---------- SMALL PANELS ----------
small=[
 (5,"UAE · MOTOR RACING","Hadjar on pole for 58-lap finale","Maiden pole 1:23.956 Saturday; Antonelli +0.117. Lights out 13:00 UTC at Yas Marina.","F1 · Reuters","TODAY 13:00"),
 (6,"INDIA · LADAKH","Congress sweeps Ladakh councils","49 seats to BJP's 20 as 87 of 100 results declared; turnout was 71.85%.","Indian Express","COUNTING"),
 (7,"EUROPE · AZORES","Azores floods leave ~90 homeless","São Miguel flash floods Saturday injure 13; damage tops €2m as cleanup begins.","Al Jazeera","REPORTED"),
 (8,"RUSSIA · UKRAINE WAR","Ukraine drones hit Tver plant","Fire at Redkino site extinguished, no injuries, governor says; plant reported to make missile fuel.","Reuters","REPORTED"),
 (9,"SOUTH CHINA SEA","US rebukes China water-cannon clash","Coast guard fired on BRP Teresa Magbanua, closing to 80 yards off Ilocos Norte Saturday.","Reuters · PCG","REPORTED"),
 (10,"NORTHERN CYPRUS · VOTE","227,642 vote twice in one day","First joint parliamentary + local poll: 50 seats, 998 stations, 06:00–16:00 UTC.","Anadolu","TODAY"),
 (11,"UNITED STATES · MARKETS","Wall Street goes 23 hours tonight","Five exchanges start 23/5 trading 21:00 ET Sunday; one-hour nightly pause.","Reuters","SCHEDULED"),
 (12,"SWITZERLAND · CHESS","Gukesh must win Game 10","Sindarov leads 5.5–3.5; Gukesh has White at 14:00 UTC in Geneva, first to 7.5.","FIDE","TODAY 14:00"),
 (13,"QATAR · DIPLOMACY","Doha Forum closes Sunday","24th forum ends after drawing an expected 6,750 participants from 126 countries.","Doha Forum","TODAY"),
 (14,"AUSTRALIA · WEATHER","Inland bakes above 40C","Birdsville forecast 45C Sunday as severe heatwave grips mainland; cool change Monday.","ABC · BOM","OFFICIAL"),
]
sw=(988-4*9)/5; sh=127
for i,(n,tag,head,deck,src,pilltxt) in enumerate(small):
    row,col=divmod(i,5)
    x=18+col*(sw+9); y=392+row*(sh+7)
    rrect([x,y,x+sw,y+sh],6,WHITE,LINE,1)
    scene(n,x+4,y+4,sw-8,26)
    num_circle(x+15,y+15,n,11)
    yy=y+34
    d.text((x+8,yy),tag,font=F(BOLD,8.5),fill=TEAL); yy+=11
    yy=block(x+8,yy,head,F(BOLD,14),sw-16,15,NAVY,2)
    yy=block(x+8,yy+1,deck,F(SANS,10),sw-16,11.5,INK,3)
    fy=y+sh-15
    d.text((x+8,fy),src,font=F(SANS,8.5),fill=GREY)
    pill(x+sw-6,fy-1,pilltxt,NAVY)

# ---------- BOTTOM: MAP + ALSO ON ----------
by=659; bh=249
mx,mw=18,330
rrect([mx,by,mx+mw,by+bh],7,WHITE,LINE,1)
d.text((mx+10,by+7),"WHERE SUNDAY HAPPENED",font=F(BOLD,13),fill=NAVY)
d.text((mx+mw-104,by+9),"pins 1–14",font=F(SANS,9.5),fill=GREY)
mapx,mapy,mapw,maph=mx+8,by+28,mw-16,168
d.rectangle([mapx,mapy,mapx+mapw,mapy+maph],fill=SEA,outline=LINE)
def proj(lon,lat):
    # padded ranges so Alaska and the South American tip sit inside the box
    return (mapx+(lon+172)/354*mapw, mapy+(78-lat)/140*maph)
continents=[
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-70,62),(-65,50),(-70,44),(-74,40),(-76,35),(-81,31),(-81,26),(-84,30),(-90,29),(-97,26),(-97,22),(-94,18),(-87,15),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,54),(-150,60),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-48,-26),(-52,-33),(-58,-39),(-65,-45),(-68,-52),(-71,-54),(-74,-50),(-73,-40),(-71,-30),(-70,-20),(-75,-15),(-80,-5),(-80,1)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(30,31),(35,28),(38,22),(43,12),(51,12),(48,5),(42,-2),(40,-12),(36,-20),(33,-27),(26,-34),(19,-35),(15,-27),(12,-18),(13,-10),(9,-1),(9,4),(-8,5),(-13,8)],
 [(-9,43),(-9,37),(-2,37),(3,42),(8,44),(12,44),(18,40),(23,37),(28,41),(30,46),(28,50),(20,55),(18,56),(12,56),(8,57),(5,58),(5,60),(10,65),(18,69),(30,70),(45,68),(60,69),(80,73),(105,77),(130,72),(155,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,38),(122,38),(120,32),(122,28),(114,22),(108,15),(105,8),(100,6),(98,12),(94,17),(89,22),(86,20),(80,13),(77,8),(72,20),(66,25),(57,26),(52,26),(50,29),(48,30),(44,29),(42,20),(39,21),(35,28),(36,36),(30,36),(27,37),(22,37),(19,42),(12,44),(7,44),(3,43),(-2,44),(-9,44)],
 [(113,-22),(114,-28),(115,-34),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-27),(153,-22),(149,-20),(146,-19),(143,-15),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
]
for poly in continents:
    d.polygon([proj(lon,lat) for lon,lat in poly],fill=OLIVE,outline=(90,115,65))
for lon,lat in [(-28,38.6),(33.4,35.2),(34.4,31.5),(120.6,16.2),(8.2,46.8),(51.5,25.3),(54.4,24.4)]:
    px,py=proj(lon,lat); d.ellipse([px-4,py-3,px+4,py+3],fill=OLIVE,outline=(90,115,65))
pins={1:(34.4,31.5),2:(-15.5,13.4),3:(35.2,31.9),4:(56.8,26.8),5:(54.4,24.4),6:(77.6,34.2),
      7:(-28,38.6),8:(35.9,56.9),9:(120.6,16.2),10:(33.4,35.2),11:(-74,40.7),12:(8.2,46.8),
      13:(51.5,25.3),14:(139.4,-25.9)}
for n,(lon,lat) in pins.items():
    px,py=proj(lon,lat)
    print("pin",n,round(px),round(py),img.getpixel((int(px),int(py))))
    d.ellipse([px-7,py-7,px+7,py+7],fill=RED,outline=WHITE,width=1)
    f=F(BOLD,8 if n<10 else 7)
    d.text((px-tw(str(n),f)/2,py-5),str(n),font=f,fill=WHITE)
# inset sits over the South Atlantic / southern Africa so South America stays whole
ix,iy,iw,ih=mapx+124,mapy+maph-76,136,72
d.rectangle([ix,iy,ix+iw,iy+ih],fill=(250,246,232),outline=NAVY,width=2)
d.text((ix+6,iy+3),"LEVANT & GULF",font=F(BOLD,9),fill=NAVY)
d.polygon([(ix+7,iy+18),(ix+45,iy+14),(ix+67,iy+22),(ix+90,iy+30),(ix+110,iy+26),(ix+129,iy+34),
           (ix+126,iy+52),(ix+102,iy+66),(ix+60,iy+68),(ix+26,iy+58),(ix+10,iy+40)],fill=OLIVE,outline=(90,115,65))
d.ellipse([ix+19,iy+16,ix+34,iy+24],fill=OLIVE,outline=(90,115,65))
inset_pins={10:(ix+27,iy+20),1:(ix+29,iy+38),3:(ix+40,iy+34),13:(ix+96,iy+42),5:(ix+110,iy+38),4:(ix+121,iy+30)}
for n,(px,py) in inset_pins.items():
    d.ellipse([px-7,py-7,px+7,py+7],fill=RED,outline=WHITE,width=1)
    f=F(BOLD,8 if n<10 else 7)
    d.text((px-tw(str(n),f)/2,py-5),str(n),font=f,fill=WHITE)
d.text((mx+10,by+bh-46),"1 Gaza · 2 Gambia · 3 Israel · 4 Hormuz · 5 UAE",font=F(SANS,9.5),fill=INK)
d.text((mx+10,by+bh-32),"6 Ladakh · 7 Azores · 8 Tver · 9 S. China Sea · 10 Cyprus",font=F(SANS,9.5),fill=INK)
d.text((mx+10,by+bh-18),"11 Wall St · 12 Geneva · 13 Doha · 14 Birdsville",font=F(SANS,9.5),fill=INK)

ax=356; aw=650
rrect([ax,by,ax+aw,by+bh],7,WHITE,LINE,1)
d.text((ax+10,by+7),"ALSO ON SUNDAY 6 DECEMBER — 20 MORE",font=F(BOLD,13),fill=NAVY)
also=[
 "Valencia: Deriba, debutant Ngetich win marathon (race reports)",
 "Lebanon: Aoun urges calm after protest clashes (Reuters)",
 "Rome: Meloni set to meet Le Pen at Atreju (Reuters)",
 "Saudi: another Houthi drone downed heading for Riyadh (SPA)",
 "India: Modi joins police chiefs in Tirupati (PIB)",
 "Japan: BOJ plans rate rise to 1.5%, Kyodo says (Reuters)",
 "Australia: Meta blocked 1.536m under-16 accounts (Reuters)",
 "Senkaku: China expels Japanese fishing boat (Reuters)",
 "Narooma: surfer killed in shark attack (Reuters)",
 "New Zealand: Labour wins second recount (Reuters)",
 "DR Congo: fighting nears Uvira, fears grow (Al Jazeera)",
 "Singapore: StanChart digital banking still down (CNA)",
 "Bitcoin: $43,728 at 06:43 UTC, down 26% in a week (market data)",
 "Japan: M4.6 quake near Amami islands, no damage (USGS)",
 "Finland: Independence Day, 109 years since 1917 (Yle)",
 "Spain: Constitution Day marks 1978 referendum (Senate)",
 "Senegal: beach soccer AFCON final vs Morocco 18:30 GMT (CAF)",
 "Belfast: EURO 2028 qualifying draw 17:00 UTC (UEFA)",
 "London: Tottenham host Arsenal, derby 16:30 GMT (Premier League)",
 "Sudan: army vows to protect UN/aid sites after Nyala strike (Tribune)",
]
colw=(aw-30)/2
for i,item in enumerate(also):
    n=15+i; col,row=divmod(i,10)
    x=ax+10+col*(colw+10); y=by+30+row*21.5
    d.ellipse([x,y,x+17,y+17],fill=NAVY)
    f=F(BOLD,8.5); d.text((x+8.5-tw(str(n),f)/2,y+3),str(n),font=f,fill=WHITE)
    lead,rest=item.split(":",1)
    full=lead+":"+rest
    lines=wrap(full,F(SANS,10.5),colw-24)
    if len(lines)>1: print("also wrap",n,len(lines),full)
    lx=x+22
    if tw(lead+":",F(BOLD,10.5))+tw(rest,F(SANS,10.5))<=colw-24:
        d.text((lx,y+1),lead+":",font=F(BOLD,10.5),fill=NAVY)
        d.text((lx+tw(lead+":",F(BOLD,10.5)),y+1),rest,font=F(SANS,10.5),fill=INK)
    else:
        for li,ln in enumerate(lines[:2]):
            if li==0 and ln.startswith(lead+":"):
                d.text((lx,y+1),lead+":",font=F(BOLD,10.5),fill=NAVY)
                d.text((lx+tw(lead+":",F(BOLD,10.5)),y+1),ln[len(lead)+1:],font=F(SANS,10.5),fill=INK)
            else:
                d.text((lx,y+1+li*11),ln,font=F(SANS,10.5),fill=INK)

# ---------- DATE CHECK ----------
dy=912
rrect([18,dy,1006,dy+40],6,(253,240,238),RED,2)
d.text((28,dy+5),"DATE CHECK — 6 DEC 2026 ONLY:",font=F(BOLD,11),fill=RED)
dc="every item happened, was first reported, or is scheduled on Sunday. Left out as earlier news: Reko Diq mine attack (Sat) · Fort Hood execution (Sat) · Fujian tunnel fire, 26 dead (Fri) · US F-16 loss near Hormuz (Fri–Sat) · Henna UNESCO listing (3 Dec)."
block(28+tw("DATE CHECK — 6 DEC 2026 ONLY: ",F(BOLD,11)),dy+5,dc,F(SANS,10.5),1006-28-tw("DATE CHECK — 6 DEC 2026 ONLY: ",F(BOLD,11))-10,13,INK,3)

# ---------- FOOTER ----------
d.rectangle([0,956,W,H],fill=NAVY)
foot=("HOW SURE: CONFIRMED = two or more wires · REPORTED = one named outlet · CLAIM = one side, unverified · "
      "TODAY/SCHEDULED = set for Sunday. All drawings are original vector art made in code, not photographs. "
      "Sources named on each card. Midday edition, Sunday 6 December 2026, 10:30 UTC.")
block(18,966,foot,F(SANS,11),988,15,(232,238,248),3)

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out)
print("saved",out,img.size)
