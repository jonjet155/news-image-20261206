#!/usr/bin/env python3
"""Sunday 6 December 2026 - The World in One Day. Flat 2D vector, PIL+DejaVu."""
from PIL import Image, ImageDraw, ImageFont
import math, textwrap, os

W=H=1024
BG=(250,243,227); NAVY=(18,38,71); GOLD=(232,176,75); RED=(198,48,49)
TEAL=(31,122,122); MUST=(222,164,52); CORAL=(224,102,74); BEIGE=(238,220,190)
OLIVE=(126,150,84); SEA=(188,216,228); INK=(32,34,40); MUT=(105,100,92); WHITE=(255,253,247)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
SB=lambda s:F("DejaVuSans-Bold.ttf",s); S=lambda s:F("DejaVuSans.ttf",s)
RB=lambda s:F("DejaVuSerif-Bold.ttf",s); R=lambda s:F("DejaVuSerif.ttf",s)

img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def rr(box,r,fill=None,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def tw(t,f): return d.textlength(t,font=f)
def wrap(t,f,maxw):
    words=t.split(); lines=[]; cur=""
    for wd in words:
        trial=(cur+" "+wd).strip()
        if tw(trial,f)<=maxw or not cur: cur=trial
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=INK,anchor=None): d.text((x,y),t,font=f,fill=fill,anchor=anchor)
def para(x,y,t,f,maxw,lh,fill=INK,maxlines=9):
    for i,ln in enumerate(wrap(t,f,maxw)[:maxlines]): text(x,y+i*lh,ln,f,fill)
    return y+min(len(wrap(t,f,maxw)),maxlines)*lh

# ---------- masthead ----------
d.rectangle([0,0,W,100],fill=NAVY)
text(16,8,"THE WORLD IN ONE DAY \u00b7 ONE PICTURE",SB(11),GOLD)
t="35 STORIES \u00b7 11 REGIONS \u00b7 DATE-CHECKED"; text(W-16-tw(t,SB(11)),8,t,SB(11),GOLD)
text(16,24,"Sunday 6 December 2026",RB(40),WHITE)
text(16,72,"Iran claims five tankers ablaze in Hormuz \u00b7 Israel's coalition deadline \u00b7 Gambia counts its marbles",R(13),(214,224,240))
text(W-16,74,"No. 6 Dec",SB(11),GOLD,anchor="ra")

# region chips
chips=[("MIDDLE EAST",CORAL),("EUROPE",TEAL),("AFRICA",MUST),("ASIA",(90,130,180)),("OCEANIA",(110,160,90)),("AMERICAS",(150,100,170)),("GLOBAL",NAVY)]
x=12
for name,c in chips:
    w=tw(name,SB(9))+18; rr([x,103,x+w,118],7,fill=c); text(x+w/2,106,name,SB(9),WHITE,anchor="ma"); x+=w+7
text(W-12,105,"flat vector \u00b7 original drawings",S(9),MUT,anchor="ra")

# numbers
nums=[("5","tankers ablaze, Iran claims"),("48 of 61","seats Eisenkot holds"),("23 hrs","Wall St trading starts"),
      ("58 laps","Abu Dhabi finale"),("227,642","Northern Cyprus voters"),("~$43,300","Bitcoin early Sunday")]
text(12,121,"THE DAY IN NUMBERS",SB(10),RED)
bw=(W-24-5*6)/6
for i,(big,small) in enumerate(nums):
    x=12+i*(bw+6); rr([x,134,x+bw,162],6,fill=WHITE,outline=BEIGE,w=1)
    text(x+bw/2,135,big,RB(15),NAVY,anchor="ma")
    text(x+bw/2,154,small,S(6.5),MUT,anchor="ma")
# utc strip
d.rectangle([0,166,W,186],fill=NAVY)
text(12,169,"SUNDAY IN UTC",SB(10),GOLD)
text(118,170,"05:28 JST Amami quake \u00b7 13:00 F1 finale \u00b7 16:30 GMT north London derby \u00b7 21:00 ET Wall St opens \u00b7 midnight Eisenkot deadline \u00b7 night Gambia result due",S(10),WHITE)

