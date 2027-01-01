"""Impor E01-Senang.gif (64x64 diperbesar 6x) lalu turunkan klip diam dan jalan dari piksel aslinya."""
import json, math
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent.parent/"assets/characters/raka_chibi"
HIP = 55                                   # baris ini ke bawah = celana dan bot

BOT = 59                                   # baris ini ke bawah = bot

def load():
    g = Image.open(OUT/"sumber/E01-Senang.gif"); F = []
    for i in range(g.n_frames):
        g.seek(i); big = g.convert("RGBA"); im = big.resize((64, 64), 0)
        assert im.resize(big.size, 0).tobytes() == big.tobytes(), "bukan kelipatan piksel bersih"
        F.append(im)
    return F

def px(im): return {(x, y): im.getpixel((x, y)) for y in range(64) for x in range(64) if im.getpixel((x, y))[3]}
def scarf(x, y): return x < 23 and 29 <= y <= 47 and not (x >= 20 and y >= 44)
def tassel(x, y): return x < 21 and 15 <= y < 29

def pose(src, bob, phase, amp, legs=((0, 0), (0, 0)), jalan=False):
    """bob: badan turun n px. legs: (geser, angkat) untuk kaki kiri dan kanan."""
    P = px(src); out = {}; K = {q: c for q, c in P.items() if q[1] >= HIP}
    if jalan:                              # kedua ujung bot searah jalan; bot jauh satu tingkat lebih gelap
        K = {((54-x if x < 34 and y >= BOT else x), y): (GELAP.get(c, c) if x >= 34 and y >= BOT else c) for (x, y), c in K.items()}
    for (x, y), c in P.items():            # pinggul diam, menutup celah di balik mantel
        if HIP <= y < HIP+3 and 24 <= x <= 43: out[x, y+min(bob, 1)] = c
    for side, (dx, up) in reversed(list(enumerate(legs))):      # kaki jauh dulu, kaki dekat menimpanya
        for (x, y), c in sorted(K.items(), key=lambda k: k[0][1]):
            if (x >= 34) == bool(side):
                k = min(1, (y-HIP)/4); out[x+round(dx*k), y-round(up*k)] = c
    def wave(x, lag, a): return round(a*math.sin(math.tau*(phase-lag-(22-x)*.018)))
    top = {}
    for (x, y), c in P.items():
        if y >= HIP+2 or (y >= HIP and not 21 <= x <= 46): continue
        if y >= HIP and c[:3] != (252, 232, 196) and sum(c[:3]) < 600: continue    # hanya ujung krem mantel
        d = bob
        if scarf(x, y): d += wave(x, .1, amp*min(1, (23-x)/9))
        elif tassel(x, y): d += wave(21, .2, amp*.7)
        top.setdefault((x, max(0, y+d)), c)
    out.update(top); im = Image.new("RGBA", (64, 64))
    for (x, y), c in out.items():
        if 0 <= x < 64 and 0 <= y < 64: im.putpixel((x, y), c)
    return im

O, TEAL, SK, SK2, BR, BR2 = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4))+(255,) for h in ("33082a", "296c7a", "f8a15a", "b56a50", "8c4532", "642f2b")]
TERANG = (181, 106, 80, 255)
GELAP = {TERANG: BR, BR: BR2, (133, 60, 47, 255): BR2}
def no_arms(src):
    """Lepas kedua lengan bawah; bekasnya ditutup mantel dan garis tepi."""
    im = src.copy()
    for y in range(43, 51):
        for x in range(20, 27):
            if x == 26 and y > 45: continue                      # tas tetap utuh
            im.putpixel((x, y), (0, 0, 0, 0) if x < 24 else O if x == 24 else TEAL)
        if y >= 46:
            for x in range(45, 49): im.putpixel((x, y), O if x == 45 else (0, 0, 0, 0))
    for q in ((43, 43), (44, 43), (43, 44)): im.putpixel(q, TEAL)
    return im

