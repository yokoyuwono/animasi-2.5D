"""Bangun aset karakter Raka (px64/1.0). Jalankan: python3 tools/build_raka.py  (butuh Pillow)"""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "assets/characters/raka"
PAL = {'o':'#1f1a2e','a':'#c9705a','S':'#f0a878','l':'#ffd6a5','h':'#3f2747','H':'#74404f','L':'#b0644f',
       't':'#1d4a5f','T':'#2a8a8c','U':'#7fdcae','p':'#2e2d55','P':'#4a5296','Q':'#8494d6',
       'r':'#a52a45','R':'#ec5a3c','w':'#fff4e0'}
NAMES = dict(zip(PAL, "outline kulit_gelap kulit kulit_terang rambut_gelap rambut rambut_terang baju_gelap baju "
             "baju_terang celana_gelap celana celana_terang aksen_gelap aksen putih".split()))
HEAD = """
.....LLLHH......
...LLLLHHHHH....
..LLLHHHHHHHH...
.HLLHHHHHHHHHH..
.HHHHHHHHHHHHH..
.HHHHHHHHHSHSS..
.HHHHHHHSHSSSl..
.hHHHSSSSSSSSS..
.hhHSaSSSSSSSS..
.hhhSaSSSSSSSS..
..hhaSSSSSSSS...
..hhaSSSSSSSS...
....aaSSSSSS....
.....aaaSSS.....
""".split()
TORSO = """
...rrRRRR...
..rrRRRRRR..
.tTTRRRRTU..
.tTTTTTTTUU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.tTTTTTTTTU.
.ttTTTTTTTT.
..tTTTTTTT..
..tttttttt..
..ppPPPPPP..
..ppPPPPPQ..
""".split()
# Mata di kolom 8 dan 11, baris 7; mulut di kolom 9, baris 11
EYES = {"open":["wo","wo","wo"], "half":["SS","ao","wo"], "closed":["SS","SS","oo"], "wince":["SS","oo","SS"]}
MOUTH = {"rest":["SSSS","SoSS","SSSS"], "A":["Sooo","SorR","Sooo"], "E":["SSSS","owwo","SSSS"],
         "O":["SooS","SrrS","SooS"], "MBP":["SSSS","aooS","SSSS"]}

def c(k): return tuple(int(PAL[k][i:i+2], 16) for i in (1, 3, 5)) + (255,)
def blank(): return Image.new("RGBA", (64, 64))
def stamp(im, rows, x, y):
    for j, r in enumerate(rows):
        for i, k in enumerate(r):
            if k != '.': im.putpixel((x+i, y+j), c(k))
def outline(im):
    a, out = im.load(), im.copy(); b = out.load()
    for y in range(64):
        for x in range(64):
            if not a[x, y][3] and any(0 <= x+i < 64 and 0 <= y+j < 64 and a[x+i, y+j][3]
                                      for i, j in ((1,0),(-1,0),(0,1),(0,-1))): b[x, y] = c('o')
    return out
def limb(im, pts, w, k, hi=None):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for i in range(41):
            X = round(x0+(x1-x0)*i/40-w/2+.01); Y = round(y0+(y1-y0)*i/40)
            for q in range(w):
                for v in range(2): im.putpixel((X+q, Y+v), c(hi if hi and q == w-1 else k))
def leg(hx, hy, fx, lift, toe, k, hi, shoe):
    im = blank(); ax, ay = 32+fx, 55-lift; l1, l2 = 7.4, 7.2
    dx, dy = ax-hx, ay-hy; dist = math.hypot(dx, dy)
    assert dist <= l1+l2+.6, f"kaki terlalu jauh: {dist:.1f}"
    dist = max(1, min(dist, l1+l2-.01)); a = math.atan2(dy, dx)
    b = math.acos(max(-1, min(1, (l1*l1+dist*dist-l2*l2)/(2*l1*dist))))
    limb(im, [(hx, hy), (hx+l1*math.cos(a-b), hy+l1*math.sin(a-b)), (ax, ay)], 4, k, hi)
    y, x, d = 58-lift, round(ax)-2, ImageDraw.Draw(im)
    if toe == 0: boxes = [(x,y-2,x+4,y), (x+5,y-1,x+5,y)]
    elif toe < 0: boxes = [(x,y-3,x+3,y-1), (x+2,y-1,x+5,y)]
    else: boxes = [(x,y-2,x+3,y), (x+3,y-3,x+5,y-1)]
    for q in boxes: d.rectangle(q, fill=c(shoe))
    return im
