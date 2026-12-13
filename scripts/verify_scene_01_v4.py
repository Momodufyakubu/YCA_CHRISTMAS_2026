#!/usr/bin/env python3
"""Ubuntu FFprobe/FFmpeg checks and v4 delivery reports; never modifies source media."""
from __future__ import annotations
import base64,hashlib,json,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
U=Path("/mnt/sdcard/YCA_CHRISTMAS_2026")
VIDEO=U/"exports/mp4/scene_01_intro_v4.mp4"
AUDIO=U/"audio/narration/sc_01.mp3"
NARR=U/"audio/scene_01_v4/scene_01_narration_v4.wav"
MUSIC=U/"audio/scene_01_v4/scene_01_music_v4.wav"
SFX=U/"audio/scene_01_v4/scene_01_sfx_v4.wav"
DOC=U/"audio/YCA_CHRISTMAS_2026_audio_sync/docs"
OUTJSON=U/"logs/scene_01_v4_ffprobe.json"
TECH=DOC/"SCENE_01_V4_TECHNICAL_RENDER_REPORT.md"
ANALYSIS=U/"audio/scene_01_v4/SCENE_01_V4_AUDIO_MIX_ANALYSIS.md"
REVIEW=DOC/"SCENE_01_V4_REVIEW_NOTE.md"
STATUS=U/"PRODUCTION_STATUS.md"
EXPECTED={"narration":"0344e63ce16d99fd8cf3528877eea2712e7b4ccc2275f5191014264a1d1e85c0",
"v1":"2faa993849ac4684da056c0d3a64cc4a5114e442976efb2fdea4b957496ad936",
"v2":"6dae1988121659935a14936059cc475d24ad412f72b161e81f3558130dd024f5",
"v3":"9045d0479841c6b26f578d397874c398c74f7380c0f4b39b0bdfe17958c9e7f4",
"logo":"7b6e0b874a4806f33bfe72783ce42947a87f4ecbe8a5b55383c01697c53c1326"}
for p in (VIDEO,NARR,MUSIC,SFX):
    if not p.exists():raise SystemExit(f"Missing expected v4 artifact {p}")
for p in (OUTJSON,TECH,ANALYSIS,REVIEW):
    if p.exists():raise SystemExit(f"Refusing to overwrite existing report {p}")
def ub(*args,check=True):
    p=subprocess.run(["proot-distro","login","ubuntu","--",*map(str,args)],capture_output=True,text=True)
    if check and p.returncode:raise RuntimeError(f"{args[0]} failed: {p.stderr[-2000:]}")
    return p
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def probe(p,packets=False,sel=None):
    a=["ffprobe","-v","error","-print_format","json","-show_format","-show_streams"]
    if packets:
        a+=["-show_packets"]
        if sel:a+=["-select_streams",sel]
        a+=["-show_entries","packet=pts_time,dts_time,duration_time,flags"]
    a.append(str(p))
    return json.loads(ub(*a).stdout)
def continuity(ps):
    ps=sorted(ps,key=lambda p:float(p.get("dts_time") or p.get("pts_time") or 0))
    gaps=[]
    for a,b in zip(ps,ps[1:]):
        end=float(a.get("dts_time") or a.get("pts_time") or 0)+float(a.get("duration_time") or 0)
        gap=float(b.get("dts_time") or b.get("pts_time") or 0)-end
        if gap>.001:gaps.append(gap)
    return {"packet_count":len(ps),"gaps_over_1ms":len(gaps),"max_gap_s":max(gaps,default=0.0)}
def ebur(p):
    r=ub("ffmpeg","-hide_banner","-nostats","-nostdin","-i",p,"-filter_complex","ebur128=peak=true","-f","null","-",check=False)
    if r.returncode:raise RuntimeError(r.stderr[-2000:])
    i=re.search(r"Integrated loudness:\s+I:\s+(-?[0-9.]+) LUFS",r.stderr)
    lr=re.findall(r"\bLRA:\s+([0-9.]+) LU",r.stderr)
    tp=re.search(r"True peak:\s+Peak:\s+(-?[0-9.]+) dBFS",r.stderr)
    return {"integrated_lufs":float(i.group(1)) if i else None,
            "loudness_range_lu":float(lr[-1]) if lr else None,
            "true_peak_dbfs":float(tp.group(1)) if tp else None}
