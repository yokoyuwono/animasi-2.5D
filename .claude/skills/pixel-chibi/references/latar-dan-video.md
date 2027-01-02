# Latar, benda, dan video

Isi: 1 Latar · 2 Benda · 3 Naskah · 4 Kamera · 5 Teks dan angka · 6 Film · 7 Suara · 8 Render

## 1. Latar
- Lapisan 320x360, garis tanah y=260, telapak tokoh sekitar y 285-310. Layar hanya melihat 180x320 di tengahnya, sisanya ruang gerak kamera. Adegan yang turun atau naik jauh boleh memakai lapisan yang lebih tinggi (misalnya 320x1560).
- Parallax: langit 0.1, jauh 0.25-0.3, tengah 0.5-0.7, tanah 1, depan 1.25-1.5. Makin jauh makin pucat dan mendekati warna langit.
- Semua bentuk punya arah cahaya dan volume. Pakai `gumpal`, `semak`, `batu`, `acak`; bidang datar satu warna terlihat belum selesai.
- Latar lebih tenang dan kurang jenuh daripada tokoh. Uji dengan menaruh tokoh di atasnya.
- Lapisan depan hanya di sisi yang kosong, tidak menutupi wajah atau benda yang dijelaskan. Buat lebih tinggi dari layar supaya alasnya tidak terlihat.
- Sesuatu harus bergerak di tiap adegan: asap, daun, kain, lampu, debu, air.

## 2. Benda
- Gambar dengan alat yang sama: `F = Fig(lebar, tinggi, 0, 0); F.put(bentuk(...)); F.im`.
- Benda yang dijelaskan (ponsel, dompet, surat) dibuat versi besar yang muncul di depan tokoh, dengan piksel seukuran aset lain. Jangan membesarkan gambar kecil.
- Benda berputar atau jatuh: sediakan 4-8 frame putaran, jangan memutar gambar piksel secara halus.

## 3. Naskah
- Tulis tabel per detik: narasi, gambar, kamera. Satu adegan 4-8 detik, satu gagasan.
- Dua detik pertama harus memberi pertanyaan atau kejutan. Akhir boleh kembali ke awal supaya enak diputar ulang.
- Topik peka: pakai kiasan, jangan menampilkan kekerasan, dan beri jalan keluar. Angka contoh diberi kata "simulasi". Fakta dan nomor kontak dicek sumbernya dulu.

## 4. Kamera
- **Setiap geser atau zoom harus menjelaskan sesuatu.** Kamera tiba di benda yang disebut narasi tepat saat katanya muncul; menjauh untuk menunjukkan akibat atau ukuran.
- Kamera bergerak per piksel video, bukan per piksel seni. Satu piksel seni = 6 piksel video, jadi pembulatan ke piksel seni membuat gerak patah-patah.
- Kunci kamera `(detik lokal, x, y, zoom)`. Pusat netral (160, 180). Setengah layar = 90/zoom ke samping, 160/zoom ke atas dan bawah. Pada zoom 1, x boleh 90-230 dan y 160-200 untuk lapisan p=1.
- Zoom lazim: 1.0-1.4 memperlihatkan tempat, 1.6-2.2 tokoh, 2.3-3 detail.
- Batas `cek`: 45 px/frame dan perubahan gerak 1.6. Kalau terlalu cepat, beri waktu lebih panjang atau dekatkan kedua tempatnya.
- Untuk pindah antar tempat tanpa potongan, gabungkan ruangannya jadi satu lapisan panjang dengan dinding gelap di antaranya.
- Peralihan memudar 0.35-0.6 detik. Kalau tokoh yang sama ada di kedua sisi, samakan posisi, arah hadap, dan frame-nya di layar, kalau tidak ia tampak dobel.

## 5. Teks dan angka
- Narasi di sepertiga atas, kata kunci diapit `*bintang*`, paling banyak dua baris, sekitar 2-6 kata per potong.
- Teks tidak menutupi wajah, angka, atau benda yang sedang dijelaskan. Geser kamera dulu; kalau tidak cukup, isi letak y sebagai unsur keempat.
- Hindari sekitar 380 px terbawah dan 160 px kanan untuk hal penting; biasanya tertutup tombol aplikasi.
- `label(kanvas, kam, teks, x, y, mulai, selesai, t)` = papan nama yang menunjuk titik di dunia; panggil dari `atas`.
- Huruf yang tersedia: A-Z a-z 0-9 dan `.,-:!?'/%()+`. Tambah huruf baru di `scripts/huruf.py`.

## 6. Film
```python
from kamera import Film, Tokoh, halus, label, nyala
danu = Tokoh("aset/tokoh/danu.json")
def adegan(t):                                  # t = detik sejak adegan mulai
    return [(.1, langit(), 0, 0), (1, tanah(), 0, 0)] + danu("jalan", 90+32*t, 290, t) + [(1.5, depan(), 0, 0)]
FILM = Film(durasi=60, adegan=[dict(mulai=0, isi=adegan, pudar=.35, kamera=[(0, 120, 200, 1.2), (4, 180, 220, 1.8)])],
            narasi=[(.3, 2.0, "Danu *pulang.*")])
if __name__ == "__main__": FILM.main()
```
- Isi dunia digambar sesuai urutan: `(parallax, gambar, x, y, dict(a=kebeningan, skala=1, tambah=False))`, atau fungsi `(kanvas, kam)`.
- Fungsi pembuat gambar diberi `@lru_cache(None)`. Gambar yang dibuat ulang tiap frame memperlambat render.
- Pembantu waktu: `u_(t, a, b)` lurus, `halus(t, a, b)` mulus, `jatuh(t, a)` mendarat dengan pantulan. `nyala(x, y, r, warna, a)` = cahaya.
- Benda yang muncul membesar dari kecil dalam 0.3-0.4 detik; benda besar memudar sebelum kamera pindah.
- Ukuran lain: `Film(ukuran=(1920, 1080), tengah=(...))` dengan lapisan yang cukup lebar (minimal 320 px terlihat pada zoom 1, ditambah ruang geser).

## 7. Suara
```python
import suara as s
s.mulai(60, ketukan=90)
s.alas(0, (48, 45, 41, 43), 2.0); s.lagu(.2, [(0, 72), (2, 76), (4, 79)])   # (setengah ketukan, nada)
s.klik(3.0); s.ping(9.95); s.drum(30.3); s.desis(12.3, .5, 400, 3000, .1); s.simpan("suara.wav")
```
- Taruh bunyi di detik yang sama dengan kejadian di gambar. Musik mengikuti suasana: nada minor dan jarang saat tegang, naik saat ada harapan.
- Cek volume: `ffmpeg -i suara.wav -af loudnorm=print_format=summary -f null -`, sasaran sekitar -14 sampai -16 LUFS. Angka tidak menggantikan telinga; katakan kalau belum didengarkan.

## 8. Render
- Urutan: `cek` → `lembar` → betulkan → `video`. Video 60 detik perlu sekitar 2-3 menit di 4 inti.
- `lembar` tanpa detik mengambil 24 gambar merata. Tambahkan detik di tengah peralihan dan di tengah geseran kamera, karena kesalahan sering bersembunyi di sana.
- Sesudah render, pastikan durasi, jumlah frame, dan ada suaranya dengan `ffprobe`, lalu lihat beberapa frame dari MP4-nya.
