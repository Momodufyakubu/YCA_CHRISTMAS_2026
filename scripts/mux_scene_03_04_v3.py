#!/usr/bin/env python3
"""Encode Scene 3/4 city-depth frame sequences with their approved audio tracks."""
import json, subprocess, hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SHARED=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
SCENES=[
  {'id':'03','frames':412,'folder':'scene_03_cybersecurity','audio':'scene_03_digital_safety_v2_review_candidate.mp4','output':'scene_03_digital_safety_v3_city_depth_review_candidate.mp4','title':'YCA Christmas 2026 - Scene 03 Digital Safety V3 City Depth Review Candidate'},
  {'id':'04','frames':293,'folder':'scene_04_new_year','audio':'scene_04_new_year_v2_review_candidate.mp4','output':'scene_04_new_year_v3_city_depth_review_candidate.mp4','title':'YCA Christmas 2026 - Scene 04 New Year V3 City Depth Review Candidate'},
]

def ubuntu(*args):
    p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
    if p.returncode: raise RuntimeError('Ubuntu command failed: '+' '.join(map(str,args))+'\n'+p.stderr[-3500:])
    return p.stdout.strip(),p.stderr

def decoded_hash(path):
    out,_=ubuntu('ffmpeg','-v','error','-i',path,'-map','0:a:0','-vn','-c:a','pcm_s16le','-f','md5','-')
    return out.split('=')[-1].strip()

reports=[]
for scene in SCENES:
    frame_dir=ROOT/'scenes'/scene['folder']/'frames_v3'
    files=list(frame_dir.glob('frame_*.jpg'))
    if len(files)!=scene['frames']:
        raise SystemExit(f"Scene {scene['id']} has {len(files)} frames; expected {scene['frames']}")
    audio=ROOT/'exports/mp4'/scene['audio']
    output=ROOT/'exports/mp4'/scene['output']
    report_path=ROOT/'logs'/f"scene_{scene['id']}_v3_city_depth_render.json"
    if not audio.exists(): raise SystemExit(f'Missing approved source audio video: {audio}')
    if output.exists() or report_path.exists(): raise SystemExit(f'Refusing to overwrite V3 output/report for Scene {scene["id"]}')
    ubuntu_out=SHARED/'exports/mp4'/scene['output']
    input_frames=SHARED/'scenes'/scene['folder']/'frames_v3'/'frame_%04d.jpg'
    audio_input=SHARED/'exports/mp4'/scene['audio']
    cmd=['ffmpeg','-hide_banner','-nostdin','-n','-framerate','24','-start_number','0','-i',str(input_frames),'-i',str(audio_input),'-map','0:v:0','-map','1:a:0','-frames:v',str(scene['frames']),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart','-metadata',f'title={scene["title"]}','-metadata','artist=Yazz Communication Academy Ltd.',str(ubuntu_out)]
    _,stderr=ubuntu(*cmd)
    # Full-file decode and exact decoded-audio comparison to the approved V2 source.
    ubuntu('ffmpeg','-v','error','-i',ubuntu_out,'-f','null','-')
    source_hash=decoded_hash(audio_input);candidate_hash=decoded_hash(ubuntu_out)
    probe,_=ubuntu('ffprobe','-v','error','-show_entries','format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration,sample_rate,channels','-of','json',ubuntu_out)
    info=json.loads(probe)
    if source_hash!=candidate_hash:
        raise RuntimeError(f"Scene {scene['id']} candidate audio differs from approved source audio")
    vs=next(s for s in info['streams'] if s['codec_type']=='video')
    aud=next(s for s in info['streams'] if s['codec_type']=='audio')
    if (vs.get('width'),vs.get('height'),vs.get('r_frame_rate'),vs.get('nb_frames'))!=(1920,1080,'24/1',str(scene['frames'])):
        raise RuntimeError(f"Scene {scene['id']} video stream verification failed: {vs}")
    report={'scene':scene['id'],'candidate':str(output.relative_to(ROOT)),'visual_source':'Termux Python/Pillow frames_v3','audio_source':str(audio.relative_to(ROOT)),'audio_bitstream_action':'AAC stream copied without filtering or re-encoding','decoded_audio_pcm_md5_source':source_hash,'decoded_audio_pcm_md5_candidate':candidate_hash,'decoded_audio_matches_source':True,'ffmpeg_full_decode':'passed','video':vs,'audio':aud,'format':info['format'],'encoding':'Ubuntu proot FFmpeg, H.264 High / AAC-LC'}
    report_path.write_text(json.dumps(report,indent=2)+'\n')
    reports.append(report)
    print(json.dumps({'scene':scene['id'],'candidate':str(output),'duration':info['format']['duration'],'frames':vs['nb_frames'],'audio_matches':True},indent=2))

summary=ROOT/'docs'/'SCENES_03_04_V3_CITY_DEPTH_REVIEW.md'
if summary.exists(): raise SystemExit('Refusing to overwrite Scene 3/4 V3 review document')
summary.write_text('''# Scenes 3–4 V3 City Depth Review Candidates\n\n## Visual changes\n\nThe approved V2 beat compositions, narration timing, logo, title hierarchy, and scene audio are retained. New V3 backgrounds add a blue-hour city avenue in YCA navy, royal blue, cool architectural steel, and restrained gold. Layered high-rise facades span the skyline with perspective roof planes, window grids, warm lit windows, and independent parallax. A recessed road converges at a shared vanishing point; lane markers travel toward camera while five depth-scaled vehicles move in both directions. Existing beat artwork remains in the foreground and keeps its own entrance, emphasis, and exit animation.\n\n## Candidates\n\n- Scene 3: `exports/mp4/scene_03_digital_safety_v3_city_depth_review_candidate.mp4`\n- Scene 4: `exports/mp4/scene_04_new_year_v3_city_depth_review_candidate.mp4`\n- Scene 3 contact sheet: `exports/previews/scene_03_v3_city_depth_contact_sheet.jpg`\n- Scene 4 contact sheet: `exports/previews/scene_04_v3_city_depth_contact_sheet.jpg`\n\n## Verification\n\nEach candidate uses 1920×1080 H.264 video at 24 fps with AAC audio copied from its V2 review export. Full-file FFmpeg decode and decoded-PCM MD5 comparison against the corresponding V2 audio passed. Per-scene stream details are in `logs/scene_03_v3_city_depth_render.json` and `logs/scene_04_v3_city_depth_render.json`.\n\n## Review note\n\nContact sheets provide a visual overview only. Please review complete playback for the motion of the traffic, legibility over city detail, and the transitions between composition beats before replacing the existing complete assembly.\n''')
print(f'Wrote {summary}')
