#!/usr/bin/env python3
"""Scene 02 V2: phrase-led cinematic editorial compositions; deterministic 24 fps."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,time,json,sys
R=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
W,H,FPS,DUR=1920,1080,24,13.557551; N=math.ceil(DUR*FPS); FR=HERE/'frames_v2_candidate'
OUT=R/'exports/previews/scene_02_v2_narrative_compositions_contact_sheet.jpg'
BG=Image.open(R/'scenes/scene_01_intro/build/background_2304.png').convert('RGB')
MED=Image.open(R/'scenes/scene_01_intro/build/logo_medallion_1024.png').convert('RGBA')
F=R/'assets/fonts'; font=lambda n,s:ImageFont.truetype(str(F/n),s)
MONT=font('Montserrat-500.ttf',22); BOLD=font('Montserrat-600.ttf',22); SMALL=font('Montserrat-500.ttf',18); TITLE=font('Cinzel-600.ttf',63); SUB=font('CormorantGaramond-500.ttf',38)
NAVY=(5,20,41); NAVY2=(11,42,74); ROYAL=(28,81,139); GOLD=(226,190,114); IVORY=(248,241,223); WHITE=(255,253,246)
def clamp(x):return max(0,min(1,x))
def sm(a,b,x):
 if b==a:return float(x>=b)
 z=clamp((x-a)/(b-a));return z*z*(3-2*z)
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def glow(im,box,color=(255,198,91,70),blur=44):
 lay=Image.new('RGBA',im.size);ImageDraw.Draw(lay).ellipse(box,fill=color);im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur)))
# Reusable low-resolution vignette mask keeps rendering practical on Termux.
_V=Image.new('L',(320,180)); _vp=_V.load()
for _y in range(180):
 for _x in range(320):
  _d=((_x-160)/230)**2+((_y-90)/135)**2;_vp[_x,_y]=int(min(100,max(0,_d*58)))
_V=_V.resize((W,H),Image.Resampling.BICUBIC)
def base(t,idx):
 # Slow camera push across the same approved Scene 1 environment, resetting gently by shot.
 q=(t%2.3)/2.3;dx=22+int(13*q);dy=15+int(8*q);f=BG.crop((dx,dy,dx+W,dy+H)).convert('RGBA')
 shade=Image.new('RGBA',(W,H),(2,12,27,90));f.alpha_composite(shade)
 # vignette for consistent cinematic depth
 lay=Image.new('RGBA',(W,H),(0,0,0,0));lay.putalpha(_V);f.alpha_composite(lay)
 # Scene 1 approved corner logo medallion + type lockup exact treatment/source.
 a=sm(0.15,0.75,t)*(1-sm(13.05,13.48,t));sz=120;med=MED.resize((sz,sz),Image.Resampling.LANCZOS);med.putalpha(med.getchannel('A').point(lambda v:int(v*a)));f.alpha_composite(med,(60,40))
 d=ImageDraw.Draw(f);gold=(220,182,104,int(150*a));white=(248,241,223,int(230*a))
 # Scene 1 corner brand separator, baseline and fine rule proportions
 d.line((183,62,183,150),fill=gold,width=1);d.text((205,94),'YAZZ COMMUNICATION ACADEMY',font=MONT,fill=white,anchor='ls')
 d.line((205,114,725,114),fill=(220,182,104,int(115*a)),width=1);d.line((205,114,205,132),fill=(220,182,104,int(110*a)),width=1)
 # restrained floating dust, low contrast
 for k in range(42):
  x=(k*239+math.sin(t*.36+k)*18)%W;y=(k*151+t*(5+k%4)*2.3)%H;r=1+(k%3==0)
  d.ellipse((x-r,y-r,x+r,y+r),fill=(240,216,170,22+(k%4)*8))
 return f
def panel(im,box,alpha=224):
 x0,y0,x1,y1=box;glow(im,(x0-30,y0-30,x1+30,y1+30),(38,110,166,30),70);d=ImageDraw.Draw(im)
 d.rounded_rectangle(box,radius=30,fill=(3,17,35,alpha),outline=(220,183,109,135),width=2)
 d.rounded_rectangle((x0+10,y0+10,x1-10,y1-10),radius=23,outline=(238,226,198,28),width=1)
def person(im,x,ground,s=1,skin=(137,85,62),cloth=(39,92,124),hair=(34,25,26),pose='stand',adult=False):
 # soft grounding shadow; full stylized editorial silhouette with layered face/clothes
 d=ImageDraw.Draw(im);w=92*s;h=(205 if adult else 164)*s
 glow(im,(x-w*.8,ground-7,x+w*.8,ground+18),(0,0,0,95),18);d=ImageDraw.Draw(im)
 # legs
 leg=55*s;d.line((x-17*s,ground-h*.34,x-29*s,ground),fill=(21,32,44,255),width=max(6,int(18*s)));d.line((x+17*s,ground-h*.34,x+29*s,ground),fill=(21,32,44,255),width=max(6,int(18*s)))
 d.ellipse((x-43*s,ground-8*s,x-12*s,ground+2*s),fill=(12,21,33,255));d.ellipse((x+13*s,ground-8*s,x+44*s,ground+2*s),fill=(12,21,33,255))
 # torso and collar
 top=ground-h*.83;d.rounded_rectangle((x-43*s,top,x+43*s,ground-h*.30),radius=int(20*s),fill=(*cloth,255),outline=(240,216,174,110),width=max(1,int(2*s)))
 d.polygon(((x-17*s,top+3*s),(x,top+30*s),(x+18*s,top+3*s),(x+12*s,top+47*s),(x-12*s,top+47*s)),fill=(239,226,196,235))
 # arms pose
 if pose=='read':
  d.line((x-34*s,top+40*s,x-10*s,top+78*s),fill=(*skin,255),width=max(7,int(15*s)));d.line((x+34*s,top+40*s,x+10*s,top+78*s),fill=(*skin,255),width=max(7,int(15*s)))
 elif pose=='raise':
  d.line((x-32*s,top+33*s,x-48*s,top-26*s),fill=(*skin,255),width=max(7,int(15*s)));d.ellipse((x-57*s,top-35*s,x-39*s,top-17*s),fill=(*skin,255));d.line((x+32*s,top+33*s,x+48*s,top+72*s),fill=(*skin,255),width=max(7,int(15*s)))
 else:
  d.line((x-33*s,top+35*s,x-53*s,top+90*s),fill=(*skin,255),width=max(7,int(15*s)));d.line((x+33*s,top+35*s,x+53*s,top+90*s),fill=(*skin,255),width=max(7,int(15*s)))
 # head and neck
 d.rounded_rectangle((x-12*s,top-13*s,x+12*s,top+22*s),radius=int(5*s),fill=(*skin,255));hr=35*s;hy=top-49*s
 d.ellipse((x-hr,hy-hr,x+hr,hy+hr),fill=(*skin,255),outline=(248,225,191,190),width=max(1,int(2*s)))
 d.pieslice((x-hr-2,hy-hr-5,x+hr+2,hy+hr*.55),180,360,fill=(*hair,255));d.polygon(((x-hr,hy-5*s),(x-hr+13*s,hy-hr+7*s),(x-4*s,hy-hr*.70),(x+17*s,hy-hr+4*s),(x+hr,hy-6*s),(x+hr*.72,hy+4*s),(x-hr*.7,hy+7*s)),fill=(*hair,255))
 d.ellipse((x-13*s,hy-3*s,x-8*s,hy+2*s),fill=(35,25,23,255));d.ellipse((x+8*s,hy-3*s,x+13*s,hy+2*s),fill=(35,25,23,255));d.arc((x-9*s,hy+7*s,x+10*s,hy+21*s),5,170,fill=(94,42,40,255),width=max(1,int(2*s)))
def book(im,cx,cy,s=1):
 d=ImageDraw.Draw(im);w=150*s;h=96*s
 d.polygon(((cx-w,cy-h*.48),(cx-3*s,cy-h*.34),(cx,cy+h*.48),(cx-w,cy+h*.34)),fill=(238,231,211,255),outline=(218,174,91,255));d.polygon(((cx+3*s,cy-h*.34),(cx+w,cy-h*.48),(cx+w,cy+h*.34),(cx,cy+h*.48)),fill=(250,245,231,255),outline=(218,174,91,255));d.line((cx,cy-h*.34,cx,cy+h*.48),fill=(176,133,67,255),width=max(2,int(3*s)))
 for j in range(3):
  yy=cy-h*.12+j*19*s;d.line((cx-w*.78,yy,cx-w*.18,yy+8*s),fill=(122,145,153,180),width=max(1,int(2*s)));d.line((cx+w*.2,yy+8*s,cx+w*.78,yy),fill=(122,145,153,180),width=max(1,int(2*s)))
def caption(im,small,big,sub='',alpha=255):
 d=ImageDraw.Draw(im);a=alpha
 d.text((960,827),small,font=SMALL,fill=(226,190,114,int(a*.96)),anchor='mm',stroke_width=0)
 d.text((960,890),big,font=TITLE,fill=(255,244,218,a),anchor='mm',stroke_width=1,stroke_fill=(91,63,32,int(a*.55)))
 if sub:d.text((960,951),sub,font=SUB,fill=(235,219,184,int(a*.92)),anchor='mm')
def academy(t):
 im=base(t,0);panel(im,(260,220,1660,790),230);d=ImageDraw.Draw(im)
 # classroom perspective board, ledge, windows
 d.polygon(((395,285),(1470,285),(1395,585),(460,585)),fill=(9,39,58,255),outline=(220,185,118,220));d.line((460,590,1400,590),fill=(214,184,124,180),width=8)
 for xx in (555,1215):
  d.rounded_rectangle((xx,316,xx+184,525),radius=10,fill=(18,57,78,255),outline=(91,137,158,120),width=3);d.line((xx+92,316,xx+92,525),fill=(135,166,172,110),width=2)
 d.text((930,370),'YAZZ COMMUNICATION ACADEMY',font=BOLD,fill=(240,222,178,240),anchor='mm');d.line((710,405,1150,405),fill=(221,185,111,160),width=2)
 # educator presents, two learners in perspective
 person(im,760,748,1.06,(139,84,61),(37,91,119),(32,25,27),'raise',True);person(im,1100,753,.88,(109,65,50),(127,73,68),(28,25,27),'stand');person(im,1320,752,.77,(181,124,84),(60,113,103),(29,25,26),'stand')
 caption(im,'YAZZ COMMUNICATION ACADEMY','A PLACE TO GROW','Knowledge begins with a welcoming classroom')
 return im

def lesson(t):
 im=base(t,1);panel(im,(210,206,1710,795),228);d=ImageDraw.Draw(im)
 # cinematic tabletop foreground, book is hero; teacher supports learning
 d.polygon(((315,645),(1605,645),(1710,786),(215,786)),fill=(34,39,47,255),outline=(223,181,102,150));d.line((300,648,1618,648),fill=(243,211,153,160),width=4)
 person(im,600,750,1.02,(142,85,61),(31,85,125),(33,25,26),'read');person(im,1310,753,.93,(181,123,82),(102,68,104),(30,25,25),'read')
 book(im,960,626,1.16);glow(im,(780,435,1140,730),(255,206,116,35),45)
 d.ellipse((930,511,990,571),outline=(238,192,105,180),width=3);d.line((960,501,960,481),fill=(238,192,105,180),width=3)
 caption(im,'EVERY LESSON LEARNED','CURIOSITY OPENS','A world of ideas, shared and discovered together')
 return im

def skill(t):
 im=base(t,2);panel(im,(200,203,1720,792),230);d=ImageDraw.Draw(im)
 # creative tech studio: angled desk, glowing monitor, practical craft on other side
 d.polygon(((310,670),(1610,670),(1690,780),(230,780)),fill=(31,42,54,255),outline=(221,182,111,150));person(im,670,756,1.08,(100,59,48),(31,96,121),(30,25,27),'stand');person(im,1230,756,.94,(174,115,76),(73,103,76),(29,24,26),'raise')
 d.rounded_rectangle((820,337,1240,602),radius=18,fill=(6,18,34,255),outline=(229,191,115,235),width=5);d.rounded_rectangle((841,357,1219,580),radius=8,fill=(17,55,83,255));d.line((872,408,1126,408),fill=(235,205,151,210),width=5);d.line((872,442,1082,442),fill=(109,190,214,220),width=5);d.line((872,476,1158,476),fill=(224,177,97,190),width=5);d.polygon(((990,602),(1070,602),(1103,670),(955,670)),fill=(145,158,162,255))
 # recognized skill badge
 d.ellipse((1325,335,1450,460),fill=(19,54,81,255),outline=(244,204,121,235),width=4);d.polygon(((1387,357),(1398,389),(1432,390),(1405,410),(1415,443),(1387,424),(1359,443),(1369,410),(1342,390),(1376,389)),fill=(246,210,130,255))
 caption(im,'EVERY SKILL DISCOVERED','POTENTIAL IN ACTION','Practice turns curiosity into confidence')
 return im

def future(t):
 im=base(t,3);panel(im,(190,200,1730,792),228);d=ImageDraw.Draw(im)
 # rising perspective steps converging at a brighter horizon
 van=(1110,345)
 for j in range(6):
  y0=720-j*61;w=770-j*90;x0=505+j*66
  d.polygon(((x0,y0),(x0+w,y0),(x0+w-42,y0-53),(x0+42,y0-53)),fill=mix((25,56,83),(39,91,132),j/6),outline=(218,183,112,190))
  d.line((x0+43,y0-53,x0+w-42,y0-53),fill=(240,207,135,180),width=3)
 glow(im,(van[0]-190,van[1]-180,van[0]+190,van[1]+180),(255,207,126,70),105)
 # Learner advances up the receding steps as the thought turns toward the future.
 p=clamp((t-4.42)/(8.57-4.42));person(im,610+185*p,686-105*p,1.0,(141,82,59),(37,102,126),(30,24,26),'raise');d=ImageDraw.Draw(im)
 # pathway perspective rays
 for x in (300,480,1460,1635):d.line((x,760,van[0]+(x-960)*.08,van[1]+130),fill=(227,192,116,72),width=2)
 if t<6.25: caption(im,'EVERY YOUNG MIND','INSPIRED TO GROW','Potential begins to open into possibility')
 else: caption(im,'ANOTHER STEP TOWARDS','A BRIGHTER FUTURE','Every new step expands what is possible')
 return im

def family(t):
 im=base(t,4);panel(im,(190,201,1730,792),232);d=ImageDraw.Draw(im)
 # intimate home doorway / warm framed portrait, parents and child centre
 d.rounded_rectangle((442,255,1478,743),radius=26,fill=(13,37,58,245),outline=(225,188,113,205),width=4);d.rounded_rectangle((466,279,1454,718),radius=20,outline=(240,223,188,55),width=2)
 # window light with mullions and curtains
 d.rounded_rectangle((910,307,1340,543),radius=9,fill=(39,73,94,230),outline=(238,202,132,130),width=3);d.line((1125,307,1125,543),fill=(214,188,140,90),width=3);d.line((910,426,1340,426),fill=(214,188,140,90),width=3)
 for xx in (855,1395):d.polygon(((xx,285),(xx+38,285),(xx+30,570),(xx-10,570)),fill=(81,46,54,155))
 # tender arrangement: caregivers naturally angled toward student
 person(im,765,724,1.13,(106,61,49),(136,76,71),(31,24,25),'stand',True);person(im,1133,724,1.11,(167,109,75),(41,91,112),(32,25,25),'stand',True);person(im,950,739,.79,(188,132,90),(117,83,139),(30,24,25),'raise')
 glow(im,(790,330,1140,674),(255,196,99,40),75)
 caption(im,'TO OUR WONDERFUL','PARENTS & GUARDIANS','Thank you for the care behind every young learner')
 return im

def students(t):
 im=base(t,5);panel(im,(180,198,1740,795),230);d=ImageDraw.Draw(im)
 # dynamic student group, asymmetric scale and purposeful shared project
 d.polygon(((340,695),(1580,695),(1690,790),(235,790)),fill=(29,39,54,255),outline=(219,181,108,140))
 person(im,570,746,.87,(116,68,51),(43,96,129),(30,24,26),'stand');person(im,820,754,1.03,(179,119,78),(55,110,91),(30,23,25),'raise');person(im,1100,752,1.13,(131,78,58),(126,71,75),(31,24,25),'read');person(im,1380,749,.88,(96,57,49),(92,77,130),(30,23,26),'stand')
 # shared glowing project map
 d.rounded_rectangle((710,478,1270,640),radius=20,fill=(10,33,54,245),outline=(226,188,114,190),width=3)
 pts=[(780,591),(890,544),(986,579),(1095,520),(1190,558)]
 d.line(pts,fill=(95,187,212,200),width=5)
 for i,(x,y) in enumerate(pts):d.ellipse((x-13,y-13,x+13,y+13),fill=(255,219,141,240),outline=(255,247,224,200),width=2)
 caption(im,'AND AMAZING','STUDENTS TOGETHER','Different talents. One shared possibility.')
 return im

def community(t):
 im=base(t,6);panel(im,(165,190,1755,795),232);d=ImageDraw.Draw(im)
 # expansive connected path flowing to sunrise, group moves toward future
 van=(960,350);glow(im,(770,175,1150,510),(255,201,105,85),135)
 d.ellipse((868,256,1052,440),fill=(255,221,153,55),outline=(246,217,158,130),width=2)
 # perspective path
 d.polygon(((650,780),(1260,780),(1040,437),(900,437)),fill=(48,62,69,240),outline=(225,188,116,180));d.line((960,777,960,440),fill=(252,221,151,115),width=3)
 # trajectory arcs as visual metaphor for shared journey
 for off in (0,70,140):
  d.arc((360+off,312+off//3,1560-off,822-off//4),198,340,fill=(225,188,116,100-off//3),width=3)
 # community silhouettes, single long shared horizon
 for x,s,sk,cl in [(560,.75,(143,86,62),(47,94,126)),(740,.93,(100,59,50),(133,74,70)),(930,.85,(180,123,87),(44,105,91)),(1125,1.0,(126,75,56),(58,82,130)),(1350,.78,(157,102,71),(122,78,116))]:person(im,x,735,s,sk,cl,(30,24,25),'stand')
 # subtle gold path markers
 for j in range(6):
  y=694-j*44;xx=960+(j%2*2-1)*(70-j*8);r=4+j*.6;d.ellipse((xx-r,y-r,xx+r,y+r),fill=(255,221,151,160))
 caption(im,'THANK YOU','FOR BEING PART OF OUR JOURNEY','Yazz Communication Academy • Christmas 2026')
 return im

# Start times derived from observed recording pauses. Within phrase, visual hand-offs are editorial beats, not asserted word-level timings.
SHOTS=[(0.0,1.88,academy),(1.88,3.07,lesson),(3.07,4.42,skill),(4.42,8.57,future),(8.57,10.67,family),(10.67,11.995,students),(11.995,DUR,community)]
def render(i):
 t=i/FPS
 k=next(j for j,(a,b,_) in enumerate(SHOTS) if a<=t< b) if t<DUR else len(SHOTS)-1
 a,b,fn=SHOTS[k];im=fn(t)
 # discreet 6-frame dissolves, intentionally centred on verified pauses
 if k>0 and t<a+0.25:
  old=SHOTS[k-1][2](t);alpha=sm(a,a+.25,t);im=Image.blend(old,im,alpha)
 if k<len(SHOTS)-1 and t>b-.20:
  nxt=SHOTS[k+1][2](t);alpha=sm(b-.20,b,t);im=Image.blend(im,nxt,alpha)
 # Caption remains visible and restrained; no artificial subtitles.
 fade=sm(13.27,DUR,t)
 if fade:im=Image.alpha_composite(im,Image.new('RGBA',(W,H),(2,9,21,int(200*fade))))
 return im.convert('RGB')

def make_sheet():
 # editorially selected moments include each composition, final resolution
 ts=[.65,1.25,2.25,3.55,4.85,6.25,7.4,8.9,9.35,10.3,11.2,12.5,13.25];cw,ch=480,270;cols=3;gap=16;pad=22;rows=math.ceil(len(ts)/cols);sheet=Image.new('RGB',(pad*2+cols*cw+(cols-1)*gap,pad*2+rows*(ch+30)),(5,12,25));d=ImageDraw.Draw(sheet)
 for n,t in enumerate(ts):
  im=render(min(N-1,round(t*FPS))).resize((cw,ch),Image.Resampling.LANCZOS);x=pad+(n%cols)*(cw+gap);y=pad+(n//cols)*(ch+30);sheet.paste(im,(x,y));d.text((x,y+ch+5),f'{t:.2f} s',font=SMALL,fill=GOLD)
 sheet.save(OUT,quality=94);return OUT

def main():
 FR.mkdir(parents=True,exist_ok=True);files=sorted(FR.glob('frame_*.jpg'))
 if files and len(files)!=N:raise SystemExit(f'frames_v2 contains {len(files)} frames; expected either 0 or {N}, refusing append/overwrite')
 if files and '--future-only' not in sys.argv and '--family-students-only' not in sys.argv:raise SystemExit('frames_v2 already exists; refusing to overwrite frames')
 start=time.perf_counter()
 if '--future-only' in sys.argv:
  frame_range=range(101,211)
  if len(files)!=N:raise SystemExit(f'Expected completed frame set before targeted update; found {len(files)}')
 elif '--family-students-only' in sys.argv:
  frame_range=range(235,267)
  if len(files)!=N:raise SystemExit(f'Expected completed frame set before targeted update; found {len(files)}')
 else:frame_range=range(N)
 for i in frame_range:
  render(i).save(FR/f'frame_{i:04d}.jpg',quality=94,subsampling=0,optimize=False)
  if i==0 or (i+1)%48==0 or i+1==N:print(f'{i+1}/{N}')
 if '--future-only' in sys.argv: print('Updated only the existing unapproved future-shot frames 101–210.')
 if '--family-students-only' in sys.argv: print('Updated only the family/student handoff frames 235–266.')
 sheet=make_sheet();meta={'scene':'02','version':'v2 narrative compositions','frame_size':[W,H],'fps':FPS,'duration_audio_seconds':DUR,'frame_count':N,'shot_boundaries':[(a,b) for a,b,_ in SHOTS],'timing_basis':'Observed pauses in sc_02.mp3; within-phrase semantic staging is approximate and requires playback review.','contact_sheet':str(sheet.relative_to(R)),'render_seconds':round(time.perf_counter()-start,2)}
 (HERE/'scene_02_v2_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta,indent=2))
if __name__=='__main__':main()
