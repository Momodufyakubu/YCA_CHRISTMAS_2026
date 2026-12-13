#!/usr/bin/env python3
"""Render a separated, arranged Scene 01 V6 Christmas score and effects stems."""
import math, random, struct, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'audio/scene_01_v6'
RATE=44100; DUR=9.952653; N=round(RATE*DUR); BPM=120; BEAT=60/BPM
OUT.mkdir(parents=True,exist_ok=True)
M=([0.0]*N,[0.0]*N); FX=([0.0]*N,[0.0]*N)
for q in ('scene_01_music_v6.wav','scene_01_sfx_v6.wav'):
 if (OUT/q).exists():raise SystemExit(f'Refusing to overwrite {OUT/q}')
def midi(n):return 440.0*2**((n-69)/12)

def tone(buf,note,start,dur,amp,kind='piano',pan=0,seed=0):
 l,r=buf;i0=max(0,int(start*RATE));i1=min(N,int((start+dur)*RATE))
 if i1<=i0:return
 pan=max(-.85,min(.85,pan)); gl=math.sqrt((1-pan)*.5);gr=math.sqrt((1+pan)*.5);f=midi(note);ph=seed*.317
 if kind=='piano': partial=((1,.72),(2,.25),(3,.095),(4,.028)); attack=.012;decay=2.6
 elif kind=='strings': partial=((1,.75),(2,.20),(3,.05));attack=.27;decay=.12
 elif kind=='celesta': partial=((1,.82),(2,.25),(3,.07));attack=.005;decay=4.2
 elif kind=='bell': partial=((1,.70),(2.76,.25),(5.4,.12),(8.9,.045));attack=.003;decay=4.6
 for i in range(i0,i1):
  x=(i-i0)/RATE
  if kind=='strings': env=min(1,x/attack)*min(1,max(0,(dur-x)/.24)); vib=1+.0015*math.sin(math.tau*4.3*x+ph)
  else: env=min(1,x/attack)*math.exp(-decay*x)*min(1,max(0,(dur-x)/.045)); vib=1
  val=0.0
  for h,g in partial:val+=g*math.sin(math.tau*f*h*vib*x+ph*h)
  v=amp*env*val;l[i]+=v*gl;r[i]+=v*gr

# Solo piano carries the complete familiar "We Wish You a Merry Christmas" refrain.
# Rhythmic values are quarter-note beats at 120 BPM; only one lead melody is active.
phrase1=[(67,1),(72,1),(72,.5),(74,.5),(72,.5),(71,.5),(69,1),(69,.65)]
phrase2=[(67,1),(72,1),(72,.5),(74,.5),(72,.5),(71,.5),(69,1),(69,.65)]
phrase3=[(67,1),(74,1),(74,.5),(76,.5),(74,.5),(72,.5),(71,1),(67,.65)]
starts=[.24,3.28,6.32]
for pi,(seq,st) in enumerate(zip((phrase1,phrase2,phrase3),starts)):
 cursor=st
 for j,(note,beats) in enumerate(seq):
  tone(M,note,cursor,beats*BEAT,.073,'piano',(-.08 if j%2 else .08),pi*20+j);cursor+=beats*BEAT
# Sparse low-register left-hand piano: two supportive bass notes per measure, away from lead register.
# Two-beat harmony blocks: G, C, D7, G, C, D7, G, D7, G.
chords=[(43,50),(48,55),(50,57),(43,50),(48,55),(50,57),(43,50),(50,57),(43,50)]
for bar,(root,fifth) in enumerate(chords):
 at=.24+bar*BEAT*2
 for j,note in enumerate((root,fifth)):
  tone(M,note,at+j*BEAT,.30,.026,'piano',(-.16 if j==0 else .16),200+bar*2+j)
# Warm sustained strings play low chord pads only; no competing tune or melodic doubling.
progress=[([43,47,50,55],.24,1.0),([48,52,55,60],1.24,1.0),([50,54,57,60],2.24,1.0),
 ([43,47,50,55],3.28,1.0),([48,52,55,60],4.28,1.0),([50,54,57,60],5.28,1.0),
 ([43,47,50,55],6.32,1.0),([50,54,57,60],7.32,1.0),([43,47,50,55],8.32,1.0)]