SK3 = (222, 155, 97, 255)                  # kulit lengan jauh, sedikit lebih redup
# Hadap kanan: lengan dekat = tangan kanan (sisi tas), lengan jauh = tangan kiri (sisi pedang).
NEAR = {2: ((1, 3), (6, 3)), 1: ((0, 3), (3, 5)), -1: ((-1, 3), (-2, 6)), -2: ((-2, 3), (-4, 6))}   # siku, tangan
FAR = {2: ((2, 3), (7, 2)), 1: ((1, 3), (4, 4)), -1: ((-1, 3), (-3, 5)), -2: ((-2, 3), (-5, 4))}
def arm(im, sx, sy, pts, skin, penuh=False):
    (ex, ey), (hx, hy) = pts; P = {}
    path = [(ex*k/3, ey*k/3) for k in range(4)]+[(ex+(hx-ex)*k/4, ey+(hy-ey)*k/4) for k in range(1, 5)]
    for k, (x, y) in enumerate(path):
        lo, hi = (BR2, BR) if k in (4, 5) else (SK2, skin)
        for dx in (-1, 0, 1):
            for dy in (0, 1) if k < 6 else (-1, 0, 1): P[sx+round(x)+dx, sy+round(y)+dy] = lo if dx < 0 and k < 6 else hi
    for x, y in P:
        for q in ((x-1, y), (x+1, y), (x, y+1), (x, y-1)):
            if q not in P and (penuh or q[1] >= sy): im.putpixel(q, O)
    for q, c in P.items(): im.putpixel(q, c)

def sleeve(im, d):
    """Ujung lengan baju dekat ikut bergeser 1 px searah ayunan."""
    if not d: return im
    for y in (41, 42):
        row = [im.getpixel((x, y)) for x in range(23, 30)]
        for i, c in enumerate(row): im.putpixel((23+i+d, y), c)
        im.putpixel((23, y) if d > 0 else (29, y), (0, 0, 0, 0) if d > 0 else TEAL)
    return im

# Berdoa: (badan turun, mata terpejam, tahap tangan 0 turun / 1 terangkat / 2 menangkup), tick
DOA = [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 2), (1, 1, 2), (2, 1, 2), (2, 1, 2), (1, 1, 2), (0, 1, 2), (0, 0, 2), (0, 0, 1), (0, 0, 0)]
DOA_T = [3, 3, 5, 6, 4, 18, 18, 4, 8, 6, 3, 3]
def telapak(im, x, y):
    """Dua telapak menangkup tegak; telapak jauh terlihat tipis di balik telapak dekat."""
    P = {(x+i, y+j): c for j, r in enumerate((".nf", ".nf", "nnf", "nnf", "nnf", "nnf", "gnf", "gn.")) for i, k in enumerate(r) if k != "." for c in ({"n": SK, "f": SK3, "g": SK2}[k],)}
    for a, b in P:
        for q in ((a-1, b), (a+1, b), (a, b-1), (a, b+1)):
            if q not in P: im.putpixel(q, O)
    for q, c in P.items(): im.putpixel(q, c)
def doa(buka, kedip, b, pejam, tahap, fase):
    src = kedip if pejam else buka
    if not tahap: return pose(src, b, fase, 1)
    im = Image.new("RGBA", (64, 64)); arm(im, 43, 43+b, ((3, 3), (1, 4)), SK3)       # siku jauh di balik badan
    im.alpha_composite(pose(no_arms(src), b, fase, 1))
    arm(im, 25, 43+b, ((2, 4), (7, 3)) if tahap == 1 else ((4, 4), (11, 2)), SK)
    if tahap == 2: telapak(im, 38, 37+b)
    return im
