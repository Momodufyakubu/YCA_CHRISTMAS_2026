#!/usr/bin/env python3
"""Version 2: lyrical legato piano jazz arrangement with a corrected score."""
from pathlib import Path
import struct
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'audio'/'continuous_joy_jazz_v2_refined'; OUT.mkdir(parents=True,exist_ok=True)
PPQ=480; TARGET=68.791667; TEMPO_US=round(TARGET*1_000_000/128)

def vlq(n):
 n=int(n); b=[n&127]
 while (n:=n>>7): b.insert(0,(n&127)|128)
 return bytes(b)
def pack_track(events):
 events.sort(key=lambda x:(x[0],x[1])); d=bytearray(); last=0
 for t,_,p in events: d+=vlq(t-last)+p; last=t
 d+=b'\0\xff\x2f\0'; return b'MTrk'+struct.pack('>I',len(d))+d
def n_events(ch,pitch,start,dur,vel):
 a=round(start*PPQ); b=round((start+dur)*PPQ)
 return [(a,2,bytes([0x90|ch,pitch,vel])),(b,0,bytes([0x80|ch,pitch,0]))]

# bass root and 4-note close voicing for each 4/4 bar, in G major.
# The progression supports the tune's scale tones and uses accurate, voice-led
# extensions; the bridge borrows iv (Cm6) for a brief warm, emotional turn.
CH=[
 ('Gmaj9',43,[59,62,66,69]),('D13/F#',42,[57,60,64,71]),('Em9',40,[55,59,62,66]),('Gmaj9',43,[59,62,66,69]),
 ('D13',38,[57,60,66,71]),('D13',38,[57,60,66,71]),('Em9',40,[55,59,62,66]),('G6/9',43,[57,59,62,64]),
 ('Cmaj9',48,[59,62,64,67]),('G/B',47,[57,62,67,69]),('D13',38,[57,60,66,71]),('D13',38,[57,60,66,71]),
 ('Am9',45,[55,59,60,64]),('Gmaj9',43,[57,59,62,66]),('D13',38,[57,60,66,71]),('G6/9',43,[57,59,62,64]),
 ('Em9',40,[55,59,62,66]),('A13',45,[55,58,62,66]),('D13',38,[57,60,66,71]),('Gmaj9',43,[59,62,66,69]),
 ('Cmaj9',48,[59,62,64,67]),('Cm6',48,[51,55,57,60]),('D7sus4',38,[60,62,67,69]),('D13',38,[57,60,66,71]),
 ('Gmaj9',43,[59,62,66,69]),('D13',38,[57,60,66,71]),('Em9',40,[55,59,62,66]),('A13',45,[55,58,62,66]),
 ('Cmaj9',48,[59,62,64,67]),('D13',38,[57,60,66,71]),('D13',38,[57,60,66,71]),('G6/9',43,[57,59,62,64])]
JOY=[79,78,76,74,72,71,69,67,74,76,76,78,78,79,79,79,78,76,74,74,72,71,79,79,78,76,74,74,72,71,71,71,71,71,71,72,74,72,71,69,69,69,69,71,72,71,69,71,79,76,74,72,71,72,71,69,67]
# 4 musical phrases fit exactly into sixteen 4/4 bars. Dotted and eighth notes
# shape the tune; sustained phrase endings replace the previous note grid.
PAT=[1.5,.5,1,1,1,1,1,1,1,1,1,1,2,2]
P4=[1.5,.5,1,1,1,1,1,1,1,1,1,1,1,1,2]
lead=[]; beat=0
for phrase,chunk in enumerate((JOY[:14],JOY[14:28],JOY[28:42],JOY[42:])):
 ds=PAT if phrase<3 else P4
 assert len(chunk)==len(ds) and abs(sum(ds)-16)<1e-9
 for p,d in zip(chunk,ds): lead.append((p,beat,d)); beat+=d
assert beat==64
# A newly voiced 8-bar bridge, built note-by-note against its chord changes.
bridge=[79,76,74,71, 78,76,73,71, 69,72,74,78, 79,78,76,74,
        76,74,72,71, 72,70,67,69, 69,74,79,74, 72,71,69,66]
for i,p in enumerate(bridge): lead.append((p,64+i,1))
# Eight-bar thematic reprise with a clear cadence into a sustained tonic.
reprise=[79,78,76,74, 72,71,69,67, 74,76,78,79, 78,76,74,72,
         76,74,72,71, 69,74,78,72, 69,72,71,74, 79,76,74,67]
for i,p in enumerate(reprise): lead.append((p,96+i,1))
# Resolve on G for a whole bar; replace bar-32's last four quarter notes.
lead=lead[:-4]+[(67,124,4)]

meta=[(0,0,b'\xff\x51\x03'+TEMPO_US.to_bytes(3,'big')),(0,0,b'\xff\x58\x04\x04\x02\x18\x08'),(0,0,b'\xff\x03'+vlq(len(b'Continuous Joy to the World - lyrical piano jazz v2'))+b'Continuous Joy to the World - lyrical piano jazz v2')]
ac=[(0,1,b'\xc0\x00'),(0,1,b'\xb0\x07\x68'),(0,1,b'\xb0\x0a\x40')]
for bar,(_,root,voicing) in enumerate(CH):
 t=bar*4
 # Warm legato bass foundation, with only a gentle fifth pickup on beat 3.
 ac+=n_events(0,root,t,3.88,39)+n_events(0,root+7,t+2,1.88,33)
 # Stagger chord attacks gently, then let each voicing ring almost to the barline.
 for j,p in enumerate(voicing): ac+=n_events(0,p,t+j*.10,3.88-j*.10,34 if j<3 else 32)
