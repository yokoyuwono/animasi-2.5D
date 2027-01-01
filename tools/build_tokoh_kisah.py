"""Tokoh kisah Senso-ji (dua nelayan, kepala desa, biksu, dua anak). Kanvas 96x72, pivot (48,72), hadap kanan.
Urutan lapisan dan sisi dekat/jauh mengikuti docs/ATURAN_GERAK.md."""
import json, math, sys
from pathlib import Path
from PIL import Image, ImageDraw
from build_hana_chibi import MATA
import tokoh_nelayan_kakak as kakak
OUT = Path(__file__).resolve().parent.parent/"assets/characters/kisah"
W, H, OX, OY = 96, 72, 12, 8
def C(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))+(255,)
TINTA = C("#33082a")
MATA = dict(MATA, kaget="""
sssssssssssssss
skkkksssskkkkss
swwwwsssswwwwss
swkkwsssswkkwss
swkkwsssswkkwss
swwwwsssswwwwss
sssssssssssssss
srrssskksssssrr
dsssskrrksssssd
.ddssskksssss..
...ddsssssd....""", kuat="""
sssssssssssssss
skksssssssskkss
ssskkssssskksss
ssssskssskkssss
ssskkssssskksss
skksssssssskkss
sssssssssssssss
srrssssssssssrr
dssssskwkwssssd
.ddssssssssss..
...ddsssssd....""")
class Fig:
    def __init__(s): s.im = Image.new("RGBA", (W, H))
    def put(s, P, o=TINTA):
        P = {(x+OX, y+OY): c for (x, y), c in P.items()}
        for x, y in P:
            for q in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if q not in P and 0 <= q[0] < W and 0 <= q[1] < H: s.im.putpixel(q, o)
        for (x, y), c in P.items():
            if 0 <= x < W and 0 <= y < H: s.im.putpixel((x, y), c)
def bentuk(poly, warna, isi=()):
    im = Image.new("RGBA", (128, 112)); d = ImageDraw.Draw(im); g = lambda P: [(round(x)+24, round(y)+24) for x, y in P]
    d.polygon(g(poly), fill=warna); a = im.getchannel("A").load(); M = {(x, y) for y in range(112) for x in range(128) if a[x, y]}
    for P, c in isi: (d.line(g(P[1:]), fill=c) if P[0] == "-" else d.polygon(g(P), fill=c))
    return {(x-24, y-24): im.getpixel((x, y)) for x, y in M}
def garis(T, tebal, c, c2=None):
    """Batang lengan atau kaki: lingkaran kecil sepanjang garis; c2 = sisi bayangan."""
    P = {}
    for (x0, y0), (x1, y1) in zip(T, T[1:]):
        n = max(2, round(2*math.hypot(x1-x0, y1-y0)))
        for i in range(n+1):
            x, y = x0+(x1-x0)*i/n, y0+(y1-y0)*i/n
            for a in range(-3, 4):
                for b in range(-3, 4):
                    if math.hypot(a, b) <= tebal/2: P[round(x+a), round(y+b)] = c
    if c2:
        for q in list(P):
            if (q[0], q[1]+1) not in P or (q[0]-1, q[1]) not in P: P[q] = c2
    return P
def miring(P, m, poros=50): return {(x+round(m*max(0, poros-y)/30), y): c for (x, y), c in P.items()} if m else P
def geser(P, dx=0, dy=0): return {(x+dx, y+dy): c for (x, y), c in P.items()}

