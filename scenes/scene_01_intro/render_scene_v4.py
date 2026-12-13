#!/usr/bin/env python3
"""Isolated Scene 01 v4 renderer: retain v3 lockup; add curated festive edge layers."""
from __future__ import annotations
import math, sys, time
from pathlib import Path
from PIL import Image, ImageDraw
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
from engine import config as C
from engine.scene import Scene01
from engine.utils import ease_out_cubic,load_font,smoothstep,paste_centered,screen_sprite
DURATION=9.952653
FPS=24
TOTAL_FRAMES=round(DURATION*FPS)
FRAMES=HERE/"frames_v4"
CONTACT=ROOT/"exports/previews/scene_01_v4_contact_sheet.jpg"
AB=ROOT/"exports/previews/scene_01_v3_v4_ab_comparison.jpg"
LOG=ROOT/"logs/scene_01_v4_render.log"
for p in (CONTACT,AB,LOG):
    if p.exists(): raise SystemExit(f"Refusing to overwrite {p}")
C.FPS=FPS; C.DURATION=DURATION; C.TOTAL_FRAMES=TOTAL_FRAMES
C.BEATS=C.BEATS.__class__(fade_in_end=.90,star_in_start=.30,star_in_end=1.75,
 logo_in_start=.85,logo_in_end=2.15,logo_hold_end=3.10,logo_flight_end=4.30,
 logo_corner_fade_start=4.05,logo_corner_fade_end=4.65,eyebrow_start=3.45,
 eyebrow_end=4.40,title_start=3.75,title_end=5.15,subtitle_start=5.10,
 subtitle_end=6.05,shimmer_start=6.55,shimmer_end=7.55,
 type_out_start=8.60,type_out_end=9.38,fade_out_start=9.15,fade_out_end=DURATION)
class Scene01V3Base(Scene01):
    def _draw_star(self,frame,t):
        reveal=smoothstep(C.BEATS.star_in_start,C.BEATS.star_in_end,t)
        if reveal<=0:return
        breath=1+.027*math.cos(math.tau*(t-2.8)/5.6)
        reveal_scale=.86+.14*ease_out_cubic(reveal)
        size=int(round(C.STAR_SIZE*reveal_scale*breath))
        centre=(C.STAR_CENTER[0],C.STAR_CENTER[1]+2*math.sin(t*.45))
        screen_sprite(frame,self.sprites["star_glow"],centre,int(size*2.05),.48*reveal)
        screen_sprite(frame,self.sprites["flare"],centre,int(size*2.55),.22*reveal)
        paste_centered(frame,self.star,centre,size,.98*reveal)
