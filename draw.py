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
    w=tw(name,SB(9))+18; rr([x,106,x+w,122],8,fill=c); text(x+w/2,109,name,SB(9),WHITE,anchor="ma"); x+=w+7
text(W-12,108,"flat vector \u00b7 original drawings",S(9),MUT,anchor="ra")

# numbers
nums=[("5","tankers ablaze, Iran claims"),("48 of 61","seats Eisenkot holds"),("23 hrs","Wall St trading starts"),
      ("58 laps","Abu Dhabi finale"),("227,642","Northern Cyprus voters"),("~$43,300","Bitcoin early Sunday")]
text(12,127,"THE DAY IN NUMBERS",SB(10),RED)
bw=(W-24-5*6)/6
for i,(big,small) in enumerate(nums):
    x=12+i*(bw+6); rr([x,141,x+bw,174],6,fill=WHITE,outline=BEIGE,w=1)
    text(x+bw/2,142,big,RB(16),NAVY,anchor="ma")
    text(x+bw/2,162,small,S(6.5),MUT,anchor="ma")
# utc strip
d.rectangle([0,178,W,200],fill=NAVY)
text(12,182,"SUNDAY IN UTC",SB(10),GOLD)
text(118,183,"05:28 JST Amami quake \u00b7 13:00 F1 finale \u00b7 16:30 GMT north London derby \u00b7 21:00 ET Wall St opens \u00b7 midnight Eisenkot deadline \u00b7 night Gambia result due",S(10),WHITE)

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