KULIT = (C("#f0a468"), C("#c97f55"))
GAYA = {
 "nelayan_a": dict(kulit=KULIT, rambut=("#33264b", "#4a3a68", "#2a092a"), baju=("#3f6f8c", "#2c4a68", "#6fa3b8"), sabuk="#f6e2bf", ikat="#f6e2bf", sanggul=True, kaki="telanjang"),
 "nelayan_b": dict(kulit=KULIT, rambut=("#5a3530", "#7d4a3c", "#33182a"), baju=("#c98a4a", "#93603f", "#e6b06c"), sabuk="#7d3d4c", ikat="#b9473f", sanggul=False, kaki="telanjang"),
 "kepala_desa": dict(kulit=KULIT, rambut=("#a89aa8", "#cfc4c8", "#7d6f86"), baju=("#5f7a58", "#43583f", "#86a078"), sabuk="#d6a65c", sanggul=True, jenggot=True, kaki="jubah"),
 "biksu": dict(kulit=(C("#f4b27c"), C("#cf8a5c")), rambut=None, baju=("#8a5a3c", "#63402f", "#a8734a"), sabuk="#e39a3c", kesa="#e39a3c", kaki="jubah"),
 "anak_a": dict(kulit=KULIT, rambut=("#3b2c52", "#55437a", "#2a092a"), baju=("#c9503f", "#8c2f3a", "#e8705c"), sabuk="#f6e2bf", sanggul=False, pendek=9, kaki="telanjang"),
 "anak_b": dict(kulit=KULIT, rambut=("#7a4632", "#9c6242", "#4a2530"), baju=("#4f93a0", "#2c5f6e", "#86bcc0"), sabuk="#f0b64e", sanggul=True, pendek=11, kaki="telanjang"),
}
def kepala(F, g, mata, dx=0, dy=0, m=0):
    k, k2 = g["kulit"]; PUT = lambda P, o=TINTA: F.put(geser(miring(P, m), dx, dy), o)
    WJ = {"s": k, "d": k2, "k": C("#260a0c"), "w": C("#ffffff"), "i": C("#5a3530"), "r": C("#e0664a"), "b": C("#8c4532")}
    wajah = {(31+i, 24+j): WJ[c] for j, r in enumerate(MATA[mata].strip().split("\n")) for i, c in enumerate(r) if c != "."}
    if g["rambut"] is None:                                             # biksu: kepala gundul, telinga, garis cahaya
        PUT(bentuk([(24, 27), (22, 20), (25, 12), (31, 8), (39, 7), (45, 11), (48, 18), (47, 28), (43, 34), (32, 35), (27, 32)], k, [([(24, 27), (22, 20), (25, 12), (27, 18), (29, 30)], k2), (["-", (35, 10), (41, 10)], C("#ffd6a6")), (["-", (43, 12), (44, 14)], C("#ffd6a6"))]))
        F.im.alpha_composite(_lepas(geser(miring(wajah, m), dx, dy))); PUT(garis([(28, 27), (28, 29)], 3, k2)); return
    a, b, c = map(C, g["rambut"])
    if g.get("sanggul"): PUT(bentuk([(28, 7), (26, 3), (29, 0), (33, 1), (34, 6)], a, [(["-", (29, 2), (31, 2)], b)])); PUT(garis([(28, 7), (34, 6)], 1, C(g.get("ikat") or g["sabuk"])))
    PUT(bentuk([(24, 31), (21, 24), (21, 16), (25, 10), (32, 6), (40, 6), (46, 11), (49, 18), (48, 27), (44, 33), (31, 34)], c))
    PUT(wajah); PUT(garis([(29, 28), (29, 29)], 3, k2))
    PUT(bentuk([(25, 32), (21, 25), (20, 17), (24, 10), (31, 6), (40, 6), (47, 11), (50, 19), (49, 28), (46, 30), (46, 23), (43, 20), (41, 24), (38, 20), (35, 24), (33, 20), (31, 25), (30, 30), (28, 26)], a,
        [([(23, 17), (27, 11), (33, 9), (41, 10), (46, 15), (42, 15), (38, 13), (33, 14), (28, 17), (25, 21)], b), (["-", (25, 24), (27, 30)], c), (["-", (36, 15), (35, 19)], c), (["-", (47, 20), (47, 27)], c)]))
    if g.get("ikat"): PUT({q: w for q, w in {**{(x, 17+(x < 26)): C(g["ikat"]) for x in range(21, 50)}, **{(x, 18+(x < 26)): C("#c9b08c" if g["ikat"] == "#f6e2bf" else "#7d3d4c") for x in range(21, 50)}}.items()}); PUT(bentuk([(21, 18), (15, 16), (16, 20), (13, 24), (18, 22)], C(g["ikat"])))
    if g.get("jenggot"):
        PUT(bentuk([(32, 33), (36, 32), (40, 32), (44, 33), (43, 39), (39, 45), (35, 40)], b, [(["-", (37, 34), (39, 42)], a), (["-", (41, 34), (40, 40)], a)]))
        for x in (*range(32, 37), *range(41, 46)): F.im.putpixel((min(W-1, x+OX+dx), y_ := 25+OY+dy), b)
def _lepas(P):
    im = Image.new("RGBA", (W, H))
    for (x, y), c in P.items():
        if 0 <= x+OX < W and 0 <= y+OY < H: im.putpixel((x+OX, y+OY), c)
    return im
