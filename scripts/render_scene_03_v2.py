#!/usr/bin/env python3
"""Scene 3 V2: detailed, individually animated 2.5D cybersecurity compositions."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import math,json
R=Path(__file__).resolve().parents[1];HERE=R/'scenes/scene_03_cybersecurity';FR=HERE/'frames_v2';PRE=R/'exports/previews'
W,H,FPS=1920,1080,24;DUR=17.162449;NFR=412
F=R/'assets/fonts';LOGO=R/'scenes/scene_01_intro/build/logo_medallion_1024.png';MED=None;BASE=None;LOWER=None
NAVY=(3,13,30);BLUE=(18,55,108);GOLD=(226,190,114);PALE=(255,232,180);IVORY=(248,241,223);ICE=(170,211,244);MINT=(164,222,194)
MONT=ImageFont.truetype(str(F/'Montserrat-500.ttf'),25);SMALL=ImageFont.truetype(str(F/'Montserrat-500.ttf'),20);CIN=ImageFont.truetype(str(F/'Cinzel-600.ttf'),55);CINSM=ImageFont.truetype(str(F/'Cinzel-600.ttf'),43)
F36=ImageFont.truetype(str(F/'Montserrat-500.ttf'),36);F28=ImageFont.truetype(str(F/'Montserrat-500.ttf'),28);F26=ImageFont.truetype(str(F/'Montserrat-500.ttf'),26);F24=ImageFont.truetype(str(F/'Montserrat-500.ttf'),24);FB=ImageFont.truetype(str(F/'Montserrat-600.ttf'),25)
BEATS=[
 {'start':0.0,'end':4.684,'caption':'SAFETY MATTERS','mode':'safety','entrance':'The home and connected-device worlds glide into a shared protective field; the gold shield resolves in the center.'},
 {'start':4.684,'end':6.202,'caption':'PROTECT YOUR PASSWORDS','mode':'password','entrance':'A layered secure-sign-in panel rises into view; the dimensional lock closes and gives one restrained gold pulse.'},
 {'start':6.202,'end':7.616,'caption':'THINK BEFORE YOU CLICK','mode':'click','entrance':'A message card slides forward; the cursor pauses while a magnifier checks the address.'},
 {'start':7.616,'end':9.794,'caption':'KEEP YOUR PERSONAL INFORMATION PRIVATE','mode':'privacy','entrance':'Profile details appear behind a glass privacy shield; private fields mask in from left to right.'},
 {'start':9.794,'end':12.397,'caption':'NEVER TRUST EVERY MESSAGE OR LINK','mode':'message','entrance':'Three message cards arrive at different depths; a scanning lens travels across the sender and link rows.'},
 {'start':12.397,'end':DUR,'caption':'DIGITALLY SKILLED. DIGITALLY RESPONSIBLE.','mode':'responsible','entrance':'A dimensional network globe rotates into a stable orbit; learner nodes connect around the central protected shield.'},
]

def clamp(x):return max(0,min(1,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def tracked(d,x,y,text,font,fill,spacing=4):
 for ch in text:d.text((x,y),ch,font=font,fill=fill,anchor='lt');x+=d.textlength(ch,font=font)+spacing

def make_base():
 # Radial navy/royal atmosphere with a very subtle digital perspective mesh.
 strip=Image.new('RGB',(1,H));strip.putdata([tuple(round(NAVY[k]*(1-y/(H-1))+BLUE[k]*y/(H-1)) for k in range(3)) for y in range(H)])
 im=strip.resize((W,H),Image.Resampling.BILINEAR).convert('RGBA')
 halo=Image.new('RGBA',(W,H));d=ImageDraw.Draw(halo);d.ellipse((345,35,1575,970),fill=(39,116,199,54));halo=halo.filter(ImageFilter.GaussianBlur(145));im=Image.alpha_composite(im,halo)
 d=ImageDraw.Draw(im,'RGBA')
 # Perspective floor lines taper toward a vanishing point, rather than a flat blueprint grid.
 van=(960,420)
 for x in range(-500,2501,220):d.line((van[0],van[1],x,H),fill=(128,178,224,12),width=1)
 for yy in (570,630,710,810,940,1080):d.line((0,yy,W,yy),fill=(128,178,224,10),width=1)
 # Defocused festive light beads stay at the edges.
 bokeh=Image.new('RGBA',(W,H));bd=ImageDraw.Draw(bokeh)
 for i in range(28):
  x=(i*293+53)%W;y=(i*173+31)%H;r=3+(i%4)*2;col=(238,199,113,28) if i%3 else (149,198,235,24)
  bd.ellipse((x-r,y-r,x+r,y+r),fill=col)
 bokeh=bokeh.filter(ImageFilter.GaussianBlur(7));return Image.alpha_composite(im,bokeh)

def gradient_panel(layer,box,radius=28,top=(22,56,97,250),bottom=(5,18,41,250),edge=(232,197,119,230),shadow=1):
 x1,y1,x2,y2=map(int,box);w=x2-x1;h=y2-y1
 # Local soft shadow avoids full-HD blur for every panel on every Termux frame.
 pad=34;sw=w+pad*2;shh=h+pad*2
 sh=Image.new('RGBA',(sw,shh));sd=ImageDraw.Draw(sh);sd.rounded_rectangle((pad+12,pad+18,pad+w+12,pad+h+18),radius=radius,fill=(0,0,0,110));sh=sh.filter(ImageFilter.GaussianBlur(18));layer.alpha_composite(sh,(x1-pad,y1-pad))
 grad=Image.new('RGBA',(w,h));gp=grad.load()
 for y in range(h):
  q=y/max(1,h-1);c=tuple(round(top[k]*(1-q)+bottom[k]*q) for k in range(4))
  for x in range(w):gp[x,y]=c
 mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=radius,fill=255)
 layer.alpha_composite(Image.composite(grad,Image.new('RGBA',(w,h)),mask),(x1,y1))
 d=ImageDraw.Draw(layer);d.rounded_rectangle((x1,y1,x2,y2),radius=radius,outline=edge,width=2)
 d.line((x1+radius,y1+2,x2-radius,y1+2),fill=(255,240,197,150),width=2)
 # Side plane for a restrained 2.5D bevel.
 d.line((x2-2,y1+radius,x2-2,y2-radius),fill=(113,164,211,110),width=2)

def shield(layer,cx,cy,s=1,fill=(15,54,101,255),glow=0):
 if glow:
  halo=Image.new('RGBA',(W,H));hd=ImageDraw.Draw(halo);hd.ellipse((cx-210*s,cy-230*s,cx+210*s,cy+230*s),fill=(71,151,224,glow));halo=halo.filter(ImageFilter.GaussianBlur(64));layer.alpha_composite(halo)
 pts=[(cx,cy-192*s),(cx+155*s,cy-133*s),(cx+140*s,cy+26*s),(cx+94*s,cy+127*s),(cx,cy+190*s),(cx-94*s,cy+127*s),(cx-140*s,cy+26*s),(cx-155*s,cy-133*s)]
 d=ImageDraw.Draw(layer);d.polygon([(x+12*s,y+18*s) for x,y in pts],fill=(0,0,0,115))
 d.polygon(pts,fill=fill,outline=(255,222,149,255),width=max(3,int(7*s)))
 inner=[(cx,cy-167*s),(cx+131*s,cy-116*s),(cx+119*s,cy+20*s),(cx+79*s,cy+105*s),(cx,cy+164*s),(cx-79*s,cy+105*s),(cx-119*s,cy+20*s),(cx-131*s,cy-116*s)]
 d.line(inner+[inner[0]],fill=(171,213,245,215),width=max(2,int(3*s)),joint='curve')
 d.line((cx-92*s,cy-112*s,cx-53*s,cy-133*s),fill=(255,245,216,155),width=max(2,int(3*s)))

def lock(layer,cx,cy,s=1,pulse=0):
 # Three-dimensional gold shackle, enamel body, keyway, highlight and ground shadow.
 d=ImageDraw.Draw(layer);gold=(246,210,133,255);shadow=(0,0,0,110)
 d.ellipse((cx-68*s,cy+72*s,cx+72*s,cy+105*s),fill=shadow)
 d.arc((cx-56*s,cy-112*s,cx+56*s,cy+38*s),180,360,fill=(0,0,0,120),width=max(8,int(22*s)))
 d.arc((cx-55*s,cy-119*s,cx+55*s,cy+29*s),180,360,fill=gold,width=max(6,int(17*s)))
 d.line((cx-55*s,cy-47*s,cx-55*s,cy+5*s),fill=gold,width=max(6,int(17*s)));d.line((cx+55*s,cy-47*s,cx+55*s,cy+5*s),fill=gold,width=max(6,int(17*s)))
 gradient_panel(layer,(cx-91*s,cy-5*s,cx+91*s,cy+145*s),radius=int(24*s),top=(30,83,139,255),bottom=(5,24,56,255),edge=gold)
 d=ImageDraw.Draw(layer);d.ellipse((cx-17*s,cy+42*s,cx+17*s,cy+76*s),fill=(255,233,181,255));d.polygon([(cx-12*s,cy+66*s),(cx+12*s,cy+66*s),(cx+23*s,cy+105*s),(cx-23*s,cy+105*s)],fill=(255,233,181,255))

def bell_garnish(layer,t):
 d=ImageDraw.Draw(layer,'RGBA');sway=math.sin(t*1.5)*2
 for x,y,s in [(1775,50,1.0),(1830,68,.78)]:
  x=int(x+sway*s);d.line((x+22,0,x+22,y+7),fill=(226,190,114,145),width=2)
  d.arc((x+14,y-9,x+30,y+10),180,360,fill=(255,232,180,200),width=2)
  d.pieslice((x,y,x+44*s,y+47*s),180,360,fill=(121,79,30,255),outline=(255,223,145,255),width=2)
  d.rectangle((x,y+23*s,x+44*s,y+35*s),fill=(205,157,72,255),outline=(255,231,171,230),width=1)
  d.ellipse((x+19*s,y+34*s,x+27*s,y+43*s),fill=(255,229,164,255))
 d.line((1769,45,1817,53),fill=(62,116,81,195),width=3)
 for x,y in [(1778,44),(1790,47),(1802,50)]:d.ellipse((x-7,y-3,x+3,y+5),fill=(44,105,77,205))
 d.polygon([(1794,53),(1782,49),(1786,56),(1778,61),(1793,59),(1805,65),(1803,57)],fill=(156,55,57,215))

def safety(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx,cy=960,415
 # Two spatial plates with independent entrances and stage-floor shadows.
 for x in (390,1495):
  d.ellipse((x-205,cy-186,x+205,cy+207),fill=(8,26,52,145),outline=(133,186,229,120),width=2)
  d.ellipse((x-185,cy-166,x+185,cy+187),outline=(236,198,119,70),width=1)
 # home facade, front wall and lit window
 hx=390;hy=400;d.polygon([(hx-112,hy-18),(hx,hy-116),(hx+112,hy-18)],fill=(13,42,72,255),outline=(232,197,119,240))
 d.polygon([(hx-91,hy-13),(hx,hy-91),(hx+91,hy-13),(hx+91,hy+117),(hx-91,hy+117)],fill=(17,55,89,255),outline=(142,190,229,180),width=3)
 d.rectangle((hx-26,hy+41,hx+27,hy+117),fill=(6,20,40,255),outline=(232,197,119,180),width=3)
 d.rectangle((hx-68,hy+6,hx-33,hy+43),fill=(225,190,112,145));d.line((hx-50,hy+6,hx-50,hy+43),fill=(3,13,30,180),width=2)
 # device display with useful icon tiles
 dx=1495;dy=405;gradient_panel(layer,(dx-135,dy-116,dx+135,dy+72),radius=23,top=(38,84,129,255),bottom=(5,19,44,255),edge=(210,227,243,225))
 d=ImageDraw.Draw(layer,'RGBA');d.rounded_rectangle((dx-108,dy-91,dx+108,dy+43),radius=10,fill=(7,24,51,255),outline=(124,177,220,130),width=2)
 for j,col in enumerate([(226,190,114,245),(132,191,228,235),(164,222,194,235)]):
  x=dx-70+j*68;d.rounded_rectangle((x-19,dy-39,x+19,dy-1),radius=8,fill=(11,45,80,255),outline=col,width=2);d.ellipse((x-6,dy-27,x+6,dy-15),fill=col)
 d.line((dx-82,dy+61,dx+82,dy+61),fill=(225,232,240,220),width=5);d.line((dx,dy+43,dx,dy+61),fill=(225,232,240,210),width=5)
 # Connection arc / orbit nodes
 pts=[]
 for j in range(41):
  x=575+j*19;y=int(cy-10-70*math.sin(math.pi*j/40));pts.append((x,y))
 d.line(pts,fill=(105,185,233,170),width=4)
 for j in range(4):
  x=640+j*215;y=int(cy-12-70*math.sin(math.pi*(x-575)/760));r=8+int(3*math.sin(u*5+j));d.ellipse((x-r,y-r,x+r,y+r),fill=(255,224,151,235))
 shield(layer,cx,cy,.92,glow=62+int(22*(.5+.5*math.sin(u*3))));lock(layer,cx,cy+8,.66)

def password(layer,u,p):
 # Layered glass UI, secure credential field, passkey seal and gold lock.
 d=ImageDraw.Draw(layer,'RGBA');dx=int(-60*(1-p))
 gradient_panel(layer,(265+dx,285,1195+dx,646),radius=34,top=(23,62,106,250),bottom=(5,20,45,252),edge=(181,211,236,190))
 d=ImageDraw.Draw(layer,'RGBA');tracked(d,325+dx,326,'YCA SECURE ACCESS',SMALL,(244,207,128,245),spacing=3)
 d.text((325+dx,374),'Your account',font=F36,fill=IVORY+(250,))
 gradient_panel(layer,(325+dx,455,1088+dx,553),radius=16,top=(13,40,73,255),bottom=(5,20,43,255),edge=(148,187,221,185))
 for j in range(12):
  x=367+dx+j*52;y=503+int(math.sin(u*4+j*.55)*1.5)
  d=ImageDraw.Draw(layer,'RGBA');d.ellipse((x-7,y-7,x+7,y+7),fill=(249,244,228,250))
 d.rounded_rectangle((325+dx,581,1088+dx,620),radius=13,fill=(226,190,114,245))
 d.text((706+dx,585),'PROTECT WITH A STRONG PASSWORD',font=ImageFont.truetype(str(F/'Montserrat-600.ttf'),18),fill=(21,37,54,255),anchor='mt')
 # embossed circular seal at right
 d.ellipse((1355,298,1665,608),fill=(0,0,0,105));d.ellipse((1337,277,1647,587),fill=(9,35,68,255),outline=(232,197,119,255),width=5)
 d.ellipse((1354,294,1630,570),outline=(148,190,226,145),width=2)
 lock(layer,1492,405,.93,pulse=p)
 # a passkey glides to a gentle rest below the seal
 ky=680+int((1-p)*55)+int(7*math.sin(u*2));d.ellipse((1421,ky-18,1460,ky+21),outline=(248,215,145,235),width=7);d.line((1459,ky,1588,ky),fill=(248,215,145,235),width=8);d.line((1555,ky,1555,ky+18),fill=(248,215,145,235),width=6);d.line((1581,ky,1581,ky+14),fill=(248,215,145,235),width=6)

def click_stage(layer,u,p):
 # Message card has a shadow-side plane and a separate inspection lens.
 d=ImageDraw.Draw(layer,'RGBA');xoff=int(90*(1-p))
 d.polygon([(310+xoff,310),(1240+xoff,310),(1290+xoff,350),(360+xoff,350)],fill=(35,73,112,230))
 gradient_panel(layer,(310+xoff,350,1240+xoff,633),radius=27,top=(23,63,107,255),bottom=(5,19,43,255),edge=(160,197,228,220))
 d=ImageDraw.Draw(layer,'RGBA');d.ellipse((362+xoff,390,420+xoff,448),fill=(14,49,83,255),outline=(229,193,117,230),width=3)
 d.line((378+xoff,411,404+xoff,411),fill=IVORY+(230,),width=3);d.line((378+xoff,423,399+xoff,423),fill=IVORY+(230,),width=3)
 tracked(d,446+xoff,389,'MESSAGE PREVIEW',SMALL,(226,190,114,255),spacing=3)
 d.text((362+xoff,471),'A document was shared with you',font=F36,fill=IVORY+(255,))
 gradient_panel(layer,(362+xoff,536,1175+xoff,594),radius=13,top=(11,39,73,255),bottom=(5,19,43,255),edge=(102,163,211,185))
 d.text((388+xoff,551),'academy.example / resource',font=F26,fill=(197,223,245,255))
 # floating inspection loupe, with moving highlight and verified detail
 lx=1478;ly=425+int(11*math.sin(u*2));d.ellipse((lx-103,ly-103,lx+103,ly+103),fill=(0,0,0,60));d.ellipse((lx-92,ly-92,lx+92,ly+92),fill=(12,44,78,235),outline=(245,211,135,255),width=7);d.ellipse((lx-74,ly-74,lx+74,ly+74),outline=(146,198,233,180),width=2)
 d.line((lx+67,ly+70,lx+157,ly+163),fill=(245,211,135,255),width=16);d.line((lx-39,ly+1,lx-8,ly+33,lx+48,ly-39),fill=(175,231,199,255),width=12,joint='curve')
 # Pointer travels toward the link then stops before contact.
 progress=clamp(u/0.78);px=int(987+140*progress);py=int(716-115*progress)
 d.polygon([(px,py),(px+3,py+54),(px+20,py+39),(px+39,py+65),(px+50,py+57),(px+31,py+31),(px+56,py+27)],fill=(255,254,246,255),outline=(4,14,30,255))

def privacy_stage(layer,u,p):
 # Profile information is recessed behind a translucent privacy pane.
 d=ImageDraw.Draw(layer,'RGBA');xoff=int(-70*(1-p))
 gradient_panel(layer,(300+xoff,270,1218+xoff,660),radius=32,top=(22,63,105,252),bottom=(4,19,44,252),edge=(164,198,228,210))
 d=ImageDraw.Draw(layer,'RGBA');d.ellipse((365+xoff,337,505+xoff,477),fill=(23,73,119,255),outline=(235,198,121,235),width=4)
 d.ellipse((408+xoff,366,462+xoff,420),fill=(245,224,183,245));d.arc((388+xoff,403,483+xoff,496),180,360,fill=(245,224,183,245),width=13)
 d.text((550+xoff,347),'PROFILE',font=FB,fill=IVORY+(255,))
 for j,(y,w) in enumerate([(405,480),(454,390),(503,440)]):
  d.rounded_rectangle((550+xoff,y,550+xoff+w,y+18),radius=9,fill=(123,174,218,180-j*25))
 # Private data tray, covered by etched-glass shield.
 gradient_panel(layer,(350+xoff,535,1058+xoff,620),radius=18,top=(11,42,76,245),bottom=(5,21,48,245),edge=(226,190,114,200))
 tracked(d,390+xoff,559,'PRIVATE INFORMATION',SMALL,(243,210,139,240),spacing=2)
 shield(layer,1450,445,.84,glow=78);lock(layer,1450,453,.61)
 # translucent privacy sweep crosses the fields and resolves into a protected surface
 sx=int(560+xoff+u*210);d=ImageDraw.Draw(layer,'RGBA');d.line((sx,320,sx,630),fill=(180,224,249,110),width=3);d.line((sx+7,320,sx+7,630),fill=(255,238,195,75),width=1)

def message_stage(layer,u,p):
 # Cards recede in depth with staggered timing. A vertical scan shows due diligence.
 d=ImageDraw.Draw(layer,'RGBA');cards=[(240,290,'Account notice','secure-account.example'),(360,402,'Shared file','view-document.example'),(480,514,'Delivery update','tracking-link.example')]
 for j,(x,y,title,url) in enumerate(cards):
  delay=j*.16;q=ease((u-delay)/.35);dx=int((1-q)*90);dy=int((1-q)*24);xx=x+dx;yy=y+dy
  d.polygon([(xx+20,yy),(xx+810,yy),(xx+842,yy+17),(xx+52,yy+17)],fill=(29,66,101,215))
  gradient_panel(layer,(xx,yy+17,xx+810,yy+116),radius=18,top=(20,57,96,250),bottom=(5,20,44,252),edge=(144,187,222,190))
  d=ImageDraw.Draw(layer,'RGBA');d.ellipse((xx+24,yy+42,xx+70,yy+88),fill=(10,44,78,255),outline=(231,196,120,220),width=2)
  d.line((xx+36,yy+56,xx+58,yy+56),fill=(233,222,193,235),width=3);d.line((xx+36,yy+67,xx+55,yy+67),fill=(233,222,193,205),width=3)
  d.text((xx+92,yy+34),title,font=FB,fill=IVORY+(255,));d.text((xx+92,yy+68),url,font=F24,fill=(172,207,235,250))
  # quiet status glyph deliberately stays neutral until checked
  d.ellipse((xx+750,yy+48,xx+781,yy+79),outline=(226,190,114,225),width=2);d.text((xx+765,yy+48),'?',font=SMALL,fill=(245,211,136,255),anchor='mt')
 # moving lens scans across the detail columns
 lx=int(1320+170*math.sin(min(1,u/2.1)*math.pi));ly=424
 d=ImageDraw.Draw(layer,'RGBA');d.ellipse((lx-84,ly-84,lx+84,ly+84),fill=(8,39,72,170),outline=(245,211,135,250),width=6);d.ellipse((lx-62,ly-62,lx+62,ly+62),outline=(169,213,242,170),width=2);d.line((lx+57,ly+59,lx+131,ly+133),fill=(245,211,135,250),width=13)
 d.line((1080,259,1080,647),fill=(255,226,158,90),width=2)

def responsible_stage(layer,u,p):
 # Globe built from nested shaded ellipses and moving longitude arcs, in human scale.
 cx,cy=960,418;d=ImageDraw.Draw(layer,'RGBA')
 d.ellipse((cx-425,cy-270,cx+425,cy+270),fill=(3,16,38,150),outline=(150,199,232,140),width=3)
 d.ellipse((cx-400,cy-246,cx+400,cy+246),outline=(226,190,114,155),width=2)
 # moving longitude ellipses imply a living, dimensional digital globe
 for k in range(5):
  rx=80+abs(math.sin(u*.48+k*.46))*300;d.ellipse((cx-rx,cy-228,cx+rx,cy+228),outline=(120,185,228,95),width=2)
 for yy,rx in [(-145,260),(-75,365),(0,398),(75,365),(145,260)]:
  d.arc((cx-rx,cy+yy-56,cx+rx,cy+yy+56),0,180,fill=(115,176,221,92),width=2)
 # learner nodes orbit around globe with connecting arcs and highlights
 nodes=[]
 for j in range(10):
  a=2*math.pi*j/10+u*.09;rx=365;ry=200;nodes.append((int(cx+rx*math.cos(a)),int(cy+ry*math.sin(a))))
 for j,(x,y) in enumerate(nodes):
  x2,y2=nodes[(j+1)%len(nodes)];d.line((x,y,x2,y2),fill=(132,191,228,172),width=3)
  pulse=.5+.5*math.sin(u*3+j);r=31+int(3*pulse);d.ellipse((x-r,y-r,x+r,y+r),fill=(8,35,67,255),outline=(243,207,127,245),width=3)
  d.ellipse((x-8,y-15,x+8,y+1),fill=(241,225,191,250));d.arc((x-17,y-3,x+17,y+25),180,360,fill=(241,225,191,245),width=5)
 shield(layer,cx,cy,.83,glow=80+int(30*math.sin(u*2)**2));lock(layer,cx,cy+6,.56)
 # Grounded gold arc anchors the end composition.
 d=ImageDraw.Draw(layer,'RGBA');d.arc((cx-520,cy+215,cx+520,cy+465),198,342,fill=(242,205,125,195),width=3)

def draw_bed(t):
 im=BASE.copy();d=ImageDraw.Draw(im,'RGBA')
 # slow luminous particles and a quiet vertical ribbon of falling gold snow
 for j in range(48):
  x=(j*349+int(22*math.sin(t*.48+j)))%W;y=(j*211+int(t*(8+j%5)))%H;r=1+(j%3)
  a=24+(j%4)*8;d.ellipse((x-r,y-r,x+r,y+r),fill=(241,208,141,a))
 # Animated perspective ribbons create restrained 2.5D parallax in the abstract field.
 vp=(960,405);phase=(t*.23)%1.0
 for j in range(9):
  side=-1 if j%2==0 else 1;edge_x=side*(1050+((j*137)%410));edge_y=280+((j*97)%570)
  q=(phase+j*.117)%1.0;spread=.35+.65*q
  ex=int(vp[0]+(edge_x-vp[0])*spread);ey=int(vp[1]+(edge_y-vp[1])*spread)
  col=(104,167,219,14+(j%3)*5) if j%2 else (232,190,111,13+(j%3)*5)
  d.line((vp[0],vp[1],ex,ey),fill=col,width=1+(j%2))
  rr=3+(j%3);d.ellipse((ex-rr,ey-rr,ex+rr,ey+rr),fill=(255,225,160,38))
 sy=480+int(((t*.19)%1)*430);d.line((0,sy,W,sy-22),fill=(142,190,228,12),width=2)
 # subtle edge vignette
 vig=Image.new('RGBA',(W,H));vd=ImageDraw.Draw(vig)
 for k in range(8):
  a=13-k;vd.line((0,k,W,k),fill=(1,6,16,a),width=1);vd.line((0,H-1-k,W,H-1-k),fill=(1,6,16,a),width=1)
 return Image.alpha_composite(im,vig)

def brand_and_caption(im,beat,t,u,vis_a):
 d=ImageDraw.Draw(im,'RGBA')
 bell_garnish(im,t);im.alpha_composite(MED,(64,44));d=ImageDraw.Draw(im,'RGBA')
 d.line((188,60,188,151),fill=(220,182,104,230),width=2);tracked(d,207,73,'YAZZ COMMUNICATION ACADEMY',MONT,(248,241,223,246),spacing=7);d.line((207,119,723,119),fill=(220,182,104,175),width=2)
 im.alpha_composite(LOWER,(0,795));d=ImageDraw.Draw(im,'RGBA');d.line((150,838,1770,838),fill=(226,190,114,180),width=2)
 alpha=int(255*vis_a);tracked(d,160,858,'CHRISTMAS 2026     •     DIGITAL SAFETY',SMALL,(226,190,114,alpha),spacing=2)
 phrase=beat['caption'];font=CIN if d.textlength(phrase,font=CIN)<=1580 else CINSM
 d.text((158,907),phrase,font=font,fill=(255,247,224,alpha),anchor='lt',stroke_width=2,stroke_fill=(4,13,28,int(225*vis_a)))

def compose(frame,t,idx,beat):
 u=t-beat['start'];dur=beat['end']-beat['start'];fi=ease(u/.42);fo=ease((dur-u)/.34);alpha=min(fi,fo)
 # Every panel has its own arrival, focused emphasis pulse and departing drift.
 env=max(0,min(1,(u-.42)/max(.12,dur-.76)));pulse=(math.sin(math.pi*env)**2)*.025
 scale=.91+.09*fi+pulse
 if fo<1:scale=.96+.04*fo
 direction=-1 if idx%2==0 else 1;dx=direction*48*(1-fi)-direction*22*(1-fo);dy=10*(1-fi)-12*(1-fo)
 visual=Image.new('RGBA',(W,H));mode=beat['mode']
 if mode=='safety':safety(visual,u,fi)
 elif mode=='password':password(visual,u,fi)
 elif mode=='click':click_stage(visual,u,fi)
 elif mode=='privacy':privacy_stage(visual,u,fi)
 elif mode=='message':message_stage(visual,u,fi)
 else:responsible_stage(visual,u,fi)
 # Transform only the artwork plate; branding and type remain optically stable.
 a=1/scale;ox=(W/2-dx-W/2*scale)/scale;oy=(H/2-dy-H/2*scale)/scale
 visual=visual.transform((W,H),Image.Transform.AFFINE,(a,0,ox,0,a,oy),resample=Image.Resampling.BICUBIC)
 visual.putalpha(visual.getchannel('A').point(lambda x:int(x*alpha)))
 im=draw_bed(t);im.alpha_composite(visual)
 brand_and_caption(im,beat,t,u,alpha)
 # Opening and ending fades align to the voice's initial/trailing quiet.
 f1=clamp(t/.25);f2=clamp((DUR-t)/.28);fade=min(f1,f2)
 if fade<1:im=Image.blend(Image.new('RGBA',(W,H),(1,6,16,255)),im,fade)
 return im.convert('RGB')

def main():
 global MED,BASE,LOWER
 FR.mkdir(parents=True,exist_ok=True);PRE.mkdir(parents=True,exist_ok=True)
 # Resume only the isolated V2 sequence; existing frame indices are preserved.
 existing={p.name for p in FR.glob('frame_*.jpg')}
 MED=Image.open(LOGO).convert('RGBA').resize((112,112),Image.Resampling.LANCZOS);BASE=make_base()
 LOWER=Image.new('RGBA',(W,285));strip=Image.new('RGBA',(1,285));strip.putdata([(3,13,30,int(205*(y/284)**1.35)) for y in range(285)]);LOWER=strip.resize((W,285),Image.Resampling.BILINEAR)
 for i in range(NFR):
  if f'frame_{i:04d}.jpg' in existing:continue
  t=i/FPS;idx=next(j for j,b in enumerate(BEATS) if b['start']<=t<b['end']);im=compose(None,t,idx,BEATS[idx]);im.save(FR/f'frame_{i:04d}.jpg',quality=91)
 times=[.3,1.55,3.4,4.9,5.6,6.85,7.9,8.85,10.2,11.5,12.65,14.5,16.3]
 cw,ch,gap,pad=480,270,16,20;cols=2;rows=math.ceil(len(times)/cols);sheet=Image.new('RGB',(pad*2+cols*cw+gap,pad*2+rows*(ch+28)),(5,13,27));d=ImageDraw.Draw(sheet);sf=ImageFont.truetype(str(F/'Montserrat-500.ttf'),18)
 for j,t in enumerate(times):
  ix=min(NFR-1,round(t*FPS));thumb=Image.open(FR/f'frame_{ix:04d}.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);x=pad+(j%cols)*(cw+gap);y=pad+(j//cols)*(ch+28);sheet.paste(thumb,(x,y));d.text((x,y+ch+3),f'{t:.2f} s',font=sf,fill=GOLD)
 sheet.save(PRE/'scene_03_v2_contact_sheet.jpg',quality=94)
 meta={'scene':'03','version':'v2','title':'A Gift of Digital Safety','duration_source_seconds':DUR,'frames':NFR,'fps':FPS,'picture_duration':NFR/FPS,'resolution':[W,H],'beats':BEATS,'animation_per_beat':{'entrance':'eased independent scale and directional drift with staggered element arrivals','emphasis':'central light/glow pulse, focus sweep or interaction timed within the beat','exit':'independent eased drift and fade before the next pause-aligned beat'},'timing_note':'scene changes follow measured silence windows; speech phrase onsets remain editorial and require playback review','logo':'exact Scene 1 medallion PNG reused unchanged','audio':'carried from V1 bit-for-bit; visuals only revision'}
 (HERE/'scene_03_v2_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n');print('Rendered V2',NFR,'frames at',FPS,'fps')
if __name__=='__main__':main()
