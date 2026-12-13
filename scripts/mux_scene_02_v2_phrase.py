#!/usr/bin/env python3
"""Encode an isolated Scene 2 V2 candidate using Ubuntu proot FFmpeg."""
from pathlib import Path
import hashlib,json,subprocess
R=Path(__file__).resolve().parents[1]
UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
FR=R/'scenes/scene_02_connection/frames_v2_candidate'
A=R/'audio/scene_02_v1'
OUT=R/'exports/mp4/scene_02_connection_v2_phrase_compositions_review_candidate.mp4'
LOG=R/'logs/scene_02_v2_phrase_encode.log';REPORT=R/'logs/scene_02_v2_phrase_render.json'
SRC=R/'audio/narration/sc_02.mp3'; DUR=13.557551; NF=326
# V1 stems retain the same untouched narration and approved quiet piano bed; no new audio mix.
N=A/'scene_02_v1_narration.wav'; M=A/'scene_02_v1_music_piano_jazz.wav'; FX=A/'scene_02_v1_effects_silence.wav'
for p in (OUT,LOG,REPORT):
 if p.exists():raise SystemExit(f'Refusing to overwrite {p}')
for p in (SRC,N,M,FX,FR/'frame_0000.jpg',FR/'frame_0325.jpg'):
 if not p.exists():raise SystemExit(f'Missing required input: {p}')
if len(list(FR.glob('frame_*.jpg'))) != NF:raise SystemExit('V2 frame count is incomplete')
def ub(*args):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if p.returncode:raise RuntimeError(p.stderr[-3500:])
 return p
# Sidechain duck the already approved low-level piano during narration.
graph='[1:a]asplit=2[n][k];[2:a][k]sidechaincompress=threshold=0.12:ratio=2:attack=30:release=750:knee=8:makeup=1[duck];[3:a]anull[fx];[n][duck][fx]amix=inputs=3:duration=shortest:weights=1 1 1:normalize=0,alimiter=limit=0.88:attack=5:release=100:latency=1[mix];[mix]loudnorm=I=-20:TP=-1.5:LRA=11:print_format=summary[out]'
cmd=['ffmpeg','-hide_banner','-nostdin','-n','-framerate','24','-i',str(UA/'scenes/scene_02_connection/frames_v2_candidate/frame_%04d.jpg'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_narration.wav'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_music_piano_jazz.wav'),'-i',str(UA/'audio/scene_02_v1/scene_02_v1_effects_silence.wav'),'-filter_complex',graph,'-map','0:v:0','-map','[out]','-frames:v',str(NF),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-metadata','title=YCA Christmas 2026 - Scene 02 Phrase Compositions V2 Review Candidate','-metadata','artist=Yazz Communication Academy Ltd.',str(UA/'exports/mp4/scene_02_connection_v2_phrase_compositions_review_candidate.mp4')]
p=ub(*cmd);LOG.write_text(p.stderr,encoding='utf-8')
probe=ub('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(UA/'exports/mp4/scene_02_connection_v2_phrase_compositions_review_candidate.mp4'))
probe_data=json.loads(probe.stdout)
report={'candidate':str(OUT.relative_to(R)),'specifications':{'resolution':'1920x1080','fps':'24','video':'H.264','audio':'AAC','narration_format_duration_seconds':DUR,'video_frames':NF},'narration_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'narration_stem_sha256':hashlib.sha256(N.read_bytes()).hexdigest(),'audio_stems':'Reused Scene 2 V1 narration, quiet piano music and silent effects stems unchanged.','ffprobe':probe_data,'encode_command':' '.join(cmd)}
REPORT.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,indent=2))