class Scene01V4(Scene01V3Base):
    def _trees(self,frame,t):
        a=smoothstep(.45,2.6,t)*(1-smoothstep(8.85,9.55,t))
        if a<=.001:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        for side,cx,base,h in ((-1,105,1055,650),(1,1810,1045,590)):
            cx+=math.sin(t*.22+side)*5
            for k in range(5):
                y=base-h+k*h*.155; w=38+k*26
                d.polygon([(cx,y),(cx+w,y+h*.245),(cx+w*.61,y+h*.218),
                 (cx+w*1.16,y+h*.36),(cx-w*1.16,y+h*.36),(cx-w*.61,y+h*.218),(cx-w,y+h*.245)],
                 fill=(8,48+k*2,43,int(92*a)))
            d.rectangle((cx-10,base-10,cx+10,base+45),fill=(67,44,28,int(58*a)))
            # A curved, low-key garland follows the boughs rather than floating around them.
            for gi in range(4):
                f=.30+gi*.16;y=base-h*f
                spread=20+96*(1-f)
                pts=[]
                for q in range(17):
                    u=q/16
                    xx=cx+(u*2-1)*spread
                    yy=y+math.sin(u*math.tau)*12
                    pts.append((xx,yy))
                d.line(pts,fill=(224,181,92,int(92*a)),width=2)
                for q in (2,6,10,14):
                    xx,yy=pts[q];rr=4
                    d.ellipse((xx-rr,yy-rr,xx+rr,yy+rr),fill=(255,221,146,int(178*a)))
            for k in range(13):
                f=(k+1)/15;y=base-h*f;spread=15+88*(1-f)
                x=cx+math.sin(k*1.91+side)*spread*.60;r=3.6 if k%4 else 5.4
                col=(239,193,98,int(155*a)) if k%4 else (162,44,54,int(135*a))
                d.ellipse((x-r,y-r,x+r,y+r),fill=col)
        frame.paste(l,(0,0),l)
    def _ornaments(self,frame,t):
        a=smoothstep(.85,2.15,t)*(1-smoothstep(8.85,9.45,t))
        if a<=.001:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        for i,(x,y,r,c) in enumerate(((274,222,31,(188,137,57)),(1650,276,26,(166,51,60)),(1762,205,35,(46,103,84)))):
            xx=x+math.sin(t*1.15+i*1.7)*(5.5 if i==0 else 3.5)
            d.line((x,132,xx,y-r),fill=(195,165,107,int(110*a)),width=2)
            d.rounded_rectangle((xx-r*.2,y-r-7,xx+r*.2,y-r+3),radius=2,fill=(211,184,123,int(190*a)))
            d.ellipse((xx-r,y-r,xx+r,y+r),fill=(*c,int(172*a)),outline=(237,204,139,int(205*a)),width=2)
            d.ellipse((xx-r*.48,y-r*.62,xx-r*.1,y-r*.2),fill=(255,245,218,int(105*a)))
        bx,by=1540,114
        for x in (bx-10,bx+11):
            y=by+29
            d.polygon([(x-15,y-15),(x+15,y-15),(x+11,y+5),(x+5,y+17),(x-5,y+17),(x-11,y+5)],
             fill=(202,166,94,int(150*a)),outline=(244,219,164,int(175*a)))
            d.ellipse((x-3,y+13,x+3,y+20),fill=(255,226,153,int(180*a)))
        d.ellipse((bx-21,by-15,bx-2,by+8),outline=(217,181,111,int(150*a)),width=3)
        d.ellipse((bx+2,by-15,bx+21,by+8),outline=(217,181,111,int(150*a)),width=3)
        d.ellipse((bx-4,by-4,bx+4,by+4),fill=(217,181,111,int(150*a)))
        frame.paste(l,(0,0),l)
    def _sleigh(self,frame,t):
        a=smoothstep(.68,1.15,t)*(1-smoothstep(2.45,3.15,t))
        if a<=.001:return
        x0=1910-440*smoothstep(.72,2.92,t); y0=139+14*math.sin(t*1.1)
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l);g=(239,213,161,int(125*a))
        for n in range(3):
            x=x0+n*70;y=y0+(n%2)*5
            d.ellipse((x,y,x+28,y+13),fill=g);d.line((x+22,y+7,x+31,y-5,x+35,y-14),fill=g,width=2)
            d.ellipse((x+32,y-8,x+39,y-1),fill=g)
            for dx in (5,21):d.line((x+dx,y+10,x+dx-3,y+25,x+dx+1,y+28),fill=g,width=2)
            d.line((x+35,y-10,x+30,y-18,x+31,y-23),fill=g,width=2)
            d.line((x+35,y-10,x+40,y-17,x+41,y-23),fill=g,width=2)
        d.line((x0+31,y0+13,x0+225,y0+18),fill=g,width=2)
        sx,sy=x0+246,y0+7
        d.arc((sx,sy,sx+64,sy+30),190,340,fill=g,width=3)
        d.line((sx+7,sy+16,sx+60,sy+16),fill=g,width=3);d.line((sx+13,sy+16,sx+4,sy+29,sx+57,sy+29),fill=g,width=2)
        d.ellipse((sx+20,sy-9,sx+36,sy+7),fill=g);d.polygon([(sx+15,sy-6),(sx+28,sy-21),(sx+40,sy-6)],fill=g)
        d.arc((x0-48,y0-28,x0+180,y0+47),188,332,fill=(255,222,155,int(42*a)),width=2)
        frame.paste(l,(0,0),l)
    def _gifts(self,frame,t):
        a=smoothstep(6.35,7.25,t)*(1-smoothstep(8.95,9.52,t))
        if a<=.001:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        for x,y,w,h,c in ((76,922,104,82,(30,73,92)),(1688,946,132,77,(81,37,51)),(1797,987,82,53,(126,94,49))):
            yy=y+(1-ease_out_cubic(a))*18
            d.rounded_rectangle((x,yy,x+w,yy+h),radius=4,fill=(*c,int(140*a)),outline=(230,195,129,int(150*a)),width=2)
            d.rectangle((x+w*.44,yy,x+w*.56,yy+h),fill=(221,184,113,int(160*a)))
            d.rectangle((x,yy+h*.42,x+w,yy+h*.53),fill=(221,184,113,int(140*a)))
            bx=x+w*.5
            d.arc((bx-20,yy-20,bx,yy+4),190,350,fill=(249,222,165,int(180*a)),width=3)
            d.arc((bx,yy-20,bx+20,yy+4),190,350,fill=(249,222,165,int(180*a)),width=3)
        frame.paste(l,(0,0),l)
    def render(self,t,frame_index=0):
        f=self._background(t);self._trees(f,t);self._ornaments(f,t);self._sleigh(f,t)
        self._draw_twinkles(f,t);self._draw_star(f,t);self._draw_snow(f,t);self._draw_gold(f,t)
        self._draw_logo(f,t);self._draw_type(f,t);self._gifts(f,t);self._draw_gold_forground(f,t)
        f=self._grade(f,frame_index)
        fade=smoothstep(0,C.BEATS.fade_in_end,t)*(1-smoothstep(C.BEATS.fade_out_start,C.BEATS.fade_out_end,t))
        return Image.blend(self.noise_black,f,max(0,min(1,fade))) if fade<.999 else f
