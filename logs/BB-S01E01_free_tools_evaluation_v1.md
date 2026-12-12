# Evaluasi Tools Gratis — Produksi Rp0 (BB-S01E01)
Tanggal: 2026-12-12 · Dasar: uji langsung di sesi + riset web. Angka kuota dari sumber pihak ketiga ditandai "belum terverifikasi".

## Perbandingan
| Kebutuhan | Kandidat | Gratis? | Watermark | Komersial | Integrasi otomatis dari sesi | Keputusan |
|---|---|---|---|---|---|---|
| Gambar AI | Gemini API (gemini-2.5-flash-image) | **Tidak** — dokumentasi resmi: image gen tidak tersedia di free tier | – | – | Host diizinkan, tapi butuh billing | Ditolak (berbayar) |
| Gambar AI | Canva AI (konektor) | Ya, jatah AI bulanan terbatas (jumlah tidak dipublikasikan resmi) | Tidak | Mengikuti lisensi Canva; hati-hati karakter/merek | Generate bisa, **unduh resolusi penuh terblokir** (hanya pratinjau 112×198) | 1 uji dipakai, tidak masuk final; opsi via iPhone → Drive |
| Gambar lokal | Stable Diffusion CPU | Ya (open-source) | Tidak | Tergantung model | Model di HuggingFace → host diblokir; tanpa GPU sangat lambat | Ditolak |
| Video AI | Kling / Dreamina / Hailuo / Pika / Runway (free tier) | Kredit harian/sekali (belum terverifikasi), umumnya watermark/non-komersial di free | Umumnya ya | Umumnya dibatasi | Host diblokir; hanya via app/web manual; otomasi web melanggar ToS | Ditolak untuk pipeline otomatis |
| Video | **2.5D lokal (cutout + parallax + kamera + talk-bounce)** | Ya | Tidak | Ya (aset milik CEO + kode sendiri) | Penuh | **Dipilih** |
| Background removal | **rembg + IS-Net/U²-Net** | Ya | – | MIT/Apache-2.0 | Model dari GitHub Releases (diizinkan) | **Dipilih** |
| TTS | Google Cloud TTS | Perlu akun billing (kartu) | – | – | – | Ditolak |
| TTS | ElevenLabs free | Kuota kecil, free = atribusi/non-komersial | – | Terbatas | Host diblokir | Ditolak |
| TTS | Edge TTS / gTTS | Tidak resmi untuk produksi | – | Tidak jelas | Host diblokir | Ditolak |
| TTS | **Piper `id_ID-news_tts-medium`** | Ya, lokal | – | Kode GPL-3.0 (output bebas); **lisensi dataset suara perlu diverifikasi** | Penuh | **Dipilih (sementara)** |
| TTS cadangan | espeak-ng | Ya | – | GPL (output bebas) | apt | Cadangan (robotik) |
| Musik & SFX | **Sintesis prosedural (NumPy, kode sendiri)** | Ya | – | 100% original | Penuh | **Dipilih** |
| Edit/render | **FFmpeg 6.1.1** | Ya | – | LGPL/GPL | Penuh | **Dipilih** |
| Penyimpanan | **Google Drive (konektor)** | Ya (kuota akun) | – | – | Ya | **Dipilih** |

## Kombinasi terpilih
Master reference → rembg cutout → renderer 2.5D (Pillow/NumPy) → Piper TTS + rubberband pitch → musik/SFX prosedural → FFmpeg (mix, ducking, subtitle, render) → QC (ffprobe, ebur128, frame review) → Google Drive.
Biaya: **Rp0**. Tidak ada kartu kredit, trial, atau langganan yang diaktifkan.

## Sumber
- https://ai.google.dev/gemini-api/docs/pricing · https://discuss.ai.google.dev/t/does-gemini-2-5-flash-image-preview-have-free-tier/100509
- https://www.canva.com/help/ai-access/
- https://datacamp.com/blog/best-free-image-to-video-ai (ringkasan pihak ketiga, belum terverifikasi)
