"""Art jendela interaksi bertema gerbang Kaminarimon. Skala piksel sama dengan karakter dan latar."""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw
import build_asakusa as B
from build_asakusa import R, atap, lampion, GELAP, MERAH, MERAH2, GENTENG, GENTENG2, KRIM, TEAL, SAK, SAK2, SAK3, LAMPU
from huruf_piksel import tulis, lebar, bungkus
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT/"concepts/popup_gerbang"
TINTA, PERNIS, TERANG, EMAS, EMAS2, KERTAS, KERTAS2, KERTAS3 = "#33082a", "#b9473f", "#dc6a55", "#f0b64e", "#a86f3c", "#f6e2bf", "#eed3a8", "#d9b184"

def kotak(d, x, y, w, h, bingkai=None):
    """Bingkai 9 bagian: garis tepi, pernis merah, lis emas, kertas washi."""
    dasar, hi, lo = bingkai or (PERNIS, TERANG, MERAH2)
    R(d, x+1, y, w-2, h, TINTA); R(d, x, y+1, w, h-2, TINTA)
    R(d, x+1, y+1, w-2, h-2, dasar); R(d, x+1, y+1, w-2, 1, hi); R(d, x+1, y+1, 1, h-2, hi)
    R(d, x+1, y+h-2, w-2, 1, lo); R(d, x+w-2, y+1, 1, h-2, lo)
    if bingkai:                                                                # serat kayu
        for i in range(x+9, x+w-9, 13): R(d, i, y+3, 7, 1, lo); R(d, i-3, y+h-4, 8, 1, lo)
        for j in range(y+14, y+h-14, 15): R(d, x+3, j, 1, 8, lo); R(d, x+w-4, j-4, 1, 8, lo)
    R(d, x+5, y+5, w-10, h-10, TINTA); R(d, x+6, y+6, w-12, h-12, EMAS); R(d, x+7, y+7, w-14, h-14, KERTAS)
    R(d, x+7, y+7, w-14, 1, KERTAS3); R(d, x+7, y+7, 1, h-14, KERTAS2)
    for j in range(3):                                                        # ombak seigaiha samar di dasar kertas
        yy = y+h-9-j*4
        for i in range(x+8+(j % 2)*5, x+w-15, 10):
            for a in range(0, 181, 12):
                for r in (5, 2):
                    px, py = round(i+5+r*math.cos(math.radians(a))), round(yy-r*math.sin(math.radians(a)))
                    if x+7 < px < x+w-8 and py > y+8: d.point((px, py), fill=KERTAS2)
def sudut(d, x, y, w, h):
    """Siku emas berpaku di empat sudut."""
    for sx in (0, 1):
        for sy in (0, 1):
            P = lambda i, j, c: d.point((x+i if not sx else x+w-1-i, y+j if not sy else y+h-1-j), fill=c)
            for i in range(-1, 12):
                for j in range(-1, 12):
                    if (i < 6 or j < 6) and i+j < 15 and not (i == j == -1): P(i, j, TINTA)
            for i in range(0, 11):
                for j in range(0, 11):
                    if (i < 5 or j < 5) and i+j < 13 and not (i == j == 0): P(i, j, EMAS if min(i, j) < 3 else EMAS2)
            for q in ((2, 2), (8, 2), (2, 8)): P(*q, TINTA); P(q[0]+1, q[1], "#fbe0a0")
