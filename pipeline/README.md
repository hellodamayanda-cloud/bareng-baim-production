# Pipeline Produksi Rp0 — Bareng Baim (2.5D)
Semua dijalankan lokal di sesi Claude Code (CPU, tanpa GPU, tanpa API berbayar).

| Tahap | Script | Tools (lisensi) |
|---|---|---|
| Layer karakter & plate | `extract_layers.py <assets> <out>` | rembg + model IS-Net/U²-Net (MIT / Apache-2.0), Pillow |
| Dialog, SFX, musik, ambience | `make_audio.py <piper.onnx> <out>` | Piper TTS (piper-tts, GPL-3.0 — output audio bebas), suara `id_ID-news_tts-medium`, NumPy/SciPy, FFmpeg rubberband |
| Animasi per shot | `render_shots.py <layers> <audio> <out> [S01..]` | Pillow + NumPy → FFmpeg libx264 |
| Editing & render final | `assemble.py <clips> <audio> <final.mp4>` | FFmpeg (concat, amix, sidechain ducking, libass subtitle, loudnorm) |

Setup (sekali per sesi baru):
```
python3 -m venv venv && . venv/bin/activate
pip install rembg onnxruntime piper-tts soundfile numpy scipy pillow
mkdir -p ~/.u2net && curl -L -o ~/.u2net/isnet-general-use.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx
curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-id_ID-news_tts-medium.tar.bz2 | tar xj
```
Urutan: extract_layers → make_audio → render_shots → assemble. Master di `assets/` tidak pernah diubah; output selalu ke folder versi (`v1`, `v2`, ...).
