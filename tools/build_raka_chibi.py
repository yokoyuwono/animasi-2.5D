"""Impor E01-Senang.gif (64x64 diperbesar 6x) lalu turunkan klip diam dan jalan dari piksel aslinya."""
import json, math
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent.parent/"assets/characters/raka_chibi"
HIP = 55                                   # baris ini ke bawah = celana dan bot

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

def pose(src, bob, phase, amp, legs=((0, 0), (0, 0))):
    """bob: badan turun n px. legs: (geser, angkat) untuk kaki kiri dan kanan."""
    P = px(src); out = {}
    for (x, y), c in P.items():            # pinggul diam, menutup celah di balik mantel
        if HIP <= y < HIP+3 and 24 <= x <= 43: out[x, y+min(bob, 1)] = c
    for side, (dx, up) in enumerate(legs):
        for (x, y), c in sorted(P.items(), key=lambda k: k[0][1]):
            if y >= HIP and (x >= 34) == bool(side):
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

O, TEAL, SK, SK2, BR, BR2 = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4))+(255,) for h in ("32082a", "276e7a", "f9a159", "b76b50", "8b4530", "632f2a")]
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

SWING = {2: ((1, 3), (5, 3)), 1: ((0, 3), (2, 5)), -1: ((-1, 3), (-2, 5)), -2: ((-2, 3), (-4, 5))}   # siku, tangan
def arm(im, sx, sy, f, back=1):
    """Lengan bawah bersiku. f: 2 = ayun depan penuh, -2 = belakang penuh; back: seberapa jauh ke belakang."""
    (ex, ey), (hx, hy) = SWING[f]
    if f < 0: ex, hx = round(ex*back), round(hx*back)
    path = [(ex*k/3, ey*k/3) for k in range(4)]+[(ex+(hx-ex)*k/4, ey+(hy-ey)*k/4) for k in range(1, 5)]; P = {}
    for k, (x, y) in enumerate(path):
        lo, hi = (BR2, BR) if k in (4, 5) else (SK2, SK)
        for dx in (-1, 0, 1):
            for dy in (0, 1) if k < 6 else (-1, 0, 1): P[sx+round(x)+dx, sy+round(y)+dy] = lo if dx < 0 and k < 6 else hi
    for x, y in P:
        for q in ((x-1, y), (x+1, y), (x, y+1), (x, y-1)):
            if q not in P and q[1] >= sy: im.putpixel(q, O)
    for q, c in P.items(): im.putpixel(q, c)

def build():
    src = load(); buka, kedip = src[0], src[4]
    idle = [pose(kedip if i == 6 else buka, 1 if i % 4 >= 2 else 0, i/4, 1) for i in range(8)]
    step = [(4, 0), (1, 0), (-2, 0), (-5, 1), (0, 2), (5, 1)]          # 3 menapak (mundur 3 px), 3 mengayun
    swing = (-2, -1, 1, 2, 1, -1)         # lengan kiri; berlawanan dengan kaki kiri, lengan kanan kebalikannya
    walk = []
    for i in range(6):
        bob = (1, 0, 0)[i % 3]; k = swing[i]
        im = pose(no_arms(buka), bob, i/6, 1.5, (step[i], step[(i+3) % 6]))
        arm(im, 25, 43+bob, k); arm(im, 44, 43+bob, -k, .5); walk.append(im)
    clips = {"idle": (idle, [8]*6+[4, 8], True), "walk": (walk, [2]*6, True), "senang": (src, [2]*32, False)}
    sheet = Image.new("RGBA", (64*32, 64*3)); meta = {}
    for r, (n, (F, t, loop)) in enumerate(clips.items()):
        for i, f in enumerate(F):
            assert f.getbbox()[3] == 64, (n, i, f.getbbox()); sheet.paste(f, (i*64, r*64))
        meta[n] = {"row": r, "ticks": t, "loop": loop}
    sheet.save(OUT/"raka_chibi_sheet.png")
    (OUT/"raka_chibi.json").write_text(json.dumps({"spec": "px64/1.0", "character": "raka_chibi", "frame": {"w": 64, "h": 64}, "tick_ms": 41.6667,
        "pivot": {"x": 34, "y": 64}, "mirror": {"w": "e"}, "walk_px_per_s": 36, "clips": meta}, indent=1)+"\n")
    return clips

if __name__ == "__main__":
    for n, (F, t, _) in build().items(): print(n, len(F), "frame", round(sum(t)/24, 2), "detik")
    import base64
    root = OUT.parents[2]; t = (root/"demo/chibi_template.html").read_text()
    t = t.replace("/*META*/", (OUT/"raka_chibi.json").read_text().strip()).replace("/*SHEET*/", base64.b64encode((OUT/"raka_chibi_sheet.png").read_bytes()).decode())
    (root/"demo/chibi.html").write_text(t)