# ---------- panels ----------
# tag, headline, deck, why, veracity, source, banner, color
P=[
("MIDDLE EAST \u00b7 HORMUZ","Iran says five oil tankers are on fire in Hormuz","The IRGC said five tankers exploded during ship-to-ship crude transfers on Saturday evening; AP could not verify it. Indian tanker Desh Viraat's 33 crew are safe.","A fifth of the world's oil moves through the strait.","CLAIM","IRGC via Al Jazeera, AP","5 TANKERS",CORAL),
("MIDDLE EAST \u00b7 ISRAEL","Eisenkot's deadline to form a government ends tonight","His bloc holds 48 of the 61 seats needed; six of Bennett's lawmakers broke away to deal with him directly. Mandate expires at midnight.","Failure lets the president pick another candidate.","SCHEDULED","Al Jazeera","48 / 61 SEATS",TEAL),
("AFRICA \u00b7 THE GAMBIA","Gambia counts its marbles: result due","Voters dropped marbles into candidate drums on Saturday; Barrow seeks a third term against Darboe and Bensouda. Final result expected Sunday night.","No run-off: most marbles wins outright.","SCHEDULED","AP, Reuters","MARBLES IN",MUST),
("EUROPE \u00b7 AZORES","Flash floods sweep cars through Azores streets","Torrential rain hit Sao Miguel Saturday: 13 lightly hurt, 102 incidents, cars swept down streets.","","REPORTED","SRPCBA via RTP/Lusa","102 INCIDENTS",(90,130,180)),
("MARKETS \u00b7 NEW YORK","Wall Street starts 23-hour trading tonight","Nasdaq, NYSE Arca, Cboe, MEMX, 24X open night session 9pm ET Sunday; NYSE stays put.","","SCHEDULED","Reuters","23 HOURS",NAVY),
("SPORT \u00b7 ABU DHABI","Formula 1 ends its 2026 season at Yas Marina","Hadjar starts from his first pole; Piastri fifth. The 58-lap finale starts 13:00 UTC under lights.","","SCHEDULED","FIA, Formula1.com","58 LAPS",RED),
("ASIA \u00b7 JAPAN","M4.6 quake near Amami islands at 05:28","The 74km-deep quake struck NNE of Tatsugo early Sunday JST; no damage reported.","","CONFIRMED","USGS","M4.6",(150,100,170)),
("ASIA \u00b7 INDIA","Modi addresses India's police chiefs in Tirupati","The PM joins the final day of the 61st conference of police chiefs at IISER Tirupati on Sunday.","","SCHEDULED","PIB","61ST CONF.",CORAL),
("SPORT \u00b7 GENEVA","Game 10 of the world chess title match","Challenger Sindarov leads champion Gukesh 5.5-3.5; first to 7.5 points takes the crown.","","SCHEDULED","FIDE","5.5 - 3.5",TEAL),
("OCEANIA \u00b7 AUSTRALIA","Australia bakes above 40C","Sunday heat tops 40C in parts of the country, with Birdsville forecast 46C; Tasmanian crews battle east-coast fires.","","CONFIRMED","ABC News","46C",MUST),
("MIDDLE EAST \u00b7 BEIRUT","Hezbollah vows more protests in Beirut","Chief Qassem vowed Saturday to escalate after four days of blockades over the explosives case.","","REPORTED","Reuters","4 DAYS",CORAL),
("DIPLOMACY \u00b7 DOHA","Doha Forum wraps up on US-Iran mediation","24th forum closes Sunday; Qatar says US-Iran terms still go via mediators, incl. Oman, Pakistan.","","SCHEDULED","Al Jazeera, QNA","24TH FORUM",TEAL),
("EUROPE \u00b7 CYPRUS","Northern Cyprus votes for parliament","227,642 voters choose a 50-seat parliament and local officials same day, a first.","","SCHEDULED","CNA via Anadolu","227,642",(90,130,180)),
]

