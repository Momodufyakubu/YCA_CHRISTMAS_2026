#!/usr/bin/env python3
"""Decode original narration losslessly to PCM stem, sidechain-mix, then mux v6."""
from __future__ import annotations
import json,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
UBUNTU_ROOT=Path("/mnt/sdcard/YCA_CHRISTMAS_2026")
SRC=UBUNTU_ROOT/"audio/narration/sc_01.mp3"
OUT=UBUNTU_ROOT/"audio/scene_01_v6"
NARR=OUT/"scene_01_narration_v6.wav"
MUSIC=OUT/"scene_01_music_v6_clear.wav"
SFX=OUT/"scene_01_sfx_v6.wav"
FRAMES=UBUNTU_ROOT/"scenes/scene_01_intro/frames_v6/frame_%04d.jpg"
VIDEO=UBUNTU_ROOT/"exports/mp4/scene_01_intro_v6_candidate.mp4"
LOG=UBUNTU_ROOT/"logs/scene_01_v6_candidate_encode.log"
if VIDEO.exists() or LOG.exists():raise SystemExit("Refusing to overwrite an existing v6 output.")
for p in (SRC,MUSIC,SFX):
    if not p.exists():raise SystemExit(f"Missing required source: {p}")
OUT.mkdir(parents=True,exist_ok=True);VIDEO.parent.mkdir(parents=True,exist_ok=True);LOG.parent.mkdir(parents=True,exist_ok=True)
def run(args,check=True):
    p=subprocess.run(["proot-distro","login","ubuntu","--",*map(str,args)],capture_output=True,text=True)
    if check and p.returncode:raise RuntimeError(f"Command failed ({p.returncode}): {' '.join(map(str,args))}\n{p.stderr[-3000:]}")
    return p
# Decode only into a new 24-bit PCM narration stem. The MP3 source remains unchanged.
if not NARR.exists():
    run(["ffmpeg","-hide_banner","-nostdin","-y","-i",SRC,"-map","0:a:0","-c:a","pcm_s24le","-ar","44100","-ac","2",NARR])
def make_graph(n,m,s,tail=""):
    return (f"[{n}:a]apad=whole_dur=9.952653,asplit=3[narr][keym][keys];"
      f"[{m}:a][keym]sidechaincompress=threshold=0.06:ratio=4.3:attack=20:release=380:knee=4:makeup=1:link=0:detection=1[dm];"
      f"[{s}:a][keys]sidechaincompress=threshold=0.045:ratio=2.2:attack=15:release=260:knee=3:makeup=1:link=0:detection=1[ds];"
      "[narr][dm][ds]amix=inputs=3:duration=shortest:dropout_transition=0:weights='1 1 1':normalize=0,"
      "alimiter=limit=0.89:attack=5:release=60:latency=1[mix]"+tail)
measure=run(["ffmpeg","-hide_banner","-nostats","-nostdin","-i",NARR,"-i",MUSIC,"-i",SFX,
             "-filter_complex",make_graph(0,1,2)+";[mix]loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json[final]",
             "-map","[final]","-f","null","-"])
blocks=re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}",measure.stderr,re.S)
if not blocks:raise RuntimeError("Could not parse first-pass loudness measurements:\n"+measure.stderr[-4000:])
stats=json.loads(blocks[-1])
second=("loudnorm=I=-16:TP=-1.5:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true:print_format=json")
cmd=["ffmpeg","-hide_banner","-nostdin","-y","-framerate","24","-i",FRAMES,
     "-i",NARR,"-i",MUSIC,"-i",SFX,"-filter_complex",make_graph(1,2,3)+";[mix]"+second+"[final]",
     "-map","0:v:0","-map","[final]","-vf",
     "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
     "-c:v","libx264","-preset","medium","-crf","17","-profile:v","high","-level","4.1",
     "-g","48","-bf","2","-pix_fmt","yuv420p","-colorspace","bt709",
     "-color_primaries","bt709","-color_trc","bt709","-color_range","tv",
     "-c:a","aac","-b:a","192k","-ar","44100","-movflags","+faststart",
     "-metadata","title=YCA Christmas 2026 - Scene 01 v6 candidate",
     "-metadata","artist=Yazz Communication Academy Ltd.",
     "-metadata","comment=Isolated Scene 01 v6 enhancement; original narration preserved",
     VIDEO]
p=run(cmd,check=False)
LOG.write_text("LOUDNESS FIRST PASS\n"+measure.stderr+"\n\nENCODE COMMAND\n"+" ".join(map(str,cmd))+
               "\n\nENCODE STDOUT\n"+p.stdout+"\n\nENCODE STDERR\n"+p.stderr,encoding="utf-8")
if p.returncode:raise RuntimeError(f"FFmpeg encoding failed ({p.returncode}); see {LOG}")
print(json.dumps({"narration_stem":str(NARR.relative_to(UBUNTU_ROOT)),
 "video":str(VIDEO.relative_to(UBUNTU_ROOT)),"two_pass_measurements":stats,"encode_log":str(LOG.relative_to(UBUNTU_ROOT))},indent=2))
