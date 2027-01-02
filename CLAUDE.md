# Animasi 2.5D

- Sebelum membuat atau mengubah klip Raka atau Hana chibi, baca `docs/ATURAN_GERAK.md`.
- Aset dibuat oleh `tools/build_raka_chibi.py` dan `tools/build_hana_chibi.py`; ubah skripnya, jangan PNG-nya.
- Sebelum commit, jalankan `python3 tools/cek_aturan.py` sampai lolos.
- Kisah Senso-ji: tokoh dari `tools/build_tokoh_kisah.py` (gambar di `tokoh_nelayan_kakak.py` dan `tokoh_pendukung.py`, tiga tingkat detail di `docs/ATURAN_GERAK.md` bagian 8), latar dan benda dari `tools/build_kisah.py`, periksa dengan `tools/pratinjau_kisah.py gambar`.
- Latar dibuat oleh `tools/build_asakusa.py`, jendela interaksi oleh `tools/build_popup.py`; setelah aset apa pun berubah, jalankan `tools/build_demo_chibi.py` agar `demo/chibi.html` ikut diperbarui.
- Cerita 15 detik diatur di `CER` dalam `demo/chibi_template.html`; render dengan `tools/musik_cerita.py` lalu `tools/render_cerita.js`.
- Kisah "yang datang sekop" (pinjol): tokoh dari `tools/build_tokoh_pinjol.py`, periksa dengan `tools/pratinjau_pinjol.py`; latar dari `tools/build_latar_pinjol.py`, periksa dengan `tools/pratinjau_latar_pinjol.py`; benda dari `tools/build_benda_pinjol.py`, periksa dengan `tools/pratinjau_benda_pinjol.py`; aturannya di `docs/ATURAN_GERAK.md` bagian 10.
- Video kisah 60 detik: kamera, teks, dan adegan di `tools/video_kisah.py` (butuh `opencv-python-headless`), musik di `tools/musik_kisah.py`; jalankan `cek` dan `lembar` sebelum `video`.
- Video kisah pinjol 60 detik: adegan, kamera, dan teks di `tools/video_pinjol.py` (mesinnya dari `video_kisah.py`), musik di `tools/musik_pinjol.py`; jalankan `cek` dan `lembar` sebelum `video`.
- Alat dan panduan gaya yang bisa dipakai di repo lain ada di `.claude/skills/pixel-chibi/`. Skill itu berdiri sendiri: jangan mengimpor dari `tools/`, dan tambahkan koreksi gaya baru ke `references/kesalahan.md`.
