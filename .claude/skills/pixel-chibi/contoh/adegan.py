"""CONTOH video pendek 8 detik: latar berlapis, tokoh berjalan, kamera yang menjelaskan, teks, dan suara.
   python3 adegan.py aset                         -> tokoh dan suara ke folder keluaran/
   python3 adegan.py cek | lembar out.png [detik...] | satu out.png detik | video out.mp4 keluaran/suara.wav"""
import math, random, sys
from functools import lru_cache
from pathlib import Path
SINI = Path(__file__).resolve().parent; sys.path[:0] = [str(SINI.parent/"scripts"), str(SINI)]
import numpy as np
from PIL import Image, ImageDraw
from latar import BAYER, GY, H, K, L, R, W, acak, batu, gumpal, pita, rumpun, semak, sinar, tepi
KELUAR = Path("keluaran")
DAUN = ["#1c3a44", "#2a5650", "#3e7a58", "#68a060", "#a8c870"]; BATU = ["#3c3450", "#5c5068", "#847688", "#b4a4a4", "#dccab8"]
# ---------- latar: dari jauh ke dekat makin gelap dan makin jenuh ----------
@lru_cache(None)
def langit():
    im, d = L(); pita(d, 0, 250, ("#e08a78", "#eca07c", "#f4b884", "#f8cc90", "#fbdca0")); R(d, 0, 250, W, 110, "#fbdca0"); sinar(im, 214, 176, 78, ("#fce0a4", "#fdeab8", "#fff6d8"))
    for x, y, q in ((50, 92, 20), (250, 70, 24), (140, 120, 14)): gumpal(im, [(x+i*q*.8, y-abs(1-i)*2, q*(1-.25*abs(i-1)), q*.34) for i in range(3)], ["#e49a84", "#f2b494", "#fcd4ac", "#ffeccc"], x, .25)
    return im
@lru_cache(None)
def bukit():
    im, d = L(); semak(im, 214, lambda x: -22*math.sin(x/52+.6)-8*math.sin(x/19), 22, 16, ["#9c7890", "#b08898", "#c89c9c", "#dcb4a4"], 3, kasar=.3); R(d, 0, 222, W, 138, "#9c7890"); return im
@lru_cache(None)
def pohon():
    im, d = L()
    for x, y, q in ((38, 190, 25), (128, 200, 19), (288, 186, 27)):
        t = round(q*.14)
        for i in range(-t, t+1): R(d, x+i, y, 1, 72, "#4a3044" if i > t*.3 else "#8a5a54" if i < -t*.4 else "#6a4048")
        gumpal(im, [(x+a*q, y+b*q, c*q, c*q*.82) for a, b, c in ((-.62, .05, .6), (.62, .08, .6), (0, .15, .7), (-.3, -.5, .6), (.34, -.45, .58), (0, -.85, .5))], DAUN, x, .4)
    semak(im, 250, lambda x: 3*math.sin(x/15), 13, 9, DAUN[:4], 8); R(d, 0, 250, W, 110, DAUN[0]); return im