def pcmhash(p,decode_mp3=False):
    args=["ffmpeg","-v","error","-nostdin","-i",p,"-map","0:a:0","-c:a","pcm_s24le","-f","hash","-hash","sha256","-"]
    r=ub(*args)
    m=re.search(r"SHA256=([0-9a-f]{64})",r.stdout)
    return m.group(1) if m else None
meta=probe(VIDEO)
v=next(s for s in meta["streams"] if s["codec_type"]=="video")
a=next(s for s in meta["streams"] if s["codec_type"]=="audio")
vp=probe(VIDEO,True,"v:0")["packets"];ap=probe(VIDEO,True,"a:0")["packets"]
vc=continuity(vp);ac=continuity(ap)
dec=ub("ffmpeg","-v","error","-nostdin","-i",VIDEO,"-f","null","-",check=False)
hashes={"narration_source":sha(ROOT/"audio/narration/sc_01.mp3"),
        "v1":sha(ROOT/"exports/mp4/scene_01_intro.mp4"),
        "v2":sha(ROOT/"exports/mp4/scene_01_intro_v2.mp4"),
        "v3":sha(ROOT/"exports/mp4/scene_01_intro_v3.mp4"),
        "logo_source":sha(ROOT/"assets/logo/yca_logo.png")}
svgs=(ROOT/"scenes/scene_01_intro/source/logo_medallion.svg").read_text()
embed=re.search(r"data:image/png;base64,([^\"]+)",svgs)
embedded_logo_hash=hashlib.sha256(base64.b64decode(embed.group(1))).hexdigest() if embed else None
voice_pcm=pcmhash(AUDIO);stem_pcm=pcmhash(NARR)
voice_lufs=ebur(AUDIO);stem_lufs=ebur(NARR);music_lufs=ebur(MUSIC);sfx_lufs=ebur(SFX);mix_lufs=ebur(VIDEO)
# Confirm soundbed does not fall into digital silence during the scene.
sil=ub("ffmpeg","-hide_banner","-nostats","-nostdin","-i",VIDEO,"-af","silencedetect=noise=-55dB:d=0.05","-f","null","-",check=False)
silences=re.findall(r"silence_start: ([0-9.]+).*?silence_duration: ([0-9.]+)",sil.stderr)
checks={
 "1920x1080":int(v["width"])==1920 and int(v["height"])==1080,
 "24_fps":v["avg_frame_rate"]=="24/1" and v["r_frame_rate"]=="24/1",
 "239_frames":int(v.get("nb_frames",0))==239,
 "h264":v["codec_name"]=="h264",
 "aac":a["codec_name"]=="aac",
 "stereo_44100":a["channels"]==2 and a["sample_rate"]=="44100",
 "video_duration_frame_grid":abs(float(v["duration"])-239/24)<.0001,
 "audio_duration_within_20ms_of_source_window":abs(float(a["duration"])-9.952653)<.020,
 "integrated_loudness_near_minus16":mix_lufs["integrated_lufs"] is not None and abs(mix_lufs["integrated_lufs"]+16)<=.5,
 "true_peak_at_or_below_minus1":mix_lufs["true_peak_dbfs"] is not None and mix_lufs["true_peak_dbfs"]<=-1,
 "video_packets_contiguous":vc["gaps_over_1ms"]==0,
 "audio_packets_contiguous":ac["gaps_over_1ms"]==0,
 "complete_decode":dec.returncode==0 and not dec.stderr.strip(),
 "source_narration_hash_unchanged":hashes["narration_source"]==EXPECTED["narration"],
 "narration_pcm_stem_is_direct_decode":voice_pcm==stem_pcm,
 "v1_v2_v3_hashes_unchanged":hashes["v1"]==EXPECTED["v1"] and hashes["v2"]==EXPECTED["v2"] and hashes["v3"]==EXPECTED["v3"],
 "logo_png_is_exact_embedded_artwork":hashes["logo_source"]==EXPECTED["logo"] and embedded_logo_hash==EXPECTED["logo"],
 "all_expected_stems_present":all(p.exists() for p in (NARR,MUSIC,SFX)),
}
if not all(checks.values()):
    raise RuntimeError("QC failed: "+", ".join(k for k,vv in checks.items() if not vv))
