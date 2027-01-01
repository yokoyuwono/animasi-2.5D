"""Raka gaya JRPG (mengikuti gambar referensi, versi 64x64). Pose diam 4 frame x 3 arah.
Jalankan: python3 tools/raka_jrpg.py  (butuh Pillow)"""
import math
from PIL import Image

PAL = dict(o="#201425", h="#322c3e", H="#413a5a", L="#666087", a="#945e43", S="#ce8e5f", x="#461920", r="#8a3130", R="#c94c40",
           t="#2b454d", T="#426067", U="#5f8a88", b="#50322a", B="#8c5c41", w="#e6d4b6", G="#c9a24a")
N4 = ((1,0),(-1,0),(0,1),(0,-1))

class Fig:
    """Tumpukan bagian. Garis antarbagian mengikuti warna bahan; tepi siluet selalu ungu tua."""
    def __init__(s): s.px = {}; s.edge = set()
    def put(s, part, dark=None):
        if dark:
            for q in {(x+i, y+j) for x, y in part for i, j in N4}-set(part): s.px[q] = dark; s.edge.add(q)
        for q, k in part.items(): s.px[q] = k; s.edge.discard(q)
    def image(s):
        im = Image.new("RGBA", (64, 64)); out = dict(s.px)
        for (x, y) in s.px:
            if (x, y) in s.edge:
                if any((x+i, y+j) not in s.px for i, j in N4): out[x, y] = "o"
            else:
                for i, j in N4:
                    if (x+i, y+j) not in s.px: out[x+i, y+j] = "o"
        for (x, y), k in out.items(): im.putpixel((x, y), tuple(int(PAL[k][i:i+2], 16) for i in (1,3,5))+(255,))
        return im

def art(x, y, txt): return {(x+i, y+j): k for j, r in enumerate(txt.split()) for i, k in enumerate(r) if k != "."}
def spline(P, n=60):
    """Catmull-Rom lewat semua titik kendali."""
    Q = [P[0]]+list(P)+[P[-1]]; out = []
    for s in range(len(P)-1):
        a, b, c, d = Q[s:s+4]
        for i in range(n):
            t = i/n; out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0,1)))
    return out+[P[-1]]
def ribbon(P, width, tone, cut=None):
    """Pita kain/rambut: width(u), tone(u, v) -> kunci warna; v 0 = sisi atas, 1 = sisi bawah."""
    C = spline(P); n = len(C)-1; part = {}
    for i, c in enumerate(C):
        u = i/n; p, q = C[max(0, i-3)], C[min(n, i+3)]; dx, dy = q[0]-p[0], q[1]-p[1]; l = math.hypot(dx, dy) or 1
        nx, ny = -dy/l, dx/l
        if ny < 0 or (abs(ny) < 1e-6 and nx < 0): nx, ny = -nx, -ny
        w = width(u); m = max(2, int(w*5))
        for j in range(m+1):
            v = j/m
            if cut and cut(u, v): continue
            part[round(c[0]+nx*(v-.5)*w), round(c[1]+ny*(v-.5)*w)] = tone(u, v)
    return part
def sway(P, t, amp):
    """Gerak susulan: makin ke ujung makin besar dan makin terlambat. t = 0..3."""
    n = len(P)-1
    return [(x, y+amp*(i/n)*math.sin(math.tau*(t/4-.22*i))) for i, (x, y) in enumerate(P)]
def swing(part, t, amp=1.3, lag=.15):
    """Ujung kain berayun ke samping; pangkalnya diam."""
    y0, y1 = min(y for _, y in part), max(y for _, y in part)
    return {(x+round(amp*((y-y0)/(y1-y0))**1.3*math.sin(math.tau*(t/4-lag))), y): k for (x, y), k in part.items()}
def taper(a, b, c): return lambda u: a+(b-a)*min(1, u/.4) if u < .4 else b+(c-b)*(u-.4)/.6

def scarf_tone(u, v):
    k = v+.2*math.sin(u*7+.4)
    if u < .14: return "x" if k > .8 else "r"
    return "R" if k < .55 else "r" if k < .93 else "x"
def notch(u, v): return u > .86 and .38 < v < .38+(u-.86)*3.2
def hair_tone(u, v): return "L" if .2 < u < .5 and v < .35 else "H" if v < .62 else "h"

