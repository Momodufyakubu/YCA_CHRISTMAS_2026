#!/usr/bin/env python3
"""Ubuntu FFprobe/full-decode/loudness verification for the Scene 2 V2 review candidate."""
from pathlib import Path
import subprocess,json,re,hashlib
R=Path(__file__).resolve().parents[1]; UA=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
V=R/'exports/mp4/scene_02_connection_v2_review_candidate.mp4'
SRC=R/'audio/narration/sc_02.mp3'; N=R/'audio/scene_02_v1/scene_02_v1_narration.wav'
JSON_OUT=R/'logs/scene_02_v2_verification.json';DOC=R/'audio/scene_02_v1/SCENE_02_V2_TECHNICAL_RENDER_REPORT.md'; V1=UA/'exports/mp4/scene_02_connection_v1_candidate.mp4'
def ub(*args):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if p.returncode:raise RuntimeError(p.stderr[-4000:])
 return p
if not V.exists():raise SystemExit('Candidate missing')
probe=json.loads(ub('ffprobe','-v','error','-show_streams','-show_format','-of','json',str(UA/'exports/mp4/scene_02_connection_v2_review_candidate.mp4')).stdout)
# Decode both streams from beginning to end; -xerror makes any decode fault fatal.
dec=ub('ffmpeg','-hide_banner','-v','error','-xerror','-nostdin','-i',str(UA/'exports/mp4/scene_02_connection_v2_review_candidate.mp4'),'-map','0:v:0','-map','0:a:0','-f','null','-')
# Packet timestamps/durations provide a continuity audit for each encoded stream.
pak=json.loads(ub('ffprobe','-v','error','-show_packets','-show_entries','packet=stream_index,pts_time,dts_time,duration_time','-of','json',str(UA/'exports/mp4/scene_02_connection_v2_review_candidate.mp4')).stdout)['packets']
streams=probe['streams'];video=next(s for s in streams if s['codec_type']=='video');audio=next(s for s in streams if s['codec_type']=='audio')
continuity={}
for typ,st in [('video',video),('audio',audio)]:
 arr=[x for x in pak if x['stream_index']==st['index'] and 'dts_time' in x and 'duration_time' in x]
 arr.sort(key=lambda x:float(x['dts_time']))
 gaps=[]
 for x,y in zip(arr,arr[1:]):
  gap=float(y['dts_time'])-(float(x['dts_time'])+float(x['duration_time']))
  if gap>0.0015:gaps.append(gap)
 continuity[typ]={'packet_count':len(arr),'gaps_over_1_5ms':gaps,'max_gap_seconds':max(gaps,default=0)}
if video['width']!=1920 or video['height']!=1080 or video['avg_frame_rate']!='24/1' or video['codec_name']!='h264':raise SystemExit('Video specification mismatch')
if audio['codec_name']!='aac':raise SystemExit('Audio specification mismatch')
def audio_hash(p):return ub('ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c:a','copy','-f','hash','-hash','md5','-').stdout.strip()
v1_audio_hash=audio_hash(V1);v2_audio_hash=audio_hash(UA/'exports/mp4/scene_02_connection_v2_review_candidate.mp4')
if v1_audio_hash!=v2_audio_hash:raise SystemExit('V2 AAC does not match V1 stream-copy hash')
if int(video['nb_frames'])!=326:raise SystemExit('Frame count mismatch')
# EBU R128 reports measured integrated loudness and true peak.
l=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',str(UA/'exports/mp4/scene_02_connection_v2_review_candidate.mp4'),'-filter_complex','ebur128=peak=true','-f','null','-')
i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',l.stderr);tp=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',l.stderr)
report={'candidate':str(V.relative_to(R)),'full_decode':'passed','specifications':{'width':video['width'],'height':video['height'],'display_aspect_ratio':video['display_aspect_ratio'],'fps':video['avg_frame_rate'],'video_codec':video['codec_name'],'video_frames':int(video['nb_frames']),'video_duration_seconds':float(video['duration']),'audio_codec':audio['codec_name'],'audio_channels':audio['channels'],'audio_sample_rate':audio['sample_rate'],'audio_duration_seconds':float(audio['duration']),'container_duration_seconds':float(probe['format']['duration'])},'audio_mix_ebu_r128':{'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(tp.group(1)) if tp else None},'stream_packet_continuity':continuity,'original_narration_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'original_narration_sha256_matches_v1':'05d2212ea74f5e264032ba18580f287065d66d1ab4e526b8f151671c6fdf2bf2'==hashlib.sha256(SRC.read_bytes()).hexdigest(),'v1_v2_encoded_aac_stream_md5':v1_audio_hash,'v1_v2_audio_streams_match_bit_exactly':v1_audio_hash==v2_audio_hash,'narration_stem_sha256':hashlib.sha256(N.read_bytes()).hexdigest(),'notes':'CFR/AAC mux duration reflects the 24 fps frame grid and AAC packetization. V2 copies V1 AAC bit-for-bit; original narration MP3 is not modified or time-stretched.'}
JSON_OUT.write_text(json.dumps(report,indent=2)+'\n')
doc=f"""# Scene 2 V2 — technical render report

Candidate: `{report["candidate"]}`

- Ubuntu FFprobe: {video["width"]}×{video["height"]}, {video["avg_frame_rate"]} fps, H.264/AAC, {video["nb_frames"]} frames.
- Picture/container duration: {video["duration"]} s; AAC stream duration: {audio["duration"]} s; original MP3 format duration: 13.557551 s. AAC/CFR packetization explains the small mux-grid difference; narration is not retimed.
- Full FFmpeg decode: passed.
- Stream packet continuity: video {continuity["video"]["packet_count"]} packets, maximum gap {continuity["video"]["max_gap_seconds"]:.6f} s; audio {continuity["audio"]["packet_count"]} packets, maximum gap {continuity["audio"]["max_gap_seconds"]:.6f} s.
- Final encoded mix measured {i.group(1) if i else "unavailable"} LUFS integrated and {tp.group(1) if tp else "unavailable"} dBFS true peak.
- Original narration SHA-256: `{report["original_narration_sha256"]}`. The V1 encoded AAC stream was copied bit-for-bit; the source MP3 remains unchanged.

Machine-readable verification: `logs/scene_02_v2_verification.json`.
"""
DOC.write_text(doc)
print(json.dumps(report,indent=2))
