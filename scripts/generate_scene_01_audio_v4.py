#!/usr/bin/env python3
"""Synthesize isolated Scene 01 v4 music/effects stems (44.1 kHz stereo PCM)."""
from __future__ import annotations
import math, random, struct, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"audio/scene_01_v4"
DUR=9.952653
RATE=44100
N=round(DUR*RATE)
for p in (OUT/"scene_01_music_v4.wav",OUT/"scene_01_sfx_v4.wav"):
    if p.exists(): raise SystemExit(f"Refusing to overwrite {p}")
OUT.mkdir(parents=True,exist_ok=True)
def blank(): return [0.0]*N,[0.0]*N
music=blank(); fx=blank()
def add(buf,freq,start,dur,amp,voice="string",pan=0.0,seed=0):
    left,right=buf
    i0=max(0,int(start*RATE));i1=min(N,int((start+dur)*RATE))
    if i1<=i0:return
    lp=math.sqrt((1-pan)*.5);rp=math.sqrt((1+pan)*.5)
    modes={
      "string":((1,.58),(2,.22),(3,.10),(4,.045)),
      "piano":((1,.68),(2,.24),(3,.10),(4,.035)),
      "celesta":((1,.70),(2,.38),(3,.17),(4,.08),(5,.035)),
      "bell":((1,.72),(2.756,.30),(5.404,.15),(8.93,.065)),
      "bellsoft":((1,.74),(2.01,.22),(3.98,.08)),
    }[voice]
    phase0=seed*.731
    for i in range(i0,i1):
        x=(i-i0)/RATE
        if voice=="string":
            env=min(1,x/.42)*min(1,max(0,(dur-x)/.48))
            vib=1.0+.0025*math.sin(math.tau*4.8*x+phase0)
        elif voice in ("piano","bellsoft"):
            env=min(1,x/.010)*min(1,max(0,(dur-x)/.075))*math.exp(-2.0*x)
            vib=1.0
        else:
            env=min(1,x/.006)*math.exp(-2.7*x)*min(1,max(0,(dur-x)/.08))
            vib=1.0
        value=0.0
        for h,g in modes:
            value+=g*math.sin(math.tau*freq*h*vib*x+phase0*(h*.13))
        v=amp*env*value
        left[i]+=v*lp;right[i]+=v*rp
def midi(n):return 440*2**((n-69)/12)
# Smooth orchestral strings: C, F, G, C with lightly voiced inner thirds/fifths.
chords=[([48,55,60,64,67],0,2.55),([53,57,60,65,69],2.35,2.55),
        ([55,59,62,67,71],4.75,2.55),([48,55,60,64,67],7.12,2.80)]
for ci,(ns,st,dur) in enumerate(chords):
    for k,note in enumerate(ns):
        add(music,midi(note),st,dur,.033 if k<3 else .023,"string",(-.28 if k%2==0 else .28),ci*7+k)
# Warm piano broken chords, spacious 3/4 lilt at a soft 84 BPM.
beat=60/84
for bar,(ns,st,dur) in enumerate(chords):
    seq=[ns[0]+12,ns[2]+12,ns[1]+12,ns[3]+12,ns[2]+12,ns[4]+12]
    for j,note in enumerate(seq):
        at=st+j*beat/2
        if at<DUR:
            add(music,midi(note),at,.43,.035,"piano",(-.16 if j%2==0 else .16),bar*11+j)
# A gentle Silent Night-inspired upper phrase; celesta doubles only selected cadences.
phrase=[(67,0.57),(69,0.57),(67,1.14),(64,1.14),(67,.57),(69,.57),
        (67,1.14),(64,1.14),(74,1.14),(74,.57),(71,.57),(72,1.14),
        (72,.57),(67,.57),(69,.57),(69,.57),(72,.57),(71,.57),(69,.57)]
now=.20
for k,(note,beats) in enumerate(phrase):
    length=beats*beat
    add(music,midi(note),now,min(length*.93,DUR-now),.055,"piano",(-.12 if k%2 else .12),k+33)
    if k in (0,4,8,11,14,18):
        add(music,midi(note+12),now,min(1.15,DUR-now),.023,"celesta",(.17 if k%2 else -.17),k+50)
    now+=length
