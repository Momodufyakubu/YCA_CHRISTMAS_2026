#!/usr/bin/env python3
"""Ubuntu FFprobe/FFmpeg verification and review reports for isolated Scene 01 v6."""
import base64,hashlib,json,re,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]; U=Path('/mnt/sdcard/YCA_CHRISTMAS_2026')
V=U/'exports/mp4/scene_01_intro_v6_candidate.mp4'; SRC=U/'audio/narration/sc_01.mp3'; A=U/'audio/scene_01_v6'
N=A/'scene_01_narration_v6.wav'; M=A/'scene_01_music_v6_clear.wav'; S=A/'scene_01_sfx_v6.wav'
DOC=U/'audio/YCA_CHRISTMAS_2026_audio_sync/docs'; PRE=U/'exports/previews'
FILES=[V,N,M,S,U/'exports/mp4/scene_01_intro_v4.mp4',U/'exports/mp4/scene_01_intro_v5_candidate.mp4']
for p in FILES:
 if not p.exists(): raise SystemExit(f'Missing required artifact: {p}')
def ub(*args,check=True):
 p=subprocess.run(['proot-distro','login','ubuntu','--',*map(str,args)],capture_output=True,text=True)
 if check and p.returncode: raise RuntimeError(f'{args[0]} failed: {p.stderr[-2000:]}')
 return p
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def probe(p,packets=False,sel=None):
 q=['ffprobe','-v','error','-print_format','json','-show_format','-show_streams']
 if packets:
  q+=['-show_packets']
  if sel:q+=['-select_streams',sel]
  q+=['-show_entries','packet=pts_time,dts_time,duration_time']
 q.append(str(p));return json.loads(ub(*q).stdout)
def loud(p):
 z=ub('ffmpeg','-hide_banner','-nostats','-nostdin','-i',p,'-filter_complex','ebur128=peak=true','-f','null','-',check=False)
 if z.returncode:raise RuntimeError(z.stderr[-2000:])
 i=re.search(r'Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS',z.stderr)
 l=re.findall(r'\bLRA:\s+([0-9.]+) LU',z.stderr);t=re.search(r'True peak:\s+Peak:\s+(-?[0-9.]+) dBFS',z.stderr)
 return {'integrated_lufs':float(i.group(1)) if i else None,'lra_lu':float(l[-1]) if l else None,'true_peak_dbfs':float(t.group(1)) if t else None}
def continuity(packets):
 p=sorted(packets,key=lambda x:float(x.get('dts_time') or x.get('pts_time') or 0));g=[]
 for x,y in zip(p,p[1:]):
  end=float(x.get('dts_time') or x.get('pts_time') or 0)+float(x.get('duration_time') or 0);gap=float(y.get('dts_time') or y.get('pts_time') or 0)-end
  if gap>.001:g.append(gap)
 return {'packets':len(p),'gaps_over_1ms':len(g),'max_gap_s':max(g,default=0)}
def pcmhash(p):
 r=ub('ffmpeg','-v','error','-nostdin','-i',p,'-map','0:a:0','-c:a','pcm_s24le','-f','hash','-hash','sha256','-')
 m=re.search(r'SHA256=([0-9a-f]{64})',r.stdout);return m.group(1) if m else None
