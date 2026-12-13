#!/usr/bin/env python3
"""Build Scene 3's narration-led review candidate and isolated audio stems."""
import hashlib,json,re,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1];UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
A=R/'audio/scene_03_v1';FR=R/'scenes/scene_03_cybersecurity/frames_v1'
SRC=R/'audio/narration/sc_03.mp3';BED=R/'audio/scene_01_v10/scene_01_v10_music_piano_jazz.wav'
N=A/'scene_03_v1_narration.wav';M=A/'scene_03_v1_music_piano_jazz.wav';FX=A/'scene_03_v1_effects_silence.wav'
OUT=R/'exports/mp4/scene_03_digital_safety_v1_review_candidate.mp4';LOG=R/'logs/scene_03_v1_render.json'
DUR=17.162449;NF=412
A.mkdir(parents=True,exist_ok=True);OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists() or LOG.exists():raise SystemExit('Refusing to overwrite an existing Scene 3 output or report')
def ub(*args,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if check and p.returncode:raise RuntimeError(' '.join(map(str,args))+'\n'+p.stderr[-2600:])
 return p
def loud(path):
 p=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',path,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',p.stderr);t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',p.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(t.group(1)) if t else None}
if not SRC.exists() or not BED.exists() or not (FR/'frame_0000.jpg').exists() or not (FR/'frame_0411.jpg').exists():raise SystemExit('Missing required audio or rendered frame')
# Direct source decode, padded only if MP3 decoder framing yields fewer PCM samples.
if not N.exists():ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-i',SRC,'-map','0:a:0','-af',f'apad=whole_dur={DUR}','-ar','44100','-ac','2','-c:a','pcm_s24le',N)
# Reuse the same soft piano source and level as Scenes 1–2; loop with crossfade and end naturally.
if not M.exists():ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-i',BED,'-i',BED,'-filter_complex',f'[0:a][1:a]acrossfade=d=0.8:c1=tri:c2=tri,atrim=duration={DUR},afade=t=in:st=0:d=0.25,afade=t=out:st={DUR-0.75:.6f}:d=0.75[m]','-map','[m]','-ar','44100','-ac','2','-c:a','pcm_s24le',M)
if not FX.exists():ub('ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t',str(DUR),'-c:a','pcm_s24le',FX)
# Voice-keyed ducking retains clarity; analyze before applying measured loudness normalization.
def mixgraph(n,m,x):
 return f'[{n}:a]asplit=2[voice][key];[{m}:a][key]sidechaincompress=threshold=0.12:ratio=2:attack=30:release=750:knee=8:makeup=1[duck];[{x}:a]anull[fx];[voice][duck][fx]amix=inputs=3:duration=shortest:weights=1 1 1:normalize=0,alimiter=limit=0.88:attack=5:release=100:latency=1[mix]'
graph=mixgraph(0,1,2)
probe=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',N,'-i',M,'-i',FX,'-filter_complex',graph+';[mix]loudnorm=I=-20:TP=-1.5:LRA=11:print_format=json[out]','-map','[out]','-f','null','-')
blocks=re.findall(r'\{[^{}]*"input_i"[^{}]*\}',probe.stderr,re.S)
if not blocks:raise RuntimeError('Could not measure the preliminary mix loudness')
st=json.loads(blocks[-1]);ln='loudnorm=I=-20:TP=-1.5:LRA=11:'+f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true:print_format=json"
final_graph=mixgraph(1,2,3)+f';[mix]{ln}[out]'
cmd=['ffmpeg','-hide_banner','-nostdin','-n','-framerate','24','-i',str(UA/'scenes/scene_03_cybersecurity/frames_v1/frame_%04d.jpg'),'-i',str(UA/'audio/scene_03_v1/scene_03_v1_narration.wav'),'-i',str(UA/'audio/scene_03_v1/scene_03_v1_music_piano_jazz.wav'),'-i',str(UA/'audio/scene_03_v1/scene_03_v1_effects_silence.wav'),'-filter_complex',final_graph,'-map','0:v:0','-map','[out]','-frames:v',str(NF),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-metadata','title=YCA Christmas 2026 - Scene 03 A Gift of Digital Safety Review Candidate','-metadata','artist=Yazz Communication Academy Ltd.',str(UA/'exports/mp4/scene_03_digital_safety_v1_review_candidate.mp4')]
enc=ub(*cmd,check=False)
if enc.returncode:raise RuntimeError(enc.stderr[-2800:])
report={'candidate':'exports/mp4/scene_03_digital_safety_v1_review_candidate.mp4','resolution':'1920x1080','fps':24,'frames':NF,'picture_duration':NF/24,'source_narration_duration':DUR,'original_narration_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'original_narration_modified':False,'narration_stem':str(N.relative_to(R)),'narration_pcm_direct_decode_padded_only':True,'music_stem':str(M.relative_to(R)),'music_source':'Scene 1 V10/V11 approved quiet piano bed, looped with 0.8s crossfade; same instrumentation/level family as Scene 2','effects_stem':str(FX.relative_to(R)),'effects':'intentionally silent','first_pass_loudness':st,'narration_loudness':loud(N),'music_loudness':loud(M),'effects_loudness':loud(FX),'final_mix_loudness':loud(OUT),'encode_command':' '.join(cmd)}
LOG.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
