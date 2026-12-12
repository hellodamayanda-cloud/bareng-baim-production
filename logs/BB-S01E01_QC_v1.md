# QC Report — BB-S01E01 v1 (2.5D, Rp0)
File: `final_output/BB-S01E01_v1.mp4` · SHA-256 7a5b85b2c6b82def9238406906c8f2b605e7e820879f00247af25a23ef06743e
Diperiksa: ffprobe, EBU R128, ekstraksi & review frame tiap shot (oleh Director). **Audio belum didengar manusia** — Director tidak bisa mendengar; audio diverifikasi secara objektif saja.

## Teknis (terverifikasi)
| Cek | Hasil |
|---|---|
| Format | H.264 High, 1080×1920, 30 fps, AAC 48 kHz stereo, faststart — LULUS |
| Durasi | 45,000 dtk (target 45) — LULUS |
| Loudness | -16,1 LUFS terintegrasi, true peak -4,5 dBFS, tanpa clipping — LULUS |
| Pitch suara (median F0) | Baim ±355 Hz, Zayn ±295 Hz, Nenek ±230 Hz, Lulu register rendah + vibrato — terbedakan |
| 8 shot ada & terlihat | S01–S08 dirender sebagai klip terpisah di `episode_01/clips/v1/` — LULUS |

## Checklist QC.md
| Item | Status | Bukti / catatan |
|---|---|---|
| 8 shot ada, tanpa poster pengganti | LULUS dgn catatan | Shot = komposit layer animasi; plate latar diambil dari area thumbnail tanpa teks |
| Identitas, usia, urutan tinggi, outfit | SEBAGIAN | Wajah/outfit dari master. Pose Baim yang sama dipakai di S01/S04/S07. S06 memakai turnaround (pencahayaan studio) |
| Tanpa distorsi/flicker/teks tak diinginkan | SEBAGIAN | Tidak ada flicker. **Logo merek pada jersey Zayn terlihat (S02, S05)** — melanggar anjuran bible |
| Dialog sesuai naskah, Lulu bass | LULUS dgn catatan | Teks sesuai; Lulu "sing" = TTS lambat + vibrato, bukan nyanyian sebenarnya |
| Lip sync & subtitle | **TIDAK ADA LIP SYNC** | Teknik 2.5D: gerak tubuh mengikuti amplitudo suara. Timing subtitle diturunkan dari durasi audio aktual |
| Hook 3 dtk, punchline, cliffhanger | LULUS | Hook S01 0,4 dtk; BERSAMBUNG di 42,3 dtk |
| Family safe, tanpa foto anak asli | LULUS | Hanya aset 3D yang disetujui CEO; suara sintetis, bukan kloning |
| Hak & lisensi, tanpa musik berlisensi | SEBAGIAN | Musik/SFX original prosedural. **Lisensi dataset suara Piper id_ID belum terverifikasi** (model card bawaan salah) |
| MP4 playable, vertikal, 45 dtk | LULUS | ffprobe |
| Approval CEO | MENUNGGU | — |

## Penyimpangan dari brief (perlu keputusan CEO)
1. **Gerobak daun "mobil sultan" & koper Baim tidak ada** (tidak ada di master, generator gratis tidak bisa diunduh ke sesi). Dialog S02/S04/S05 menyebut mobil/gerobak yang tidak terlihat — kelemahan cerita terbesar.
2. S04 kambing mengunyah, tapi "dekorasi" yang dimakan tidak terlihat.
3. Nenek & ayam statis di plate (hanya gerak kamera).
4. Sepertiga atas frame berupa latar kayu blur (perluasan 9:16 dari plate landscape).

Vonis: **LULUS TEKNIS, DRAFT KREATIF** — layak ditinjau CEO sebagai pilot v1, belum layak publikasi.
