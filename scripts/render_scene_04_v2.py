#!/usr/bin/env python3
"""Scene 4 V1: forward-moving 2.5D New Year compositions, authored with Termux Pillow."""
from pathlib import Path
import sys,math,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,str(Path(__file__).resolve().parent))
import render_scene_03_v2 as style
R=Path(__file__).resolve().parents[1];HERE=R/'scenes/scene_04_new_year';FR=HERE/'frames_v2';PRE=R/'exports/previews'
W,H,FPS,DUR,NFR=1920,1080,24,12.199184,293
BEATS=[
 {'start':0.0,'end':2.37637,'caption':'TOWARDS 2027','mode':'horizon','entrance':'A distant horizon opens through a dimensional portal; 2027 rises from the light and the perspective path draws toward it.','emphasis':'The year numerals brighten as a restrained forward lens sweep crosses the horizon.','exit':'The year recedes slightly as the luminous route continues toward the next composition.'},
 {'start':2.37637,'end':5.91023,'caption':'LEARN • INNOVATE • CREATE • LEAD','mode':'journey','entrance':'Four stepped plinths rise in sequence: open book, inventive light form, creative canvas and a leader’s beacon.','emphasis':'Each plinth receives a separate light pulse in a forward-moving progression.','exit':'The four marks converge into a clean rising path.'},
 {'start':5.91023,'end':8.09762,'caption':'FRESH OPPORTUNITIES','mode':'opportunity','entrance':'An architectural doorway unfolds from a layered portal; branching illuminated paths open beyond it.','emphasis':'The central door swings open and a warm ray travels along the new routes.','exit':'The paths extend into the distance and the portal eases out.'},
 {'start':8.09762,'end':9.25846,'caption':'GREATER ACHIEVEMENTS','mode':'achievement','entrance':'A tiered podium builds upward from three shaded blocks; a star-laurel medallion lifts above it.','emphasis':'A focused gold gleam travels up the steps and resolves on the summit star.','exit':'The summit glow softens as the podium shifts back in depth.'},
 {'start':9.25846,'end':10.4891,'caption':'STRONGER PARTNERSHIPS','mode':'partnership','entrance':'Two human-centred emblems arrive from opposite sides and meet across a dimensional bridge.','emphasis':'Their separate orbit lines join into one stable gold connection.','exit':'The connection holds as the objects drift gently outward.'},
 {'start':10.4891,'end':DUR,'caption':'COUNTLESS REASONS TO SMILE','mode':'smile','entrance':'A sculpted smile arc resolves inside a layered gold medallion as stars gather around it.','emphasis':'The orbiting lights settle into a warm, resolved constellation.','exit':'The full tableau eases into a calm gold-and-navy closing hold.'},
]
NAVY=(3,13,30);BLUE=(18,55,108);GOLD=(226,190,114);PALE=(255,232,180);IVORY=(248,241,223);ICE=(170,211,244);MINT=(164,222,194)
F=R/'assets/fonts';FONT_CAP=ImageFont.truetype(str(F/'Cinzel-600.ttf'),42);FONT_SUB=ImageFont.truetype(str(F/'Montserrat-500.ttf'),20);FONT_YEAR=ImageFont.truetype(str(F/'Cinzel-700.ttf'),174);FONT_NUM=ImageFont.truetype(str(F/'Montserrat-600.ttf'),20);FONT_WM=ImageFont.truetype(str(F/'Montserrat-500.ttf'),25)
LOGO=R/'scenes/scene_01_intro/build/logo_medallion_1024.png';MED=None

def clamp(v):return max(0,min(1,v))
def ease(v):v=clamp(v);return v*v*(3-2*v)
def tracked(d,x,y,text,font,fill,spacing=5):
 for ch in text:d.text((x,y),ch,font=font,fill=fill,anchor='lt');x+=d.textlength(ch,font=font)+spacing

