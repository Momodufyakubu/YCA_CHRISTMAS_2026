#!/usr/bin/env python3
"""Generate one continuous 32-bar jazz piano arrangement for the five-scene film."""
from pathlib import Path
import struct
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'audio'/'continuous_joy_jazz_v1'; OUT.mkdir(parents=True,exist_ok=True)
PPQ=480; TARGET=68.791667; TEMPO_US=round(TARGET*1_000_000/128)
def vlq(n):
 n=int(n); b=[n&127]
 while (n:=n>>7): b.insert(0,(n&127)|128)
 return bytes(b)
def track(events):
 events.sort(key=lambda x:(x[0],x[1])); d=bytearray(); last=0
 for t,_,p in events: d+=vlq(t-last)+p; last=t
 d+=b'\0\xff\x2f\0'; return b'MTrk'+struct.pack('>I',len(d))+d
def note(p,start,dur,vel):
 on=round(start*PPQ); off=round((start+dur)*PPQ)
 return [(on,2,bytes([0x90,p,vel])),(off,0,bytes([0x80,p,0]))]
chords=[(43,[59,62,66,69]),(42,[57,62,64,69]),(40,[55,59,62,67]),(45,[57,61,64,67]),(45,[57,60,64,67]),(38,[57,60,64,67]),(47,[59,62,67,71]),(48,[60,64,67,71]),(43,[59,62,66,69]),(47,[59,62,66,69]),(40,[55,59,62,67]),(45,[57,61,64,67]),(45,[57,60,64,67]),(38,[57,60,64,67]),(43,[59,62,66,69]),(38,[57,60,64,67]),(43,[59,62,66,69]),(48,[60,64,67,71]),(42,[57,61,64,67]),(47,[59,62,65,69]),(40,[55,59,62,67]),(45,[57,61,64,67]),(45,[57,60,64,67]),(38,[57,60,64,67]),(48,[60,64,67,71]),(44,[56,60,63,67]),(47,[59,62,67,71]),(40,[56,59,62,66]),(45,[57,60,64,67]),(38,[57,60,64,67]),(43,[59,62,66,69]),(43,[59,62,66,69])]
joy=[79,78,76,74,72,71,69,67,74,76,76,78,78,79,79,79,78,76,74,74,72,71,79,79,78,76,74,74,72,71,71,71,71,71,71,72,74,72,71,69,69,69,69,71,72,71,69,71,79,76,74,72,71,72,71,69,67]
ev=[(0,0,b'\xff\x51\x03'+TEMPO_US.to_bytes(3,'big')),(0,0,b'\xff\x58\x04\x04\x02\x18\x08'),(0,0,b'\xff\x03'+ 'Continuous Joy to the World - jazz piano lead'.encode()),(0,1,b'\xc0\x00'),(0,1,b'\xb0\x07\x70'),(0,1,b'\xb0\x0a\x40')]
# Soft held chord voicings and a restrained low root/fifth pulse.
for i,(root,voicing) in enumerate(chords):
 t=i*4; ev+=note(root,t,1.72,46)+note(root+7,t+2,1.65,41)
 for p in voicing: ev+=note(p,t,1.84,40)+note(p,t+2,1.82,36)
# Full familiar tune, four 4-bar phrases with a held cadence in each.
cursor=0
for phrase,chunk in enumerate((joy[:14],joy[14:28],joy[28:42],joy[42:])):
 for i,p in enumerate(chunk):
  d=(2.0 if phrase==3 else 3.0) if i==len(chunk)-1 else 1.0; ev+=note(p,cursor,d+0.035,int(68+((i*7+cursor)%9))); cursor+=d
# New 8-bar bridge with upward answer and descending return.
bridge=[(76,1),(74,1),(72,1),(71,1),(69,1),(72,1),(74,2),(76,1),(78,1),(79,2),(78,1),(76,1),(74,2),(72,1),(74,1),(76,1),(74,1),(72,1),(71,1),(69,2),(71,1),(72,1),(74,2),(72,1),(71,1),(69,1),(67,1)]
cursor=64
for p,d in bridge: ev+=note(p,cursor,d+0.04,67 if d<2 else 70); cursor+=d
# Varied 8-bar reprise and full tonic resolution.
reprise=[(79,1),(78,1),(76,1),(74,1),(72,1),(71,1),(69,2), (74,1),(76,1),(78,1),(79,2),(78,1),(76,2), (74,1),(72,1),(71,1),(69,1),(72,1),(74,1),(76,2), (79,1),(78,1),(76,1),(74,1),(71,1),(69,1),(67,2)]
cursor=96
for p,d in reprise: ev+=note(p,cursor,d+0.05,70 if d<2 else 74); cursor+=d
(OUT/'continuous_joy_jazz_v1.mid').write_bytes(b'MThd'+struct.pack('>IHHH',6,1,1,PPQ)+track(ev))
symbols=['Gmaj9','D/F#','Em7','A7','Am7','D7','G/B','Cmaj9','Gmaj9','B7','Em7','A7','Am7','D7','Gmaj9','D7sus4','Gmaj9','Cmaj9','F#m7b5','B7','Em7','A7','Am7','D7','Cmaj9','Cm6','G/B','E7b9','Am7','D7','Gmaj9','G6/9']
s='# Continuous Joy to the World — Jazz Piano Lead (v1)\n\n'+f'Tempo: {60_000_000/TEMPO_US:.4f} quarter notes/minute; 4/4; G major.\nLength: 32 bars = {TARGET:.6f} seconds, continuous across all five scene cuts.\n\nForm: bars 1–16 complete tune statement; 17–24 new bridge; 25–32 thematic reprise and resolved G6/9 ending.\n\n| Bar | Chord |\n|---:|---|\n'
for i,c in enumerate(symbols,1): s+=f'| {i} | {c} |\n'
s+='\nA legato upper piano voice states the full familiar descending melody, develops it in a new bridge, then returns with a varied reprise. Sustained chord voicings and a restrained root/fifth pulse provide motion. The music does not restart at scene boundaries.\n'
(OUT/'CONTINUOUS_JOY_JAZZ_V1_CHART.md').write_text(s)
print(f'MIDI generated: {60_000_000/TEMPO_US:.6f} bpm, {TARGET:.6f}s target, {cursor} musical beats')