def atap_jendela(d, x, y, w):
    cx = x+w//2; h = 13; R(d, cx-w//2+15, y-3, w-30, 4, TINTA); R(d, cx-w//2+16, y-2, w-32, 3, GENTENG2)
    atap(d, cx, y, w//2-20, w//2+7, h)
    for i in range(cx-w//2+4, cx+w//2-3, 7): R(d, i, y+5, 1, h-6, GENTENG2)
    R(d, cx-w//2-6, y+h, w+12, 1, TINTA); R(d, cx-w//2+1, y+h+1, w-2, 3, MERAH2)
    for i in range(cx-w//2+4, cx+w//2-5, 7): R(d, i, y+h+1, 3, 2, KRIM)
def papan(d, cx, y, t, dasar="#4a1d3f"):
    w = lebar(t)+22; x = cx-w//2; R(d, x, y, w, 15, TINTA); R(d, x+1, y+1, w-2, 13, EMAS); R(d, x+2, y+2, w-4, 11, TINTA); R(d, x+3, y+3, w-6, 9, dasar)
    for q in (x+6, x+w-9): R(d, q, y+6, 3, 3, EMAS); d.point((q+1, y+7), fill=TINTA)
    tulis(d, cx-lebar(t)//2, y+4, t, "#fbe0a0", "#7a3a3c")
def tombol(d, x, y, w, t, mode="biasa", h=15):
    """biasa, pilih, tekan: bentuk papan doa (ema)."""
    dy = 1 if mode == "tekan" else 0; c, hi, lo, tx = {"biasa": ("#c98f62", "#e6b583", "#93603f", TINTA), "pilih": (PERNIS, TERANG, MERAH2, "#fff3d6"), "tekan": (MERAH2, MERAH2, "#5a2238", KRIM)}[mode]
    k = h-1; tepi = EMAS if mode == "pilih" else TINTA
    if not dy: R(d, x+1, y+k, w-2, 1, TINTA)
    R(d, x+1, y+dy, w-2, k, tepi); R(d, x, y+1+dy, w, k-2, tepi)
    R(d, x+1, y+1+dy, w-2, k-2, c); R(d, x+1, y+1+dy, w-2, 1, hi); R(d, x+1, y+k-2+dy, w-2, 1, lo)
    tulis(d, x+(w-lebar(t))//2+(4 if mode == "pilih" else 0), y+(k-6)//2+dy, t, tx)
    if mode == "pilih": sakura(d, x+8, y+k//2)
def sakura(d, x, y, c=SAK3):
    G = ("...##...", "..####..", "##.##.##", "###**###", ".##**##.", "..####..", ".##..##.", ".##..##.")
    for j, r in enumerate(G):
        for i, k in enumerate(r):
            if k != ".": d.point((x-4+i, y-4+j), fill=c if k == "#" else MERAH)
def ranting(d, x, y, s=1):
    for i in range(34): R(d, x+s*i, y-round(i*.35+2*math.sin(i/6)), 1, 2 if i < 20 else 1, "#4a2a3c")
    for i, j, r in ((4, 1, 3), (11, -5, 4), (18, -4, 3), (22, -11, 4), (29, -10, 3), (33, -15, 2)):
        for c, o in ((SAK, 0), (SAK2, 1), (SAK3, 2)):
            if r-o > 0: d.ellipse((x+s*i-r+o, y+j-r, x+s*i+r-o, y+j+r-2*o), fill=c)
def lampion_gantung(d, x, y):
    R(d, x, y, 1, 5, TINTA); lampion(d, x, y+5, 15, 18, "#c9503f", "#f08a5c"); R(d, x-2, y+9, 5, 9, LAMPU); R(d, x-1, y+10, 1, 7, MERAH2); R(d, x+1, y+10, 1, 7, MERAH2)
    R(d, x, y+23, 1, 3, EMAS); R(d, x-1, y+26, 3, 5, "#c9503f")

LAP = [(p, f()) for _, p, f in B.LAPIS]
def dunia(cam, w=320, depan=True):
    o = Image.new("RGBA", (w, B.TINGGI))
    for p, im in LAP:
        if p > 1: B.tempel(o, cam)
        if p > 1 and not depan: continue
        k = round(p*cam) % 720; o.alpha_composite(im.crop((k, 0, min(720, k+w), B.TINGGI)))
        if k+w > 720: o.alpha_composite(im.crop((0, 0, k+w-720, B.TINGGI)), (720-k, 0))
    return o
def ilustrasi(w, h, atas=50):
    """Lampion raksasa dari dekat, disusun dari latar yang sama."""
    o = Image.new("RGBA", (w, h)); s = dunia(250-w//2, w, False); o.alpha_composite(s.crop((0, atas+B.OFF, w, atas+B.OFF+h)))
    return o
def bingkai_gambar(im, d, x, y, w, h, atas=50, gambar=None):
    R(d, x-3, y-3, w+6, h+6, TINTA); R(d, x-2, y-2, w+4, h+4, EMAS2); R(d, x-2, y-2, w+4, 1, EMAS); R(d, x-2, y-2, 1, h+4, EMAS); R(d, x-1, y-1, w+2, h+2, TINTA)
    im.alpha_composite(gambar or ilustrasi(w, h, atas), (x, y))
# ---- barang toko, sel 34x32, garis tepi gelap penuh seperti karakter ----
def _tepi(im):
    o = Image.new("RGBA", im.size); a = im.getchannel("A").load(); p = o.load()
    for y in range(im.height):
        for x in range(im.width):
            if not a[x, y] and any(0 <= x+i < im.width and 0 <= y+j < im.height and a[x+i, y+j] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): p[x, y] = (51, 8, 42, 255)
    o.alpha_composite(im); return o
def _mangkuk(c, hi, lo, kuah, kuah2):
    im = Image.new("RGBA", (34, 32)); d = ImageDraw.Draw(im)
    for j in range(15): k = round(14*(1-(j/15)**2.4)); R(d, 17-k, 14+j, 2*k, 1, c); R(d, 17-k, 14+j, 2, 1, lo); R(d, 17+k-5, 14+j, 3, 1, hi)
    R(d, 11, 28, 12, 2, lo); d.ellipse((2, 7, 31, 20), fill=c); d.ellipse((2, 7, 31, 19), fill=hi); d.ellipse((4, 8, 29, 18), fill=kuah2); d.ellipse((5, 9, 28, 18), fill=kuah)
    for i in range(7, 27, 4): R(d, i, 21, 2, 2, KRIM)
    return im, d
def ramen_shoyu():
    im, d = _mangkuk("#b9473f", "#dc6a55", "#7d3d4c", "#b5683a", "#8c4a30")
    for i in range(4): d.line((8+i*3, 16-i % 2, 15+i*3, 13+i % 2), fill="#f6d98f")
    R(d, 22, 2, 6, 11, "#2f4a44"); R(d, 22, 2, 1, 11, "#4f6f62"); R(d, 19, 4, 4, 9, "#3b5a50")                       # nori
    d.ellipse((6, 9, 13, 14), fill="#fff3d6"); d.ellipse((8, 10, 11, 13), fill="#f0a03c")                             # telur
    d.ellipse((13, 7, 20, 12), fill="#d98a78"); d.ellipse((15, 8, 18, 10), fill="#f4c0a6")                            # daging
    for x, y in ((14, 15), (19, 16), (23, 14), (17, 14), (10, 16)): R(d, x, y, 2, 1, "#7fb069")
    return _tepi(im)
def ramen_miso():
    im, d = _mangkuk("#3f6f8c", "#6fa3b8", "#2c4a68", "#e0943c", "#b86a30")
    for i in range(4): d.line((7+i*4, 17-i % 2, 14+i*4, 14+i % 2), fill="#ffe3a0")
    for x, y in ((8, 11), (10, 10), (11, 12), (13, 11), (9, 13), (12, 9), (14, 13)): R(d, x, y, 2, 2, "#ffd24a")     # jagung
    R(d, 15, 7, 7, 5, "#fff0b0"); R(d, 15, 11, 7, 1, "#e8c468")                                                      # mentega
    d.ellipse((21, 8, 28, 14), fill="#fff3d6"); R(d, 24, 10, 2, 1, "#ec7f95"); R(d, 23, 11, 1, 1, "#ec7f95"); R(d, 25, 12, 1, 1, "#ec7f95")  # narutomaki
    for x, y in ((18, 14), (22, 16), (15, 16)): R(d, x, y, 2, 1, "#7fb069")
    return _tepi(im)
def _dango(W, saus=None):
    im = Image.new("RGBA", (34, 32)); d = ImageDraw.Draw(im)
    for o in (0, 1): d.line((3+o, 29, 30+o, 2), fill="#c98f62" if o else "#93603f")
    for (x, y), (c, hi, lo) in zip(((12, 20), (18, 14), (24, 8)), W):
        d.ellipse((x-5, y-5, x+5, y+5), fill=lo); d.ellipse((x-5, y-5, x+4, y+4), fill=c); d.ellipse((x-3, y-4, x-1, y-2), fill=hi)
        d.arc((x-5, y-5, x+5, y+5), 20, 80, fill=lo)
        if saus: d.chord((x-5, y-5, x+5, y+5), 150, 350, fill=saus[0]); R(d, x-3, y, 2, 3, saus[0]); R(d, x+2, y-1, 2, 2, saus[0]); R(d, x-2, y-4, 3, 1, saus[1])
    return _tepi(im)
def dango_mitarashi(): return _dango([("#f2d6a0", "#fff0cc", "#c99a5e")]*3, ("#a8582c", "#f0b064"))
def dango_hanami(): return _dango([("#9cc07a", "#cfe3a8", "#6f9858"), ("#fbeedd", "#ffffff", "#d9bfae"), ("#f09bb0", "#ffd0d8", "#c76e8c")])
def kipas():
    im = Image.new("RGBA", (34, 32)); d = ImageDraw.Draw(im)
    R(d, 16, 21, 3, 10, "#c98f62"); R(d, 16, 21, 1, 10, "#93603f"); d.ellipse((5, 1, 29, 23), fill="#2c5f6e"); d.ellipse((6, 2, 28, 22), fill="#4f93a0")
    for a in range(-70, 71, 20): d.line((17, 22, 17+round((10+8*math.cos(math.radians(a)))*math.sin(math.radians(a))*.85), 22-round((10+8*math.cos(math.radians(a)))*math.cos(math.radians(a)))), fill="#458592")
    d.ellipse((6, 2, 28, 22), outline="#f6e2bf"); sakura(d, 13, 9, "#ffc9d2"); sakura(d, 21, 14, "#fff0ee"); R(d, 20, 6, 2, 2, "#ffc9d2"); R(d, 11, 16, 2, 2, "#ffc9d2"); R(d, 14, 21, 7, 2, EMAS)
    return _tepi(im)
def daruma():
    im = Image.new("RGBA", (34, 32)); d = ImageDraw.Draw(im)
    d.ellipse((4, 2, 30, 30), fill="#8c2f3a"); d.ellipse((4, 1, 29, 28), fill="#c9413c"); d.ellipse((7, 3, 14, 8), fill="#e8705c"); R(d, 9, 28, 16, 2, "#701f34")
    d.ellipse((9, 6, 26, 19), fill="#f6d9b4"); R(d, 11, 9, 5, 2, TINTA); R(d, 20, 9, 5, 2, TINTA); R(d, 10, 10, 1, 2, TINTA); R(d, 25, 10, 1, 2, TINTA)
    d.ellipse((11, 11, 16, 15), fill="#ffffff"); d.ellipse((19, 11, 24, 15), fill="#ffffff"); R(d, 13, 12, 2, 2, TINTA); R(d, 21, 12, 2, 2, TINTA); R(d, 17, 14, 2, 2, "#d99a78"); R(d, 15, 17, 6, 1, "#a8453c")
    for x, s in ((8, 1), (26, -1)): d.line((x, 20, x+s*3, 25), fill=EMAS); d.line((x-s*2, 19, x-s, 23), fill=EMAS)
    d.ellipse((14, 21, 20, 26), outline=EMAS); R(d, 17, 23, 1, 2, EMAS)
    return _tepi(im)
KAYU_B = ("#9a6246", "#c98f62", "#6b3d38")
TOKO = [  # id, x di jalan, judul, teks, warna papan, warna tirai, [(tombol, kalimat hasil, gambar)]
    ("ramen", 463, "Kedai Ramen", "Kuahnya direbus pelan sejak pagi. Silakan duduk, mau ramen yang mana?", "#2c4a5c", ("#8a4a66", "#a8627c"), [("Shoyu", "mendapat ramen shoyu", ramen_shoyu), ("Miso", "mendapat ramen miso", ramen_miso)]),
    ("dango", 625, "Warung Dango", "Kue beras kenyal, tiga butir satu tusuk. Baru saja matang, lho!", "#5d3a58", ("#3d7480", "#5d98a0"), [("Mitarashi", "mendapat dango mitarashi", dango_mitarashi), ("Hanami", "mendapat dango hanami", dango_hanami)]),
    ("oleh_oleh", 41, "Oleh-oleh Asakusa", "Bawa pulang kenangan dari Asakusa. Daruma dipercaya membawa keberuntungan.", "#5d3a58", ("#3d7480", "#5d98a0"), [("Kipas", "mendapat kipas", kipas), ("Daruma", "mendapat daruma", daruma)])]
def meja(t, pilih):
    """Ilustrasi 112x80: isi toko dengan dua barang di meja; barang terpilih diberi nampan merah dan cahaya."""
    id, _, _, _, _, tirai, barang = t; im = Image.new("RGBA", (112, 80)); d = ImageDraw.Draw(im)
    R(d, 0, 0, 112, 80, "#d99a62")
    for i in range(0, 112, 14): R(d, i, 0, 1, 60, "#b87850"); R(d, i+1, 0, 1, 60, "#e8b27a")
    R(d, 0, 30, 112, 3, "#7d4a3c"); R(d, 0, 30, 112, 1, "#a8684c")                        # rak belakang
    for i in range(4, 108, 9):
        k = (i*7) % 4
        if id == "ramen": (R(d, i, 23, 6, 7, ("#f3d9b8", "#6f9aa0", "#c96f62", "#f3d9b8")[k]), R(d, i, 25, 6, 1, "#a8453c" if k != 2 else "#f3d9b8"))
        elif id == "dango": (R(d, i+1, 20, 1, 10, "#93603f"), [d.ellipse((i-1, 19+q*4, i+3, 23+q*4), fill=c) for q, c in enumerate(("#f09bb0", "#fbeedd", "#9cc07a"))])
        else: (d.ellipse((i, 22, i+6, 29), fill=("#c9413c", "#dba25f", "#4f93a0", "#8a4a66")[k]), R(d, i+2, 24, 3, 2, "#f6d9b4"))
    for i in range(7):                                                                    # tirai
        R(d, i*16, 0, 15, 15-(i % 2), tirai[0]); R(d, i*16+1, 0, 2, 14-(i % 2), tirai[1]); R(d, i*16+15, 0, 1, 14, TINTA); R(d, i*16+5, 5, 5, 4, KRIM) if i % 2 else None
    R(d, 0, 0, 112, 2, TINTA)
    R(d, 0, 58, 112, 22, "#8c5340"); R(d, 0, 58, 112, 2, "#c98f62"); R(d, 0, 60, 112, 1, "#6b3d38")
    for i in range(6, 112, 22): R(d, i, 68, 14, 1, "#774436")
    for i, (_, _, f) in enumerate(barang):
        cx = 30+i*52; on = i == pilih; y = 33-(3 if on else 0)
        if on:
            for j in range(-24, 25):
                for q in range(-22, 23):
                    v = 1-math.hypot(j/24, q/22)
                    if v > 0 and (v*3+((j*3+q*5) % 4)/4) > 1 and 15 <= 46+q < 58: d.point((cx+j, 46+q), fill="#ffe0a0" if v > .45 else "#f3bd7c")
            R(d, cx-21, 62, 42, 5, TINTA); R(d, cx-20, 62, 40, 4, PERNIS); R(d, cx-20, 62, 40, 1, TERANG)
        R(d, cx-15, 65 if not on else 61, 30, 1, "#5a3040"); im.alpha_composite(f(), (cx-17, y+1))
        if id == "ramen":
            for k, h in ((-7, 0), (1, 3), (8, 1)):
                for j in range(12): R(d, cx+k+round(1.2*math.sin(j*.5+k)), y-j+3-h, 2 if 2 < j < 8 else 1, 1, "#fff3e0" if j < 8 else "#f6d3a8")
    return im
def jendela_toko(t, pilih=0, tekan=False):
    im = Image.new("RGBA", (172, 244)); d = ImageDraw.Draw(im); x, y, w, h = 10, 20, 152, 216
    kotak(d, x, y, w, h, KAYU_B); sudut(d, x, y, w, h); atap_jendela(d, x, 5, w); papan(d, x+w//2, 17, t[2], t[4])
    bingkai_gambar(im, d, 30, 42, 112, 80, gambar=meja(t, pilih)); d = ImageDraw.Draw(im); B_ = bungkus(t[3], 120); assert len(B_) <= 4, B_
    for i, b in enumerate(B_): tulis(d, 27, 130+i*11, b, TINTA)
    for i in range(27, 145, 4): R(d, i, 177, 2, 1, KERTAS3)
    sakura(d, 86, 177)
    for i, (n, q) in enumerate(zip([b[0] for b in t[6]]+["Nanti saja"], TOMBOL)): tombol(d, *q[:3], n, mode(i, pilih, tekan), q[3])
    return im
# ---- makanan di tangan, sel 18x16; titik pegang = tengah bawah ----
def genggam(j):
    im = Image.new("RGBA", (18, 16)); d = ImageDraw.Draw(im)
    if j < 2:
        c, hi, lo, k = (("#b9473f", "#dc6a55", "#7d3d4c", "#b5683a"), ("#3f6f8c", "#6fa3b8", "#2c4a68", "#e0943c"))[j]
        for i in range(7): w = (7, 7, 6, 6, 5, 4, 3)[i]; R(d, 9-w, 8+i, 2*w, 1, c); R(d, 9-w, 8+i, 1, 1, lo); R(d, 9+w-2, 8+i, 1, 1, hi)
        R(d, 2, 7, 14, 1, hi); R(d, 3, 6, 12, 2, k); R(d, 4, 6, 3, 1, "#fff3d6"); R(d, 8, 6, 3, 1, "#f6d98f"); R(d, 12, 3, 2, 4, "#3b5a50") if j == 0 else R(d, 12, 6, 2, 1, "#ffd24a")
    else:
        W = ["#e9c48a"]*3 if j == 2 else ["#9cc07a", "#fbeedd", "#f09bb0"]; d.line((6, 14, 16, 1), fill="#c98f62")
        for i, c in enumerate(W):                                              # tusuk miring, butir di luar siluet tangan
            a, b = 7+i*3, 9-i*4; R(d, a, b-1, 4, 5, c); R(d, a-1, b, 6, 3, c); R(d, a, b-1, 2, 1, "#fff6e0"); j == 2 and (R(d, a, b-1, 4, 3, "#85421f"), R(d, a-1, b, 2, 2, "#85421f"), R(d, a, b-1, 2, 1, "#d98a4a"))
    return _tepi(im)
# ---- tas barang ----
KET = [("Ramen Shoyu", "Kuah kecap asin yang bening dan gurih."), ("Ramen Miso", "Kuah miso kental dengan jagung dan mentega."), ("Dango Mitarashi", "Dibakar, lalu disiram saus kecap manis."),
       ("Dango Hanami", "Tiga warna, teman melihat bunga sakura."), ("Kipas", "Bergambar sakura. Sejuk untuk sore hari."), ("Daruma", "Boneka harapan dari Jepang. Tidak mudah jatuh!")]
LACI = [[28+i*40, 43+j*39, 36, 36] for j in range(2) for i in range(3)]
def jendela_tas():
    im = Image.new("RGBA", (172, 244)); d = ImageDraw.Draw(im); x, y, w, h = 10, 20, 152, 216
    kotak(d, x, y, w, h, ("#4f4a86", "#7f78b5", "#332e5c")); sudut(d, x, y, w, h); atap_jendela(d, x, 5, w); papan(d, x+w//2, 17, "Tas Barang", "#332e5c")
    for a, b, p, q in LACI: R(d, a, b, p, q, TINTA); R(d, a+1, b+1, p-2, q-2, "#dcb98a"); R(d, a+1, b+1, p-2, 2, "#b98f66"); R(d, a+1, b+1, 1, q-2, "#b98f66"); R(d, a+1, b+q-2, p-2, 1, KERTAS)
    for i in range(27, 145, 4): R(d, i, 177, 2, 1, KERTAS3)
    sakura(d, 86, 177); return im
def teks_gambar(t, w, judul=None, warna=TINTA):
    B_ = bungkus(t, w); n = len(B_)+bool(judul); im = Image.new("RGBA", (max(map(lebar, B_+([judul] if judul else [])))+1, n*11)); d = ImageDraw.Draw(im)
    if judul: tulis(d, 0, 0, judul, "#a5322f")
    for i, b in enumerate(B_): tulis(d, 0, (i+bool(judul))*11, b, warna)
    return im
CERITA = ["Hana, lihat! Itu Skytree, tingginya 634 meter!", "Ini Kaminarimon, gerbang menuju kuil Senso-ji.", "Kuil tertua di Tokyo. Ayo kita berdoa!", "Lalu makan dango bersama!"]
def mode(i, pilih, tekan): return "biasa" if i != pilih else "tekan" if tekan else "pilih"
TEKS = "Gerbang Petir, pintu masuk menuju kuil Senso-ji. Tinggi lampionnya hampir 4 meter."

LAMPION = [[5, 18], [166, 18]]                 # digambar terpisah di web supaya bisa bergoyang
TOMBOL = [[27, 183, 57, 20], [88, 183, 57, 20], [27, 207, 118, 20]]
def jendela_tinggi(pilih=0, tekan=False):
    """Jendela potret untuk layar 9:16."""
    im = Image.new("RGBA", (172, 244)); d = ImageDraw.Draw(im); x, y, w, h = 10, 20, 152, 216
    kotak(d, x, y, w, h); sudut(d, x, y, w, h); atap_jendela(d, x, 5, w); papan(d, x+w//2, 17, "Gerbang Kaminarimon")
    bingkai_gambar(im, d, 30, 42, 112, 80); d = ImageDraw.Draw(im)
    for i, b in enumerate(bungkus(TEKS, 118)): tulis(d, 27, 130+i*11, b, TINTA)
    for i in range(27, 145, 4): R(d, i, 177, 2, 1, KERTAS3)
    sakura(d, 86, 177)
    for i, (t, q) in enumerate(zip(("Masuk", "Berdoa", "Nanti saja"), TOMBOL)): tombol(d, *q[:3], t, mode(i, pilih, tekan), q[3])
    ranting(d, 1, 241); return im
def ajakan(t="Lihat", k="E"):
    """Gelembung kecil di atas kepala saat dekat objek."""
    w = lebar(t)+29 if k else lebar(t)+24; im = Image.new("RGBA", (w, 24)); d = ImageDraw.Draw(im); R(d, 1, 0, w-2, 18, TINTA); R(d, 0, 1, w, 16, TINTA); R(d, 1, 1, w-2, 16, EMAS); R(d, 2, 2, w-4, 14, KERTAS); R(d, 2, 15, w-4, 1, KERTAS3)
    for j in range(5): R(d, w//2-4+j, 17+j, 9-2*j, 1, TINTA); j < 4 and R(d, w//2-3+j, 16+j, max(1, 7-2*j), 1, EMAS if j == 0 else KERTAS)
    if not k: sakura(d, 10, 9, SAK2); tulis(d, 17, 5, t, TINTA); return im
    R(d, 5, 3, 11, 12, TINTA); R(d, 6, 4, 9, 9, PERNIS); R(d, 6, 4, 9, 1, TERANG); tulis(d, 9, 5, k, "#fff3d6"); tulis(d, 21, 5, t, TINTA); return im
def tokoh(n, i=0): return Image.open(ROOT/f"assets/characters/{n}_chibi/{n}_chibi_sheet.png").crop((i*64, 0, i*64+64, 64))
def adegan(cam, w, X, gelap=False):
    o = dunia(cam, w); d = ImageDraw.Draw(o)
    for n, x in X: d.ellipse((x-14, 237, x+13, 243), fill="#6d587c"); o.alpha_composite(tokoh(n), (x-34, 176))
    if gelap: o.alpha_composite(Image.new("RGBA", o.size, (43, 20, 60, 150)))
    return o

def aset():
    """Aset untuk web: lembar 6 keadaan (3 pilihan x terpilih/ditekan) per ukuran, dan gelembung ajakan."""
    import json
    A = ROOT/"assets/ui/popup"; A.mkdir(parents=True, exist_ok=True)
    M = {"lanterns": LAMPION, "windows": [], "prompts": {}, "items": {"file": "barang.png", "w": 34, "h": 32}}
    J = [("gerbang", 250, "Gerbang Kaminarimon", TEKS, ["Masuk", "Berdoa"], [], jendela_tinggi)]
    J += [(t[0], t[1], t[2], t[3], [b[0] for b in t[6]], [b[1] for b in t[6]], lambda i, k, t=t: jendela_toko(t, i, k)) for t in TOKO]
    brg = [b[2]() for t in TOKO for b in t[6]]; s = Image.new("RGBA", (34*len(brg), 32)); [s.paste(b, (i*34, 0)) for i, b in enumerate(brg)]; s.save(A/"barang.png", optimize=True)
    s = Image.new("RGBA", (72, 16)); [s.paste(genggam(i), (i*18, 0)) for i in range(4)]; s.save(A/"genggam.png"); M["held"] = {"file": "genggam.png", "w": 18, "h": 16}
    jendela_tas().save(A/"tas.png", optimize=True); M["bag"] = {"file": "tas.png", "w": 172, "h": 244, "slots": LACI, "buttons": LACI+[[27, 183, 118, 20], [27, 207, 118, 20]], "names": [k[0] for k in KET], "notes": [k[1] for k in KET]}
    s = Image.new("RGBA", (120, 34*7)); [s.paste(teks_gambar(k[1], 118, k[0]), (0, i*34)) for i, k in enumerate(KET)]; s.paste(teks_gambar("Belum ada. Coba datangi toko-toko di sekitar gerbang.", 118), (0, 6*34)); s.save(A/"ket.png"); M["notes"] = {"file": "ket.png", "w": 120, "h": 34}
    L_ = [("Makan", "pilih"), ("Tunjukkan", "pilih"), ("Kosong", "tekan"), ("Tutup", "biasa"), ("Tutup", "pilih")]; s = Image.new("RGBA", (118, 21*5)); d = ImageDraw.Draw(s); [tombol(d, 0, i*21, 118, t, m, 20) for i, (t, m) in enumerate(L_)]; s.save(A/"tombol_tas.png"); M["bagButtons"] = {"file": "tombol_tas.png"}
    s = Image.new("RGBA", (120, 10)); d = ImageDraw.Draw(s)
    for i in range(1, 10): R(d, i*12, 0, 12, 10, TINTA); R(d, i*12+1, 1, 10, 8, PERNIS); tulis(d, i*12+2, 1, f"x{i}", "#fff3d6")
    s.save(A/"jumlah.png"); M["counts"] = {"file": "jumlah.png"}; M["story"] = []
    for i, t in enumerate(CERITA): im = teks_gambar(t, 126); im.save(A/f"cerita_{i}.png"); M["story"].append({"file": f"cerita_{i}.png", "w": im.width, "h": im.height, "text": t})
    im = Image.new("RGBA", (120, 15)); papan(ImageDraw.Draw(im), 60, 0, "Asakusa, Tokyo"); im.save(A/"cerita_judul.png"); M["storyTitle"] = {"file": "cerita_judul.png"}
    for r, (n, wx, judul, teks, pil, hasil, f) in enumerate(J):
        F = [f(i % 3, i > 2) for i in range(6)]; w, h = F[0].size; s = Image.new("RGBA", (w, h*6))
        for i, im in enumerate(F): s.paste(im, (0, i*h))
        s.save(A/f"{n}.png", optimize=True); M["windows"].append({"id": n, "x": wx, "title": judul, "text": teks, "options": pil+["Nanti saja"], "results": hasil, "item": (r-1)*2, "file": f"{n}.png", "w": w, "h": h, "buttons": TOMBOL})
    for t in ("Lihat", "Berdoa", "Keluar"):
        for k in ("E", ""): n = f"ajakan_{t.lower()}{'_sentuh' if not k else ''}.png"; ajakan(t, k).save(A/n); M["prompts"][t+("" if k else "_sentuh")] = {"file": n}
    (A/"popup.json").write_text(json.dumps(M, indent=1)+"\n")
def main():
    aset()
    OUT.mkdir(parents=True, exist_ok=True); X = [("hana", 52), ("raka", 100)]
    a = adegan(160, 180, X); q = ajakan(); a.alpha_composite(q, (100-q.width//2, 152)); a.resize((720, 1280), 0).save(OUT/"1_ajakan_9x16.png")
    b = adegan(160, 180, X, True); b.alpha_composite(jendela_tinggi(), (4, 38)); [b.alpha_composite(B.sprite("jendela"), (4+x-10, 38+y)) if x > 5 else b.alpha_composite(B.sprite("jendela").crop((1, 0, 20, 26)), (0, 38+y)) for x, y in LAMPION]; b.resize((720, 1280), 0).save(OUT/"2_jendela_9x16.png")
    for i, t in enumerate(TOKO):
        b = adegan((t[1]-90) % 720, 180, [("raka", 90)], True); b.alpha_composite(jendela_toko(t, i % 2), (4, 38)); b.resize((720, 1280), 0).save(OUT/f"{5+i}_toko_{t[0]}.png")
    k = Image.new("RGBA", (320, 120), "#584a72"); d = ImageDraw.Draw(k)
    kotak(d, 8, 10, 64, 48); sudut(d, 8, 10, 64, 48); papan(d, 140, 12, "Papan judul")
    for i, (m, t) in enumerate((("biasa", "Biasa"), ("pilih", "Terpilih"), ("tekan", "Ditekan"))): tombol(d, 88+i*74, 38, 68, t, m)
    k.alpha_composite(ajakan(), (225, 8)); lampion_gantung(d, 24, 72); ranting(d, 48, 104); sakura(d, 100, 90); atap_jendela(d, 130, 82, 120)
    for i, c in enumerate((TINTA, MERAH2, PERNIS, TERANG, EMAS2, EMAS, GENTENG, KERTAS3, KERTAS2, KERTAS)): R(d, 265+i % 5*9, 84+i//5*9, 8, 8, c)
    k.resize((1280, 480), 0).save(OUT/"4_komponen.png")
if __name__ == "__main__": main()