HEAD_E = """
.......HHHHH........
.....HHHLLLHHH......
...hHHHLLLHHHHHH....
..hHHHLLHHHLLHHHH...
.hHHHHLHHHLLHHHHHH..
.hHHHHHHHHLHHhHHHHH.
hhHHHhHHHhHHHhHHhHHh
.hhHHhHHhSHHhSHhSHh.
hhhHhhHhhooHhSooSHh.
.hhhHhhSSwoSSSwoShh.
..hhhhaSSwoSSSwoSh..
.hh.haaSSSSSSaSSS...
......aaSSSSbbSS....
.......aaSSSSSS.....
.........aaSS.......
"""
HEAD_SE = """
.......HHHHH........
.....HHHLLLHHH......
...hHHHLLLHHHHHH....
..hHHHLLHHHLLHHHH...
.hHHHHLHHHLLHHHHHH..
.hHHHHHHHHLHHhHHHHh.
hhHHHhHHhHHHhHHHhHHh
.hhHhhHHhSHHhSHhhhh.
hhhHhSooSHhSooSShHh.
.hhhhSwoSSSSwoSShh..
..hhaSwoSSSSwoSSh...
.hh.aaSSSSaSSSS.....
.....aaSSSbbSS......
.......aSSSSS.......
.........aSS........
"""
HEAD_NE = """
.......HHHHH........
.....HHHHHLLHHH.....
...hHHHHHHHLLHHHH...
..hHHHhHHHHHHLHHHH..
.hHHHhHHHHHHHLHHHHH.
.hHHhHHHHhHHHHHHHHHH
hhHHhHHHHhHHHHhHHHhH
.hhHHhHHHhHHHHhHHHh.
hhhHHhHHHHhHHHhHhSh.
.hhhHHhHHHhHHhHhaS..
..hhhHhhHHhHHhhaSS..
.hh.hhhhHhhHhhaSS...
.....hhh.hhhh.aS....
......h..hh.h.......
"""
def strands(F, d, S, t, x, y):
    """Kuncir: helai runcing dari satu ikatan; pangkal menyatu, ujung pecah ke beberapa arah."""
    k = 1 if d == "e" else .62               # isometrik: ruang di atas kepala lebih sempit
    for P, w in (([(0,1),(-4,1),(-8,3),(-11,7)], (3,2.6,.4)), ([(0,0),(-5,-2),(-10,-2),(-15,1)], (3.4,3.2,.4)),
                 ([(0,0),(-3,-4),(-8,-6),(-13,-6)], (3,3,.4)), ([(0,-1),(-1,-4),(-4,-8)], (2.6,2,.4)), ([(1,-1),(2,-4),(1,-7)], (2,1.6,.4))):
        F.put(ribbon(S(sway([(x+a, y+(b*k if b < 0 else b)) for a, b in P], t, 1.3)), taper(*w), hair_tone), "h")
def ties(F, S, t, x, y):
    """Dua ujung pita: tali 1 px lalu rumbai 2 px, melayang mengikuti arah syal."""
    for P in ([(x,y),(x-4,y+1),(x-9,y+2)], [(x,y+1),(x-3,y+3),(x-6,y+6)]):
        F.put(ribbon(S(sway(P, t+1, 1)), lambda u: 1 if u < .55 else 2, lambda u, v: "r" if u < .3 else "R"), "o")

