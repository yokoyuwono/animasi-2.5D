"""Lembar konsep Raka gaya JRPG 32-bit: 3 kostum x 3 arah, pose idle manekin. python3 tools/concept_raka_jrpg.py"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import build_raka, build_raka_iso

OUT = Path(__file__).resolve().parent.parent/"concepts/raka_jrpg"
PAL = dict(o="#1f1630", a="#c4654f", S="#f2ab7c", l="#ffdcae", h="#4a1f3a", H="#8f3a3f", L="#d9774a", t="#17405c", T="#1f8088",
           U="#74d6b0", r="#8f1f3f", R="#e8483a", b="#4b2f3f", B="#99614a", G="#f0b84a", w="#fff4e0")
PALS = {"A": PAL, "B": {**{k: v for k, v in PAL.items() if k != "l"}, "Z": "#8b97b8", "w": "#e9eefa"}, "C": PAL}
HEAD = {"e": (21, 9, """
..........LL........
......L..LLLH.......
.....LLLLLLHHHL.....
...LLLLLLLHHHHHH....
.LLLLLLLHHHHHHHHH...
...HLLHHHHHHHHHHHH..
..HHHLLLHHHHHHHHHH..
HHHHHHHLLLHHHHLHHHH.
..hHHHHHHHLHHHHLHHH.
.hhHHHHHhHHHSHHHHS..
hhhhHHHHhaSHHSHHSS..
..hhhHHhaSSooSooS...
.hhhhHhaaSSwTSwTS...
...hhhhaSSSwtSwtS...
....hhh.aSSSSSSll...
........aaSSSSoS....
.........aaSSSS.....
..........aaaa......
"""), "se": (22, 5, """
.........L..........
.....L..LLL..H......
.....LLLLLLLHHH.....
...LLLLLLLHHHHHH....
..LLLLLLHHHHHHHHH...
...LLLHHHHHHHHHHHH..
.HHHLLLHHHHHHHHHHH..
..HHHHLLLLHHHLLHHHH.
.HHHHHHHHHLHHHHLHHH.
..hHHHHhHHHHHhHHHH..
..hhHHhSHHSHHSSHHh..
.hhHHhaSSooSSooSHh..
..hhhaaSSwTSSwTSh...
...hhhaSSwtSSwtSh...
....hhaSSSSSSSll....
.......aSSSSooS.....
........aaSSSS......
"""), "ne": (22, 5, """
.........L..........
.....L..LLL..H......
.....LLLLLLLHHH.....
...LLLLLLHHHHHHH....
.LLLLLLHHHHHHHHHH...
...LLLHHHHHHHHHHHH..
.HHHLLLHHHHHHHHHHHH.
HHHHHHLLLLHHHHLLHH..
..HHHHHHHLLHHHHHLHH.
..hHHHHHHHHHHHHHHS..
.hhHHhHHHHHhHHHHaS..
..hhHHhHHHHhHHHHaS..
.hhhHHhHHHhHHHhaSS..
..hhhHHhHHhHHhhaSS..
...hhhhhHHhhhhhaS...
....hhh.hhhh.hh.....
......h..hh..h......
""")}
BODY = {
"A": {"e": """
....rRRRRRr...
...rRRRRRRRr..
..tTrRRRRrTU..
..tTTGrrGTUU..
..tTTTGGTTUU..
..tTTTGTTTTU..
..tTTTGTTTTU..
..ttTTGTTTTT..
...tTTGTTTT...
...bbbbbBBB...
...bBBGGBBB...
..ttTTTtTTTU..
..tTTTTtTTTU..
..tTTTTtTTTUU.
.ttTTTtTTTTTU.
.tTTTTtTTTTTU.
.GGGGGtGGGGGG.
""", "se": """
...rRRRRRRRr..
..rRRRRRRRRRr.
..tTrRRRRRrUU.
..tTTGrRrGTUU.
..tTTTGGGTTUU.
..tTTTTGTTTTU.
..tTTTTGTTTTU.
..ttTTTGTTTTU.
...tTTTGTTTT..
...bbbbBBBBB..
...bBBBGGBBB..
..ttTTTtTTTTU.
..tTTTtTTTTTU.
..tTTTtTTTTTUU
.ttTTTtTTTTTTU
.tTTTtTTTTTTTU
.GGGGtGGGGGGGG
""", "ne": """
...rrrRRRRRr..
..rrrrRRRRRRr.
..tTrrrRRRrTU.
..tTTTrrrTTUU.
..tTTTTtTTTUU.
..tTTTTtTTTTU.
..tTTTTtTTTTU.
..ttTTTtTTTTU.
...tTTTtTTTT..
...bbbbBBBBB..
...bbBBBBBBB..
..ttTTTtTTTTU.
..tTTTTtTTTTU.
..tTTTTtTTTTUU
.ttTTTttTTTTTU
.tTTTTttTTTTTU
.GGGGGttGGGGGG
"""},
"B": {"e": """
....rRRRRRr...
...rRRRRRRRr..
..bZrRRRRrww..
..bZZGGGGwww..
..bZZZZZZZww..
..bZZZZGZZZw..
..bZZZGGGZZw..
..bbZZZGZZZZ..
...bbZZZZZZ...
...GGGGGGGG...
...bbBBGBBB...
..ttTTTtTTTU..
..tTTTTtTTTU..
..tTTTTtTTTU..
..GGGGGtGGGG..
""", "se": """
...rRRRRRRRr..
..rRRRRRRRRRr.
..bZrRRRRRrww.
..bZZGGGGGwww.
..bZZZZZZZZww.
..bZZZZGZZZZw.
..bZZZGGGZZZw.
..bbZZZGZZZZw.
...bbZZZZZZZ..
...GGGGGGGGG..
...bbBBGGBBB..
..ttTTTtTTTTU.
..tTTTtTTTTTU.
..tTTTtTTTTTU.
..GGGGtGGGGGG.
""", "ne": """
...rrrRRRRRr..
..rrrrRRRRRRr.
..bZrrrRRRrZw.
..bZZZZZZZZZw.
..bZZZZbZZZZw.
..bZZZZbZZZZw.
..bbZZZbZZZZw.
..bbZZZbZZZZZ.
...bbZZbZZZZ..
...GGGGGGGGG..
...bbbBBBBBB..
..ttTTTtTTTTU.
..tTTTTtTTTTU.
..tTTTTtTTTTU.
..GGGGGtGGGGG.
"""},
"C": {"e": """
....rRRRRRr...
..tTrRRRRrU...
..tTTrRRrTUU..
..tTTTTUwwwU..
..tTTTTUwwaU..
..tTTTTUwwaU..
..tTTTTUwwaU..
..ttTTTUwwa...
...tTTTUwwa...
...bbbbGBBB...
...tTTTUbbb...
..ttTTTU......
..tTTTTTU.....
..tTTtTTU.....
.ttTTtTTU.....
.tTTTtTTTU....
.tTTtTTTTU....
ttTTtTTTTU....
tTTTtTTTTUU...
tTTtTTTTTTU...
GGGtGGGGGGG...
""", "se": """
...rRRRRRRRr..
..tTrRRRRRrUU.
..tTTrRRRrTTU.
..tTTUwwwwUTU.
..tTTUwwwaUTU.
..tTTUwwwaUTU.
..tTTUwwwaUTU.
..ttTUwwwaUTU.
...tTUwwwaUT..
...bbbbGGBBB..
...tTUbbbbUT..
..ttTUttttUTU.
..tTTUttttUTU.
..tTTU....UTTU
.ttTTU....UTTU
.tTTTU....UTTU
.tTTU.....UTTU
ttTTU.....UTTU
tTTTU.....UTTU
tTTU......UTTU
GGGG......GGGG
""", "ne": """
...rrrRRRRRr..
..tTrrRRRRrTU.
..tTTTrrrTTTU.
..tTTTTTTTTUU.
..tTTTTTTTTUU.
..tTTTTTTTTTU.
..tTTTTTTTTTU.
..ttTTTTTTTTU.
...tTTTTTTTT..
...bbbbGBBBB..
...tTTTtTTTU..
..ttTTTtTTTTU.
..tTTTTtTTTTU.
..tTTTTtTTTTU.
.ttTTTTotTTTUU
.tTTTTTotTTTTU
.tTTTTtotTTTTU
ttTTTTtottTTTU
tTTTTTtottTTTU
tTTTTttootTTTU
GGGGGGoooGGGGG
"""}}
NAME = {"A": ("Pengembara", "Tunik panjang, pelindung bahu", "satu sisi, syal terbelah"),
        "B": ("Penjaga", "Zirah dada, dua pelindung bahu,", "jubah merah pendek"),
        "C": ("Perantau", "Mantel panjang terbuka,", "ikat kepala, syal ringan")}

class Fig:
    """Menumpuk bagian; garis luar sangat gelap, garis dalam mengikuti warna bahan."""
    def __init__(s, pal): s.pal = pal; s.px = {}; s.edge = set()
    def put(s, part, dark):
        e = {(x+i, y+j) for x, y in part for i, j in ((1,0),(-1,0),(0,1),(0,-1))} - set(part)
        for q in e: s.px[q] = dark; s.edge.add(q)
        for q, k in part.items(): s.px[q] = k; s.edge.discard(q)
    def image(s):
        im = build_raka.blank()
        for (x, y), k in s.px.items():
            if (x, y) in s.edge and any((x+i, y+j) not in s.px for i, j in ((1,0),(-1,0),(0,1),(0,-1))): k = "o"
            im.putpixel((x, y), tuple(int(s.pal[k][i:i+2], 16) for i in (1, 3, 5))+(255,))
        return im
def art(txt, x, y): return {(x+i, y+j): k for j, r in enumerate(txt.split()) for i, k in enumerate(r) if k != "."}
def tube(pts, widths, cols, part=None):
    """Batang mengecil: cols = (gelap, dasar, terang)."""
    part = {} if part is None else part
    for (a, b), (w0, w1) in zip(zip(pts, pts[1:]), zip(widths, widths[1:])):
        for i in range(41):
            f = i/40; w = round(w0+(w1-w0)*f); X = round(a[0]+(b[0]-a[0])*f-w/2+.01); Y = round(a[1]+(b[1]-a[1])*f)
            for q in range(w):
                for v in (0, 1): part[X+q, Y+v] = cols[0] if q == 0 and w > 2 else cols[2] if q == w-1 else cols[1]
    return part
def mid(a, b, f): return (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)
def boot_leg(F, hip, ank, knee, sole, near, v, up):
    """sole = baris telapak, sama dengan manekin; up = arah ujung kaki (0 samping, 1 SE, -1 NE)."""
    F.put(tube([hip, knee, ank], [5, 4, 4], "ttT" if near else "ttt"), "o")
    top = mid(knee, ank, .15); cols = ("bZw" if v == "B" else "bBB") if near else ("bbZ" if v == "B" else "bbb")
    p = tube([top, ank], [5, 4], cols); x = round(ank[0])-2; mainc = cols[1]
    for y in range(sole-2, sole+1):
        for q in range(4): p[x+q, y] = cols[0] if q == 0 or y == sole else mainc
    for q in range(2, 6):
        for y in (sole-1, sole): p[x+q, y+up] = cols[0] if y == sole else cols[2]
    for q in range(-1, 4): p[round(top[0])-1+q, round(top[1])] = "G" if near else "b"
    F.put(p, "o")
def sleeve(F, sh, hand, v, near):
    el = mid(sh, hand, .5); el = (el[0]-.6, el[1]); c = "tTU" if near else "ttT"
    if v == "C": p = tube([sh, hand], [4, 5], c); cuff = hand
    else:
        p = tube([sh, el], [4, 3], c); low = ("bZw" if v == "B" else "bBB") if near else "bbb"
        tube([el, hand], [4, 4], low, p); cuff = el
    X, Y = round(cuff[0]), round(cuff[1])
    for q in range(-2, 2): p[X+q, Y+1] = "G" if near else "B"
    X, Y = round(hand[0]), round(hand[1])+3; c = ("S" if near else "a") if v == "C" else ("B" if near else "b") if v == "A" else ("Z" if near else "b")
    for i in (-1, 0, 1):
        for j in (-1, 0, 1): p[X+i, Y+j] = c
    F.put(p, "o")
def pauldron(F, x, y, v, near):
    t = ".wwG./GwGGG/GGGGB/bBBbb" if v == "A" else (".ZwwZ./ZwwZZZ/ZZZZZb/GGGGGG" if near else ".bZZb./bZZZZZ/bbZZZb/BBBBBB")
    F.put(art(t.replace("/", "\n"), x, y), "o")
def scarf(F, tails):
    for pts, w in reversed(tails): F.put(tube(pts, w, "rRR"), "r")
def cape(F, poly, folds):
    im = Image.new("L", (64, 64)); ImageDraw.Draw(im).polygon(poly, fill=1); p = {}
    x0, x1 = min(q[0] for q in poly), max(q[0] for q in poly); top, bot = min(q[1] for q in poly), max(q[1] for q in poly)
    for y in range(64):
        xs = [x for x in range(64) if im.getpixel((x, y))]
        for x in xs:
            u = (x-xs[0])/max(1, len(xs)-1); fold = any(abs(u-f) < .055+.05*(y-top)/(bot-top) for f in folds)
            p[x, y] = "G" if y == max(yy for yy in range(64) if im.getpixel((x, yy))) else "r" if fold else "R"
    F.put(p, "o")

def figure(v, d):
    F = Fig(PALS[v]); side = d == "e"
    if side:
        if v == "B": cape(F, [(25,28),(32,28),(31,49),(14,51),(18,40)], (.25, .65))
        sleeve(F, (35,30), (36,39), v, False)
        if v == "B": pauldron(F, 34, 27, v, False)
        boot_leg(F, (33,41), (35,55), (35.5,48), 58, False, v, 0); boot_leg(F, (31,41), (30,55), (32,48), 58, True, v, 0)
        if v == "A": scarf(F, [([(28,28),(21,27),(15,30),(8,28)],[4,4,3,1]), ([(28,29),(21,31),(16,36),(10,37)],[3,4,3,1])])
        if v == "C": scarf(F, [([(28,28),(21,28),(15,33),(11,33)],[3,3,3,1])])
        F.put(art(BODY[v][d], 25, 27), "t"); arm = lambda: sleeve(F, (29,30), (28.5,39), v, True); pad = (26, 27)
    else:
        se = d == "se"; s = -1 if se else 1                # sisi kanan badan di layar
        if v == "B" and se: cape(F, [(25,24),(39,24),(43,44),(19,46)], (.2, .8))
        if se and v == "A": scarf(F, [([(28,24),(21,22),(15,25),(9,23)],[4,4,3,1]), ([(28,25),(21,27),(17,32),(11,33)],[3,4,3,1])])
        if se and v == "C": scarf(F, [([(28,24),(21,23),(16,28),(11,28)],[3,3,3,1])])
        sleeve(F, (32-s*6,26), (32-s*6,36), v, False)
        if v == "B": pauldron(F, 36 if se else 23, 23, v, False)
        fx, fy = -s*3, -1; boot_leg(F, (32-s*2,36), (32+fx,51+fy), (32-s*2.5+1.5,44), 54+fy, False, v, 1 if se else -1)
        fx, fy = s*3, 1; boot_leg(F, (32+s*2,37), (32+fx,51+fy), (32+s*2.5+1.5,45), 54+fy, True, v, 1 if se else -1)
        F.put(art(BODY[v][d], 25, 22), "t")
        if v == "B" and not se: cape(F, [(26,24),(37,24),(40,43),(21,45)], (.2, .5, .8))
        if not se and v == "A": scarf(F, [([(33,25),(25,27),(18,27),(11,31)],[4,4,3,1]), ([(31,25),(25,30),(22,36),(17,40)],[4,4,3,1])])
        if not se and v == "C": scarf(F, [([(32,25),(25,27),(19,31),(14,31)],[3,4,3,1])])
        arm = lambda: sleeve(F, (32+s*6,27), (32+s*6,37), v, True); pad = (23, 24) if se else (36, 24)
    x, y, t = HEAD[d]; p = art(t, x, y)
    if v == "B": p = {q: "S" if k == "l" else k for q, k in p.items()}
    if v == "C":                                           # ikat kepala mengikuti lengkung dahi
        for (X, Y), k in list(p.items()):
            if Y-y in (7, 8) and k in "hHL" and 3 <= X-x <= 17: p[X, Y] = "R" if Y-y == 7 else "r"
        X, Y = x+2, y+8; F.put(tube([(X+1,Y),(X-3,Y+2),(X-6,Y+1)], [3,2,1], "rRR"), "r")
    F.put(p, "h"); arm()
    if v == "A": pauldron(F, *pad, v, True)
    if v == "B": pauldron(F, *pad, v, True)
    im = F.image(); b = im.getbbox(); base = {"e": 60, "se": 58, "ne": 57}[d]
    assert b[3] == base, "telapak bergeser dari manekin"
    assert b[0] >= 4 and b[1] >= 4 and b[2] <= 60 and b[3] <= 60, (v, d, b)
    n = len({q for _, q in im.getcolors(4096) if q[3]}); assert n <= 16, (v, d, n)
    return im

def sheet(A):
    f = lambda s, b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), s)
    W, H = 2040, 1560; im = Image.new("RGBA", (W, H), "#231c3a"); d = ImageDraw.Draw(im)
    d.text((50, 32), "Raka, konsep gaya JRPG", font=f(42, True), fill="#fff4e0")
    d.text((50, 88), "Pose idle, 64×64, maksimal 16 warna per kostum", font=f(23), fill="#c9bfe0")
    for n, v in enumerate("ABC"):
        x0 = 50+n*650; d.rectangle((x0, 140, x0+639, 1520), fill="#6d6791"); d.rectangle((x0, 620, x0+639, 660), fill="#5b557e")
        d.text((x0+24, 156), f"{v}. {NAME[v][0]}", font=f(32, True), fill="#fff4e0")
        for i in (1, 2): d.text((x0+24, 172+i*28), NAME[v][i], font=f(20), fill="#f0eaff")
        def shadow(x, y, w, h): d.ellipse((x-w, y-h, x+w, y+h), fill="#4a4470")
        shadow(x0+380, 640+118-120, 100, 24)
        s = 8; q = A[v, "e"].resize((512, 512), 0); im.alpha_composite(q, (x0+124, 640-60*8))
        for k, (dd, lab) in enumerate((("se", "Isometrik depan"), ("ne", "Isometrik belakang"))):
            X = x0+k*320; shadow(X+160, 700+54*5+5, 62, 30); im.alpha_composite(A[v, dd].resize((320, 320), 0), (X, 700)); d.text((X+160, 1030), lab, font=f(19), fill="#f0eaff", anchor="mt")
        # siluet dan ukuran kecil
        d.text((x0+24, 1080), "Siluet", font=f(20, True), fill="#ffdcae"); d.text((x0+400, 1080), "Ukuran di layar 2×", font=f(20, True), fill="#ffdcae")
        for k, dd in enumerate(("e", "se")):
            m = Image.new("RGBA", (64, 64), "#1f1630"); m.putalpha(A[v, dd].getchannel("A")); im.alpha_composite(m.resize((192, 192), 0), (x0+k*176, 1106))
        for k, dd in enumerate(("e", "se", "ne")): im.alpha_composite(A[v, dd].resize((128, 128), 0), (x0+370+k*80, 1140))
        d.text((x0+24, 1330), "Palet", font=f(20, True), fill="#ffdcae")
        for k, c in enumerate(PALS[v].values()): d.rectangle((x0+24+k%8*74, 1364+k//8*66, x0+90+k%8*74, 1422+k//8*66), fill=c)
    im.convert("RGB").save(OUT/"lembar_konsep.png")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); A = {(v, d): figure(v, d) for v in "ABC" for d in ("e", "se", "ne")}
    for (v, d), im in A.items(): im.save(OUT/f"raka_{v.lower()}_{NAME[v][0].lower()}_{d}.png")
    sheet(A); print("OK", {k: im.getbbox() for k, im in A.items()})
    old = {"e": build_raka.pose(**build_raka.IDLE[0])[0], "se": build_raka_iso.pose("se", tail=1), "ne": build_raka_iso.pose("ne", tail=1)}
    print("manekin", {k: i.getbbox() for k, i in old.items()})