def kerangka(n, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", kepala_=(0, 0), alat=None, lutut=0):
    """dekat/jauh = (siku, tangan) relatif bahu. m = condong badan. lutut 1 = berlutut, 2 = sujud."""
    g = GAYA[n]; F = Fig(); p = g.get("pendek", 0); b = bob+p; k, k2 = g["kulit"]; a, a2, a3 = map(C, g["baju"]); s = C(g["sabuk"])
    if lutut: b += 11
    if lutut == 2: m, kepala_ = 30, (19, 17)
    def lengan(bx, T, dekat_):
        (e, h) = T; A = (bx+round(m*12/30), 39+b); e = (A[0]+e[0], A[1]+e[1]); h = (A[0]+h[0], A[1]+h[1]); K, B_ = ((k, k2), (a, a2)) if dekat_ else ((k2, k2), (a2, a2))
        F.put(garis([e, h], 3, *K)); F.put(garis([(h[0], h[1]), (h[0], h[1])], 4, K[0])); F.put(garis([A, e], 6, *B_))
    lengan(43, jauh, False)
    if alat and alat[0] == "belakang": F.put(alat[1])
    if lutut:
        F.put(bentuk([(22, 63), (22, 58), (27, 53), (42, 53), (48, 58), (49, 63)], a2 if g["kaki"] == "jubah" else k2, [([(22, 59), (27, 54), (40, 54), (40, 62), (22, 62)], a)] if g["kaki"] == "jubah" else []))
    elif g["kaki"] == "telanjang":
        for i, fx in ((1, 40), (0, 32)):
            dx, up = kaki[i]; hx = fx+round(m*.05); K = (k, k2) if i == 0 else (k2, k2)
            F.put(garis([(hx, 50+b), (fx+dx*.6+1, 56+b/2), (fx+dx, 61-up)], 4, *K)); F.put(bentuk([(fx+dx-2, 61-up), (fx+dx+4, 61-up), (fx+dx+5, 63-up), (fx+dx-2, 63-up)], C("#c98f62") if i == 0 else C("#93603f")))
    else:
        for i, fx in ((1, 40), (0, 32)):
            dx, up = kaki[i]; F.put(bentuk([(fx+dx-3, 59-up), (fx+dx+3, 59-up), (fx+dx+5, 63-up), (fx+dx-3, 63-up)], C("#642f2b") if i == 0 else C("#4a2530")))
        r0, r1 = min(d for d, _ in kaki), max(d for d, _ in kaki)
        F.put(bentuk([(29, 46+b), (44, 46+b), (47+max(0, r1), 60), (26+min(0, r0), 60)], a, [([(29, 46+b), (32, 46+b), (30+min(0, r0), 60), (26+min(0, r0), 60)], a2), (["-", (38, 48+b), (40+r1*.5, 60)], a2), (["-", (26+min(0, r0), 60), (47+max(0, r1), 60)], s)]))
    if lutut == 2:                                                         # punggung membungkuk ke depan
        F.put(bentuk([(26, 62), (25, 54), (30, 48), (40, 45), (50, 46), (54, 54), (50, 62)], a, [([(26, 62), (25, 54), (30, 58), (50, 62)], a2), (["-", (30, 49), (41, 46)], a3)])); F.put(garis([(30, 50), (34, 61)], 2, s))
    else:
        z = 50 if g["kaki"] == "telanjang" else 48
        body = bentuk([(29, 35), (43, 35), (46, 40), (46, z+2), (27, z+2), (27, 40)], a, [([(27, 40), (29, 35), (31, 36), (30, z+2), (27, z+2)], a2), (["-", (32, 35), (38, 43)], a3), (["-", (42, 35), (38, 42)], a3), ([(35, 35), (40, 35), (38, 39)], k), (["-", (27, z+2), (46, z+2)], a3)])
        F.put(geser(miring(body, m), 0, b)); F.put(geser(miring({(x, y): (s if y == 45 else tuple(v*3//4 for v in s[:3])+(255,)) for x in range(28, 46) for y in (45, 46)}, m), 0, b))
        if g.get("kesa"): F.put(geser(miring(bentuk([(30, 35), (35, 35), (46, 46), (46, 51), (41, 50)], C(g["kesa"]), [(["-", (32, 36), (45, 49)], C("#c97a2c")), (["-", (34, 35), (46, 46)], C("#f8c060"))]), m), 0, b))
    if alat and alat[0] == "tengah": F.put(alat[1])
    if lutut != 2: kepala(F, g, mata, kepala_[0], kepala_[1]+b, m)
    else: kepala(F, g, mata, kepala_[0], kepala_[1]+b-p-11+p)
    if alat and alat[0] == "depan": F.put(alat[1])
    lengan(29 if lutut != 2 else 30, dekat, True); return F.im
def tidur(i):
    """Biksu berbaring: kepala diputar, selimut naik turun mengikuti napas."""
    g = GAYA["biksu"]; F = Fig(); kepala(F, g, "kedip", 0, 0); h = F.im.crop((30, 8, 66, 50)).rotate(90); im = Image.new("RGBA", (W, H)); o = Fig(); n = (0, 1, 1, 0)[i]
    o.put({(x, y): C("#f6e2bf" if y < 62 else "#c9a98a") for x in range(-8, 78) for y in range(59, 64)}); o.put(bentuk([(-7, 51), (12, 51), (14, 59), (-9, 59)], C("#8d7f9c"), [(["-", (-6, 52), (11, 52)], C("#b3a3b8"))]))
    im.alpha_composite(o.im); im.alpha_composite(h, (4, 30)); s = Fig()
    s.put(bentuk([(26, 62), (26, 46-n), (34, 42-n), (50, 43-n), (66, 46), (78, 50), (79, 62)], C("#4f6f8c"), [([(26, 62), (26, 55), (79, 58), (79, 62)], C("#35506e")), (["-", (34, 43-n), (50, 44-n)], C("#7fa0b8")), (["-", (27, 46-n), (27, 61)], C("#f6e2bf")), (["-", (28, 46-n), (28, 61)], C("#f6e2bf"))]))
    im.alpha_composite(s.im); return im
def dayung_alat(h, hi):
    (hx, hy) = h; return ("depan", garis([(hx-4, hy-7), (hx+13, hy+24)], 2, C("#93603f"), C("#6b3d38")))

def klip():
    K = {}
    def orang(n, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", kepala_=(0, 0), alat=None, lutut=0, fase=0.0, amp=1.0):
        if n == "nelayan_a": return kakak.gambar(sys.modules[__name__], W, H, OX, OY, dekat, jauh, bob, m, kaki, mata, fase, amp, alat)
        return kerangka(n, dekat, jauh, bob, m, kaki, mata, kepala_, alat, lutut)
    for n in ("nelayan_a", "nelayan_b"):
        D = []
        for i in range(8):
            t = math.tau*i/8; x, y = round(4*math.cos(t)), round(2*math.sin(t)); D.append(orang(n, ((3, 5), (13+x, 5+y)), ((0, 5), (3+x, 1+y)), (1 if y > 0 else 0), 3*math.cos(t), mata="kedip" if i == 6 else "buka", alat=dayung_alat((40+x, 44+y), 0), fase=i/8))
        K[n, "dayung"] = (D, [4]*8, True)
        G = [(((-4, 4), (-9, 7)), ((-6, 4), (-14, 6)), 1, -4, "buka"), (((-5, 3), (-12, 4)), ((-8, 3), (-16, 3)), 2, -8, "kuat"), (((-3, -3), (-6, -11)), ((-6, -4), (-9, -12)), 0, -3, "kuat"), (((5, -2), (14, -5)), ((4, -4), (12, -10)), 0, 5, "kuat"),
             (((6, 0), (15, -3)), ((5, -1), (13, -4)), 1, 9, "buka"), (((6, 2), (15, 1)), ((5, 1), (13, 0)), 1, 8, "buka"), (((5, 4), (12, 5)), ((3, 4), (9, 5)), 0, 4, "buka"), (((3, 5), (8, 8)), ((2, 5), (5, 8)), 0, 1, "buka")]
        K[n, "lempar"] = ([orang(n, a, b, q, m, mata=e, fase=i/5, amp=1.6) for i, (a, b, q, m, e) in enumerate(G)], [5, 7, 3, 2, 3, 5, 5, 6], False)
        T = []
        for i in range(8):
            u = math.sin(math.tau*i/8); T.append(orang(n, ((4, 4), (round(10+5*u), round(3-u))), ((3, 4), (round(6-5*u), round(3+u))), i % 4 // 2, -5-round(2*abs(u)), mata="kuat", kaki=((-2, 0), (2, 0)), fase=i/4, amp=1.4))
        K[n, "tarik"] = (T, [3]*8, True)
        K[n, "kaget"] = ([orang(n, ((-4, 0), (-7, -9+j)), ((5, 0), (9, -9+j)), j, -3, mata="kaget", fase=i/4, amp=1.8) for i, j in enumerate((1, 0, 1, 1))], [3, 4, 4, 4], True)
        K[n, "diam"] = ([orang(n, ((-1, 5), (1, 10)), ((1, 5), (2, 10)), i % 4 // 2, 0, mata="kedip" if i == 7 else "buka", fase=i/8) for i in range(8)], [7]*7+[4], True)
    n = "kepala_desa"; st = [(4, 0), (1, 0), (-2, 0), (-4, 1), (0, 2), (4, 1)]; sw = (-5, -2, 3, 6, 3, -2)
    K[n, "jalan"] = ([orang(n, ((sw[i]//2, 5), (sw[i], 9-abs(sw[i])//4)), ((-sw[i]//2, 5), (-sw[i], 9)), (1, 0, 0)[i % 3], 1, (st[i], st[(i+3) % 6])) for i in range(6)], [4]*6, True)
    K[n, "diam"] = ([orang(n, ((3, 5), (8, 4)), ((1, 5), (-1, 5)), i // 2, 0, mata="kedip" if i == 3 else "buka") for i in range(4)], [8, 8, 8, 4], True)
    K[n, "sujud"] = ([orang(n, ((3, 5), (8, 4)), ((1, 5), (-1, 5)), 0, 0), orang(n, ((3, 5), (8, 2)), ((1, 5), (-1, 3)), 4, 4, mata="kaget"), orang(n, ((4, 4), (10, 1)), ((2, 4), (0, 1)), 0, 0, lutut=1), orang(n, ((4, 4), (10, 1)), ((2, 4), (0, 1)), 0, 5, mata="kedip", lutut=1),
                      orang(n, ((9, 9), (22, 11)), ((6, 8), (14, 12)), 0, mata="kedip", lutut=2), orang(n, ((9, 9), (22, 11)), ((6, 8), (14, 12)), 0, mata="kedip", lutut=2)], [6, 6, 8, 6, 14, 14], False)
    n = "biksu"; K[n, "tidur"] = ([tidur(i) for i in range(4)], [12]*4, True)
    K[n, "bangun"] = ([orang(n, ((-5, 4), (-8, 9)), ((4, 4), (8, 9)), 0, -5, mata="kaget", lutut=1), orang(n, ((-5, 4), (-8, 9)), ((4, 4), (8, 9)), 1, -3, mata="kaget", lutut=1), orang(n, ((4, 4), (11, 2)), ((1, 4), (1, 2)), 0, 0, lutut=1), orang(n, ((4, 4), (12, 0)), ((1, 4), (-1, 0)), 0, 1, mata="kedip", lutut=1)], [5, 8, 8, 20], False)
    K[n, "doa"] = ([orang(n, ((4, 4), (12, 0)), ((1, 4), (-1, 0)), 0, 1+i, mata="kedip", lutut=1) for i in (0, 1, 3, 1)], [12, 8, 16, 8], True)
    for n in ("anak_a", "anak_b"):
        K[n, "susun"] = ([orang(n, a, b, q, m, mata=e) for a, b, q, m, e in ((((3, 4), (8, 8)), ((2, 4), (5, 9)), 1, 3, "buka"), (((4, 4), (11, 9)), ((3, 4), (8, 10)), 2, 6, "buka"), (((4, 2), (11, 2)), ((3, 2), (8, 2)), 1, 3, "buka"), (((4, -2), (12, -6)), ((3, -2), (9, -7)), 0, 2, "buka"), (((4, -2), (13, -7)), ((3, -2), (10, -8)), -1, 4, "senang"), (((3, 3), (8, 4)), ((2, 3), (5, 5)), 0, 1, "senang"))], [5, 6, 4, 4, 7, 5], True)
        K[n, "senang"] = ([orang(n, ((-4, -2), (-6, -10+j)), ((4, -2), (7, -11+j)), j, 0, mata="senang", kaki=((-u, u), (u, 0))) for j, u in ((1, 0), (0, 1), (-1, 2), (0, 1))], [4, 3, 4, 3], True)
    return K
def build():
    OUT.mkdir(parents=True, exist_ok=True); K = klip(); M = {}
    for n in GAYA:
        B = {c: v for (q, c), v in K.items() if q == n}; w = max(len(v[0]) for v in B.values()); s = Image.new("RGBA", (W*w, H*len(B))); M[n] = {"file": f"{n}.png", "clips": {}}
        for r, (c, (F, t, loop)) in enumerate(B.items()):
            for i, f in enumerate(F): s.paste(f, (i*W, r*H))
            M[n]["clips"][c] = {"row": r, "ticks": t, "loop": loop}
        s.save(OUT/f"{n}.png", optimize=True)
    (OUT/"kisah.json").write_text(json.dumps({"frame": {"w": W, "h": H}, "pivot": {"x": 48, "y": 72}, "tick_ms": 41.6667, "characters": M}, indent=1)+"\n")
if __name__ == "__main__": sys.modules["build_tokoh_kisah"] = sys.modules[__name__]; build()
