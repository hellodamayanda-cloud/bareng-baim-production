# Audit Kesiapan Produksi — BB-S01E01 "Penjemputan VIP Baim"
Versi: v1 · Tanggal: 2026-12-11 · Oleh: Animation Production Director (Claude Code, sesi cloud)
Status keseluruhan: **PRA-PRODUKSI SIAP — PRODUKSI GAMBAR/VIDEO/SUARA DIBLOKIR (butuh provider + approval CEO)**

## 1. Ekstraksi & kelengkapan aset
36 entri zip diekstrak; isi folder `BARENG_BAIM_PRODUCTION/` ditempatkan di root repo (CLAUDE.md di root). README lama digabung, tidak dibuang.

| Kelompok | File | Status |
|---|---|---|
| Kontrol | CLAUDE.md, START_PROMPT.md, README.md, production_tracker.csv, .gitignore | Lengkap |
| Workflow | workflow/SOP.md, workflow/QC.md | Lengkap |
| Bible | bible/characters.md, environment.md, voice.md | Lengkap |
| Peran | 8 file di roles/ | Lengkap |
| Season | season_01/30_story_hooks.md (30 episode) | Lengkap |
| Episode 1 | brief.md, shots.json (8 shot, 45 dtk), editing.md; folder audio/, keyframes/, clips/ kosong | Naskah ada; keyframe/klip/audio belum ada (sesuai README kit) |
| Aset | baim_v1, baim_v2, lulu, zayn (1199×1312); group, group_reference (1536×1024); environment, episode_01_thumbnail (1672×941) | 8/8 PNG valid & terbuka, checksum di `logs/asset_manifest_v1.sha256` |

Temuan aset (diperiksa visual):
- Semua referensi karakter berupa **poster/character sheet dengan teks & logo "Bareng Baim"**. Untuk generator perlu crop bersih (figur utama/turnaround) agar teks tidak ikut muncul — bisa dibuat lokal sebagai file versi baru tanpa mengubah master.
- **Baim**: v2 (topi hijau, kaus mobil) paling sesuai bible; v1 berjaket loreng → pakai v1 hanya untuk referensi wajah.
- **Logo merek pihak ketiga** terlihat pada beberapa opsi outfit/jersey (mis. tulisan menyerupai merek pada jersey Zayn di thumbnail). Bible meminta dihindari → prompt negatif "no brand logos".
- **Tidak ada referensi** untuk Nenek, kambing putih, ayam jago, gerobak daun, koper Baim, rumah/halaman 9:16 bersih. Nenek hanya ada di poster (desain usulan).
- Thumbnail = landscape 16:9 promo, bukan cover 9:16 dan bukan keyframe.
- Gaya gambar sangat realistis/menyerupai anak nyata → izin wali atas kemiripan wajib sebelum publikasi (README kit).
- Inkonsistensi kecil: `shots.json` video_prompt lebih pendek dari `brief.md` (tanpa "No additional speech"/durasi). Pakai `brief.md` sebagai sumber utama.
- Registry IVM lama: tidak ditemukan → registry divisi baru dibuat di `ivm/`.

## 2. Kesiapan karyawan AI
Lihat `ivm/animation_production_division.md`. Ringkas: scriptwriter, storyboard_artist, editor, quality_controller, publisher **siap**; image_artist, video_artist, voice_director **diblokir** (tidak ada generator + belum ada approval).

## 3. Tools tersedia (terverifikasi di container)
- FFmpeg/ffprobe 6.1.1: libx264, aac, drawtext, subtitles/ass (libass), zoompan, loudnorm. Uji render 1080×1920 30fps H.264+AAC **berhasil**.
- ImageMagick 6.9 (crop, montage, cover 9:16), Python 3.13 + Pillow, Node 22/npm, git, gh, 119 font.
- Konektor terhubung di sesi: Google Drive (kirim MP4 ke iPhone), Canva (punya generate-image/create-video), HyperFrames by HeyGen (efek pada klip yang sudah ada — **tidak** membuat gambar/video/suara), Buffer & Metricool (penjadwalan — **tidak dipakai** tanpa approval).
- Tidak ada GPU (4 CPU, 15 GB RAM) → model gambar/video lokal tidak realistis.

