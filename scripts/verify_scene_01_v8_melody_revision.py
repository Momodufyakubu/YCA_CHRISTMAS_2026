#!/usr/bin/env python3
"""Verify Scene 1 V8 technical streams, narration identity and complete decode."""
import base64,hashlib,json,re,subprocess
from pathlib import Path
U=Path('/mnt/sdcard/YCA_CHRISTMAS_2026'); R=Path(__file__).resolve().parents[1]
V=U/'exports/mp4/scene_01_intro_v8_melody_revision_candidate.mp4'; SRC=U/'audio/narration/sc_01.mp3'
N=U/'audio/scene_01_v8/scene_01_narration_v8.wav';M=U/'audio/scene_01_v8/scene_01_music_v8_melody_revision.wav';X=U/'audio/scene_01_v8/scene_01_effects_v8_melody_revision.wav'
J=U/'logs/scene_01_v8_melody_revision_ffprobe.json'
for p in (V,SRC,N,M,X):
 if not p.exists():raise SystemExit('Missing '+str(p))
def ub(*a,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,a)],capture_output=True,text=True)
 if check and p.returncode:raise RuntimeError(p.stderr[-1800:])
 return p
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def probe(p,packets=False,sel=None):
 a=['ffprobe','-v','error','-print_format','json','-show_format','-show_streams']
 if packets:a+=['-show_packets']
 if sel:a+=['-select_streams',sel]
 if packets:a+=['-show_entries','packet=pts_time,dts_time,duration_time']
 a.append(p);return json.loads(ub(*a).stdout)
def pcmsha(p):
 q=ub('ffmpeg','-v','error','-nostdin','-i',p,'-map','0:a:0','-c:a','pcm_s24le','-f','hash','-hash','sha256','-')
 m=re.search(r'SHA256=([0-9a-f]{64})',q.stdout);return m.group(1) if m else None
def continuity(pk):
 ps=sorted(pk,key=lambda x:float(x.get('dts_time') or x.get('pts_time') or 0));g=[]
 for a,b in zip(ps,ps[1:]):
  end=float(a.get('dts_time') or a.get('pts_time') or 0)+float(a.get('duration_time') or 0)
  gap=float(b.get('dts_time') or b.get('pts_time') or 0)-end
  if gap>.001:g.append(gap)
 return {'packets':len(ps),'gaps_over_1ms':len(g),'max_gap_s':max(g,default=0)}
def loud(p):
 z=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',p,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',z.stderr);t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',z.stderr)
 lr=re.findall(r'\bLRA:\s+([0-9.]+) LU',z.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'true_peak_dbfs':float(t.group(1)) if t else None,'lra_lu':float(lr[-1]) if lr else None}
meta=probe(V);vs=next(x for x in meta['streams'] if x['codec_type']=='video');aus=next(x for x in meta['streams'] if x['codec_type']=='audio')
vp=continuity(probe(V,True,'v:0')['packets']);ap=continuity(probe(V,True,'a:0')['packets'])
dec=ub('ffmpeg','-v','error','-nostdin','-i',V,'-f','null','-',check=False)
sourcepcm=pcmsha(SRC);stempcm=pcmsha(N)
logo=R/'assets/logo/yca_logo.png';svg=(R/'scenes/scene_01_intro/source/logo_medallion.svg').read_text();m=re.search(r'data:image/png;base64,([^\"]+)',svg)
logoemb=hashlib.sha256(base64.b64decode(m.group(1))).hexdigest() if m else None
hashes={'source_narration_sha256':sha(SRC),'narration_pcm_sha256':sourcepcm,'narration_stem_pcm_sha256':stempcm,'original_logo_sha256':sha(logo),'embedded_logo_sha256':logoemb}
loudness={'narration':loud(SRC),'narration_stem':loud(N),'music_stem':loud(M),'effects_stem':loud(X),'final_mix':loud(V)}
checks={
 '1920x1080':(vs['width'],vs['height'])==(1920,1080),
 '24_fps':vs.get('avg_frame_rate')=='24/1' and vs.get('r_frame_rate')=='24/1',
 '239_frames':int(vs.get('nb_frames',0))==239,
 'h264':vs.get('codec_name')=='h264','aac':aus.get('codec_name')=='aac',
 'audio_near_narration_window':abs(float(aus.get('duration',0))-9.952653)<.03,
 'mix_near_minus17_lufs':loudness['final_mix']['integrated_lufs'] is not None and abs(loudness['final_mix']['integrated_lufs']+17)<1,
 'true_peak_at_or_below_minus1':loudness['final_mix']['true_peak_dbfs'] is not None and loudness['final_mix']['true_peak_dbfs']<=-1,
 'video_contiguous':vp['gaps_over_1ms']==0,'audio_contiguous':ap['gaps_over_1ms']==0,
 'full_decode':dec.returncode==0 and not dec.stderr.strip(),
 'original_narration_hash_unchanged':hashes['source_narration_sha256']=='0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0',
 'narration_stem_is_direct_decode':sourcepcm==stempcm,
 'original_yca_logo_exact':logoemb==hashes['original_logo_sha256']}
if not all(checks.values()):raise RuntimeError('QC failed: '+', '.join(k for k,v in checks.items() if not v))
data={'ffprobe_version':ub('ffprobe','-version').stdout.splitlines()[0],'candidate':str(V.relative_to(U)),'streams':{'video':vs,'audio':aus},'packet_continuity':{'video':vp,'audio':ap},'checks':checks,'hashes':hashes,'loudness':loudness,'full_decode_stderr':dec.stderr}
J.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data,indent=2))
