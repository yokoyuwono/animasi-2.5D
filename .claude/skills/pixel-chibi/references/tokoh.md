# Menggambar dan menganimasikan tokoh

Isi: 1 Ukuran · 2 Warna · 3 Tingkat detail · 4 Susunan gambar · 5 Alat · 6 Lengan dan kaki · 7 Jalan · 8 Wajah dan emosi · 9 Klip lain · 10 Menyimpan

## 1. Ukuran
- Kanvas 96x72, pivot (48, 72) di tengah telapak. Koordinat gambar memakai ruang 72x64: x pusat badan sekitar 37, telapak di baris y=63.
- Proporsi chibi: kepala dan rambut sekitar y 2-35 (lebih dari separuh tinggi), badan 33-52, kaki 48-63.
- Arah dasar hadap kanan, sedikit menyerong. Hadap kiri = dicerminkan saat dipakai (`balik=True`).
- 1 tick = 1/24 detik. Semua aset satu adegan memakai ukuran piksel yang sama; jangan memperbesar sebagian saja.

## 2. Warna
- Tiap bahan punya tangga 4-5 warna dari gelap ke terang. Bayangan bergeser ke ungu/biru, kilap bergeser ke kuning. Jangan hanya menambah hitam atau putih.
- Garis tepi 1 px ungu sangat gelap (`#2a0f2e`), bukan hitam. Cahaya dari atas; sisi belakang dan bawah gelap.
- Satu warna khas per tokoh utama (Danu: syal kuning). Tokoh lain tidak memakainya, supaya mata langsung menemukannya.
- Tanpa piksel semi-transparan di dalam lembar tokoh.

## 3. Tiga tingkat detail
| Tingkat | Kerincian | Perlakuan |
|---|---|---|
| utama | 42-60 | detail penuh, 2-3 aksesori, warna khas |
| pendukung | 30-46 | siluet khas, satu aksesori, paling banyak satu motif |
| figuran | 22-36 | bentuk bersih, baju satu warna, tanpa motif |

Kerincian = pergantian warna per 100 piksel (dihitung `periksa.py`). Sederhana harus terlihat disengaja: wajah, garis tepi, dan kehalusan gerak tetap setara tokoh utama. Gambar tiap tokoh dengan siluet sendiri (tinggi, lebar, rambut, postur), bukan ganti warna dari satu kerangka. Bandingkan berdampingan dengan tokoh utama.

## 4. Urutan lapisan, belakang ke depan
1. Benda di punggung
2. Lengan jauh
3. Kaki jauh, lalu kaki dekat
4. Badan: baju dalam, jaket, tas, syal
5. Kepala: rambut belakang, wajah, telinga, rambut atas, poni
6. Benda yang dipegang
7. Lengan dekat

**Dekat** = sisi yang menghadap penonton, **jauh** = sisi di balik badan. Lengan jauh tidak pernah digambar di atas badan; saat mundur ia tertutup, saat maju ia muncul di depan dada. Semua yang di sisi jauh satu tingkat lebih gelap.

## 5. Alat di `piksel.py`
- `Fig().put(P, o)`: menimpa piksel `P = {(x, y): warna}` dan memberi garis tepi warna `o`. Satu `put` = satu bagian tubuh, jadi batas antar bagian otomatis bergaris.
- `bentuk(poligon, warna, isi)`: poligon dengan isi bayangan/kilap. Isi `(["-", a, b], warna)` = garis. Isi tidak pernah keluar dari poligonnya.
- `garis([a, b, c], tebal, warna, bayangan)`: lengan, kaki, gagang.
- `condong(P, m)`: badan miring, pinggul diam. `ayun(P, x0, y0, z, a, fase, lag)`: kain dan rambut berayun dari pangkalnya.
- `rows(peta, x, y, warna)`: gambar kecil dari peta huruf (sepatu, topeng, lambang).

