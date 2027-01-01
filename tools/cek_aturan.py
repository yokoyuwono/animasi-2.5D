"""Periksa aset Raka chibi terhadap docs/ATURAN_GERAK.md. Keluar dengan kode 1 bila ada yang melanggar."""
import json, sys
from PIL import Image
from build_raka_chibi import OUT, SK3, TERANG, load, px
meta = json.loads((OUT/"raka_chibi.json").read_text()); sheet = Image.open(OUT/"raka_chibi_sheet.png").convert("RGBA")
src = load(); warna = {c for f in src for _, c in f.getcolors(4096)}; gagal = []
def cek(ok, pesan):
    if not ok: gagal.append(pesan)
def kepala(im, d=0): return [im.getpixel((x, y+d)) for y in range(0, 24) for x in range(24, 54)]
klip = {n: [sheet.crop((i*64, c["row"]*64, i*64+64, c["row"]*64+64)) for i in range(len(c["ticks"]))] for n, c in meta["clips"].items()}
cek(meta["pivot"] == {"x": 34, "y": 64}, "pivot berubah")
for n, F in klip.items():
    for i, f in enumerate(F, 1):
        cek(f.getbbox()[3] == 64, f"{n} {i}: telapak tidak di garis tanah")
        cek({c for _, c in f.getcolors(4096)} <= warna, f"{n} {i}: ada warna di luar sumber")
        if n != "senang": cek(any(kepala(f, d) == kepala(src[0]) for d in (0, 1)), f"{n} {i}: kepala berubah")
cek([f.tobytes() for f in klip["senang"]] == [f.tobytes() for f in src], "senang berbeda dari sumber")
W = klip["walk"]; cek(meta["clips"]["walk"]["ticks"] == [2]*6 and meta["walk_px_per_s"] == 36, "tempo jalan berubah")
for i, f in enumerate(W, 1):
    jauh = sum(c == SK3 and x >= 45 and 41 <= y <= 52 for (x, y), c in px(f).items())
    cek((jauh > 0) == (i in (1, 2, 6)), f"walk {i}: lengan jauh {'terlihat' if jauh else 'hilang'}, seharusnya sebaliknya")
    terang = [x for (x, y), c in px(f).items() if c == TERANG and y >= 56]; gesper = [x for (x, y), c in px(f).items() if c == (248, 180, 51, 255) and y >= 57]
    cek(bool(terang) and max(terang)-min(terang) <= 4, f"walk {i}: bot jauh tidak lebih gelap dari bot dekat")
    if gesper: cek(sum(terang)/max(1, len(terang)) > sum(gesper)/len(gesper), f"walk {i}: ujung bot dekat menunjuk ke belakang")
    cek(kepala(f, i in (1, 4)) == kepala(src[0]), f"walk {i}: naik turun badan salah")
print("\n".join("GAGAL "+g for g in gagal) or f"Lolos: {sum(map(len, klip.values()))} frame sesuai aturan"); sys.exit(bool(gagal))
