# Aturan gerak karakter chibi (Raka dan Hana)

Acuan: klip `walk` di `assets/characters/raka_chibi/`. Berlaku untuk semua klip baru Raka dan Hana.
Periksa dengan `python3 tools/cek_aturan.py` sebelum commit.

## 1. Sisi dekat dan jauh
Arah dasar: hadap kanan. Sebut bagian tubuh dengan **dekat** atau **jauh**, bukan kiri atau kanan layar.
- Dekat: tangan kanan dan kaki kanan Raka, sisi tas.
- Jauh: tangan kiri dan kaki kiri Raka, sisi pedang.
- Hadap kiri = cerminan. Dekat dan jauh tidak berubah; tas dan pedang boleh bertukar sisi.

## 2. Urutan lapisan, belakang ke depan
1. Lengan jauh
2. Kaki jauh
3. Kaki dekat
4. Badan, mantel, tas, pedang, syal, kepala
5. Lengan dekat

Lengan jauh tidak pernah digambar di atas badan. Saat mundur ia tertutup badan; saat maju ia muncul di depan dada.

## 3. Lengan dan kaki
- Lengan berlawanan dengan kaki di sisi yang sama; lengan dekat berlawanan dengan lengan jauh.
- Lengan maju: siku menekuk, tangan naik. Lengan mundur: hampir lurus, tangan turun.
- Kulit lengan dekat `#f8a15a`, lengan jauh `#de9b61`.
- Lengan baju dekat bergeser paling banyak 1 px searah ayunan.

## 4. Siklus jalan: 6 frame x 2 tick, 36 px/detik
| Frame | Lengan dekat | Lengan jauh | Kaki di depan | Badan |
|---|---|---|---|---|
| 1 | belakang penuh (-2) | depan penuh (+2) | dekat | turun 1 px |
| 2 | belakang (-1) | depan (+1) | berpapasan | normal |
| 3 | depan (+1) | tertutup (-1) | jauh mulai maju | normal |
| 4 | depan penuh (+2) | tertutup (-2) | jauh | turun 1 px |
| 5 | depan (+1) | tertutup (-1) | berpapasan | normal |
| 6 | belakang (-1) | depan (+1) | dekat mulai maju | normal |

Tiap kaki menapak 3 frame (mundur 3 px per frame), lalu mengayun 3 frame (maju, terangkat 2, 3, 1 px).

**Arah bot:** saat berjalan, ujung kedua bot menunjuk ke arah jalan. Pose berdiri di GIF membuka kaki ke luar,
jadi bot dekat harus dibalik; kalau tidak, langkahnya terbaca mundur. Bot jauh satu tingkat lebih gelap dari bot dekat.

## 5. Yang tidak boleh berubah
- Frame 64x64, pivot (34, 64), telapak terbawah di baris terakhir pada setiap frame.
- Kepala dan rambut memakai piksel asli; hanya boleh naik turun bersama badan. Rumbai dan syal boleh berayun.
- Tidak ada piksel semi-transparan.
- Warna hanya dari `sumber/E01-Senang.gif`.
- Klip `senang` sama persis dengan sumbernya.

## 6. Klip baru
Gerakan yang melewati batas 64x64 (lompat, pukul ke atas) memakai kanvas lebih besar dengan ukuran karakter tetap.
Aturan sisi, lapisan, kepala dan warna tetap berlaku. Ayunan lengan berlawanan hanya wajib untuk jalan dan lari.

### Klip `doa` (12 frame)
- Urutan: tangan naik, menangkup, mata terpejam, menunduk 2 px dan ditahan, lalu kembali. Tanpa tepuk tangan, karena Senso-ji kuil Buddha.
- Telapak tegak di depan dada. Telapak jauh hanya terlihat 1 px di balik telapak dekat; lengan jauhnya tetap di balik badan.
- Menunduk = kepala dan badan turun bersama paling banyak 2 px. Kaki tidak bergerak.

### Klip `makan` dan `bicara`
- `makan` (12 frame): tangan dekat bergantian di dada dan di mulut. Makanan tidak digambar di lembar karakter; posisinya mengikuti titik `hand` di JSON.
- `bicara` (8 frame, berulang): mulut terbuka 2x2 px, lengan jauh menunjuk ke atas dari balik badan. Selain mulut, wajah tidak berubah.