def arm(sx, sy, ang, bend, k, hi, hand):
    im = blank(); a, a2 = math.radians(90-ang), math.radians(90-ang-bend)
    ex, ey = sx+6*math.cos(a), sy+6*math.sin(a); hx, hy = ex+5*math.cos(a2), ey+5*math.sin(a2)
    limb(im, [(sx, sy), (ex, ey), (hx, hy)], 3, k, hi)
    X, Y = round(hx+2*math.cos(a2)), round(hy+2*math.sin(a2))
    ImageDraw.Draw(im).rectangle((X-1, Y-1, X+1, Y+1), fill=c(hand)); return im

def face(im, x, y, eyes="open", mouth="rest"):
    if eyes:
        for col in (8, 11): stamp(im, EYES[eyes], x+col, y+7)
    if mouth: stamp(im, MOUTH[mouth], x+8, y+11)

def pose(near=(-2,0,0), far=(3,0,0), bob=0, bx=0, lean=0, sq=0, hd=(0,0), an=0, bn=12, af=0, bf=12,
         tail=(2,4), eyes="open", mouth="rest", fx=None, lie=None):
    """Urutan layer: arm_far, leg_far, leg_near, cloth_back, torso, head, face, arm_near, fx."""
    im = blank(); hip = 41+bob; tx = bx+lean; ty = bob+sq
    put = lambda p: im.alpha_composite(outline(p))
    put(arm(35+tx, 30+ty, af, bf, 't', None, 'a'))
    put(leg(33+bx, hip, *far, 'p', None, 'h'))
    put(leg(31+bx, hip, *near, 'P', 'Q', 'r'))
    if tail:
        p = blank(); limb(p, [(27+tx,27+ty), (22+tx,28+ty+tail[0]), (18+tx,29+ty+tail[1])], 3, 'r'); put(p)
    p = blank(); stamp(p, TORSO, 26+tx, 27+ty); put(p)
    x, y = 24+tx+hd[0], 13+ty+hd[1]
    p = blank(); stamp(p, HEAD, x, y); face(p, x, y, eyes, mouth); put(p)
    put(arm(29+tx, 30+ty, an, bn, 'T', 'U', 'S'))
    if fx: fx(ImageDraw.Draw(im))
    if lie is not None:                      # rebah: putar tepat 90 derajat, piksel tetap utuh
        im = im.transpose(Image.Transpose.ROTATE_90); q = blank()
        q.paste(im, (0, 60-im.getbbox()[3]-lie)); im = q
    return im, [x-24, y-13]

def cycle(half, n):
    out = []
    for i in range(2*n):
        b, A, B, ar, tl = half[i % n]
        s = i < n
        out.append(dict(bob=b, near=A if s else B, far=B if s else A, an=ar if s else -ar, af=-ar if s else ar, tail=tl))
    return out

IDLE = [dict(tail=(2,4)), dict(tail=(1,3)), dict(sq=1, tail=(1,2)), dict(sq=1, tail=(2,3))]
WALK = cycle([(1,(6,0,1),(-6,1,-1),-28,(-1,-1)), (2,(3,0,0),(-6,3,-1),-20,(0,1)),
              (1,(0,0,0),(0,4,0),0,(-1,-2)), (0,(-3,0,0),(5,3,1),20,(-2,-3))], 4)