Rambut dan baju: satu massa besar dulu, lalu 2-3 bidang bayangan, 2-3 helai kilap, terakhir garis lipatan gelap. Sudut lancip di tepi rambut memberi siluet; isi yang penuh garis tanpa bidang besar terlihat kotor.

## 6. Lengan dan kaki
- Lengan = bahu → siku → tangan, ditulis sebagai `(siku, tangan)` dari bahu. Gambar tangan, lengan bawah, lalu lengan atas, supaya lengan selalu keluar dari bahu sebagai massa padat.
- Maju: siku menekuk dan tangan naik. Mundur: hampir lurus dan tangan turun.
- Benda yang dipegang harus kena telapak. Untuk benda dua tangan (sekop, dayung), tentukan dulu garis bendanya, lalu hitung posisi kedua tangan dari garis itu.
- Badan turun = bahu ikut turun (`bob`), kaki tetap di tanah.

## 7. Siklus jalan: 6 frame
| Frame | Kaki dekat | Lengan dekat | Kaki jauh | Lengan jauh | Badan |
|---|---|---|---|---|---|
| 1 | paling depan | paling belakang | terangkat di belakang | paling depan | turun 1 px |
| 2 | menapak mundur | belakang | terangkat lewat | depan | normal |
| 3 | menapak mundur | mulai depan | mengayun ke depan | tertutup | normal |
| 4 | terangkat di belakang | paling depan | paling depan | paling belakang | turun 1 px |
| 5 | terangkat lewat | depan | menapak mundur | tertutup | normal |
| 6 | mengayun ke depan | mulai belakang | menapak mundur | mulai depan | normal |

- Lengan berlawanan dengan kaki di sisi yang sama, dan berlawanan dengan lengan satunya.
- Kaki yang menapak mundur dengan jarak tetap per frame. Kecepatan di dunia = jarak itu dikali 24 dibagi tick per frame (Danu: 4 px, 3 tick → 32 px/detik). Kalau tidak cocok, kaki terlihat meluncur.
- Kedua ujung sepatu menunjuk ke arah jalan. Kaki dekat harus sedang di depan ketika lengan dekat di belakang; kalau terbalik, langkahnya terbaca mundur.
- Kedua telapak berayun di sekitar titik yang sama, kalau tidak satu langkah rapat dan langkah berikutnya lebar.

## 8. Wajah
- `MATA`: buka, kedip, kuat, kaget, senang, cemas, tengadah, lelah. Peta 15x12 px di (31, 23). Kedua mata dan alis selalu terlihat; rambut tidak menutupinya.
- Kepala hanya bergeser utuh (naik turun, maju mundur paling banyak 4 px). Bentuknya tidak berubah antar frame.
- Kedip 4 tick, sekali per putaran. Emosi dibaca dari tiga hal sekaligus: wajah, badan (condong, turun), dan tangan.

## 9. Klip lain
- Diam: 6-8 frame, 7-8 tick, badan naik turun 1 px, rambut dan kain menyusul terlambat (`lag`).
- Aksi: siap → tahan → gerak cepat → tahan → kembali. Frame siap dan akhir lebih lama (5-7 tick), frame gerak 2-4 tick.
- Kaget: tangan terangkat, badan mundur 1-3 px. Lompatannya diatur di adegan, bukan di lembar.
- Berbaring: telentang dilihat dari samping, wajah ke atas, tangan di dalam selimut; kepala, leher, bahu menyambung tanpa celah.
- Gerakan yang keluar kanvas: pakai kanvas lebih besar, ukuran tokoh tetap.

## 10. Menyimpan
`piksel.simpan(folder, nama, {klip: (frames, ticks, berulang)})` menulis `nama.png` dan `nama.json`. Tambahkan `"bebas": ["tanah"]`, `["tepi"]`, atau `["lepas"]` ke klip di JSON hanya kalau tokoh memang melompat, bendanya keluar kanvas, atau ada bagian yang sengaja terpisah.
