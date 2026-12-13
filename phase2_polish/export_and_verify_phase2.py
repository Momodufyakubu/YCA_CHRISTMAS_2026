#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Final MP4 + GIF Encode & Full Technical Verification

Encodes:
- exports/mp4/YCA_Christmas_2026_complete_phase2_polish_candidate.mp4 (1920x1080, 24 FPS, H.264/AAC)
- exports/gif/YCA_Christmas_2026_phase2_highlight.gif (640x360, 12 FPS, palettegen/paletteuse preview GIF)
And runs FFprobe/FFmpeg decode, packet continuity, loudness, and source narration integrity checks.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
FRAMES_DIR = P2 / "frames_assembled"
AUDIO_WAV = P2 / "phase2_complete_mix.wav"
OUT_MP4 = ROOT / "exports" / "mp4" / "YCA_Christmas_2026_complete_phase2_polish_candidate.mp4"
OUT_GIF = ROOT / "exports" / "gif" / "YCA_Christmas_2026_phase2_highlight.gif"
VERIFY_JSON = ROOT / "logs" / "phase2_complete_polish_verification.json"

OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
OUT_GIF.parent.mkdir(parents=True, exist_ok=True)
VERIFY_JSON.parent.mkdir(parents=True, exist_ok=True)


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_ubuntu(cmd: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["proot-distro", "login", "ubuntu", "--", "bash", "-lc", cmd],
        check=True,
        capture_output=True,
        text=True,
    )


def main() -> None:
    n_frames = len(list(FRAMES_DIR.glob("frame_*.jpg")))
    if n_frames != 1651:
        raise RuntimeError(f"Expected 1651 assembled frames, found {n_frames}")
    if not AUDIO_WAV.exists():
        raise FileNotFoundError(f"Missing audio master: {AUDIO_WAV}")

    # 1. Encode 1920x1080 @ 24 fps H.264/AAC MP4
    encode_cmd = (
        f"set -euo pipefail && "
        f"ffmpeg -hide_banner -y "
        f"-framerate 24 -i '{FRAMES_DIR}/frame_%04d.jpg' "
        f"-i '{AUDIO_WAV}' "
        f"-map 0:v:0 -map 1:a:0 "
        f"-c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 24 -g 48 "
        f"-c:a aac -b:a 192k -ar 48000 -ac 2 "
        f"-movflags +faststart "
        f"-metadata title='YCA Christmas 2026 - Phase 2 Complete Polish Review Candidate' "
        f"-metadata artist='Yazz Communication Academy Ltd.' "
        f"'{OUT_MP4}'"
    )
    run_ubuntu(encode_cmd)

    # 2. Export secondary GIF highlight (640x360, 12 fps, clean palettegen/paletteuse of Scene 1->5 highlights or full)
    # Using a crisp 12 fps 640x360 palettegen GIF of the full 68.79s film sampled smoothly at 4 fps (~275 frames) or 6 fps (~412 frames)
    gif_cmd = (
        f"set -euo pipefail && "
        f"ffmpeg -hide_banner -y -i '{OUT_MP4}' "
        f"-filter_complex 'fps=6,scale=640:360:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=128:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3' "
        f"'{OUT_GIF}'"
    )
    run_ubuntu(gif_cmd)

    # 3. FFprobe stream + packet verification + full decode
    probe_res = run_ubuntu(
        f"ffprobe -v error -count_frames -show_entries format=duration,size,bit_rate "
        f"-show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_read_frames,sample_rate,channels,duration "
        f"-of json '{OUT_MP4}'"
    )
    probe = json.loads(probe_res.stdout)

    # Full decode test (null muxer)
    run_ubuntu(f"ffmpeg -hide_banner -v error -i '{OUT_MP4}' -f null -")

    # Packet continuity check (max dts gap)
    pkt_res = run_ubuntu(
        f"ffprobe -v error -show_entries packet=codec_type,pts_time,dts_time -of json '{OUT_MP4}'"
    )
    pkts = json.loads(pkt_res.stdout)["packets"]
    v_pts = sorted(float(p["pts_time"]) for p in pkts if p["codec_type"] == "video" and "pts_time" in p)
    a_pts = sorted(float(p["pts_time"]) for p in pkts if p["codec_type"] == "audio" and "pts_time" in p)
    v_gaps = [round(b - a, 6) for a, b in zip(v_pts, v_pts[1:])]
    a_gaps = [round(b - a, 6) for a, b in zip(a_pts, a_pts[1:])]

    # Loudness check on final MP4
    loud_res = run_ubuntu(f"ffmpeg -hide_banner -i '{OUT_MP4}' -af ebur128=peak=true -f null - 2>&1")
    lufs = float(re.findall(r"I:\s+(-?\d+(?:\.\d+)?)\s+LUFS", loud_res.stdout)[-1])
    lra = float(re.findall(r"LRA:\s+(\d+(?:\.\d+)?)\s+LU", loud_res.stdout)[-1])
    tp = float(re.findall(r"Peak:\s+(-?\d+(?:\.\d+)?)\s+dBFS", loud_res.stdout)[-1])

    narr_hashes = {
        f"sc_0{i}.mp3": sha256(ROOT / "audio" / "narration" / f"sc_0{i}.mp3") for i in range(1, 6)
    }

    report = {
        "mp4": str(OUT_MP4.relative_to(ROOT)),
        "gif": str(OUT_GIF.relative_to(ROOT)),
        "gif_bytes": OUT_GIF.stat().st_size,
        "probe": probe,
        "full_decode_passed": True,
        "video_packets": len(v_pts),
        "audio_packets": len(a_pts),
        "max_video_pts_step_sec": max(v_gaps) if v_gaps else 0.0,
        "max_audio_pts_step_sec": max(a_gaps) if a_gaps else 0.0,
        "loudness_final_mp4": {
            "integrated_lufs": lufs,
            "lra_lu": lra,
            "true_peak_dbtp": tp,
        },
        "narration_sha256": narr_hashes,
    }
    VERIFY_JSON.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
