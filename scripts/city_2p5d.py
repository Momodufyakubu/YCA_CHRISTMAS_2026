"""Custom navy-and-gold 2.5D city layer for YCA scenes 3 and 4."""
from PIL import Image, ImageDraw
import math

W,H=1920,1080

# Position, width, height, depth. Near towers are wider and taller at frame edges;
# central towers recede toward the avenue's vanishing point.
TOWERS=[
 (-58,176,412,0), (93,134,298,1), (235,148,384,0), (397,118,263,2),
 (525,160,329,1), (688,112,222,3), (812,132,278,2), (1010,122,251,2),
 (1137,161,342,1), (1310,116,240,3), (1441,151,380,0), (1605,121,277,2),
 (1737,162,427,0), (1903,139,321,1), (2040,157,386,0)
]
FACADE=[(8,27,51),(10,37,66),(12,43,74),(8,31,58)]


def _tower(d,x,w,h,depth,t,idx,kind):
    base=577-depth*5
    # Independent depth drift is intentionally restrained so the camera feels alive.
    x+=int(math.sin(t*.19+idx*1.37)*(2+depth*1.4))
    top=base-h
    side=max(15,int(w*.13))
    c=FACADE[(idx+depth)%len(FACADE)]
    sidecol=tuple(max(0,int(v*.55)) for v in c)+(215,)
    front=tuple(min(255,int(v*1.15)) for v in c)+(228,)
    d.polygon([(x,top+10),(x+w,top),(x+w+side,top+15),(x+side,top+27)],fill=(38,75,108,170))
    d.polygon([(x+w,top),(x+w+side,top+15),(x+w+side,base+8),(x+w,base)],fill=sidecol)
    d.polygon([(x,top+10),(x+w,top),(x+w,base),(x,base+8)],fill=front,outline=(83,139,184,100))
    # A bright vertical bevel catches the city light and describes the front plane.
    d.line((x+5,top+18,x+5,base-5),fill=(144,194,222,70),width=2)
    d.line((x+w-5,top+7,x+w-5,base-5),fill=(226,190,114,85 if idx%3==0 else 36),width=2)
    # Crown ledges / stepped roof create a recognizable high-rise silhouette.
    d.line((x-4,top+11,x+w+4,top+2),fill=(173,203,222,95),width=2)
    if idx%3==1:
        d.rectangle((x+w*.38,top-15,x+w*.63,top+3),fill=(8,27,48,225),outline=(121,168,198,85),width=1)
        d.line((x+w*.5,top-15,x+w*.5,top-31),fill=(226,190,114,115),width=2)
    # Receding floor bands and warm/blue window columns.
    cols=max(3,int(w/22));rows=max(5,int(h/29));gap=w/(cols+1)
    for row in range(rows):
        yy=top+30+row*max(15,(h-46)/rows)
        if yy>base-13: continue
        for col in range(cols):
            xx=x+gap*(col+1)
            winw=max(3,int(min(8,gap*.43)));winh=max(5,int(min(13,h/rows*.39)))
            lit=((row*7+col*11+idx*5)%17 in (0,4,9))
            # Window lights breathe slowly, never flicker sharply.
            breath=.82+.18*math.sin(t*.42+row*.3+col*.51+idx)
            if lit:
                color=(226,190,114,int(56*breath)) if (row+col+idx)%3 else (151,203,232,int(61*breath))
            else:
                color=(70,125,166,36)
            d.rectangle((int(xx),int(yy),int(xx+winw),int(yy+winh)),fill=color)
    # A few fine floor bands give the building mass and scale.
    for row in range(1,5):
        yy=int(top+row*h/5)
        d.line((x+2,yy,x+w-2,yy+int(yy*0.001)),fill=(114,163,192,25),width=1)


def _car(d,cx,y,s,direction,color,phase):
    # Each car is drawn as a shaded, foreshortened 3/4 road silhouette.
    w=max(12,92*s);h=max(8,50*s);x0=cx-w/2;y0=y-h/2
    shadow=(0,5,15,int(95+65*s))
    d.ellipse((x0-w*.12,y0+h*.60,x0+w*1.12,y0+h*1.08),fill=shadow)
    body=tuple(int(c*0.68) for c in color)+(244,)
    top=tuple(int(c*1.12) if c*1.12<255 else 255 for c in color)+(250,)
    # Toward-camera cars show their warm headlamps; away cars show small red lamps.
    pts=[(cx-w*.34,y0),(cx+w*.34,y0),(cx+w*.50,y0+h*.78),(cx+w*.39,y0+h),(cx-w*.39,y0+h),(cx-w*.50,y0+h*.78)]
    if direction<0: pts=[(x,2*y0+h-y) for x,y in pts]
    d.polygon(pts,fill=body,outline=(180,204,216,145))
    roof=[(cx-w*.27,y0+h*.20),(cx+w*.27,y0+h*.20),(cx+w*.34,y0+h*.63),(cx-w*.34,y0+h*.63)]
    if direction<0: roof=[(x,2*y0+h-y) for x,y in roof]
    d.polygon(roof,fill=top,outline=(196,220,229,125))
    # windshield/glass receives a cooler, darker value than the painted body
    glass=(7,24,43,235)
    d.polygon([(cx-w*.235,y0+h*.25),(cx+w*.235,y0+h*.25),(cx+w*.28,y0+h*.49),(cx-w*.28,y0+h*.49)],fill=glass)
    if direction<0:
        # Rear face toward camera: restrained red lamps.
        yy=y0+h*.83
        d.ellipse((cx-w*.40,yy,cx-w*.26,yy+h*.12),fill=(231,91,82,225))
        d.ellipse((cx+w*.26,yy,cx+w*.40,yy+h*.12),fill=(231,91,82,225))
    else:
        # Front face toward camera: warm headlamps and a short pavement reflection.
        yy=y0+h*.80
        d.ellipse((cx-w*.43,yy,cx-w*.28,yy+h*.12),fill=(255,224,157,245))
        d.ellipse((cx+w*.28,yy,cx+w*.43,yy+h*.12),fill=(255,224,157,245))
        d.line((cx-w*.37,y0+h,cx-w*.57,y0+h*1.7),fill=(255,220,151,35),width=max(1,int(3*s)))
        d.line((cx+w*.37,y0+h,cx+w*.57,y0+h*1.7),fill=(255,220,151,35),width=max(1,int(3*s)))


