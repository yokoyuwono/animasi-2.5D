---
name: pixel-chibi
description: Membuat aset pixel art chibi 2.5D bergaya JRPG lewat skrip Python, yaitu tokoh beranimasi (diam, jalan, emosi, aksi), latar parallax, benda, dan video pendek 9:16 dengan kamera halus, teks narasi, musik, dan efek suara. Pakai skill ini setiap kali pengguna meminta karakter piksel, sprite, sprite sheet, chibi, aset game 2D, latar parallax, animasi piksel, atau Shorts/Reels/TikTok bergaya piksel, termasuk saat hanya bilang "buatkan tokoh", "buat latarnya", atau "jadikan video" di proyek bergaya ini. Use for pixel art characters, sprites, walk cycles, parallax backgrounds, and pixel-style short videos.
---

# pixel-chibi

Semua gambar dihasilkan skrip, bukan digambar tangan atau dengan model gambar. Karena itu setiap koreksi cukup mengubah kode, dan gaya antar aset tetap sama. Kualitasnya datang dari putaran **gambar → perbesar → lihat → betulkan**, bukan dari sekali tulis.

## Isi folder

| Berkas | Guna |
|---|---|
| `scripts/piksel.py` | kanvas tokoh, bentuk bergaris tepi, batang lengan/kaki, ayunan kain, 8 ekspresi wajah, penyimpan lembar sprite |
| `scripts/periksa.py` | `cek` (telapak, tepi, bagian lepas, kerincian) dan `lihat` (semua frame diperbesar) |
| `scripts/latar.py` | langit bertingkat, gumpalan bercahaya (daun, awan, batu), semak, rumput, papan kayu |
| `scripts/kamera.py` | `Film`: kamera, parallax, peralihan, teks, pemeriksaan, render video |
| `scripts/huruf.py`, `scripts/suara.py` | huruf piksel; musik dan efek suara sintetis |
| `contoh/danu.py`, `contoh/danu_zoom.png` | satu tokoh utama jadi: **patokan kualitas** dan susunan kode |
| `contoh/adegan.py` | video 8 detik lengkap: latar, tokoh, kamera, teks, suara |

Panduan, baca sebelum mengerjakan bagiannya:
- `references/tokoh.md`: sebelum menggambar atau menganimasikan tokoh.
- `references/latar-dan-video.md`: sebelum membuat latar, benda, atau video.
- `references/kesalahan.md`: sebelum mengirim hasil apa pun. Isinya koreksi nyata dari pengguna.

## Menyiapkan

Perlu Python 3.10+, `pip install numpy pillow opencv-python-headless`, dan `ffmpeg` untuk video. Simpan skrip buatanmu di proyek (misalnya `tools/`), bukan di folder skill, lalu impor alatnya:

```python
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/".claude/skills/pixel-chibi/scripts"))
import piksel as T
```

Sesuaikan jalurnya kalau folder skill ada di tempat lain. Kalau proyek sudah punya aset atau aturan gaya sendiri, ikuti itu dulu.

## Urutan kerja

Kerjakan satu tahap, tunjukkan gambarnya, tunggu pendapat pengguna, baru lanjut. Kesalahan gaya di pose diam akan terulang di semua frame dan adegan, jadi paling murah dibetulkan di awal.

1. **Konsep.** Sepakati siapa tokohnya, sifat, ciri siluet, 1 warna khas, dan tingkat detailnya. Untuk video, sepakati naskah per detik: narasi, apa yang terlihat, dan kamera bergerak untuk menjelaskan apa.
2. **Pose diam.** Buka `contoh/danu_zoom.png` dan `contoh/danu.py`. Gambar tokoh baru dengan siluet sendiri. Nilai sendiri dari 1 sampai 10 dan perbaiki sedikitnya dua putaran sebelum dikirim.
3. **Gerakan.** Jalan, emosi, lalu aksi yang benar-benar dipakai cerita.
4. **Latar dan benda.** Taruh tokoh di atasnya untuk menilai: tokoh harus tetap paling mudah terlihat.
5. **Video.** `cek`, lalu `lembar`, baru `video`.

## Pemeriksaan sebelum dikirim

```bash
python3 <skill>/scripts/periksa.py cek aset/tokoh/nama.json --tingkat utama     # atau pendukung, figuran
python3 <skill>/scripts/periksa.py lihat aset/tokoh/nama.json /tmp/nama.png     # lalu BUKA gambarnya
python3 tools/video_cerita.py cek
python3 tools/video_cerita.py lembar /tmp/lembar.png                            # lalu BUKA gambarnya
```

`cek` hanya menangkap kesalahan yang bisa dihitung. Tangan yang tampak putus, wajah tertutup teks, atau tembok yang terbaca seperti jalan hanya ketahuan dengan melihat. Periksa tiap sendi pada gambar perbesaran, dan jangan melaporkan "sudah rapi" dari angka saja.

## Mencoba contohnya

Jalankan di folder kosong:

```bash
python3 <skill>/contoh/adegan.py aset
python3 <skill>/contoh/adegan.py lembar lembar.png
python3 <skill>/contoh/adegan.py video contoh.mp4 keluaran/suara.wav
```

Danu adalah contoh, bukan tokoh bawaan. Jangan memakainya di cerita baru kecuali pengguna memintanya. Jangan meniru tokoh, logo, atau merek yang sudah ada.
