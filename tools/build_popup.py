"""Art jendela interaksi bertema gerbang Kaminarimon. Skala piksel sama dengan karakter dan latar."""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw
import build_asakusa as B
from build_asakusa import R, atap, lampion, GELAP, MERAH, MERAH2, GENTENG, GENTENG2, KRIM, TEAL, SAK, SAK2, SAK3, LAMPU
from huruf_piksel import tulis, lebar, bungkus
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT/"concepts/popup_gerbang"
TINTA, PERNIS, TERANG, EMAS, EMAS2, KERTAS, KERTAS2, KERTAS3 = "#33082a", "#b9473f", "#dc6a55", "#f0b64e", "#a86f3c", "#f6e2bf", "#eed3a8", "#d9b184"

def kotak(d, x, y, w, h):
    """Bingkai 9 bagian: garis tepi, pernis merah, lis emas, kertas washi."""
    R(d, x+1, y, w-2, h, TINTA); R(d, x, y+1, w, h-2, TINTA)
    R(d, x+1, y+1, w-2, h-2, PERNIS); R(d, x+1, y+1, w-2, 1, TERANG); R(d, x+1, y+1, 1, h-2, TERANG)
    R(d, x+1, y+h-2, w-2, 1, MERAH2); R(d, x+w-2, y+1, 1, h-2, MERAH2)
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
def papan(d, cx, y, t):
    w = lebar(t)+22; x = cx-w//2; R(d, x, y, w, 15, TINTA); R(d, x+1, y+1, w-2, 13, EMAS); R(d, x+2, y+2, w-4, 11, TINTA); R(d, x+3, y+3, w-6, 9, "#4a1d3f")
    for q in (x+6, x+w-9): R(d, q, y+6, 3, 3, EMAS); d.point((q+1, y+7), fill=TINTA)
    tulis(d, cx-lebar(t)//2, y+4, t, "#fbe0a0", "#7a3a3c")
def tombol(d, x, y, w, t, mode="biasa"):
    """biasa, pilih, tekan: bentuk papan doa (ema)."""
    dy = 1 if mode == "tekan" else 0; c, hi, lo, tx = {"biasa": ("#c98f62", "#e6b583", "#93603f", TINTA), "pilih": (PERNIS, TERANG, MERAH2, "#fff3d6"), "tekan": (MERAH2, MERAH2, "#5a2238", KRIM)}[mode]
    if not dy: R(d, x+1, y+14, w-2, 1, TINTA)
    R(d, x+1, y+dy, w-2, 14, EMAS if mode == "pilih" else TINTA); R(d, x, y+1+dy, w, 12, EMAS if mode == "pilih" else TINTA)
    R(d, x+1, y+1+dy, w-2, 12, c); R(d, x+1, y+1+dy, w-2, 1, hi); R(d, x+1, y+12+dy, w-2, 1, lo)
    tulis(d, x+(w-lebar(t))//2+(4 if mode == "pilih" else 0), y+4+dy, t, tx)
    if mode == "pilih": sakura(d, x+8, y+7)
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
    o = Image.new("RGBA", (w, 180))
    for p, im in LAP:
        if p > 1 and not depan: continue
        k = round(p*cam) % 720; o.alpha_composite(im.crop((k, 0, min(720, k+w), 180)))
        if k+w > 720: o.alpha_composite(im.crop((0, 0, k+w-720, 180)), (720-k, 0))
    return o
def ilustrasi(w, h, atas=50):
    """Lampion raksasa dari dekat, disusun dari latar yang sama."""
    o = Image.new("RGBA", (w, h)); s = dunia(250-w//2, w, False); o.alpha_composite(s.crop((0, atas, w, atas+h)))
    return o
def bingkai_gambar(im, d, x, y, w, h, atas=50):
    R(d, x-3, y-3, w+6, h+6, TINTA); R(d, x-2, y-2, w+4, h+4, EMAS2); R(d, x-2, y-2, w+4, 1, EMAS); R(d, x-2, y-2, 1, h+4, EMAS); R(d, x-1, y-1, w+2, h+2, TINTA)
    im.alpha_composite(ilustrasi(w, h, atas), (x, y))
def mode(i, pilih, tekan): return "biasa" if i != pilih else "tekan" if tekan else "pilih"
TEKS = "Gerbang Petir, pintu masuk menuju kuil Senso-ji. Tinggi lampionnya hampir 4 meter."

def jendela_lebar(pilih=0, tekan=False):
    im = Image.new("RGBA", (272, 150)); d = ImageDraw.Draw(im); x, y, w, h = 16, 20, 240, 118
    kotak(d, x, y, w, h); sudut(d, x, y, w, h); atap_jendela(d, x, 5, w); papan(d, x+w//2, 17, "Gerbang Kaminarimon")
    bingkai_gambar(im, d, x+15, y+20, 76, 82); d = ImageDraw.Draw(im); tx = x+102
    for i, b in enumerate(bungkus(TEKS, w-118)): tulis(d, tx, y+19+i*11, b, TINTA)
    yy = y+67
    for i in range(tx, x+w-16, 4): R(d, i, yy, 2, 1, KERTAS3)
    sakura(d, tx+60, yy)
    bw = 60
    for i, t in enumerate(("Masuk", "Berdoa")): tombol(d, tx+i*(bw+4), yy+6, bw, t, mode(i, pilih, tekan))
    tombol(d, tx, yy+23, 2*bw+4, "Nanti saja", mode(2, pilih, tekan))
    lampion_gantung(d, 9, 20); lampion_gantung(d, 262, 20); ranting(d, 2, 147)
    return im
def jendela_tinggi(pilih=0, tekan=False):
    im = Image.new("RGBA", (132, 170)); d = ImageDraw.Draw(im); x, y, w, h = 6, 17, 120, 150
    kotak(d, x, y, w, h); sudut(d, x, y, w, h); R(d, x+12, 0, w-24, 4, GENTENG2); atap(d, x+w//2, 3, 42, 64, 11); R(d, 2, 14, 128, 1, TINTA); R(d, x+1, 15, w-2, 2, MERAH2)
    papan(d, x+w//2, 14, "Kaminarimon"); bingkai_gambar(im, d, x+15, y+18, 90, 56, 65); d = ImageDraw.Draw(im)
    for i, b in enumerate(bungkus("Gerbang Petir, pintu masuk menuju kuil Senso-ji.", w-28)): tulis(d, x+14, y+78+i*10, b, TINTA)
    for i, t in enumerate(("Masuk", "Berdoa")): tombol(d, x+12+i*49, y+109, 47, t, mode(i, pilih, tekan))
    tombol(d, x+12, y+126, 96, "Nanti saja", mode(2, pilih, tekan)); return im
def ajakan(t="Lihat", k="E"):
    """Gelembung kecil di atas kepala saat dekat objek."""
    w = lebar(t)+29 if k else lebar(t)+24; im = Image.new("RGBA", (w, 24)); d = ImageDraw.Draw(im); R(d, 1, 0, w-2, 18, TINTA); R(d, 0, 1, w, 16, TINTA); R(d, 1, 1, w-2, 16, EMAS); R(d, 2, 2, w-4, 14, KERTAS); R(d, 2, 15, w-4, 1, KERTAS3)
    for j in range(5): R(d, w//2-4+j, 17+j, 9-2*j, 1, TINTA); j < 4 and R(d, w//2-3+j, 16+j, max(1, 7-2*j), 1, EMAS if j == 0 else KERTAS)
    if not k: sakura(d, 10, 9, SAK2); tulis(d, 17, 5, t, TINTA); return im
    R(d, 5, 3, 11, 12, TINTA); R(d, 6, 4, 9, 9, PERNIS); R(d, 6, 4, 9, 1, TERANG); tulis(d, 9, 5, k, "#fff3d6"); tulis(d, 21, 5, t, TINTA); return im
def tokoh(n, i=0): return Image.open(ROOT/f"assets/characters/{n}_chibi/{n}_chibi_sheet.png").crop((i*64, 0, i*64+64, 64))
def adegan(cam, w, X, gelap=False):
    o = dunia(cam, w); d = ImageDraw.Draw(o)
    for n, x in X: d.ellipse((x-14, 157, x+13, 163), fill="#6d587c"); o.alpha_composite(tokoh(n), (x-34, 97))
    if gelap: o.alpha_composite(Image.new("RGBA", o.size, (43, 20, 60, 150)))
    return o

def aset():
    """Aset untuk web: lembar 6 keadaan (3 pilihan x terpilih/ditekan) per ukuran, dan gelembung ajakan."""
    import json
    A = ROOT/"assets/ui/popup"; A.mkdir(parents=True, exist_ok=True)
    M = {"text": TEKS, "options": ["Masuk", "Berdoa", "Nanti saja"], "windows": [], "prompts": {}}
    for n, f, y, B in (("lebar", jendela_lebar, 14, [[118, 93, 60, 15], [182, 93, 60, 15], [118, 110, 124, 15]]), ("tinggi", jendela_tinggi, 4, [[18, 126, 47, 15], [67, 126, 47, 15], [18, 143, 96, 15]])):
        F = [f(i % 3, i > 2) for i in range(6)]; w, h = F[0].size; s = Image.new("RGBA", (w, h*6))
        for i, im in enumerate(F): s.paste(im, (0, i*h))
        s.save(A/f"{n}.png", optimize=True); M["windows"].append({"file": f"{n}.png", "w": w, "h": h, "y": y, "buttons": B})
    for t in ("Lihat", "Berdoa", "Keluar"):
        for k in ("E", ""): n = f"ajakan_{t.lower()}{'_sentuh' if not k else ''}.png"; ajakan(t, k).save(A/n); M["prompts"][t+("" if k else "_sentuh")] = {"file": n}
    (A/"popup.json").write_text(json.dumps(M, indent=1)+"\n")
def main():
    aset()
    OUT.mkdir(parents=True, exist_ok=True); X = [("hana", 118), ("raka", 160)]
    a = adegan(90, 320, X); q = ajakan(); a.alpha_composite(q, (160-q.width//2, 72)); a.resize((1280, 720), 0).save(OUT/"1_ajakan.png")
    b = adegan(90, 320, X, True); b.alpha_composite(jendela_lebar(), (24, 14)); b.resize((1280, 720), 0).save(OUT/"2_jendela_desktop.png")
    c = adegan(182, 136, [("raka", 68)], True); c.alpha_composite(jendela_tinggi(), (2, 4)); c.resize((680, 900), 0).save(OUT/"3_jendela_ponsel.png")
    jendela_lebar().save(OUT/"jendela_lebar.png"); jendela_tinggi().save(OUT/"jendela_tinggi.png")
    k = Image.new("RGBA", (320, 120), "#584a72"); d = ImageDraw.Draw(k)
    kotak(d, 8, 10, 64, 48); sudut(d, 8, 10, 64, 48); papan(d, 140, 12, "Papan judul")
    for i, (m, t) in enumerate((("biasa", "Biasa"), ("pilih", "Terpilih"), ("tekan", "Ditekan"))): tombol(d, 88+i*74, 38, 68, t, m)
    k.alpha_composite(ajakan(), (225, 8)); lampion_gantung(d, 24, 72); ranting(d, 48, 104); sakura(d, 100, 90); atap_jendela(d, 130, 82, 120)
    for i, c in enumerate((TINTA, MERAH2, PERNIS, TERANG, EMAS2, EMAS, GENTENG, KERTAS3, KERTAS2, KERTAS)): R(d, 265+i % 5*9, 84+i//5*9, 8, 8, c)
    k.resize((1280, 480), 0).save(OUT/"4_komponen.png")
if __name__ == "__main__": main()