def draw_city(im,t,kind='future'):
    """Overlay a dimensional, animated skyline and opposing perspective traffic."""
    layer=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(layer,'RGBA')
    # City haze softens the far skyline and directs the eye to a single vanishing point.
    vp=(960,505)
    d.ellipse((620,270,1300,655),fill=(62,128,181,19 if kind=='security' else 24))
    # Towers first, so the avenue and its traffic sit between the building rows.
    for idx,(x,w,h,depth) in enumerate(TOWERS):
        _tower(d,x,w,h,depth,t,idx,kind)
    # Avenue is a broad recessed plane, narrowing toward the horizon.
    road=(5,19,39,225) if kind=='security' else (7,22,41,223)
    d.polygon([(vp[0]-18,vp[1]),(vp[0]+18,vp[1]),(W+95,825),(-95,825)],fill=road)
    d.polygon([(vp[0]-20,vp[1]),(vp[0]-36,vp[1]+5),(-95,825),(0,825)],fill=(18,50,74,82))
    d.polygon([(vp[0]+20,vp[1]),(vp[0]+36,vp[1]+5),(W+95,825),(W,825)],fill=(18,50,74,82))
    # Edge rails and lane boundaries converge precisely into the city depth.
    for endx,col in [(270,(106,169,210,75)),(640,(226,190,114,73)),(1280,(226,190,114,73)),(1650,(106,169,210,75))]:
        d.line((vp[0],vp[1]+2,endx,822),fill=col,width=2)
    # Perspective lane markers travel outward from the vanishing point.
    for lane in (-1,0,1):
        for k in range(5):
            p=(k*.23+(t*.17)+(0.09 if lane else 0))%1.0
            y=vp[1]+(p*p)*307
            lane_end=vp[0]+lane*520
            x=vp[0]+(lane_end-vp[0])*(p**1.05)
            ww=2+int(p*7);hh=3+int(p*18)
            col=(226,190,114,int(31+48*p)) if (k+lane)%2==0 else (138,190,225,int(22+35*p))
            d.polygon([(x-ww,y),(x+ww,y),(x+ww*1.45,y+hh),(x-ww*1.45,y+hh)],fill=col)
    # Fine moving light traces along the curb reinforce forward camera travel.
    phase=(t*.11)%1.0
    for side in (-1,1):
        for k in range(4):
            p=(phase+k*.25)%1.0;y=vp[1]+p*p*300
            edge=vp[0]+side*(22+540*p)
            d.line((edge,y,edge+side*(9+28*p),y+2+int(8*p)),fill=(135,189,222,int(28+38*p)),width=1+int(2*p))
    # Four cars occupy staggered lanes at independent depths and move in both directions.
    traffic=[
        (0.04,.20,1,(37,112,161)),
        (.38,-.54,-1,(115,77,42)),
        (.71,.53,1,(31,91,120)),
        (.89,-.14,-1,(92,66,39)),
        (.53,.04,1,(130,83,46)),
    ]
    for j,(offset,lane,direction,color) in enumerate(traffic):
        p=(offset+t*.13)%1.0 if direction>0 else (offset-t*.115)%1.0
        # Nonlinear projection: distant traffic is tiny; near traffic grows smoothly.
        y=vp[1]+(p*p)*298
        spread=90+640*p
        x=vp[0]+lane*spread
        scale=.12+.88*(p*p)
        # Distant vehicles remain subdued so composition typography stays clear.
        col=tuple(int(c*(.55+.45*p)) for c in color)
        _car(d,x,y,scale,direction,col,p)
    # Luminous horizon haze and light aerial tracery, painted over the street only faintly.
    for k in range(8):
        y=vp[1]+k*8
        d.line((0,y,W,y),fill=(116,174,211,max(0,16-k*2)),width=1)
    return Image.alpha_composite(im.convert('RGBA'),layer)
