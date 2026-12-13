#!/usr/bin/env python3
"""Create original, restrained Scene 01 v3 music and SFX stems using stdlib only."""
from __future__ import annotations
import math, random, struct, wave
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'audio/scene_01_v3'
DURATION=9.952653
SR=44100
N=round(DURATION*SR)
for path in (OUT, OUT/'scene_01_music_v3.wav', OUT/'scene_01_sfx_v3.wav'):
    if path.exists(): raise SystemExit(f'Refusing to overwrite existing v3 audio output: {path}')
OUT.mkdir(parents=True)
L=[0.0]*N; R=[0.0]*N
SL=[0.0]*N; SRR=[0.0]*N

def add_tone(left,right,freq,start,dur,amp,kind='piano',pan=0.0):
    i0=max(0,int(start*SR)); i1=min(N,int((start+dur)*SR))
    if i1<=i0: return
    norm=max(1,int(dur*SR)); lp=math.sqrt((1-pan)*0.5); rp=math.sqrt((1+pan)*0.5)
    for i in range(i0,i1):
        x=(i-i0)/SR
        if kind=='pad':
            attack=min(1.0,x/0.34)
            rel=min(1.0,max(0.0,(dur-x)/0.52))
            env=attack*rel
            phase=math.tau*freq*x
            val=(math.sin(phase)+0.20*math.sin(phase*2.003+0.2)+0.08*math.sin(phase*3.01+0.5))*env
            val*=1.0+0.006*math.sin(math.tau*0.32*x)
        elif kind=='bell':
            env=math.exp(-3.4*x)*min(1.0,x/0.004)
            phase=math.tau*freq*x
            val=(math.sin(phase)+0.42*math.sin(phase*2.756+0.3)+0.19*math.sin(phase*5.404+0.7)+0.08*math.sin(phase*8.93))*env
        else:
            attack=min(1.0,x/0.009)
            rel=min(1.0,max(0.0,(dur-x)/0.055))
            env=attack*rel*math.exp(-2.8*x)
            phase=math.tau*freq*x
            val=(math.sin(phase)+0.31*math.sin(phase*2.01+0.4)+0.12*math.sin(phase*3.98+0.8)+0.035*math.sin(phase*6.7))*env
        v=val*amp
        left[i]+=v*lp; right[i]+=v*rp

def midi(n): return 440.0*2.0**((n-69)/12.0)

# Warm sustained chord bed: G, D, C, G. Low gain leaves the narration forward.
chords=[([55,59,62,67],0.0,2.55),([50,54,57,62],2.40,2.55),([48,52,55,60],4.80,2.55),([55,59,62,67],7.20,2.70)]
for ci,(notes,start,dur) in enumerate(chords):
    for k,note in enumerate(notes):
        add_tone(L,R,midi(note),start,dur,0.030 if k<3 else 0.018,'pad',pan=(-0.18 if k%2==0 else 0.18))

# Soft arpeggiated felt-piano pulse, 100 BPM, following the same harmony.
arp=[(55,59,62,67),(50,54,57,62),(48,52,55,60),(55,59,62,67)]
beat=0.60
for step in range(32):
    chord=min(3,int((step*beat)/2.4))
    note=arp[chord][[0,2,1,2][step%4]]
    start=0.12+step*beat/2
    if start>=DURATION: break
    add_tone(L,R,midi(note),start,0.34,0.038,'piano',pan=(-0.12 if step%2==0 else 0.12))

# Public-domain "We Wish You a Merry Christmas" melodic phrase, gently voiced in G.
# Durations are beats; notes are an eighth/quarter-note feel at 100 BPM.
melody=[(67,0.5),(72,0.5),(72,1),(74,1),(72,1),(71,1),(69,1.5),
        (69,0.5),(69,0.5),(74,1),(74,0.5),(76,0.5),(74,1),(72,1),(71,1),(67,1.5),
        (67,0.5),(76,0.5),(76,1),(77,1),(76,1),(74,1),(72,1),(69,1),(67,1.5)]
now=0.20
for idx,(note,beats) in enumerate(melody):
    dur=beats*beat
    if now>=DURATION: break
    held=min(dur*0.92,DURATION-now)
    add_tone(L,R,midi(note),now,held,0.115,'piano',pan=(-0.08 if idx%2==0 else 0.08))
    add_tone(L,R,midi(note),now,min(1.35,DURATION-now),0.021,'bell',pan=(0.10 if idx%2==0 else -0.10))
    now+=dur

# Normalize the music stem conservatively, retaining headroom for narration and FX.

def write_wav(path,left,right):
    peak=max(max(map(abs,left)),max(map(abs,right)),1e-9)
    gain=min(1.0,0.43/peak)
    with wave.open(str(path),'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        frames=bytearray()
        for a,b in zip(left,right):
            frames.extend(struct.pack('<hh',int(max(-1,min(1,a*gain))*32767),int(max(-1,min(1,b*gain))*32767)))
        w.writeframes(frames)

write_wav(OUT/'scene_01_music_v3.wav',L,R)

# FX bed: restrained filtered whoosh for logo arrival and three soft bell/chime accents.
add_tone(SL,SRR,392,0.62,0.85,0.035,'piano',pan=-0.25)
add_tone(SL,SRR,784,0.70,0.95,0.030,'bell',pan=0.15)
add_tone(SL,SRR,1175,3.55,1.0,0.028,'bell',pan=-0.12)
add_tone(SL,SRR,1568,6.90,0.85,0.022,'bell',pan=0.18)
add_tone(SL,SRR,1175,8.60,1.15,0.026,'bell',pan=0.0)
# Quiet filtered-noise swell, shaped to the central logo-to-title handoff.
rng=random.Random(202612)
state=0.0
for i in range(N):
    t=i/SR
    noise=rng.uniform(-1.0,1.0)
    state=0.025*noise+0.975*state
    env=max(0.0,min(1.0,(t-2.55)/0.28))*max(0.0,min(1.0,(4.05-t)/0.52))
    v=state*env*0.13
    SL[i]+=v*0.72; SRR[i]+=v*0.72
write_wav(OUT/'scene_01_sfx_v3.wav',SL,SRR)
print(f'generated samples={N} rate={SR} duration={N/SR:.9f}s')
print(OUT/'scene_01_music_v3.wav')
print(OUT/'scene_01_sfx_v3.wav')
