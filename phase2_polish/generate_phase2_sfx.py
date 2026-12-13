#!/usr/bin/env python3
"""
YCA Christmas 2026 — Phase 2 Sparse Organic Sound Effects Generator

Creates restrained, G-major-tuned acoustic chimes/vibraphone accents and
smooth filtered winter-air / Star-Path ribbon sweeps synchronized to the
exact scene timeline and Phase 1 music.

Outputs individual SFX stems in audio/sound_effects/ and a combined
68.791678 s 24-bit/44.1 kHz master stem in phase2_polish/.
"""
from __future__ import annotations

import math
import random
import struct
import subprocess
import wave
from pathlib import Path

ROOT = Path("/storage/emulated/0/YCA_CHRISTMAS_2026")
SFX_DIR = ROOT / "audio" / "sound_effects"
P2_DIR = ROOT / "phase2_polish"
SFX_DIR.mkdir(parents=True, exist_ok=True)
P2_DIR.mkdir(parents=True, exist_ok=True)

SR = 44100
TARGET_SEC = 68.791667
TOTAL_SAMPLES = round(TARGET_SEC * SR)  # 3,033,713 samples -> 68.791678 s
PPQ = 480
BPM = 120.0
TICKS_PER_SEC = PPQ * BPM / 60.0  # 960 ticks/sec


def vlq(n: int) -> bytes:
    n = int(n)
    b = [n & 127]
    while (n := n >> 7):
        b.insert(0, (n & 127) | 128)
    return bytes(b)


def pack_track(events: list[tuple[int, int, bytes]]) -> bytes:
    events.sort(key=lambda x: (x[0], x[1]))
    d = bytearray()
    last = 0
    for t, _, p in events:
        d += vlq(max(0, t - last)) + p
        last = t
    d += b"\x00\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(d)) + d


def midi_note(ch: int, pitch: int, start_sec: float, dur_sec: float, vel: int) -> list[tuple[int, int, bytes]]:
    on = max(0, round(start_sec * TICKS_PER_SEC))
    off = max(on + 1, round((start_sec + dur_sec) * TICKS_PER_SEC))
    return [
        (on, 3, bytes([0x90 | ch, pitch, max(1, min(127, vel))])),
        (off, 1, bytes([0x80 | ch, pitch, 0])),
    ]


def build_chimes_midi(mid_path: Path) -> None:
    tempo_us = round(60_000_000 / BPM)
    events: list[tuple[int, int, bytes]] = [
        (0, 0, b"\xff\x51\x03" + tempo_us.to_bytes(3, "big")),
        (0, 0, b"\xff\x58\x04\x04\x02\x18\x08"),
        # Ch 0: Celesta (000-008)
        (0, 1, b"\xc0\x08"),
        (0, 1, b"\xb0\x07\x68"),
        (0, 1, b"\xb0\x0a\x44"),
        (0, 1, b"\xb0\x5b\x50"),
        # Ch 1: Vibraphone (000-011)
        (0, 1, b"\xc1\x0b"),
        (0, 1, b"\xb1\x07\x64"),
        (0, 1, b"\xb1\x0a\x3c"),
        (0, 1, b"\xb1\x5b\x48"),
    ]

    # Scene 1: subtle celesta glint on title shimmer (6.45 s)
    events += midi_note(0, 86, 6.45, 1.4, 34)  # D6
    events += midi_note(0, 91, 6.62, 1.6, 30)  # G6

    # Bridge 1 (Scene 1 -> 2, 9.953 s): star-ribbon sparkle
    events += midi_note(0, 83, 9.75, 1.3, 36)  # B5
    events += midi_note(0, 86, 9.90, 1.5, 34)  # D6

    # Bridge 2 (Scene 2 -> 3, 23.510 s): protective halo sparkle
    events += midi_note(0, 79, 23.28, 1.3, 34)  # G5
    events += midi_note(0, 83, 23.42, 1.5, 32)  # B5

    # Scene 3: restrained tactile lock/link confirmations (after footage opening)
    events += midi_note(1, 74, 28.40, 0.9, 32)  # D5 (password lock)
    events += midi_note(1, 79, 30.10, 0.9, 30)  # G5 (think before you click)

    # Bridge 3 (Scene 3 -> 4, 40.673 s): horizon star lift
    events += midi_note(0, 81, 40.45, 1.3, 35)  # A5
    events += midi_note(0, 86, 40.60, 1.5, 34)  # D6

    # Scene 4: 2027 opportunity doorway warmth
    events += midi_note(1, 79, 46.60, 1.6, 32)  # G5
    events += midi_note(1, 83, 46.78, 1.6, 28)  # B5

    # Bridge 4 (Scene 4 -> 5, 52.872 s): garland ornament sparkle
    events += midi_note(0, 86, 52.66, 1.3, 36)  # D6
    events += midi_note(0, 91, 52.81, 1.5, 34)  # G6

    # Scene 5: YCA 9.0s lockup (61.87 s) & closing G6/9 bell tail (65.95 s)
    events += midi_note(0, 79, 61.88, 1.8, 35)  # G5
    events += midi_note(1, 83, 65.95, 2.5, 30)  # B5
    events += midi_note(0, 86, 66.12, 2.5, 32)  # D6
    events += midi_note(0, 91, 66.30, 2.4, 28)  # G6

    mid_bytes = b"MThd" + struct.pack(">IHHH", 6, 1, 1, PPQ) + pack_track(events)
    mid_path.write_bytes(mid_bytes)