## 4. Tools & API yang masih dibutuhkan
| Kebutuhan | Status | Opsi |
|---|---|---|
| Generator gambar (keyframe dgn referensi karakter) | TIDAK ADA key | Google Gemini image (host googleapis.com sudah diizinkan jaringan), OpenAI image, atau manual di app (Flow/Gemini/ChatGPT di iPhone) |
| Generator video image-to-video 9:16 | TIDAK ADA key; host Kling/Runway/Luma/fal/Replicate **diblokir** jaringan | Google Veo via API (googleapis.com diizinkan) — paling sedikit hambatan; atau Kling/Flow manual di iPhone |
| Voice generator sintetis (Bahasa Indonesia, suara anak original) | TIDAK ADA key; api.elevenlabs.io diblokir | ElevenLabs (perlu izin host + key), Google Cloud TTS (googleapis.com), atau suara bawaan Veo |
| Musik komedi original berlisensi | Belum ada | Generator musik berlisensi komersial atau library royalty-free |
| FFmpeg | **TERSEDIA** | — |
| Penyimpanan hasil ke iPhone | Tersedia (Google Drive connector) | Perlu persetujuan sebelum upload |

Cara aman memberi API key dari iPhone: lewat formulir kredensial aman sesi (bukan ditempel di chat/repo). Host yang belum diizinkan perlu ditambahkan ke environment (akan muncul prompt persetujuan).

## 5. Estimasi biaya episode 1 (PERKIRAAN, harga harus dicek ulang di halaman provider sebelum approval; kurs asumsi Rp16.500/USD)
Asumsi: 8 shot, ~3 varian keyframe/shot, video total ~45 dtk × 2–3 take (≈90–135 dtk dihasilkan), dialog ±1 menit audio.

| Item | Jalur API (bayar per pemakaian) | Jalur langganan app (manual di iPhone) |
|---|---|---|
| Keyframe ~24 gambar | US$1–5 | termasuk langganan |
| Video ~90–135 dtk | US$15–70 (tergantung model/kualitas) | Rp160rb–330rb/bulan (paket dasar Flow/Kling) |
| Voice | US$1–5 | ±Rp80rb/bulan (paket starter) |
| Musik & SFX | US$0–10 | US$0–10 |
| Editing/render FFmpeg | Rp0 | Rp0 |
| **Total** | **±US$17–90 (≈Rp280rb–1,5 jt)** | **±Rp250rb–600rb/bulan** |

Rekomendasi plafon pilot: **US$50 (≈Rp825rb)** dengan berhenti otomatis jika terlampaui.

## 6. Kendala & rekomendasi
1. **Belum ada provider gambar/video/suara** → CEO memilih satu jalur. Rekomendasi otomatisasi penuh dari iPhone: Google (Gemini image + Veo + Cloud TTS) via satu API key, karena host googleapis.com sudah diizinkan jaringan.
2. **Transfer aset karakter ke layanan eksternal butuh izin** → izin eksplisit untuk provider terpilih saja, aset yang dikirim: crop bersih baim_v2/baim_v1(wajah)/lulu/zayn.
3. **Referensi pendukung belum ada** (Nenek, kambing, ayam, gerobak, halaman) → generate sheet referensi dulu (bagian biaya keyframe) dan minta approval sebelum dipakai antar-shot.
4. **Konsistensi wajah antar shot** adalah risiko terbesar video AI → keyframe per shot di-approve dulu, video dibuat dari keyframe (image-to-video), bukan text-to-video.
5. **Lip sync** → jika provider tak mendukung, gunakan dialog sebagai voice-over + reaksi; QC menandai.
6. **Privasi & kemiripan anak** → izin wali tertulis sebelum publikasi; tandai "AI animation" di platform.
7. **Kerja dari iPhone** → semua laporan di repo/PR; MP4 final dikirim ke Google Drive (setelah izin) untuk ditonton di iPhone; tidak ada auto-publish.

## Rencana setelah approval
Crop referensi bersih (lokal) → sheet Nenek/hewan/properti → 8 keyframe (approval) → 8 klip → voice sample (approval voice ID) → dialog, SFX, musik → rakit FFmpeg (durasi 3,5,6,6,7,8,7,3; subtitle; BERSAMBUNG) → QC + ffprobe → MP4 + thumbnail 9:16 + caption + manifest + laporan biaya → approval CEO.

## Keputusan yang dibutuhkan dari CEO
- [ ] Provider: Google API / provider lain / manual app
- [ ] Plafon biaya pilot (usulan US$50)
- [ ] Izin mengirim crop referensi karakter ke provider terpilih
- [ ] Izin upload hasil ke Google Drive pribadi