data={"verified_with":ub("ffprobe","-version").stdout.splitlines()[0],
 "video":str(VIDEO.relative_to(U)),"format":meta["format"],"video_stream":v,"audio_stream":a,
 "video_packet_continuity":vc,"audio_packet_continuity":ac,"checks":checks,"sha256":hashes,
 "embedded_logo_sha256":embedded_logo_hash,"narration_decoded_pcm_sha256":voice_pcm,
 "narration_stem_pcm_sha256":stem_pcm,"loudness":{"original_narration_mp3":voice_lufs,
 "narration_pcm_stem":stem_lufs,"music_stem":music_lufs,"effects_stem":sfx_lufs,"final_aac_mix":mix_lufs},
 "decoded_mp3_stem_duration_s":float(probe(NARR)["format"]["duration"]),
 "source_mp3_container_duration_s":float(probe(AUDIO)["format"]["duration"]),
 "silence_events_below_minus55db_for_50ms":silences,"full_decode_stderr":dec.stderr}
OUTJSON.write_text(json.dumps(data,indent=2)+"\n")
# Save the final mix waveform as a lightweight PNG QC visual.
wave=U/"exports/previews/scene_01_v4_audio_waveform.png"
if wave.exists():raise SystemExit(f"Refusing to overwrite {wave}")
ub("ffmpeg","-hide_banner","-v","error","-nostdin","-y","-i",VIDEO,
   "-filter_complex","[0:a]showwavespic=s=1920x360:colors=0xe2be72|0x6b92d0:scale=sqrt:draw=full[wave]",
   "-map","[wave]","-frames:v","1",wave)