@lru_cache(None)
def tanah():
    """Jalan tanah: derau lebar mendatar dibulatkan ke tangga warna, makin dekat makin gelap, lalu kerikil dan rumput di tepinya."""
    im = Image.new("RGBA", (W, H)); C = np.array([K(c) for c in ("#6c4850", "#845a58", "#9c7064", "#b48874", "#cca488")], np.uint8); y, x = np.mgrid[0:H, 0:W]
    n = acak(5, H, W//6+2, 4)[:, (x[0]//6)]*.5+acak(6, H, W, 3)*.35; v = 3.3-(y-GY)/38+n+np.tile(BAYER, (H//4, W//4))*.8; v -= 1.2*np.exp(-((y-284-3*np.sin(x/40))/2.2)**2)+.9*np.exp(-((y-312-4*np.sin(x/55))/3)**2)
    q = C[np.clip(v.astype(int), 0, 4)]; q[:GY-6] = 0; im = Image.fromarray(q, "RGBA"); d = ImageDraw.Draw(im); r = random.Random(4)
    for _ in range(46): a, b = r.randrange(W), r.randint(GY+4, H-6); w = 2+(b-GY)//26; R(d, a, b+1, w+1, 2, "#5c3c48"); R(d, a, b, w, 2, "#b09088"); R(d, a, b, max(1, w-1), 1, "#e4c4a4")
    for x0 in range(-4, W, 6): rumpun(d, x0+r.randint(-2, 2), GY-1+r.randint(-1, 2), r.randint(7, 13), r, DAUN[1:4])
    for a, b in ((30, 300), (262, 322), (286, 292)): rumpun(d, a, b, 9, r, DAUN[1:4])
    batu(im, 270, 270, 13, BATU, 2); return im
@lru_cache(None)
def depan():
    """Semak gelap di depan tokoh; lebih tinggi dari layar supaya alasnya tidak pernah terlihat, dan hanya di sisi yang kosong."""
    im = Image.new("RGBA", (W, 480)); d = ImageDraw.Draw(im); r = random.Random(9); semak(im, 334, lambda x: max(0, x-20)*.9, 15, 12, ["#101a28", "#182834", "#223c40", "#2e5048"], 5, x1=70); gumpal(im, [(x, 364+x*.9, 34, 40) for x in range(-10, 60, 14)]+[(10, 420, 70, 60)], ["#101a28", "#182834"], 3, .2)
    for x in range(-4, 54, 7): rumpun(d, x, 334+round(max(0, x-20)*.9), r.randint(18, 30), r, ["#182834", "#223c40", "#2e5048"])
    return im
@lru_cache(None)
def surat():
    """Benda: amplop kecil, dua keadaan warna terang dan gelap sesuai arah cahaya."""
    from piksel import C, Fig, bentuk
    F = Fig(20, 16, 0, 0); F.put(bentuk([(3, 4), (16, 4), (16, 13), (3, 13)], C("f4e0bc"), [(["-", (3, 4), (9, 9), (16, 4)], C("a8846c")), (["-", (3, 13), (16, 13)], C("d4b494")), ([(9, 8), (10, 8), (10, 9), (9, 9)], C("dc4c50"))])); return F.im
# ---------- adegan ----------
def latar(): return [(.1, langit(), 0, 0), (.3, bukit(), 0, 0), (.7, pohon(), 0, 0), (1, tanah(), 0, 0)]
def jalan(t): x = 84+32*min(t, 3.2); return x
def adegan_1(t):
    klip = ("jalan", t) if t < 3.2 else ("kaget", t-3.2); y = 288-3*abs(math.sin(max(0, t-3.2)*9))*math.exp(-max(0, t-3.2)*5)*3
    return latar()+[(1, surat(), 222, 280)]+danu(klip[0], jalan(t), y, klip[1])+[(1.5, depan(), 0, 0)]
def adegan_2(t):
    u = halus(t, .2, 1.0); return latar()+[nyala(160, 220, 90, "#a8683c", .5*u)]+danu("cemas", 160, 288, t)+[(1, surat(), 150, 212-14*u+2*math.sin(t*3), dict(a=u))]+[(1.5, depan(), 0, 0)]
if __name__ == "__main__" and sys.argv[1:] == ["aset"]:
    import danu as tokoh, piksel, suara as s; piksel.simpan(KELUAR, "danu", tokoh.klip())
    s.mulai(8); s.alas(0, (48, 45, 41, 43), 2.0, .4); s.lagu(.2, [(0, 72), (1, 76), (2, 79), (4, 76), (5, 74), (7, 72)], .4); [s.klik(.25+i*.375, .05) for i in range(8)]; s.ping(3.3); s.lagu(5.2, [(0, 69), (2, 72), (4, 71)], .3); s.simpan(KELUAR/"suara.wav"); sys.exit()
from kamera import Film, Tokoh, halus, label, nyala
danu = Tokoh(KELUAR/"danu.json")
FILM = Film(durasi=8, adegan=[
    dict(mulai=0, isi=adegan_1, kamera=[(0, 112, 196, 1.15), (1.6, 138, 214, 1.35), (3.0, 182, 240, 1.7), (3.8, 204, 252, 2.1), (5, 206, 254, 2.2)]),   # ikut berjalan, lalu mendekat ke benda yang disebut
    dict(mulai=4.5, isi=adegan_2, pudar=.4, kamera=[(0, 160, 240, 2.0), (1.0, 160, 224, 1.9), (3.5, 160, 222, 1.75)])],
    narasi=[(.3, 2.4, "Danu pulang *lebih cepat.*"), (2.9, 4.4, "Ada *surat* di jalan."), (4.9, 7.8, "Namanya sendiri *tertulis di sana.*")])
if __name__ == "__main__": FILM.main()
