#!/usr/bin/env python3
"""Render score-based Scene 1 V7 audio and assemble an isolated review MP4."""
from __future__ import annotations
import hashlib,json,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
U=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
A=U/'audio/scene_01_v7'; FR=U/'scenes/scene_01_intro/frames_v7'
SRC=U/'audio/narration/sc_01.mp3'; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
OUT=U/'exports/mp4/scene_01_intro_v7_refined_candidate.mp4'
LOG=U/'logs/scene_01_v7_refined_encode.log'
for p in (OUT,LOG,A/'scene_01_effects_v7_refined.wav'):
 if p.exists(): raise SystemExit(f'Refusing to overwrite {p}')
def ub(*args,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if check and p.returncode: raise RuntimeError(f"Command failed: {' '.join(map(str,args))}\n{p.stderr[-2500:]}")
 return p
def loud(path):
 q=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',path,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 if q.returncode: raise RuntimeError(q.stderr[-1500:])
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',q.stderr)
 t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',q.stderr)
 l=re.findall(r'\bLRA:\s+([0-9.]+) LU',q.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(t.group(1)) if t else None,'lra_lu':float(l[-1]) if l else None}
def fluid(midi,out,gain='0.55'):
 ub('fluidsynth','-ni','-q','-r','44100','-g',gain,'-O','s24','-T','wav','-F',out,SF,midi)
# Re-render from the generated LilyPond MIDI to keep audio and score aligned.
MRAW=A/'scene_01_v7_music_refined_raw.wav'; XRAW=A/'scene_01_v7_effects_refined_raw.wav'
fluid(A/'scene_01_v7_music_refined.midi',MRAW);fluid(A/'scene_01_v7_effects_refined.midi',XRAW)
N=A/'scene_01_narration_v7_refined.wav'; M=A/'scene_01_music_v7_refined.wav'; X=A/'scene_01_effects_v7_refined.wav'
if not N.exists(): ub('ffmpeg','-hide_banner','-nostdin','-y','-i',SRC,'-map','0:a:0','-c:a','pcm_s24le','-ar','44100','-ac','2',N)
# Measure rendered score before setting stem gain; normalize measured bed to -21 LUFS.
mg=loud(MRAW)
if mg['integrated_lufs'] is None: raise RuntimeError('Music score output is silent.')
# Trim reverb tails to narration window with a smooth close; preserve original voice.
fade_end=9.952653-0.92
mf=(f"atrim=duration=9.952653,afade=t=in:st=0:d=0.55,"
    f"afade=t=out:st={fade_end:.6f}:d=0.92,loudnorm=I=-21:TP=-7:LRA=11")
if not M.exists(): ub('ffmpeg','-hide_banner','-nostdin','-y','-i',MRAW,'-af',mf,'-ar','44100','-ac','2','-c:a','pcm_s24le',M)
# Effects combine score-notated chimes/tambourine with a quiet, filtered winter-air bed.
amb='anoisesrc=color=pink:amplitude=0.018:sample_rate=44100:duration=9.952653'
fxfilter=("[0:a]atrim=duration=9.952653,afade=t=in:st=0:d=0.5,"
          f"afade=t=out:st={fade_end:.6f}:d=0.92,volume=.34[score];"
          "[1:a]lowpass=f=1150,highpass=f=140,volume=.18,"
          "afade=t=in:st=0:d=1.15,afade=t=out:st=8.9:d=1.052653[air];"
          "[score][air]amix=inputs=2:duration=shortest:normalize=0,"
          "loudnorm=I=-33:TP=-8.5:LRA=10[out]")
ub('ffmpeg','-hide_banner','-nostdin','-y','-i',XRAW,'-f','lavfi','-i',amb,'-filter_complex',fxfilter,'-map','[out]','-ar','44100','-ac','2','-c:a','pcm_s24le',X)
# Voice-keyed ducking gives the score room under speech, with a slow release.
def graph(n,m,x):
 return (f"[{n}:a]apad=whole_dur=9.952653,atrim=duration=9.952653,asplit=3[narr][keym][keyx];"
         f"[{m}:a][keym]sidechaincompress=threshold=0.08:ratio=3.2:attack=22:release=520:knee=5:makeup=1:link=0:detection=1[duck];"
         f"[{x}:a][keyx]sidechaincompress=threshold=0.05:ratio=2.0:attack=12:release=320:knee=3:makeup=1:link=0:detection=1[fxduck];"
         "[narr][duck][fxduck]amix=inputs=3:duration=shortest:dropout_transition=0:weights='1 1 1':normalize=0,"
         "alimiter=limit=0.88:attack=5:release=80:latency=1[mix]")
first=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',N,'-i',M,'-i',X,
         '-filter_complex',graph(0,1,2)+';[mix]loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json[final]',
         '-map','[final]','-f','null','-')
blocks=re.findall(r'\{[^{}]*"input_i"[^{}]*\}',first.stderr,re.S)
if not blocks: raise RuntimeError('Could not parse measured mix loudness.')
st=json.loads(blocks[-1])
ln=("loudnorm=I=-16:TP=-1.5:LRA=11:"
    f"measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
    f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:"
    f"offset={st['target_offset']}:linear=true:print_format=json")
frames=FR/'frame_%04d.jpg'
if not (FR/'frame_0000.jpg').exists(): raise SystemExit('Missing V7 frame sequence; render the V7 frames first.')
cmd=['ffmpeg','-hide_banner','-nostdin','-y','-framerate','24','-i',frames,
     '-i',N,'-i',M,'-i',X,'-filter_complex',graph(1,2,3)+f';[mix]{ln}[final]',
     '-map','0:v:0','-map','[final]','-frames:v','239','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
     '-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p',
     '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
     '-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart',
     '-metadata','title=YCA Christmas 2026 - Scene 01 v7 refined review candidate',
     '-metadata','artist=Yazz Communication Academy Ltd.',OUT]
enc=ub(*cmd,check=False)
LOG.write_text('Music pre-normalization: '+json.dumps(mg)+'\nMeasured mix: '+json.dumps(st)+'\n'+' '.join(map(str,cmd))+'\n\n'+enc.stderr,encoding='utf-8')
if enc.returncode: raise RuntimeError(f'Encoding failed: {enc.stderr[-2500:]}')
print(json.dumps({'video':str(OUT.relative_to(U)),'stems':[str(p.relative_to(U)) for p in (N,M,X)],
                  'music_pre_normalization':mg,'mix_first_pass':st,'music_loudness':loud(M),'effects_loudness':loud(X),'mix_loudness':loud(OUT)},indent=2))