RUN = [{**p, "lean":3, "bn":80, "bf":80} for p in cycle([
      (2,(4,0,0),(-7,8,-1),-45,(-1,-1)), (1,(-2,0,0),(1,7,0),-5,(0,1)), (-1,(-8,4,-1),(7,4,1),40,(-2,-4))], 3)]
JUMP = [dict(bob=5, lean=2, near=(-2,0,0), far=(3,0,0), an=-50, bn=20, af=-40, tail=(-1,-1)),
        dict(bob=-1, near=(-4,1,-1), far=(1,1,-1), an=62, bn=18, af=105, tail=(3,6)),
        dict(bob=-1, near=(-5,4,-1), far=(4,7,0), an=72, bn=12, af=112, tail=(4,8)),
        dict(near=(-3,7,0), far=(5,9,0), an=70, bn=30, af=75, tail=(1,1)),
        dict(near=(-3,3,0), far=(5,3,1), an=-75, bn=-15, af=112, tail=(-4,-9)),
        dict(bob=5, lean=1, near=(-3,0,0), far=(4,0,0), an=35, bn=40, af=45, tail=(-3,-5))]
def smear(d):
    d.rectangle((38,29,51,29), fill=c('w')); d.rectangle((41,35,52,35), fill=c('w')); d.rectangle((34,37,46,37), fill=c('U'))
def spark(d):
    for q in ((55,26,55,28),(55,36,55,38),(57,32,59,32),(57,28,58,28),(57,36,58,36)): d.rectangle(q, fill=c('w'))
    d.rectangle((56,31,56,33), fill=c('l'))
ATTACK = [dict(bob=2, bx=-2, lean=-2, near=(-6,0,0), far=(4,0,0), an=-55, bn=110, af=50, bf=80, tail=(1,2)),
          dict(bob=3, bx=-2, lean=-3, near=(-6,0,0), far=(4,0,0), an=-70, bn=120, af=60, bf=70, tail=(1,3)),
          dict(bob=2, bx=2, lean=3, near=(-6,0,-1), far=(7,0,0), an=80, bn=8, af=-30, bf=80, tail=(-1,-2), mouth="E", fx=smear),
          dict(bob=2, bx=2, lean=5, near=(-6,0,-1), far=(7,0,0), an=88, bn=2, af=-40, bf=80, tail=(-2,-4), mouth="A", fx=spark),
          dict(bob=2, bx=1, lean=3, near=(-6,0,0), far=(6,0,0), an=65, bn=35, af=-15, bf=60, tail=(0,1)),
          dict(bob=1, near=(-4,0,0), far=(4,0,0), an=25, bn=40, af=15, bf=30, tail=(2,4))]
HURT = [dict(bob=1, bx=-2, lean=-3, hd=(-1,1), near=(-4,0,0), far=(3,0,1), an=50, bn=30, af=60, tail=(-2,-4), eyes="wince", mouth="A"),
        dict(bob=2, bx=-1, lean=-1, hd=(0,1), near=(-4,0,0), far=(3,0,0), an=25, bn=60, af=30, bf=50, tail=(1,3), eyes="wince", mouth="E")]
LIE = dict(near=(-1,0,0), far=(2,0,0), tail=None, an=8, bn=5, af=0, mouth="rest")
KO = [HURT[0],
      dict(bob=5, bx=-4, lean=-4, hd=(-1,0), near=(-4,0,0), far=(2,0,1), an=70, bn=20, af=80, tail=(-3,-6), eyes="wince", mouth="O"),
      dict(bob=13, bx=-7, lean=-4, hd=(-1,0), near=(5,0,1), far=(7,0,1), an=60, bn=15, af=75, tail=(-4,-8), eyes="wince", mouth="A"),
      {**LIE, "eyes":"wince", "mouth":"A", "an":35, "lie":4},
      {**LIE, "eyes":"wince", "lie":0}, {**LIE, "eyes":"closed", "lie":0}]

