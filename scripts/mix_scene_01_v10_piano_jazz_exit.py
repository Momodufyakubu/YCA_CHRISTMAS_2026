#!/usr/bin/env python3
"""Build an isolated Scene 1 candidate with a quieter, score-based solo piano bed."""
from __future__ import annotations
import hashlib,json,re,subprocess
from pathlib import Path
U=Path('/mnt/sdcard/YCA_CHRISTMAS_2026'); A=U/'audio/scene_01_v10'; FR=U/'scenes/scene_01_intro/frames_v10'
SRC=U/'audio/narration/sc_01.mp3'; N=U/'audio/scene_01_v8/scene_01_narration_v8.wav'
MIDI=U/'audio/scene_01_v9/scene_01_v9_piano_jazz.midi'; RAW=A/'scene_01_v10_piano_jazz_raw.wav'
M=A/'scene_01_v10_music_piano_jazz.wav'; X=A/'scene_01_v10_effects_silence.wav'
OUT=U/'exports/mp4/scene_01_intro_v10_piano_jazz_exit_candidate.mp4'; LOG=U/'logs/scene_01_v10_piano_jazz_render.json'
DUR=9.952653; FRAMES=239; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
if OUT.exists() or LOG.exists(): raise SystemExit('Refusing to overwrite V10 output or report.')
def ub(*args,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if check and p.returncode: raise RuntimeError('Command failed: '+' '.join(map(str,args))+'\n'+p.stderr[-2500:])
 return p
def loud(path):
 q=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',path,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 if q.returncode: raise RuntimeError(q.stderr[-1500:])
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',q.stderr);t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',q.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(t.group(1)) if t else None}
for p in (SRC,N,MIDI,FR/'frame_0000.jpg',FR/'frame_0238.jpg'):
 if not p.exists(): raise SystemExit('Missing required input: '+str(p))
# Render the one piano score; there are no bells, strings, drums, or secondary effects.
ub('fluidsynth','-ni','-q','-r','44100','-g','0.55','-O','s24','-T','wav','-F',RAW,SF,MIDI)
# Keep the separate piano stem intentionally low; fades cover the full narration window.
fadeout=DUR-0.70
ub('ffmpeg','-hide_banner','-nostdin','-y','-i',RAW,'-af',f'atrim=duration={DUR},afade=t=in:st=0:d=0.45,afade=t=out:st={fadeout:.6f}:d=0.70,loudnorm=I=-30:TP=-9:LRA=10','-ar','44100','-ac','2','-c:a','pcm_s24le',M)
# Explicit silent effects stem keeps the stems package complete without introducing effects.
ub('ffmpeg','-hide_banner','-nostdin','-y','-f','lavfi','-i',f'anullsrc=r=44100:cl=stereo','-t',str(DUR),'-c:a','pcm_s24le',X)
def graph(n,m,x):
 return (f'[{n}:a]apad=whole_dur={DUR},atrim=duration={DUR},asplit=2[narr][key];'
         f'[{m}:a][key]sidechaincompress=threshold=0.12:ratio=2.0:attack=30:release=750:knee=8:makeup=1:link=0:detection=1[duck];'
         f'[{x}:a]anull[fx];[narr][duck][fx]amix=inputs=3:duration=shortest:dropout_transition=0:weights=1 1 1:normalize=0,alimiter=limit=0.88:attack=5:release=100:latency=1[mix]')
# Analyze and then apply measured two-pass loudness at a quieter -20 LUFS target.
first=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',N,'-i',M,'-i',X,'-filter_complex',graph(0,1,2)+';[mix]loudnorm=I=-20:TP=-1.5:LRA=11:print_format=json[final]','-map','[final]','-f','null','-')
blocks=re.findall(r'\{[^{}]*"input_i"[^{}]*\}',first.stderr,re.S)
if not blocks: raise RuntimeError('Could not parse measured mix loudness.')
st=json.loads(blocks[-1]); ln=('loudnorm=I=-20:TP=-1.5:LRA=11:'+f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true:print_format=json")
frames=FR/'frame_%04d.jpg'
cmd=['ffmpeg','-hide_banner','-nostdin','-y','-framerate','24','-i',frames,'-i',N,'-i',M,'-i',X,'-filter_complex',graph(1,2,3)+f';[mix]{ln}[final]','-map','0:v:0','-map','[final]','-frames:v',str(FRAMES),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-metadata','title=YCA Christmas 2026 - Scene 01 V10 Piano Jazz and Sleigh Exit Review Candidate','-metadata','artist=Yazz Communication Academy Ltd.',OUT]
enc=ub(*cmd,check=False)
if enc.returncode: raise RuntimeError('Encoding failed: '+enc.stderr[-2500:])
(U/'logs/scene_01_v10_piano_jazz_encode.log').write_text(enc.stderr,encoding='utf-8')
report={'candidate':str(OUT.relative_to(U)),'specifications':{'resolution':'1920x1080','fps':'24','video':'H.264','audio':'AAC','narration_duration_seconds':DUR},'creative_audio':'Single soft acoustic-piano timbre; familiar Joy to the World descending melody; Gmaj9, D13, Cmaj9, G6/9; no other musical instruments or effects.','mix_target_lufs':-20,'first_pass_measurement':st,'stems':{str(p.relative_to(U)):loud(p) for p in (N,M,X)},'final_mix':loud(OUT),'source_narration_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'narration_stem_sha256':hashlib.sha256(N.read_bytes()).hexdigest(),'encode_command':' '.join(map(str,cmd))}
LOG.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
