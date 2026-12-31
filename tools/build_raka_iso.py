"""Raka versi isometrik 2:1 dan ubin 64x32. Jalankan: python3 tools/build_raka_iso.py  (butuh Pillow)

SE = tampak depan, NE = tampak belakang; SW dan NW memakai cermin horizontal.
Pivot (32,54): kaki menyebar di sekitar pivot, sehingga tetap di dalam area aman 4..59.
"""
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
from build_raka import EYES, MOUTH, PAL, blank, c, limb, outline, stamp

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
    """swing = ayunan maju/mundur; atau (maju, turun) untuk menaruh tangan bebas searah hadap."""
    im = blank()
    if isinstance(swing, tuple): hx, hy = sx+2*swing[0], sy+swing[1]+vy*swing[0]
    else: hx, hy = sx+2*swing, sy+10+vy*swing-abs(swing)*.6
    limb(im, [(sx, sy), ((sx+hx)/2-1, (sy+hy)/2), (hx, hy)], 3, k, hi)
    X, Y = round(hx), round(hy)+2; ImageDraw.Draw(im).rectangle((X-1, Y-1, X+1, Y+1), fill=c(hand)); return im

def pose(d, near=(0,0), far=(0,0), bob=0, sq=0, swing=0, tail=0, lean=0, an=None, af=None,
         eyes=None, mouth=None, effect=None, lie=None):
    """near/far = (langkah s, angkat). Posisi telapak = s * STEP searah hadap. near = sisi kanan badan."""
    im = blank(); vy = 1 if d == "se" else -1; side = -1 if d == "se" else 1   # sisi kanan di layar
    put = lambda p: im.alpha_composite(outline(p)); ty = bob+sq-1; hip = 36+bob
    an = -swing if an is None else an; af = swing if af is None else af
    lx, ly = round(lean*2), round(lean*vy); ty += ly       # condong searah hadap
    if lie is not None: d, vy, side = "se", 1, -1
    foot = lambda s, sd: (s*STEP[0]+sd*3, s*STEP[1]*vy+(1 if sd == side else -1))
    def scarf():
        p = blank(); x, y = 28+lx, 25+ty
        pts = [(x,y),(x-6,y-1+tail),(x-10,y+1+tail*2)] if d == "se" else [(x+3,y),(x-4,y+2+tail),(x-10,y+5+tail*2)]
        limb(p, pts, 3, 'r', 'R' if d == "ne" else None); put(p)
    if d == "se": scarf()
    put(iso_arm(PX-side*6+lx, 27+ty, af, vy, 't', None, 'a'))
    fx, fy = foot(far[0], -side); put(iso_leg(PX-side*2, hip, fx, fy, far[1], vy, 'p', None, 'h'))
    fx, fy = foot(near[0], side); put(iso_leg(PX+side*2, hip+1, fx, fy, near[1], vy, 'P', 'Q', 'r'))
    if lx:                           # pinggul penyambung saat badan condong
        p = blank(); ImageDraw.Draw(p).polygon([(28+lx, 33+ty), (35+lx, 33+ty), (35, hip+3), (28, hip+3)], fill=c('P')); put(p)
    p = blank(); stamp(p, TORSO[d], 26+lx, 23+ty); put(p)
    if d == "ne": scarf()
    p = blank(); stamp(p, HEAD[d], 25+lx, 9+ty)
    if d == "se" and eyes: [stamp(p, EYES[eyes], 25+lx+col, 9+ty+8) for col in (6, 10)]
    if d == "se" and mouth: stamp(p, MOUTH[mouth], 25+lx+7, 9+ty+11)
    put(p)
    put(iso_arm(PX+side*6+lx, 28+ty, an, vy, 'T', 'U', 'S'))
    if effect: effect(ImageDraw.Draw(im), PX+side*6+lx, 28+ty, vy)
    if lie is not None:             # rebah: putar 90 derajat lalu geser per 2 kolom mengikuti sumbu 2:1
        im = im.transpose(Image.Transpose.ROTATE_90); q = blank(); b = im.getbbox(); s = 1 if lie[0] == "se" else -1
        for x in range(b[0], b[2]):
            for y in range(b[1], b[3]):
                px = im.getpixel((x, y))
                if px[3]: q.putpixel((x, y-b[3]+PY+2-lie[1]+s*((x-32)//2)), px)
        im = q
    return im

HALF = [(1,(2,0),(-2,1),2.5), (2,(1,0),(-1.5,3),1.5), (1,(0,0),(0,4),0), (0,(-1,0),(1.5,3),-1.5)]
WALK = [dict(bob=b, near=A, far=B, swing=s) if i < 4 else dict(bob=b, near=B, far=A, swing=-s)
        for i in range(8) for b, A, B, s in [HALF[i % 4]]]
for i, w in enumerate(WALK): w["tail"] = [0, 1, 0, -1][(i-1) % 4]
IDLE = [dict(tail=1), dict(tail=0), dict(sq=1, tail=0), dict(sq=1, tail=1)]
RH = [(2,(1.5,0),(-3,7),2.5,(5,3)), (1,(-1.5,0),(0,7),0,(2,7)), (-1,(-3,4),(3,5),-2.5,(-2,8))]
RUN = []
for i in range(6):                  # maju (6,3) px per frame; satu telapak menapak 2 frame, lalu melayang
    b, A, B, s_, _ = RH[i % 3]; n = i < 3; fwd, back = (3, 4), (-2.5, 6)
    arms = {2.5:(back, fwd), 0:((0,8), (1,7)), -2.5:(fwd, back)}[s_]
    RUN.append(dict(bob=b, near=A if n else B, far=B if n else A, an=arms[0] if n else arms[1], af=arms[1] if n else arms[0], lean=1, tail=(0,1,-1)[i%3]))
JUMP = [dict(bob=5, near=(0,0), far=(0,0), an=(-3,6), af=(-3,6), tail=-1),
        dict(bob=-1, near=(-1,1), far=(0,1), an=(3,-3), af=(3,-5), tail=2), dict(bob=-1, near=(-1.5,4), far=(1.5,7), an=(3,-4), af=(3,-6), tail=3),
        dict(near=(-.5,7), far=(1.5,9), an=(4,3), af=(4,2), tail=0), dict(near=(-.5,3), far=(1.5,3), an=(-4,0), af=(4,-3), tail=-3),
        dict(bob=5, near=(-.5,0), far=(.5,0), an=(3,7), af=(3,6), tail=-2)]
def smear(d, x, y, vy):
    for o in (-3, 4):
        for i in range(5): d.line((x+4+i*2, y+o+vy*(2+i), x+5+i*2, y+o+vy*(2+i)), fill=c('w'))
def spark(d, x, y, vy):
    X, Y = x+14, y+vy*8
    for q in ((X,Y-5,X,Y-4),(X,Y+4,X,Y+5),(X+3,Y,X+4,Y),(X+3,Y-4,X+3,Y-4),(X+3,Y+4,X+3,Y+4)): d.rectangle(q, fill=c('w'))
ATTACK = [dict(bob=2, lean=-1, near=(-1.5,0), far=(1.5,0), an=(-3,5), af=(3,4), tail=1), dict(bob=3, lean=-1.5, near=(-1.5,0), far=(1.5,0), an=(-4,4), af=(3,3), tail=1),
          dict(bob=2, lean=1, near=(-2,0), far=(2,0), an=(5,0), af=(-2,7), tail=-1, mouth="E", effect=smear), dict(bob=2, lean=1.5, near=(-2,0), far=(2,0), an=(5.5,0), af=(-2.5,7), tail=-2, mouth="A", effect=spark),
          dict(bob=2, lean=1, near=(-1.5,0), far=(1.5,0), an=(4,4), af=(-1,8), tail=0), dict(bob=1, near=(-1,0), far=(1,0), an=(2,7), af=(1,8), tail=1)]
HURT = [dict(bob=1, lean=-1.5, near=(-1,0), far=(1,0), an=(4,3), af=(4,1), tail=-2, eyes="wince", mouth="A"),
        dict(bob=2, lean=-.5, near=(-1,0), far=(1,0), an=(3,6), af=(3,5), tail=1, eyes="wince", mouth="E")]
KO = [HURT[0], dict(bob=5, lean=-2, near=(-1,0), far=(1,0), an=(4,2), af=(4,0), tail=-3, eyes="wince", mouth="O"),
      dict(bob=11, lean=-3, near=(2,1), far=(2.5,1), an=(4,2), af=(4,0), tail=-3, eyes="wince", mouth="A"),
      dict(lie=4, eyes="wince", mouth="A"), dict(lie=0, eyes="wince"), dict(lie=0, eyes="closed")]
ONE = {"jump": {"z_peak":24,"air_ticks":[3,15]}, "attack": {"events":{"2":"whoosh","3":"hit"}}, "hurt": {}, "ko": {}}
SPEED = {"walk": 1, "run": 3}
CLIPS = {"idle": (IDLE, [8]*4), "walk": (WALK, [2]*8), "run": (RUN, [2]*6), "jump": (JUMP, [3,1,4,3,4,4]),
         "attack": (ATTACK, [4,2,1,3,2,4]), "hurt": (HURT, [2,6]), "ko": (KO, [3,3,2,2,4,12])}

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
    sheet = Image.new("RGBA", (512, 64*2*len(CLIPS))); row = 0; ok = {c(k) for k in PAL} | {(0, 0, 0, 0)}
    for name, (poses, ticks) in CLIPS.items():
        for d in ("se", "ne"):
            fr = F[name, d] = [pose(d, **({**p, "lie":(d, p["lie"])} if "lie" in p else p)) for p in poses]; strip = Image.new("RGBA", (64*len(fr), 64))
            for i, im in enumerate(fr):
                b = im.getbbox(); assert b[0] >= 4 and b[1] >= 4 and b[2] <= 60 and b[3] <= 60, (name, d, i, b)
                assert {im.getpixel((x, y)) for x in range(64) for y in range(64)} <= ok
                sheet.paste(im, (i*64, row*64)); strip.paste(im, (i*64, 0))
            strip.save(out/f"raka_{name}_{d}.png")
            meta[f"{name}_{d}"] = {"row": row, "ticks": ticks, "loop": name not in ONE, **ONE.get(name, {}),
                                 **({"step_px": [2*SPEED[name], SPEED[name]*(1 if d == "se" else -1)]} if name in SPEED else {})}
            row += 1
    for i in range(4):          # telapak tumpu harus diam di lantai saat badan maju
        assert WALK[i]["near"][0]+i == 2 and WALK[i+4]["far"][0]+i == 2
    sheet.save(out/"raka_iso_sheet.png")
    meta = {"spec":"px64-iso/1.0","character":"raka","projection":"iso 2:1","frame":{"w":64,"h":64},"pivot":{"x":PX,"y":PY},
            "tick_ms":41.6667,"sheet":{"file":"raka_iso_sheet.png","columns":8,"rows":2*len(CLIPS)},"mirror":{"sw":"se","nw":"ne"},
            "tile":{"w":64,"h":32,"walk_frames_per_tile":16},"clips":meta}
    (out/"raka_iso.json").write_text(json.dumps(meta, indent=1)+"\n")
    tdir = ROOT/"tiles/iso"; tdir.mkdir(parents=True, exist_ok=True); T = {k: tile(k) for k in ENV}
    for k, t in T.items(): t.save(tdir/f"iso_{k}.png")
    T["pohon"] = tree(); T["pohon"].save(tdir/"iso_pohon.png")
    return F, T, sheet

if __name__ == "__main__":
    f, _, _ = build(); print("OK:", sum(map(len, f.values())), "frame isometrik dan 5 aset panggung")