def illus(i,x,y,w,h,c):
    # sky band
    rr([x,y,x+w,y+h],5,fill=(226,236,240))
    cx,cy=x+w/2,y+h/2
    if i==0: # ship + fire
        d.polygon([(x+18,y+h-12),(x+w-18,y+h-12),(x+w-34,y+h-26),(x+34,y+h-26)],fill=NAVY)
        for k in range(3):
            fx=x+w*0.35+k*w*0.15
            d.polygon([(fx,y+h-28),(fx+9,y+h-46),(fx+18,y+h-28)],fill=CORAL)
            d.polygon([(fx+4,y+h-28),(fx+9,y+h-39),(fx+14,y+h-28)],fill=GOLD)
        d.rectangle([x+10,y+h-8,x+w-10,y+h-4],fill=(90,150,190))
    elif i==1: # parliament + seat bars
        d.polygon([(cx-46,y+10),(cx+46,y+10),(cx,y-2+6)],fill=c)
        for k in range(5): d.rectangle([cx-40+k*18,y+14,cx-32+k*18,y+h-18],fill=WHITE,outline=c)
        d.rectangle([x+16,y+h-14,x+w-16,y+h-8],fill=BEIGE)
        d.rectangle([x+16,y+h-14,x+16+(w-32)*48/61,y+h-8],fill=RED)
    elif i==2: # drums + marbles
        cols=[RED,TEAL,MUST]
        for k in range(3):
            dx=x+w*(0.22+0.28*k)
            d.rectangle([dx-22,y+16,dx+22,y+h-6],fill=cols[k],outline=INK)
            d.ellipse([dx-22,y+10,dx+22,y+24],fill=WHITE,outline=INK)
            for j in range(4): d.ellipse([dx-14+j*8,y+13,dx-8+j*8,y+19],fill=cols[(k+j)%3])
    elif i==3: # house + water
        d.rectangle([cx-30,y+16,cx+30,y+h-14],fill=WHITE,outline=INK)
        d.polygon([(cx-38,y+18),(cx+38,y+18),(cx,y+2)],fill=CORAL)
        for k in range(3):
            yy=y+h-16+k*5
            d.arc([x+8,yy-6,x+70,yy+6],0,180,fill=(70,130,190),width=3)
            d.arc([x+w-78,yy-6,x+w-8,yy+6],0,180,fill=(70,130,190),width=3)
        d.rectangle([cx+38,y+h-22,cx+66,y+h-12],fill=RED)  # car
    elif i==4: # exchange + clock
        d.rectangle([cx-52,y+12,cx+20,y+h-6],fill=WHITE,outline=NAVY)
        for r in range(3):
            for k in range(4): d.rectangle([cx-46+k*16,y+18+r*11,cx-36+k*16,y+25+r*11],fill=GOLD)
        d.ellipse([cx+24,y+8,cx+62,y+46],fill=WHITE,outline=NAVY,width=3)
        d.line([cx+43,y+27,cx+43,y+15],fill=RED,width=3); d.line([cx+43,y+27,cx+53,y+32],fill=NAVY,width=3)
    elif i==5: # F1 car + flag
        d.polygon([(x+14,y+h-16),(x+44,y+h-16),(x+58,y+h-28),(x+92,y+h-28),(x+104,y+h-16),(x+w-16,y+h-16),(x+w-24,y+h-8),(x+22,y+h-8)],fill=RED)
        for wx in (x+38,x+w-44): d.ellipse([wx-11,y+h-20,wx+11,y+h-2],fill=INK); d.ellipse([wx-4,y+h-14,wx+4,y+h-7],fill=WHITE)
        for r in range(3):
            for k in range(5): d.rectangle([x+w-62+k*10,y+4+r*8,x+w-52+k*10,y+12+r*8],fill=INK if (r+k)%2 else WHITE)
    elif i==6: # building shake + waves
        d.rectangle([cx-24,y+8,cx+24,y+h-8],fill=WHITE,outline=INK)
        for r in range(3):
            for k in range(3): d.rectangle([cx-17+k*13,y+14+r*11,cx-9+k*13,y+21+r*11],fill=GOLD)
        for rr_ in (16,26,36): d.arc([cx-rr_-38,cy-rr_,cx-38+rr_,cy+rr_],90,270,fill=RED,width=3)
        d.line([cx+34,y+8,cx+44,y+22,cx+34,y+34],fill=RED,width=3)
    elif i==7: # stage + mic
        d.rectangle([x+14,y+h-12,x+w-14,y+h-5],fill=NAVY)
        d.ellipse([cx-11,y+6,cx+11,y+28],fill=(240,200,160),outline=INK)
        d.polygon([(cx-18,y+h-12),(cx+18,y+h-12),(cx+10,y+28),(cx-10,y+28)],fill=c)
        d.line([cx+26,y+h-12,cx+20,y+20],fill=INK,width=3); d.ellipse([cx+14,y+10,cx+27,y+23],fill=INK)
    elif i==8: # chess
        s=min(h-8,44); ox=cx-s/2; oy=y+4
        for r in range(6):
            for k in range(6): d.rectangle([ox+k*s/6,oy+r*s/6,ox+(k+1)*s/6,oy+(r+1)*s/6],fill=INK if (r+k)%2 else WHITE)
        text(cx-44,cy-10,"\u265e",S(26),NAVY); text(cx+22,cy-10,"\u265c",S(26),RED)
    elif i==9: # sun + thermometer
        d.ellipse([cx-46,y+6,cx-6,y+46],fill=GOLD,outline=CORAL,width=3)
        for a in range(8):
            ang=a*math.pi/4; d.line([cx-26+26*math.cos(ang),y+26+26*math.sin(ang),cx-26+34*math.cos(ang),y+26+34*math.sin(ang)],fill=CORAL,width=3)
        d.rounded_rectangle([cx+24,y+4,cx+38,y+h-14],radius=7,fill=WHITE,outline=INK)
        d.rectangle([cx+28,y+14,cx+34,y+h-16],fill=RED); d.ellipse([cx+20,y+h-22,cx+42,y+h-2],fill=RED)
    elif i==10: # road + barricade
        d.polygon([(cx-14,y+4),(cx+14,y+4),(cx+52,y+h),(cx-52,y+h)],fill=(90,90,95))
        d.line([cx,y+8,cx,y+h-4],fill=GOLD,width=3)
        for k in range(4): d.rectangle([x+16+k*((w-32)/4),cy-4,x+16+(k+1)*((w-32)/4),cy+8],fill=RED if k%2 else WHITE,outline=INK)
    elif i==11: # dome + forum table
        d.pieslice([cx-44,y+2,cx+44,y+58],180,360,fill=TEAL)
        d.rectangle([cx-44,y+30,cx+44,y+36],fill=NAVY)
        d.ellipse([cx-52,y+h-20,cx+52,y+h-4],fill=BEIGE,outline=INK)
        for k in range(5): d.ellipse([cx-40+k*18,y+h-26,cx-30+k*18,y+h-16],fill=CORAL)
    else: # ballot box
        d.rectangle([cx-42,y+18,cx+42,y+h-4],fill=WHITE,outline=NAVY,width=2)
        d.rectangle([cx-26,y+24,cx+26,y+29],fill=INK)
        d.rectangle([cx-18,y+2,cx+18,y+26],fill=BEIGE,outline=INK)
        text(cx,y+5,"\u2713",SB(16),RED,anchor="ma")

