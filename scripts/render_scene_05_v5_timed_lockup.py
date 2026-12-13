#!/usr/bin/env python3
"""Scene 5 V5: timed YCA brand lockup with academy name, motto and 2027 held in one composition."""
from pathlib import Path
import math,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=Path(__file__).resolve().parents[1];HERE=R/'scenes/scene_05_greetings';FR=HERE/'frames_v5_refined';PRE=R/'exports/previews';COMM=HERE/'community_frames_source'
W,H,FPS,DUR,NFR=1920,1080,24,15.856327,381
LOGO=R/'scenes/scene_01_intro/build/logo_medallion_1024.png';MED=None
F=R/'assets/fonts';CIN=ImageFont.truetype(str(F/'Cinzel-600.ttf'),62);CINSM=ImageFont.truetype(str(F/'Cinzel-600.ttf'),44);CINLG=ImageFont.truetype(str(F/'Cinzel-700.ttf'),94);MONT=ImageFont.truetype(str(F/'Montserrat-500.ttf'),25);SMALL=ImageFont.truetype(str(F/'Montserrat-500.ttf'),20);BOLD=ImageFont.truetype(str(F/'Montserrat-600.ttf'),29)
NAVY=(3,13,30);BLUE=(16,49,97);GOLD=(226,190,114);PALE=(255,233,188);IVORY=(249,243,228);GREEN=(28,76,61);RED=(128,47,54);ICE=(173,211,239)
BEATS=[
 {'start':0.0,'end':2.69825,'mode':'community','caption':'FROM ALL OF US AT YAZZ COMMUNICATION ACADEMY','entrance':'A live YCA community picture glides into a raised gold-edged frame; a short warm reveal supports the personal greeting.','emphasis':'The group receives a gentle camera push and warm highlight; logo remains steady in the corner.','exit':'The community frame lifts back as festive light fills the stage.'},
 {'start':2.69825,'end':5.88916,'mode':'greeting','caption':'MERRY CHRISTMAS • A PROSPEROUS NEW YEAR','entrance':'A deep navy greeting card unfolds between illuminated firs, ornaments and dimensional gifts.','emphasis':'Merry Christmas resolves first; the New Year line follows with a restrained gold sweep.','exit':'Baubles sway outward as the greeting plaque eases away.'},
 {'start':5.88916,'end':7.32467,'mode':'inspired','caption':'STAY INSPIRED','entrance':'A breathing eight-point YCA-style star rises from a polished medallion.','emphasis':'Its soft scale glow and a rising light trail emphasize inspiration without flicker.','exit':'The star glides upward and its glow settles.'},
 {'start':7.32467,'end':8.32846,'mode':'curious','caption':'STAY CURIOUS','entrance':'A dimensional book opens beneath a magnifying lens; fine learning lines resolve across the pages.','emphasis':'The lens sweeps once across the open pages and pauses on a warm point of light.','exit':'The book and lens drift apart into the next beat.'},
 {'start':8.32846,'end':9.0,'mode':'safe','caption':'STAY SAFE','entrance':'An enamel shield and gold lock assemble from separate depth planes.','emphasis':'A calm rim light travels around the shield; no alarm flash or threat imagery.','exit':'The shield scales back as the academy identity arrives at the 9-second cue.'},
 {'start':9.0,'end':DUR,'mode':'academy_lockup','caption':'YAZZ COMMUNICATION ACADEMY • BE INSPIRED • LEARN TODAY • LEAD TOMORROW • SEE YOU IN 2027','entrance':'The original YCA logo and academy name enter at 9 seconds. At 11 seconds the motto appears centered below the name; the entire identity holds. At 14 seconds “SEE YOU IN 2027” joins beneath it and remains through the end.','emphasis':'A gentle highlight passes across the unchanged logo medallion; the motto and final greeting each have their own eased reveal.','exit':'The complete brand lockup remains legible through the narration end and eases out with the scene fade.'},
]