def synth_air_and_ribbons(air_wav: Path) -> None:
    """Synthesize smooth stereo sleigh air pass (R->L) and 4 Star-Path ribbon breaths."""
    rng = random.Random(20261213)
    buf_l = [0.0] * TOTAL_SAMPLES
    buf_r = [0.0] * TOTAL_SAMPLES

    # Simple 2-pole warm pink/lowpass state
    lp_l1 = lp_l2 = lp_r1 = lp_r2 = 0.0
    pink = 0.0

    # Pre-build envelope helpers
    def gauss(t: float, center: float, sigma: float) -> float:
        x = (t - center) / sigma
        return math.exp(-0.5 * x * x)

    for i in range(TOTAL_SAMPLES):
        t = i / SR
        w = rng.uniform(-1.0, 1.0)
        pink = 0.96 * pink + 0.04 * w

        # 1. Scene 1 sleigh pass (2.0..9.5 s): pans smoothly from Right (+0.72) to Left (-0.72)
        sleigh_env = 0.0
        pan_l = pan_r = 0.707
        if 1.8 <= t <= 9.6:
            sleigh_env = 0.34 * gauss(t, 5.7, 1.55)
            u = max(0.0, min(1.0, (t - 2.0) / 7.4))
            pan = 0.72 - 1.44 * u  # +0.72 (R) -> -0.72 (L)
            angle = (pan + 1.0) * 0.25 * math.pi
            pan_l = math.cos(angle)
            pan_r = math.sin(angle)

        # 2. Four soft Star-Path ribbon breaths across scene boundaries
        ribbon_env = 0.0
        for tc in (9.953, 23.510, 40.673, 52.872):
            if abs(t - tc) < 0.70:
                ribbon_env += 0.44 * gauss(t, tc, 0.16)

        # Modulate air warmth (cutoffs ~350-950 Hz)
        alpha = 0.065 + 0.045 * (ribbon_env > 0.05)
        lp_l1 = (1 - alpha) * lp_l1 + alpha * (pink * (sleigh_env * pan_l + ribbon_env * 0.707))
        lp_l2 = (1 - alpha) * lp_l2 + alpha * lp_l1
        lp_r1 = (1 - alpha) * lp_r1 + alpha * (pink * (sleigh_env * pan_r + ribbon_env * 0.707))
        lp_r2 = (1 - alpha) * lp_r2 + alpha * lp_r1

        buf_l[i] = max(-0.95, min(0.95, lp_l2 * 2.4))
        buf_r[i] = max(-0.95, min(0.95, lp_r2 * 2.4))

    # Write 24-bit stereo WAV
    with wave.open(str(air_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(3)
        wf.setframerate(SR)
        out = bytearray()
        scale = (1 << 23) - 1
        for l_val, r_val in zip(buf_l, buf_r):
            li = int(round(l_val * scale))
            ri = int(round(r_val * scale))
            out += li.to_bytes(3, "little", signed=True)
            out += ri.to_bytes(3, "little", signed=True)
        wf.writeframes(bytes(out))


def main() -> None:
    mid_path = SFX_DIR / "phase2_chimes_and_cues.mid"
    chimes_raw = SFX_DIR / "phase2_chimes_raw.wav"
    air_wav = SFX_DIR / "phase2_sleigh_and_ribbon_air.wav"
    sfx_master = P2_DIR / "phase2_sfx_master.wav"

    build_chimes_midi(mid_path)
    synth_air_and_ribbons(air_wav)

    subprocess.run(
        [
            "proot-distro",
            "login",
            "ubuntu",
            "--",
            "bash",
            "-lc",
            (
                f"set -euo pipefail && "
                f"fluidsynth -ni -q -r {SR} -g 0.65 -O s24 -T wav "
                f"-o synth.chorus.active=0 -o synth.reverb.active=1 "
                f"-o synth.reverb.room-size=0.62 -o synth.reverb.damp=0.45 "
                f"-o synth.reverb.width=0.40 -o synth.reverb.level=0.42 "
                f"-F '{chimes_raw}' /usr/share/sounds/sf2/FluidR3_GM.sf2 '{mid_path}' && "
                f"ffmpeg -hide_banner -y -i '{chimes_raw}' -i '{air_wav}' "
                f"-filter_complex '[0:a]highpass=f=220,equalizer=f=3200:t=q:w=1.0:g=-2.5,volume=-4.5dB,apad,atrim=0:{TARGET_SEC}[ch];"
                f"[1:a]highpass=f=120,lowpass=f=2200,volume=-8.0dB,apad,atrim=0:{TARGET_SEC}[air];"
                f"[ch][air]amix=inputs=2:duration=first:normalize=0,afade=t=in:st=0:d=0.1,afade=t=out:st={TARGET_SEC-1.0:.6f}:d=1.0,alimiter=limit=0.70[out]' "
                f"-map '[out]' -ar {SR} -ac 2 -c:a pcm_s24le '{sfx_master}'"
            ),
        ],
        check=True,
    )
    print(f"Generated sparse Phase 2 SFX master: {sfx_master}")


if __name__ == "__main__":
    main()
