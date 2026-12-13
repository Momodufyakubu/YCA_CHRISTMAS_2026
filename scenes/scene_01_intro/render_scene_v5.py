#!/usr/bin/env python3
"""Isolated Scene 01 v5 renderer: retain v3 lockup; add curated festive edge layers."""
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
FRAMES=HERE/"frames_v5"
CONTACT=ROOT/"exports/previews/scene_01_v5_contact_sheet.jpg"
AB=ROOT/"exports/previews/scene_01_v4_v5_ab_comparison.jpg"
LOG=ROOT/"logs/scene_01_v5_render.log"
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
class Scene01V5(Scene01V3Base):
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
        a=smoothstep(.45,1.75,t)*(1-smoothstep(8.95,9.48,t))
        if a<=.001:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        # Large jewel-like baubles with layered color, caps and moving highlights.
        for i,(x,y,r,c) in enumerate(((274,236,48,(179,127,49)),(1650,277,43,(154,43,55)),(1762,219,51,(36,92,73)))):
            sway=math.sin(t*.85+i*1.7);xx=x+sway*(8 if i==0 else 5);yy=y+math.cos(t*.7+i)*2
            d.line((x,128,xx,yy-r+4),fill=(198,168,110,int(145*a)),width=3)
            d.ellipse((xx-r+4,yy-r+7,xx+r+5,yy+r+8),fill=(0,0,0,int(54*a)))
            d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(18,29,42,int(220*a)),outline=(239,207,143,int(230*a)),width=3)
            d.ellipse((xx-r+4,yy-r+4,xx+r-4,yy+r-4),fill=(*c,int(225*a)))
            d.ellipse((xx-r*.63,yy-r*.66,xx+r*.45,yy+r*.48),fill=(*tuple(min(255,int(v*1.3+20)) for v in c),int(150*a)))
            d.ellipse((xx-r*.63,yy-r*.60,xx-r*.18,yy-r*.18),fill=(255,250,223,int(185*a)))
            d.arc((xx-r*.78,yy-r*.78,xx+r*.78,yy+r*.78),205,325,fill=(255,229,168,int(185*a)),width=3)
            d.rounded_rectangle((xx-r*.22,yy-r-9,xx+r*.22,yy-r+8),radius=3,fill=(207,174,103,int(230*a)),outline=(255,227,171,int(205*a)),width=2)
            d.ellipse((xx-5,yy-r-5,xx+5,yy-r+4),fill=(255,233,183,int(220*a)))
        bx,by=1539,115
        for x in (bx-13,bx+13):
            y=by+31
            d.polygon([(x-19,y-16),(x+19,y-16),(x+14,y+5),(x+7,y+19),(x-7,y+19),(x-14,y+5)],fill=(182,132,53,int(215*a)),outline=(255,226,155,int(230*a)))
            d.ellipse((x-8,y-12,x+5,y+3),fill=(255,225,147,int(135*a)))
            d.line((x-13,y+5,x+13,y+5),fill=(255,232,176,int(205*a)),width=3)
            d.ellipse((x-5,y+16,x+5,y+26),fill=(250,216,138,int(225*a)))
        d.ellipse((bx-5,by-3,bx+5,by+7),fill=(218,183,108,int(200*a)))
        frame.paste(l,(0,0),l)
    def _sleigh(self,frame,t):
        # Large cinematic sleigh sweep: layered reindeer, decorated runner and warm trail.
        p=smoothstep(.50,3.38,t)
        if p<=0 or p>=1:return
        a=min(1.0,smoothstep(.50,.85,t),1-smoothstep(3.02,3.38,t))
        if a<=.001:return
        x0=1960-2440*ease_out_cubic(p);y0=117-17*math.sin(math.pi*p)+10*math.sin(t*2.1)
        scale=.78+.38*math.sin(math.pi*p)
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        gold=(255,221,157,int(225*a));shadow=(9,22,42,int(145*a))
        for j,(off,alpha,wid) in enumerate(((0,90,4),(15,48,2),(31,27,2))):
            pts=[]
            for q in range(30):
                u=q/29;xx=x0+35+u*(475*scale)
                yy=y0+31*scale+math.sin(u*math.pi*1.25+t*1.8+j*.35)*(17+off*.25)*scale+off;pts.append((xx,yy))
            d.line(pts,fill=(255,204,112,int(alpha*a)),width=max(1,int(wid*scale)))
        for n in range(3):
            x=x0+n*78*scale;y=y0+(n%2)*5*scale
            body=[(x,y),(x+31*scale,y-8*scale),(x+53*scale,y),(x+48*scale,y+13*scale),(x+9*scale,y+14*scale)]
            d.polygon([(xx+3*scale,yy+4*scale) for xx,yy in body],fill=shadow);d.polygon(body,fill=gold)
            d.ellipse((x+43*scale,y-20*scale,x+58*scale,y-5*scale),fill=gold)
            d.line((x+49*scale,y-11*scale,x+59*scale,y-18*scale),fill=gold,width=max(2,int(3*scale)))
            d.ellipse((x+57*scale,y-20*scale,x+61*scale,y-16*scale),fill=(255,244,218,int(235*a)))
            for dx in (12,39):d.line((x+dx*scale,y+9*scale,x+(dx-4)*scale,y+25*scale,x+(dx+1)*scale,y+29*scale),fill=gold,width=max(2,int(3*scale)))
            d.line((x+54*scale,y-17*scale,x+48*scale,y-27*scale,x+49*scale,y-35*scale),fill=gold,width=max(1,int(2*scale)))
            d.line((x+54*scale,y-17*scale,x+61*scale,y-26*scale,x+62*scale,y-34*scale),fill=gold,width=max(1,int(2*scale)))
        d.line((x0+42*scale,y0+13*scale,x0+281*scale,y0+16*scale),fill=gold,width=max(2,int(3*scale)))
        sx=x0+282*scale;sy=y0+4*scale
        d.arc((sx,sy,sx+120*scale,sy+54*scale),188,350,fill=shadow,width=max(4,int(9*scale)))
        d.arc((sx-5*scale,sy-3*scale,sx+117*scale,sy+48*scale),190,344,fill=gold,width=max(3,int(6*scale)))
        d.polygon([(sx+11*scale,sy+19*scale),(sx+102*scale,sy+17*scale),(sx+88*scale,sy+43*scale),(sx+20*scale,sy+43*scale)],fill=(175,111,40,int(228*a)),outline=gold)
        d.line((sx+17*scale,sy+47*scale,sx+107*scale,sy+48*scale,sx+120*scale,sy+40*scale),fill=gold,width=max(3,int(5*scale)))
        d.ellipse((sx+57*scale,sy-24*scale,sx+81*scale,sy),fill=(235,225,205,int(240*a)),outline=gold,width=max(1,int(2*scale)))
        d.polygon([(sx+54*scale,sy-18*scale),(sx+68*scale,sy-39*scale),(sx+84*scale,sy-17*scale)],fill=(174,42,51,int(240*a)),outline=gold)
        d.ellipse((sx+63*scale,sy-42*scale,sx+73*scale,sy-32*scale),fill=(250,238,212,int(245*a)))
        d.polygon([(sx+48*scale,sy+1*scale),(sx+87*scale,sy+1*scale),(sx+95*scale,sy+26*scale),(sx+47*scale,sy+27*scale)],fill=(160,37,48,int(240*a)),outline=gold)
        d.line((sx+50*scale,sy+24*scale,sx+91*scale,sy+24*scale),fill=(255,239,208,int(235*a)),width=max(2,int(4*scale)))
        d.rectangle((sx+64*scale,sy+28*scale,sx+85*scale,sy+43*scale),fill=(36,67,77,int(220*a)),outline=gold)
        frame.paste(l,(0,0),l)
    def _gifts(self,frame,t):
        a=smoothstep(5.95,7.05,t)*(1-smoothstep(9.02,9.66,t))
        if a<=.001:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        def box(x,y,w,h,front,side,top,alpha):
            yy=y+(1-ease_out_cubic(a))*28;depth=25
            d.ellipse((x-9,yy+h+8,x+w+34,yy+h+27),fill=(0,0,0,int(86*alpha)))
            d.polygon([(x+w,yy),(x+w+depth,yy-13),(x+w+depth,yy+h-13),(x+w,yy+h)],fill=(*side,int(255*alpha)),outline=(244,216,159,int(220*alpha)))
            d.polygon([(x,yy),(x+depth,yy-14),(x+w+depth,yy-13),(x+w,yy)],fill=(*top,int(255*alpha)),outline=(255,231,176,int(235*alpha)))
            d.rounded_rectangle((x,yy,x+w,yy+h),radius=7,fill=(*front,int(255*alpha)),outline=(246,214,151,int(240*alpha)),width=3)
            d.polygon([(x+w*.40,yy),(x+w*.55,yy),(x+w*.55,yy+h),(x+w*.40,yy+h)],fill=(226,188,105,int(255*alpha)))
            d.polygon([(x,yy+h*.40),(x+w,yy+h*.40),(x+w,yy+h*.55),(x,yy+h*.55)],fill=(239,207,139,int(245*alpha)))
            d.line((x+w*.40,yy+5,x+w*.40,yy+h-4),fill=(255,236,190,int(220*alpha)),width=2)
            bx=x+w*.48;by=yy+1
            d.ellipse((bx-32,by-29,bx+1,by+1),outline=(255,229,167,int(245*alpha)),width=6)
            d.ellipse((bx+1,by-29,bx+34,by+1),outline=(255,229,167,int(245*alpha)),width=6)
            d.ellipse((bx-8,by-7,bx+8,by+8),fill=(250,222,161,int(255*alpha)))
            d.line((x+9,yy+10,x+w-9,yy+10),fill=(255,239,196,int(90*alpha)),width=2)
        box(42,876,160,121,(24,70,91),(15,47,64),(35,93,111),a)
        box(1652,887,182,119,(101,34,49),(68,22,38),(129,49,60),a)
        box(1787,936,125,77,(139,99,44),(95,64,29),(166,124,59),a*.96)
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
    da.text((margin,5),"V4",font=small,fill=(226,190,114));da.text((margin+cw+gap,5),"V5",font=small,fill=(226,190,114))
    for row,s in enumerate(times):
        fi=min(TOTAL_FRAMES-1,max(0,round(s*FPS)));y=margin+row*250
        for col,folder in enumerate((ROOT/"scenes/scene_01_intro/frames_v4",FRAMES)):
            im=Image.open(folder/f"frame_{fi:04d}.jpg").convert("RGB").resize((cw,ch),Image.Resampling.LANCZOS)
            x=margin+col*(cw+gap);ab.paste(im,(x,y));da.text((x,y+ch+4),f"{s:.2f}s",font=small,fill=(226,190,114))
    ab.save(AB,quality=93)
