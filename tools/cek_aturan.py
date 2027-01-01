"""Periksa aset Raka chibi terhadap docs/ATURAN_GERAK.md. Keluar dengan kode 1 bila ada yang melanggar."""
import json, sys
from PIL import Image
from build_raka_chibi import OUT, SK3, TERANG, load, px
meta = json.loads((OUT/"raka_chibi.json").read_text()); sheet = Image.open(OUT/"raka_chibi_sheet.png").convert("RGBA")
src = load(); warna = {c for f in src for _, c in f.getcolors(4096)}; gagal = []
def cek(ok, pesan):
    if not ok: gagal.append(pesan)
CONDONG = ("kaget", "intip", "endap", "tarik")   # kepala boleh bergeser utuh ke samping paling banyak 4 px
def kepala(im, d=0, k=0): return [im.getpixel((x+k, y+d)) for y in range(0, 24) for x in range(24, 54)]
klip = {n: [sheet.crop((i*64, c["row"]*64, i*64+64, c["row"]*64+64)) for i in range(len(c["ticks"]))] for n, c in meta["clips"].items()}
cek(meta["pivot"] == {"x": 34, "y": 64}, "pivot berubah")
for n, F in klip.items():
    for i, f in enumerate(F, 1):
        cek(f.getbbox()[3] == 64, f"{n} {i}: telapak tidak di garis tanah")
        cek({c for _, c in f.getcolors(4096)} <= warna, f"{n} {i}: ada warna di luar sumber")
        if n != "senang": cek(any(kepala(f, d, k) == kepala(src[0]) for d in range(3 if n in ("doa", *CONDONG) else 2) for k in (range(-4, 5) if n in CONDONG else (0,))), f"{n} {i}: kepala berubah")
cek([f.tobytes() for f in klip["senang"]] == [f.tobytes() for f in src], "senang berbeda dari sumber")
W = klip["walk"]; cek(meta["clips"]["walk"]["ticks"] == [2]*6 and meta["walk_px_per_s"] == 36, "tempo jalan berubah")
for i, f in enumerate(W, 1):
    jauh = sum(c == SK3 and x >= 45 and 41 <= y <= 52 for (x, y), c in px(f).items())
    cek((jauh > 0) == (i in (1, 2, 6)), f"walk {i}: lengan jauh {'terlihat' if jauh else 'hilang'}, seharusnya sebaliknya")
    terang = [x for (x, y), c in px(f).items() if c == TERANG and y >= 56]; gesper = [x for (x, y), c in px(f).items() if c == (248, 180, 51, 255) and y >= 57]
    cek(bool(terang) and max(terang)-min(terang) <= 4, f"walk {i}: bot jauh tidak lebih gelap dari bot dekat")
    if gesper: cek(sum(terang)/max(1, len(terang)) > sum(gesper)/len(gesper), f"walk {i}: ujung bot dekat menunjuk ke belakang")
    cek(kepala(f, i in (1, 4)) == kepala(src[0]), f"walk {i}: naik turun badan salah")
from build_raka_chibi import DOA, SK
def tangkup(f, b, x0):                     # telapak dekat dan jauh berdampingan di depan dada
    p = px(f); return any(p.get((x, y)) == SK and p.get((x+1, y)) == SK3 for x in range(x0, x0+4) for y in range(37+b, 44+b))
for i, (f, q) in enumerate(zip(klip["doa"], DOA), 1): cek(q[2] < 2 or tangkup(f, q[0], 37), f"doa {i}: telapak tidak menangkup")
# Hana: aturan yang sama, tanpa pemeriksaan kepala dan bot khusus Raka
from build_hana_chibi import OUT as HANA, KR2
hm = json.loads((HANA/"hana_chibi.json").read_text()); hs = Image.open(HANA/"hana_chibi_sheet.png").convert("RGBA"); nh = 0
cek(all(hm[k] == meta[k] for k in ("pivot", "walk_px_per_s", "frame", "tick_ms")) and hm["clips"]["walk"] == meta["clips"]["walk"], "hana: pivot atau tempo berbeda dari Raka")
for n, c in hm["clips"].items():
    for i in range(len(c["ticks"])):
        f = hs.crop((i*64, c["row"]*64, i*64+64, c["row"]*64+64)); b = f.getbbox(); nh += 1
        cek(b[3] == 64, f"hana {n} {i+1}: telapak tidak di garis tanah"); cek(b[0] > 0 and b[1] > 0 and b[2] < 64, f"hana {n} {i+1}: terpotong tepi kanvas {b}")
        cek({k for _, k in f.getcolors(4096)} <= warna, f"hana {n} {i+1}: ada warna di luar palet Raka")
        if n == "doa": cek(DOA[i][2] < 2 or tangkup(f, DOA[i][0], 37), f"hana doa {i+1}: telapak tidak menangkup")
        if n == "walk":
            jauh = any(k == KR2 and x >= 46 and 38 <= y <= 50 for (x, y), k in px(f).items()); cek(jauh == (i in (0, 1, 5)), f"hana walk {i+1}: lengan jauh salah lapisan")
