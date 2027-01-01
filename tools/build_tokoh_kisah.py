"""Tokoh kisah Senso-ji (dua nelayan, kepala desa, biksu, dua anak). Kanvas 96x72, pivot (48,72), hadap kanan.
Urutan lapisan dan sisi dekat/jauh mengikuti docs/ATURAN_GERAK.md."""
import json, math, sys
from pathlib import Path
from PIL import Image, ImageDraw
import tokoh_nelayan_kakak as kakak, tokoh_pendukung as lain
OUT = Path(__file__).resolve().parent.parent/"assets/characters/kisah"
W, H, OX, OY = 96, 72, 12, 8
def C(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))+(255,)
TINTA = C("#33082a")
class Fig:
    def __init__(s): s.im = Image.new("RGBA", (W, H))
    def put(s, P, o=TINTA):
        P = {(x+OX, y+OY): c for (x, y), c in P.items()}
        for x, y in (P if o else ()):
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

TOKOH = ("nelayan_a", "nelayan_b", "kepala_desa", "biksu", "anak_a", "anak_b")
def dayung_alat(h, hi):
    (hx, hy) = h; return ("depan", garis([(hx-4, hy-7), (hx+13, hy+24)], 2, C("#93603f"), C("#6b3d38")))

def klip():
    K = {}
    MD = sys.modules[__name__]
    def orang(n, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", alat=None, fase=0.0, amp=1.0):
        return kakak.gambar(MD, W, H, OX, OY, dekat, jauh, bob, m, kaki, mata, fase, amp, alat) if n == "nelayan_a" else lain.adik(MD, dekat, jauh, bob, m, kaki, mata, fase, amp, alat)
    for n in ("nelayan_a", "nelayan_b"):
        D = []
        for i in range(8):
            t = math.tau*i/8; x, y = round(4*math.cos(t)), round(2*math.sin(t)); D.append(orang(n, ((3, 5), (13+x, 5+y)), ((0, 5), (3+x, 1+y)), (1 if y > 0 else 0), 3*math.cos(t), mata="kedip" if i == 6 else "buka", alat=dayung_alat((40+x, 44+y+(3 if n == "nelayan_b" else 0)), 0), fase=i/8))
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
    n = "kepala_desa"; st = [(4, 0), (1, 0), (-2, 0), (-4, 1), (0, 2), (4, 1)]; sw = (-3, -1, 2, 4, 2, -1); D = lambda *a, **k: lain.kepala_desa(MD, *a, **k)     # lengan dekat bertongkat, berlawanan dengan kaki dekat
    K[n, "jalan"] = ([D(((7, 5), (20+sw[i]//2, 6)), ((-sw[i]//2, 5), (-sw[i]*2, 8)), (1, 0, 0)[i % 3], 1, (st[i], st[(i+3) % 6]), fase=i/6, tongkat=(0, 2-sw[i])) for i in range(6)], [5]*6, True)
    K[n, "diam"] = ([D(((7, 5), (21, 6)), ((1, 5), (3, 9)), (0, 0, 1, 1)[i % 4], 0, mata="kedip" if i == 5 else "buka", fase=i/6, tongkat=(1, 2)) for i in range(6)], [8, 8, 8, 8, 8, 4], True)
    K[n, "sujud"] = ([D(((7, 5), (21, 6)), ((1, 5), (3, 9)), tongkat=(1, 2)), D(((3, 4), (9, -2)), ((4, 4), (10, -1)), 0, -2, mata="kaget", tongkat=None), D(((4, 5), (12, 3)), ((4, 4), (10, 3)), 0, 1, mata="buka", tahap=1), D(((4, 5), (12, 5)), ((4, 4), (11, 5)), 0, 5, mata="kedip", tahap=1),
                      D(None, None, mata="kedip", tahap=2), D(None, None, mata="kedip", tahap=2, fase=.5)], [6, 7, 8, 6, 14, 14], False)
    n = "biksu"; B = lambda *a, **k: lain.biksu(MD, *a, **k); K[n, "tidur"] = ([lain.biksu_tidur(MD, i) for i in range(4)], [12]*4, True); P = (((5, 5), (15, 3)), ((2, 4), (-1, 3)))
    lap = ((1, 6), (9, 10)), ((3, 5), (8, 9))                         # tangan di pangkuan
    K[n, "bangun"] = ([lain.biksu_tidur(MD, 0, True), lain.biksu_bangkit(MD, 33, 55, "kaget", .5), lain.biksu_bangkit(MD, 41, 49, "kaget", .85), B(*lap, -6, 4, mata="kaget", selimut=1), B(*lap, -4, -1, mata="kaget", selimut=1),
                       B(*lap, -4, 0, selimut=1), B(((3, 5), (11, 7)), ((2, 4), (-1, 3)), -5, 0, mata="buka", selimut=1), B(*P, -5, 0, doa=True, selimut=1)], [7, 3, 3, 4, 14, 3, 7, 20], False)
    K[n, "doa"] = ([B(*P, -5, i, doa=True, selimut=1) for i in (0, 1, 3, 1)], [12, 8, 16, 8], True)
    for n in ("anak_a", "anak_b"):
        A = lambda *a, **k: lain.anak(MD, n[-1], *a, **k)
        K[n, "susun"] = ([A(a, b, q, m, mata=e, fase=i/6) for i, (a, b, q, m, e) in enumerate(((((3, 4), (8, 8)), ((3, 4), (8, 8)), 1, 3, "buka"), (((4, 4), (11, 8)), ((4, 4), (11, 9)), 2, 6, "buka"), (((4, 2), (11, 2)), ((4, 2), (11, 2)), 1, 3, "buka"), (((4, 0), (12, -3)), ((4, -1), (11, -6)), 0, 2, "buka"), (((4, 0), (13, -3)), ((4, -1), (12, -6)), -1, 4, "senang"), (((3, 3), (8, 4)), ((3, 3), (8, 4)), 0, 1, "senang")))], [5, 6, 4, 4, 7, 5], True)
        K[n, "senang"] = ([A(((-4, -1), (-7, -8+j)), ((4, -1), (8, -8+j)), j, 0, mata="senang", kaki=((-u, 0), (u, 0)), fase=i/4, amp=1.4) for i, (j, u) in enumerate(((1, 0), (0, 1), (-1, 2), (0, 1)))], [4, 3, 4, 3], True)
    return K
def build():
    OUT.mkdir(parents=True, exist_ok=True); K = klip(); M = {}
    for n in TOKOH:
        B = {c: v for (q, c), v in K.items() if q == n}; w = max(len(v[0]) for v in B.values()); s = Image.new("RGBA", (W*w, H*len(B))); M[n] = {"file": f"{n}.png", "clips": {}}
        for r, (c, (F, t, loop)) in enumerate(B.items()):
            for i, f in enumerate(F): s.paste(f, (i*W, r*H))
            M[n]["clips"][c] = {"row": r, "ticks": t, "loop": loop}
        s.save(OUT/f"{n}.png", optimize=True)
    (OUT/"kisah.json").write_text(json.dumps({"frame": {"w": W, "h": H}, "pivot": {"x": 48, "y": 72}, "tick_ms": 41.6667, "characters": M}, indent=1)+"\n")
if __name__ == "__main__": sys.modules["build_tokoh_kisah"] = sys.modules[__name__]; build()