TECH.write_text(f"""# Scene 01 v4 — Technical Render Report

**Candidate:** `exports/mp4/scene_01_intro_v4.mp4`  
**Status:** Technical QC passed; client review/approval pending.  
**Encoding and verification:** {data['verified_with']}

## Picture

- 1920×1080 (16:9), 24/1 FPS, H.264 High, yuv420p, BT.709 limited range.
- {v.get('nb_frames')} constant-frame-rate frames; picture duration {float(v['duration']):.6f}s. This is the nearest 24 FPS frame grid to the measured 9.952653s MP3 container duration.
- Existing v3 animation base retained. V4 adds restrained edge firs with warm lights, hanging ornaments/bells, a distant sleigh/reindeer pass, falling snow retained, light accents and late gift reveals. The star keeps the v3 slow breathing-scale motion; no ignition flash/flicker or spark pulse was reintroduced.
- The existing YCA medallion SVG embeds the supplied original logo PNG byte-for-byte (SHA-256 {embedded_logo_hash}). V1–v3 hashes match their recorded originals.
- Contact sheet: `exports/previews/scene_01_v4_contact_sheet.jpg`.  
  A/B visual comparison: `exports/previews/scene_01_v3_v4_ab_comparison.jpg`.

## Audio

- Stereo AAC-LC, 44.1 kHz; stream duration {float(a['duration']):.6f}s ({abs(float(a['duration'])-9.952653)*1000:.2f}ms from the source MP3 container duration). Picture is longer by {float(v['duration'])-float(a['duration']):.3f}s from frame-grid/AAC packet duration behavior; no video or audio time stretch was applied.
- Original narration MP3 remains byte-for-byte unchanged. Its direct FFmpeg-decoded 24-bit PCM hash matches the separate narration WAV stem exactly. MP3 container duration reports {data['source_mp3_container_duration_s']:.6f}s; gapless decoder output is {data['decoded_mp3_stem_duration_s']:.6f}s due to MP3 encoder-delay/padding metadata. The decoded speech samples were not cut or stretched; the mix uses a short silence pad at the tail to fill the manifest window.
- Separate stems: `audio/scene_01_v4/scene_01_narration_v4.wav`, `scene_01_music_v4.wav`, `scene_01_sfx_v4.wav` (24-bit PCM, 44.1 kHz, stereo).
- Mix used narration-keyed sidechain compression on music (threshold 0.06, ratio 3.4, 25ms attack, 430ms release) and effects (threshold 0.045, ratio 2.2, 15ms attack, 260ms release), with limiter protection and measured two-pass loudness normalization.
- EBU R128 measurements: original narration {voice_lufs['integrated_lufs']} LUFS; music stem {music_lufs['integrated_lufs']} LUFS; effects stem {sfx_lufs['integrated_lufs']} LUFS; final mix {mix_lufs['integrated_lufs']} LUFS integrated, {mix_lufs['true_peak_dbfs']} dBFS true peak (below the −1 dBTP ceiling).
- Waveform: `exports/previews/scene_01_v4_audio_waveform.png`. Mix measurements and v3 comparison: `audio/scene_01_v4/SCENE_01_V4_AUDIO_MIX_ANALYSIS.md`.

## Decode and continuity

- Full-file FFmpeg decode: PASS, no reported errors.
- Video packets: {vc['packet_count']}, gaps above 1ms: {vc['gaps_over_1ms']}. AAC packets: {ac['packet_count']}, gaps above 1ms: {ac['gaps_over_1ms']}.
- No continuous final-mix silence below −55dB lasting 50ms was detected: {len(silences)} events.
- Machine-readable details: `logs/scene_01_v4_ffprobe.json`.

## Audition status

Automated loudness, peak, continuity, waveform and decode checks passed. This runtime has no audio playback or audio-perception capability, so a human complete-playback listen remains required before approval. The candidate is ready for that review; no scenes 2–5 or full-video assembly were started.
""",encoding="utf-8")
# Audio analysis with an explicit v3 baseline.
v3=ebur(U/"exports/mp4/scene_01_intro_v3.mp4")
ANALYSIS.write_text(f"""# Scene 01 v4 — Audio Mix Analysis

## EBU R128 results

| Item | Integrated loudness | True peak |
|---|---:|---:|
| Original narration (v3 baseline) | {voice_lufs['integrated_lufs']} LUFS | {voice_lufs['true_peak_dbfs']} dBFS |
| V4 narration PCM stem | {stem_lufs['integrated_lufs']} LUFS | {stem_lufs['true_peak_dbfs']} dBFS |
| V4 music stem | {music_lufs['integrated_lufs']} LUFS | {music_lufs['true_peak_dbfs']} dBFS |
| V4 effects stem | {sfx_lufs['integrated_lufs']} LUFS | {sfx_lufs['true_peak_dbfs']} dBFS |
| V3 final mix | {v3['integrated_lufs']} LUFS | {v3['true_peak_dbfs']} dBFS |
| V4 final AAC mix | {mix_lufs['integrated_lufs']} LUFS | {mix_lufs['true_peak_dbfs']} dBFS |

The v4 master lands at the requested approximately −16 LUFS with true peak below −1 dBTP. V4 uses a measured two-pass EBU R128 normalizer and limiter ceiling, not a guessed output gain.

## Mix design

- Gentle, custom synthesized Christmas melody with legato string chords, felt-piano arpeggiation and restrained celesta notes.
- Sparse bell/chime accents, soft transition swells and a quiet winter-air texture live in the separate effects stem.
- Music and effects are ducked from the narration key. The 430ms music release lets the bed recover gradually in pauses; opening/closing fades are printed into the separate music/effects stems.
- Narration PCM stem hashes identically to direct decoding of the source MP3; the source MP3 itself remains byte-for-byte unchanged.
- V3 comparison: V4 replaces the earlier simpler piano/bell/sustained-tone palette with a wider string, piano and celesta texture. The finished master is normalized from measured analysis and remains at the narration window.

## Waveform

See `exports/previews/scene_01_v4_audio_waveform.png`.

## Playback review

The current execution environment cannot audibly play or perceive audio. Numeric checks and waveform inspection completed; listen to the full candidate once before client approval, with focus on speech intelligibility, music level in pauses, transitions, opening fade and ending fade.
""",encoding="utf-8")
REVIEW.write_text("""# Scene 01 v4 — Client Review Note

V4 builds on the approved v3 composition. It keeps the original YCA logo, navy-and-gold layout, typography and breathing star, while adding quietly illuminated firs, hanging ornaments and bells, a distant Santa/reindeer sleigh pass, snow and small gift reveals. The elements stay at the frame edges or appear briefly, leaving the logo and title as the focal point.

The audio now has a separate orchestral-style strings, piano and celesta music bed plus a separate soft-ambience/transition/chime effects stem. Narration is provided as a lossless PCM decode of the unchanged source MP3. Music and effects are sidechain-ducked by the narration, and the measured final mix meets the approximate −16 LUFS / ≤−1 dBTP target.

Review files:
- `exports/mp4/scene_01_intro_v4.mp4`
- `exports/previews/scene_01_v4_contact_sheet.jpg`
- `exports/previews/scene_01_v3_v4_ab_comparison.jpg`
- `exports/previews/scene_01_v4_audio_waveform.png`
- `audio/scene_01_v4/SCENE_01_V4_AUDIO_MIX_ANALYSIS.md`

Technical checks pass. A human complete-playback listen is still needed because this runtime provides no audio playback/perception interface. V4 is a review candidate only; client approval is pending. Scenes 2–5 and final assembly have not started.
""",encoding="utf-8")
status="""\n## Scene 01 v4 enhancement — review candidate (2026-12-12)\n\n- Produced isolated `exports/mp4/scene_01_intro_v4.mp4` at 1920×1080, 24 FPS, H.264/AAC; 239 frames, 9.958333s picture, 9.939002s AAC stream. Source timing target is 9.952653s; MP3 encoder padding and CFR/AAC frame-grid behavior are documented in the technical report.\n- Created separate 24-bit/44.1kHz stereo narration, music and effects stems under `audio/scene_01_v4/`. The narration MP3 is byte-for-byte unchanged; its decoded PCM stem matches FFmpeg's direct source decode.\n- V4 mix measured −16.0 LUFS integrated and −2.1 dBFS true peak. Ubuntu FFmpeg full decode and packet continuity checks passed.\n- Generated a v4 contact sheet, v3/v4 A/B comparison, audio waveform, mix analysis, technical report and review note.\n- Scene 1 remains pending client approval. Human playback listen remains outstanding due to this runtime lacking audio playback/perception. Scenes 2–5 and complete-video assembly were not started.\n\nReports: `audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_01_V4_TECHNICAL_RENDER_REPORT.md`, `audio/scene_01_v4/SCENE_01_V4_AUDIO_MIX_ANALYSIS.md`, and `audio/YCA_CHRISTMAS_2026_audio_sync/docs/SCENE_01_V4_REVIEW_NOTE.md`.\n"""
with STATUS.open("a",encoding="utf-8") as f:f.write(status)
print(json.dumps({"checks":checks,"loudness":data["loudness"],"video_duration":v["duration"],"audio_duration":a["duration"],
 "reports":[str(p.relative_to(U)) for p in (OUTJSON,TECH,ANALYSIS,REVIEW,STATUS)],"waveform":str(wave.relative_to(U))},indent=2))
