#!/usr/bin/env python3
"""Scene 2 V3 live-action redesign using supplied YCA footage and stills."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,json,math,hashlib,sys
R=Path(__file__).resolve().parents[1]; UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
HERE=R/'scenes/scene_02_connection'; TMP=Path('/data/data/com.termux/files/usr/tmp/scene02_v3'); TMP.mkdir(parents=True,exist_ok=True)
FRAMES=HERE/'frames_v3_liveaction'; LOGO=R/'assets/logo/yca_logo.png'; MED=R/'scenes/scene_01_intro/build/logo_medallion_1024.png'; OUT=R/'exports/previews/scene_02_v3_live_action_contact_sheet.jpg'
W,H=1920,1080; FPS=24; GOLD=(226,190,114); IVORY=(248,241,223); NAVY=(4,14,32)
FONT=R/'assets/fonts'; MONT=ImageFont.truetype(str(FONT/'Montserrat-500.ttf'),25); SMALL=ImageFont.truetype(str(FONT/'Montserrat-500.ttf'),19); CINZEL=ImageFont.truetype(str(FONT/'Cinzel-600.ttf'),54)
def ub(*a,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,a)],capture_output=True,text=True)
 if check and p.returncode:raise RuntimeError(p.stderr[-2800:])
 return p
# Frame-aligned shot lengths total exactly 326 CFR frames / 13.583333 seconds.
SHOTS=[
 {'frames':45,'file':'20260328_102829.mp4','seek':810.0,'phrase':'AT YAZZ COMMUNICATION ACADEMY','note':'Instructor presenting in the academy classroom; establishes the real school.'},
 {'frames':29,'file':'20260328_120314.mp4','seek':45.0,'phrase':'EVERY LESSON LEARNED','note':'Live instructor-led lesson with YCA participants.'},
 {'frames':32,'file':'20260805_064738.mp4','seek':582.0,'phrase':'EVERY SKILL DISCOVERED','note':'Learners working hands-on at computers.'},
 {'frames':100,'file':'20260807_071202.mp4','seek':515.0,'phrase':'YOUNG MINDS INSPIRED','note':'Students and instructor in a collaborative computer class; caption continues the spoken thought.'},
 {'frames':50,'file':'20260328_105720.mp4','seek':820.0,'phrase':'WONDERFUL PARENTS & GUARDIANS','note':'Wide audience view representing the family and school community.'},
 {'frames':32,'file':'20260328_121307.mp4','seek':34.4,'phrase':'OUR AMAZING STUDENTS','note':'A learner speaks to the group; vertical phone footage is presented as a deliberate portrait insert over a defocused live-action background.'},
 {'frames':38,'file':'20260328_121741.jpg','seek':0,'phrase':'THANK YOU FOR BEING PART OF OUR JOURNEY','note':'High-resolution YCA community group photograph as the closing image.'},
]
assert sum(s['frames'] for s in SHOTS)==326

def tracked(draw,xy,text,font,fill,spacing=5,anchor='lt'):
 widths=[draw.textlength(c,font=font) for c in text];w=sum(widths)+spacing*(len(text)-1)
 x=xy[0]-w/2 if anchor=='mt' else xy[0];y=xy[1]
 for c,cw in zip(text,widths):draw.text((x,y),c,font=font,fill=fill,anchor='lt',stroke_width=0);x+=cw+spacing

def make_overlay(s,idx):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 # Scene 1's exact source medallion and restrained corner lockup dimensions.
 med=Image.open(MED).convert('RGBA').resize((112,112),Image.Resampling.LANCZOS);im.alpha_composite(med,(64,44))
 d.line((188,60,188,151),fill=(220,182,104,230),width=2)
 tracked(d,(207,73),'YAZZ COMMUNICATION ACADEMY',MONT,(248,241,223,246),spacing=7)
 d.line((207,119,723,119),fill=(220,182,104,175),width=2);d.line((207,119,207,139),fill=(220,182,104,150),width=2)
 # Purposeful lower-third wash instead of a floating graphic card.
 grad=Image.new('RGBA',(W,300));gp=grad.load()
 for y in range(300):
  a=int(190*max(0,(y/299))**1.6)
  for x in range(W):gp[x,y]=(3,13,29,a)
 im.alpha_composite(grad,(0,780));d=ImageDraw.Draw(im)
 # Gold rule and simple scene marker are consistent across shots.
 d.line((150,843,1770,843),fill=(226,190,114,180),width=2)
 tracked(d,(160,864),f'CHRISTMAS 2026     •     CONNECTING HEARTS',SMALL,(226,190,114,245),spacing=2)
 phrase=s['phrase'];maxw=1600
 # fit the longest phrase to the same editorial scale without distortion
 f=CINZEL
 if d.textlength(phrase,font=f)>maxw:f=ImageFont.truetype(str(FONT/'Cinzel-600.ttf'),44)
 d.text((158,920),phrase,font=f,fill=(255,247,224,255),anchor='lt',stroke_width=2,stroke_fill=(4,13,28,230))
 # Discreet edge vignette and cinematic frame corners, not a boxed scene.
 vig=Image.new('RGBA',(W,H));vd=ImageDraw.Draw(vig)
 vd.rectangle((0,0,W,H),outline=(0,0,0,0),width=1)
 for off in range(5):
  alpha=16-off*2
  vd.line((0,off,W,off),fill=(1,8,19,alpha),width=1);vd.line((0,H-1-off,W,H-1-off),fill=(1,8,19,alpha),width=1)
 im.alpha_composite(vig)
 p=FRAMES/f'overlay_{idx:02d}.png';im.save(p);return p

def main():
 FRAMES.mkdir(parents=True,exist_ok=True)
 repair='--repair-student' in sys.argv
 if any(FRAMES.iterdir()) and not repair:raise SystemExit('Refusing to overwrite existing V3 frame/material directory')
 concat=[];story=[];cursor=0
 for i,s in enumerate(SHOTS):
  # Keep the storyboard complete when repairing a single visual shot.
  if repair and i!=5:
   dur=s['frames']/FPS
   story.append({'start':round(cursor,6),'end':round(cursor+dur,6),'frames':s['frames'],'source':s['file'],'source_seek_seconds':s['seek'],'spoken_idea':s['phrase'],'visual':s['note'],'source_audio':'not used'})
   cursor+=dur
   continue
  src=R/'assets/illustrations'/s['file'];overlay=make_overlay(s,i);dur=s['frames']/FPS;temp=TMP/f'shot_{i:02d}.mp4'
  if not src.exists():raise SystemExit(f'Missing source {src}')
  graph="[0:v]fps=24,scale=1980:1114:force_original_aspect_ratio=increase,crop=1920:1080:x=(in_w-out_w)/2+12*sin(t*0.35):y=(in_h-out_h)/2+6*cos(t*0.3),eq=contrast=1.06:saturation=0.80:brightness=-0.025,colorbalance=rs=-0.02:gs=0.0:bs=0.04[base];[1:v]format=rgba[ov];[base][ov]overlay=0:0:shortest=1[out]"
  args=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y']
  if src.suffix.lower()=='.jpg':
   graph="[0:v]scale=1980:1114,crop=1920:1080:x=30+10*sin(t*0.6):y=17+5*cos(t*0.5),fps=24,eq=contrast=1.05:saturation=0.82:brightness=-0.025,colorbalance=rs=-0.015:bs=0.035[base];[1:v]format=rgba[ov];[base][ov]overlay=0:0:shortest=1[out]"
   args += ['-loop','1','-framerate',str(FPS),'-i',str(UA/'assets/illustrations'/src.name)]
  else:
   ua=UA/'assets/illustrations'/src.name
   args += ['-ss',str(s['seek']),'-i',str(ua)]
  if i==5:
   graph="[0:v]fps=24,split=2[b][p];[b]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=28:10,eq=brightness=-0.06:saturation=0.72[bg];[p]scale=600:940:force_original_aspect_ratio=decrease[pfg];[bg][pfg]overlay=1260:55:shortest=1[scene];[scene]drawbox=x=1247:y=42:w=626:h=966:color=0xE2BE72@0.92:t=3[framed];[1:v]format=rgba[ov];[framed][ov]overlay=0:0:shortest=1[out]"
  args += ['-loop','1','-framerate',str(FPS),'-i',str(UA/overlay.relative_to(R)),'-t',f'{dur:.6f}','-filter_complex',graph,'-map','[out]','-frames:v',str(s['frames']),'-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','24','-video_track_timescale','12288',str(temp)]
  ub(*args)
  concat.append(temp);story.append({'start':round(cursor,6),'end':round(cursor+dur,6),'frames':s['frames'],'source':s['file'],'source_seek_seconds':s['seek'],'spoken_idea':s['phrase'],'visual':s['note'],'source_audio':'not used'})
  cursor+=dur
 # Join the frame-aligned clips. Hard cuts land on measured narration pauses or syllabic idea transitions.
 if repair:
  concat=[TMP/f'shot_{j:02d}.mp4' for j in range(len(SHOTS))]
 listfile=TMP/'concat.txt';listfile.write_text(''.join(f"file '{p}'\n" for p in concat))
 silent=TMP/'scene_02_v3_picture.mp4';ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-f','concat','-safe','0','-i',str(listfile),'-c','copy','-movflags','+faststart',str(silent))
 # Extract frame references for contact sheet, keeping media generation outside final images.
 times=[.55,1.35,2.3,3.55,5.1,7.15,9.1,10.95,12.5,13.25]; thumbs=[]
 for j,t in enumerate(times):
  p=TMP/f'contact_{j:02d}.jpg';ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-ss',str(t),'-i',str(silent),'-frames:v','1','-q:v','3',str(p));thumbs.append((t,Image.open(p).convert('RGB')))
 cw,ch=480,270;gap=16;pad=20;cols=2;rows=math.ceil(len(thumbs)/cols);sheet=Image.new('RGB',(pad*2+cols*cw+gap, pad*2+rows*(ch+27)),(5,13,27));d=ImageDraw.Draw(sheet);small=ImageFont.truetype(str(FONT/'Montserrat-500.ttf'),18)
 for k,(t,im) in enumerate(thumbs):
  x=pad+(k%cols)*(cw+gap);y=pad+(k//cols)*(ch+27);sheet.paste(im.resize((cw,ch),Image.Resampling.LANCZOS),(x,y));d.text((x,y+ch+3),f'{t:.2f} s',font=small,fill=GOLD)
 sheet.save(OUT,quality=94)
 meta={'version':'Scene 02 V3 live-action editorial redesign','picture_silent_temp':str(silent),'frames':326,'fps':24,'picture_duration':326/24,'source_duration':13.557551,'shots':story,'contact_sheet':str(OUT.relative_to(R)),'original_media_unchanged':True,'source_clip_audio_used':False,'shot_changes_basis':'voice pauses and narration script; exact word times not claimed'}
 (HERE/'scene_02_v3_storyboard.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta,indent=2))
if __name__=='__main__':main()