def main():
    FRAMES.mkdir(parents=True,exist_ok=True);scene=Scene01V5();started=time.perf_counter()
    existing=sorted(FRAMES.glob("frame_*.jpg"))
    start=len(existing)
    if any(p.name!=f"frame_{i:04d}.jpg" for i,p in enumerate(existing)) or start>TOTAL_FRAMES:
        raise SystemExit("Existing v4 frames are not a contiguous resumable sequence.")
    with LOG.open("x",encoding="utf-8") as log:
        log.write(f"Scene 01 v5 render {C.W}x{C.H} {FPS}fps {TOTAL_FRAMES} frames duration={DURATION:.6f}s\n")
        log.write(f"resuming_after_existing_frames={start}\n")
        for i in range(start,TOTAL_FRAMES):
            t=min(i/FPS,DURATION-1/FPS);scene.render(t,i).save(FRAMES/f"frame_{i:04d}.jpg",quality=95,subsampling=0,optimize=False)
            if i==0 or (i+1)%24==0 or i+1==TOTAL_FRAMES:log.write(f"frame {i+1}/{TOTAL_FRAMES} t={t:.6f}s\n")
        log.write(f"elapsed_seconds={time.perf_counter()-started:.3f}\n")
    build_sheets();print(FRAMES);print(CONTACT);print(AB)
if __name__=="__main__":main()