meta=probe(V);v=next(x for x in meta['streams'] if x['codec_type']=='video');a=next(x for x in meta['streams'] if x['codec_type']=='audio')
vc=continuity(probe(V,True,'v:0')['packets']);ac=continuity(probe(V,True,'a:0')['packets'])
dec=ub('ffmpeg','-v','error','-nostdin','-i',V,'-f','null','-',check=False)
voice=loud(SRC);voice_stem=loud(N);music=loud(M);fx=loud(S);mix=loud(V);v4=loud(U/'exports/mp4/scene_01_intro_v4.mp4');v5mix=loud(U/'exports/mp4/scene_01_intro_v5_candidate.mp4');v5music=loud(U/'audio/scene_01_v5/scene_01_music_v5.wav')
source_pcm=pcmhash(SRC);stem_pcm=pcmhash(N)
logo=R/'assets/logo/yca_logo.png';svg=(R/'scenes/scene_01_intro/source/logo_medallion.svg').read_text();emb=re.search(r'data:image/png;base64,([^\"]+)',svg)
embedsha=hashlib.sha256(base64.b64decode(emb.group(1))).hexdigest() if emb else None
hashes={'narration':sha(R/'audio/narration/sc_01.mp3'),'v1':sha(R/'exports/mp4/scene_01_intro.mp4'),'v2':sha(R/'exports/mp4/scene_01_intro_v2.mp4'),'v3':sha(R/'exports/mp4/scene_01_intro_v3.mp4'),'v4':sha(R/'exports/mp4/scene_01_intro_v4.mp4'),'logo':sha(logo)}
checks={'1920x1080':(v['width'],v['height'])==(1920,1080),'24_fps':v.get('avg_frame_rate')=='24/1' and v.get('r_frame_rate')=='24/1','239_frames':int(v.get('nb_frames',0))==239,'h264':v['codec_name']=='h264','aac':a['codec_name']=='aac','narration_duration_window':abs(float(a['duration'])-9.952653)<.020,'mix_near_minus16_lufs':mix['integrated_lufs'] is not None and abs(mix['integrated_lufs']+16)<=1.0,'true_peak_below_minus1_dbfs':mix['true_peak_dbfs'] is not None and mix['true_peak_dbfs']<=-1,'video_contiguous':vc['gaps_over_1ms']==0,'audio_contiguous':ac['gaps_over_1ms']==0,'full_decode':dec.returncode==0 and not dec.stderr.strip(),'original_mp3_unchanged':hashes['narration']=='0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0','narration_pcm_is_direct_decode':source_pcm==stem_pcm,'logo_exactly_preserved':embedsha==hashes['logo'],'original_exports_present':all((R/f'exports/mp4/scene_01_intro{suffix}.mp4').exists() for suffix in ('','_v2','_v3','_v4'))}
if not all(checks.values()):raise RuntimeError('QC failed: '+', '.join(k for k,val in checks.items() if not val))
data={'ffprobe':ub('ffprobe','-version').stdout.splitlines()[0],'video':str(V.relative_to(U)),'streams':{'video':v,'audio':a},'packet_continuity':{'video':vc,'audio':ac},'checks':checks,'sha256':hashes,'embedded_logo_sha256':embedsha,'narration_pcm_sha256':source_pcm,'stem_pcm_sha256':stem_pcm,'loudness':{'original_narration':voice,'narration_stem':voice_stem,'music_stem':music,'effects_stem':fx,'v4_mix':v4,'v5_mix':v5mix,'v5_music_stem':v5music,'v6_mix':mix},'full_decode_stderr':dec.stderr}
(U/'logs/scene_01_v6_ffprobe.json').write_text(json.dumps(data,indent=2)+'\n')
wave=PRE/'scene_01_v6_audio_waveform.png'
ub('ffmpeg','-hide_banner','-v','error','-nostdin','-y','-i',V,'-filter_complex','[0:a]showwavespic=s=1920x360:colors=0xe2be72|0x6b92d0:scale=sqrt:draw=full[w]','-map','[w]','-frames:v','1',wave)
tech=DOC/'SCENE_01_V6_TECHNICAL_RENDER_REPORT.md';analysis=A/'SCENE_01_V6_AUDIO_MIX_ANALYSIS.md';review=DOC/'SCENE_01_V6_REVIEW_NOTE.md'
tech.write_text(f'''# Scene 01 V6 Technical Render Report\n\n**Candidate:** `exports/mp4/scene_01_intro_v6_candidate.mp4` — review only.\n**Verification:** {data['ffprobe']}\n\n## Picture\n\n- 1920×1080, 24 fps, H.264 High, 239 frames. Picture duration {float(v['duration']):.6f}s.\n- V6 retains the existing YCA composition and original logo. Santa’s enlarged sleigh now makes a slower panoramic traverse spanning nearly the full 9.95-second scene, with layered gold motion trails and stronger dimensional detailing. Hanging ornaments use larger shaded forms and metal caps; gifts use dimensional front, side and top planes, satin ribbons and shadows. V4 and all earlier exports remain present.\n- Contact sheet: `exports/previews/scene_01_v6_contact_sheet.jpg`; visual comparison: `exports/previews/scene_01_v5_v6_ab_comparison.jpg`.\n\n## Audio\n\n- AAC stereo at {a['sample_rate']} Hz. Stream duration {float(a['duration']):.6f}s against the 9.952653s source MP3 window; no speed change or narration edit. Original MP3 SHA-256: `{hashes['narration']}`; direct decoded PCM matches the separate narration stem.\n- Stems: `audio/scene_01_v6/scene_01_narration_v6.wav`, `scene_01_music_v6_clear.wav`, `scene_01_sfx_v6.wav` (24-bit PCM, 44.1 kHz stereo).\n- EBU R128, music {music['integrated_lufs']} LUFS / {music['true_peak_dbfs']} dBFS peak; V5 music {v5music['integrated_lufs']} LUFS. V6 uses a single piano lead on the familiar “We Wish You a Merry Christmas” refrain, a lower piano pulse, sustained string triads, celesta responses in phrase gaps, and separated, restrained bells and sleigh bells. This keeps the instrumental roles distinct. Narration-keyed sidechain compression (ratio 4.3, 20ms attack, 380ms release). Final mix {mix['integrated_lufs']} LUFS, {mix['true_peak_dbfs']} dBFS true peak.\n- Waveform: `exports/previews/scene_01_v6_audio_waveform.png`.\n\n## Verification\n\n- All automated checks passed: {', '.join(k for k,val in checks.items() if val)}.\n- Video packets: {vc['packets']}, gaps >1ms: {vc['gaps_over_1ms']}; audio packets: {ac['packets']}, gaps >1ms: {ac['gaps_over_1ms']}. Full FFmpeg decode had no errors.\n- This runtime cannot audibly play/perceive audio; complete human playback review remains necessary for music clarity and speech balance.\n''')
analysis.write_text(f'''# Scene 01 V6 Audio Mix Analysis\n\n| Item | Integrated | True peak |\n|---|---:|---:|\n| Original narration | {voice['integrated_lufs']} LUFS | {voice['true_peak_dbfs']} dBFS |\n| V6 narration stem | {voice_stem['integrated_lufs']} LUFS | {voice_stem['true_peak_dbfs']} dBFS |\n| V4 music stem | {loud(U/'audio/scene_01_v4/scene_01_music_v4.wav')['integrated_lufs']} LUFS | {loud(U/'audio/scene_01_v4/scene_01_music_v4.wav')['true_peak_dbfs']} dBFS |
| V5 music stem | {v5music['integrated_lufs']} LUFS | {v5music['true_peak_dbfs']} dBFS |
| V5 final mix | {v5mix['integrated_lufs']} LUFS | {v5mix['true_peak_dbfs']} dBFS |\n| V6 music stem | {music['integrated_lufs']} LUFS | {music['true_peak_dbfs']} dBFS |\n| V6 effects stem | {fx['integrated_lufs']} LUFS | {fx['true_peak_dbfs']} dBFS |\n| V4 mix | {v4['integrated_lufs']} LUFS | {v4['true_peak_dbfs']} dBFS |\n| V6 mix | {mix['integrated_lufs']} LUFS | {mix['true_peak_dbfs']} dBFS |\n\nThe arrangement uses one familiar carol melody carried by piano; strings sustain the chord progression without doubling the tune; low piano notes provide a gentle pulse; celesta answers between phrases; bell/chime accents and sleigh-bell shimmer are restricted to the separate effects stem. Voice-keyed ducking and measured normalization preserve narration headroom. A human listening check is still needed. Waveform: `exports/previews/scene_01_v6_audio_waveform.png`.\n''')
review.write_text('''# Scene 01 V6 Review Note\n\nV6 responds with a familiar, clearly arranged “We Wish You a Merry Christmas” piano lead. A low piano pulse and sustained string triads support it; celesta answers in the phrase gaps; restrained bells, sleigh-bell shimmer, winter ambience and transition accents remain in separate effects. The sleigh is enlarged and makes a slow panoramic sweep across nearly the whole scene with layered gold trails; ornaments and gifts have larger, layered 2D/2.5D shading and highlights. Navy-and-gold identity, title hierarchy, breathing star, original YCA logo and narration recording are retained.\n\nReview: `exports/mp4/scene_01_intro_v6_candidate.mp4`, `exports/previews/scene_01_v6_contact_sheet.jpg`, `exports/previews/scene_01_v5_v6_ab_comparison.jpg`, and `exports/previews/scene_01_v6_audio_waveform.png`.\n\nV6 is a review candidate pending client approval. Automated technical QC passed. Human audio playback review remains outstanding in this runtime. Scenes 2–5 and full-video assembly have not started.\n''')
status=U/'PRODUCTION_STATUS.md'
with status.open('a') as f:f.write(f'''\n## Scene 01 v6 — client review candidate ({__import__('datetime').date.today()})\n\n- Separate V6 MP4 encoded and technically verified at 1920×1080, 24 fps, H.264/AAC; narration MP3 remains byte-for-byte unchanged.\n- V6 features a more prominent sleigh pass, larger shaded baubles and 2.5D gifts, plus a clearer, louder melodic bed under stronger voice-keyed ducking.\n- Mix measured {mix['integrated_lufs']} LUFS and {mix['true_peak_dbfs']} dBFS true peak. Separate stems and waveform retained.\n- Reports: `audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_01_V6_TECHNICAL_RENDER_REPORT.md`, `audio/scene_01_v6/SCENE_01_V6_AUDIO_MIX_ANALYSIS.md`, `audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_01_V6_REVIEW_NOTE.md`.\n- Approval pending. Human listening review is outstanding; no Scenes 2–5 or full-video assembly started.\n''')
print(json.dumps({'checks':checks,'loudness':data['loudness'],'duration':{'video':v['duration'],'audio':a['duration']},'reports':[str(x.relative_to(U)) for x in (tech,analysis,review,wave)],'json':'logs/scene_01_v6_ffprobe.json'},indent=2))