CLIPS = {"idle":(IDLE,[8]*4,{"loop":True}), "walk":(WALK,[2]*8,{"loop":True,"px_per_frame":3}),
         "run":(RUN,[2]*6,{"loop":True,"px_per_frame":6}),
         "jump":(JUMP,[3,1,4,3,4,4],{"loop":False,"z_peak":24,"air_ticks":[3,15]}),
         "attack":(ATTACK,[4,2,1,3,2,4],{"loop":False,"events":{"2":"whoosh","3":"hit"}}),
         "hurt":(HURT,[2,6],{"loop":False}), "ko":(KO,[3,3,2,2,4,12],{"loop":False})}

def check(name, i, im, grounded):
    x0, y0, x1, y1 = im.getbbox(); tag = f"{name}[{i}]"
    assert x0 >= 4 and y0 >= 4 and x1 <= 60 and y1 <= 60, f"{tag} keluar area aman {im.getbbox()}"
    if grounded: assert y1 == 60, f"{tag} tidak menyentuh y=59"
    px = {im.getpixel((x, y)) for x in range(64) for y in range(64)}
    px = {p for p in px if p[3]}
    assert px <= {c(k) for k in PAL}, f"{tag} warna di luar palet"

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGBA", (512, 512)); meta = {}; frames = {}
    for row, (name, (poses, ticks, extra)) in enumerate(CLIPS.items()):
        assert len(poses) == len(ticks); strip = Image.new("RGBA", (64*len(poses), 64)); frames[name] = []; heads = []
        for i, p in enumerate(poses):
            im, head = pose(**p)
            air = (name == "jump" and 1 <= i <= 4) or (name == "run" and i % 3 == 2) or (name == "ko" and i == 3)
            check(name, i, im, not air); frames[name].append(im)
            heads.append(None if "lie" in p else head)      # rebah: overlay wajah tidak dipakai
            sheet.paste(im, (i*64, row*64)); strip.paste(im, (i*64, 0))
        strip.save(OUT/f"raka_{name}_e.png")
        meta[name] = {"row": row, "ticks": ticks, **extra, "head_offset": heads}
    for i, (e, m) in enumerate([("half",0),("closed",0),("half",0)]+[(0,m) for m in MOUTH]):
        im = blank(); face(im, 24, 13, e, m); sheet.paste(im, (i*64, 448))
    sheet.save(OUT/"raka_sheet.png")
    sh = Image.new("RGBA", (256, 64))
    for i, (w, h) in enumerate([(24,6),(18,4),(12,4),(46,6)]):
        ImageDraw.Draw(sh).ellipse((i*64+32-w//2, 60-h//2, i*64+31+w//2, 59+h//2), fill=c('o'))
    sh.save(OUT/"raka_shadow.png")
    data = {"spec":"px64/1.0","character":"raka","frame":{"w":64,"h":64},"pivot":{"x":32,"y":60},"safe_margin":4,
            "facing":"e","flip_for_west":True,"tick_ms":41.6667,"sheet":{"file":"raka_sheet.png","columns":8,"rows":8},
            "clips":meta,
            "overlays":{"blink":{"row":7,"cols":[0,1,2],"ticks":[1,2,1]},
                        "mouth":{"row":7,"cols":[3,4,5,6,7],"keys":list(MOUTH)}},
            "shadow":{"file":"raka_shadow.png","opacity":0.35,"cols":{"ground":0,"mid":1,"high":2,"lie":3}}}
    txt = json.dumps(data, indent=2)
    import re
    txt = re.sub(r"\[[^\[\]{}]*\]", lambda m: re.sub(r"\s+", " ", m[0]).replace("[ ","[").replace(" ]","]"), txt)
    assert json.loads(txt) == data
    (OUT/"raka.json").write_text(txt+"\n")
    (OUT/"raka.gpl").write_text("GIMP Palette\nName: Raka 16\nColumns: 8\n#\n" +
        "".join("%3d %3d %3d\t%s\n" % (*c(k)[:3], NAMES[k]) for k in PAL))
    return frames, sheet, sh

if __name__ == "__main__":
    f, _, _ = build(); print("OK:", sum(map(len, f.values())), "frame lolos pemeriksaan ->", OUT)
