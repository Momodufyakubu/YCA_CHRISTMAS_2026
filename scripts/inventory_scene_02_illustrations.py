#!/usr/bin/env python3
"""Probe illustration assets and make a review contact sheet from real media frames."""
from pathlib import Path
import subprocess,json,math
from PIL import Image,ImageDraw,ImageFont,ImageOps
R=Path(__file__).resolve().parents[1]; AS=R/'assets/illustrations'; OUT=R/'exports/previews/scene_02_illustration_assets_contact.jpg'; META=R/'logs/scene_02_illustration_asset_inventory.json'; TMP=R/'/tmp' if False else Path('/data/data/com.termux/files/usr/tmp/scene02_asset_thumbs');TMP.mkdir(parents=True,exist_ok=True)
UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
def ub(*a):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,a)],capture_output=True,text=True)
 if p.returncode:raise RuntimeError(p.stderr[-2000:])
 return p
items=[]; thumbs=[]
for p in sorted(AS.iterdir()):
 if not p.is_file():continue
 up=UA/'assets/illustrations'/p.name
 q=json.loads(ub('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(up)).stdout)
 vs=[s for s in q['streams'] if s['codec_type']=='video']; aud=[s for s in q['streams'] if s['codec_type']=='audio']; fmt=q['format'];meta={'file':str(p.relative_to(R)),'bytes':p.stat().st_size,'duration':float(fmt.get('duration',0)),'container':fmt.get('format_name'),'video_streams':[],'audio_streams':[]}
 for s in vs:meta['video_streams'].append({k:s.get(k) for k in ('codec_name','width','height','r_frame_rate','avg_frame_rate','pix_fmt','nb_frames')})
 for s in aud:meta['audio_streams'].append({k:s.get(k) for k in ('codec_name','sample_rate','channels','channel_layout')})
 items.append(meta)
 if vs and meta['duration']>0.1:
  dur=max(meta['duration'],.1)
  # Three moments reveal clip content and any internal shot changes.
  for frac in (.18,.50,.82):
   t=max(0,min(dur-.08,dur*frac));dst=TMP/f'{p.stem}_{int(frac*100)}.jpg'
   ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-ss',f'{t:.3f}','-i',str(up),'-frames:v','1','-vf','scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2:color=black','-q:v','3',str(dst))
   im=Image.open(dst).convert('RGB');thumbs.append((p.name,f'{t:.1f}s',im))
 else:
  im=Image.open(p).convert('RGB');im.thumbnail((480,270),Image.Resampling.LANCZOS);thumbs.append((p.name,'still',im.copy()))
META.write_text(json.dumps(items,indent=2)+'\n')
cellw,cellh=490,310;cols=3;rows=math.ceil(len(thumbs)/cols);sheet=Image.new('RGB',(cols*cellw,rows*cellh),(5,14,28));d=ImageDraw.Draw(sheet);f=ImageFont.truetype(str(R/'assets/fonts/Montserrat-500.ttf'),17)
for i,(name,t,im) in enumerate(thumbs):
 x=(i%cols)*cellw+5;y=(i//cols)*cellh+5
 im=ImageOps.fit(im,(480,270),Image.Resampling.LANCZOS);sheet.paste(im,(x,y));d.rectangle((x,y+270,x+480,y+301),fill=(5,14,28));d.text((x+7,y+276),f'{name}  •  {t}',font=f,fill=(240,219,174))
sheet.save(OUT,quality=94)
print(json.dumps({'count':len(items),'contact_sheet':str(OUT.relative_to(R)),'inventory_json':str(META.relative_to(R)),'assets':items},indent=2))
