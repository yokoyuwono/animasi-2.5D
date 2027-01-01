"""Hana chibi: gadis bergaya Taisho. Proporsi, palet, bot dan aturan gerak mengikuti Raka (docs/ATURAN_GERAK.md)."""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw
from build_raka_chibi import load as raka, px, GELAP, BOT
OUT = Path(__file__).resolve().parent.parent/"assets/characters/hana_chibi"
def H(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))+(255,)
SRC = {c for f in raka() for _, c in f.getcolors(4096) if c[3]}
def N(h): c = H(h); return min(SRC, key=lambda w: sum((a-b)**2 for a, b in zip(c, w)))     # warna terdekat di palet Raka
O, O2 = N("33082a"), N("2a092a")
RG, RM, RT = N("642f2b"), N("8c4532"), N("b56a50")                       # rambut gelap, tengah, terang
KR, KR2, KR3 = N("fce8c4"), N("f4d2a5"), N("de9b61")                     # kimono
TL, TL2, MR, MR2, MR3, EM = N("296c7a"), N("1c5060"), N("f03a38"), N("a51e2e"), N("701024"), N("f8b433")
SK, SK2, PT, PIPI = N("f8a15a"), N("de9b61"), N("ffffff"), N("e0664a")
WJ = {"s": SK, "d": SK2, "k": N("260a0c"), "w": PT, "i": TL, "r": PIPI, "b": N("8c4532")}
MATA = {"buka": """
sssssssssssssss
sssssssssssssss
skkkkkssssskkks
skkkwksssskwkss
sswkkksssskkkss
sswkiksssskikss
sssiissssssiiss
srrssssssssssrr
dssssssbbsssssd
.ddssssssssss..
...ddsssssd....""", "kedip": """
sssssssssssssss
sssssssssssssss
sssssssssssssss
sssssssssssssss
skssskssssksssk
sskkkssssskkkss
sssssssssssssss
srrssssssssssrr
dssssssbbsssssd
.ddssssssssss..
...ddsssssd....""", "senang": """
sssssssssssssss
sssssssssssssss
sssssssssssssss
ssskkssssssksss
sskssksssskskss
skssssksskssskk
sssssssssssssss
rrrssssssssssrr
rrssssbssbsssrr
.ddssssbbssss..
...ddsssssd...."""}

class Fig:
    def __init__(s): s.im = Image.new("RGBA", (64, 64))
    def put(s, P, o=O):
        for x, y in P:
            for q in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if q not in P and 0 <= q[0] < 64 and 0 <= q[1] < 64: s.im.putpixel(q, o)
        for (x, y), c in P.items():
            if 0 <= x < 64 and 0 <= y < 64: s.im.putpixel((x, y), c)
def bentuk(poly, warna, isi=()):
    """Poligon padat; isi = [(poligon atau garis, warna)] hanya mewarnai bagian dalamnya."""
    im = Image.new("RGBA", (96, 96)); d = ImageDraw.Draw(im); g = lambda P: [(round(x)+16, round(y)+16) for x, y in P]
    d.polygon(g(poly), fill=warna); dasar = im.getchannel("A")
    for P, c in isi: (d.polygon if len(P) > 2 and P[0] != "-" else d.line)(g(P if P[0] != "-" else P[1:]), fill=c)
    return {(x-16, y-16): im.getpixel((x, y)) for y in range(96) for x in range(96) if dasar.getpixel((x, y))}
def geser(P, dx=0, dy=0): return {(x+dx, y+dy): c for (x, y), c in P.items()}
def ayun(P, y0, y1, amp, fase, lag=0.0):
    """Ujung bawah berayun ke samping, pangkal diam."""
    return {(x+round(amp*max(0, (y-y0)/(y1-y0))**1.3*math.sin(math.tau*(fase-lag-(y-y0)*.012))), y): c for (x, y), c in P.items()}

def lengan(sx, sy, sudut, jauh=False):
    """Lengan kimono lebar; sudut > 0 = ke depan (kanan)."""
    a = math.radians(-sudut); R = lambda P: [(sx+x*math.cos(a)-y*math.sin(a), sy+x*math.sin(a)+y*math.cos(a)) for x, y in P]
    c, c2 = (KR2, KR3) if jauh else (KR, KR2)
    tangan = bentuk(R([(-1, 9), (1, 9), (1, 13), (-1, 13)]), SK2 if jauh else SK)
    kain = bentuk(R([(-2, 0), (2, 0), (3, 5), (4, 10), (-4, 10), (-3, 5)]), c,
                  [(R([(-2, 0), (-1, 0), (-2, 10), (-4, 10), (-3, 5)]), c2), (R([(-5, 9), (5, 9), (5, 11), (-5, 11)]), MR2 if jauh else MR), (R([(1, 4), (2, 4), (2, 5), (1, 5)]), EM), (R([(0, 7), (1, 7), (1, 7)]), EM)])
    return tangan, kain