# Tiga tingkat: pendukung dan figuran lebih tenang dari Raka (54) dan Hana (46), tetapi tidak polos; merah terang dan emas hanya untuk tokoh utama
KISAH = OUT.parent/"kisah"; km = json.loads((KISAH/"kisah.json").read_text()); nk = 0
def rinci(f):
    p = px_(f); return len(set(p.values())), 100*sum(p.get((x+1, y), c) != c for (x, y), c in p.items())/max(1, len(p))
def px_(f): return {(x, y): f.getpixel((x, y)) for y in range(f.height) for x in range(f.width) if f.getpixel((x, y))[3]}
TINGKAT = {"nelayan_a": (22, 32, 45), "nelayan_b": (22, 32, 45), "kepala_desa": (18, 30, 45), "biksu": (18, 26, 45), "anak_a": (16, 24, 36), "anak_b": (16, 24, 36)}
for n, (wm, lo, hi) in TINGKAT.items():
    ks = Image.open(KISAH/f"{n}.png").convert("RGBA")
    cek(len(set(c for _, c in ks.getcolors(1 << 20))) > wm, f"{n}: kurang dari {wm} warna")
    for k, c in km["characters"][n]["clips"].items():
        for i in range(len(c["ticks"])):
            f = ks.crop((i*96, c["row"]*72, i*96+96, c["row"]*72+72)); b = f.getbbox(); w, d = rinci(f); nk += 1
            if (n, k) == ("biksu", "tidur"):                                               # kepala, leher dan badan harus menyambung: tiap kolom dari kepala sampai selimut berisi di poros badan
                cek(all(f.getpixel((x, y))[3] for x in range(8, 88) for y in range(54, 61)), f"{n} {k} {i+1}: ada celah antara kepala dan badan"); cek(b[0] > 0 and b[2] < 96 and b[3] == 72, f"{n} {k} {i+1}: terpotong {b}"); continue
            lo = 16 if n == "biksu" else lo                                                 # alas dan selimut polos ikut terhitung
            cek(lo <= d <= hi, f"{n} {k} {i+1}: di luar tingkatnya (kepadatan {d:.0f}, batas {lo}-{hi})"); cek((b[3] == 72 or k == "senang") and b[0] > 0 and b[1] > 0 and b[2] < 96, f"{n} {k} {i+1}: terpotong atau melayang {b}")
            cek(not any(r > 200 and g < 75 and bl < 75 for r, g, bl, _ in px_(f).values()), f"{n} {k} {i+1}: memakai merah terang milik tokoh utama")
# Ranjang biksu: ujung kaki, bantal kiri dan alas diam di tempat dari tidur sampai berdoa
ks = Image.open(KISAH/"biksu.png").convert("RGBA"); KB = km["characters"]["biksu"]["clips"]; acuan = None
for k in ("tidur", "bangun", "doa"):
    for i in range(len(KB[k]["ticks"])):
        f = ks.crop((i*96, KB[k]["row"]*72, i*96+96, KB[k]["row"]*72+72)); q = (f.crop((88, 46, 96, 62)).tobytes(), f.crop((0, 68, 16, 72)).tobytes()); acuan = acuan or q; cek(q == acuan, f"biksu {k} {i+1}: ranjang atau kaki bergeser")
print("\n".join("GAGAL "+g for g in gagal) or f"Lolos: {sum(map(len, klip.values()))+nh+nk} frame sesuai aturan"); sys.exit(bool(gagal))
