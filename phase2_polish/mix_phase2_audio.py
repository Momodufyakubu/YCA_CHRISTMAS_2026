#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Audio Mix & QC

Combines:
1. Untouched original narration MP3s (sc_01.mp3 .. sc_05.mp3)
2. Phase 1 reconstructed 2/4 Joy to the World piano master
3. Phase 2 sparse G-major chimes/vibraphone & winter-air/ribbon SFX master

Produces 48 kHz / 24-bit stereo WAV + 320 kbps MP3 preview and verifies
loudness, true peak, silence gaps, and source narration integrity.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
P2 = ROOT / "phase2_polish"
NARR_DIR = ROOT / "audio" / "narration"
PIANO_MASTER = ROOT / "audio" / "phase1_christmas_melody_reconstruction" / "phase1_christmas_jazz_piano_master.wav"
SFX_MASTER = P2 / "phase2_sfx_master.wav"

OUT_WAV = P2 / "phase2_complete_mix.wav"
OUT_MP3 = P2 / "phase2_complete_mix_preview.mp3"
QC_JSON = P2 / "phase2_audio_qc.json"

TARGET_SEC = 68.791667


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


def parse_ebur128(stderr: str) -> dict[str, float]:
    def find(pattern: str) -> float:
        m = re.findall(pattern, stderr)
        return float(m[-1]) if m else float("nan")

    return {
        "integrated_lufs": find(r"I:\s+(-?\d+(?:\.\d+)?)\s+LUFS"),
        "lra_lu": find(r"LRA:\s+(\d+(?:\.\d+)?)\s+LU"),
        "true_peak_dbtp": find(r"Peak:\s+(-?\d+(?:\.\d+)?)\s+dBFS"),
    }


def main() -> None:
    narr_files = [NARR_DIR / f"sc_0{i}.mp3" for i in range(1, 6)]
    for p in [*narr_files, PIANO_MASTER, SFX_MASTER]:
        if not p.exists():
            raise FileNotFoundError(f"Missing required audio input: {p}")

    hashes_before = {p.name: sha256(p) for p in narr_files}

    inputs_args = " ".join(f"-i '{p}'" for p in [*narr_files, PIANO_MASTER, SFX_MASTER])
    filter_complex = (
        f"[0:a][1:a][2:a][3:a][4:a]concat=n=5:v=0:a=1,aresample=44100,apad,atrim=0:{TARGET_SEC:.6f},"
        f"volume=-4.5dB,asplit=3[vkey_m][vkey_s][voice];"
        f"[5:a]volume=-6.1dB[bed];"
        f"[bed][vkey_m]sidechaincompress=threshold=0.063:ratio=2.0:attack=60:release=650:makeup=1,volume=0.88[duck_m];"
        f"[6:a]volume=+1.5dB[sfx_in];"
        f"[sfx_in][vkey_s]sidechaincompress=threshold=0.080:ratio=1.6:attack=40:release=450:makeup=1[duck_s];"
        f"[duck_m][duck_s]amix=inputs=2:duration=first:normalize=0[bg];"
        f"[voice][bg]amix=inputs=2:duration=first:normalize=0,"
        f"alimiter=limit=0.78:attack=10:release=120,aresample=48000[mix]"
    )

    mix_cmd = (
        f"set -euo pipefail && "
        f"ffmpeg -hide_banner -y {inputs_args} "
        f"-filter_complex '{filter_complex}' "
        f"-map '[mix]' -ar 48000 -ac 2 -c:a pcm_s24le '{OUT_WAV}' && "
        f"ffmpeg -hide_banner -y -i '{OUT_WAV}' -c:a libmp3lame -b:a 320k -ar 48000 -ac 2 '{OUT_MP3}'"
    )
    run_ubuntu(mix_cmd)

    # Probe & measure QC
    probe_res = run_ubuntu(
        f"ffprobe -v error -show_entries format=duration,size "
        f"-show_entries stream=codec_name,sample_rate,channels,bits_per_raw_sample,nb_samples "
        f"-of json '{OUT_WAV}'"
    )
    probe_data = json.loads(probe_res.stdout)

    loud_res = run_ubuntu(f"ffmpeg -hide_banner -i '{OUT_WAV}' -af ebur128=peak=true -f null - 2>&1")
    loudness = parse_ebur128(loud_res.stdout)

    sil_res = run_ubuntu(
        f"ffmpeg -hide_banner -i '{OUT_WAV}' -af silencedetect=noise=-50dB:d=0.5 -f null - 2>&1"
    )
    silences = re.findall(r"silence_(?:start|end|duration):\s+([0-9.]+)", sil_res.stdout)

    astats_res = run_ubuntu(
        f"ffmpeg -hide_banner -i '{OUT_WAV}' -af astats=metadata=0 -f null - 2>&1"
    )
    dc_offsets = [float(x) for x in re.findall(r"DC offset:\s+(-?\d+(?:\.\d+)?)", astats_res.stdout)]
    nan_count = len(re.findall(r"\bnan\b|\binf\b", astats_res.stdout.lower()))

    hashes_after = {p.name: sha256(p) for p in narr_files}
    if hashes_before != hashes_after:
        raise RuntimeError("Source narration hash mismatch!")

    qc = {
        "output_wav": str(OUT_WAV.relative_to(ROOT)),
        "output_mp3": str(OUT_MP3.relative_to(ROOT)),
        "probe": probe_data,
        "loudness": loudness,
        "silence_events_gt_0_5s_below_minus50dB": silences,
        "dc_offsets": dc_offsets,
        "nan_inf_detected": nan_count > 0,
        "narration_sha256_preserved": True,
        "narration_sha256": hashes_after,
    }
    QC_JSON.write_text(json.dumps(qc, indent=2) + "\n")
    print(json.dumps(qc, indent=2))


if __name__ == "__main__":
    main()