### Klip kisah: `kaget`, `intip`, `endap`, `tarik`
- `kaget` (Raka, Hana): kedua tangan terangkat, badan mundur 1-2 px, mulut terbuka. Lompatannya diatur pemutar, bukan di lembar.
- `intip` (Raka): badan turun dan condong ke depan sampai 4 px, kedua tangan di depan dada.
- `endap` (Raka): langkah `walk` dengan 4 tick per frame dan kaki diangkat dua kali lebih tinggi. Kecepatan 18 px/detik.
- `tarik`: pada Hana kedua lengan lurus ke depan dan badan rebah ke belakang; pada Raka badan tertarik ke belakang, mata terpejam.
- Condong = kepala dan dada bergeser utuh paling banyak 4 px; pinggul dan kaki diam. Bentuk kepala tidak berubah.

## 7. Khusus Hana
- Pivot, tempo jalan, langkah kaki, arah bot dan palet sama dengan Raka. Sisi dekat = lengan kimono di sisi rambut panjang.
- Ciri yang tidak boleh hilang: pita merah besar, rambut panjang cokelat, kimono krem, obi merah, hakama teal dengan tepi emas,
  motif bunga 5 px (kelopak 4, pusat emas), jepit bunga, dan tas serut ungu kecil di pinggul sisi jauh.
- Hakama terdiri dari dua paruh: paruh jauh lebih gelap dan di belakang, paruh dekat di depan. Tiap paruh mengikuti botnya.
- Saat diam, tangan dekat memegang tali tas. Saat senang, lengan jauh melambai dari balik badan.
- Rambut, ekor pita dan rok berayun lebih lambat dari badan. Jangan ada bagian yang menyentuh tepi kanvas, kecuali telapak.

## 8. Tokoh kisah Senso-ji
- Dibuat oleh `tools/build_tokoh_kisah.py`: kanvas 96x72, pivot (48, 72), hadap kanan. Aturan sisi dan lapisan di atas tetap berlaku.
- Tokoh: `nelayan_a`, `nelayan_b`, `kepala_desa`, `biksu`, `anak_a`, `anak_b`. Jala, perahu dan cahaya adalah benda terpisah.
- **Tiga tingkat detail**, supaya mata langsung ke tokoh utama (kepadatan = pergantian warna per 100 piksel):

| Tingkat | Tokoh | Kepadatan | Perlakuan |
|---|---|---|---|
| Utama | Raka, Hana | 46-54 | detail penuh; hanya mereka yang memakai merah terang dan emas |
| Pendukung | dua nelayan, kepala desa, biksu | sekitar 32-44 | siluet khas, satu aksesori, paling banyak satu motif |
| Figuran | dua anak | sekitar 28-34 | bentuk bersih, baju satu warna, tanpa motif |

- Sederhana harus terlihat disengaja: tiap tokoh digambar khusus (`tools/tokoh_nelayan_kakak.py`, `tools/tokoh_pendukung.py`), bukan ganti warna dari satu kerangka.
  Wajah, garis tepi, dan kehalusan gerak setara tokoh utama. Bandingkan berdampingan dengan Raka dan Hana; angka hanya alat bantu.
- Pose berbaring: telentang dilihat dari samping, wajah ke atas (satu mata, hidung di garis atas), tangan di dalam selimut. Kepala, leher, bahu dan badan menyambung; bantal tipis, tanpa celah latar antara dagu dan selimut.
- Biksu `tidur`, `bangun`, `doa` memakai ranjang yang sama dan disambung di posisi yang sama: alas, bantal dan kaki diam, selimut melorot dari dada ke pinggang. Lengan selalu keluar dari bahu sebagai massa padat.
- Latar: bentuk diberi cahaya (`gumpal`, `semak`, `genting`, `jerami`), jangan bidang datar. Jangan mencampur ukuran piksel dalam satu adegan.
- Patung Kannon tidak pernah digambar; yang terlihat hanya cahayanya.

## 9. Kamera video
- Latar dan benda kisah dibuat oleh `tools/build_kisah.py`: lapisan 320x360, layar 180x320 di tengah, tanah y=260.
- Kamera bergerak per piksel video (1080x1920), bukan per piksel seni: satu piksel seni = 6 piksel video, jadi pembulatan ke piksel seni membuat gerak patah.
- Gerak memakai kurva halus di awal dan akhir, 60 fps. Tokoh tetap beranimasi per tick.
- Setiap geser atau zoom harus menjelaskan sesuatu: kamera tiba di benda yang disebut narasi pada saat kata itu muncul (gembok, jala, kepala desa, zushi, Tokyo di peta). Zoom menjauh dipakai untuk memperlihatkan akibat atau reaksi.
- Kunci kamera (detik, x, y, zoom) ada di `JADWAL_` dalam `tools/video_kisah.py`; lintasannya dihaluskan, perubahan gerak paling besar sekitar 1 piksel video per frame (`cek`).
- Narasi memakai pita gelap di sepertiga atas. Kalau benda penting ada di sana (naga), teks pindah ke bawah. Papan nama menunjuk benda dan tidak boleh menutup wajah atau narasi.
- Benda yang runtuh atau mendarat bergerak sungguhan; jangan memudarkan dua gambar besar yang membuat latar tembus pandang.

