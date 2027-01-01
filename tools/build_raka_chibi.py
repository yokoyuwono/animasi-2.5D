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

def build():
    src = load(); buka, kedip = src[0], src[4]
    idle = [pose(kedip if i == 6 else buka, 1 if i % 4 >= 2 else 0, i/4, 1) for i in range(8)]
    step = [(4, 0), (1, 0), (-2, 0), (-5, 1), (0, 2), (5, 1)]          # 3 menapak (mundur 3 px), 3 mengayun
    walk = [pose(buka, (1, 0, 0)[i % 3], i/6, 1.5, (step[i], step[(i+3) % 6])) for i in range(6)]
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
