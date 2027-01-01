"""Hana chibi: gadis bergaya Taisho. Proporsi, palet, bot dan aturan gerak mengikuti Raka (docs/ATURAN_GERAK.md)."""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw
from build_raka_chibi import load as raka, px, GELAP, BOT, DOA, DOA_T, MAKAN, MAKAN_T, BICARA, BICARA_T, telapak, condong, KAGET_T, TARIK_T
OUT = Path(__file__).resolve().parent.parent/"assets/characters/hana_chibi"
def H(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))+(255,)
SRC = {c for f in raka() for _, c in f.getcolors(4096) if c[3]}
def N(h): c = H(h); return min(SRC, key=lambda w: sum((a-b)**2 for a, b in zip(c, w)))     # warna terdekat di palet Raka
O, O2 = N("33082a"), N("2a092a")
RG, RM, RT = N("642f2b"), N("8c4532"), N("b56a50")                       # rambut gelap, tengah, terang
KR, KR2, KR3 = N("fce8c4"), N("f4d2a5"), N("de9b61")                     # kimono
TL, TL2, MR, MR2, MR3, EM = N("296c7a"), N("1c5060"), N("f03a38"), N("a51e2e"), N("701024"), N("f8b433")
SK, SK2, PT, PIPI = N("f8a15a"), N("de9b61"), N("ffffff"), N("e0664a")
UN, UN2, UN3 = N("443060"), N("2e2848"), N("6a569a")                       # tas kecil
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

MATA["bicara"] = MATA["buka"].replace("dssssssbbsssssd\n.ddssssssssss..", "dsssssskksssssd\n.ddssssrrssss..")
assert MATA["bicara"] != MATA["buka"]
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

def bunga(P, x, y, kelopak, pusat=EM):
    """Bunga 5 px; hanya menempel pada piksel kain yang sudah ada."""
    x, y = round(x), round(y)
    for q in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
        if q in P: P[q] = kelopak
    if (x, y) in P: P[x, y] = pusat
    return P
def lengan(sx, sy, sudut, jauh=False):
    """Lengan kimono lebar; sudut > 0 = ke depan (kanan)."""
    a = math.radians(-sudut); R = lambda P: [(sx+x*math.cos(a)-y*math.sin(a), sy+x*math.sin(a)+y*math.cos(a)) for x, y in P]
    c, c2 = (KR2, KR3) if jauh else (KR, KR2)
    tangan = bentuk(R([(-1, 9), (1, 9), (1, 13), (-1, 13)]), SK2 if jauh else SK)
    kain = bentuk(R([(-2, 0), (2, 0), (3, 5), (5, 11), (-4, 11), (-3, 5)]), c,
                  [(R([(-2, 0), (-1, 0), (-2, 11), (-4, 11), (-3, 5)]), c2), (R([(-6, 10), (6, 10), (6, 12), (-6, 12)]), MR2 if jauh else MR)])
    for x, y in ((1, 7), (0, 2)): bunga(kain, *R([(x, y)])[0], MR2 if jauh else PIPI)
    return tangan, kain
def lengan_tali(b):
    """Pose diam: siku menekuk, tangan dekat memegang tali tas di dada."""
    kain = bentuk([(26, 38), (29, 37), (33, 41), (34, 44), (31, 46), (29, 50), (24, 49), (24, 43)], KR,
                  [([(26, 38), (27, 38), (26, 44), (26, 49), (24, 49), (24, 43)], KR2), (["-", (33, 41), (34, 44)], MR), (["-", (24, 49), (29, 50)], MR), (["-", (31, 45), (28, 42)], KR2)])
    bunga(kain, 28, 46, PIPI); bunga(kain, 29, 40, PIPI)
    return {(35+i, 41+j+b): c for j, r in enumerate(((SK, SK), (SK, SK, SK), (SK2, SK, SK), (SK2, SK2))) for i, c in enumerate(r)}, geser(kain, 0, b)
