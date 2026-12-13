#!/usr/bin/env python3
"""Encode Scene 5 V5 picture with the approved V4 audio stream unchanged."""
import json, subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
FR=R/'scenes/scene_05_greetings/frames_v5_refined'
AUDIO=R/'exports/mp4/scene_05_christmas_new_year_v4_review_candidate.mp4'
OUT=R/'exports/mp4/scene_05_christmas_new_year_v5_timed_lockup_review_candidate.mp4'
LOG=R/'logs/scene_05_v5_timed_lockup_render.json'
NF=381
if len(list(FR.glob('frame_*.jpg')))!=NF: raise SystemExit('Scene 5 V5 frames are incomplete')
if not AUDIO.exists(): raise SystemExit('Scene 5 V4 review export is missing')
if OUT.exists() or LOG.exists(): raise SystemExit('Refusing to overwrite a prior V5 output or report')
def ub(*args):
    p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
    if p.returncode: raise RuntimeError('Ubuntu FFmpeg command failed: '+' '.join(map(str,args))+'\n'+p.stderr[-3500:])
    return p.stdout.strip(),p.stderr
source=UA/'exports/mp4/scene_05_christmas_new_year_v4_review_candidate.mp4'
out=UA/'exports/mp4/scene_05_christmas_new_year_v5_timed_lockup_review_candidate.mp4'
frames=UA/'scenes/scene_05_greetings/frames_v5_refined/frame_%04d.jpg'
cmd=['ffmpeg','-hide_banner','-nostdin','-n','-framerate','24','-start_number','0','-i',str(frames),'-i',str(source),'-map','0:v:0','-map','1:a:0','-frames:v',str(NF),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-level','4.1','-g','48','-bf','2','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart','-metadata','title=YCA Christmas 2026 - Scene 05 V5 Timed Brand Lockup Review Candidate','-metadata','artist=Yazz Communication Academy Ltd.',str(out)]
_,encode_log=ub(*cmd)
ub('ffmpeg','-v','error','-i',out,'-f','null','-')
def pcm_md5(file):
    result,_=ub('ffmpeg','-v','error','-i',file,'-map','0:a:0','-vn','-c:a','pcm_s16le','-f','md5','-')
    return result.split('=')[-1].strip()
old_hash=pcm_md5(source);new_hash=pcm_md5(out)
if old_hash!=new_hash: raise RuntimeError('Scene 5 V5 audio does not match V4 audio')
probe,_=ub('ffprobe','-v','error','-show_entries','format=duration,size:stream=index,codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration,sample_rate,channels','-of','json',out)
info=json.loads(probe);video=next(s for s in info['streams'] if s['codec_type']=='video');audio=next(s for s in info['streams'] if s['codec_type']=='audio')
if (video.get('width'),video.get('height'),video.get('r_frame_rate'),video.get('nb_frames'))!=(1920,1080,'24/1',str(NF)):
    raise RuntimeError(f'Video stream verification failed: {video}')
report={'candidate':str(OUT.relative_to(R)),'picture_source':'scenes/scene_05_greetings/frames_v5_refined','audio_source':str(AUDIO.relative_to(R)),'cue_layout':{'09.000 s':'original YCA medallion and academy name enter','11.000 s':'BE INSPIRED • LEARN TODAY • LEAD TOMORROW enters centered beneath academy name','14.000 s':'SEE YOU IN 2027 enters beneath the held brand and motto; remains visible through scene end'},'original_narration':'audio/narration/sc_05.mp3 (preserved; no time stretching or edits)','audio_operation':'V4 AAC stream copied without filtering or re-encoding','decoded_audio_pcm_md5_v4':old_hash,'decoded_audio_pcm_md5_v5':new_hash,'decoded_audio_matches_v4':True,'full_file_decode':'passed','video':video,'audio':audio,'format':info['format'],'encoding':'Ubuntu proot FFmpeg, H.264 High / AAC-LC'}
LOG.write_text(json.dumps(report,indent=2)+'\n')
summary=R/'docs'/'SCENE_05_V5_TIMED_BRAND_LOCKUP_REVIEW.md'
if summary.exists(): raise SystemExit('Refusing to overwrite existing V5 review note')
summary.write_text('''# Scene 5 V5 — Timed Brand Lockup Review\n\n## Requested timing\n\n- **9.000 s:** The original YCA medallion and “Yazz Communication Academy” name enter together. They remain on screen.\n- **11.000 s:** “BE INSPIRED • LEARN TODAY • LEAD TOMORROW” appears centered directly beneath the academy name. The logo, name, and motto hold together.\n- **14.000 s:** “SEE YOU IN 2027” enters beneath the motto. The complete lockup stays visible to the end.\n\nThe cues are aligned to the 24 fps frame grid. Scene duration and narration are unchanged. The original MP3 is untouched. The final AAC stream is copied from V4 and verified by decoded PCM MD5 comparison.\n\n## Review files\n\n- Candidate: `exports/mp4/scene_05_christmas_new_year_v5_timed_lockup_review_candidate.mp4`\n- Contact sheet: `exports/previews/scene_05_v5_timed_lockup_refined_contact_sheet.jpg`\n- Storyboard: `scenes/scene_05_greetings/scene_05_v5_timed_lockup_refined_storyboard.json`\n- Technical report: `logs/scene_05_v5_timed_lockup_render.json`\n\nThe V4 export, previous versions, source artwork, and audio remain preserved.\n''')
print(json.dumps({'candidate':str(OUT),'duration':info['format']['duration'],'frames':video['nb_frames'],'audio_matches_v4':True,'report':str(summary)},indent=2))