def front(d, t):
    F = Fig(); D = 0 if d == "e" else -3; br = 1 if t in (2, 3) else 0       # napas: badan atas turun 1 px
    fy, ny = (0, 0) if d == "e" else (-4, -2)
    S = lambda P: [(x, y+D+br) for x, y in P]; up = lambda x, y, s: art(x, y+D+br, s)
    strands(F, d, S, t, 27, 14 if d == "e" else 15); ties(F, S, t, 24, 15)
    F.put(ribbon(S(sway([(28,30),(23,33),(17,33),(11,38)], t+.6, 1.5)), taper(3,4,3), scarf_tone, notch), "x")
    F.put(ribbon(S(sway([(28,28),(22,29),(15,26),(7,29)], t, 1.5)), taper(3,5.4,4), scarf_tone, notch), "x")
    # lengan jauh: siku ditekuk, kepalan agak ke depan
    F.put(up(37, 30, """
TTU....
tTTU...
.tTTU..
.wwww..
..aSS..
..aSS..
..aSSS.
..bbBB.
...bbBS
...aSSS
...aSSS
....aS.
"""), "o")
    F.put(art(34, 42+fy, """
.hhhh....
.hhHhh...
.hhHHh...
.hhhHHh..
..hhHHhh.
..hhhHHh.
..hhhHHhh
...hhhHhh
...hhhhh.
"""), "o")
    F.put(art(36, 50+fy, """
.bBBBB...
.bbbbb...
..bBBb...
..bBBB...
...bBBB..
...bBBBBB
...bBBBBB
...bbbbbb
"""), "o")
    F.put(art(25, 42+ny, """
..hhhhhh
..hhHHhh
.hhhHHhh
.hhHHHhh
.hhHHhhh
.hhHHhh.
.hhHHhh.
.hhhHHh.
..hhhhh.
"""), "o")
    F.put(art(25, 51+ny, """
.bBBBB..
.bbbbb..
..bBBb..
..bBBb..
..bBBB..
.bBBBBB.
.bBBBBB.
.bbbbbb.
"""), "o")
    F.put(swing(up(31, 38, """
xrRRr
xrRRr
xrRRr
xrRr.
xRrR.
RrRr.
RrR..
Rr...
r....
"""), t, 1.5, 0.3), "x")
    F.put(swing(up(18, 38, """
........tTTTTw
.......tTTTTTw
......ttTTTTUw
.....tTTtTTTw.
....tTTtTTTUw.
...tTTTtTTTw..
..tTTTtTTTUw..
.wTTTtTTTTw...
..wwTTTTTUw...
....wwwTTw....
.......ww.....
"""), t, 1.5, 0.1), "o")
    F.put(swing(up(34, 38, """
.wTTU...
.wTTU...
.wTTTU..
.wTTTU..
.wtTTU..
..wTTTU.
..wtTTU.
..wtTTU.
..wTTww.
...www..
"""), t, 1.0, 0.2), "o")
    F.put(up(26, 29, """
.tTTTTwwTTTU.
tTTTTUwwwTTUU
tTTTTUwwwUTTU
tTTTTUwwaUTT.
.tTTTUwwaUTT.
.ttTTUwwaUTT.
..xrrRRRRrR..
..xrRRRRRRr..
..xxrrRRrrr..
"""), "t")
    F.put(up(26, 25, """
..rRR.....RRr.
.xrRRRrrrRRRRr
.xrrRRRRRRRRrr
..xxrrRRRRrrx.
....xxrrrxx...
"""), "x")
    F.put(up(29, 29, "GG\nGG"), "x")
    F.put(up(22, 12, HEAD_E if d == "e" else HEAD_SE), "o")
    F.put(up(25, 12, ".RR\nrRR\nrR."), "x")
    # lengan dekat: tertarik santai ke belakang
    F.put(up(20, 30, """
....tTU
...tTTU
...tTTU
..tTTU.
..wwww.
..aSS..
..aSS..
.aSS...
.bBB...
.bBB...
.aSSS..
.aSSS..
..aS...
"""), "o")
    return F.image()