def card(i,x,y,w,h,hero=False):
    global d
    tag,head,deck,why,ver,src,banner,c=P[i]
    rr([x,y,x+w,y+h],7,fill=WHITE,outline=(216,202,175),w=1)
    d.rectangle([x,y,x+w,y+4],fill=c)
    # number circle
    d.ellipse([x+6,y+7,x+28,y+29],fill=RED); text(x+17,y+10,str(i+1),SB(11),WHITE,anchor="ma")
    text(x+33,y+11,tag,SB(8 if hero else 7),c)
    ih=42 if hero else 32
    # clip illustration to its band so shapes never spill onto the headline
    tmp=Image.new("RGB",(int(w-14),ih),(226,236,240)); real=d; d=ImageDraw.Draw(tmp)
    illus(i,0,0,w-14,ih,c); d=real; img.paste(tmp,(int(x+7),int(y+30)))
    # banner
    by=y+30+ih-13; bw2=tw(banner,SB(9))+14
    rr([x+w-7-bw2,by,x+w-7,by+14],3,fill=NAVY); text(x+w-7-bw2/2,by+2,banner,SB(9),GOLD,anchor="ma")
    ty=y+30+ih+2
    hf=RB(13.5 if hero else 9.5)
    hl=wrap(head,hf,w-14)[:2]
    for j,ln in enumerate(hl): text(x+7,ty+j*(15 if hero else 11),ln,hf,INK)
    ty+=len(hl)*(15 if hero else 11)+1
    df=S(8.5 if hero else 7)
    dl=wrap(deck,df,w-14)
    maxd=3
    for j,ln in enumerate(dl[:maxd]): text(x+7,ty+j*(10.5 if hero else 8.5),ln,df,(70,68,64))
    ty+=min(len(dl),maxd)*(10.5 if hero else 8.5)+2
    if hero and why:
        text(x+7,ty,"WHY IT MATTERS:",SB(7.5),RED)
        wl=wrap(why,S(8),w-14-88)
        for j,ln in enumerate(wl[:2]): text(x+95,ty+j*10,ln,S(8),INK)
        ty+=max(1,len(wl[:2]))*10+2
    # veracity + source pinned bottom
    vf=SB(7.5); vw=tw(ver,vf)+10
    rr([x+7,y+h-16,x+7+vw,y+h-4],3,fill=c); text(x+7+vw/2,y+h-14,ver,vf,WHITE,anchor="ma")
    text(x+12+vw,y+h-14,src,S(7.5),MUT)

# hero row
hy=204; hh=168; hw=(W-24-12)/3
for i in range(3): card(i,12+i*(hw+6),hy,hw,hh,True)
# grid 2x5
gy=376; gh=128; gw=(W-24-24)/5
for r in range(2):
    for k in range(5):
        i=3+r*5+k; card(i,12+k*(gw+6),gy+r*(gh+6),gw,gh,False)

