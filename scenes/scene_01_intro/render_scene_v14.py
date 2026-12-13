#!/usr/bin/env python3
"""Isolated Scene 01 v14 renderer: clearer reveals and a held final composition."""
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
FRAMES=HERE/"frames_v14"
CONTACT=ROOT/"exports/previews/scene_01_v14_contact_sheet.jpg"
AB=ROOT/"exports/previews/scene_01_v13_v14_sleigh_depth_comparison.jpg"
LOG=ROOT/"logs/scene_01_v14_render.log"
for p in (CONTACT,AB,LOG):
    if p.exists(): raise SystemExit(f"Refusing to overwrite {p}")
C.FPS=FPS; C.DURATION=DURATION; C.TOTAL_FRAMES=TOTAL_FRAMES
C.BEATS=C.BEATS.__class__(fade_in_end=1.00,star_in_start=.30,star_in_end=1.75,
 logo_in_start=.85,logo_in_end=2.15,logo_hold_end=2.65,logo_flight_end=3.50,
 logo_corner_fade_start=3.30,logo_corner_fade_end=3.95,eyebrow_start=3.20,
 eyebrow_end=4.00,title_start=3.85,title_end=4.75,subtitle_start=4.85,
 subtitle_end=5.65,shimmer_start=6.35,shimmer_end=7.20,
 type_out_start=9.72,type_out_end=9.952653,fade_out_start=9.70,fade_out_end=DURATION)