def bot(sisi, dx, up, jalan):
    P = {q: c for q, c in px(raka()[0]).items() if q[1] >= BOT-1 and (q[0] >= 34) == (sisi == 1)}
    if jalan and sisi == 0: P = {(54-x, y): c for (x, y), c in P.items()}
    if sisi == 1 and jalan: P = {q: GELAP.get(c, c) for q, c in P.items()}
    return geser(P, dx, -up)

def pose(mata="buka", bob=0, fase=0.0, amp=1, dekat=-10, jauh=12, kaki=((3, 0), (-3, 0)), jalan=False):
    F = Fig(); b = bob
    t, k = lengan(43, 38+b, jauh, True); F.put(t); F.put(k)
    rb = bentuk([(27, 12), (20, 16), (17, 24), (16, 32), (13, 40), (9, 46), (14, 45), (13, 51), (18, 47), (20, 53), (24, 46), (29, 41), (33, 34)], RM,
                [([(20, 16), (17, 24), (16, 32), (13, 40), (11, 44), (16, 40), (19, 30), (21, 20)], RT), ([(24, 26), (22, 36), (19, 46), (20, 53), (24, 46), (30, 40), (33, 34)], RG),
                 (["-", (21, 28), (19, 38), (15, 46)], RG), (["-", (26, 30), (24, 40), (21, 48)], O2)])
    F.put(geser(ayun(rb, 24, 52, 1.6*amp, fase, .15), 0, b))
    for s in (1, 0):
        for q, c in bot(s, *kaki[s], jalan).items(): F.im.putpixel(q, c)
    rok = bentuk([(28, 47), (44, 47), (46, 52), (48, 57), (24, 57), (26, 52)], TL,
                 [([(28, 47), (31, 47), (28, 57), (24, 57), (26, 52)], TL2)]+[(["-", (x, 48), (x+(x-36)*.35, 57)], TL2) for x in (34, 38, 42)]+[(["-", (22, 57), (50, 57)], EM)])
    F.put(geser(ayun(rok, 47, 57, 1.2*amp, fase, .05), 0, min(b, 1)))
    F.put(geser(bentuk([(29, 35), (43, 35), (45, 39), (44, 45), (28, 45), (27, 39)], KR, [([(27, 39), (29, 35), (31, 35), (30, 45), (28, 45)], KR2),
        (["-", (31, 35), (37, 42)], TL), (["-", (32, 35), (38, 42)], TL), (["-", (42, 35), (38, 41)], TL), (["-", (36, 35), (39, 38)], SK), (["-", (35, 35), (38, 38)], SK), (["-", (37, 35), (39, 35)], SK), (["-", (41, 42), (42, 42)], EM)]), 0, b))
    F.put(geser(bentuk([(28, 44), (44, 44), (44, 47), (28, 47)], MR, [(["-", (28, 47), (44, 47)], MR2), (["-", (28, 44), (28, 47)], MR2), ([(36, 44), (38, 44), (38, 47), (36, 47)], EM)]), 0, b))
    # kepala: rambut belakang, wajah, poni
    F.put(geser(bentuk([(23, 30), (20, 23), (21, 15), (26, 9), (33, 6), (40, 6), (46, 10), (49, 17), (49, 25), (46, 31), (30, 34)], RG), 0, b))
    F.put({(31+i, 24+b+j): WJ[c] for j, r in enumerate(MATA[mata].strip().split("\n")) for i, c in enumerate(r) if c != "."})
    poni = bentuk([(22, 30), (20, 23), (21, 15), (26, 9), (32, 6), (35, 2), (35, 6), (41, 6), (46, 9), (50, 15), (51, 23), (50, 29), (53, 33), (48, 35), (46, 31), (46, 25), (44, 21), (43, 25), (40, 21), (38, 26), (35, 21), (33, 25), (31, 23), (31, 30), (32, 36), (28, 38), (27, 35), (23, 37), (24, 33)], RM,
        [([(22, 23), (27, 24), (30, 30), (32, 37), (28, 38), (23, 37), (20, 24)], RG), ([(46, 20), (50, 21), (51, 28), (53, 33), (48, 35), (46, 31)], RG),       # helai samping
         ([(23, 17), (27, 12), (30, 11), (28, 16), (30, 14), (34, 11), (33, 15), (36, 12), (39, 11), (40, 15), (42, 12), (46, 14), (48, 18), (45, 17), (43, 18), (40, 17), (36, 17), (33, 18), (29, 19), (26, 19), (24, 21)], RT),
         (["-", (30, 21), (27, 24), (27, 33)], O2), (["-", (35, 16), (34, 20)], RG), (["-", (40, 17), (40, 20)], RG), (["-", (45, 19), (47, 23), (47, 29)], O2),
         (["-", (33, 7), (29, 9)], RG), (["-", (38, 7), (40, 9)], RG), (["-", (24, 27), (25, 33)], RM), (["-", (49, 23), (50, 30)], RM)])
    F.put(geser(poni, 0, b), O2)
    # pita besar di belakang kepala
    ekor = bentuk([(18, 17), (21, 18), (18, 25), (16, 31), (14, 28), (11, 30), (14, 23)], MR2, [(["-", (18, 18), (13, 28)], MR)])
    F.put(geser(ayun(ekor, 17, 30, 1.5*amp, fase, .1), 0, b))
    F.put(geser(bentuk([(20, 15), (15, 7), (10, 6), (8, 10), (9, 16), (13, 19), (19, 18)], MR, [([(20, 16), (12, 14), (9, 16), (13, 19), (19, 18)], MR2), (["-", (19, 16), (14, 12)], MR3)]), 0, b))
    F.put(geser(bentuk([(21, 14), (21, 7), (25, 2), (30, 2), (31, 6), (28, 11), (23, 15)], MR, [([(22, 15), (26, 9), (31, 5), (28, 11), (23, 15)], MR2), (["-", (22, 13), (25, 8)], MR3)]), 0, b))
    F.put(geser(bentuk([(19, 13), (22, 13), (22, 17), (19, 17)], MR, [(["-", (20, 14), (21, 14)], EM)]), 0, b))
    t, k = lengan(28, 38+b, dekat); F.put(t); F.put(k); return F.im