def back(t):
    F = Fig(); br = 1 if t in (2, 3) else 0
    S = lambda P: [(x, y-3+br) for x, y in P]; up = lambda x, y, s: art(x, y-3+br, s)
    F.put(up(20, 30, """
....tTT
...tTTT
...tTT.
..tTTT.
..wwww.
..aSS..
..aS...
.aSS...
.bbB...
.bbB...
.aSS...
.aSS...
..a....
"""), "o")
    F.put(art(25, 38, """
.hhhhhh
.hhHhhh
.hhHhhh
.hhHHhh
.hhHHhh
.hhHhh.
.hhHHh.
.hhHHh.
.hhhhh.
"""), "o")
    F.put(art(25, 46, """
.bbBBB.
.bbbbb.
..bbB..
..bbB..
..bbB..
..bbBB.
..bbBBB
..bbbbb
"""), "o")
    F.put(art(33, 40, """
hhhhhh..
hhHHhh..
hhHHhh..
hhhHHhh.
.hhHHhh.
.hhHHHh.
.hhhHHhh
.hhhHhhh
..hhhhh.
"""), "o")
    F.put(art(34, 48, """
.bBBBB..
.bbbbb..
..bBBb..
..bBBb..
..bBBB..
..bBBBB.
..bBBBBB
..bbbbbb
"""), "o")
    F.put(swing(up(19, 38, """
.......tTTTTtTTTTU..
......tTTTTTtTTTTU..
.....ttTTTTwtwTTTUU.
.....tTTtTTwowTTTTU.
....tTTtTTTwowtTTTU.
...tTTTtTTw.owtTTTUU
..tTTTtTTTw.owTtTTTU
.wTTTtTTTTw..wTtTTTU
..wwTTTTTw...wTTTTww
....wwwTTw...wTTww..
.......ww.....ww....
"""), t, 1.3, 0.1), "o")
    F.put(up(26, 29, """
.tTTTTTTTTTU.
tTTTTTtTTTTTU
tTTTTTtTTTTTU
tTTTTTtTTTTTU
.tTTTTtTTTTU.
.ttTTTtTTTTU.
..xrrRRRRRR..
..xrrRRRRRr..
..xxrrrRRrr..
"""), "t")
    F.put(up(26, 25, """
..rrR....RRr..
.xrrRRRRRRRRr.
.xrrrRRRRRRRRr
..xxrrrRRRRrx.
....xxrrrxx...
"""), "x")
    F.put(ribbon([(x+(y-29)*.06*math.sin(math.tau*t/4), y) for x, y in S([(31,29),(31,34),(29,38),(27,43)])], taper(3,4,3), scarf_tone, notch), "x")
    F.put(ribbon(S(sway([(29,27),(22,28),(15,25),(8,28)], t, 1.5)), taper(3,4.6,3.6), scarf_tone, notch), "x")
    F.put(up(23, 12, HEAD_NE), "o")
    strands(F, "ne", S, t, 29, 15)
    ties(F, S, t, 27, 16)
    F.put(up(28, 13, ".RR\nrRR\nrR."), "x")
    F.put(up(37, 30, """
TTU....
TTTU...
tTTU...
.tTTU..
.wwww..
..aSS..
..aSSS.
...aSS.
...bBB.
...bBB.
..aSSS.
..aSSS.
...aS..
"""), "o")
    return F.image()

def figure(d, t): return back(t) if d == "ne" else front(d, t)
BASE = {"e": 60, "se": 58, "ne": 57}            # baris telapak sama dengan manekin

def build():
    import json
    from pathlib import Path
    out = Path(__file__).resolve().parent.parent/"assets/characters/raka_jrpg"; out.mkdir(parents=True, exist_ok=True)
    F = {}; sheet = Image.new("RGBA", (256, 192)); pal = {tuple(int(v[i:i+2], 16) for i in (1,3,5))+(255,) for v in PAL.values()}
    for r, d in enumerate(BASE):
        F[d] = [figure(d, t) for t in range(4)]; strip = Image.new("RGBA", (256, 64))
        for i, im in enumerate(F[d]):
            b = im.getbbox(); assert b[0] >= 4 and b[1] >= 4 and b[2] <= 60 and b[3] == BASE[d], (d, i, b)
            assert {c for _, c in im.getcolors(4096) if c[3]} <= pal
            strip.paste(im, (i*64, 0)); sheet.paste(im, (i*64, r*64))
        strip.save(out/f"raka_idle_{d}.png")
    sheet.save(out/"raka_jrpg_sheet.png")
    meta = {"spec": "px64/1.0", "character": "raka_jrpg", "frame": {"w": 64, "h": 64}, "tick_ms": 41.6667, "mirror": {"w": "e", "sw": "se", "nw": "ne"},
            "sheet": {"file": "raka_jrpg_sheet.png", "columns": 4, "rows": 3},
            "clips": {f"idle_{d}": {"row": r, "ticks": [8]*4, "loop": True, "pivot": {"x": 32, "y": 60 if d == "e" else 54}} for r, d in enumerate(BASE)}}
    (out/"raka_jrpg.json").write_text(json.dumps(meta, indent=1)+"\n"); return F

if __name__ == "__main__":
    F = build(); print("OK:", sum(map(len, F.values())), "frame lolos: area aman, telapak, palet 16 warna")