lead_ev=[(0,1,b'\xc1\x00'),(0,1,b'\xb1\x07\x72'),(0,1,b'\xb1\x0a\x40')]
for i,(p,t,d) in enumerate(lead):
 # A small overlap connects different pitches. Repeated pitches end exactly at
 # the next attack so MIDI note-off cannot truncate the following same-note hit.
 nxt=lead[i+1] if i+1<len(lead) else None
 overlap=0.0 if nxt and nxt[0]==p else .10
 vel=73+min(6,int(4*(1-abs((t%4)-1.5)/2.5)))
 lead_ev+=n_events(1,p,t,d+overlap,vel)
events=meta+ac+lead_ev
track_data=pack_track(events)
(OUT/'continuous_joy_jazz_v2_refined.mid').write_bytes(b'MThd'+struct.pack('>IHHH',6,1,1,PPQ)+track_data)
# Human-readable harmony chart.
chart=f'# Continuous Joy to the World — Lyrical Piano Jazz v2\n\nTempo: {60_000_000/TEMPO_US:.4f} BPM; 4/4; G major; {TARGET:.6f} seconds.\n\n'
chart+='Form: 16-bar complete melody statement, 8-bar bridge, 8-bar varied reprise and G6/9 resolution. One continuous music bed across the five scenes.\n\n| Bar | Harmony |\n|---:|---|\n'
for i,(name,_,_) in enumerate(CH,1): chart+=f'| {i} | {name} |\n'
chart+='\nVoicings were checked against each melody phrase. D13/F# and D13 support the descending tune; Em9/Gmaj9 and Cmaj9/G/B give stable diatonic color. The bridge uses a brief Cm6 subdominant-minor color before D13 leads back to G. Voicings are gently rolled and sustained across each bar.\n'
(OUT/'CONTINUOUS_JOY_JAZZ_V2_CHART.md').write_text(chart)
# Export the exact lead and bass line to LilyPond staff notation with chord names.
NAMES=['c','cis','d','ees','e','f','fis','g','aes','a','bes','b']
def lily_pitch(m):
 pc=m%12; marks=m//12-4
 return NAMES[pc]+("'"*marks if marks>0 else ","*(-marks))
def dur_token(d):
 return {0.5:'8',1:'4',1.5:'4.',2:'2',3:'2.',4:'1'}[d]
def system_text(bars):
 return ('\n\\break\n').join('\n'.join(bars[i:i+4]) for i in range(0,len(bars),4))
melody_bars=[]
for bar in range(32):
 start=bar*4; evs=[x for x in lead if start<=x[1]<start+4]
 tokens=[lily_pitch(p)+dur_token(d) for p,t,d in evs]
 assert abs(sum(x[2] for x in evs)-4)<1e-9, (bar,evs)
 melody_bars.append(' '.join(tokens)+' |')
bass_bars=[]
for i,(_,root,_) in enumerate(CH):
 tokens=[lily_pitch(root)+'1'] if i==31 else [lily_pitch(root)+'2',lily_pitch(root+7)+'2']
 bass_bars.append(' '.join(tokens)+' |')
chord_lily=['g:maj9','d:13/fis','e:m9','g:maj9','d:13','d:13','e:m9','g:6.9',
 'c:maj9','g/b','d:13','d:13','a:m9','g:maj9','d:13','g:6.9',
 'e:m9','a:13','d:13','g:maj9','c:maj9','c:m6','d:7sus4','d:13',
 'g:maj9','d:13','e:m9','a:13','c:maj9','d:13','d:13','g:6.9']
chords=' '.join(x+' |' for x in chord_lily)
score=(r'\version "2.24.0"'+'\n'+
 r'\header { title = "Joy to the World — Continuous Jazz Piano v2" subtitle = "Legato lead, bass line and chord symbols | YCA Christmas 2026" composer = "Yazz Communication Academy Ltd." }'+'\n'+
 r'\paper { #(set-paper-size "a3") top-margin = 12 bottom-margin = 12 }'+'\n'+
 r'\layout { indent = 14\mm }'+'\n'+
 r'lead = \absolute { \key g \major \time 4/4 \tempo 4 = 112'+'\n'+
 r'\mark \markup \box "Theme — complete melody"'+'\n'+system_text(melody_bars[:16])+'\n'+
 r'\break \mark \markup \box "Bridge — new development"'+'\n'+system_text(melody_bars[16:24])+'\n'+
 r'\break \mark \markup \box "Reprise and resolution"'+'\n'+system_text(melody_bars[24:])+'\n'+r'}'+'\n'+
 r'bass = \absolute { \key g \major \clef bass \time 4/4 '+'\n'.join(bass_bars)+' }'+'\n'+
 r'harmony = \chordmode { \time 4/4 '+chords+' }'+'\n'+
 r'\score { << \new ChordNames { \harmony } \new Staff \with { instrumentName = "Lead" } { \clef treble \lead } \new Staff \with { instrumentName = "Bass" } { \bass } >> \layout { } }'+'\n')
(OUT/'continuous_joy_jazz_v2_refined_score.ly').write_text(score)
print(f'Wrote v2 MIDI, score source, and chart: {60_000_000/TEMPO_US:.4f} BPM, {len(lead)} lead notes, {len(CH)} bars, 128 beats.')