C.TITLE_SIZE=118; C.TITLE_TRACKING=10
C.SUBTITLE_SIZE=48; C.SUBTITLE_TRACKING=6
C.BRAND_SUB_SIZE=18; C.BRAND_SUB_TRACKING=5
C.CORNER_SUB_SIZE=14; C.CORNER_SUB_TRACKING=4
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
class Scene01V14(Scene01V3Base):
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
                 fill=(8,48+k*2,43,int(108*a)))
                d.polygon([(cx,y+2),(cx+w*.61,y+h*.218),(cx+w*1.16,y+h*.36),(cx+3,y+h*.31)],
                          fill=(3,25,31,int(78*a)))
                d.polygon([(cx,y+2),(cx-w*.61,y+h*.218),(cx-w*1.16,y+h*.36),(cx-3,y+h*.31)],
                          fill=(18,72,52,int(72*a)))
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
    def _depth_trees(self,frame,t):
        # Distant, atmospheric firs create a layered forest edge and parallax cue.
        a=smoothstep(.7,2.0,t)*(1-smoothstep(9.35,9.85,t))
        if a<=.002:return
        l=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(l)
        for idx,(cx,base,h,w) in enumerate(((210,1010,440,86),(330,1040,530,105),(1590,1035,500,100),(1720,1005,430,82))):
            drift=math.sin(t*.19+idx)*3*(1+idx%2)
            x=cx+drift;y=base-h
            d.ellipse((x-w*.45,base-5,x+w*.47,base+12),fill=(0,0,0,int(36*a)))
            for k in range(7):
                yy=y+k*h*.125;ww=w*(.18+.12*k)
                d.polygon([(x,yy),(x+ww,yy+h*.20),(x+ww*.52,yy+h*.17),
                    (x+ww*1.28,yy+h*.31),(x-ww*1.28,yy+h*.31),
                    (x-ww*.52,yy+h*.17),(x-ww,yy+h*.20)],
                    fill=(7,31+k,37,int((42-2*k)*a)))
            d.line((x,y+12,x,base-20),fill=(77,57,42,int(48*a)),width=5)
        # Perspective rays converge softly into the distant navy horizon.
        horizon=(960,805)
        for x in range(-100,2101,220):
            d.line((horizon[0],horizon[1],x,1080),fill=(128,163,204,int(8*a)),width=2)
        frame.paste(l,(0,0),l)
    def _balloons(self,frame,t):
        # Branded balloon groups rise slowly through the shot, with slight phase offsets
        # and ribbon lag to suggest buoyancy without competing with the title.
        reveal=smoothstep(1.55,2.2,t)
        fade=1-smoothstep(9.48,9.88,t)
        alpha=reveal*fade
        if alpha<=.002:return
        layer=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(layer)
        sets=((430,410,[(0,-15,48,(166,43,55)),(-57,24,44,(31,94,79)),(55,26,43,(197,145,64)),(0,63,45,(177,67,70))]),
              (1490,405,[(0,-18,47,(27,85,76)),(-55,20,43,(177,45,55)),(55,21,44,(197,145,64)),(2,62,46,(35,86,130))]),
              (690,435,[(-43,0,34,(183,136,62)),(0,-24,37,(163,43,54)),(43,0,34,(30,91,75))]))
        elapsed=max(0.0,t-2.0)
        drift=76*smoothstep(2.0,9.55,t)
        logo=Image.open(ROOT/"assets/logo/yca_logo.png").convert("RGBA")
        for gi,(cx0,cy0,items) in enumerate(sets):
            strength=.74 if gi==2 else 1.0
            phase=gi*1.7
            group_sway=9*math.sin(elapsed*.62+phase)
            cx=cx0+group_sway
            cy=cy0-drift+5*math.sin(elapsed*.8+phase)
            knot=(cx,cy+(112 if gi<2 else 100))
            # Fine strings are drawn first; each line lags the balloon with a slow curve.
            for bi,(ox,oy,r,col) in enumerate(items):
                bx=cx+ox+4.3*math.sin(elapsed*.95+phase+bi*.52)
                by=cy+oy+3.2*math.sin(elapsed*.78+phase+bi*.71)
                pts=[]
                for q in range(15):
                    u=q/14
                    sway=7*math.sin(elapsed*.9+phase+bi*.5-u*1.45)*u
                    pts.append((bx+(knot[0]-bx)*u+sway,
                                by+r+12+(knot[1]-by-r-12)*u))
                d.line(pts,fill=(241,223,188,int(154*alpha*strength)),width=2)
            for bi,(ox,oy,r,col) in enumerate(items):
                bx=cx+ox+4.3*math.sin(elapsed*.95+phase+bi*.52)
                by=cy+oy+3.2*math.sin(elapsed*.78+phase+bi*.71)
                a=alpha*strength
                # Ambient occlusion, pearlescent shaded shell and a directional highlight.
                d.ellipse((bx-r+10,by-r+17,bx+r+13,by+r+21),fill=(0,0,0,int(58*a)))
                d.ellipse((bx-r,by-r,bx+r,by+r*1.05),fill=(10,19,32,int(248*a)),outline=(245,220,172,int(235*a)),width=2)
                d.ellipse((bx-r+4,by-r+4,bx+r-4,by+r-4),fill=(*col,int(250*a)))
                d.ellipse((bx-r*.46,by-r*.78,bx+r*.56,by+r*.50),fill=(*tuple(min(255,int(v*1.28+18)) for v in col),int(118*a)))
                d.ellipse((bx-r*.54,by-r*.72,bx-r*.25,by-r*.36),fill=(255,251,234,int(194*a)))
                d.arc((bx-r*.73,by-r*.76,bx+r*.72,by+r*.68),207,318,fill=(255,237,198,int(177*a)),width=2)
                d.polygon([(bx-r*.14,by+r*.96),(bx+r*.14,by+r*.96),(bx+3,by+r+13),(bx-3,by+r+13)],fill=(*col,int(238*a)))
                # Small ivory YCA seal uses the untouched transparent logo image as its print.
                badge=max(22,min(31,int(r*.64)))
                seal=Image.new("RGBA",(badge+8,badge+8),(0,0,0,0));sd=ImageDraw.Draw(seal)
                sd.ellipse((1,1,badge+6,badge+6),fill=(250,241,216,int(241*a)),outline=(243,204,122,int(245*a)),width=2)
                emblem=logo.copy();emblem.thumbnail((badge-2,badge-2),Image.Resampling.LANCZOS)
                seal.alpha_composite(emblem,((seal.width-emblem.width)//2,(seal.height-emblem.height)//2))
                # Slight surface curvature: the stamp follows the highlight and remains legible.
                seal.putalpha(seal.getchannel("A").point(lambda p:int(p*a)))
                layer.alpha_composite(seal,(round(bx-seal.width/2),round(by-seal.height/2+2)))
            # Shared gold knot plus two dimensional satin ribbons which trail with drag.
            kx,ky=knot
            d.ellipse((kx-9,ky-7,kx+9,ky+7),fill=(222,179,98,int(247*alpha*strength)),outline=(255,239,198,int(230*alpha*strength)),width=2)
            for side in (-1,1):
                ribbon=[];edge=[]
                for q in range(28):
                    u=q/27
                    flutter=math.sin(elapsed*.92+phase+u*5.0)*10*u
                    x=kx+side*(u*29+math.sin(u*math.tau*1.25+phase)*16*u)+flutter
                    y=ky+u*(78 if gi<2 else 58)+math.sin(u*math.tau*1.25+phase)*9*u+2*math.sin(elapsed*.65+phase)*u
                    ribbon.append((x,y));edge.append((x-1.6,y))
                d.line(ribbon,fill=(147,37,49,int(230*alpha*strength)),width=8)
                d.line(edge,fill=(255,218,145,int(210*alpha*strength)),width=2)
                # Fold glint follows one edge to make each ribbon read as satin, not string.
                d.line(ribbon[5:19],fill=(221,117,101,int(156*alpha*strength)),width=2)
        frame.paste(layer,(0,0),layer)
    def _sleigh(self,frame,t):
        # Broad sky sweep staged clear of the corner logo and central title.
        u=max(0.0,min(1.0,(t-.92)/(9.72-.92)));p=u*u
        if p<=0 or p>=1:return
        a=min(1.0,smoothstep(.92,1.38,t),1-smoothstep(9.72,9.952653,t))
        if a<=.001:return
        scale=1.48+.08*math.sin(math.pi*p)
        # Cubic flight curve: enter high, arc across the star's upper field,
        # then descend below the top-left YCA lockup as the sleigh exits.
        q=1-p
        x0=q**3*2050+3*q*q*p*1250+3*q*p*p*200+p**3*(-1050)
        y0=q**3*145+3*q*q*p*30+3*q*p*p*310+p**3*225+4*math.sin(t*.82)
        trail=Image.new("RGBA",(C.W,C.H));td=ImageDraw.Draw(trail)
        # Three soft gold motion ribbons trail the sleigh, stretched by its slower sweep.
        for j,(offset,alpha,width) in enumerate(((0,105,5),(17,58,3),(35,30,2))):
            pts=[]
            for q in range(42):
                u=q/41
                xx=x0+30+u*(600*scale)
                yy=y0+43*scale+math.sin(u*math.tau*.72+t*.95+j*.24)*(13+offset*.18)*scale+offset
                pts.append((xx,yy))
            td.line(pts,fill=(255,211,130,int(alpha*a)),width=max(1,int(width*scale)))
        layer=Image.new("RGBA",(C.W,C.H));d=ImageDraw.Draw(layer)
        shadow=(7,18,38,int(155*a));antique=(212,162,80,int(245*a));light=(255,229,168,int(242*a))
        # Layout in flight order: lead reindeer at left, sleigh trailing at right.
        # Their yoke points follow the body bob so the leather traces stay attached.
        deer_xy=[]
        for n in range(3):
            x=x0+n*91*scale
            gait=math.tau*1.15*t+n*0.72
            bob=2.4*math.sin(gait)
            y=y0+(n%2)*7*scale+bob
            deer_xy.append((x,y,gait))

        # Paired leather traces run continuously through every yoke and terminate
        # on the sleigh bow. A tiny moving sag gives them tension without a rigid look.
        def trace(p0,p1,phase):
            pts=[]
            for k in range(17):
                q=k/16
                slack=(2.0+1.7*(.5+.5*math.sin(t*2.2+phase)))*scale*math.sin(math.pi*q)
                pts.append((p0[0]+(p1[0]-p0[0])*q,
                            p0[1]+(p1[1]-p0[1])*q+slack))
            d.line(pts,fill=(27,18,23,int(190*a)),width=max(5,int(6*scale)))
            d.line(pts,fill=(142,56,47,int(242*a)),width=max(3,int(3.2*scale)))
            d.line(pts,fill=(238,198,124,int(225*a)),width=max(1,int(1.1*scale)))
        for rail in (-2.0,2.0):
            for n,(x,y,gait) in enumerate(deer_xy):
                start=(x+64*scale,y+(8+rail)*scale)
                if n<2:
                    nx,ny,_=deer_xy[n+1]
                    end=(nx+31*scale,ny+(8+rail)*scale)
                else:
                    end=(x0+377*scale,y0+(29+rail)*scale)
                trace(start,end,n*1.3+rail)

        # Each reindeer is a complete shaded unit with a readable shoulder yoke,
        # face left, bob to the gait and alternate their leg strokes in motion.
        for n,(x,y,gait) in enumerate(deer_xy):
            deer=Image.new("RGBA",(round(96*scale),round(104*scale)))
            dd=ImageDraw.Draw(deer);dy=52*scale
            body=[(0*scale,2*scale+dy),(17*scale,-7*scale+dy),(48*scale,-8*scale+dy),(68*scale,dy),(61*scale,17*scale+dy),(18*scale,18*scale+dy)]
            dd.polygon([(xx+4*scale,yy+5*scale) for xx,yy in body],fill=shadow)
            dd.polygon(body,fill=antique,outline=light)
            dd.ellipse((49*scale,-27*scale+dy,71*scale,-5*scale+dy),fill=(231,192,118,int(250*a)),outline=light,width=max(1,int(2*scale)))
            dd.ellipse((64*scale,-20*scale+dy,68*scale,-16*scale+dy),fill=(20,30,44,int(255*a)))
            dd.ellipse((68*scale,-13*scale+dy,73*scale,-8*scale+dy),fill=(209,54,55,int(255*a)) if n==0 else light)
            # Side harness and a clearly visible gold shoulder yoke ring.
            dd.line((23*scale,5*scale+dy,52*scale,7*scale+dy),fill=(132,48,49,int(235*a)),width=max(2,int(4*scale)))
            dd.line((31*scale,1*scale+dy,34*scale,17*scale+dy),fill=(77,31,34,int(255*a)),width=max(4,int(6*scale)))
            dd.line((31*scale,1*scale+dy,34*scale,17*scale+dy),fill=(235,190,112,int(255*a)),width=max(1,int(2*scale)))
            dd.ellipse((27*scale,5*scale+dy,37*scale,15*scale+dy),fill=(44,31,30,int(255*a)),outline=(255,225,157,int(255*a)),width=max(1,int(2*scale)))
            # Alternating front/back leg cadence, synchronized loosely across the team.
            for leg,dx in enumerate((22,52)):
                step=math.sin(gait+leg*math.pi)*5.5*scale
                lift=max(0.0,math.cos(gait+leg*math.pi))*4.0*scale
                knee=(dx-4)*scale+step*.55
                hoof=(dx+2)*scale+step
                dd.line((dx*scale,14*scale+dy,knee,32*scale+dy-lift,hoof,39*scale+dy-lift),fill=light,width=max(2,int(3*scale)))
            # Antlers branching upward from the crown.
            dd.line((61*scale,-24*scale+dy,56*scale,-39*scale+dy,48*scale,-47*scale+dy),fill=light,width=max(2,int(2*scale)))
            dd.line((56*scale,-39*scale+dy,59*scale,-49*scale+dy),fill=light,width=max(2,int(2*scale)))
            dd.line((64*scale,-24*scale+dy,73*scale,-37*scale+dy,82*scale,-43*scale+dy),fill=light,width=max(2,int(2*scale)))
            dd.line((73*scale,-37*scale+dy,72*scale,-48*scale+dy),fill=light,width=max(2,int(2*scale)))
            deer=deer.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            layer.paste(deer,(round(x),round(y-dy)),deer)
        sx=x0+365*scale;sy=y0+3*scale
        d.arc((sx-9*scale,sy+1*scale,sx+164*scale,sy+85*scale),190,346,fill=shadow,width=max(8,int(14*scale)))
        d.arc((sx-8*scale,sy-3*scale,sx+161*scale,sy+78*scale),190,344,fill=light,width=max(4,int(7*scale)))
        d.polygon([(sx+12*scale,sy+26*scale),(sx+141*scale,sy+25*scale),(sx+122*scale,sy+58*scale),(sx+30*scale,sy+58*scale)],fill=(125,70,35,int(255*a)),outline=light)
        d.polygon([(sx+25*scale,sy+31*scale),(sx+126*scale,sy+31*scale),(sx+114*scale,sy+49*scale),(sx+36*scale,sy+49*scale)],fill=(44,49,57,int(240*a)))
        d.line((sx+18*scale,sy+28*scale,sx+139*scale,sy+28*scale),fill=(247,205,124,int(250*a)),width=max(3,int(5*scale)))
        d.line((sx+17*scale,sy+65*scale,sx+145*scale,sy+67*scale,sx+167*scale,sy+56*scale,sx+168*scale,sy+48*scale),fill=light,width=max(4,int(7*scale)))
        # Santa's red coat, white beard, face, hat, mitten and parcel sack.
        d.ellipse((sx+70*scale,sy-35*scale,sx+99*scale,sy-6*scale),fill=(242,220,190,int(255*a)),outline=light,width=max(1,int(2*scale)))
        d.polygon([(sx+65*scale,sy-26*scale),(sx+83*scale,sy-53*scale),(sx+104*scale,sy-25*scale)],fill=(158,37,47,int(255*a)),outline=light)
        d.ellipse((sx+79*scale,sy-58*scale,sx+89*scale,sy-48*scale),fill=(255,246,225,int(255*a)))
        d.polygon([(sx+61*scale,sy-1*scale),(sx+107*scale,sy-1*scale),(sx+119*scale,sy+34*scale),(sx+58*scale,sy+34*scale)],fill=(159,38,47,int(255*a)),outline=light)
        d.polygon([(sx+68*scale,sy+1*scale),(sx+99*scale,sy+1*scale),(sx+106*scale,sy+26*scale),(sx+65*scale,sy+26*scale)],fill=(190,51,55,int(255*a)))
        d.line((sx+61*scale,sy+30*scale,sx+116*scale,sy+30*scale),fill=(255,242,220,int(255*a)),width=max(3,int(6*scale)))
        d.ellipse((sx+54*scale,sy+7*scale,sx+69*scale,sy+22*scale),fill=(248,224,192,int(255*a)))
        d.ellipse((sx+101*scale,sy+36*scale,sx+134*scale,sy+65*scale),fill=(45,94,78,int(255*a)),outline=light,width=max(2,int(3*scale)))
        d.arc((sx+108*scale,sy+36*scale,sx+128*scale,sy+57*scale),180,360,fill=(239,198,115,int(255*a)),width=max(2,int(3*scale)))
        # Layer the group so the soft trail sits behind the illustrated sleigh.
        frame.paste(trail,(0,0),trail);frame.paste(layer,(0,0),layer)
    def _gifts(self,frame,t):
        a=smoothstep(5.75,6.55,t)*(1-smoothstep(9.55,9.90,t))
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
        f=self._background(t);self._depth_trees(f,t);self._trees(f,t);self._balloons(f,t)
        self._draw_twinkles(f,t);self._draw_star(f,t)
        # Keep the sleigh legible as it crosses the star, then restore foreground ornaments.
        self._sleigh(f,t);self._ornaments(f,t);self._draw_snow(f,t);self._draw_gold(f,t)
        self._draw_logo(f,t);self._draw_type(f,t);self._gifts(f,t);self._draw_gold_forground(f,t)
        f=self._grade(f,frame_index)
        fade=smoothstep(0,C.BEATS.fade_in_end,t)*(1-smoothstep(C.BEATS.fade_out_start,C.BEATS.fade_out_end,t))
        return Image.blend(self.noise_black,f,max(0,min(1,fade))) if fade<.999 else f
def build_sheets():
    samples=[.35,1.25,2.30,3.25,4.45,5.35,6.45,7.45,8.45,9.45,9.72,9.85,9.9167]
    cols,tw,th,margin,gutter,label=4,480,270,24,14,28
    rows=math.ceil(len(samples)/cols);sheet=Image.new("RGB",(margin*2+cols*tw+(cols-1)*gutter,margin*2+rows*(th+label)+(rows-1)*gutter),(3,13,30))
    d=ImageDraw.Draw(sheet);font=load_font(C.FONT_BRAND,16)
    for i,s in enumerate(samples):
        fi=min(TOTAL_FRAMES-1,max(0,round(s*FPS)));im=Image.open(FRAMES/f"frame_{fi:04d}.jpg").convert("RGB")
        row,col=divmod(i,cols);x=margin+col*(tw+gutter);y=margin+row*(th+label+gutter)
        sheet.paste(im.resize((tw,th),Image.Resampling.LANCZOS),(x,y));d.text((x,y+th+5),f"{s:.2f}s",font=font,fill=(226,190,114))
    sheet.save(CONTACT,quality=94)
    times=[.45,1.40,2.60,3.60,4.65,5.75,6.80,7.80,8.75,9.25,9.55,9.80,9.9167]
    cw,ch,gap,margin=384,216,12,20;ab=Image.new("RGB",(margin*2+cw*2+gap,margin*2+len(times)*250),(3,13,30));da=ImageDraw.Draw(ab);small=load_font(C.FONT_BRAND,13)
    da.text((margin,5),"V13",font=small,fill=(226,190,114));da.text((margin+cw+gap,5),"V14",font=small,fill=(226,190,114))
    for row,s in enumerate(times):
        fi=min(TOTAL_FRAMES-1,max(0,round(s*FPS)));y=margin+row*250
        for col,folder in enumerate((ROOT/"scenes/scene_01_intro/frames_v13",FRAMES)):
            im=Image.open(folder/f"frame_{fi:04d}.jpg").convert("RGB").resize((cw,ch),Image.Resampling.LANCZOS)
            x=margin+col*(cw+gap);ab.paste(im,(x,y));da.text((x,y+ch+4),f"{s:.2f}s",font=small,fill=(226,190,114))
    ab.save(AB,quality=93)
def main():
    FRAMES.mkdir(parents=True,exist_ok=True);scene=Scene01V14();started=time.perf_counter()
    # Retain layered snow while reducing foreground particle competition.
    scene.snow_far=scene.snow_far[:165];scene.snow_mid=scene.snow_mid[:92]
    scene.snow_opt=scene.snow_opt[:34];scene.gold=scene.gold[:58]
    scene.gold_foreground=scene.gold_foreground[:7];scene.twinkles=scene.twinkles[:20]
    existing=sorted(FRAMES.glob("frame_*.jpg"))
    start=len(existing)
    if any(p.name!=f"frame_{i:04d}.jpg" for i,p in enumerate(existing)) or start>TOTAL_FRAMES:
        raise SystemExit("Existing v4 frames are not a contiguous resumable sequence.")
    with LOG.open("x",encoding="utf-8") as log:
        log.write(f"Scene 01 v14 render {C.W}x{C.H} {FPS}fps {TOTAL_FRAMES} frames duration={DURATION:.6f}s\n")
        log.write(f"resuming_after_existing_v8_frames={start}\n")
        for i in range(start,TOTAL_FRAMES):
            t=min(i/FPS,DURATION-1/FPS);scene.render(t,i).save(FRAMES/f"frame_{i:04d}.jpg",quality=95,subsampling=0,optimize=False)
            if i==0 or (i+1)%24==0 or i+1==TOTAL_FRAMES:log.write(f"frame {i+1}/{TOTAL_FRAMES} t={t:.6f}s\n")
        log.write(f"elapsed_seconds={time.perf_counter()-started:.3f}\n")
    build_sheets();print(FRAMES);print(CONTACT);print(AB)
if __name__=="__main__":main()