# A breath of air-like string harmonic under the phrases, gently faded both ends.
for note in (36,43):
    add(music,midi(note),0.0,DUR,.009,"string",-.10 if note==36 else .10,note)
# Bring the melodic bed forward enough to register while sidechain ducking keeps speech dominant.
for channel in music:
    for i in range(N):
        channel[i]*=1.72
# Effects are mixed at deliberately restrained per-event levels below.
# Smooth 0.70s opening and 1.05s closing; apply coherently to music.
for i in range(N):
    t=i/RATE
    fade=min(1.0,t/.70,max(0.0,(DUR-t)/1.05))
    for channel in music:channel[i]*=fade
# Effects: quiet winter-air bed plus shaped logo/title chimes and two soft transition swells.
rng=random.Random(20261224);state=[0.0,0.0]
for i in range(N):
    t=i/RATE
    noise=rng.uniform(-1,1)
    state[0]=.018*noise+.982*state[0]
    state[1]=.018*rng.uniform(-1,1)+.982*state[1]
    breath=.45+.20*math.sin(math.tau*.11*t)
    fx[0][i]+=state[0]*.022*breath
    fx[1][i]+=state[1]*.022*breath
# Doorway-like warm transition swells; no sharp transients.
def swell(start,dur,amp):
    i0=int(start*RATE);i1=min(N,int((start+dur)*RATE))
    for i in range(i0,i1):
        x=(i-i0)/(i1-i0)
        env=math.sin(math.pi*x)**1.7
        n=.72*math.sin(math.tau*(145+80*x)*x)+.28*math.sin(math.tau*(290+130*x)*x+.7)
        fx[0][i]+=amp*env*n*.72;fx[1][i]+=amp*env*n*.68
swell(3.05,1.25,.026);swell(6.15,1.00,.018)
# Restrained chimes around logo, title reveal and resolution; sleigh accents are sparse.
for note,at,dur,amp,pan,voice in [
 (79,.92,1.35,.030,-.18,"bell"),(84,1.20,1.30,.020,.16,"bell"),
 (76,3.62,1.15,.026,.12,"bell"),(83,4.92,1.20,.020,-.14,"bell"),
 (79,6.74,1.10,.018,.18,"bell"),(72,8.62,1.05,.019,0,"bell"),
 (91,2.02,.72,.009,-.24,"bellsoft"),(88,5.70,.70,.008,.24,"bellsoft")]:
    add(fx,midi(note),at,dur,amp,voice,pan,note)
# A tiny brushed jingle texture accent; deterministic and very sparse.
for at in (.82,2.25,4.45,6.55,8.55):
    for j in range(3):
        start=at+j*.075
        f=3100+110*j
        add(fx,f,start,.18,.0045,"bellsoft",(-.2 if j%2 else .2),j+int(at*10))
# Gentle common fades for a seamless soundbed.
for i in range(N):
    t=i/RATE;fade=min(1.0,t/.45,max(0.0,(DUR-t)/.85))
    fx[0][i]*=fade;fx[1][i]*=fade
def write(path,buf):
    peak=max(max(map(abs,buf[0])),max(map(abs,buf[1])),1e-9)
    if peak>=.94:raise RuntimeError(f"Unexpected stem peak {peak:.4f}")
    with wave.open(str(path),"wb") as w:
        w.setnchannels(2);w.setsampwidth(3);w.setframerate(RATE)
        out=bytearray()
        for a,b in zip(*buf):
            for v in (a,b):
                q=int(max(-1,min(1,v))*8388607)
                if q<0:q+=1<<24
                out.extend((q&255,(q>>8)&255,(q>>16)&255))
        w.writeframes(out)
    print(f"{path.relative_to(ROOT)} samples={N} seconds={N/RATE:.9f}s peak={peak:.6f}")
write(OUT/"scene_01_music_v4.wav",music)
write(OUT/"scene_01_sfx_v4.wav",fx)