def build_sheets():
    samples=[.35,1.25,2.30,3.25,4.45,5.35,6.45,7.45,8.45,9.45,9.85]
    cols,tw,th,margin,gutter,label=4,480,270,24,14,28
    rows=math.ceil(len(samples)/cols);sheet=Image.new("RGB",(margin*2+cols*tw+(cols-1)*gutter,margin*2+rows*(th+label)+(rows-1)*gutter),(3,13,30))
    d=ImageDraw.Draw(sheet);font=load_font(C.FONT_BRAND,16)
    for i,s in enumerate(samples):
        fi=min(TOTAL_FRAMES-1,max(0,round(s*FPS)));im=Image.open(FRAMES/f"frame_{fi:04d}.jpg").convert("RGB")
        row,col=divmod(i,cols);x=margin+col*(tw+gutter);y=margin+row*(th+label+gutter)
        sheet.paste(im.resize((tw,th),Image.Resampling.LANCZOS),(x,y));d.text((x,y+th+5),f"{s:.2f}s",font=font,fill=(226,190,114))
    sheet.save(CONTACT,quality=94)
    times=[.45,1.40,2.60,3.60,4.65,5.75,6.80,7.80,8.75,9.55]
    cw,ch,gap,margin=384,216,12,20;ab=Image.new("RGB",(margin*2+cw*2+gap,margin*2+len(times)*250),(3,13,30));da=ImageDraw.Draw(ab);small=load_font(C.FONT_BRAND,13)
    da.text((margin,5),"V3",font=small,fill=(226,190,114));da.text((margin+cw+gap,5),"V4",font=small,fill=(226,190,114))
    for row,s in enumerate(times):
        fi=min(TOTAL_FRAMES-1,max(0,round(s*FPS)));y=margin+row*250
        for col,folder in enumerate((ROOT/"scenes/scene_01_intro/frames_v3",FRAMES)):
            im=Image.open(folder/f"frame_{fi:04d}.jpg").convert("RGB").resize((cw,ch),Image.Resampling.LANCZOS)
            x=margin+col*(cw+gap);ab.paste(im,(x,y));da.text((x,y+ch+4),f"{s:.2f}s",font=small,fill=(226,190,114))
    ab.save(AB,quality=93)
def main():
    FRAMES.mkdir(parents=True,exist_ok=True);scene=Scene01V4();started=time.perf_counter()
    existing=sorted(FRAMES.glob("frame_*.jpg"))
    start=len(existing)
    if any(p.name!=f"frame_{i:04d}.jpg" for i,p in enumerate(existing)) or start>TOTAL_FRAMES:
        raise SystemExit("Existing v4 frames are not a contiguous resumable sequence.")
    with LOG.open("x",encoding="utf-8") as log:
        log.write(f"Scene 01 v4 render {C.W}x{C.H} {FPS}fps {TOTAL_FRAMES} frames duration={DURATION:.6f}s\n")
        log.write(f"resuming_after_existing_frames={start}\n")
        for i in range(start,TOTAL_FRAMES):
            t=min(i/FPS,DURATION-1/FPS);scene.render(t,i).save(FRAMES/f"frame_{i:04d}.jpg",quality=95,subsampling=0,optimize=False)
            if i==0 or (i+1)%24==0 or i+1==TOTAL_FRAMES:log.write(f"frame {i+1}/{TOTAL_FRAMES} t={t:.6f}s\n")
        log.write(f"elapsed_seconds={time.perf_counter()-started:.3f}\n")
    build_sheets();print(FRAMES);print(CONTACT);print(AB)
if __name__=="__main__":main()
