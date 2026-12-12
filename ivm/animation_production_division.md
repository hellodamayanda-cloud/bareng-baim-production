# Ibrahim Viral Media — Divisi Animation Production

Status: **AKTIF — produksi Rp0 (2.5D)**, pilot BB-S01E01 v1 menunggu approval CEO (2026-12-12)
Proyek: Bareng Baim — Season 1 "Baim Mudik ke Kampung"
Pilot: BB-S01E01 — Penjemputan VIP Baim (episode lain ditahan sampai pilot disetujui CEO)

Registry IVM sebelumnya: tidak ditemukan di repository (dicek 2026-12-11). Dokumen ini adalah registry divisi pertama; jika registry IVM induk muncul kemudian, gabungkan tanpa menimpa isinya.

## Struktur
CEO (pemilik, approval biaya/transfer aset/publikasi)
└── Animation Production Director (Claude Code, sesi ini)
    ├── scriptwriter — `roles/scriptwriter.md`
    ├── storyboard_artist — `roles/storyboard_artist.md`
    ├── image_artist — `roles/image_artist.md`
    ├── video_artist — `roles/video_artist.md`
    ├── voice_director — `roles/voice_director.md`
    ├── editor — `roles/editor.md`
    ├── quality_controller — `roles/quality_controller.md`
    └── publisher — `roles/publisher.md`

Catatan: peran adalah tanggung jawab alur kerja yang dijalankan oleh Director, bukan agen yang berjalan sendiri.

## Status kesiapan per peran (BB-S01E01)
| Peran | Status | Blocker |
|---|---|---|
| scriptwriter | SIAP — draft dialog 8 shot ada di `episode_01/brief.md` | Menunggu approval naskah CEO |
| storyboard_artist | SIAP — shot list & durasi ada | Referensi Nenek, kambing, ayam, gerobak belum ada |
| image_artist | DIBLOKIR | Belum ada API/generator gambar terotorisasi + approval biaya & transfer aset |
| video_artist | DIBLOKIR | Belum ada API/generator video + keyframe belum ada |
| voice_director | DIBLOKIR | Belum ada voice generator; voice ID belum disetujui |
| editor | SIAP (teknis) | FFmpeg 6.1.1 terpasang & teruji; menunggu klip + audio |
| quality_controller | SIAP | Menunggu aset nyata untuk diperiksa |
| publisher | SIAP (paket metadata saja) | Publikasi otomatis dilarang; perlu approval CEO |

Aturan tetap: tidak ada pengeluaran, transfer aset karakter ke layanan eksternal, atau publikasi tanpa persetujuan CEO.

## Update 2026-12-12 — mode Rp0
| Peran | Status | Tools |
|---|---|---|
| image_artist | AKTIF (layer 2.5D) | rembg (lokal) |
| video_artist | AKTIF (animasi 2.5D) | `pipeline/render_shots.py` |
| voice_director | AKTIF (sintetis) | Piper TTS lokal + FFmpeg rubberband |
| editor | AKTIF | FFmpeg |
| quality_controller | AKTIF (visual & teknis; audio perlu telinga manusia) | ffprobe, ebur128 |
| publisher | SIAGA | Publikasi dilarang tanpa approval CEO |
