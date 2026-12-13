#!/usr/bin/env python3
"""Scene 02: Connecting Hearts — independent, deterministic frame render."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math,time
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).resolve().parent
W,H,FPS=1920,1080,24; DUR=13.557551; NF=math.ceil(DUR*FPS)
FR=HERE/'frames_v1'; CONTACT=ROOT/'exports/previews/scene_02_v1_contact_sheet.jpg'; COMP=ROOT/'exports/previews/scene_01_v11_scene_02_v1_style_comparison.jpg'; LOG=ROOT/'logs/scene_02_v1_render.log'

def clamp(x): return max(0,min(1,x))
def sm(a,b,x):
 z=clamp((x-a)/(b-a));return z*z*(3-2*z)
def ease(x): x=clamp(x);return 1-(1-x)**3
def blend(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
F=ROOT/'assets/fonts'; ft=lambda n,s:ImageFont.truetype(str(F/n),s)
TITLE=ft('Cinzel-600.ttf',66); BRAND=ft('Montserrat-500.ttf',22); SMALL=ft('Montserrat-500.ttf',18); SUB=ft('CormorantGaramond-500.ttf',36)
plate=Image.open(ROOT/'scenes/scene_01_intro/build/background_2304.png').convert('RGB').resize((1980,1114),Image.Resampling.LANCZOS)
logo=Image.open(ROOT/'assets/logo/yca_logo.png').convert('RGBA');logo.thumbnail((88,88),Image.Resampling.LANCZOS)

def portrait(kind):
 S=360;im=Image.new('RGBA',(S,S));d=ImageDraw.Draw(im)
 for r in range(174,0,-3):
  c=blend((12,35,67),(50,112,139),(.70*(1-r/174)));d.ellipse((180-r,180-r,180+r,180+r),fill=(*c,255))
 d.rounded_rectangle((35,45,130,278),25,fill=(93,153,171,35),outline=(212,190,142,70),width=2);d.line((82,55,82,270),fill=(229,212,170,40),width=2)
 skins=[(109,65,48),(142,89,65),(184,127,91),(82,49,41)]; clothes=[(38,104,105),(35,65,112),(160,74,67),(110,86,139)]
 def person(cx,fy,sc,sk,cl,hair='short',book=False):
  rw=67*sc;d.ellipse((cx-rw,fy+90*sc,cx+rw,fy+156*sc),fill=(0,0,0,48));d.rounded_rectangle((cx-24*sc,fy+37*sc,cx+25*sc,fy+91*sc),int(14*sc),fill=(*sk,255))
  d.ellipse((cx-53*sc,fy-60*sc,cx+53*sc,fy+58*sc),fill=(*sk,255),outline=(245,218,181,210),width=max(1,int(2*sc)))
  if hair=='wrap':
   d.pieslice((cx-60*sc,fy-72*sc,cx+60*sc,fy+39*sc),180,360,fill=(32,29,38,255));d.polygon([(cx-58*sc,fy-14*sc),(cx-42*sc,fy-70*sc),(cx+40*sc,fy-72*sc),(cx+60*sc,fy-8*sc),(cx+42*sc,fy+8*sc),(cx-48*sc,fy+2*sc)],fill=(211,163,83,255));d.arc((cx-46*sc,fy-58*sc,cx+45*sc,fy+8*sc),185,355,fill=(255,222,153,255),width=max(2,int(5*sc)))
  elif hair=='curls':
   for dx,dy,r in [(-37,-42,20),(-17,-57,23),(9,-62,22),(32,-45,21),(43,-19,17)]:d.ellipse((cx+(dx-r)*sc,fy+(dy-r)*sc,cx+(dx+r)*sc,fy+(dy+r)*sc),fill=(28,24,29,255))
  elif hair=='natural':
   for a in range(0,360,24):
    z=math.radians(a);xx=cx+math.cos(z)*50*sc;yy=fy-10*sc+math.sin(z)*55*sc;d.ellipse((xx-12*sc,yy-12*sc,xx+12*sc,yy+12*sc),fill=(25,25,31,255))
  else:d.pieslice((cx-56*sc,fy-71*sc,cx+58*sc,fy+30*sc),180,360,fill=(27,27,34,255));d.polygon([(cx-55*sc,fy-12*sc),(cx-44*sc,fy-53*sc),(cx-22*sc,fy-36*sc),(cx+4*sc,fy-59*sc),(cx+40*sc,fy-36*sc),(cx+54*sc,fy+6*sc)],fill=(29,27,32,255))
  ey=fy-5*sc;d.ellipse((cx-20*sc,ey-2*sc,cx-14*sc,ey+3*sc),fill=(28,24,24,245));d.ellipse((cx+14*sc,ey-2*sc,cx+20*sc,ey+3*sc),fill=(28,24,24,245));d.arc((cx-17*sc,fy+13*sc,cx+18*sc,fy+37*sc),5,170,fill=(91,49,49,230),width=2)
  d.ellipse((cx-rw,fy+72*sc,cx+rw,fy+177*sc),fill=(*cl,255));d.polygon([(cx-29*sc,fy+72*sc),(cx,fy+113*sc),(cx+27*sc,fy+72*sc),(cx+18*sc,fy+170*sc),(cx-20*sc,fy+170*sc)],fill=(238,220,185,215))
  if book:
   by=fy+113*sc;bw=53*sc;bh=43*sc;d.polygon([(cx-bw,by),(cx,by+8*sc),(cx,by+bh),(cx-bw,by+bh-8*sc)],fill=(198,150,75,255),outline=(255,224,166,255));d.polygon([(cx,by+8*sc),(cx+bw,by),(cx+bw,by+bh-8*sc),(cx,by+bh)],fill=(39,81,121,255),outline=(255,224,166,255));d.line((cx,by+7*sc,cx,by+bh),fill=(245,220,174,255),width=2)
 if kind=='educator':
  person(180,145,1.15,skins[1],clothes[0],'wrap',True);d.rounded_rectangle((223,65,326,166),12,fill=(4,26,42,115),outline=(224,192,128,150),width=3);d.line((243,95,300,95),fill=(245,220,174,220),width=4);d.line((243,113,283,113),fill=(116,193,195,220),width=4);d.ellipse((285,126,305,146),outline=(245,220,174,220),width=3)
 elif kind=='learners':
  person(137,158,.82,skins[2],clothes[1],'short',True);person(236,145,.91,skins[0],clothes[0],'curls');d.rounded_rectangle((86,260,278,284),7,fill=(19,44,65,220),outline=(228,191,119,190),width=2);d.polygon([(104,251),(251,251),(275,272),(86,272)],fill=(40,69,90,235))
 elif kind=='family':person(127,150,.92,skins[0],clothes[2],'wrap');person(234,164,.78,skins[2],clothes[1],'curls',True)
 else:person(112,164,.78,skins[3],clothes[1],'natural');person(208,147,.86,skins[1],clothes[0],'short',True);person(274,172,.67,skins[2],clothes[3],'curls')
 mask=Image.new('L',(S,S));ImageDraw.Draw(mask).ellipse((6,6,S-6,S-6),fill=255);im.putalpha(mask)
 rim=Image.new('RGBA',(S,S));q=ImageDraw.Draw(rim);q.ellipse((5,5,S-5,S-5),outline=(248,222,168,245),width=5);q.ellipse((13,13,S-13,S-13),outline=(255,255,255,85),width=2);q.arc((12,12,S-12,S-12),195,285,fill=(255,250,224,200),width=4);im.alpha_composite(rim);return im
PORTRAITS=[portrait(x) for x in ('educator','learners','family','community')];CENTERS=[(340,465),(755,438),(1165,438),(1580,465)];LABELS=['EDUCATORS','YOUNG MINDS','FAMILIES','OUR COMMUNITY']
def cubic(p0,p1,p2,p3,u):
 v=1-u;return(v**3*p0[0]+3*v*v*u*p1[0]+3*v*u*u*p2[0]+u**3*p3[0],v**3*p0[1]+3*v*v*u*p1[1]+3*v*u*u*p2[1]+u**3*p3[1])
def tracked(d,xy,text,ft,fill,spacing=2):
 widths=[d.textlength(ch,font=ft) for ch in text];x=xy[0]-(sum(widths)+spacing*(len(text)-1))/2;y=xy[1]-ft.size*.58
 for ch,w in zip(text,widths):d.text((x,y),ch,font=ft,fill=fill,anchor='lt');x+=w+spacing

def render(i):
 t=i/FPS;u=t/DUR;frame=plate.crop((round(30+18*u),round(17+7*u),round(30+18*u)+W,round(17+7*u)+H)).convert('RGBA')
 # soft warm pool
 glow=Image.new('RGBA',(W,H));ImageDraw.Draw(glow).ellipse((430,110,1490,895),fill=(227,164,72,int(30+18*sm(.1,2.8,t))));frame=Image.alpha_composite(frame,glow.filter(ImageFilter.GaussianBlur(110)))
 # illuminated network sweeps behind the four human-centred medallions
 net=Image.new('RGBA',(W,H));d=ImageDraw.Draw(net);reveal=sm(.55,3,t);curves=[((180,430),(430,225),(620,225),(755,438)),((755,438),(890,605),(1050,605),(1165,438)),((1165,438),(1305,225),(1510,230),(1740,430)),((180,430),(620,640),(1290,640),(1740,430))]
 for j,p in enumerate(curves):
  pts=[cubic(*p,k/80) for k in range(81)];n=max(2,int(80*reveal));d.line(pts[:n+1],fill=(94,183,223,38),width=9);d.line(pts[:n+1],fill=(225,191,123,110),width=2);ph=(t*.17+j*.24)%1;xx,yy=cubic(*p,ph);r=12+4*math.sin(t*2+j);d.ellipse((xx-2*r,yy-2*r,xx+2*r,yy+2*r),fill=(232,187,104,35));d.ellipse((xx-r/2,yy-r/2,xx+r/2,yy+r/2),fill=(255,231,175,210))
 for j,(x,y) in enumerate(((180,430),(540,425),(960,410),(1380,425),(1740,430))):
  a=int(115*reveal*(.75+.25*math.sin(t*1.5+j)));d.ellipse((x-10,y-10,x+10,y+10),fill=(255,229,173,a),outline=(255,247,218,a),width=2)
 frame=Image.alpha_composite(frame,net)
 # restrained snow and champagne particles
 snow=Image.new('RGBA',(W,H));d=ImageDraw.Draw(snow)
 for k in range(125):
  x=(k*173+37+math.sin(k*2.3+t*.16)*19)%W;y=(k*97+t*(10+(k%6)*5)+k*29)%H;r=1+(k%4==0)*1.4;d.ellipse((x-r,y-r,x+r,y+r),fill=(222,235,255,40+(k%5)*9))
 for k in range(18):
  x=(145+k*97+math.sin(t*.6+k)*28)%W;y=(185+k*71-t*(7+k%3)*3)%H;r=2+k%3;d.ellipse((x-r*2,y-r*2,x+r*2,y+r*2),fill=(248,204,113,28));d.ellipse((x-r/2,y-r/2,x+r/2,y+r/2),fill=(255,223,155,135))
 frame=Image.alpha_composite(frame,snow)
 for j,((cx,cy),p,label) in enumerate(zip(CENTERS,PORTRAITS,LABELS)):
  start=.95+j*.38;a=sm(start,start+1.05,t)
  if a<.001:continue
  scale=.87+.13*ease((t-start)/.95);sz=round(360*scale);x=round(cx-sz/2);y=round(cy-sz/2+18*(1-a));halo=Image.new('RGBA',(W,H));ImageDraw.Draw(halo).ellipse((cx-187,cy-187,cx+187,cy+187),fill=(237,190,112,int(28*a)));frame=Image.alpha_composite(frame,halo.filter(ImageFilter.GaussianBlur(24)));q=p.resize((sz,sz),Image.Resampling.LANCZOS);q.putalpha(q.getchannel('A').point(lambda z:int(z*a)));frame.alpha_composite(q,(x,y));ImageDraw.Draw(frame).text((cx,cy+203),label,font=SMALL,fill=(227,205,163,int(218*a)),anchor='mm')
 # exact original logo and compact academy lockup
 a=sm(.25,1.4,t);q=logo.copy();q.putalpha(q.getchannel('A').point(lambda z:int(z*a)));frame.alpha_composite(q,(73,54));d=ImageDraw.Draw(frame);d.line((176,66,176,137),fill=(226,190,114,int(205*a)),width=2);d.text((201,72),'YAZZ COMMUNICATION ACADEMY',font=BRAND,fill=(249,245,232,int(235*a)),anchor='lt');d.text((202,109),'A SECURE CHRISTMAS, A BRIGHTER TOMORROW',font=SMALL,fill=(224,190,119,int(220*a)),anchor='lt')
 e=sm(2.2,3.15,t)*(1-sm(13,13.5,t));ey='CHRISTMAS 2026  •  '+('CONNECTIONS THAT HELP US GROW' if t<7.2 else 'THANK YOU FOR BEING PART OF OUR JOURNEY');tracked(d,(960,727),ey,SMALL,(224,187,112,int(228*e)),2.5)
 ta=sm(2.6,4,t)*(1-sm(13,13.52,t));tracked(d,(960,800+24*(1-ease((t-2.6)/1.4))),'CONNECTING HEARTS',TITLE,(255,231,178,int(255*ta)),2.2);d.line((643,856,1277,856),fill=(222,184,110,int(145*ta)),width=2)
 sub='EVERY LESSON • EVERY SKILL • EVERY YOUNG MIND' if t<7.2 else 'PARENTS • GUARDIANS • STUDENTS';sa=sm(3.8,5.3,t)*(1-sm(13,13.52,t));d.text((960,904),sub,font=SUB,fill=(227,204,157,int(232*sa)),anchor='mm')
 fade=sm(13.18,DUR,t)
 if fade:frame=Image.alpha_composite(frame,Image.new('RGBA',(W,H),(1,7,18,round(255*fade))))
 return frame.convert('RGB')

def sheets():
 times=[.35,1.4,2.5,3.8,5.4,7.2,8.8,10.4,11.8,12.8,13.35];cw,ch=480,270;m,g=24,14;rows=math.ceil(len(times)/3);im=Image.new('RGB',(3*cw+4*m+2*g,rows*(ch+27)+m),(7,15,31));d=ImageDraw.Draw(im)
 for n,t in enumerate(times):
  fr=Image.open(FR/f'frame_{min(NF-1,round(t*FPS)):04d}.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);x=m+(n%3)*(cw+g);y=m+(n//3)*(ch+27);im.paste(fr,(x,y));d.text((x,y+ch+3),f'{t:.2f}s',fill=(226,190,114))
 im.save(CONTACT,quality=94)
 left=Image.open(ROOT/'scenes/scene_01_intro/frames_v11/frame_0220.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);right=Image.open(FR/f'frame_{round(6.2*FPS):04d}.jpg').convert('RGB').resize((cw,ch),Image.Resampling.LANCZOS);out=Image.new('RGB',(2*cw+3*m,ch+2*m),(7,15,31));out.paste(left,(m,m));out.paste(right,(2*m+cw,m));q=ImageDraw.Draw(out);q.text((m,6),'APPROVED SCENE 1 • V11',fill=(226,190,114));q.text((2*m+cw,6),'SCENE 2 • CONNECTING HEARTS',fill=(226,190,114));out.save(COMP,quality=94)

def main():
 FR.mkdir(parents=True,exist_ok=True);old=sorted(FR.glob('frame_*.jpg'));start=len(old)
 if any(p.name!=f'frame_{i:04d}.jpg' for i,p in enumerate(old)) or start>NF:raise SystemExit('Noncontiguous frames')
 tic=time.perf_counter()
 with LOG.open('a') as log:
  log.write(f'Scene 02 V1: {W}x{H} {FPS}fps {NF} frames; narration={DUR:.6f}s\n')
  for i in range(start,NF):
   render(i).save(FR/f'frame_{i:04d}.jpg',quality=94,subsampling=0,optimize=False)
   if i==0 or (i+1)%48==0 or i+1==NF:log.write(f'{i+1}/{NF} at {i/FPS:.4f}s\n')
  log.write(f'elapsed={time.perf_counter()-tic:.2f}s\n')
 sheets();print(FR);print(CONTACT);print(COMP)
if __name__=='__main__':main()