def background(t,mode):
 # Navy to twilight-blue gradient with a very low warm band at the horizon.
 strip=Image.new('RGB',(1,H));pix=[]
 for y in range(H):
  q=y/(H-1);base=tuple(round(NAVY[k]*(1-q)+BLUE[k]*q*.72) for k in range(3))
  warm=math.exp(-((y-450)/190)**2)*.10
  pix.append(tuple(round(base[k]*(1-warm)+(59,43,35)[k]*warm) for k in range(3)))
 strip.putdata(pix);im=strip.resize((W,H),Image.Resampling.BILINEAR).convert('RGBA')
 # Diffuse horizon illumination, phase-locked to the scene's forward move.
 glow=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(glow);pulse=.72+.12*math.sin(t*.65)
 gd.ellipse((410,185,1510,785),fill=(229,177,91,int(43*pulse)));glow=glow.filter(ImageFilter.GaussianBlur(145));im=Image.alpha_composite(im,glow)
 d=ImageDraw.Draw(im,'RGBA');vp=(960,440);phase=(t*.16)%1
 # Elegant perspective floor, thin enough to stay behind type and story objects.
 for k in range(-8,9):
  bx=960+k*148;d.line((vp[0],vp[1],bx,850),fill=(112,168,217,20 if k%2 else 28),width=1)
 for j in range(7):
  y=480+j*j*13;d.line((80,y,1840,y),fill=(113,165,211,12+(j%2)*4),width=1)
 # Dynamic converging ribbons carry the eye toward 2027; alternating blue and gold.
 for j in range(12):
  side=-1 if j%2==0 else 1;ex0=side*(860+(j*109)%520);ey0=555+(j*83)%365
  q=(phase+j*.083)%1;spread=.28+.72*q;ex=int(vp[0]+(ex0-vp[0])*spread);ey=int(vp[1]+(ey0-vp[1])*spread)
  col=(226,190,114,17+(j%3)*6) if j%3==0 else (111,172,222,15+(j%3)*5)
  d.line((vp[0],vp[1],ex,ey),fill=col,width=1+(j%3==0));r=2+j%3;d.ellipse((ex-r,ey-r,ex+r,ey+r),fill=(255,225,166,38))
 # Restrained stars and falling gold dust.
 for j in range(42):
  x=(j*347+int(13*math.sin(t*.4+j)))%W;y=(j*199+int(8*t*(1+j%4)))%H;r=1+j%3;a=24+(j%4)*10
  d.ellipse((x-r,y-r,x+r,y+r),fill=(245,215,157,a))
 # Distant low-rise silhouettes frame the new horizon without creating a city stock look.
 for side in (-1,1):
  for j in range(5):
   x=side*(130+j*88);w=40+(j*13)%38;h=65+(j*31)%88;y=505-h
   d.rectangle((x-w//2,y,x+w//2,510),fill=(4,17,37,105),outline=(80,132,185,40),width=1)
   for wy in range(y+16,500,22):d.rectangle((x-5,wy,x-1,wy+5),fill=(226,190,114,42))
 # Subtle end darkening.
 vign=Image.new('RGBA',(W,H));vd=ImageDraw.Draw(vign)
 for i in range(12):
  a=7+(11-i)//2;vd.line((0,i,W,i),fill=(0,5,15,a));vd.line((0,H-1-i,W,H-1-i),fill=(0,5,15,a))
 return Image.alpha_composite(im,vign)

def panel(layer,box,r=30,top=(26,68,112,250),bottom=(5,20,43,252),edge=(232,197,119,220)):
 x1,y1,x2,y2=map(int,box);w=x2-x1;h=y2-y1;pad=24
 sh=Image.new('RGBA',(w+48,h+48));sd=ImageDraw.Draw(sh);sd.rounded_rectangle((pad+10,pad+16,pad+w+10,pad+h+16),radius=r,fill=(0,0,0,100));sh=sh.filter(ImageFilter.GaussianBlur(14));layer.alpha_composite(sh,(x1-pad,y1-pad))
 grad=Image.new('RGBA',(w,h));gp=grad.load()
 for y in range(h):
  q=y/max(1,h-1);c=tuple(round(top[k]*(1-q)+bottom[k]*q) for k in range(4))
  for x in range(w):gp[x,y]=c
 mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255)
 layer.alpha_composite(Image.composite(grad,Image.new('RGBA',(w,h)),mask),(x1,y1));d=ImageDraw.Draw(layer)
 d.rounded_rectangle((x1,y1,x2,y2),radius=r,outline=edge,width=2);d.line((x1+r,y1+2,x2-r,y1+2),fill=(255,241,201,130),width=2);d.line((x2-2,y1+r,x2-2,y2-r),fill=(121,174,219,100),width=2)

def year_horizon(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;hy=444;entr=ease(p/.42);scale=.88+.12*entr
 # Forward road and perspective shoulders.
 for side in (-1,1):
  ex=cx+side*690;d.line((cx,hy+15,ex,760),fill=(228,186,108,90),width=3);d.line((cx,hy+22,ex,760),fill=(134,186,227,45),width=1)
 # Floating portal arch, segmented bevel.
 d.arc((cx-440,hy-335,cx+440,hy+385),190,350,fill=(226,190,114,220),width=6)
 d.arc((cx-415,hy-310,cx+415,hy+360),190,350,fill=(144,191,229,115),width=2)
 # Year embossed in a floating glass plaque.
 panel(layer,(cx-355,hy-265,cx+355,hy+42),r=26,top=(22,60,104,246),bottom=(4,18,41,252))
 alpha=230+int(24*math.sin(u*4)**2);d=ImageDraw.Draw(layer,'RGBA');d.text((cx,hy-217),'2027',font=FONT_YEAR,fill=(255,236,191,alpha),anchor='mt',stroke_width=2,stroke_fill=(226,190,114,180))
 tracked(d,cx-154,hy-54,'A NEW DIGITAL FUTURE',FONT_SUB,(197,220,239,225),spacing=3)
 # Focus sweep over the horizon on emphasis.
 q=clamp((u-.55)/.9);sx=int(cx-470+q*940);d.line((sx,hy-320,sx-25,hy+385),fill=(255,233,180,95),width=3)
 # Small star above the year.
 star(cx,hy-340,17, (226,190,114,220),phase=u*1.2)

def star(cx,cy,r,color,phase=0):
 # Draw on an attached active layer for callers via module layer global.
 d=ImageDraw.Draw(ACTIVE,'RGBA');pts=[]
 for k in range(10):
  rr=r if k%2==0 else r*.4;a=-math.pi/2+k*math.pi/5+phase*.015;pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
 d.polygon(pts,fill=color);d.ellipse((cx-r*.35,cy-r*.35,cx+r*.35,cy+r*.35),fill=(255,245,215,125))

def icon_book(d,cx,cy,s=1,glow=0):
 if glow:d.ellipse((cx-110*s,cy-91*s,cx+110*s,cy+100*s),fill=(226,190,114,glow))
 d.polygon([(cx,cy+65*s),(cx-95*s,cy+22*s),(cx-95*s,cy-79*s),(cx,cy-42*s)],fill=(22,68,108,255),outline=(244,210,139,255));d.polygon([(cx,cy+65*s),(cx+95*s,cy+22*s),(cx+95*s,cy-79*s),(cx,cy-42*s)],fill=(13,49,85,255),outline=(244,210,139,255));d.line((cx,cy-42*s,cx,cy+65*s),fill=(255,238,198,210),width=max(2,int(4*s)))
 for k in range(3):d.line((cx-73*s,cy-39*s+k*24*s,cx-22*s,cy-20*s+k*24*s),fill=(159,199,227,205),width=max(1,int(3*s)));d.line((cx+22*s,cy-20*s+k*24*s,cx+72*s,cy-39*s+k*24*s),fill=(159,199,227,205),width=max(1,int(3*s)))
def bulb(d,cx,cy,s=1,glow=0):
 if glow:d.ellipse((cx-120*s,cy-139*s,cx+120*s,cy+103*s),fill=(226,190,114,glow))
 d.ellipse((cx-69*s,cy-115*s,cx+69*s,cy+23*s),fill=(22,64,103,255),outline=(255,221,148,250),width=max(2,int(5*s)));d.arc((cx-38*s,cy-84*s,cx+38*s,cy-4*s),195,345,fill=(255,240,202,240),width=max(2,int(5*s)));d.line((cx-24*s,cy+19*s,cx-15*s,cy+58*s),fill=(255,222,148,255),width=max(2,int(6*s)));d.line((cx+24*s,cy+19*s,cx+15*s,cy+58*s),fill=(255,222,148,255),width=max(2,int(6*s)));d.line((cx-19*s,cy+61*s,cx+19*s,cy+61*s),fill=(255,222,148,255),width=max(2,int(5*s)))
 for a in range(0,360,45):
  x1=cx+90*s*math.cos(math.radians(a));y1=cy-46*s+90*s*math.sin(math.radians(a));x2=cx+112*s*math.cos(math.radians(a));y2=cy-46*s+112*s*math.sin(math.radians(a));d.line((x1,y1,x2,y2),fill=(243,207,128,225),width=max(1,int(3*s)))
def canvas_icon(d,cx,cy,s=1,glow=0):
 if glow:d.ellipse((cx-120*s,cy-120*s,cx+120*s,cy+120*s),fill=(226,190,114,glow))
 d.polygon([(cx-81*s,cy-65*s),(cx+63*s,cy-85*s),(cx+85*s,cy+63*s),(cx-60*s,cy+83*s)],fill=(15,53,92,255),outline=(250,219,150,250));d.line((cx-48*s,cy+42*s,cx-7*s,cy-24*s,cx+13*s,cy+9*s,cx+42*s,cy-43*s),fill=(181,224,245,245),width=max(2,int(7*s)),joint='curve');d.ellipse((cx+20*s,cy-50*s,cx+41*s,cy-29*s),fill=(255,221,143,250))
def leader_icon(d,cx,cy,s=1,glow=0):
 if glow:d.ellipse((cx-112*s,cy-119*s,cx+112*s,cy+109*s),fill=(226,190,114,glow))
 # beacon, human silhouette and elevated path
 d.polygon([(cx,cy-111*s),(cx+90*s,cy-70*s),(cx+90*s,cy+10*s),(cx,cy+58*s),(cx-90*s,cy+10*s),(cx-90*s,cy-70*s)],fill=(13,47,83,255),outline=(255,221,145,245));d.ellipse((cx-23*s,cy-70*s,cx+23*s,cy-24*s),fill=(244,222,179,255));d.arc((cx-55*s,cy-24*s,cx+55*s,cy+81*s),185,355,fill=(244,222,179,255),width=max(4,int(11*s)));d.line((cx-92*s,cy+78*s,cx+91*s,cy+78*s),fill=(255,224,147,240),width=max(2,int(4*s)))

def journey(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');xs=[400,775,1150,1520];cy=433
 # Perspective terraces lift toward the right and toward the horizon.
 for j,x in enumerate(xs):
  q=ease((u-(.10+j*.19))/.34);y=cy+(3-j)*26+int((1-q)*100);w=270;h=42
  d.polygon([(x-w//2,y),(x+w//2,y),(x+w//2+42,y+30),(x-w//2+42,y+30)],fill=(8,31,59,220));d.polygon([(x-w//2,y),(x+w//2,y),(x+w//2,y+h),(x-w//2,y+h)],fill=(16,48,80,230),outline=(153,192,224,115));d.line((x-w//2,y+2,x+w//2,y+2),fill=(236,196,116,170),width=2)
  # Four objects appear and emphasize in keyword order.
  strength=30+int(95*math.sin(math.pi*clamp((u-(.15+j*.55))/.8))**2)
  if j==0:icon_book(d,x,y-89*q,.72*q,strength)
  elif j==1:bulb(d,x,y-100*q,.68*q,strength)
  elif j==2:canvas_icon(d,x,y-92*q,.75*q,strength)
  else:leader_icon(d,x,y-95*q,.72*q,strength)
  label=['LEARN','INNOVATE','CREATE','LEAD'][j];d.text((x,y+52),label,font=FONT_NUM,fill=(226,190,114,210),anchor='mt')
 # Continuous gold wayfinding thread links the four ideas.
 pts=[]
 for j,x in enumerate(xs):pts.append((x,cy+(3-j)*26+10))
 d.line(pts,fill=(241,204,124,125),width=3)

def opportunity(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=410;op=ease(p/.48)
 # Raised portal surround with a bright, layered opening and visible depth planes.
 w=430*op;h=380*op;x1=cx-w/2;y1=cy-h/2
 halo=Image.new('RGBA',(W,H));hd=ImageDraw.Draw(halo);hd.ellipse((cx-320,cy-315,cx+320,cy+325),fill=(236,177,91,int(38+48*op)));halo=halo.filter(ImageFilter.GaussianBlur(62));layer.alpha_composite(halo)
 d=ImageDraw.Draw(layer,'RGBA')
 d.polygon([(x1,y1),(cx+w/2,y1),(cx+w/2+74*op,y1+43*op),(x1+74*op,y1+43*op)],fill=(45,87,127,230));d.polygon([(cx+w/2,y1),(cx+w/2+74*op,y1+43*op),(cx+w/2+74*op,y1+h+43*op),(cx+w/2,y1+h)],fill=(5,23,46,245))
 # Recessed illuminated chamber: horizon glow, tiny skyline and stepping stones.
 d.rounded_rectangle((x1+34*op,y1+33*op,cx+w/2-34*op,cy+h/2-28*op),radius=8,fill=(8,34,63,255),outline=(115,170,212,145),width=2)
 inner=(x1+45*op,y1+44*op,cx+w/2-45*op,cy+h/2-38*op);d.rectangle(inner,fill=(18,53,83,255))
 # Small warm horizon inside the portal, a lit route, and deliberate distance detail.
 hx=int(cx-80*op);hy=int(cy+3*op);d.ellipse((hx-114*op,hy-95*op,hx+114*op,hy+135*op),fill=(223,163,91,int(94*op)))
 for j in range(5):
  bx=int(cx+(-120+j*51)*op);bh=int((36+(j*19)%54)*op);d.rectangle((bx-13*op,hy-bh,bx+13*op,hy),fill=(8,29,53,200),outline=(151,184,209,80))
 # Three illuminated perspective steps draw the eye into the scene.
 for j in range(3):
  sy=int(cy+55*op+j*34*op);sw=(42+j*39)*op;d.polygon([(cx-sw,sy),(cx+sw,sy),(cx+sw+18*op,sy+13*op),(cx-sw+18*op,sy+13*op)],fill=(31,77,111,235),outline=(238,197,119,185))
 # Door leaf swings into depth; a warm seam appears as it opens.
 angle=math.sin(min(1,u/.8)*math.pi/2);hinge=x1+28*op;doorx=hinge+int(160*op*angle)
 d.polygon([(hinge,y1+22*op),(doorx,y1+39*op),(doorx,cy+h/2-28*op),(hinge,cy+h/2-14*op)],fill=(17,58,94,255),outline=(225,194,131,230));d.line((hinge+8*op,y1+38*op,hinge+8*op,cy+h/2-25*op),fill=(147,193,226,110),width=max(1,int(2*op)));d.ellipse((doorx-10*op,cy-4*op,doorx-4*op,cy+2*op),fill=(255,224,151,255))
 # Light spills onto the floor and divides into clearly visible routes.
 beam=Image.new('RGBA',(W,H));bd=ImageDraw.Draw(beam);bd.polygon([(cx-50*op,cy+90*op),(cx+70*op,cy+90*op),(cx+490*op,cy+365*op),(cx-430*op,cy+365*op)],fill=(255,201,107,int(44+72*angle)));beam=beam.filter(ImageFilter.GaussianBlur(34));layer.alpha_composite(beam)
 d=ImageDraw.Draw(layer,'RGBA');d.line((cx,cy+110*op,cx,cy+250*op),fill=(255,224,151,230),width=max(2,int(4*op)))
 for j,side in enumerate((-1,1)):
  ex=cx+side*(270+j*70);ey=cy+205+j*38;d.line((cx,cy+165,ex,ey),fill=(136,199,237,225),width=4);d.ellipse((ex-17,ey-17,ex+17,ey+17),fill=(10,38,67,255),outline=(255,221,145,255),width=3)


def achievement(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;basey=638
 # tier blocks grow independently from the stage plane.
 for j in range(3):
  h=(90+70*j)*ease((u-.10-j*.16)/.35);w=230;x=cx+(j-1)*230;y=basey-h
  d.polygon([(x-w/2,y),(x+w/2,y),(x+w/2+38,y+25),(x-w/2+38,y+25)],fill=(43,82,120,240));d.polygon([(x-w/2,y),(x+w/2,y),(x+w/2,basey),(x-w/2,basey)],fill=(14+j*3,47+j*4,81+j*4,255),outline=(226,190,114,230),width=2)
  d.line((x-w/2+8,y+7,x+w/2-8,y+7),fill=(255,235,183,145),width=3)
  for k in range(3):d.line((x-w/2+28+k*58,y+42,x-w/2+65+k*58,y+42),fill=(127,180,220,105),width=2)
 # Star-laurel medallion lifts above the summit with a traveling highlight.
 rise=1-ease((u-.15)/.55);cy=298+int(95*rise);d.ellipse((cx-108,cy-108,cx+108,cy+108),fill=(9,34,63,255),outline=(244,207,131,255),width=5);d.ellipse((cx-88,cy-88,cx+88,cy+88),outline=(140,190,228,155),width=2)
 star(cx,cy-5,54,(255,224,145,245),phase=u)
 for side in (-1,1):
  d.arc((cx-79,cy-55,cx+79,cy+95),205 if side<0 else 335,295 if side<0 else 25,fill=(164,222,194,230),width=6)
 d.line((cx-385,basey+3,cx+385,basey+3),fill=(226,190,114,135),width=2)

def person(d,cx,cy,s=1,color=(246,229,194,255)):
 d.ellipse((cx-28*s,cy-81*s,cx+28*s,cy-25*s),fill=color);d.rounded_rectangle((cx-47*s,cy-21*s,cx+47*s,cy+75*s),radius=32*s,fill=color)
def partnership(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=424;arr=ease(p/.4);offset=int((1-arr)*230)
 for j,side in enumerate((-1,1)):
  x=cx+side*(285-offset);r=150
  d.ellipse((x-r,cy-r,x+r,cy+r),fill=(7,29,55,215),outline=(226,190,114,245),width=5);d.ellipse((x-r+16,cy-r+16,x+r-16,cy+r-16),outline=(137,187,225,145),width=2)
  person(d,x,cy+8,.78,(246,229,194,255) if j==0 else (182,218,238,255))
  # individual arc trails move outward, then resolve into the shared bridge
  phase=clamp((u-.28)/.55);endx=cx+side*(145+int(55*phase));d.arc((min(x,cx)-80,cy-218,max(x,cx)+80,cy+218),280 if side<0 else 80,75 if side<0 else 260,fill=(245,209,134,150),width=4)
  d.line((x+side*105,cy+132,endx,cy+132),fill=(245,209,134,215),width=4)
 # Bridge and linked rings emphasize partnership, not competition.
 d.polygon([(cx-210,cy+148),(cx+210,cy+148),(cx+255,cy+178),(cx-255,cy+178)],fill=(11,43,74,240),outline=(226,190,114,225));d.ellipse((cx-76,cy-37,cx+12,cy+51),outline=(255,225,151,255),width=9);d.ellipse((cx-12,cy-37,cx+76,cy+51),outline=(162,216,243,255),width=9);d.ellipse((cx-15,cy-14,cx+15,cy+14),fill=(255,234,185,230))

def smile(layer,u,p):
 d=ImageDraw.Draw(layer,'RGBA');cx=960;cy=410;sc=.78+.22*ease(p/.42);r=230*sc
 # Dark enamel medallion with a raised warm rim.
 d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(7,30,56,240),outline=(244,207,129,255),width=6);d.ellipse((cx-r+19,cy-r+19,cx+r-19,cy+r-19),outline=(149,196,230,145),width=2)
 # A graceful smile arc sits below a rising sunrise inlay; no cartoon face.
 d.arc((cx-137*sc,cy+15*sc,cx+137*sc,cy+179*sc),18,162,fill=(255,227,164,250),width=max(5,int(15*sc)))
 d.arc((cx-88*sc,cy-120*sc,cx+88*sc,cy+38*sc),200,340,fill=(255,221,145,235),width=max(4,int(7*sc)))
 for k in range(7):
  xx=cx-102*sc+k*34*sc;yy=cy-38*sc-12*sc*math.sin(k*math.pi/6);d.ellipse((xx-3,yy-3,xx+3,yy+3),fill=(255,230,170,215))
 for j in range(12):
  a=2*math.pi*j/12+u*.24;rr=325+14*math.sin(u*2+j);x=int(cx+rr*math.cos(a));y=int(cy+rr*.70*math.sin(a));sz=5+j%3*2
  d.ellipse((x-sz,y-sz,x+sz,y+sz),fill=(255,225,153,105+int(55*math.sin(u*2+j)**2)))
 # Fine orbital rings and soft horizon rays.
 d.ellipse((cx-360,cy-300,cx+360,cy+300),outline=(132,187,226,80),width=2);d.arc((cx-410,cy-350,cx+410,cy+350),195,340,fill=(226,190,114,155),width=3)

def star_layer(layer,cx,cy,r,color,phase=0):
 global ACTIVE;ACTIVE=layer;star(cx,cy,r,color,phase)

def caption_brand(im,beat,t,alpha):
 d=ImageDraw.Draw(im,'RGBA');style.bell_garnish(im,t);im.alpha_composite(MED,(64,44));d=ImageDraw.Draw(im,'RGBA')
 d.line((188,60,188,151),fill=(220,182,104,230),width=2);tracked(d,207,73,'YAZZ COMMUNICATION ACADEMY',FONT_WM,(248,241,223,246),spacing=7);d.line((207,119,723,119),fill=(220,182,104,175),width=2)
 # Deep lower title field matches Scene 3 placement and hierarchy.
 d.rectangle((0,823,W,H),fill=(3,13,30,126));d.line((150,846,1770,846),fill=(226,190,114,175),width=2)
 tracked(d,160,862,'CHRISTMAS 2026     •     A NEW DIGITAL FUTURE',FONT_SUB,(226,190,114,int(250*alpha)),spacing=2)
 phrase=beat['caption'];font=FONT_CAP
 while d.textlength(phrase,font=font)>1600 and font.size>28:font=ImageFont.truetype(str(F/'Cinzel-600.ttf'),font.size-2)
 d.text((158,900),phrase,font=font,fill=(255,247,224,int(255*alpha)),anchor='lt',stroke_width=1,stroke_fill=(4,13,28,int(180*alpha)))

def compose(t,idx,beat):
 global ACTIVE
 u=t-beat['start'];dur=beat['end']-beat['start'];fi=ease(u/.34);fo=ease((dur-u)/.3);alpha=min(fi,fo)
 plate=Image.new('RGBA',(W,H));ACTIVE=plate;mode=beat['mode']
 if mode=='horizon':year_horizon(plate,u,fi)
 elif mode=='journey':journey(plate,u,fi)
 elif mode=='opportunity':opportunity(plate,u,fi)
 elif mode=='achievement':achievement(plate,u,fi)
 elif mode=='partnership':partnership(plate,u,fi)
 else:smile(plate,u,fi)
 # The visual camera glides forward at each arrival and eases back on exit.
 zoom=.93+.07*fi;drift=(1-fi)*(-1 if idx%2==0 else 1)*38-(1-fo)*(-1 if idx%2==0 else 1)*16
 a=1/zoom;ox=(W/2-drift-W/2*zoom)/zoom;oy=(H/2-W*0-H/2*zoom)/zoom
 plate=plate.transform((W,H),Image.Transform.AFFINE,(a,0,ox,0,a,oy),resample=Image.Resampling.BICUBIC)
 plate.putalpha(plate.getchannel('A').point(lambda x:int(x*alpha)))
 im=background(t,mode);im.alpha_composite(plate);caption_brand(im,beat,t,alpha)
 fade=min(clamp(t/.18),clamp((DUR-t)/.22))
 if fade<1:im=Image.blend(Image.new('RGBA',(W,H),(1,6,16,255)),im,fade)
 return im.convert('RGB')

def main():
 global MED
 FR.mkdir(parents=True,exist_ok=True);PRE.mkdir(parents=True,exist_ok=True)
 if any(FR.iterdir()):raise SystemExit('Refusing to overwrite existing Scene 4 V2 frames')
 MED=Image.open(LOGO).convert('RGBA').resize((112,112),Image.Resampling.LANCZOS)
 for i in range(NFR):
  t=i/FPS;idx=next(j for j,b in enumerate(BEATS) if b['start']<=t<b['end']);compose(t,idx,BEATS[idx]).save(FR/f'frame_{i:04d}.jpg',quality=91)
 times=[.28,1.2,2.58,3.2,4.15,5.2,6.3,7.35,8.3,8.85,9.55,10.7,11.4,12.0]
 cw,ch,gap,pad=480,270,16,20;cols=2;rows=math.ceil(len(times)/cols);sheet=Image.new('RGB',(pad*2+cols*cw+gap,pad*2+rows*(ch+28)),(5,13,27));d=ImageDraw.Draw(sheet);sf=ImageFont.truetype(str(F/'Montserrat-500.ttf'),18)
 for j,t in enumerate(times):
  ix=min(NFR-1,round(t*FPS));thumb=Image.open(FR/f'frame_{ix:04d}.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);x=pad+(j%cols)*(cw+gap);y=pad+(j//cols)*(ch+28);sheet.paste(thumb,(x,y));d.text((x,y+ch+3),f'{t:.2f} s',font=sf,fill=GOLD)
 sheet.save(PRE/'scene_04_v2_contact_sheet.jpg',quality=94)
 meta={'scene':'04','version':'v2','title':'A New Digital Future','duration_source_seconds':DUR,'frames':NFR,'fps':FPS,'picture_duration':NFR/FPS,'resolution':[W,H],'beats':BEATS,'animation':'Each of six compositions has independent eased entrance, focus/emphasis event, and departing drift/fade. Within the learn/innovate/create/lead beat, four individually animated plinths rise and pulse in sequence.','background':'Forward-moving perspective grid, dynamic navy/blue/gold light trails, warm horizon portal, and subtle distance silhouettes.','logo':'Exact Scene 1 medallion PNG reused unchanged.','timing_note':'Beat boundaries use measured narration silences. Word-level timing within phrases is editorial and must be checked in playback.','audio':'New narration-led mix uses the same soft piano bed as Scenes 1–3; original MP3 remains unchanged.'}
 (HERE/'scene_04_v2_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n');print(f'Rendered Scene 4 V2: {NFR} frames, {FPS} fps')
if __name__=='__main__':main()