# Makan: (badan turun, mata terpejam, tangan 0 di dada / 1 di mulut). Makanannya digambar terpisah di titik "hand".
MAKAN = [(0, 0, 0), (1, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1), (0, 1, 1), (1, 1, 0), (0, 1, 0), (0, 0, 0)]
MAKAN_T = [5, 5, 5, 8, 5, 5, 5, 5, 8, 5, 5, 9]
# Bicara: (badan turun, mulut terbuka, lengan jauh 0 turun / 1 terangkat / 2 menunjuk ke atas)
BICARA = [(0, 1, 1), (0, 0, 2), (1, 1, 2), (1, 0, 2), (0, 1, 2), (0, 0, 2), (1, 1, 1), (1, 0, 1)]
BICARA_T = [3, 3, 4, 3, 3, 4, 3, 3]
TUNJUK = {1: ((4, 1), (9, -3)), 2: ((4, 0), (9, -7))}
def makan(buka, kedip, b, pejam, m, fase):
    im = pose(no_arms(kedip if pejam else buka), b, fase, 1); u = Image.new("RGBA", (64, 64)); arm(u, 43, 43+b, ((3, 3), (1, 4)), SK3); u.alpha_composite(im)
    arm(u, 25, 43+b, ((6, 3), (13, -5)) if m else ((4, 4), (12, 1)), SK, bool(m)); return u
def bicara(buka, b, mulut, j, fase):
    src = buka.copy()
    if mulut:
        for x in (38, 39): src.putpixel((x, 31), BR2); src.putpixel((x, 32), (220, 99, 69, 255))
    body = pose(no_arms(src) if j else src, b, fase, 1); im = Image.new("RGBA", (64, 64))
    if j: arm(im, 44, 42+b, TUNJUK[j], SK3, True)                                                        # lengan jauh di belakang badan
    im.alpha_composite(body)
    if j: arm(im, 25, 43+b, ((-1, 3), (1, 6)), SK)
    return im
# Kisah Senso-ji: lengan (dekat, jauh), badan turun, condong, mulut terbuka
def condong(im, n, pinggul=52, dada=36):
    """Badan condong n px: kepala dan dada bergeser utuh, perut menyambung bertahap ke pinggul yang diam."""
    if not n: return im
    o = Image.new("RGBA", im.size)
    for y in range(64): o.alpha_composite(im.crop((0, y, 64, y+1)), (max(0, k := round(n*min(1, max(0, (pinggul-y)/(pinggul-dada))))), y), (max(0, -k), 0))
    return o
KAGET = [(((-2, 2), (-5, -1)), ((3, 1), (7, -3)), 1, -1, 1), (((-3, 0), (-5, -6)), ((4, 0), (8, -7)), 0, -2, 1), (((-3, 0), (-5, -7)), ((4, 0), (8, -8)), 1, -2, 1), (((-3, 0), (-5, -6)), ((4, 0), (8, -7)), 0, -2, 1), (((-2, 3), (-3, 4)), ((3, 2), (6, 0)), 0, -1, 0)]
KAGET_T = [2, 3, 4, 6, 6]
INTIP = [(((4, 3), (9, 1)), ((4, 2), (8, 0)), 1, 1, 0), (((5, 3), (12, 0)), ((5, 2), (10, -2)), 2, 3, 0), (((5, 3), (12, 0)), ((5, 2), (10, -2)), 2, 4, 0), (((5, 3), (12, 0)), ((5, 2), (10, -2)), 1, 4, 0)]
INTIP_T = [4, 10, 12, 10]
ENDAP_T = [4]*6                            # jalan berjingkat: dua kali lebih lambat dari walk, kaki diangkat lebih tinggi
TARIK = [(((3, 1), (7, -2)), ((4, 1), (9, -3)), 0, -2, 1), (((3, 0), (7, -4)), ((4, 0), (9, -5)), 1, -4, 1), (((3, 1), (8, -2)), ((4, 1), (10, -3)), 0, -4, 1), (((3, 0), (7, -5)), ((4, 0), (9, -6)), 1, -4, 1)]
TARIK_T = [3]*4
def gerak(buka, kedip, dekat, jauh, b, n, mulut, fase, pejam=False, legs=((0, 0), (0, 0)), jalan=False, amp=1):
    src = (kedip if pejam else buka).copy()
    if mulut:
        for x in (38, 39): src.putpixel((x, 31), BR2); src.putpixel((x, 32), BR2); src.putpixel((x, 33), (220, 99, 69, 255))
    im = Image.new("RGBA", (64, 64)); arm(im, 44, 43+b, jauh, SK3, True); im.alpha_composite(pose(no_arms(src), b, fase, amp, legs, jalan)); arm(im, 25, 43+b, dekat, SK, True); return condong(im, n)
