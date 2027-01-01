# Animasi 2.5D

- Sebelum membuat atau mengubah klip Raka atau Hana chibi, baca `docs/ATURAN_GERAK.md`.
- Aset dibuat oleh `tools/build_raka_chibi.py` dan `tools/build_hana_chibi.py`; ubah skripnya, jangan PNG-nya.
- Sebelum commit, jalankan `python3 tools/cek_aturan.py` sampai lolos.
- Latar dibuat oleh `tools/build_asakusa.py`, jendela interaksi oleh `tools/build_popup.py`; setelah aset apa pun berubah, jalankan `tools/build_demo_chibi.py` agar `demo/chibi.html` ikut diperbarui.
- Cerita 15 detik diatur di `CER` dalam `demo/chibi_template.html`; render dengan `tools/musik_cerita.py` lalu `tools/render_cerita.js`.
