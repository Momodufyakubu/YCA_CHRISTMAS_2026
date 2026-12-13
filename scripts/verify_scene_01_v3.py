from __future__ import annotations
import hashlib, json, re, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
VIDEO=ROOT/'exports/mp4/scene_01_intro_v3.mp4'
AUDIO=ROOT/'audio/narration/sc_01.mp3'
V1=ROOT/'exports/mp4/scene_01_intro.mp4'
V2=ROOT/'exports/mp4/scene_01_intro_v2.mp4'
REPORT=ROOT/'audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_01_V3_TECHNICAL_RENDER_REPORT.md'
JSON_OUT=ROOT/'logs/scene_01_v3_ffprobe.json'

def ubuntu(*args, check=True):
    r=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
    if check and r.returncode: raise RuntimeError(r.stderr or r.stdout)
    return r

def probe(path, packets=False, select=None):
    args=['ffprobe','-v','error','-print_format','json','-show_format','-show_streams']
    if packets:
        args += ['-show_packets']
        if select: args += ['-select_streams',select]
        args += ['-show_entries','packet=codec_type,pts_time,dts_time,duration_time,flags']
    args += [str(path)]
    return json.loads(ubuntu(*args).stdout)

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''): h.update(chunk)
    return h.hexdigest()

def continuity(packet_list):
    ps=sorted(packet_list,key=lambda p:float(p.get('dts_time') or p.get('pts_time') or 0))
    gaps=[]
    for i in range(1,len(ps)):
        prior=float(ps[i-1].get('dts_time') or ps[i-1].get('pts_time') or 0)
        now=float(ps[i].get('dts_time') or ps[i].get('pts_time') or 0)
        gap=now-(prior+float(ps[i-1].get('duration_time') or 0))
        if gap>0.001: gaps.append(gap)
    return {'packet_count':len(ps),'gap_count':len(gaps),'max_gap_seconds':max(gaps,default=0.0),
            'first_dts':ps[0].get('dts_time') if ps else None,
            'last_dts':ps[-1].get('dts_time') if ps else None}

meta=probe(VIDEO)
video=next(s for s in meta['streams'] if s['codec_type']=='video')
audio=next(s for s in meta['streams'] if s['codec_type']=='audio')
vc=continuity(probe(VIDEO,True,'v:0')['packets'])
ac=continuity(probe(VIDEO,True,'a:0')['packets'])
full=ubuntu('ffmpeg','-v','error','-i',str(VIDEO),'-f','null','-',check=False)
if full.returncode or full.stderr.strip(): raise RuntimeError('Full-file decode failed: '+full.stderr)