def illus(i,x,y,w,h,c,clean=False):
    # sky band + shared scenery behind every scene; clean (small panels) = pale, quiet backdrop
    rr([x,y,x+w,y+h],5,fill=(233,240,242) if clean else (226,236,240))
    cx,cy=x+w/2,y+h/2
    if not clean:
        d.ellipse([x+8,y+3,x+30,y+12],fill=WHITE); d.ellipse([x+20,y+1,x+44,y+11],fill=WHITE)
        d.ellipse([x+w-46,y+2,x+w-22,y+11],fill=WHITE); d.ellipse([x+w-34,y+4,x+w-12,y+13],fill=WHITE)
    if i in (4,5,6,10,12):  # city skyline
        if clean:  # three low pale blocks, no lit windows
            for k,bh_ in enumerate((10,14,9)):
                bx=x+10+k*(w-20)/3
                d.rectangle([bx,y+h-5-bh_,bx+(w-20)/3-14,y+h-5],fill=(214,226,232))
        else:
            for k,bh_ in enumerate((16,24,13,20,15)):
                bx=x+6+k*(w-12)/5
                d.rectangle([bx,y+h-6-bh_,bx+(w-12)/5-4,y+h-6],fill=(196,210,220))
                for r_ in range(2): d.rectangle([bx+4,y+h-4-bh_+r_*7,bx+9,y+h-1-bh_+r_*7],fill=GOLD)
    elif clean:  # one pale hill, no trees
        d.ellipse([x-30,y+h-16,x+w+30,y+h+16],fill=(214,228,196))
    else:  # rolling hills
        d.ellipse([x-30,y+h-22,x+w*0.45,y+h+14],fill=(198,216,178))
        d.ellipse([x+w*0.55,y+h-20,x+w+30,y+h+14],fill=(182,205,162))
    d.rectangle([x,y+h-5,x+w,y+h],fill=(196,214,178) if clean else (168,192,150))
    if not clean:
        for tx in (x+12,x+w-16):  # trees at both edges
            d.rectangle([tx-1,y+h-13,tx+1,y+h-5],fill=(120,84,50))
            d.ellipse([tx-7,y+h-24,tx+7,y+h-11],fill=OLIVE)
    if i==0: # tanker: hull, deck pipes, superstructure, fire, smoke, sea
        d.rectangle([x,y+h-11,x+w,y+h],fill=(90,150,190))
        for k in range(9): d.arc([x+8+k*(w-16)/9,y+h-10,x+30+k*(w-16)/9,y+h-2],0,180,fill=WHITE,width=2)
        d.polygon([(x+16,y+h-10),(x+w-14,y+h-10),(x+w-30,y+h-24),(x+40,y+h-24)],fill=NAVY)
        d.rectangle([x+40,y+h-27,x+w-58,y+h-24],fill=RED)  # deck line
        for k in range(4): d.rectangle([x+58+k*34,y+h-31,x+66+k*34,y+h-24],fill=MUST,outline=INK)  # deck fittings
        d.rectangle([x+w-56,y+h-42,x+w-34,y+h-24],fill=WHITE,outline=INK)  # superstructure
        for r_ in range(3):
            for k in range(2): d.rectangle([x+w-52+k*10,y+h-39+r_*6,x+w-46+k*10,y+h-35+r_*6],fill=(90,150,190))
        d.rectangle([x+w-50,y+h-48,x+w-42,y+h-42],fill=RED)  # funnel
        d.polygon([(x+40,y+h-24),(x+52,y+h-36),(x+64,y+h-24)],fill=NAVY)  # bow
        for k in range(3):
            fx=x+w*0.30+k*w*0.14
            d.polygon([(fx,y+h-25),(fx+10,y+h-47),(fx+20,y+h-25)],fill=CORAL)
            d.polygon([(fx+5,y+h-25),(fx+10,y+h-38),(fx+15,y+h-25)],fill=GOLD)
            for s_ in range(3): d.ellipse([fx+2+s_*7,y+1+s_*3,fx+15+s_*7,y+10+s_*3],fill=(120,120,125))
    elif i==1: # parliament: pediment, columns, steps, 48-vs-61 seat rows + bar
        d.polygon([(cx-86,y+13),(cx+86,y+13),(cx,y+1)],fill=c,outline=INK)
        d.ellipse([cx-5,y+5,cx+5,y+13],fill=GOLD,outline=INK)
        d.rectangle([cx-86,y+13,cx+86,y+17],fill=BEIGE,outline=INK)
        for k in range(7): d.rectangle([cx-78+k*24,y+17,cx-68+k*24,y+h-19],fill=WHITE,outline=c)
        d.rectangle([cx-92,y+h-19,cx+92,y+h-15],fill=BEIGE,outline=INK)
        d.rectangle([cx-100,y+h-15,cx+100,y+h-12],fill=(214,196,164),outline=INK)
        for px_ in (x+34,x+w-38):  # people flanking the steps
            d.ellipse([px_-4,y+h-24,px_+4,y+h-16],fill=(240,200,160),outline=INK)
            d.polygon([(px_-6,y+h-5),(px_+6,y+h-5),(px_+3,y+h-16),(px_-3,y+h-16)],fill=NAVY)
        # seat dots: 48 filled red of 61, two rows above the bar
        for k in range(61):
            sx=x+18+(k%31)*(w-36)/30; sy=y+h-12+(k//31)*5
            d.ellipse([sx-2.2,sy,sx+2.2,sy+4.4],fill=RED if k<48 else (205,200,190),outline=INK)
        d.rectangle([x+16,y+h-2,x+w-16,y+h],fill=BEIGE)
        d.rectangle([x+16,y+h-2,x+16+(w-32)*48/61,y+h],fill=RED)
    elif i==2: # five coloured drums, falling marbles, voter queue
        cols=[RED,TEAL,MUST,(150,100,170),CORAL]
        for k in range(5):
            dx=x+w*(0.14+0.18*k)
            d.rectangle([dx-20,y+18,dx+20,y+h-5],fill=cols[k],outline=INK)
            d.ellipse([dx-20,y+12,dx+20,y+25],fill=WHITE,outline=INK)
            d.rectangle([dx-20,y+27,dx+20,y+31],fill=WHITE)
            for j in range(4): d.ellipse([dx-14+j*8,y+15,dx-8+j*8,y+21],fill=cols[(k+j)%5])
            d.ellipse([dx-3,y+2+(k%2)*4,dx+3,y+8+(k%2)*4],fill=cols[k],outline=INK)  # marble dropping in
            d.line([dx,y+9+(k%2)*4,dx,y+13],fill=MUT,width=1)
        for px_ in (x+16,x+w-18):  # voters
            d.ellipse([px_-4,y+h-22,px_+4,y+h-14],fill=(240,200,160),outline=INK)
            d.polygon([(px_-6,y+h-4),(px_+6,y+h-4),(px_+3,y+h-14),(px_-3,y+h-14)],fill=TEAL if px_<cx else CORAL)
    elif i==3: # house + water
        d.rectangle([cx-30,y+(12 if clean else 16),cx+30,y+h-(8 if clean else 14)],fill=WHITE,outline=INK)
        d.polygon([(cx-38,y+(14 if clean else 18)),(cx+38,y+(14 if clean else 18)),(cx,y+(0 if clean else 2))],fill=CORAL)
        if clean: d.rectangle([cx-6,y+h-18,cx+6,y+h-8],fill=TEAL)  # door
        for k in range(3):
            yy=y+h-16+k*5
            d.arc([x+8,yy-6,x+70,yy+6],0,180,fill=(70,130,190),width=3)
            d.arc([x+w-78,yy-6,x+w-8,yy+6],0,180,fill=(70,130,190),width=3)
        d.rectangle([cx+38,y+h-22,cx+66,y+h-12],fill=RED)  # car
        d.ellipse([cx+43,y+h-14,cx+50,y+h-7],fill=INK); d.ellipse([cx+56,y+h-14,cx+63,y+h-7],fill=INK)
        for k in range(7): d.line([x+18+k*22,y+2,x+14+k*22,y+10],fill=(70,130,190),width=2)  # rain
        d.rectangle([x,y+h-9,x+w,y+h-5],fill=(90,150,190))  # floodwater
    elif i==4: # exchange + clock
        d.rectangle([cx-52,y+(6 if clean else 12),cx+20,y+h-6],fill=WHITE,outline=NAVY)
        for r in range(3):
            for k in range(4): d.rectangle([cx-46+k*16,y+(10 if clean else 18)+r*(8 if clean else 11),cx-36+k*16,y+(15 if clean else 25)+r*(8 if clean else 11)],fill=GOLD)
        if clean:  # smaller clock that fits the short band, left of the banner
            d.ellipse([cx+26,y+3,cx+54,y+31],fill=WHITE,outline=NAVY,width=3)
            d.line([cx+40,y+17,cx+40,y+8],fill=RED,width=3); d.line([cx+40,y+17,cx+48,y+21],fill=NAVY,width=3)
        else:
            d.ellipse([cx+24,y+8,cx+62,y+46],fill=WHITE,outline=NAVY,width=3)
            d.line([cx+43,y+27,cx+43,y+15],fill=RED,width=3); d.line([cx+43,y+27,cx+53,y+32],fill=NAVY,width=3)
        d.ellipse([x+10,y+3,x+24,y+17],fill=GOLD)  # moon: night session
        d.ellipse([x+16,y+2,x+29,y+16],fill=(233,240,242) if clean else (226,236,240))
        for px_ in (x+26,x+w-24):
            d.ellipse([px_-3,y+h-15,px_+3,y+h-9],fill=(240,200,160),outline=INK)
            d.polygon([(px_-5,y+h-3),(px_+5,y+h-3),(px_+2,y+h-9),(px_-2,y+h-9)],fill=NAVY)
    elif i==5: # F1 car + flag
        d.polygon([(x+14,y+h-16),(x+44,y+h-16),(x+58,y+h-28),(x+92,y+h-28),(x+104,y+h-16),(x+w-16,y+h-16),(x+w-24,y+h-8),(x+22,y+h-8)],fill=RED)
        for wx in (x+38,x+w-44): d.ellipse([wx-11,y+h-20,wx+11,y+h-2],fill=INK); d.ellipse([wx-4,y+h-14,wx+4,y+h-7],fill=WHITE)
        for r in range(3):
            for k in range(5): d.rectangle([x+w-62+k*10,y+4+r*8,x+w-52+k*10,y+12+r*8],fill=INK if (r+k)%2 else WHITE)
        d.rectangle([x,y+h-5,x+w,y+h],fill=(70,70,75))  # track
        for k in range(6): d.rectangle([x+8+k*28,y+h-3,x+20+k*28,y+h-1],fill=WHITE)
        for k in range(8): d.ellipse([x+14+k*20,y+4,x+19+k*20,y+9],fill=[RED,TEAL,MUST,CORAL][k%4])  # crowd dots
    elif i==6: # building shake + waves
        d.rectangle([cx-24,y+(3 if clean else 8),cx+24,y+h-(5 if clean else 8)],fill=WHITE,outline=INK)
        for r in range(3):
            for k in range(3): d.rectangle([cx-17+k*13,y+(7 if clean else 14)+r*(8 if clean else 11),cx-9+k*13,y+(12 if clean else 21)+r*(8 if clean else 11)],fill=GOLD)
        for rr_ in (16,26,36): d.arc([cx-rr_-38,cy-rr_,cx-38+rr_,cy+rr_],90,270,fill=RED,width=3)
        d.line([cx+34,y+8,cx+44,y+22,cx+34,y+34],fill=RED,width=3)
        d.polygon([(x+8,y+h-5),(x+34,y+h-5),(x+21,y+h-20)],fill=OLIVE)  # island hill
        d.rectangle([x,y+h-6,x+w,y+h-3],fill=(90,150,190))  # sea
    elif i==7: # stage + mic
        d.rectangle([x+14,y+h-12,x+w-14,y+h-5],fill=NAVY)
        if clean:  # head + torso both fit the short band
            d.ellipse([cx-9,y+1,cx+9,y+19],fill=(240,200,160),outline=INK)
            d.polygon([(cx-16,y+h-5),(cx+16,y+h-5),(cx+9,y+19),(cx-9,y+19)],fill=c)
            d.line([cx+24,y+h-12,cx+19,y+14],fill=INK,width=3); d.ellipse([cx+13,y+5,cx+25,y+17],fill=INK)
        else:
            d.ellipse([cx-11,y+6,cx+11,y+28],fill=(240,200,160),outline=INK)
            d.polygon([(cx-18,y+h-12),(cx+18,y+h-12),(cx+10,y+28),(cx-10,y+28)],fill=c)
            d.line([cx+26,y+h-12,cx+20,y+20],fill=INK,width=3); d.ellipse([cx+14,y+10,cx+27,y+23],fill=INK)
        for k in range(6):  # audience heads
            px_=x+22+k*(w-44)/5; d.ellipse([px_-4,y+h-10,px_+4,y+h-2],fill=(240,200,160),outline=INK)
        d.rectangle([x+12,y+4,x+40,y+16],fill=TEAL); d.rectangle([x+w-40,y+4,x+w-12,y+16],fill=CORAL)  # banners
    elif i==8: # chess
        s=min(h-8,44); ox=cx-s/2; oy=y+4
        for r in range(6):
            for k in range(6): d.rectangle([ox+k*s/6,oy+r*s/6,ox+(k+1)*s/6,oy+(r+1)*s/6],fill=INK if (r+k)%2 else WHITE)
        text(cx-44,cy-10,"\u265e",S(26),NAVY); text(cx+22,cy-10,"\u265c",S(26),RED)
        for px_ in (x+20,x+w-22):  # players at the board
            d.ellipse([px_-4,y+8,px_+4,y+16],fill=(240,200,160),outline=INK)
            d.polygon([(px_-6,y+h-4),(px_+6,y+h-4),(px_+3,y+16),(px_-3,y+16)],fill=TEAL if px_<cx else RED)
    elif i==9: # sun + thermometer
        if clean:  # whole sun + thermometer inside the short band
            d.ellipse([cx-44,y+4,cx-16,y+32],fill=GOLD,outline=CORAL,width=3)
            for a in range(8):
                ang=a*math.pi/4; d.line([cx-30+17*math.cos(ang),y+18+17*math.sin(ang),cx-30+22*math.cos(ang),y+18+22*math.sin(ang)],fill=CORAL,width=3)
            d.rounded_rectangle([cx+24,y+2,cx+36,y+h-12],radius=6,fill=WHITE,outline=INK)
            d.rectangle([cx+28,y+9,cx+32,y+h-13],fill=RED); d.ellipse([cx+21,y+h-19,cx+39,y+h-1],fill=RED)
        else:
            d.ellipse([cx-46,y+6,cx-6,y+46],fill=GOLD,outline=CORAL,width=3)
            for a in range(8):
                ang=a*math.pi/4; d.line([cx-26+26*math.cos(ang),y+26+26*math.sin(ang),cx-26+34*math.cos(ang),y+26+34*math.sin(ang)],fill=CORAL,width=3)
            d.rounded_rectangle([cx+24,y+4,cx+38,y+h-14],radius=7,fill=WHITE,outline=INK)
            d.rectangle([cx+28,y+14,cx+34,y+h-16],fill=RED); d.ellipse([cx+20,y+h-22,cx+42,y+h-2],fill=RED)
        d.rectangle([x,y+h-7,x+w,y+h],fill=(226,178,110))  # parched ground
        for k in range(3):
            fx=x+w-30+k*9; d.polygon([(fx,y+h-6),(fx+4,y+h-18),(fx+8,y+h-6)],fill=CORAL)  # bushfire flames
        d.polygon([(x+14,y+h-6),(x+30,y+h-6),(x+22,y+h-16)],fill=OLIVE)  # scrub
    elif i==10: # road + barricade
        d.polygon([(cx-14,y+4),(cx+14,y+4),(cx+52,y+h),(cx-52,y+h)],fill=(90,90,95))
        d.line([cx,y+8,cx,y+h-4],fill=GOLD,width=3)
        for k in range(4): d.rectangle([x+16+k*((w-32)/4),cy-4,x+16+(k+1)*((w-32)/4),cy+8],fill=RED if k%2 else WHITE,outline=INK)
        for px_ in (x+28,cx-30,cx+30,x+w-28):  # protesters with placards
            d.ellipse([px_-3,y+h-16,px_+3,y+h-10],fill=(240,200,160),outline=INK)
            d.polygon([(px_-5,y+h-3),(px_+5,y+h-3),(px_+2,y+h-10),(px_-2,y+h-10)],fill=NAVY)
            d.rectangle([px_-7,y+3,px_+7,y+11],fill=WHITE,outline=RED)
    elif i==11: # dome + forum table
        d.pieslice([cx-44,y+2,cx+44,y+(42 if clean else 58)],180,360,fill=TEAL)
        d.rectangle([cx-44,y+(20 if clean else 30),cx+44,y+(25 if clean else 36)],fill=NAVY)
        d.ellipse([cx-52,y+h-20,cx+52,y+h-4],fill=BEIGE,outline=INK)
        for k in range(5): d.ellipse([cx-40+k*18,y+h-26,cx-30+k*18,y+h-16],fill=CORAL)
        for k,fc in enumerate((RED,TEAL,MUST)):  # flags
            fx=x+22+k*14; d.line([fx,y+h-4,fx,y+8],fill=INK,width=2); d.polygon([(fx,y+8),(fx+11,y+11),(fx,y+14)],fill=fc)
            fx=x+w-22-k*14; d.line([fx,y+h-4,fx,y+8],fill=INK,width=2); d.polygon([(fx,y+8),(fx-11,y+11),(fx,y+14)],fill=fc)
    else: # ballot box
        d.rectangle([cx-42,y+18,cx+42,y+h-4],fill=WHITE,outline=NAVY,width=2)
        d.rectangle([cx-26,y+24,cx+26,y+29],fill=INK)
        d.rectangle([cx-18,y+2,cx+18,y+26],fill=BEIGE,outline=INK)
        text(cx,y+5,"\u2713",SB(16),RED,anchor="ma")
        for px_ in (x+24,x+w-26):  # voters queueing
            d.ellipse([px_-4,y+10,px_+4,y+18],fill=(240,200,160),outline=INK)
            d.polygon([(px_-6,y+h-4),(px_+6,y+h-4),(px_+3,y+18),(px_-3,y+18)],fill=TEAL if px_<cx else CORAL)
            d.rectangle([px_+5,y+16,px_+13,y+22],fill=WHITE,outline=INK)

def card(i,x,y,w,h,hero=False):
    global d
    tag,head,deck,why,ver,src,banner,c=P[i]
    rr([x,y,x+w,y+h],7,fill=WHITE,outline=(216,202,175),w=1)
    d.rectangle([x,y,x+w,y+4],fill=c)
    # number circle
    d.ellipse([x+6,y+4,x+27,y+25],fill=RED); text(x+16.5,y+7,str(i+1),SB(11),WHITE,anchor="ma")
    text(x+32,y+10,tag,SB(8 if hero else 7.5),c)
    ih=50 if hero else 32; iy=27 if hero else 25
    # clip illustration to its band so shapes never spill onto the headline
    tmp=Image.new("RGB",(int(w-14),ih),(226,236,240)); real=d; d=ImageDraw.Draw(tmp)
    illus(i,0,0,w-14,ih,c,clean=not hero); d=real; img.paste(tmp,(int(x+7),int(y+iy)))
    # banner
    by=y+iy+ih-13; bw2=tw(banner,SB(9))+14
    rr([x+w-7-bw2,by,x+w-7,by+14],3,fill=NAVY); text(x+w-7-bw2/2,by+2,banner,SB(9),GOLD,anchor="ma")
    ty=y+iy+ih+2
    hf=RB(13.5 if hero else 10.5)
    hl=wrap(head,hf,w-14)[:2]
    for j,ln in enumerate(hl): text(x+7,ty+j*(14.5 if hero else 12),ln,hf,INK)
    ty+=len(hl)*(14.5 if hero else 12)+1
    df=S(9.5)
    dl=wrap(deck,df,w-14)
    maxd=3 if hero or len(hl)>1 else 4
    for j,ln in enumerate(dl[:maxd]): text(x+7,ty+j*(11 if hero else 11.5),ln,df,(42,42,46))
    ty+=min(len(dl),maxd)*(11 if hero else 11.5)+2
    if hero and why:
        text(x+7,ty,"WHY IT MATTERS:",SB(7.5),RED)
        wl=wrap(why,S(8.5),w-14-88)
        for j,ln in enumerate(wl[:2]): text(x+95,ty+j*10,ln,S(8.5),INK)
        ty+=max(1,len(wl[:2]))*10+2
    # veracity + source pinned bottom
    vf=SB(7.5); vw=tw(ver,vf)+10
    rr([x+7,y+h-16,x+7+vw,y+h-4],3,fill=c); text(x+7+vw/2,y+h-14,ver,vf,WHITE,anchor="ma")
    text(x+12+vw,y+h-14,src,S(8),(84,80,74))

# hero row
hy=190; hh=172; hw=(W-24-12)/3
for i in range(3): card(i,12+i*(hw+6),hy,hw,hh,True)
# grid 2x5
gy=366; gh=138; gw=(W-24-24)/5
for r in range(2):
    for k in range(5):
        i=3+r*5+k; card(i,12+k*(gw+6),gy+r*(gh+6),gw,gh,False)

# ---------- bottom: map + also ----------
by=652; bh=258
# map
mx,my,mw=12,by,306
rr([mx,my,mx+mw,my+bh],7,fill=SEA,outline=(160,190,205))
text(mx+8,my+5,"WHERE IT HAPPENED",SB(11),NAVY)
text(mx+8,my+19,"pins 1-13 are the drawn scenes",S(8),MUT)
# map area
ax,ay,aw,ah=mx+8,my+34,mw-16,bh-42
def proj(lon,lat): return (ax+(lon+170)/340*aw, ay+(72-lat)/130*ah)
continents=[
# North America (Alaska-Canada-USA-Mexico-Central America)
[(-168,66),(-158,71),(-140,70),(-128,70),(-115,68),(-105,68),(-95,69),(-88,66),(-85,62),(-82,60),(-78,62),(-70,58),(-60,52),(-65,45),(-70,42),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,16),(-83,9),(-78,8),(-83,10),(-88,13),(-92,15),(-97,16),(-102,18),(-105,20),(-110,23),(-114,29),(-117,33),(-122,37),(-124,44),(-127,50),(-133,56),(-145,60),(-155,59),(-162,61)],
[(-58,64),(-52,70),(-45,76),(-32,80),(-22,76),(-28,70),(-40,62),(-50,60)],  # Greenland
# South America
[(-78,8),(-72,12),(-64,10),(-55,6),(-50,0),(-44,-3),(-35,-8),(-37,-13),(-39,-18),(-40,-23),(-48,-27),(-52,-33),(-58,-39),(-62,-41),(-65,-46),(-67,-52),(-69,-55),(-71,-54),(-74,-48),(-73,-40),(-72,-32),(-70,-22),(-70,-18),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
# Africa
[(-6,35),(3,37),(10,37),(11,34),(20,32),(30,31),(32,31),(34,28),(38,22),(40,15),(43,12),(51,12),(48,5),(42,-2),(40,-10),(39,-18),(36,-24),(33,-28),(27,-34),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-4),(9,4),(4,6),(-3,5),(-8,5),(-13,8),(-17,15),(-16,20),(-13,27),(-10,30)],
[(44,-16),(49,-14),(50,-20),(47,-25),(45,-25),(44,-20)],  # Madagascar
# Europe
[(-9,37),(-9,43),(-2,49),(0,50),(3,53),(7,54),(8,57),(12,56),(18,56),(21,59),(24,65),(25,71),(32,70),(40,67),(45,66),(40,60),(38,52),(35,48),(32,46),(28,45),(23,40),(23,36),(20,40),(18,40),(16,38),(15,40),(13,42),(10,44),(7,44),(3,43),(3,39),(-2,37)],
[(-5,50),(-3,53),(-5,56),(-3,58),(-1,55),(1,52),(1,51)],  # Britain
# Asia (Turkey-Levant-Arabia-Gulf-Iran-India-SE Asia-China-Siberia)
[(26,38),(30,36),(36,36),(35.3,34),(35,32),(34,31),(34,28),(38,24),(39,21),(43,12),(45,12),(52,15),(55,17),(59,22),(57,26),(52,26),(52,25),(51,24.5),(50.5,26),(50,27),(48,29),(50,30),(54,27),(57,27),(61,25),(66,25),(68,23),(72,20),(73,16),(76,10),(77,8),(80,13),(80,16),(86,20),(89,22),(92,16),(98,10),(100,6),(103,2),(104,8),(107,12),(109,15),(106,20),(110,20),(114,23),(118,25),(122,31),(120,35),(122,38),(126,40),(127,35),(129,38),(130,42),(135,45),(140,50),(142,54),(150,60),(158,52),(162,60),(170,66),(178,66),(170,70),(150,71),(130,72),(110,74),(95,76),(80,73),(65,69),(50,68),(45,66),(42,58),(38,52),(35,48),(33,44),(30,41)],
# Australia + Tasmania
[(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
[(145,-41),(148,-41),(147,-44),(145,-43)],
[(167,-45),(172,-41),(174,-37),(176,-38),(174,-42),(169,-47)],  # New Zealand
[(95,5),(100,0),(104,-3),(102,-4),(97,2)],  # Sumatra
[(109,1),(113,4),(118,2),(117,-3),(111,-3)],  # Borneo
[(105,-6),(114,-7),(114,-9),(106,-8)],  # Java
[(131,-1),(138,-2),(146,-6),(150,-9),(142,-8),(133,-4)],  # New Guinea
]
for poly in continents:
    d.polygon([proj(lon,lat) for lon,lat in poly],fill=OLIVE,outline=(90,115,60))
# small islands: Cyprus, Japan chain + Amami, Azores (green island under pin 4)
for lon,lat,rx,ry in [(33.4,35.2,4,2.5),(142,43,5,4),(141,40,4,5),(139,37,4,4),(136,35,5,3),(132,34,4,3),(130.5,32.5,3.5,3),(130,29.3,9,5),(-25.6,37.7,10,5.5)]:
    ix,iy=proj(lon,lat); d.ellipse([ix-rx,iy-ry,ix+rx,iy+ry],fill=OLIVE,outline=(90,115,60))
for lab,lon,lat in [("N AMERICA",-102,52),("S AMERICA",-62,-18),("AFRICA",18,4),("EUROPE",18,59),("ASIA",92,52),("AUSTRALIA",129,-33)]:
    lx,ly=proj(lon,lat); text(lx,ly,lab,SB(6.5),(70,92,48),anchor="ma")
pins=[(56.5,26.5),(35.2,31.8),(-16.6,13.45),(-25.6,37.7),(-74,40.7),(54.6,24.5),(130,29.3),(79.4,13.6),(6.2,46.2),(139.4,-25.9),(35.5,33.9),(51.5,25.3),(33.4,35.2)]
# centre dot stays at the true location; only the number label is offset (leader line)
label_off={0:(17,-15),1:(-14,-10),5:(10,22),8:(-14,-12),10:(15,-16),11:(0,17),12:(-8,-20)}
for i,(lon,lat) in enumerate(pins):
    px,py=proj(lon,lat); dx,dy=label_off.get(i,(0,0)); lx,ly=px+dx,py+dy
    if dx or dy:
        d.line([px,py,lx,ly],fill=RED,width=1)
        d.ellipse([px-3,py-3,px+3,py+3],fill=RED,outline=WHITE,width=1)  # true centre dot
    d.ellipse([lx-7.5,ly-7.5,lx+7.5,ly+7.5],fill=RED,outline=WHITE,width=2)
    text(lx,ly-5,str(i+1),SB(8 if i<9 else 6.5),WHITE,anchor="ma")
# subtitle redrawn over the Greenland polygon so it stays fully legible
d.rectangle([mx+6,my+18,mx+158,my+30],fill=SEA)
text(mx+8,my+19,"pins 1-13 are the drawn scenes",S(8),MUT)

# also on
ox=mx+mw+8; ow=W-12-ox
rr([ox,by,ox+ow,by+bh],7,fill=WHITE,outline=(216,202,175))
text(ox+8,by+5,"ALSO ON SUNDAY \u2014 22 MORE STORIES",SB(11),NAVY)
also=[
("14","Gaza","seven wounded by Israeli fire Saturday despite ceasefire","Anadolu"),
("15","Sudan","army vows to protect UN/aid sites after Nyala strike","Sudan Tribune"),
("16","Nigeria","at least 30 killed in Plateau village attacks","Reuters"),
("17","Finland","marks 109 years of independence","Helsinki Times"),
("18","Spain","Constitution Day, 48 years since 1978 vote","El Constitucional"),
("19","Venezuela","Machado convoy pelted en route to basilica, unhurt","Reuters"),
("20","US","Mangione apologises, asks for 25 years","Reuters"),
("21","Cambodia","Golden Dragon, biggest China drill, runs to 9 Dec","SCMP"),
("22","Tasmania","crews battle east-coast fires, ~18,900 ha","ABC"),
("23","W. Australia","AI cameras trial to spot bushfire smoke","ABC"),
("24","Australia","Albanese vows to fight 2028 election","AAP"),
("25","Singapore","StanChart online banking still down Sunday morning","CNA"),
("26","Doha","Malaysia, Qatar step up defence ties","FMT"),
("27","Ladakh","hill-council votes counted Sunday","reports"),
("28","Mumbai","India marks 70 years since Ambedkar's death","BMC"),
("29","Bitcoin","near $43,300 early Sunday after weekly slide","market data"),
("30","Atlanta","Georgia beats Texas 34-17 for third straight SEC title","AP"),
("31","Houston","Canada beats Jamaica 3-1 in Concacaf W final","AP"),
("32","London","Spurs host Arsenal, north London derby 16:30 GMT","Premier League"),
("33","York","Trump meets Wu Yize in UK snooker final","BBC"),
("34","Stockholm","19 light works for Nobel's 125th year","Nobel Museum"),
("35","Britain","45,000 apprenticeships a year pledged from 2030","GOV.UK"),
]
colw=(ow-16-8)/2
for col in range(2):
    x=ox+8+col*(colw+8); y=by+25
    for n,place,head,src in also[col*11:(col+1)*11]:
        text(x,y,n,SB(9),RED)
        # flowing wrap at 9px: bold place, regular headline, smaller source
        toks=[(place+":",SB(9),INK)]+[(wd,S(9),(38,38,42)) for wd in head.split()]+[(wd,S(8),(84,80,74)) for wd in f"({src})".split()]
        cx_=x+21
        for wd,f,fill in toks:
            ww=tw(wd+" ",f)
            if cx_+ww>x+colw and cx_>x+21: y+=13; cx_=x+21
            text(cx_,y,wd,f,fill); cx_+=ww
        y+=16

# date check
dy=914
rr([12,dy,W-12,dy+46],7,fill=(253,238,236),outline=RED,w=2)
text(20,dy+5,"DATE CHECK",SB(11),RED)
para(20,dy+20,"Big stories of 4-5 Dec, NOT Sunday news, so left out: Fort Hood firing-squad execution (Sat) \u00b7 Reko Diq mine attack (Sat) \u00b7 US F-16 lost near Hormuz (Fri-Sat) \u00b7 Fujian tunnel fire, 26 dead (Fri) \u00b7 Waltz named press secretary (Fri) \u00b7 Henna UNESCO listing (3 Dec) \u00b7 SpaceX OneWeb launch moved to 7 Dec.",S(9.5),W-40,12,INK,3)

# footer (slim: no empty navy band)
fy=964
d.rectangle([0,fy,W,H],fill=NAVY)
para(14,fy+5,"Every story above happened, was first reported, or is scheduled for Sunday 6 December 2026 (any time zone). Tags: CONFIRMED two or more outlets \u00b7 REPORTED one outlet \u00b7 CLAIM one side, unverified \u00b7 SCHEDULED set for today. Sources on each card. Original drawings.",S(9.5),W-28,11.5,WHITE,3)
text(14,H-20,"THE WORLD IN ONE DAY \u00b7 Sunday 6 December 2026 \u00b7 35 stories",SB(10),GOLD)
text(W-14,H-20,"drawn in code \u00b7 PIL + DejaVu",S(9),(190,205,225),anchor="ra")

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size,os.path.getsize(out))
