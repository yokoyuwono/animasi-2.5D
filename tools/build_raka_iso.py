"""Raka versi isometrik 2:1 dan ubin 64x32. Jalankan: python3 tools/build_raka_iso.py  (butuh Pillow)

SE = tampak depan, NE = tampak belakang; SW dan NW memakai cermin horizontal.
Pivot (32,54): kaki menyebar di sekitar pivot, sehingga tetap di dalam area aman 4..59.
"""
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
from build_raka import PAL, blank, c, limb, outline, stamp

ROOT = Path(__file__).resolve().parent.parent / "assets"
PX, PY = 32, 54
STEP = (2, 1)                       # px layar per frame; 16 frame = 1 ubin
HEAD = {"se": """
.....LLLLHH...
...LLLLLHHHHH.
..LLLLHHHHHHHH
.LLLHHHHHHHHHH
.HHHHHHHHHHHHH
.HHHHHHHHHHHHH
.HHHHHSHHHSHHH
.hHHSSSSSHSSSh
.hHaSSwoSSwoS.
.hhaSSwoSSwoS.
..haSSwoSSwoS.
...aSSSSSSSSS.
....aSSSSooS..
.....aaSSSS...
""".split(), "ne": """
....LLLLLHH...
..LLLLLLHHHHH.
.LLLLLHHHHHHHH
.LLLHHHHHHHHHH
.HHHHHHHHHHHHH
.HHHHHHHHHHHHH
.HHHHHHHHHHHHH
.hHHHHHHHHHHSS
.hhHHHHHHHHaSS
.hhHHHHHHHHaSS
..hhHHHHHHHHSS
..hhhHHHHHHhS.
...hhhhHHhha..
.....hhhhaa...
""".split()}
TORSO = {"se": """
..rRRRRRRR..
.trRRRRRRrU.
.tTTTrRRTUU.
.tTTTTRrTTU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.ttTTTTTTTT.
..tTTTTTTT..
..ttttttttt.
..pPPPPPPQ..
..pPPPPPPQ..
..pppppppp..
""".split(), "ne": """
..rrrRRRRR..
.tTrrRRRRTU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.ttTTTTTTTU.
.ttTTTTTTTU.
.ttTTTTTTTT.
..ttTTTTTT..
..ttttttttt.
..ppPPPPPQ..
..ppPPPPPQ..
..pppppppp..
""".split()}

def iso_leg(hx, hy, fx, fy, lift, vy, k, hi, shoe):
    """fx, fy = posisi telapak di lantai (relatif pivot); vy = arah hadap vertikal (+1 SE, -1 NE)."""
    im = blank(); ax, ay = PX+fx, PY-3+fy-lift; l = 8
    dx, dy = ax-hx, ay-hy; q = math.hypot(dx, dy); assert q <= 2*l+.8, f"kaki terlalu jauh {q:.1f}"
    bend = math.sqrt(max(0, l*l-(q/2)**2)); m = ((hx+ax)/2+bend*.9, (hy+ay)/2+bend*.3*vy)
    limb(im, [(hx, hy), m, (ax, ay)], 4, k, hi)
    d = ImageDraw.Draw(im); x, y = round(ax)-2, round(PY+fy-lift)
    d.rectangle((x, y-2, x+3, y), fill=c(shoe))
    d.rectangle((x+2, y-1, x+5, y+1) if vy > 0 else (x+2, y-3, x+5, y-1), fill=c(shoe))
    return im

def iso_arm(sx, sy, swing, vy, k, hi, hand):
    im = blank(); hx, hy = sx+2*swing, sy+10+vy*swing-abs(swing)*.6
    limb(im, [(sx, sy), ((sx+hx)/2-1, (sy+hy)/2), (hx, hy)], 3, k, hi)
    X, Y = round(hx), round(hy)+2; ImageDraw.Draw(im).rectangle((X-1, Y-1, X+1, Y+1), fill=c(hand)); return im

def pose(d, near=(0,0), far=(0,0), bob=0, sq=0, swing=0, tail=0):
    """near/far = (langkah s, angkat). Posisi telapak = s * STEP searah hadap. near = sisi kanan badan."""
    im = blank(); vy = 1 if d == "se" else -1; side = -1 if d == "se" else 1   # sisi kanan di layar
    put = lambda p: im.alpha_composite(outline(p)); ty = bob+sq-1; hip = 36+bob
    foot = lambda s, sd: (s*STEP[0]+sd*3, s*STEP[1]*vy+(1 if sd == side else -1))
    def scarf():
        p = blank(); x, y = 28, 25+ty
        pts = [(x,y),(x-6,y-1+tail),(x-10,y+1+tail*2)] if d == "se" else [(x+3,y),(x-4,y+2+tail),(x-10,y+5+tail*2)]
        limb(p, pts, 3, 'r', 'R' if d == "ne" else None); put(p)
    if d == "se": scarf()
    put(iso_arm(PX-side*6, 27+ty, swing, vy, 't', None, 'a'))
    fx, fy = foot(far[0], -side); put(iso_leg(PX-side*2, hip, fx, fy, far[1], vy, 'p', None, 'h'))
    fx, fy = foot(near[0], side); put(iso_leg(PX+side*2, hip+1, fx, fy, near[1], vy, 'P', 'Q', 'r'))
    p = blank(); stamp(p, TORSO[d], 26, 23+ty); put(p)
    if d == "ne": scarf()
    p = blank(); stamp(p, HEAD[d], 25, 9+ty); put(p)
    put(iso_arm(PX+side*6, 28+ty, -swing, vy, 'T', 'U', 'S'))
    return im