def clamp(x):return max(0,min(1,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def tracked(d,x,y,text,font,fill,spacing=5):
 for c in text:d.text((x,y),c,font=font,fill=fill,anchor='lt');x+=d.textlength(c,font=font)+spacing

def make_background():
 strip=Image.new('RGB',(1,H));vals=[]
 for y in range(H):
  q=y/(H-1);c=tuple(round(NAVY[k]*(1-q)+BLUE[k]*q*.67) for k in range(3));warm=math.exp(-((y-530)/310)**2)*.08
  vals.append(tuple(round(c[k]*(1-warm)+(68,45,35)[k]*warm) for k in range(3)))
 strip.putdata(vals);im=strip.resize((W,H),Image.Resampling.BILINEAR).convert('RGBA')
 glow=Image.new('RGBA',(W,H));d=ImageDraw.Draw(glow);d.ellipse((480,130,1450,1020),fill=(229,179,96,38));glow=glow.filter(ImageFilter.GaussianBlur(160));im=Image.alpha_composite(im,glow)
 return im
BASE=None

def ornaments(im,t):
 d=ImageDraw.Draw(im,'RGBA')
 # Evergreen garland swags at the upper corners; center remains open for typography.
 for side in (-1,1):
  pts=[]
  for j in range(26):
   x=(j/25)*780 if side<0 else W-(j/25)*780;y=int(25+105*math.sin(math.pi*j/25)+9*math.sin(t*.5+j*.4));pts.append((x,y))
  d.line(pts,fill=(48,104,76,220),width=9);d.line([(x,y-5) for x,y in pts],fill=(116,149,91,135),width=3)
  for j in range(0,26,2):
   x,y=pts[j];ang=1 if (j//2)%2==0 else -1
   d.ellipse((x-20,y-11+ang*5,x+6,y+3+ang*5),fill=(32,93,64,235));d.ellipse((x+2,y-4-ang*4,x+24,y+8-ang*4),fill=(43,111,73,225))
 # Hanging shaded ornaments, deliberately clear of the logo and primary title.
 for j,(x,y,r,c) in enumerate([(280,215,37,GOLD),(1640,235,43,RED),(460,150,24,RED),(1470,145,29,GREEN)]):
  yy=y+int(5*math.sin(t*1.1+j));d.line((x,0,x,yy-r),fill=(226,190,114,180),width=2);draw_bauble(im,x,yy,r,c,logo=(j==1))

def draw_bauble(im,cx,cy,r,color,logo=False):
 # Bevelled spherical shading, metallic cap, highlight reflection and engraved rim.
 orb=Image.new('RGBA',(r*3,r*3));od=ImageDraw.Draw(orb);cx0=cy0=r*1.5
 for k in range(r,0,-1):
  q=1-k/r;col=tuple(round(color[i]*(.54+.46*q)+((255-color[i])*.34*(1-q))) for i in range(3))+(255,)
  od.ellipse((cx0-k,cy0-k,cx0+k,cy0+k),fill=col)
 od.ellipse((cx0-r*.68,cy0-r*.75,cx0-r*.18,cy0-r*.22),fill=(255,247,226,155));od.arc((cx0-r*.88,cy0-r*.87,cx0+r*.88,cy0+r*.88),210,330,fill=(255,240,190,180),width=2)
 im.alpha_composite(orb,(int(cx-r*1.5),int(cy-r*1.5)))
 d=ImageDraw.Draw(im,'RGBA');d.rounded_rectangle((cx-r*.30,cy-r-10,cx+r*.30,cy-r+4),radius=4,fill=(189,145,65,255),outline=(255,224,149,255),width=2);d.ellipse((cx-5,cy-r-14,cx+5,cy-r-5),outline=(255,230,166,235),width=2)
 if logo and MED:
  m=MED.resize((int(r*1.05),int(r*1.05)),Image.Resampling.LANCZOS);im.alpha_composite(m,(int(cx-r*.525),int(cy-r*.525)))

def trees(im,t):
 d=ImageDraw.Draw(im,'RGBA')
 for side in (-1,1):
  for j in range(3):
   x=side*(55+j*82);y=755+j*34;h=310-j*35;w=164-j*24
   # layered fir silhouettes with fine branch highlights and sparse lights
   for k in range(4):
    yy=y-h+k*h*.22;ww=w*(1-k*.14);d.polygon([(x,yy-62),(x-ww/2,yy+75),(x+ww/2,yy+75)],fill=(7,33+2*j,31+2*j,215),outline=(64,119,82,140))
    d.line((x,yy-56,x-ww*.28,yy+57),fill=(107,148,101,95),width=2)
   for k in range(5):
    a=(t*.3+k*.21+j*.4)%1;yy=int(y-h*.82+a*h*.72);xx=int(x+(w*.33)*math.sin(a*math.pi*4+j));r=3+(k%2)
    d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(255,218,139,125+int(50*math.sin(t+k)**2)))

def background(t):
 im=BASE.copy();d=ImageDraw.Draw(im,'RGBA')
 # Airborne snow and sparse gold particles establish depth, with slow parallax.
 for j in range(78):
  x=(j*277+int(18*math.sin(t*.35+j)))%W;y=(j*191+int(t*(10+j%6)))%H;r=1+j%3;a=30+(j%4)*14
  d.ellipse((x-r,y-r,x+r,y+r),fill=(242,226,193,a) if j%4 else (247,205,123,a))
 ornaments(im,t);trees(im,t)
 # Ground plane and warm reflection.
 d.line((0,930,W,930),fill=(226,190,114,35),width=1)
 return im

def brand(im,t):
 im.alpha_composite(MED,(58,40));d=ImageDraw.Draw(im,'RGBA');d.line((181,57,181,145),fill=(220,182,104,220),width=2);tracked(d,201,72,'YAZZ COMMUNICATION ACADEMY',MONT,(248,241,223,245),spacing=7);d.line((201,118,674,118),fill=(220,182,104,160),width=2)

def card(layer,box,r=28,top=(27,66,108,248),bottom=(4,18,40,252),edge=(242,205,126,235)):
 x1,y1,x2,y2=map(int,box);w=x2-x1;h=y2-y1;pad=30
 sh=Image.new('RGBA',(w+60,h+60));sd=ImageDraw.Draw(sh);sd.rounded_rectangle((pad+12,pad+18,pad+w+12,pad+h+18),radius=r,fill=(0,0,0,125));sh=sh.filter(ImageFilter.GaussianBlur(18));layer.alpha_composite(sh,(x1-pad,y1-pad))
 grad=Image.new('RGBA',(w,h));gp=grad.load()
 for y in range(h):
  q=y/max(1,h-1);c=tuple(round(top[k]*(1-q)+bottom[k]*q) for k in range(4))
  for x in range(w):gp[x,y]=c
 mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255);layer.alpha_composite(Image.composite(grad,Image.new('RGBA',(w,h)),mask),(x1,y1))
 d=ImageDraw.Draw(layer);d.rounded_rectangle((x1,y1,x2,y2),radius=r,outline=edge,width=3);d.line((x1+r,y1+2,x2-r,y1+2),fill=(255,241,201,145),width=2);d.line((x2-2,y1+r,x2-2,y2-r),fill=(117,173,220,110),width=2)

def gift(layer,x,y,s=1,color=RED,pulse=0):
 d=ImageDraw.Draw(layer,'RGBA');w=180*s;h=124*s
 d.polygon([(x-w/2,y),(x+w/2,y),(x+w/2+20*s,y+20*s),(x-w/2+20*s,y+20*s)],fill=(68,44,35,180));d.rectangle((x-w/2,y,x+w/2,y+h),fill=color,outline=(255,224,151,245),width=max(2,int(3*s)));d.polygon([(x+w/2,y),(x+w/2+20*s,y+20*s),(x+w/2+20*s,y+h+20*s),(x+w/2,y+h)],fill=(63,43,38,210));d.rectangle((x-14*s,y,x+14*s,y+h),fill=(237,198,113,255));d.rectangle((x-w/2,y+36*s,x+w/2,y+52*s),fill=(237,198,113,255));d.arc((x-58*s,y-41*s,x-4*s,y+11*s),185,345,fill=(255,226,157,255),width=max(3,int(8*s)));d.arc((x+4*s,y-41*s,x+58*s,y+11*s),195,355,fill=(255,226,157,255),width=max(3,int(8*s)));d.ellipse((x-8*s,y-8*s,x+8*s,y+8*s),fill=(255,232,179,255))

def star(d,cx,cy,r,col,phase=0):
 pts=[]
 for k in range(10):
  rr=r if k%2==0 else r*.40;a=-math.pi/2+k*math.pi/5+phase*.02;pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
 d.polygon(pts,fill=col);d.ellipse((cx-r*.24,cy-r*.24,cx+r*.24,cy+r*.24),fill=(255,249,225,145))

def photo_stage(layer,u,p,frame_idx):
 d=ImageDraw.Draw(layer,'RGBA');x,y,w,h=250,192,1420,650;f=ease(p/.42);ww=w*(.95+.05*f);hh=h*(.95+.05*f);xx=960-ww/2;yy=y+(1-f)*40
 # Fixed 16:9 live community insert, gently moving inside the independent gold frame.
 im=Image.open(COMM/f'frame_{frame_idx+1:04d}.jpg').convert('RGB');im=ImageEnhance.Color(im).enhance(.88);im=ImageEnhance.Contrast(im).enhance(1.05);im=im.resize((int(ww-32),int((ww-32)*9/16)),Image.Resampling.LANCZOS)
 # Crop to panel bounds with centered slow drift; mild navy wash keeps the photo integrated.
 # Build the raised frame first so its glass surface does not darken the live-action image.
 card(layer,(xx,yy,xx+ww,yy+hh),r=27,top=(24,60,96,100),bottom=(6,18,39,110))
 ph=int(hh-32);pw=int(ww-32);im=im.resize((pw,ph),Image.Resampling.LANCZOS);im=ImageEnhance.Brightness(im).enhance(1.06).convert('RGBA');wash=Image.new('RGBA',im.size,(9,20,37,12));im=Image.alpha_composite(im,wash)
 mask=Image.new('L',(pw,ph));ImageDraw.Draw(mask).rounded_rectangle((0,0,pw-1,ph-1),radius=18,fill=255);im.putalpha(mask);layer.alpha_composite(im,(int(xx+16),int(yy+16)))
 d=ImageDraw.Draw(layer,'RGBA');d.rounded_rectangle((xx,yy,xx+ww,yy+hh),radius=27,outline=(242,205,126,235),width=3);d.line((xx+27,yy+2,xx+ww-27,yy+2),fill=(255,241,201,145),width=2)
 # Dark glass caption plate over lower image edge.
 d=ImageDraw.Draw(layer,'RGBA');d.rounded_rectangle((250,730,1670,814),radius=23,fill=(2,14,31,238),outline=(230,192,116,230),width=2);d.line((278,733,1642,733),fill=(255,241,201,115),width=2);caption_font=ImageFont.truetype(str(F/'Cinzel-600.ttf'),38);d.text((960,772),'FROM ALL OF US AT YAZZ COMMUNICATION ACADEMY',font=caption_font,fill=IVORY,anchor='mm')

def greeting_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');f=ease(p/.4);card(layer,(285,260,1635,724),r=38,top=(24,62,103,250),bottom=(4,17,39,252))
 # festive radial engraving behind the title
 for j in range(24):
  a=2*math.pi*j/24+u*.01;x1=960+285*math.cos(a);y1=452+125*math.sin(a);x2=960+385*math.cos(a);y2=452+195*math.sin(a);d.line((x1,y1,x2,y2),fill=(226,190,114,32),width=2)
 d.ellipse((820,325,1100,605),outline=(226,190,114,100),width=2);d.ellipse((840,345,1080,585),outline=(156,195,227,90),width=2)
 d.text((960,397),'MERRY CHRISTMAS',font=CIN,fill=(255,240,207,255),anchor='mt',stroke_width=1,stroke_fill=(75,49,35,210))
 d.line((560,493,1360,493),fill=(226,190,114,210),width=2);d.ellipse((945,485,975,501),fill=(255,228,161,255))
 d.text((960,540),'AND A PROSPEROUS NEW YEAR',font=CINSM,fill=(246,211,143,255),anchor='mt')
 # large shaded baubles and dimensional gifts frame the holiday card.
 draw_bauble(layer,345,360,72,GOLD);draw_bauble(layer,1570,390,80,RED);draw_bauble(layer,480,755,42,GREEN);draw_bauble(layer,1450,735,46,GOLD)
 gift(layer,418,810,.84,RED);gift(layer,1500,805,.90,GREEN)
 # animated festive sweep resolves from left to right.
 sx=int(370+u/max(.1,BEATS[1]['end']-BEATS[1]['start'])*1160);d.line((sx,283,sx-65,720),fill=(255,231,179,70),width=3)

def icon_star_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');f=ease(p/.35);cx=960;cy=425;r=190*(.85+.15*f)*(1+.025*math.sin(u*3)**2)
 d.ellipse((cx-275,cy-275,cx+275,cy+275),fill=(8,31,58,220),outline=(228,193,121,245),width=5);d.ellipse((cx-248,cy-248,cx+248,cy+248),outline=(143,187,223,145),width=2)
 for j in range(12):
  a=2*math.pi*j/12+u*.07;rr=225;x=cx+rr*math.cos(a);y=cy+rr*math.sin(a);d.ellipse((x-4,y-4,x+4,y+4),fill=(255,225,154,130))
 star(d,cx,cy,r,(255,224,149,255),u);d.arc((cx-340,cy-330,cx+340,cy+330),205,335,fill=(230,191,111,150),width=3)

def curiosity(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');f=ease(p/.30);cx=960;cy=446;scale=.85+.15*f
 # raised open book with layered page and spine geometry
 d.polygon([(cx,cy+143),(cx-345,cy+72),(cx-318,cy-142),(cx,cy-82)],fill=(14,46,81,255),outline=(242,209,138,255));d.polygon([(cx,cy+143),(cx+345,cy+72),(cx+318,cy-142),(cx,cy-82)],fill=(19,58,96,255),outline=(242,209,138,255));d.line((cx,cy-82,cx,cy+143),fill=(255,239,199,230),width=5)
 for j in range(4):
  y=cy-64+j*39;d.line((cx-282,y,cx-53,y+38),fill=(151,190,218,195),width=3);d.line((cx+53,y+38,cx+282,y),fill=(151,190,218,195),width=3)
 # Lens moves across the page and rests on a highlighted learning detail.
 q=clamp(u/.55);lx=int(cx-200+400*q);ly=cy-35;d.ellipse((lx-77,ly-77,lx+77,ly+77),fill=(10,38,68,90),outline=(255,222,146,250),width=7);d.ellipse((lx-60,ly-60,lx+60,ly+60),outline=(171,214,240,195),width=2);d.line((lx+54,ly+55,lx+125,ly+128),fill=(255,222,146,255),width=13)
 for k in range(4):d.ellipse((cx-145+k*95,cy+12,cx-132+k*95,cy+25),fill=(255,226,157,205))

def safe_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=415;sc=.92+.08*ease(p/.30);glow=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(glow);gd.ellipse((cx-310,cy-330,cx+310,cy+340),fill=(76,145,190,55));glow=glow.filter(ImageFilter.GaussianBlur(70));layer.alpha_composite(glow)
 pts=[(cx,cy-264),(cx+212,cy-190),(cx+190,cy+40),(cx+112,cy+174),(cx,cy+260),(cx-112,cy+174),(cx-190,cy+40),(cx-212,cy-190)];d=ImageDraw.Draw(layer,'RGBA');d.polygon([(x+18,y+24) for x,y in pts],fill=(0,0,0,130));d.polygon(pts,fill=(14,50,88,255),outline=(255,220,143,255),width=7);d.line(pts+[pts[0]],fill=(153,202,236,190),width=3,joint='curve')
 # prominent raised lock, calm fixed light rather than flicker
 d.arc((cx-83,cy-150,cx+83,cy+69),180,360,fill=(0,0,0,135),width=27);d.arc((cx-79,cy-160,cx+79,cy+58),180,360,fill=(249,215,139,255),width=22);d.line((cx-79,cy-51,cx-79,cy+30),fill=(249,215,139,255),width=21);d.line((cx+79,cy-51,cx+79,cy+30),fill=(249,215,139,255),width=21);d.rounded_rectangle((cx-135,cy+12,cx+135,cy+201),radius=34,fill=(9,38,70,255),outline=(255,225,151,255),width=5);d.ellipse((cx-24,cy+73,cx+24,cy+121),fill=(255,233,183,255));d.polygon([(cx-18,cy+110),(cx+18,cy+110),(cx+30,cy+163),(cx-30,cy+163)],fill=(255,233,183,255))

def academy_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=370;f=ease(p/.35)
 d.ellipse((cx-285,cy-275,cx+285,cy+295),fill=(7,29,55,225),outline=(235,198,122,255),width=6);d.ellipse((cx-258,cy-248,cx+258,cy+268),outline=(150,192,224,155),width=2)
 sz=int(470*(.94+.06*f));m=MED.resize((sz,sz),Image.Resampling.LANCZOS);layer.alpha_composite(m,(cx-sz//2,cy-sz//2))
 d=ImageDraw.Draw(layer,'RGBA');academy_font=ImageFont.truetype(str(F/'Cinzel-600.ttf'),54);d.text((cx,cy+330),'YAZZ COMMUNICATION ACADEMY',font=academy_font,fill=IVORY,anchor='mt');d.line((cx-525,cy+411,cx+525,cy+411),fill=(226,190,114,190),width=2)

def motto_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;ys=[325,455,585];phrases=['BE INSPIRED','LEARN TODAY','LEAD TOMORROW'];duration=BEATS[6]['end']-BEATS[6]['start'];q=u/duration
 for j,(y,phrase) in enumerate(zip(ys,phrases)):
  enter=ease((u-j*.16)/.25);active=clamp((q-j*.31)/.31);alpha=int(100+155*active)
  x=960+int((1-enter)*(-90 if j%2==0 else 90));card(layer,(475,y,1445,y+90),r=18,top=(18,49,82,235),bottom=(4,18,39,245),edge=(229,191,114,150+int(90*active)))
  d=ImageDraw.Draw(layer,'RGBA');d.text((x,y+45),phrase,font=BOLD,fill=(255,241,209,alpha),anchor='mm')
  # Each motto phrase has its own sequential sweep and bright edge.
  sx=int(510+clamp((u-j*.31)/.35)*880);d.line((sx,y+9,sx,y+81),fill=(255,229,165,50+int(150*active)),width=2)

def see_stage(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=415;f=ease(p/.30)
 d.arc((cx-475,cy-350,cx+475,cy+430),190,350,fill=(226,190,114,195),width=5);d.arc((cx-450,cy-326,cx+450,cy+406),190,350,fill=(143,190,227,115),width=2)
 # Perspective road converges into 2027 plaque.
 for x in range(360,1561,200):d.line((cx,cy+75,x,805),fill=(226,190,114,55),width=2)
 for j in range(5):d.line((510,520+j*j*19,1410,520+j*j*19),fill=(145,188,223,35),width=1)
 card(layer,(485,255,1435,585),r=33,top=(24,62,103,252),bottom=(5,19,42,255));d=ImageDraw.Draw(layer,'RGBA');d.text((960,297),'SEE YOU IN',font=SMALL,fill=(226,190,114,245),anchor='mt');d.text((960,351),'2027',font=CINLG,fill=(255,239,202,255),anchor='mt');star(d,960,225,25,(255,223,146,230),u)

def endcard(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=345;f=ease(p/.45)
 # final plaque with balanced logo, academy, motto and greeting
 card(layer,(300,150,1620,876),r=42,top=(22,57,96,249),bottom=(4,17,38,254))
 for j in range(2):d.arc((430-j*24,170-j*24,1490+j*24,850+j*24),195,345,fill=(228,190,112,100-j*26),width=2)
 sz=int(190*(.9+.1*f));layer.alpha_composite(MED.resize((sz,sz),Image.Resampling.LANCZOS),(cx-sz//2,cy-sz//2))
 d=ImageDraw.Draw(layer,'RGBA');d.text((cx,cy+120),'YAZZ COMMUNICATION ACADEMY',font=CINSM,fill=IVORY,anchor='mt');d.line((520,cy+186,1400,cy+186),fill=(226,190,114,190),width=2)
 d.text((cx,cy+214),'BE INSPIRED  •  LEARN TODAY  •  LEAD TOMORROW',font=SMALL,fill=(236,211,160,245),anchor='mt')
 d.text((cx,cy+280),'MERRY CHRISTMAS  •  PROSPEROUS NEW YEAR',font=BOLD,fill=(255,237,198,250),anchor='mt')
 d.text((cx,cy+329),'SEE YOU IN 2027',font=CINSM,fill=(242,202,126,250),anchor='mt')
 # Small elegant foliage and ornaments at plaque corners.
 for side in (-1,1):
  x=cx+side*550;draw_bauble(layer,x,cy+34,46,GOLD if side<0 else RED)
  for j in range(5):
   xx=x+side*j*18;yy=cy+425+j*18;d.ellipse((xx-18,yy-5,xx+18,yy+7),fill=(37,94,65,210))

def caption(layer,text,y):
 d=ImageDraw.Draw(layer,'RGBA');card(layer,(690,y,1230,y+76),r=20,top=(17,49,82,238),bottom=(4,17,39,248));d=ImageDraw.Draw(layer,'RGBA');d.text((960,y+38),text,font=CINSM,fill=(255,238,204,255),anchor='mm')

def brand_lockup(layer,t,p):
 # One persistent layout: the brand remains fixed while the motto and farewell
 # join it at their approved cue marks. The original medallion art is reused.
 d=ImageDraw.Draw(layer,'RGBA');cx=960
 entry=ease((t-9.0)/.46);scale=.84+.16*entry
 cy=308
 r=214*scale
 # Fine double rim and quiet engraved arc keep the identity centered and festive.
 d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(6,25,49,235),outline=(235,198,122,250),width=6)
 d.ellipse((cx-r+17,cy-r+17,cx+r-17,cy+r-17),outline=(150,192,224,170),width=2)
 d.arc((cx-r-17,cy-r-20,cx+r+17,cy+r+20),207,332,fill=(255,230,166,155),width=3)
 med_size=int(356*scale);med=MED.resize((med_size,med_size),Image.Resampling.LANCZOS)
 layer.alpha_composite(med,(cx-med_size//2,cy-med_size//2))
 d=ImageDraw.Draw(layer,'RGBA')
 # School name arrives with the logo and stays at this same position until fade-out.
 name_alpha=int(255*entry)
 name_font=ImageFont.truetype(str(F/'Cinzel-600.ttf'),52)
 d.text((cx,553),'YAZZ COMMUNICATION ACADEMY',font=name_font,fill=(249,243,228,name_alpha),anchor='mt',stroke_width=1,stroke_fill=(4,16,33,int(150*entry)))
 d.line((cx-475,625,cx+475,625),fill=(226,190,114,int(180*entry)),width=2)
 d.ellipse((cx-6,619,cx+6,631),fill=(255,227,159,int(230*entry)))
 # Motto begins exactly at 11 s, centered immediately underneath the academy name.
 mq=ease((t-11.0)/.42)
 if mq>0:
  motto_font=ImageFont.truetype(str(F/'Cinzel-600.ttf'),36)
  my=680+int((1-mq)*14)
  d.text((cx,my),'BE INSPIRED  •  LEARN TODAY  •  LEAD TOMORROW',font=motto_font,fill=(255,235,190,int(255*mq)),anchor='mm',stroke_width=1,stroke_fill=(4,16,33,int(140*mq)))
  # A single restrained light sweep emphasizes the motto as it resolves.
  if mq<1:
   sx=int(cx-450+900*mq);d.line((sx,653,sx-10,705),fill=(255,232,179,int(125*(1-mq))),width=2)
 # At 14 s, add the farewell beneath the held identity; it remains visible to scene end.
 sq=ease((t-14.0)/.40)
 if sq>0:
  sy=760+int((1-sq)*20)
  d.text((cx,sy),'SEE YOU IN 2027',font=CINSM,fill=(246,211,143,int(255*sq)),anchor='mm',stroke_width=1,stroke_fill=(4,16,33,int(150*sq)))
  if sq<1:
   d.arc((cx-435,sy-51,cx+435,sy+51),200,340,fill=(255,225,151,int(150*(1-sq))),width=2)

def plate_for(t,idx,beat):
 u=t-beat['start'];m=beat['mode'];layer=Image.new('RGBA',(W,H))
 p=clamp(u/max(.001,beat['end']-beat['start']))
 if m=='community':
  ix=min(65,max(0,int(t/BEATS[0]['end']*65)));photo_stage(layer,u,p,ix)
 elif m=='greeting':greeting_stage(layer,u,p)
 elif m=='inspired':
  icon_star_stage(layer,u,p);caption(layer,'STAY INSPIRED',730)
 elif m=='curious':
  curiosity(layer,u,p);caption(layer,'STAY CURIOUS',730)
 elif m=='safe':
  safe_stage(layer,u,p);caption(layer,'STAY SAFE',730)
 elif m=='academy_lockup':brand_lockup(layer,t,p)
 return layer

def compose(t,idx,beat):
 u=t-beat['start'];dur=beat['end']-beat['start'];fi=ease(u/.34);fo=ease((dur-u)/.30)
 plate=plate_for(t,idx,beat)
 if beat['mode']=='academy_lockup':
  # The lockup carries its own cue-aligned internal reveals; avoid adding a
  # second entrance fade that would delay the academy identity beyond 9.0 s.
  zoom=1.0;dx=0;alpha=fo
 else:
  alpha=min(fi,fo);zoom=.93+.07*fi;direction=-1 if idx%2==0 else 1;dx=direction*35*(1-fi)-direction*18*(1-fo)
 a=1/zoom;ox=(W/2-dx-W/2*zoom)/zoom;oy=(H/2-H/2*zoom)/zoom
 plate=plate.transform((W,H),Image.Transform.AFFINE,(a,0,ox,0,a,oy),resample=Image.Resampling.BICUBIC);plate.putalpha(plate.getchannel('A').point(lambda x:int(x*alpha)))
 im=background(t);im.alpha_composite(plate);brand(im,t)
 # Opening and closing fades mirror the neighboring scenes.
 fade=min(clamp(t/.20),clamp((DUR-t)/.26))
 if fade<1:im=Image.blend(Image.new('RGBA',(W,H),(1,6,16,255)),im,fade)
 return im.convert('RGB')

def main():
 global MED,BASE
 FR.mkdir(parents=True,exist_ok=True);PRE.mkdir(parents=True,exist_ok=True)
 if any(FR.iterdir()):raise SystemExit('Refusing to overwrite existing Scene 5 V4 frames')
 if len(list(COMM.glob('frame_*.jpg')))<65:raise SystemExit('Missing derived silent community frame sequence')
 MED=Image.open(LOGO).convert('RGBA').resize((112,112),Image.Resampling.LANCZOS);BASE=make_background()
 for i in range(NFR):
  t=i/FPS;idx=next(j for j,b in enumerate(BEATS) if b['start']<=t<b['end']);compose(t,idx,BEATS[idx]).save(FR/f'frame_{i:04d}.jpg',quality=91)
 samples=[.25,2.85,5.65,7.65,8.7,9.0,9.35,10.5,10.95,11.1,12.5,13.9,14.0,14.2,14.8,15.4,15.7]
 cw,ch,gap,pad=480,270,14,18;cols=2;rows=math.ceil(len(samples)/cols);sheet=Image.new('RGB',(pad*2+cols*cw+gap,pad*2+rows*(ch+27)),(5,13,27));d=ImageDraw.Draw(sheet);sf=ImageFont.truetype(str(F/'Montserrat-500.ttf'),18)
 for j,t in enumerate(samples):
  ix=min(NFR-1,round(t*FPS));thumb=Image.open(FR/f'frame_{ix:04d}.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);x=pad+(j%cols)*(cw+gap);y=pad+(j//cols)*(ch+27);sheet.paste(thumb,(x,y));d.text((x,y+ch+2),f'{t:.2f} s',font=sf,fill=GOLD)
 sheet.save(PRE/'scene_05_v5_timed_lockup_refined_contact_sheet.jpg',quality=94)
 meta={'scene':'05','version':'v5-timed-lockup','title':'Christmas and New Year Greetings','duration_source_seconds':DUR,'frames':NFR,'fps':FPS,'picture_duration':NFR/FPS,'resolution':[W,H],'beats':BEATS,'source_media':'User-provided community video 20260328_121721.mp4 used silently for the opening community shot; source audio excluded.','logo':'Exact Scene 1 medallion PNG reused unchanged in a centered 428 px gold and glass medallion.','animation':'From 9.0 s the logo and academy name enter and hold to 11.0 s; at 11.0 s the centered motto reveals directly below the name; logo, name and motto hold through 14.0 s. At 14.0 s See You in 2027 reveals below the motto and holds to scene end.','audio':'Original narration preserved; same subtle piano bed carried through from prior scenes; no additional music or sound effects.'}
 (HERE/'scene_05_v5_timed_lockup_refined_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n');print(f'Rendered Scene 5 V5 timed brand lockup: {NFR} frames at {FPS} fps')
if __name__=='__main__':main()
