# Rendering Environment Verification Report

Audit date: 2026-12-12

## Termux frame-generation environment

- Python: 3.14.10.
- Pillow: 13.0.0; import succeeded.
- `rsvg-convert`: 2.63.4; executable available.
- Termux `ffmpeg` and `ffprobe`: **not usable**. Launch fails with a dynamic linker error resolving a C++ floating-point `from_chars` symbol referenced by `libplacebo.so.387`. They were not used for media inspection or encoding.

## Ubuntu proot media environment

- FFmpeg and FFprobe: 6.1.1-3ubuntu5.
- Available encoders confirmed: `libx264` (H.264) and `aac`.
- Ubuntu proot can read the shared project through `/mnt/sdcard/YCA_CHRISTMAS_2026`, including all five narration files, both Scene 1 exports, Scene 1 v2 frame 0000, and the original logo.
- All five MP3s were probed as stereo, 44.1 kHz MP3 and decoded without errors.
- Both existing Scene 1 MP4s were probed and full-file decoded without errors.
- Ubuntu Python does not have Pillow installed. Therefore the verified division of work is Termux Python/Pillow and SVG rasterizer for frame generation, then Ubuntu proot FFmpeg/FFprobe for encoding, muxing, and verification.

## Verification boundary

This confirms the installed tool capabilities and read access. No package was installed and no environment configuration was changed. A full render/mux command has not yet been run in this phase. Termux FFmpeg remains broken and should not be called directly; future media commands must be invoked inside Ubuntu proot.