def ebur(path):
    r=ubuntu('ffmpeg','-hide_banner','-nostats','-i',str(path),'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
    m=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',r.stderr)
    tp=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',r.stderr)
    return {'integrated_lufs':float(m.group(1)) if m else None,'true_peak_dbfs':float(tp.group(1)) if tp else None}

expected={'narration_sha256':'0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0',
          'v1_sha256':'2faa993849ac4684da056c0d3a64cc4a5114e442976efb2fdea4b957496ad936',
          'v2_sha256':'6dae1988121659935a14936059cc475d24ad412f72b161e81f3558130dd024f5'}
hashes={'narration_sha256':sha(AUDIO),'v1_sha256':sha(V1),'v2_sha256':sha(V2),'v3_sha256':sha(VIDEO)}
checks={
 'resolution_1920x1080':int(video['width'])==1920 and int(video['height'])==1080,
 'frame_rate_24':video['avg_frame_rate']=='24/1',
 'h264_video':video['codec_name']=='h264',
 'aac_audio':audio['codec_name']=='aac',
 'stereo_44100_audio':int(audio['channels'])==2 and int(audio['sample_rate'])==44100,
 '239_video_frames':int(video.get('nb_frames',0))==239 and vc['packet_count']==239,
 'audio_duration_within_20ms':abs(float(audio['duration'])-9.952653)<0.020,
 'audio_packets_contiguous':ac['gap_count']==0,
 'video_packets_contiguous':vc['gap_count']==0,
 'complete_decode':full.returncode==0 and not full.stderr.strip(),
 'narration_unchanged':hashes['narration_sha256']==expected['narration_sha256'],
 'v1_unchanged':hashes['v1_sha256']==expected['v1_sha256'],
 'v2_unchanged':hashes['v2_sha256']==expected['v2_sha256'],
}
if not all(checks.values()): raise RuntimeError('Verification failed: '+', '.join(k for k,v in checks.items() if not v))
data={'verified_with':'Ubuntu proot FFmpeg/FFprobe 6.1.1-3ubuntu5','video':str(VIDEO.relative_to(ROOT)),
      'format':meta['format'],'video_stream':video,'audio_stream':audio,'video_packet_continuity':vc,
      'audio_packet_continuity':ac,'checks':checks,'sha256':hashes,
      'narration_loudness':ebur(AUDIO),'final_mix_loudness':ebur(VIDEO),'full_decode_stderr':full.stderr}
JSON_OUT.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
report=f'''# Scene 01 v3 — Technical Render Report

**Review export:** exports/mp4/scene_01_intro_v3.mp4  
**Verification:** PASS — Ubuntu proot FFmpeg/FFprobe 6.1.1-3ubuntu5

## Picture

- 1920×1080, 16:9, 24/1 FPS, H.264 High, yuv420p, BT.709 limited range.
- 239 CFR frames; video stream/container duration {float(video['duration']):.6f}s.
- Scene target duration: 9.952653s. The nearest 24 FPS frame grid is 9.958333s; the 5.680 ms container tail is frame-grid quantization, not stretched narration.
- Encode: libx264, CRF 17, High profile, level 4.1.

## Audio

- Stereo AAC-LC, 44.1 kHz, 192 kb/s, stream duration {float(audio['duration']):.6f}s. This is {abs(float(audio['duration'])-9.952653)*1000:.3f} ms from the measured original narration duration.
- Source audio/narration/sc_01.mp3 was passed directly into the mix and remains unchanged (SHA-256 verified). No time stretch or truncation was applied.
- Original narration loudness: {data['narration_loudness']['integrated_lufs']} LUFS; final mix: {data['final_mix_loudness']['integrated_lufs']} LUFS. Final true peak: {data['final_mix_loudness']['true_peak_dbfs']} dBFS. The music is sidechain-ducked under speech; subtle melody, warm chord bed and restrained chime/whoosh accents are mixed beneath it.
- Audio packets: {ac['packet_count']}; packet gap count: {ac['gap_count']}. Video packet gap count: {vc['gap_count']}.

## Picture and sound revision

- Star uses a gentle, steady scale breath (about 5.4% peak-to-peak over 5.6 seconds); previous ignition flash and pulsing spark accents were removed. The glow stays steady and follows the star’s scale.
- The v2 navy/gold direction, source artwork, logo presentation, typography and layout are retained. Ending text and global fade were moved inside the measured scene duration.
- Instrumental stem: custom synthesized, gentle public-domain Christmas-carol phrase with warm sustained chords and soft piano/bell tones. SFX stem: restrained transition swell and soft chime accents. Source stems are in audio/scene_01_v3/.

## Review material and verification

- Contact sheet: exports/previews/scene_01_v3_contact_sheet.jpg.
- Frame sequence: scenes/scene_01_intro/frames_v3/ ({vc['packet_count']} encoded frames).
- Render log: logs/scene_01_v3_render.log.
- Machine-readable probe and check results: logs/scene_01_v3_ffprobe.json.
- Full-file FFmpeg decode: PASS, no decode errors. Audio/video packet continuity: PASS, no timestamp gaps above 1 ms.
- Narration, v1 and v2 SHA-256 values match their pre-render values.
'''
REPORT.write_text(report,encoding='utf-8')
print('PASS: wrote',REPORT)
print('PASS: wrote',JSON_OUT)
print(json.dumps({'duration':audio['duration'],'frames':video.get('nb_frames'),'checks':checks},indent=2))