# ---------- bottom: map + also ----------
by=642; bh=220
# map
mx,my,mw=12,by,316
rr([mx,my,mx+mw,my+bh],7,fill=SEA,outline=(160,190,205))
text(mx+8,my+5,"WHERE IT HAPPENED",SB(11),NAVY)
text(mx+8,my+19,"pins 1-13 are the drawn scenes",S(8),MUT)
# map area
ax,ay,aw,ah=mx+8,my+34,mw-16,bh-42
def proj(lon,lat): return (ax+(lon+170)/340*aw, ay+(72-lat)/130*ah)
continents=[
[(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-90,29),(-97,26),(-97,22),(-94,18),(-87,15),(-83,9),(-78,7),(-83,15),(-90,14),(-97,16),(-105,20),(-110,24),(-114,30),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
[(-78,7),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-28),(-57,-35),(-62,-39),(-65,-45),(-68,-52),(-71,-54),(-74,-48),(-73,-40),(-71,-30),(-70,-20),(-75,-15),(-80,-5),(-80,1)],
[(-17,15),(-16,21),(-10,29),(-6,35),(10,37),(20,32),(30,31),(34,28),(38,22),(43,12),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-27),(26,-34),(19,-35),(15,-27),(12,-18),(13,-10),(9,-1),(9,4),(-8,4),(-13,8)],
[(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(95,76),(115,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,6),(100,7),(98,14),(92,16),(89,22),(86,20),(80,13),(77,8),(73,18),(68,23),(61,25),(57,27),(52,26),(50,29),(48,30),(43,12),(39,21),(35,29),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37)],
[(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
]
for poly in continents:
    d.polygon([proj(lon,lat) for lon,lat in poly],fill=OLIVE,outline=(90,115,60))
pins=[(56.5,26.5),(35.2,31.8),(-16.6,13.45),(-25.6,37.7),(-74,40.7),(54.6,24.5),(130,29.3),(79.4,13.6),(6.2,46.2),(139.4,-25.9),(35.5,33.9),(51.5,25.3),(33.4,35.2)]
offsets={0:(13,-9),1:(-13,15),8:(-11,-7),10:(-15,1),11:(-5,13),12:(-2,-13)}  # spread crowded Middle East pins
for i,(lon,lat) in enumerate(pins):
    px,py=proj(lon,lat); dx,dy=offsets.get(i,(0,0)); px+=dx; py+=dy
    d.ellipse([px-13,py-9,px+13,py+9],fill=OLIVE)  # land under pin centre
    d.ellipse([px-7,py-7,px+7,py+7],fill=RED,outline=WHITE,width=2)
    text(px,py-5,str(i+1),SB(8 if i<9 else 6.5),WHITE,anchor="ma")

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
for idx,(n,place,head,src) in enumerate(also):
    col=idx//11; row=idx%11
    x=ox+8+col*(colw+8); y=by+26+row*17.5
    text(x,y,n,SB(8),RED)
    text(x+20,y,place+":",SB(7.5),INK)
    text(x+20+tw(place+": ",SB(7.5)),y+0.5,head+f" ({src})",S(7),(60,58,55))

# date check
dy=866
rr([12,dy,W-12,dy+52],7,fill=(253,238,236),outline=RED,w=2)
text(20,dy+5,"DATE CHECK",SB(11),RED)
para(20,dy+21,"Big stories of 4-5 Dec, NOT Sunday news, so left out: Fort Hood firing-squad execution (Sat) \u00b7 Reko Diq mine attack (Sat) \u00b7 US F-16 lost near Hormuz (Fri-Sat) \u00b7 Fujian tunnel fire, 26 dead (Fri) \u00b7 Waltz named press secretary (Fri) \u00b7 Henna UNESCO listing (3 Dec) \u00b7 SpaceX OneWeb launch moved to 7 Dec.",S(9.5),W-40,12,INK,3)

# footer
fy=926
d.rectangle([0,fy,W,H],fill=NAVY)
para(14,fy+8,"Every story above happened, was first reported, or is scheduled for Sunday 6 December 2026 (any time zone). Tags: CONFIRMED two or more outlets \u00b7 REPORTED one outlet \u00b7 CLAIM one side, unverified \u00b7 SCHEDULED set for today. Sources on each card. Original drawings.",S(10),W-28,13,WHITE,3)
text(14,H-28,"THE WORLD IN ONE DAY \u00b7 Sunday 6 December 2026 \u00b7 35 stories",SB(10),GOLD)
text(W-14,H-28,"drawn in code \u00b7 PIL + DejaVu",S(9),(190,205,225),anchor="ra")

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size,os.path.getsize(out))