## 10. Tokoh kisah "yang datang sekop"
- Dibuat oleh `tools/build_tokoh_pinjol.py` (kanvas 96x72, pivot (48, 72)); lembar konsep oleh `tools/pratinjau_pinjol.py`.
- Danu, kurir: rambut belah tengah, syal kuning, jaket biru berpita pantul, kotak paket di punggung. Alis dan kedua mata selalu terlihat. Saat menggali kotaknya dilepas.
- Si Penolong: depan ramah (topeng, uang), belakang jujur (kawat penopang lingkaran cahaya, tali topeng, retak, sekop). `asli` hanya dipakai setelah rahasianya terbuka.
- Tidak memakai nama, logo, atau warna aplikasi pinjaman yang ada.
- Ibu dan bos (`tools/tokoh_ibu_bos.py`) tingkat pendukung: tanpa kuning marigold dan biru terang milik Danu. Ibu: kerudung toska, daster mawar bermotif bunga kecil. Bos: gempal, botak depan, kumis tebal, papan jepit.
- Klip `teror`: layar ponsel merah; getar hanya 1 px dan hanya pada ponsel, badan tetap tenang. Bos dan ibu sama-sama korban, jangan digambar jahat.
- Klip `ibu/tali`: tali keluar kanvas tepat di x=63 (15 px di kanan pivot) supaya bisa disambung benda tali ke bawah.

### Latar kisah pinjol

- Dibuat `tools/build_latar_pinjol.py`, diperiksa dengan `tools/pratinjau_latar_pinjol.py gambar` dan `turun`.
- Empat adegan: `gang` (sore), `kamar` (malam), `lubang` (tinggi 1560 px), `atas` (mulut lubang dilihat dari dasar).
- Lubang: bibir di y=260, lantai pinjaman 1, 2, 3 di y=540, 870, 1240. Kamera hanya bergerak turun sampai adegan penutup.
- Makin dalam makin gelap dan kebiruan; jingga hanya dekat permukaan. Danu tetap titik paling terang di dasar.
- Yang terkubur di dinding (koin, tagihan, ponsel) mulai muncul di bawah lantai pertama.
- Adegan `atas`: besarkan lapisan `cincin0` sampai `cincin4` dengan laju berbeda untuk memberi rasa jatuh.
- Tanah jatuh: `gumpal` (dekat permukaan) dan `gumpal_dalam` (di bawah y=800), masing-masing 3 ukuran x 4 putaran; `debu` 8 frame.

### Benda kisah pinjol

- Dibuat `tools/build_benda_pinjol.py` (13 benda, ukuran dan urutan layar di `benda.json`), diperiksa dengan `tools/pratinjau_benda_pinjol.py`.
- Ujung tali selalu papan pijakan kayu. Jangan pernah berbentuk lingkaran atau simpul jerat.
- Layar ponsel tanpa nama aplikasi; layar berangka memakai tulisan "simulasi". Angka berjalan: layar `tagihan_kosong` ditimpa `angka_besar`.
- Uang adalah gambar karangan: tanpa tokoh, nilai, atau tulisan bank.
- `kalender`: frame n*5 = hari n+1 diam, empat frame sesudahnya lembar terbalik.

### Video pinjol (`tools/video_pinjol.py`)

- Teks narasi tidak boleh menutupi angka, jam, atau wajah yang sedang dijelaskan. Geser kamera dulu; kalau tidak cukup, isi letak teks sebagai unsur keempat di `NARASI`.
- Benda besar (ponsel, kalender) memudar sebelum kamera pindah ke kejadian berikutnya.
- Galian di adegan 7 memakai `lubang_penuh.png`: tanah utuh dipotong di garis `dasar(t)`, jadi Danu selalu berdiri tepat di dasar galian.
- Adegan teror memakai satu latar panjang `lorong()` (kamar, rumah ibu, gudang bos) supaya kamera menggeser tanpa potongan. Kecepatan kamera paling tinggi 40 px per frame.
- Klip Danu untuk penutup: `teror`, `lega`, `tengadah`, `naik`. Tali di klip `naik` tegak di x=52, 16 px di kanan pivot; balik gambarnya kalau tali ada di kirinya.
- Semua angka uang diberi kata "simulasi".