def build():
    src = load(); buka, kedip = src[0], src[4]
    idle = [pose(kedip if i == 6 else buka, 1 if i % 4 >= 2 else 0, i/4, 1) for i in range(8)]
    step = [(4, 0), (1, 0), (-2, 0), (-5, 2), (0, 3), (5, 1)]          # 3 menapak (mundur 3 px), 3 mengayun (maju, terangkat)
    swing = (-2, -1, 1, 2, 1, -1)         # lengan dekat; berlawanan dengan kaki dekat. Lengan jauh kebalikannya
    walk = []
    for i in range(6):
        bob = (1, 0, 0)[i % 3]; k = swing[i]; d = k//2 if abs(k) == 2 else 0
        body = pose(sleeve(no_arms(buka), d), bob, i/6, 1.5, ((step[i][0]+6, step[i][1]), (step[(i+3) % 6][0]-6, step[(i+3) % 6][1])), jalan=True)  # kedua kaki dirapatkan ke bawah pinggul
        im = Image.new("RGBA", (64, 64)); arm(im, 43, 43+bob, FAR[-k], SK3)      # di belakang badan
        im.alpha_composite(body); arm(im, 25+d, 43+bob, NEAR[k], SK); walk.append(im)
    clips = {"idle": (idle, [8]*6+[4, 8], True), "walk": (walk, [2]*6, True), "senang": (src, [2]*32, False),
             "doa": ([doa(buka, kedip, *q, i/8) for i, q in enumerate(DOA)], DOA_T, False),
             "makan": ([makan(buka, kedip, *q, i/8) for i, q in enumerate(MAKAN)], MAKAN_T, False),
             "bicara": ([bicara(buka, *q, i/8) for i, q in enumerate(BICARA)], BICARA_T, True),
             "kaget": ([gerak(buka, kedip, *q, i/5, amp=2) for i, q in enumerate(KAGET)], KAGET_T, False),
             "intip": ([gerak(buka, kedip, *q, i/4, pejam=False) for i, q in enumerate(INTIP)], INTIP_T, False),
             "endap": ([gerak(buka, kedip, ((4, 2), (9, -1+i % 2)), ((4, 1), (8, -3+i % 2)), (2, 1, 1)[i % 3], 2, 0, i/6, legs=((step[i][0]+6, step[i][1]*2), (step[(i+3) % 6][0]-6, step[(i+3) % 6][1]*2)), jalan=True) for i in range(6)], ENDAP_T, True),
             "tarik": ([gerak(buka, kedip, *q, i/4, pejam=True) for i, q in enumerate(TARIK)], TARIK_T, True)}
    sheet = Image.new("RGBA", (64*32, 64*len(clips))); meta = {}
    for r, (n, (F, t, loop)) in enumerate(clips.items()):
        for i, f in enumerate(F):
            assert f.getbbox()[3] == 64, (n, i, f.getbbox()); sheet.paste(f, (i*64, r*64))
        meta[n] = {"row": r, "ticks": t, "loop": loop}
    meta["makan"]["hand"] = [[38, 38+b] if m else [37, 44+b] for b, _, m in MAKAN]
    sheet.save(OUT/"raka_chibi_sheet.png")
    (OUT/"raka_chibi.json").write_text(json.dumps({"spec": "px64/1.0", "character": "raka_chibi", "frame": {"w": 64, "h": 64}, "tick_ms": 41.6667,
        "pivot": {"x": 34, "y": 64}, "mirror": {"w": "e"}, "walk_px_per_s": 36, "clips": meta}, indent=1)+"\n")
    return clips

if __name__ == "__main__":
    for n, (F, t, _) in build().items(): print(n, len(F), "frame", round(sum(t)/24, 2), "detik")