def kilau(im, t):
    """Bintang kecil seperti di klip Senang milik Raka."""
    for x, y, f in ((55, 20, 0), (58, 29, 2), (6, 36, 4)):
        if (t+f) % 6 < 4:
            r = 1 if (t+f) % 6 in (0, 3) else 2
            for d in range(-r, r+1): im.putpixel((x+d, y), EM); im.putpixel((x, y+d), EM)
            im.putpixel((x, y), PT)
    return im

def build():
    idle = [pose("kedip" if i == 6 else "buka", 1 if i % 4 >= 2 else 0, i/4) for i in range(8)]
    step = [(4, 0), (1, 0), (-2, 0), (-5, 2), (0, 3), (5, 1)]; sw = (-30, -14, 16, 38, 16, -14)
    walk = [pose("buka", (1, 0, 0)[i % 3], i/6, 1.4, sw[i], sw[(i+3) % 6], ((step[i][0]+6, step[i][1]), (step[(i+3) % 6][0]-6, step[(i+3) % 6][1])), True) for i in range(6)]
    senang = [kilau(pose("senang" if 1 <= i <= 14 else "kedip", (0, 1, 1, 0)[i % 4], i/8, 1.2, 20, 30), i) if 2 <= i <= 13 else pose("senang" if 1 <= i <= 14 else "kedip", (0, 1, 1, 0)[i % 4], i/8, 1.2, 5, 20) for i in range(16)]
    clips = {"idle": (idle, [8]*6+[4, 8], True), "walk": (walk, [2]*6, True), "senang": (senang, [4]*16, False)}
    OUT.mkdir(parents=True, exist_ok=True); sheet = Image.new("RGBA", (64*16, 64*3)); meta = {}
    for r, (n, (F, t, loop)) in enumerate(clips.items()):
        for i, f in enumerate(F): sheet.paste(f, (i*64, r*64))
        meta[n] = {"row": r, "ticks": t, "loop": loop}
    sheet.save(OUT/"hana_chibi_sheet.png")
    (OUT/"hana_chibi.json").write_text(json.dumps({"spec": "px64/1.0", "character": "hana_chibi", "frame": {"w": 64, "h": 64}, "tick_ms": 41.6667,
        "pivot": {"x": 34, "y": 64}, "mirror": {"w": "e"}, "walk_px_per_s": 36, "clips": meta}, indent=1)+"\n")
    return clips
if __name__ == "__main__":
    for n, (F, t, _) in build().items(): print(n, len(F), "frame")