for ci,(notes,st,dur) in enumerate(progress):
 for k,note in enumerate(notes):tone(M,note,st,dur,.014,'strings',(-.22 if k%2==0 else .22),ci*4+k)
# Celesta answers only in the short spaces after each refrain phrase, never doubles its melody.
for i,(note,at) in enumerate(((79,3.035),(79,6.075),(74,9.115))):tone(M,note,at,.20,.050,'celesta',(-.18 if i%2==0 else .18),i+300)
# A low, smooth orchestral air bed supports the harmonies without a second moving line.
for note in (31,38):tone(M,note,.0,DUR,.008,'strings',-.08 if note==31 else .08,note)
# Smooth score fades; preserve the measured narration duration exactly (no time scaling).
for i in range(N):
 t=i/RATE;fade=min(1,t/.62,max(0,(DUR-t)/.82))
 for ch in M:ch[i]*=fade*2.40

# Effects stem: gentle winter air, restrained chimes, discreet sleigh-bell shimmer, transitions.
rng=random.Random(20261226);state=[0.0,0.0]
for i in range(N):
 t=i/RATE
 for c in (0,1):
  state[c]=.018*rng.uniform(-1,1)+.982*state[c]
  FX[c][i]+=state[c]*.012*(.46+.13*math.sin(math.tau*.10*t))
# Small inharmonic bell chimes at phrase gaps, logo/title and gift reveals.
for note,at,dur,amp,pan in ((84,.86,.62,.012,-.2),(79,3.055,.24,.014,.2),(83,4.32,.58,.011,-.15),(79,6.095,.24,.013,.18),(76,7.15,.55,.012,-.18),(74,9.14,.30,.010,.15)):
 tone(FX,note,at,dur,amp,'bell',pan,int(at*20))
# Warm, soft transition swells use slow harmonic glissandi rather than sharp impacts.
def swell(st,dur,amp):
 i0=int(st*RATE);i1=min(N,int((st+dur)*RATE))
 for i in range(i0,i1):
  x=(i-i0)/max(1,i1-i0);env=math.sin(math.pi*x)**1.8
  v=amp*env*(.65*math.sin(math.tau*(146+72*x)*x)+.35*math.sin(math.tau*(293+120*x)*x+.7))
  FX[0][i]+=v*.7;FX[1][i]+=v*.68
swell(.12,.72,.018);swell(3.12,.55,.012);swell(6.18,.58,.010);swell(8.9,.72,.012)
# Light sleigh-bell shakers follow the slow sky crossing; filtered transient bursts, kept low.
# One brief cluster each second. These are effects, not another pitched tune.
for cluster in range(10):
 base=.38+cluster*.91
 for j in range(3):
  st=base+j*.11;dur=.095;start=max(0,int(st*RATE));end=min(N,int((st+dur)*RATE));pan=(-.3,0,.3)[j]
  gl=math.sqrt((1-pan)*.5);gr=math.sqrt((1+pan)*.5);ph=rng.random()*math.tau
  for i in range(start,end):
   x=(i-start)/RATE;env=math.exp(-31*x)*(1-math.exp(-600*x))
   rattle=(math.sin(math.tau*2630*x+ph)+.68*math.sin(math.tau*4170*x+ph*.7)+.4*math.sin(math.tau*5940*x+ph*1.3))*.0038*env
   FX[0][i]+=rattle*gl;FX[1][i]+=rattle*gr
for i in range(N):
 t=i/RATE;fade=min(1,t/.38,max(0,(DUR-t)/.78))
 FX[0][i]*=fade;FX[1][i]*=fade

def write(path,buf):
 peak=max(max(map(abs,buf[0])),max(map(abs,buf[1])))
 if peak>=.94:raise RuntimeError(f'Stem peak too high: {peak}')
 with wave.open(str(path),'wb') as w:
  w.setnchannels(2);w.setsampwidth(3);w.setframerate(RATE);out=bytearray()
  for x,y in zip(*buf):
   for v in (x,y):
    q=int(max(-1,min(1,v))*8388607);q=q+(1<<24) if q<0 else q
    out.extend((q&255,(q>>8)&255,(q>>16)&255))
  w.writeframes(out)
 print(f'{path.relative_to(ROOT)} samples={N} duration={N/RATE:.9f} peak={peak:.5f}')
write(OUT/'scene_01_music_v6.wav',M);write(OUT/'scene_01_sfx_v6.wav',FX)
