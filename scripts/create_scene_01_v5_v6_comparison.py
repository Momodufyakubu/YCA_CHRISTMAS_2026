from pathlib import Path
from PIL import Image, ImageDraw
R=Path(__file__).resolve().parents[1]
out=R/'exports/previews/scene_01_v5_v6_ab_comparison.jpg'
if out.exists():raise SystemExit(f'Refusing to overwrite {out}')
times=[.45,1.25,2.30,3.25,4.45,5.35,6.45,7.45,8.45,9.45]
w,h,gap,margin=480,270,14,20
im=Image.new('RGB',(margin*2+w*2+gap,margin*2+len(times)*308),(3,13,30));d=ImageDraw.Draw(im)
d.text((margin,5),'V5',fill=(226,190,114));d.text((margin+w+gap,5),'V6',fill=(226,190,114))
for row,t in enumerate(times):
 fi=round(t*24);y=margin+row*308
 for col,folder in enumerate(('frames_v5','frames_v6')):
  frame=R/f'scenes/scene_01_intro/{folder}/frame_{fi:04d}.jpg'
  pic=Image.open(frame).convert('RGB').resize((w,h),Image.Resampling.LANCZOS)
  x=margin+col*(w+gap);im.paste(pic,(x,y));d.text((x,y+h+4),f'{t:.2f}s',fill=(226,190,114))
im.save(out,quality=93)
print(out)
