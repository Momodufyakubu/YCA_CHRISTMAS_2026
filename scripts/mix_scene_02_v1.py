#!/usr/bin/env python3
"""Mux Scene 2 narration and the approved low-level piano bed to an isolated candidate."""
import hashlib,json,re,subprocess
from pathlib import Path
U=Path(__file__).resolve().parents[1];UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026');A=U/'audio/scene_02_v1';FR=U/'scenes/scene_02_connection/frames_v1';SRC=U/'audio/narration/sc_02.mp3';BED=U/'audio/scene_01_v10/scene_01_v10_music_piano_jazz.wav';FX=A/'scene_02_v1_effects_silence.wav';N=A/'scene_02_v1_narration.wav';M=A/'scene_02_v1_music_piano_jazz.wav';OUT=U/'exports/mp4/scene_02_connection_v1_candidate.mp4';LOG=U/'logs/scene_02_v1_render.json';DUR=13.557551;NF=326
# Rebuild this unapproved V1 candidate after QC identified MP3 decoder padding; earlier approved assets are untouched.
A.mkdir(parents=True,exist_ok=True)
def ub(*args,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if check and p.returncode:raise RuntimeError(' '.join(map(str,args))+'\n'+p.stderr[-2200:])
 return p
def loud(path):
 p=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',path,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',p.stderr);t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',p.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(t.group(1)) if t else None}
for p in (SRC,BED,FR/'frame_0000.jpg',FR/'frame_0325.jpg'):
 if not p.exists():raise SystemExit('Missing input: '+str(p))
# Decode, never alter, the original MP3; make the approved soft piano phrase loop via a short crossfade.
ub('ffmpeg','-y','-v','error','-nostdin','-i',SRC,'-map','0:a:0','-af',f'apad=whole_dur={DUR}','-ar','44100','-ac','2','-c:a','pcm_s24le',N)
ub('ffmpeg','-y','-v','error','-nostdin','-i',BED,'-i',BED,'-filter_complex',f'[0:a][1:a]acrossfade=d=0.8:c1=tri:c2=tri,atrim=duration={DUR},afade=t=out:st=12.9:d=0.65[m]','-map','[m]','-ar','44100','-ac','2','-c:a','pcm_s24le',M)
ub('ffmpeg','-y','-v','error','-nostdin','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t',str(DUR),'-c:a','pcm_s24le',FX)
NQ=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',N,'-i',M,'-i',FX,'-filter_complex',f'[0:a]asplit=2[n][k];[1:a][k]sidechaincompress=threshold=0.12:ratio=2:attack=30:release=750:knee=8:makeup=1[duck];[2:a]anull[fx];[n][duck][fx]amix=inputs=3:duration=shortest:weights=1 1 1:normalize=0,alimiter=limit=0.88:attack=5:release=100:latency=1[mix];[mix]loudnorm=I=-20:TP=-1.5:LRA=11:print_format=json[out]','-map','[out]','-f','null','-')
blocks=re.findall(r'\{[^{}]*"input_i"[^{}]*\}',NQ.stderr,re.S)
if not blocks:raise RuntimeError('No loudness measurement from analysis pass')
st=json.loads(blocks[-1]);ln='loudnorm=I=-20:TP=-1.5:LRA=11:'+f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true:print_format=json"
graph=f'[1:a]asplit=2[n][k];[2:a][k]sidechaincompress=threshold=0.12:ratio=2:attack=30:release=750:knee=8:makeup=1[duck];[3:a]anull[fx];[n][duck][fx]amix=inputs=3:duration=shortest:weights=1 1 1:normalize=0,alimiter=limit=0.88:attack=5:release=100:latency=1[mix];[mix]{ln}[out]'
cmd=['ffmpeg','-hide_banner','-nostdin','-y','-framerate','24','-i',str(UA/'scenes/scene_02_connection/frames_v1/frame_%04d.jpg'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_narration.wav'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_music_piano_jazz.wav'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_effects_silence.wav'),'-filter_complex',graph,'-map','0:v:0','-map','[out]','-frames:v',str(NF),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-metadata','title=YCA Christmas 2026 - Scene 02 Connecting Hearts Candidate','-metadata','artist=Yazz Communication Academy Ltd.',str(UA/'exports/mp4/scene_02_connection_v1_candidate.mp4')]
enc=ub(*cmd,check=False)
if enc.returncode:raise RuntimeError(enc.stderr[-2200:])
(U/'logs/scene_02_v1_encode.log').write_text(enc.stderr,encoding='utf-8')
report={'candidate':'exports/mp4/scene_02_connection_v1_candidate.mp4','specifications':{'resolution':'1920x1080','fps':'24','video':'H.264','audio':'AAC','narration_duration_seconds':DUR,'picture_frames':NF},'narration_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'narration_stem_sha256':hashlib.sha256(N.read_bytes()).hexdigest(),'music_source':'Reuses Scene 1 V10/V11 approved low-level piano stem, extended with a 0.8 s crossfade loop and a smooth tail fade; silent effects stem.', 'music_loudness':loud(M),'narration_loudness':loud(N),'effects_loudness':loud(FX),'analysis_pass':st,'final_mix':loud(OUT),'encode_command':' '.join(cmd)}
LOG.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,indent=2))