HALF = [(1,(2,0),(-2,1),2.5), (2,(1,0),(-1.5,3),1.5), (1,(0,0),(0,4),0), (0,(-1,0),(1.5,3),-1.5)]
WALK = [dict(bob=b, near=A, far=B, swing=s) if i < 4 else dict(bob=b, near=B, far=A, swing=-s)
        for i in range(8) for b, A, B, s in [HALF[i % 4]]]
for i, w in enumerate(WALK): w["tail"] = [0, 1, 0, -1][(i-1) % 4]
IDLE = [dict(tail=1), dict(tail=0), dict(sq=1, tail=0), dict(sq=1, tail=1)]
CLIPS = {"idle": (IDLE, [8]*4), "walk": (WALK, [2]*8)}

# ---------- ubin: berlian 31 baris (lebar 4,8..64..8,4), tersambung tanpa celah pada geser (32,16) ----------
ENV = {"rumput":("#4d6b63","#6a8c70","#5b7b69"), "tanah":("#a8876b","#c9a884","#8c6e5a"),
       "batu":("#7d7a94","#a3a0b8","#625f7c"), "air":("#2a7a94","#7fd0d8","#24647f")}
SIDE = {"rumput":("#5a4448","#74564f"), "tanah":("#5a4448","#74564f"), "batu":("#454260","#57547a"), "air":("#1d4a5f","#235a70")}
def half(y): return 2*(min(y, 30-y)+1)
def tile(kind):
    im = Image.new("RGBA", (64, 48)); d = ImageDraw.Draw(im); base, hi, lo = ENV[kind]; rnd = random.Random(kind)
    for x in range(64):                                                # sisi balok setinggi 16 px
        y = 15+(x//2 if x < 32 else (63-x)//2); d.line((x, y, x, y+16), fill=SIDE[kind][x >= 32])
    for y in range(31): d.line((32-half(y), y, 31+half(y), y), fill=base)
    for _ in range(14):
        y = rnd.randint(4, 26); w = half(y)-6; x = 32+rnd.randint(-w, max(-w, w-3))
        d.line((x, y, x+(4 if kind == "air" else 2), y), fill=rnd.choice((hi, lo)))
    if kind == "batu":
        for k in range(-16, 17): d.point([(32+k, 15+k//2), (32+k, 15-k//2)], fill=lo)
    return im
def tree():
    im = blank(); d = ImageDraw.Draw(im); d.rectangle((29, 40, 34, 57), fill=c('H')); d.rectangle((33, 40, 34, 57), fill=c('L'))
    for x, y, r, col in ((32,26,17,"#2f5a5a"),(22,31,10,"#2f5a5a"),(42,31,10,"#2f5a5a"),(33,22,14,"#3f7d68"),(24,29,7,"#3f7d68"),(41,29,7,"#3f7d68"),(36,17,8,"#6fb07a"),(43,26,4,"#6fb07a")):
        d.ellipse((x-r, y-r, x+r, y+r), fill=col)
    return outline(im)

def build():
    out = ROOT/"characters/raka/iso"; out.mkdir(parents=True, exist_ok=True); F = {}; meta = {}
    sheet = Image.new("RGBA", (512, 256)); row = 0; ok = {c(k) for k in PAL} | {(0, 0, 0, 0)}
    for name, (poses, ticks) in CLIPS.items():
        for d in ("se", "ne"):
            fr = F[name, d] = [pose(d, **p) for p in poses]; strip = Image.new("RGBA", (64*len(fr), 64))
            for i, im in enumerate(fr):
                b = im.getbbox(); assert b[0] >= 4 and b[1] >= 4 and b[2] <= 60 and b[3] <= 60, (name, d, i, b)
                assert {im.getpixel((x, y)) for x in range(64) for y in range(64)} <= ok
                sheet.paste(im, (i*64, row*64)); strip.paste(im, (i*64, 0))
            strip.save(out/f"raka_{name}_{d}.png")
            meta[f"{name}_{d}"] = {"row": row, "ticks": ticks, "loop": True, **({"step_px": [2, 1 if d == "se" else -1]} if name == "walk" else {})}
            row += 1
    for i in range(4):          # telapak tumpu harus diam di lantai saat badan maju
        assert WALK[i]["near"][0]+i == 2 and WALK[i+4]["far"][0]+i == 2
    sheet.save(out/"raka_iso_sheet.png")
    meta = {"spec":"px64-iso/1.0","character":"raka","projection":"iso 2:1","frame":{"w":64,"h":64},"pivot":{"x":PX,"y":PY},
            "tick_ms":41.6667,"sheet":{"file":"raka_iso_sheet.png","columns":8,"rows":4},"mirror":{"sw":"se","nw":"ne"},
            "tile":{"w":64,"h":32,"walk_frames_per_tile":16},"clips":meta}
    (out/"raka_iso.json").write_text(json.dumps(meta, indent=1)+"\n")
    tdir = ROOT/"tiles/iso"; tdir.mkdir(parents=True, exist_ok=True); T = {k: tile(k) for k in ENV}
    for k, t in T.items(): t.save(tdir/f"iso_{k}.png")
    T["pohon"] = tree(); T["pohon"].save(tdir/"iso_pohon.png")
    return F, T, sheet

if __name__ == "__main__":
    build(); print("OK: 24 frame isometrik dan 5 aset panggung")