def lengan_doa(b):
    """Lengan dekat terlipat ke dada; lengan baju lebar menggantung di bawah pergelangan."""
    kain = bentuk([(26, 38), (29, 37), (33, 40), (38, 42), (38, 45), (35, 49), (29, 50), (24, 46), (24, 42)], KR,
                  [([(26, 38), (27, 38), (26, 44), (28, 49), (24, 46), (24, 42)], KR2), (["-", (38, 42), (38, 45), (35, 49)], MR), (["-", (33, 44), (29, 43)], KR2)])
    bunga(kain, 29, 46, PIPI); bunga(kain, 29, 40, PIPI); return geser(kain, 0, b)
def lengan_makan(b, m):
    """Tangan dekat memegang makanan: di dada (m=0) atau di mulut (m=1)."""
    y = -6 if m else 0
    kain = bentuk([(26, 38), (29, 37), (33, 40+y//2), (37, 41+y), (38, 44+y), (35, 49+y//2), (29, 50), (24, 46), (24, 42)], KR,
                  [([(26, 38), (27, 38), (26, 44), (29, 50), (24, 46), (24, 42)], KR2), (["-", (37, 41+y), (38, 44+y), (35, 49+y//2)], MR), (["-", (33, 45+y//2), (29, 43)], KR2)])
    bunga(kain, 29, 46, PIPI); bunga(kain, 29, 40, PIPI)
    return geser(kain, 0, b), {(38+i, 40+y+j+b): (SK2 if j == 2 else SK) for i in range(3) for j in range(3)}
def tas(F, b, fase, amp):
    """Kantong serut kecil di pinggul depan; ikut berayun."""
    T = bentuk([(42, 48), (45, 48), (46, 50), (46, 53), (41, 53), (41, 50)], UN, [(["-", (41, 49), (41, 53)], UN2), (["-", (41, 53), (46, 53)], UN2), (["-", (46, 50), (46, 51)], UN3)])
    for x in range(42, 46): T[x, 48] = EM
    T[42, 47] = T[45, 47] = UN3
    bunga(T, 43, 51, KR); F.put(geser(ayun(T, 46, 53, amp, fase, .1), 0, b), O2)
def hakama(F, b, fase, amp, kaki, jalan):
    """Hakama = celana lebar: paruh jauh lalu paruh dekat, masing-masing mengikuti botnya."""
    for s in (1, 0):
        dx, up = kaki[s]; fx = (28 if jalan else 26)+dx if s == 0 else 40+dx; hem = 56-up//2; w = 7 if jalan else 8
        for q, c in bot(s, dx, up, jalan).items(): F.im.putpixel(q, c)
        L = bentuk([(fx-2, hem-2), (fx+2, hem-2), (fx+2, 59-up), (fx-2, 59-up)], RG if s else RM, [(["-", (fx+1, hem), (fx+1, 59-up)], RM if s else RT)])   # leher bot bertali
        F.put(L); F.im.putpixel((fx, 58-up), KR3 if s else KR)
        a, z = (35, 44) if s else (28, 41); c, c2 = (TL2, TL2) if s else (TL, TL2)
        W = bentuk([(a, 47), (z, 47), (fx+w, hem), (fx-w, hem)], c, [(["-", (a+(z-a)*u, 48), (fx-w+2*w*u, hem)], c2) for u in (.3, .55, .8)]+[([(a, 47), (a+2, 47), (fx-w+3, hem), (fx-w, hem)], c2), (["-", (fx-w, hem), (fx+w, hem)], KR3 if s else EM)])
        for k in (-4, 3): bunga(W, fx+k, hem-3-(k > 0), KR2 if s else KR)
        F.put(geser(ayun(W, 48, 57, .8*amp, fase, .05), 0, min(b, 1)))

def bot(sisi, dx, up, jalan):
    P = {q: c for q, c in px(raka()[0]).items() if q[1] >= BOT-1 and (q[0] >= 34) == (sisi == 1)}
    if jalan and sisi == 0: P = {(54-x, y): c for (x, y), c in P.items()}
    if sisi == 1 and jalan: P = {q: GELAP.get(c, c) for q, c in P.items()}
    return geser(P, dx, -up)

def pose(mata="buka", bob=0, fase=0.0, amp=1, dekat=None, jauh=10, kaki=((3, 0), (-3, 0)), jalan=False, tahap=0, suap=None):
    F = Fig(); b = bob
    if tahap == 2 or suap is not None: F.put(geser(bentuk([(42, 38), (45, 38), (48, 42), (47, 46), (43, 47)], KR2, [(["-", (43, 47), (47, 46)], MR2), (["-", (45, 39), (47, 43)], KR3)]), 0, b))    # siku jauh
    else: t, k = lengan(45 if jauh > 90 else 43, 38+b, jauh, True); F.put(t); F.put(k)
    rb = bentuk([(27, 12), (20, 16), (17, 24), (16, 32), (13, 40), (9, 46), (14, 45), (13, 51), (18, 47), (20, 53), (24, 46), (29, 41), (33, 34)], RM,
                [([(20, 16), (17, 24), (16, 32), (13, 40), (11, 44), (16, 40), (19, 30), (21, 20)], RT), ([(24, 26), (22, 36), (19, 46), (20, 53), (24, 46), (30, 40), (33, 34)], RG),
                 (["-", (21, 28), (19, 38), (15, 46)], RG), (["-", (26, 30), (24, 40), (21, 48)], O2), (["-", (18, 24), (17, 33), (13, 42)], N("dc9460")), (["-", (23, 32), (20, 42), (19, 49)], RT), (["-", (28, 34), (25, 43)], RM)])
    F.put(geser(ayun(rb, 24, 52, 1.6*amp, fase, .15), 0, b))
    hakama(F, b, fase, amp, kaki, jalan)
    F.put(geser(bentuk([(29, 35), (43, 35), (45, 39), (44, 45), (28, 45), (27, 39)], KR, [([(27, 39), (29, 35), (31, 35), (30, 45), (28, 45)], KR2),
        (["-", (31, 35), (37, 42)], TL), (["-", (32, 35), (38, 42)], TL), (["-", (42, 35), (38, 41)], TL), (["-", (36, 35), (39, 38)], SK), (["-", (35, 35), (38, 38)], SK), (["-", (37, 35), (39, 35)], SK), (["-", (33, 35), (39, 42)], MR), (["-", (44, 38), (43, 45)], KR2), (["-", (41, 42), (41, 44)], KR2)]), 0, b))
    F.put(geser(bentuk([(28, 44), (44, 44), (44, 47), (28, 47)], MR, [(["-", (28, 47), (44, 47)], MR2), (["-", (28, 44), (28, 47)], MR2), (["-", (28, 45), (44, 45)], EM), ([(34, 44), (37, 44), (37, 47), (34, 47)], MR3), (["-", (35, 45), (36, 45)], EM), (["-", (35, 46), (36, 46)], EM)]), 0, b))
    F.put({(x, 36+b+round((x-31)*1.1)): c for x in range(31, 42) for c in (RM,)}, O2); tas(F, b, fase, amp)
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
    jp = {(x, y): KR for x in range(47, 50) for y in range(18, 21)}; jp[48, 19] = EM; F.put(geser(jp, 0, b), O2)       # jepit bunga
    if tahap == 2: F.put(lengan_doa(b)); telapak(F.im, 38, 37+b); return F.im
    if suap is not None: k, t = lengan_makan(b, suap); F.put(k); F.put(t); return F.im
    t, k = lengan_tali(b) if dekat is None else lengan(28, 38+b, dekat); F.put(k); F.put(t); return F.im

def kilau(im, t):
    """Bintang kecil seperti di klip Senang milik Raka."""
    for x, y, f in ((57, 13, 0), (58, 50, 2), (5, 38, 4)):
        if (t+f) % 6 < 4:
            r = 1 if (t+f) % 6 in (0, 3) else 2
            for d in range(-r, r+1): im.putpixel((x+d, y), EM); im.putpixel((x, y+d), EM)
            im.putpixel((x, y), PT)
    return im

def kaget(i):
    """Kedua lengan terangkat, badan mundur sedikit, mulut terbuka."""
    a = (-50, -95, -105, -95, -30)[i]; return condong(pose("bicara" if i < 4 else "buka", (1, 0, 1, 0, 0)[i], i/5, 2, a, (50, 104, 112, 104, 30)[i]), (0, -1, -2, -1, 0)[i])
def tarik(i):
    """Menarik syal Raka: kedua lengan lurus ke depan, badan rebah ke belakang, rambut berayun."""
    return condong(pose("senang" if i == 3 else "kedip", (1, 0, 1, 0)[i], i/4, 2, (72, 80, 76, 82)[i], (78, 86, 82, 88)[i]), (-1, -4, -3, -4)[i])
def build():
    idle = [pose("kedip" if i == 6 else "buka", 1 if i % 4 >= 2 else 0, i/4) for i in range(8)]
    step = [(4, 0), (1, 0), (-2, 0), (-5, 2), (0, 3), (5, 1)]; sw = (-30, -14, 16, 38, 16, -14)
    walk = [pose("buka", (1, 0, 0)[i % 3], i/6, 1.4, sw[i], sw[(i+3) % 6], ((step[i][0]+6, step[i][1]), (step[(i+3) % 6][0]-6, step[(i+3) % 6][1])), True) for i in range(6)]
    senang = []
    for i in range(16):                    # lengan jauh melambai dari balik badan
        im = pose("senang" if 1 <= i <= 14 else "kedip", (0, 1, 1, 0)[i % 4], i/8, 1.2, None, (40, 90)[i % 15 == 1] if not 2 <= i <= 13 else (98, 116)[i//2 % 2])
        senang.append(kilau(im, i) if 2 <= i <= 13 else im)
    clips = {"idle": (idle, [8]*6+[4, 8], True), "walk": (walk, [2]*6, True), "senang": (senang, [4]*16, False),
             "doa": ([pose("kedip" if m else "buka", b, i/8, 1, None, (10, 24)[t == 1], tahap=t) for i, (b, m, t) in enumerate(DOA)], DOA_T, False),
             "makan": ([pose("senang" if p else "buka", b, i/8, 1, suap=m) for i, (b, p, m) in enumerate(MAKAN)], MAKAN_T, False),
             "bicara": ([pose("bicara" if m else "buka", b, i/8, 1, None, (10, 88, 112)[j]) for i, (b, m, j) in enumerate(BICARA)], BICARA_T, True),
             "kaget": ([kaget(i) for i in range(5)], KAGET_T, False), "tarik": ([tarik(i) for i in range(4)], TARIK_T, True)}
    OUT.mkdir(parents=True, exist_ok=True); sheet = Image.new("RGBA", (64*16, 64*len(clips))); meta = {}
    for r, (n, (F, t, loop)) in enumerate(clips.items()):
        for i, f in enumerate(F): sheet.paste(f, (i*64, r*64))
        meta[n] = {"row": r, "ticks": t, "loop": loop}
    meta["makan"]["hand"] = [[39, 35+b] if m else [39, 41+b] for b, _, m in MAKAN]
    sheet.save(OUT/"hana_chibi_sheet.png")
    (OUT/"hana_chibi.json").write_text(json.dumps({"spec": "px64/1.0", "character": "hana_chibi", "frame": {"w": 64, "h": 64}, "tick_ms": 41.6667,
        "pivot": {"x": 34, "y": 64}, "mirror": {"w": "e"}, "walk_px_per_s": 36, "clips": meta}, indent=1)+"\n")
    return clips
if __name__ == "__main__":
    for n, (F, t, _) in build().items(): print(n, len(F), "frame")
