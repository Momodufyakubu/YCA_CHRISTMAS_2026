#!/usr/bin/env python3
"""Make an isolated Scene 5 V3 picture-timing correction; preserve V2 and AAC audio."""
from pathlib import Path
import subprocess, json, hashlib
R=Path(__file__).resolve().parents[1]
UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
SRC=R/'exports/mp4/scene_05_christmas_new_year_v2_review_candidate.mp4'
OUT=R/'exports/mp4/scene_05_christmas_new_year_v3_review_candidate.mp4'
LOG=R/'logs/scene_05_v3_motto_sync_render.json'
FPS=24; TOTAL=381; CUT_IN=302; STILL_SRC=301; CUT_OUT=309; HOLD=7
if not SRC.exists(): raise SystemExit(f'Missing source candidate: {SRC}')
if OUT.exists() or LOG.exists(): raise SystemExit('Refusing to overwrite existing V3 candidate or report')
# Keep frames 0–301, hold the last clean motto image for 7 frames (302–308),
# then resume V2 at frame 309. The source AAC stream is copied without re-encoding.
graph=(f'[0:v]trim=end_frame={CUT_IN},setpts=PTS-STARTPTS[a];'
       f'[0:v]trim=start_frame={STILL_SRC}:end_frame={STILL_SRC+1},'
       f'loop=loop={HOLD-1}:size=1:start=0,setpts=N/(24*TB)[hold];'
       f'[0:v]trim=start_frame={CUT_OUT},setpts=PTS-STARTPTS[b];'
       '[a][hold][b]concat=n=3:v=1:a=0,settb=1/24,setpts=N[outv]')
cmd=['proot-distro','login','ubuntu','--','ffmpeg','-hide_banner','-nostdin','-n','-i',str(UA/'exports/mp4/scene_05_christmas_new_year_v2_review_candidate.mp4'),
     '-filter_complex',graph,'-map','[outv]','-map','0:a:0','-frames:v',str(TOTAL),'-r','24','-fps_mode','cfr',
     '-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p',
     '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart','-video_track_timescale','24000',
     '-metadata','title=YCA Christmas 2026 - Scene 05 Motto Timing V3 Review Candidate','-metadata','artist=Yazz Communication Academy Ltd.',str(UA/'exports/mp4/scene_05_christmas_new_year_v3_review_candidate.mp4')]
p=subprocess.run(cmd,capture_output=True,text=True)
if p.returncode: raise SystemExit(p.stderr[-4000:])
report={'candidate':'exports/mp4/scene_05_christmas_new_year_v3_review_candidate.mp4','source':'exports/mp4/scene_05_christmas_new_year_v2_review_candidate.mp4','correction':'Held clean frame 301 (12.541667 s) through frames 302–308 (12.583333–12.833333 s); resumed original transition at frame 309 (12.875 s).','total_frames':TOTAL,'fps':FPS,'picture_only_change':True,'audio':'AAC stream copied bit for bit from V2; narration and music are unchanged.','original_narration_sha256':hashlib.sha256((R/'audio/narration/sc_05.mp3').read_bytes()).hexdigest(),'encoding':'Ubuntu proot FFmpeg H.264; V2 AAC copied without re-encoding'}
LOG.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
