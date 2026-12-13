#!/usr/bin/env python3
"""Render Scene 3's script-led cybersecurity motion graphics using Termux Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, json

R=Path(__file__).resolve().parents[1]
W,H,FPS=1920,1080,24
DUR=17.162449
NFR=412
HERE=R/'scenes/scene_03_cybersecurity'
FR=HERE/'frames_v1'
PRE=R/'exports/previews'
LOGO=R/'scenes/scene_01_intro/build/logo_medallion_1024.png'
FONTS=R/'assets/fonts'
MONT=ImageFont.truetype(str(FONTS/'Montserrat-500.ttf'),25)
SMALL=ImageFont.truetype(str(FONTS/'Montserrat-500.ttf'),20)
MONT36=ImageFont.truetype(str(FONTS/'Montserrat-500.ttf'),36)
MONT26=ImageFont.truetype(str(FONTS/'Montserrat-500.ttf'),26)
MONT25B=ImageFont.truetype(str(FONTS/'Montserrat-600.ttf'),25)
MONT20=SMALL
CINZEL=ImageFont.truetype(str(FONTS/'Cinzel-600.ttf'),55)
CINZEL112=ImageFont.truetype(str(FONTS/'Cinzel-600.ttf'),112)
CINZEL43=ImageFont.truetype(str(FONTS/'Cinzel-600.ttf'),43)
IVORY=(248,241,223); GOLD=(226,190,114); NAVY=(3,13,30); ROYAL=(18,55,108)
BEATS=[
 {'start':0.0,'end':4.684,'caption':'SAFETY MATTERS','mode':'safety'},
 {'start':4.684,'end':6.202,'caption':'PROTECT YOUR PASSWORDS','mode':'password'},
 {'start':6.202,'end':7.616,'caption':'THINK BEFORE YOU CLICK','mode':'click'},
 {'start':7.616,'end':9.794,'caption':'KEEP YOUR PERSONAL INFORMATION PRIVATE','mode':'privacy'},
 {'start':9.794,'end':12.397,'caption':'NEVER TRUST EVERY MESSAGE OR LINK','mode':'message'},
 {'start':12.397,'end':DUR,'caption':'DIGITALLY SKILLED. DIGITALLY RESPONSIBLE.','mode':'responsible'},
]

def ease(x):
 x=max(0,min(1,x));return 1-(1-x)**3

def tracked(d,x,y,txt,font,fill,spacing=4):
 for c in txt:
  d.text((x,y),c,font=font,fill=fill,anchor='lt')
  x+=d.textlength(c,font=font)+spacing

def make_base():
 # A reusable navy-to-royal field keeps rendering practical on Android.
 strip=Image.new('RGB',(1,H));strip.putdata([tuple(round(NAVY[k]*(1-ease(y/(H-1)))+ROYAL[k]*ease(y/(H-1))) for k in range(3)) for y in range(H)])
 base=strip.resize((W,H),Image.Resampling.BILINEAR).convert('RGBA')
 glow=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(glow)
 gd.ellipse((390,40,1530,900),fill=(34,104,184,37));glow=glow.filter(ImageFilter.GaussianBlur(115));base=Image.alpha_composite(base,glow)
 d=ImageDraw.Draw(base,'RGBA')
 for x in range(60,W,120):d.line((x,0,x,H),fill=(118,166,219,13),width=1)
 for y in range(35,H,120):d.line((0,y,W,y),fill=(118,166,219,12),width=1)
 for i in range(32):
  x=(i*317)%W;y=(i*191)%760;r=1+(i%2)
  d.ellipse((x-r,y-r,x+r,y+r),fill=(238,211,153,55))
 return base
BASE=None; MED=None; LOWER=None

def bg(t,seed=0):
 im=BASE.copy();d=ImageDraw.Draw(im,'RGBA')
 for i in range(8):
  x=(i*317+seed*157)%W;y=(i*191+seed*83)%760
  pulse=.5+.5*math.sin(t*1.7+i);r=1+int(2*pulse)
  d.ellipse((x-r,y-r,x+r,y+r),fill=(238,211,153,48+int(45*pulse)))
 return im

def draw_bells(im,t):
 # Small brushed-gold bells at top-right carry the Christmas motif without crowding the shield.
 layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer)
 sway=math.sin(t*1.25)*2
 for x,y,sc in [(1772,57,1.0),(1830,74,.82)]:
  x=int(x+sway*sc)
  d.line((x+22,0,x+22,y+6),fill=(226,190,114,150),width=2)
  d.arc((x+13,y-8,x+31,y+11),180,360,fill=(248,220,160,185),width=2)
  # domed bell body, shaded edge and glint
  d.pieslice((x,y,x+44*sc,y+47*sc),180,360,fill=(105,73,34,230),outline=(245,211,132,240),width=2)
  d.rectangle((x,y+23*sc,x+44*sc,y+35*sc),fill=(202,157,76,242),outline=(246,220,155,220),width=1)
  d.ellipse((x+18*sc,y+32*sc,x+27*sc,y+41*sc),fill=(255,223,153,240))
  d.ellipse((x+18*sc,y+39*sc,x+27*sc,y+48*sc),fill=(242,210,139,240))
  d.line((x+10*sc,y+25*sc,x+19*sc,y+14*sc),fill=(255,236,190,200),width=2)
 # understated evergreen sprig and ribbon
 d.line((1766,45,1815,52),fill=(54,112,82,190),width=3)
 for x,y in [(1778,44),(1790,48),(1802,50)]:
  d.ellipse((x-8,y-4,x+3,y+5),fill=(44,105,77,190))
 d.polygon([(1799,54),(1785,50),(1788,57),(1780,62),(1795,60),(1807,66),(1805,58)],fill=(153,49,54,205))
 im.alpha_composite(layer)

def lock_icon(d,cx,cy,s=1,glow=False):
 gold=(235,197,113,255);blue=(12,39,77,255);edge=(254,230,174,255)
 # shadow / outer lock body
 d.rounded_rectangle((cx-78*s,cy-28*s,cx+78*s,cy+105*s),radius=int(23*s),fill=(0,0,0,80),outline=gold,width=max(2,int(4*s)))
 d.arc((cx-48*s,cy-100*s,cx+48*s,cy+25*s),180,360,fill=edge,width=max(4,int(12*s)))
 d.line((cx-48*s,cy-40*s,cx-48*s,cy+2*s),fill=edge,width=max(4,int(12*s)))
 d.line((cx+48*s,cy-40*s,cx+48*s,cy+2*s),fill=edge,width=max(4,int(12*s)))
 d.rounded_rectangle((cx-64*s,cy-4*s,cx+64*s,cy+91*s),radius=int(18*s),fill=(15,44,82,255),outline=gold,width=max(2,int(4*s)))
 d.ellipse((cx-12*s,cy+25*s,cx+12*s,cy+49*s),fill=edge)
 d.polygon([(cx-9*s,cy+43*s),(cx+9*s,cy+43*s),(cx+16*s,cy+68*s),(cx-16*s,cy+68*s)],fill=edge)

def shield(d,cx,cy,s=1,fill=(12,47,92,235)):
 pts=[(cx,cy-180*s),(cx+144*s,cy-124*s),(cx+129*s,cy+28*s),(cx+80*s,cy+112*s),(cx,cy+176*s),(cx-80*s,cy+112*s),(cx-129*s,cy+28*s),(cx-144*s,cy-124*s)]
 d.polygon([(x+9*s,y+14*s) for x,y in pts],fill=(0,0,0,80))
 d.polygon(pts,fill=fill,outline=(244,207,125,255),width=max(3,int(5*s)))
 inner=[(cx,cy-157*s),(cx+121*s,cy-109*s),(cx+108*s,cy+21*s),(cx+65*s,cy+95*s),(cx,cy+150*s),(cx-65*s,cy+95*s),(cx-108*s,cy+21*s),(cx-121*s,cy-109*s)]
 d.line(inner+[inner[0]],fill=(170,211,245,130),width=max(2,int(2*s)),joint='curve')

def card(d,box,fill=(7,23,48,230),outline=(226,190,114,185),r=24,w=2):
 d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)

def draw_scene(im,beat,t,idx):
 d=ImageDraw.Draw(im,'RGBA');u=max(0,t-beat['start']);dur=beat['end']-beat['start'];p=ease(u/min(.75,dur))
 cx,cy=960,440
 if beat['mode']=='safety':
  # Offline home and online device converge behind a single protective shield.
  for x in (390,1490):
   d.ellipse((x-180,cy-178,x+180,cy+182),fill=(16,55,105,55),outline=(147,186,224,95),width=2)
  # home icon
  hx=390;hy=420
  d.polygon([(hx-82,hy-18),(hx,hy-92),(hx+82,hy-18)],fill=(20,54,88,230),outline=(226,190,114,230))
  d.rounded_rectangle((hx-65,hy-22,hx+65,hy+92),radius=5,fill=(13,39,70,230),outline=(226,190,114,220),width=3)
  d.rectangle((hx-18,hy+34,hx+20,hy+92),fill=(4,14,31,220),outline=(207,174,103,180),width=2)
  # device icon
  d.rounded_rectangle((1397,hy-90,1585,hy+53),radius=16,fill=(7,19,40,250),outline=(213,226,237,225),width=4)
  d.rectangle((1410,hy-76,1572,hy+38),fill=(15,47,83,255))
  d.line((1430,hy+70,1550,hy+70),fill=(225,230,240,200),width=5);d.line((1490,hy+53,1490,hy+70),fill=(225,230,240,200),width=5)
  # network line
  d.line((560,cy,812,cy),fill=(108,184,225,180),width=3);d.line((1108,cy,1395,cy),fill=(108,184,225,180),width=3)
  shield(d,cx,cy,.96);lock_icon(d,cx,cy+4,.72)
  for a in range(8):
   ang=a*math.pi/4+u*.25; x=int(cx+224*math.cos(ang));y=int(cy+224*math.sin(ang))
   d.ellipse((x-8,y-8,x+8,y+8),fill=(242,205,125,220))
 elif beat['mode']=='password':
  # A password field and physical keyhole are protected by a dimensional lock.
  card(d,(420,300,1165,560),fill=(4,18,39,240),outline=(117,170,218,190),r=28,w=3)
  tracked(d,475,326,'SECURE SIGN-IN',SMALL,(226,190,114,240),spacing=3)
  d.rounded_rectangle((475,382,1108,492),radius=16,fill=(15,42,76,250),outline=(179,204,229,170),width=2)
  n=10
  for j in range(n):
   x=510+j*55
   d.ellipse((x-7,426-7,x+7,426+7),fill=(249,243,226,245))
  shield(d,1390,433,.78);lock_icon(d,1390,444,.7)
  # Small golden key arcs from the user input toward the shield.
  for j in range(3):
   x=1230+j*48;y=439+math.sin(u*3+j)*12
   d.ellipse((x-4,y-4,x+4,y+4),fill=(244,207,125,225))
 elif beat['mode']=='click':
  # A link waits for inspection; cursor pauses short of the button.
  card(d,(470,278,1450,594),fill=(5,21,45,245),outline=(154,189,224,170),r=28,w=3)
  d.ellipse((520,320,572,372),fill=(20,76,136,245),outline=(239,207,139,230),width=2)
  d.line((534,346,558,346),fill=(248,241,223,245),width=4);d.line((546,334,546,358),fill=(248,241,223,245),width=4)
  tracked(d,610,314,'NEW MESSAGE',SMALL,(211,220,232,225),spacing=3)
  d.text((610,374),'Review the shared document',font=MONT36,fill=IVORY+(255,))
  d.rounded_rectangle((610,443,1240,496),radius=12,fill=(15,45,81,255),outline=(117,171,221,185),width=2)
  d.text((634,453),'academy.example / resource',font=MONT26,fill=(191,218,241,255))
  # magnifier check lens
  lx,ly=1376,392
  d.ellipse((lx-70,ly-70,lx+70,ly+70),fill=(11,41,77,210),outline=(232,197,119,245),width=6)
  d.line((lx+51,ly+52,lx+112,ly+112),fill=(232,197,119,245),width=13)
  d.line((lx-30,ly+2,lx-4,ly+27,lx+39,ly-28),fill=(170,224,196,255),width=9,joint='curve')
  # cursor glides near button, brakes before it
  x=int(1000+190*min(1,u/0.9));y=int(635-115*min(1,u/0.9))
  if u>1.0:x-=int((u-1.0)*18)
  d.polygon([(x,y),(x+4,y+45),(x+16,y+33),(x+31,y+56),(x+41,y+50),(x+26,y+27),(x+45,y+25)],fill=(250,250,246,245),outline=(5,17,34,255))
 elif beat['mode']=='privacy':
  # Personal details sit safely inside a private profile, shielded from the outer network.
  card(d,(460,260,1220,625),fill=(5,20,43,235),outline=(115,166,214,170),r=30,w=3)
  d.ellipse((540,323,650,433),fill=(36,82,126,240),outline=(226,190,114,210),width=3)
  d.ellipse((575,346,615,386),fill=(238,215,169,235));d.arc((554,378,636,445),180,360,fill=(238,215,169,235),width=10)
  d.rounded_rectangle((700,330,1125,359),radius=14,fill=(184,209,231,180))
  d.rounded_rectangle((700,385,1060,406),radius=10,fill=(93,143,194,165))
  d.rounded_rectangle((700,430,1090,451),radius=10,fill=(93,143,194,130))
  d.rounded_rectangle((530,490,1150,575),radius=16,fill=(12,45,83,240),outline=(226,190,114,160),width=2)
  tracked(d,570,516,'PERSONAL DETAILS',SMALL,(226,190,114,240),spacing=2)
  shield(d,1410,439,.83);lock_icon(d,1410,449,.62)
  # Incoming network rays stop at the shield perimeter.
  for j in range(5):
   yy=300+j*67;d.line((1260,yy,1320,yy),fill=(115,185,226,100),width=2)
   d.ellipse((1250,yy-5,1260,yy+5),fill=(226,190,114,180))
 elif beat['mode']=='message':
  # Several incoming cards are reviewed, not blindly followed.
  for j,(y,title,url) in enumerate([(274,'Account notice','secure-account.example'),(390,'Shared file','view-document.example'),(506,'Delivery update','tracking-link.example')]):
   x=360+j*58;alpha=220-j*22
   card(d,(x,y,x+770,y+94),fill=(7,24,51,alpha),outline=(147,181,214,160),r=20,w=2)
   d.ellipse((x+22,y+22,x+68,y+68),fill=(34,76,120,235),outline=(226,190,114,190),width=2)
   d.line((x+33,y+38,x+56,y+38),fill=(244,236,214,220),width=3);d.line((x+33,y+48,x+52,y+48),fill=(244,236,214,170),width=3)
   d.text((x+91,y+12),title,font=MONT25B,fill=IVORY+(255,))
   d.text((x+91,y+49),url,font=MONT20,fill=(170,198,225,245))
  # Gold magnifier and caution mark, calm not alarmist.
  d.ellipse((1430,326,1605,501),fill=(13,43,77,220),outline=(234,198,119,245),width=5)
  d.line((1576,480,1665,569),fill=(234,198,119,245),width=12)
  d.text((1498,353),'?',font=CINZEL112,fill=(245,213,142,255),anchor='mm')
 elif beat['mode']=='responsible':
  # Human-centred network resolves into an illuminated responsible-use shield.
  cx,cy=960,418
  nodes=[]
  for j in range(10):
   a=2*math.pi*j/10+u*.08;rad=390+18*math.sin(u*1.2+j)
   nodes.append((int(cx+rad*math.cos(a)),int(cy+rad*.58*math.sin(a))))
  for j,(x,y) in enumerate(nodes):
   d.line((x,y,nodes[(j+1)%10][0],nodes[(j+1)%10][1]),fill=(95,164,218,125),width=3)
   d.ellipse((x-31,y-31,x+31,y+31),fill=(11,38,72,245),outline=(232,197,117,235),width=3)
   d.ellipse((x-9,y-19,x+9,y-1),fill=(231,215,184,230));d.arc((x-18,y-4,x+18,y+25),180,360,fill=(231,215,184,230),width=5)
  shield(d,cx,cy,.92);lock_icon(d,cx,cy+8,.62)
  for j in range(4):
   x=780+j*120;y=648+int(8*math.sin(u*2+j))
   d.ellipse((x-3,y-3,x+3,y+3),fill=(255,224,158,220))
 # Common hierarchy and brand lockup.
 draw_bells(im,t);d=ImageDraw.Draw(im,'RGBA')
 im.alpha_composite(MED,(64,44))
 d.line((188,60,188,151),fill=(220,182,104,230),width=2)
 tracked(d,207,73,'YAZZ COMMUNICATION ACADEMY',MONT,(248,241,223,246),spacing=7)
 d.line((207,119,723,119),fill=(220,182,104,175),width=2)
 # Lower third dark wash keeps captions legible on the luminous cyber plate.
 im.alpha_composite(LOWER,(0,795));d=ImageDraw.Draw(im,'RGBA')
 d.line((150,838,1770,838),fill=(226,190,114,180),width=2)
 tracked(d,160,858,'CHRISTMAS 2026     •     DIGITAL SAFETY',SMALL,(226,190,114,245),spacing=2)
 phrase=beat['caption'];font=CINZEL
 if d.textlength(phrase,font=font)>1580:font=CINZEL43
 d.text((158,907),phrase,font=font,fill=(255,247,224,255),anchor='lt',stroke_width=2,stroke_fill=(4,13,28,230))
 return im.convert('RGB')

def main():
 FR.mkdir(parents=True,exist_ok=True);PRE.mkdir(parents=True,exist_ok=True)
 if any(FR.iterdir()):raise SystemExit('Refusing to overwrite existing Scene 3 frames')
 global BASE,MED,LOWER
 BASE=make_base();MED=Image.open(LOGO).convert('RGBA').resize((112,112),Image.Resampling.LANCZOS)
 LOWER=Image.new('RGBA',(W,285));lp=LOWER.load()
 row=[(3,13,30,int(198*(y/284)**1.35)) for y in range(285)]
 for y,col in enumerate(row):
  for x in range(W):lp[x,y]=col
 for i in range(NFR):
  t=i/FPS;idx=next((j for j,x in enumerate(BEATS) if x['start']<=t<x['end']),len(BEATS)-1);beat=BEATS[idx]
  im=bg(t,idx);im=draw_scene(im,beat,t,idx)
  # Subtle navy/black edge fade at opening and close, leaving the narration untouched.
  fade_in=max(0,min(1,t/.28));fade_out=max(0,min(1,(DUR-t)/.30));factor=min(fade_in,fade_out)
  if factor<1:
   im=Image.blend(Image.new('RGB',(W,H),(1,6,16)),im,factor)
  im.save(FR/f'frame_{i:04d}.jpg',quality=90,optimize=True,progressive=True)
 # Contact sheet includes every beat and key transition.
 times=[.35,1.8,3.5,4.9,5.55,6.85,8.7,10.4,11.5,13.2,15.1,16.55]
 thumbs=[]
 for t in times:
  ix=min(NFR-1,round(t*FPS));thumbs.append((t,Image.open(FR/f'frame_{ix:04d}.jpg').convert('RGB')))
 cw,ch,gap,pad=480,270,16,20;cols=2;rows=math.ceil(len(thumbs)/cols)
 sheet=Image.new('RGB',(pad*2+cols*cw+gap,pad*2+rows*(ch+28)),(5,13,27));d=ImageDraw.Draw(sheet)
 sf=ImageFont.truetype(str(FONTS/'Montserrat-500.ttf'),18)
 for j,(t,im) in enumerate(thumbs):
  x=pad+(j%cols)*(cw+gap);y=pad+(j//cols)*(ch+28);sheet.paste(im.resize((cw,ch),Image.Resampling.LANCZOS),(x,y));d.text((x,y+ch+3),f'{t:.2f} s',font=sf,fill=GOLD)
 sheet.save(PRE/'scene_03_v1_contact_sheet.jpg',quality=94)
 meta={'scene':'03','title':'A Gift of Digital Safety','narration':'audio/narration/sc_03.mp3','duration_source_seconds':DUR,'frames':NFR,'fps':FPS,'picture_duration':NFR/FPS,'resolution':[W,H],'beats':BEATS,'timing_basis':'cuts coincide with detected pauses; phrase onset timing is editorial and should be reviewed in playback','logo':'reused exact Scene 1 medallion image; source asset untouched','visual_direction':'premium navy-and-gold cinematic 2.5D cybersecurity; reassuring, non-threatening','source_audio':'not applicable; all picture built from authored vector artwork'}
 (HERE/'scene_03_v1_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n')
 print('Rendered',NFR,'frames; duration',NFR/FPS,'s')
if __name__=='__main__':main()
