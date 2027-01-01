"""Latar, benda dan efek kisah Senso-ji. Lapisan 320x360; layar 180x320 berada di tengah (70, 20) sehingga kamera
punya ruang 70 px ke samping dan 20 px ke atas-bawah. Garis tanah y=260. Masa lalu = emas gulungan lukisan."""
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
from build_asakusa import atap, lampion, GENTENG, GENTENG2, MERAH, MERAH2, GELAP
ROOT = Path(__file__).resolve().parent.parent; LT, BD = ROOT/"assets/backgrounds/kisah", ROOT/"assets/props/kisah"
W, H, GY = 320, 360, 260
T = "#33082a"
def K(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))+(255,)
def mix(a, b, u=.5): return "#"+"".join("%02x" % round(int(a[k:k+2], 16)*(1-u)+int(b[k:k+2], 16)*u) for k in (1, 3, 5))
def L(w=W, h=H): im = Image.new("RGBA", (w, h)); return im, ImageDraw.Draw(im)
def R(d, x, y, w, h, c): w > 0 and h > 0 and d.rectangle((x, y, x+w-1, y+h-1), fill=c)
def pita(d, y0, y1, C, w=W):
    """Gradasi bertingkat dengan satu pita peralihan, seperti langit Asakusa."""
    n = len(C); h = (y1-y0)/n
    for i, c in enumerate(C):
        a = round(y0+i*h); R(d, 0, a, w, y1-a, c)
        if i: R(d, 0, a-3, w, 6, mix(C[i-1], c))
def tepi(im, c=T):
    """Garis tepi 1 px di luar bentuk."""
    a = im.getchannel("A").load(); o = im.copy()
    for y in range(im.height):
        for x in range(im.width):
            if not a[x, y] and any(0 <= x+i < im.width and 0 <= y+j < im.height and a[x+i, y+j] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): o.putpixel((x, y), K(c))
    return o
def kasumi(d, x, y, w, c="#f9e3b0", c2="#dca860", n=3):
    """Awan emas berujung bulat khas gulungan lukisan."""
    for i in range(n):
        a, b, yy = x+(i*23) % 37-i*6, w-(i*31) % 47, y+i*7
        d.rounded_rectangle((a, yy, a+b, yy+9), 4, fill=c2); d.rounded_rectangle((a, yy, a+b, yy+7), 4, fill=c)
def bukit(d, y, amp, c, c2, s, dasar=H):
    r = random.Random(s); f = [(r.uniform(.008, .03), r.uniform(0, 6), r.uniform(.4, 1)) for _ in range(4)]
    for x in range(W):
        t = round(y-amp*sum(math.sin(x*a+b)*k for a, b, k in f)/2.2); R(d, x, t, 1, dasar-t, c); R(d, x, t, 1, 2, c2)
def pinus(w, h, C=("#274a4c", "#3a6a5c", "#5f8f6c"), batang="#5a3b3c", s=1):
    im, d = L(w, h); r = random.Random(s); cx = w//2; X = [cx+round(w*.1*math.sin(y/h*5+s)) for y in range(h)]
    for y in range(round(h*.2), h): k = 1+round(w*.05*(y/h)**2); R(d, X[y]-k, y, 2*k+1, 1, batang); R(d, X[y]-k, y, 1, 1, mix(batang, "#d6a65c"))
    for i, u in enumerate((.68, .5, .36, .22, .1)):
        y = round(h*u); q = round(w*(.16+.3*u)); x = X[min(h-1, y)]+(-1)**i*round(w*.12*(u > .15)); z = max(3, round(h*.055))
        for c, dy, k in zip(C, (0, -z//2, -z), (1, .82, .5)): d.ellipse((x-q*k, y-z+dy, x+q*k, y+z+dy), fill=c)
        for j in range(q//3): a = r.randint(-q+2, q-2); d.line((x+a, y+z//2, x+a+r.choice((-1, 1)), y+z//2-2), fill=C[0])
    return im
def alang(d, x, y, n, t, r, C, bulir=True):
    for _ in range(n):
        a = x+r.randint(-22, 22); h = r.randint(t//2, t); m = r.randint(-9, 9); c = r.choice(C); d.line((a, y, a+m//3, y-h//2, a+m, y-h), fill=c)
        if bulir and r.random() < .4: d.line((a+m, y-h, a+m+(1 if m > 0 else -1)*3, y-h+4), fill="#e6b06c", width=2)
def gubuk(d, x, y, w, h, redup=0.0):
    """Gubuk beratap jerami; (x, y) = tengah alas."""
    m = lambda c: mix(c, "#d9a987", redup); dh = h//2
    R(d, x-w//2+4, y-dh, w-8, dh, m("#8a5a48")); [R(d, i, y-dh, 1, dh, m("#6b3d38")) for i in range(x-w//2+8, x+w//2-5, 6)]
    R(d, x-5, y-dh+4, 11, dh-4, m("#3b2434")); R(d, x-5, y-dh+4, 11, 2, m("#c98a4a"))
    for i in range(h-dh+5):
        k = round(w*.16+(w*.6-w*.16)*(i/(h-dh+4))**.85); R(d, x-k, y-h+i, 2*k, 1, m("#c99a5a" if i % 5 else "#a87a48")); R(d, x-k, y-h+i, max(1, k//3), 1, m("#a87a48"))
    R(d, x-round(w*.18), y-h-3, round(w*.36), 4, m("#7d5638"))
    for i in range(-1, 2): d.line((x+i*6-3, y-h-7, x+i*6+3, y-h+1), fill=m("#7d5638"))

# ---------- latar ----------
def sungai():
    a, d = L(); pita(d, 0, 200, ["#7f6f98", "#a5829a", "#cc988f", "#e9b384", "#f6cf90", "#fce6b0"]); d.ellipse((178, 122, 226, 170), fill="#fff3cf"); d.ellipse((182, 126, 222, 166), fill="#fffbe8")
    kasumi(d, -20, 46, 170); kasumi(d, 190, 78, 170, n=2)
    b, d = L(); bukit(d, 164, 20, "#c39a94", "#dcb29c", 3, 200); bukit(d, 176, 9, "#a98a92", "#c4a09a", 8, 200)
    for i in range(0, 320, 64): d.rounded_rectangle((i-10, 176+i % 3*3, i+48, 182+i % 3*3), 3, fill="#eccaa4")
    c, d = L(); bukit(d, 190, 5, "#6d8277", "#93a283", 5, 204); r = random.Random(6)
    for x, h in ((18, 50), (42, 38), (252, 56), (284, 42), (306, 50)): c.alpha_composite(pinus(h*3//4, h, ("#466b66", "#5f8672", "#86a47e"), "#6b5050", x), (x-h*3//8, 196-h))
    gubuk(d, 92, 198, 30, 24, .25); gubuk(d, 122, 199, 24, 20, .35); [alang(d, x, 203, 9, 12, r, ("#7d8f66", "#a39a62", "#5f7a5c")) for x in range(0, 320, 26)]
    e, d = L(); pita(d, 200, H, ["#d9b894", "#a5b09c", "#77a09c", "#558a92", "#416f84", "#315670", "#26425c"]); r = random.Random(2)
    for y in range(203, H, 4):
        k = (y-200)/160
        for _ in range(5): w = r.randint(4, 8+round(26*k)); R(d, r.randint(-10, W), y+r.randint(0, 2), w, 1+(k > .5), r.choice((mix("#f9dca8", "#5f95a0", min(1, k*1.1)), mix("#a5b09c", "#26425c", k))))
    for y in range(202, 300, 3): w = round(16+9*math.sin(y*.9)-(y-200)*.07); R(d, 202-w//2+round(3*math.sin(y*1.7)), y, w, 1, mix("#fff3cf", "#77a09c", (y-202)/130))
    f, d = L(); r = random.Random(4)
    for x in (8, 34, 70, 262, 290, 312): alang(d, x, H, 26, 92 if x < 20 or x > 300 else 64, r, ("#2c4a4c", "#3c5f52", "#24323f", "#5f7a5c"))
    return [("langit", a, .1), ("bukit", b, .25), ("tepi", c, .45), ("air", e, .8), ("alang", f, 1.5)]
def bawah_air():
    a, d = L(); pita(d, 0, H, ["#a8d0b4", "#74b3ac", "#4f959c", "#3b788c", "#2c5b78", "#223f60", "#1b2b4a"])
    for x in range(W): y = 20+round(3*math.sin(x*.07)+2*math.sin(x*.19)); R(d, x, 0, 1, y, "#fbe3ae"); R(d, x, y, 1, 2, "#fffbe8"); R(d, x, y+5+round(2*math.sin(x*.11)), 1, 1, "#d3ecc8")
    b, d = L()
    for x, w, s in ((60, 16, 70), (118, 26, 84), (176, 12, 60), (226, 22, 76)):
        for i in range(5): u = Image.new("RGBA", (W, H)); ImageDraw.Draw(u).polygon([(x+i*2, 24), (x+w-i*2, 24), (x+w+s-i*4, 300-i*18), (x+s-12+i*4, 300-i*18)], fill=(214, 240, 200, 13)); b.alpha_composite(u)
    c, d = L(); bukit(d, 306, 14, "#27486a", "#365f7c", 9); bukit(d, 322, 9, "#1f3656", "#2f5270", 4)
    for x in (30, 84, 238, 290):
        for j in range(4):
            P = [(x+j*7+round(4*math.sin(y*.09+j)), y) for y in range(322, 322-60-j*13 % 40, -2)]; d.line(P, fill=("#2f6b6c", "#3f8474")[j % 2], width=3); d.line([(p+1, q) for p, q in P], fill="#5fa585")
    e, d = L()
    for x, y, q in ((14, 352, 42), (70, 366, 32), (270, 358, 44), (318, 346, 40)): d.ellipse((x-q, y-q*.7, x+q, y+q*.7), fill="#162542"); d.arc((x-q, y-q*.7, x+q, y+q*.7), 200, 300, fill="#33557a", width=2)
    return [("air", a, .15), ("sinar", b, .3), ("dasar", c, .7), ("batu", e, 1.4)]
def desa():
    a, d = L(); pita(d, 0, 220, ["#8f9fa8", "#b5b3a4", "#d8c49a", "#efd29a", "#f9e2b2"]); kasumi(d, 40, 40, 190); kasumi(d, -40, 92, 130, n=2); kasumi(d, 230, 104, 130, n=2)
    b, d = L(); bukit(d, 186, 22, "#a8ad8c", "#c4c298", 12, 230); bukit(d, 206, 10, "#8a9a78", "#a9b084", 2, 236)
    for x in (14, 300): gubuk(d, x, 226, 34, 28, .35)
    c, d = L(); R(d, 0, 222, W, H-222, "#c9a06c"); R(d, 0, 222, W, 2, "#e6c48c"); r = random.Random(3)
    for x, h in ((26, 92), (60, 70), (292, 96)): c.alpha_composite(pinus(h*2//3, h, batang="#6b4540", s=x), (x-h//3, 234-h))
    for _ in range(130): x, y = r.randint(0, W), r.randint(228, H); R(d, x, y, r.randint(2, 10), 1, r.choice(("#b58a58", "#dcb880", "#a87a50")))
    for i in range(10): R(d, 0, 300+i*6, W, 6, mix("#c9a06c", "#8a5f4c", i/10))
    for _ in range(16): x, y = r.randint(0, W), r.randint(232, 340); alang(d, x, y, 3, 7, r, ("#7d8f58", "#9aa05f"), False)
    e, d = L()
    for x in range(-6, W, 15):
        if 96 < x < 218: continue
        R(d, x, 310, 5, 50, "#5a3b3c"); R(d, x, 310, 2, 50, "#7d5548"); d.polygon([(x, 310), (x+4, 310), (x+2, 305)], fill="#7d5548")
    for a0, b0 in ((0, 98), (219, 320)): R(d, a0, 322, b0-a0, 4, "#6b4540"); R(d, a0, 342, b0-a0, 4, "#6b4540")
    return [("langit", a, .1), ("bukit", b, .35), ("tanah", c, 1), ("pagar", e, 1.5)]
def hutan():
    a, d = L(); pita(d, 0, 250, ["#1f1d44", "#272a58", "#33406c", "#46587c", "#5f7488"]); r = random.Random(8)
    for _ in range(90): R(d, r.randint(0, W), r.randint(0, 170), 1, 1, r.choice(("#f3e3d0", "#8fa0c8", "#c8b8e0")))
    d.ellipse((196, 52, 244, 100), fill="#fbe9bd"); d.ellipse((204, 62, 214, 71), fill="#e9cf9a"); d.ellipse((222, 78, 230, 85), fill="#e9cf9a")
    b, d = L(); kasumi(d, -30, 66, 190, "#c9a866", "#94754f", 3); kasumi(d, 170, 118, 190, "#c9a866", "#94754f", 2)
    c, d = L(); bukit(d, 222, 10, "#2a4254", "#3a586a", 7, 262)
    for i, x in enumerate(range(-4, W, 21)): h = 46+(i*17) % 24; c.alpha_composite(pinus(h*2//3, h, ("#24394c", "#2f4d5a", "#45686a"), "#332a40", i), (max(0, x-h//3), 238-h))
    e, d = L(); R(d, 0, 244, W, H-244, "#33453f"); R(d, 0, 244, W, 2, "#5f7a5c"); r = random.Random(5)
    for i in range(12): R(d, 0, 270+i*8, W, 8, mix("#33453f", "#181d2e", i/11))
    for _ in range(60): alang(d, r.randint(0, W), r.randint(248, 350), 2, 7, r, ("#4f6f54", "#3c5848", "#6a8a62"), False)
    return [("langit", a, .08), ("kasumi", b, .2), ("jauh", c, .5), ("tanah", e, 1)]
def kamar():
    a, d = L(); R(d, 0, 0, W, H, "#3f2c42")
    for x in range(0, W, 20): R(d, x, 0, 19, 240, "#4b3446"); R(d, x, 0, 1, 240, "#5f4350"); R(d, x+7, 0, 1, 240, "#45303f")
    for y in (64, 196): R(d, 0, y, W, 9, "#6b4540"); R(d, 0, y, W, 2, "#8a5a48")
    x0, y0, x1, y1 = 82, 96, 148, 164; pt = Image.new("RGBA", (66, 68)); q = ImageDraw.Draw(pt); pita(q, 0, 68, ["#232650", "#33406c", "#56688a"], 66); q.ellipse((34, 10, 56, 32), fill="#fbe9bd"); r = random.Random(1)
    for _ in range(16): R(q, r.randint(0, 65), r.randint(0, 50), 1, 1, "#f3e3d0")
    a.paste(pt, (x0, y0)); [R(d, x, y0, 3, 68, "#6b4540") for x in range(x0+9, x1, 12)]; d.rectangle((x0-4, y0-4, x1+3, y1+3), outline="#8a5a48", width=4)
    b, d = L(); R(d, 0, 238, W, H-238, "#7a4f48"); R(d, 0, 238, W, 3, "#a8734a")
    for i, y in enumerate((247, 259, 275, 295, 319, 347)): R(d, 0, y, W, 1, "#5a3540"); R(d, 0, y+1, W, 1, "#8f6050"); [R(d, (x*83+i*57) % W, y+5+x % 3*2, 30+i*7, 1, "#6b4344") for x in range(4)]
    for i in range(8): R(d, 0, 320+i*5, W, 5, mix("#7a4f48", "#33203a", i/8))
    c, d = L()
    for x in (0, 290): R(d, x, 0, 30, H, "#291a33"); R(d, x+(28 if x == 0 else 0), 0, 2, H, "#4b3446")
    return [("dinding", a, .7), ("lantai", b, 1), ("tiang", c, 1.5)]
def perang():
    a, d = L(); pita(d, 0, 262, ["#1f0f26", "#331528", "#531f2c", "#7d2f2f", "#ae4a34", "#dc7a40", "#f4b25e"])
    b, d = L(); r = random.Random(3)
    for i in range(34):
        x, y, q = r.randint(-10, W), r.randint(20, 190), r.randint(14, 40); c = mix("#2a1428", "#5f2830", y/220); d.ellipse((x-q, y-q*.6, x+q, y+q*.6), fill=c); d.arc((x-q, y-q*.6, x+q, y+q*.6), 20, 130, fill=mix(c, "#ae4a34"), width=2)
    c, d = L(); x = 0; r = random.Random(9)
    while x < W:
        w, h = r.randint(16, 34), r.randint(12, 34); R(d, x, 252-h, w, h+10, "#3a1828"); d.polygon([(x-3, 252-h), (x+w+2, 252-h), (x+w-5, 244-h), (x+5, 244-h)], fill="#2a1022")
        [R(d, i, 256-h, 2, 3, "#f4a04e") for i in range(x+4, x+w-4, 7) if r.random() < .5]; x += w
    e, d = L(); R(d, 0, 250, W, H-250, "#1d0d1f"); R(d, 0, 250, W, 1, "#7d2f2f")
    for i in range(0, W, 9): R(d, i, 262+(i*7) % 80, 9, 1, "#2f1526")
    return [("langit", a, .08), ("asap", b, .2), ("kota", c, .5), ("tanah", e, 1)]
def altar():
    a, d = L(); R(d, 0, 0, W, H, "#1f0f26")
    for i in range(11): q = 170-i*13; d.ellipse((160-q, 170-q*1.1, 160+q, 170+q*1.1), fill=mix("#1f0f26", "#8a4a36", i/10*.75))
    for x in range(-2, W, 27):                                                  # kain brokat di kiri dan kanan
        if 70 < x < 236: continue
        R(d, x, 0, 24, 300, "#6b1f34"); R(d, x, 0, 4, 300, "#8f2f3c"); R(d, x+19, 0, 5, 300, "#4a1530")
        for y in range(20+(x % 2)*14, 290, 30): d.polygon([(x+12, y-5), (x+17, y), (x+12, y+5), (x+7, y)], fill="#d6a65c"); R(d, x+11, y-1, 3, 3, "#6b1f34")
    R(d, 0, 0, W, 34, "#4a1530"); [d.pieslice((x, 12, x+40, 48), 0, 180, fill="#8f2f3c") for x in range(0, W, 40)]; [d.arc((x, 12, x+40, 48), 0, 180, fill="#f0b64e", width=2) for x in range(0, W, 40)]
    b, d = L(); R(d, 0, 290, W, 70, "#2a1428"); R(d, 30, 274, 260, 18, "#7d2434"); R(d, 30, 274, 260, 3, "#f0b64e"); R(d, 30, 288, 260, 2, "#c98a3c"); R(d, 44, 292, 232, 68, "#4a1530")
    for x in range(56, 270, 26): d.polygon([(x+8, 304), (x+16, 312), (x+8, 320), (x, 312)], outline="#c98a3c")
    for x in (79, 241):                                                          # lilin dan teratai emas
        R(d, x-2, 236, 5, 38, "#f6e2bf"); R(d, x-7, 268, 15, 6, "#d6a65c"); d.ellipse((x-3, 224, x+3, 236), fill="#f8b433"); d.ellipse((x-1, 228, x+1, 235), fill="#fffbe8")
        s = 1 if x < 160 else -1; z = x+s*25; R(d, z, 244, 2, 30, "#c98a3c"); [d.ellipse((z+k-4, 236-abs(k)//3, z+k+4, 248-abs(k)//3), fill=c) for k, c in ((-7, "#c98a3c"), (7, "#c98a3c"), (0, "#f8d070"))]
    return [("ruang", a, .5), ("meja", b, 1)]
LL = {"honshu": [(130.9, 34.0), (131, 34.4), (132.6, 35.4), (133.3, 35.6), (135.2, 35.7), (136, 35.7), (136.1, 36.2), (136.7, 36.8), (136.8, 37.4), (137.3, 37.5), (137, 36.8), (138.2, 37.1), (138.8, 37.8), (139.4, 38.2), (139.8, 39), (140, 39.9), (139.9, 40.6), (140.3, 41.2), (140.8, 40.9), (141.2, 41.3), (141.5, 41.3), (141.5, 40.5), (142, 39.6), (141.5, 38.4), (141, 38.2), (141, 37), (140.6, 36.2), (140.8, 35.7), (140.4, 35.2), (139.8, 34.9), (139.9, 35.6), (139.6, 35.2), (139.1, 35.2), (138.9, 34.6), (138.6, 35.1), (138.2, 34.6), (137.1, 34.6), (136.8, 35), (136.6, 34.7), (136.9, 34.3), (136.2, 34), (135.8, 33.5), (135.1, 33.9), (135.3, 34.6), (134, 34.6), (133, 34.3), (132.4, 34.3), (132.1, 33.8)],
      "shikoku": [(132.1, 33.4), (132.8, 34), (134, 34.35), (134.6, 34.2), (134.7, 33.8), (134.2, 33.3), (133.6, 33.5), (133, 32.75), (132.5, 33)],
      "kyushu": [(130.9, 33.9), (131.7, 33.6), (132, 32.9), (131.4, 31.5), (131.1, 31.3), (130.7, 31.6), (130.6, 31.1), (130.2, 31.3), (130.2, 32.2), (129.8, 32.7), (129.7, 33.3), (130.4, 33.7)],
      "hokkaido": [(140.1, 41.5), (140.1, 42.2), (139.8, 42.6), (140.5, 43.3), (141.3, 43.3), (141.7, 44.5), (141.9, 45.5), (143, 44.6), (144.3, 44), (145.3, 44.3), (145.4, 43.3), (143.3, 42), (142.5, 42.3), (141, 42.5), (140.4, 42.4), (141.1, 41.8), (140.5, 41.5)]}
def titik(lon, lat): return round(79+(lon-129.5)*.79*13), round(290-(lat-31)*13)
KOTA = [titik(*q) for q in ((141.3, 43.1), (143.2, 42.9), (140.7, 40.8), (141.1, 39.7), (140.9, 38.3), (139, 37.9), (136.7, 36.6), (138.2, 36.6), (136.9, 35.2), (135.7, 35), (135.5, 34.7), (133.9, 34.7), (132.5, 34.4), (134, 34.2), (133.5, 33.6), (130.4, 33.6), (130.7, 32.8), (130.6, 31.7))]; TOKYO = titik(139.75, 35.7)
def peta():
    a, d = L(); R(d, 0, 0, W, H, "#e9c892"); r = random.Random(7)
    for _ in range(260): x, y = r.randint(0, W), r.randint(0, H); R(d, x, y, r.randint(2, 12), 1, r.choice(("#e2bd84", "#f0d3a2", "#dcb47a")))
    for y in range(30, H, 26):                                                   # ombak seigaiha tipis
        for x in range((y//26 % 2)*20-20, W, 40): [d.arc((x+k, y+k, x+40-k, y+40-k), 180, 360, fill="#d9b27c") for k in (0, 7, 14)]
    b, d = L()
    for P in LL.values():
        Q = [titik(*q) for q in P]; d.polygon([(x+2, y+3) for x, y in Q], fill="#a87a50")
    for P in LL.values():
        Q = [titik(*q) for q in P]; d.polygon(Q, fill="#7f9a78", outline="#3b4a3f"); 
    lo = b.load(); r = random.Random(2); hijau = [(x, y) for y in range(H) for x in range(W) if lo[x, y] == K("#7f9a78")]
    for x, y in r.sample(hijau, 90): R(d, x, y, 2, 1, "#98b088") if lo[min(W-1, x+2), y] == K("#7f9a78") else None
    for lon, lat in ((138.2, 36.3), (137.7, 35.8), (140.9, 39.3), (142.8, 43.5), (138.7, 35.4), (131.1, 32.9), (133.6, 33.8), (140.6, 38.2)): x, y = titik(lon, lat); d.polygon([(x-5, y+3), (x, y-5), (x+5, y+3)], fill="#56705c"); d.polygon([(x-2, y-2), (x, y-5), (x+2, y-2)], fill="#f9e3b0")
    for lon, lat, q in ((138.4, 38.05, 2), (129.3, 34.4, 1), (130.5, 30.4, 1), (129.4, 28.4, 1)): x, y = titik(lon, lat); d.ellipse((x-q, y-q, x+q, y+q), fill="#7f9a78", outline="#3b4a3f")
    return [("kertas", a, .9), ("pulau", b, 1)]
LATAR = {"sungai": sungai, "bawah_air": bawah_air, "desa": desa, "hutan": hutan, "kamar": kamar, "perang": perang, "altar": altar, "peta": peta}

# ---------- benda ----------
def perahu():
    """Dua gambar: bagian dalam (di belakang tokoh) dan lambung depan. Telapak tokoh di y=30."""
    bl, d = L(150, 52); d.polygon([(12, 20), (136, 14), (130, 32), (24, 34)], fill="#5a3540"); d.polygon([(20, 26), (130, 22), (126, 32), (26, 34)], fill="#7d4a3c")
    for x in range(36, 124, 14): d.line((x, 24, x-2, 33), fill="#5a3540")
    dp, d = L(150, 52); d.polygon([(4, 16), (12, 20), (30, 29), (76, 31), (118, 27), (138, 12), (146, 6), (142, 18), (128, 40), (112, 47), (34, 47), (16, 36)], fill="#a8693f")
    d.polygon([(16, 36), (34, 47), (112, 47), (128, 40), (132, 34), (110, 41), (36, 41), (12, 29)], fill="#7d4a3c"); d.line([(4, 16), (12, 20), (30, 29), (76, 31), (118, 27), (138, 12), (146, 6)], fill="#d99a5c", width=2)
    d.line([(14, 29), (34, 37), (114, 37), (136, 24)], fill="#8c5638"); [R(d, x, 33, 1, 2, "#5a3540") for x in range(38, 118, 13)]
    return tepi(bl), tepi(dp)
def jala():
    """6 tahap: 0 tergulung, 1 membuka, 2 mengembang penuh, 3 jatuh di air, 4 menyelam, 5 terangkat berisi."""
    F = []; TL, GR = "#f6e2bf", "#c9a87c"
    def bulat(a, b, miring=0, n=9):
        im, d = L(72, 56); cx, cy = 36, 26; m = Image.new("L", im.size); ImageDraw.Draw(m).ellipse((cx-a, cy-b, cx+a, cy+b), fill=255); g, q = L(72, 56)
        for i in range(-n, n+1): q.line((cx+i*a*2/n-a*.3, cy-b, cx+i*a*2/n+a*.3, cy+b), fill=GR); q.line((cx+i*a*2/n+a*.3, cy-b, cx+i*a*2/n-a*.3, cy+b), fill=GR)
        im.paste(g, (0, 0), Image.composite(g.getchannel("A"), Image.new("L", im.size), m)); d.ellipse((cx-a, cy-b, cx+a, cy+b), outline=TL)
        for i in range(14): t = math.tau*i/14; x, y = cx+a*math.cos(t), cy+b*math.sin(t); R(d, round(x)-1, round(y)-1, 2, 3, "#5a3540")
        return im.rotate(miring, center=(cx, cy))
    im, d = L(72, 56); d.ellipse((26, 18, 46, 36), fill=GR); [d.arc((26+i*3, 18, 46-i*2, 36), 60, 300, fill=TL) for i in range(4)]; [R(d, 27+i*5, 35, 2, 3, "#5a3540") for i in range(4)]; F.append(tepi(im))
    F += [bulat(17, 11, 18), bulat(32, 20, 8), bulat(33, 8)]
    im, d = L(72, 56)
    for i in range(-5, 6): d.line((36, 4, 36+i*5, 46-abs(i)), fill=GR)
    for y in range(12, 48, 6): w = (y-4)*.62; d.arc((36-w, y-4, 36+w, y+4), 0, 180, fill=TL)
    [R(d, 36+i*5-1, 46-abs(i), 2, 3, "#5a3540") for i in range(-5, 6)]; F.append(im)
    im, d = L(72, 56); P = [(36, 2), (40, 14), (50, 28), (50, 42), (42, 50), (30, 50), (22, 42), (22, 28), (32, 14)]; d.polygon(P, fill="#fff3c0"); d.polygon([(36, 16), (45, 30), (44, 42), (36, 46), (28, 42), (27, 30)], fill="#fffef2")
    for i in range(-3, 4): d.line((36, 4, 36+i*5, 28, 36+i*3, 50), fill="#e6a84a")
    for y in range(14, 50, 6): w = min(14, (y-2)*.5); d.arc((36-w, y-3, 36+w, y+3), 0, 180, fill="#f8d070")
    d.polygon(P, outline=GR); F.append(im); return F
def ikan():
    F = []
    for c, c2, c3 in (("#e8905c", "#f9d0a0", "#b9503f"), ("#8fb8b8", "#d3ecd8", "#4f7f8c")):
        for k in (0, 1, 2):
            im, d = L(28, 16); e = (-3, 0, 3)[k]; d.polygon([(8, 8), (2, 3+e), (3, 8+e//2), (1, 13+e)], fill=c3); d.ellipse((6, 4, 24, 12), fill=c); d.chord((6, 4, 24, 12), 20, 160, fill=c2); d.polygon([(13, 4), (17, 1), (18, 5)], fill=c3); d.line((19, 6, 19, 10), fill=c3); R(d, 21, 6, 2, 2, "#1f0f26"); F.append(tepi(im))
    return F
def bangau():
    F = []
    for k in range(4):
        im, d = L(48, 40); u = (-13, -4, 9, -2)[k]; d.line((8, 22, 1, 24), fill="#33263f", width=1); d.polygon([(8, 20), (24, 18), (28, 21), (22, 25), (10, 24)], fill="#fffaf0"); d.line((27, 20, 36, 15, 41, 15), fill="#fffaf0", width=2); d.line((42, 15, 46, 16), fill="#c98a3c"); R(d, 40, 13, 3, 1, "#d8403a"); R(d, 32, 17, 3, 2, "#33263f")
        d.polygon([(14, 20), (24, 20), (20, 20+u), (11, 20+u*1.3), (12, 20+u*.5)], fill="#f3e6d8"); d.line((20, 20+u, 10, 20+u*1.3), fill="#33263f", width=2); F.append(tepi(im, "#6b5070"))
    return F
def kuil_rumput():
    """4 tahap: tiang, rangka, anyaman, selesai."""
    F = []
    for k in range(4):
        im, d = L(56, 52)
        for x in (12, 42): R(d, x, 20, 2, 30, "#8a5a48")
        if k > 0: d.line((6, 24, 28, 6, 50, 24), fill="#8a5a48", width=2); R(d, 10, 36, 36, 2, "#8a5a48")
        if k > 1:
            for i in range(20 if k == 3 else 11):
                w = 3+i*1.2; y = 5+i; R(d, round(28-w), y, round(2*w), 1, ("#9aa85a", "#b9bf6c", "#7d8f48")[i % 3])
            for x in range(14, 42, 3): d.line((x, 24, x, 48), fill=("#a8a858", "#8a9850")[x % 2]) if x < 22 or x > 32 else None
        if k == 3: R(d, 23, 27, 10, 23, "#4a3034"); R(d, 24, 28, 8, 22, "#f8d070"); R(d, 26, 30, 4, 20, "#fff3c0"); R(d, 22, 2, 12, 3, "#7d8f48"); [d.ellipse((x-2, 20, x+2, 24), fill="#e0664a") for x in (16, 40)]
        F.append(tepi(im))
    return F
def rumah():
    """Rumah kepala desa lalu kuil pertama: gambar dengan ukuran sama agar bisa dipudarkan silang."""
    a, d = L(170, 120); gubuk(d, 85, 118, 104, 84); b, d = L(170, 120)
    R(d, 24, 108, 122, 10, "#8f7f86"); R(d, 24, 108, 122, 2, "#b5a4a4"); R(d, 34, 60, 102, 48, "#9c5a44")
    for x in range(34, 137, 17): R(d, x, 58, 4, 50, "#c9744c"); R(d, x+3, 58, 1, 50, "#6b3d38")
    R(d, 71, 66, 28, 42, "#4a2c38"); R(d, 73, 68, 24, 40, "#f8d070"); R(d, 78, 72, 14, 36, "#fff3c0"); R(d, 34, 96, 37, 3, "#6b3d38"); R(d, 99, 96, 40, 3, "#6b3d38"); atap(d, 85, 28, 20, 74, 32, "#8a6a48", "#c99a5a")
    [d.line((85+i*3, 32, 85+i*11, 57), fill="#6f5440") for i in range(-6, 7)]; R(d, 62, 22, 46, 7, "#6b4540"); R(d, 62, 22, 46, 2, "#c99a5a"); [d.line((70+i*26, 12, 78+i*26, 24), fill="#8a5a48", width=2) or d.line((78+i*26, 12, 70+i*26, 24), fill="#8a5a48", width=2) for i in (0, 1)]
    return tepi(a), tepi(b)
def naga():
    """Potongan naga: kepala, ruas badan, ruas berkaki, ekor, cakar. Badan disusun sepanjang kurva saat diputar."""
    E, E2, E3, E4 = "#f0b64e", "#c98a3c", "#fbe08c", "#8f5a34"
    k, d = L(64, 52)
    for i, (x, y) in enumerate(((2, 16), (0, 24), (3, 33), (8, 42), (12, 8))): d.polygon([(x, y), (22, 14+i*3), (20, 26+i*2)], fill=("#d8503f", "#f0784a")[i % 2])      # surai
    d.polygon([(24, 12), (18, 2), (10, 0), (20, 8), (19, 15)], fill="#f6e2bf"); d.polygon([(30, 11), (27, 1), (20, -1), (25, 6)], fill="#d9b88c")              # tanduk
    d.polygon([(13, 18), (22, 10), (33, 10), (40, 16), (52, 18), (58, 16), (60, 21), (57, 27), (42, 29), (36, 34), (22, 36), (12, 30)], fill=E)
    d.polygon([(30, 32), (42, 30), (54, 31), (52, 36), (38, 40), (26, 38)], fill=E2); d.polygon([(36, 30), (54, 28), (52, 32), (40, 34)], fill="#8f2f3c"); [d.polygon([(x, 28), (x+3, 28), (x+1, 32)], fill="#fffaf0") for x in (42, 47, 52)]
    d.line((40, 16, 52, 18, 58, 16), fill=E3, width=2); d.line((22, 11, 33, 11), fill=E3, width=2); d.polygon([(13, 30), (22, 30), (34, 30), (26, 36), (14, 34)], fill=E2); R(d, 54, 19, 2, 2, E4)
    d.polygon([(30, 15), (39, 17), (36, 21), (30, 20)], fill="#fffbe8"); R(d, 34, 17, 2, 3, "#1f0f26"); d.line((28, 13, 40, 16), fill=E4, width=2)
    k = tepi(k); d = ImageDraw.Draw(k); d.line([(56, 24), (62, 30), (58, 38), (62, 46)], fill="#f6e2bf"); d.line([(40, 38), (38, 46), (42, 51)], fill="#d8503f", width=2)
    def ruas(kaki):
        im, d = L(24, 30); d.polygon([(7, 4), (11, 0), (15, 5)], fill="#d8503f"); d.ellipse((3, 3, 20, 20), fill=E); d.chord((3, 3, 20, 20), 30, 150, fill=E3); [d.arc((x, y, x+7, y+6), 0, 180, fill=E2) for x, y in ((5, 5), (11, 5), (8, 9), (3, 9), (14, 9))]
        if kaki: d.line((10, 17, 7, 23, 12, 26), fill=E2, width=4); [d.line((12, 26, 12+i, 29), fill="#f6e2bf") for i in (-4, 0, 4)]
        return tepi(im)
    e, d = L(34, 22); d.polygon([(33, 6), (33, 15), (16, 12), (8, 10)], fill=E); [d.polygon([(14, 9+i), (0, 2+i*6), (12, 13+i)], fill=("#d8503f", "#f0784a")[i % 2]) for i in range(4)]
    return [k, ruas(0), ruas(1), tepi(e)]
def zushi():
    """Lemari altar 5 tahap: 0 tertutup ... 4 terbuka. Isinya hanya cahaya; patungnya tidak pernah digambar."""
    F = []
    for k in range(5):
        im, d = L(150, 214); E, E2, E3, HT = "#f0b64e", "#b97a34", "#fbe08c", "#2f1526"
        R(d, 8, 190, 134, 22, HT); R(d, 8, 190, 134, 3, E); R(d, 8, 208, 134, 3, E2); R(d, 16, 180, 118, 10, "#6b1f34"); R(d, 16, 180, 118, 2, E); [R(d, x, 197, 10, 6, E2) for x in range(16, 134, 18)]
        R(d, 22, 62, 106, 118, HT); R(d, 22, 62, 7, 118, E); R(d, 121, 62, 7, 118, E); R(d, 22, 62, 2, 118, E3); R(d, 127, 62, 1, 118, E2); [R(d, x, y, 7, 3, E2) for x in (22, 121) for y in (76, 120, 164)]
        R(d, 31, 66, 88, 112, "#8f5a34")
        for i, c in enumerate(("#f0a040", "#f8c860", "#fbe08c", "#fff3c0", "#fffef2")): q = 42-i*8; d.ellipse((75-q, 122-q*1.25, 75+q, 122+q*1.25), fill=c)
        w = (44, 34, 23, 12, 4)[k]
        for s in (0, 1):
            x = 31 if s == 0 else 119-w; R(d, x, 66, w, 112, "#4a1d2c"); R(d, x, 66, w, 2, E); R(d, x, 176, w, 2, E); R(d, x if s == 0 else x+w-2, 66, 2, 112, E2); R(d, x+w-2 if s == 0 else x, 66, 2, 112, E)
            if w > 15: z = w-12; [d.rectangle((x+6, y, x+5+z, y+h), outline=E2) for y, h in ((74, 32), (134, 34))]; [[d.ellipse((x+w/2+u*z*.2-z*.11, y+v*6-4, x+w/2+u*z*.2+z*.11, y+v*6+4), fill=E) for u, v in ((-1, 0), (1, 0), (0, -1), (0, 1))] and d.ellipse((x+w/2-z*.08, y-2, x+w/2+z*.08, y+2), fill=E3) for y in (90, 151)]
            if w > 15: R(d, x+2, 112, w-4, 16, E2); R(d, x+2, 112, w-4, 2, E3)
        for y0, a, b, h in ((20, 26, 70, 26), (6, 12, 42, 16)): atap(d, 75, y0, a, b, h, "#3a2440", E)
        R(d, 27, 46, 96, 16, "#6b1f34"); R(d, 27, 46, 96, 2, E); R(d, 27, 60, 96, 2, E); [d.ellipse((x-4, 49, x+4, 58), fill=E) for x in range(37, 120, 19)]; R(d, 72, 0, 6, 8, E); R(d, 74, 0, 2, 8, E3)
        [R(d, x, 46, 2, 12, E) or d.ellipse((x-3, 57, x+4, 64), fill=E3) for x in (8, 140)]; F.append(tepi(im))
    return F
def gembok():
    im, d = L(30, 32); d.arc((7, 1, 22, 22), 180, 360, fill="#c9b8a8", width=3); R(d, 7, 11, 3, 6, "#c9b8a8"); R(d, 20, 11, 3, 6, "#8f7f86"); R(d, 3, 14, 24, 15, "#f0b64e"); R(d, 3, 14, 24, 2, "#fbe08c"); R(d, 3, 26, 24, 3, "#b97a34"); d.ellipse((12, 17, 17, 22), fill=T); R(d, 14, 21, 2, 5, T); return tepi(im)
def aula():
    """Potongan aula utama 190x150 yang tersusun berurutan: alas, tiang, dinding, atap bawah, atap besar, lampion."""
    F = []; w, cx = 190, 95
    im, d = L(w, 150); [R(d, 10+i*3, 148-i*3, w-20-i*6, 3, ("#b9a4ac", "#9a8796")[i % 2]) for i in range(4)]; R(d, 22, 134, 146, 5, "#8c7588"); [R(d, 76+i, 139+i*3-0, 38, 1, "#d6c4c0") for i in range(0, 4)]; F.append(im)
    im, d = L(w, 150); [R(d, x, 88, 6, 46, MERAH) or R(d, x+1, 88, 2, 46, "#cf6a5c") or R(d, x-1, 130, 8, 4, GELAP) for x in range(26, 164, 22)]; F.append(im)
    im, d = L(w, 150); R(d, 32, 94, 126, 40, "#7d3d4c"); [R(d, x, 97, 14, 33, GELAP) or [R(d, x+i, 97, 1, 33, "#b98a63") for i in range(2, 14, 4)] for x in (34, 56, 122, 144)]; R(d, 78, 97, 34, 37, "#f3bd88"); R(d, 84, 100, 22, 34, "#ffe2a4"); R(d, 32, 92, 126, 3, MERAH2); F.append(im)
    im, d = L(w, 150); atap(d, cx, 70, 66, 88, 15); [R(d, x, 85, 3, 3, "#f3d9b8") for x in range(14, 178, 7)]; R(d, 18, 88, 154, 3, MERAH2); F.append(im)
    im, d = L(w, 150); atap(d, cx, 18, 40, 86, 52); [d.line((cx+i*6, 22, cx+i*12, 68), fill=mix(GENTENG, GENTENG2, .4)) for i in range(-6, 7)]; R(d, cx-42, 14, 84, 5, GENTENG2); R(d, cx-42, 18, 84, 1, GELAP); [R(d, cx+s*41-3, 8, 6, 11, GENTENG2) for s in (-1, 1)]; d.polygon([(cx-20, 70), (cx, 52), (cx+20, 70)], fill="#7d3d4c", outline="#d6a65c"); F.append(im)
    im, d = L(w, 150); lampion(d, cx, 88, 22, 30, "#b9473f", "#d5624f"); R(d, cx-7, 86, 14, 3, "#d6a65c"); R(d, cx-7, 117, 14, 3, "#d6a65c"); F.append(im); return F
def satu(F): o = Image.new("RGBA", F[0].size); [o.alpha_composite(f) for f in F]; return o
def reruntuhan(s):
    """Aula yang sama sebagai siluet: 0 utuh, 1 atap terbakar di tepi, 2 runtuh. Tanpa korban."""
    dasar = satu(aula()); a = dasar.getchannel("A"); F = []; r = random.Random(4); tinggi = [0]
    for _ in range(189): tinggi.append(max(-10, min(16, tinggi[-1]+r.choice((-2, -1, 0, 0, 1, 2)))))
    for k in range(3):
        m = a.copy().load() if k == 0 else a.copy(); im = Image.new("RGBA", dasar.size)
        for x in range(190):
            lim = 0 if k == 0 else (round(26+tinggi[x]*1.1+abs(x-112)*.12) if k == 1 else round(112+tinggi[x]-(22 if x % 44 < 7 and 20 < x < 170 else 0)))
            for y in range(150):
                if a.getpixel((x, y)) and y >= lim: im.putpixel((x, y), K("#ffcf70" if k and y-lim < 1 else "#f07a3c" if k and y-lim < 3 else "#a83a30" if k and y-lim < 5 else "#26101f"))
        F.append(im)
    return F
def lampu():
    im, d = L(18, 30); R(d, 4, 25, 10, 4, "#6b4540"); R(d, 8, 14, 2, 12, "#8a5a48"); d.chord((3, 8, 14, 18), 0, 180, fill="#c98a4a"); d.ellipse((6, 3, 11, 13), fill="#f8b433"); d.ellipse((7, 7, 10, 13), fill="#fffbe8"); return tepi(im)
def emote():
    F = []
    for t in "!?":
        im, d = L(14, 20); c = "#fbe08c" if t == "!" else "#fffaf0"
        if t == "!": d.polygon([(5, 2), (10, 2), (8, 12), (6, 12)], fill=c); R(d, 6, 14, 3, 3, c)
        else: [R(d, x, y, 3, 3, c) for x, y in ((3, 4), (4, 2), (7, 2), (9, 4), (8, 7), (6, 9), (6, 14))]
        F.append(tepi(im))
    return F
# ---------- efek ----------
def efek():
    E = {}; r = random.Random(3); B = [(r.uniform(-1, 1), r.uniform(.6, 1.2)) for _ in range(16)]
    F = []
    for k in range(6):
        im, d = L(64, 40); u = (k+.5)/6
        for a, v in B: x, y = 32+a*26*u*1.1, 34-(v*64*u-62*u*u); q = 2 if u < .6 else 1; y < 36 and R(d, round(x), round(y), q, q+(u < .4), "#fffbe8" if v > .9 else "#a8d8d8")
        if k < 3: d.polygon([(22-k*3, 35), (26, 35-14+k*3), (32, 35-20+k*4), (38, 35-13+k*3), (42+k*3, 35)], fill="#cdeae4"); d.polygon([(27, 35), (32, 35-12+k*3), (37, 35)], fill="#fffbe8")
        F.append(im)
    E["percik"] = F; F = []
    for k in range(5): im, d = L(80, 20); a = 8+k*7; d.ellipse((40-a, 10-a*.22, 40+a, 10+a*.22), outline=("#fffbe8", "#e6f4e4", "#cdeae4", "#a8d0d0", "#86b8be")[k]); k < 3 and d.ellipse((40-a*.5, 10-a*.11, 40+a*.5, 10+a*.11), outline="#cdeae4"); F.append(im)
    E["riak"] = F; F = []
    for k in range(4): im, d = L(15, 15); q = (2, 5, 7, 4)[k]; d.line((7-q, 7, 7+q, 7), fill="#fbe08c"); d.line((7, 7-q, 7, 7+q), fill="#fbe08c"); q > 3 and R(d, 6, 6, 3, 3, "#fff3c0"); R(d, 7, 7, 1, 1, "#ffffff"); F.append(im)
    E["kilau"] = F; F = []
    for k in range(4): im, d = L(7, 9); c = ("#ffe08a", "#f8a040", "#e8603c", "#a83a30")[k]; R(d, 3, 4-(k < 2), 1+(k < 2), 2+(k < 1)-(k > 2), c); F.append(im)
    E["bara"] = F; F = []
    for k in range(5): im, d = L(40, 24); q = 3+k*1.7; c = ("#f6e2bf", "#ecd3a8", "#dcbf96", "#cdae88", "#bd9d7c")[k]; [d.ellipse((20+i*(4+k*2)-q, 17-abs(i)*-1-k-q*.8, 20+i*(4+k*2)+q, 17-k+q*.8), fill=c) for i in ((-1, 0, 1) if k < 3 else (-1, 1))]; F.append(im)
    E["debu"] = F; F = []
    for k in range(3):
        im, d = L(180, 320)
        for i in range(44): a = math.tau*(i+.33*k+((i*7) % 5)*.1)/44; s = 118+((i*13+k*29) % 40); d.polygon([(90+math.cos(a)*s, 160+math.sin(a)*s*1.45), (90+math.cos(a-.02)*330, 160+math.sin(a-.02)*330), (90+math.cos(a+.02)*330, 160+math.sin(a+.02)*330)], fill="#fffaf0")
        F.append(im)
    E["garis_gerak"] = F; F = []
    for k in range(6):
        im, d = L(200, 56); rr = random.Random(20+k//3); u = Image.new("L", im.size); q = ImageDraw.Draw(u)
        for i in range(13): x = 18+i*14; z = rr.randint(9, 18); y = 28+rr.randint(-7, 7); q.ellipse((x-z, y-z*.6, x+z, y+z*.6), fill=255)
        BY = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5)); al = u.load(); c = K(("#f6ead8", "#fff6e6")[k % 2])
        for y in range(56):
            for x in range(200):
                t = min(x, 199-x, 60)/60*min(y, 55-y, 16)/16
                if al[x, y] and t*17 > BY[y % 4][(x+k) % 4]: im.putpixel((x, y), c)
        F.append(im)
    E["kabut"] = F; return E
def lembar(F): w, h = F[0].size; o = Image.new("RGBA", (w*len(F), h)); [o.paste(f, (i*w, 0)) for i, f in enumerate(F)]; return o
def benda():
    pb, pd = perahu(); r0, r1 = rumah()
    return {"perahu_dalam": [pb], "perahu_depan": [pd], "jala": jala(), "ikan": ikan(), "bangau": bangau(), "kuil_rumput": kuil_rumput(), "rumah": [r0, r1], "pinus_besar": [pinus(84, 124, s=i) for i in (1, 2)], "pinus_sedang": [pinus(56, 84, ("#24424a", "#33605a", "#507f68"), "#4a3038", i) for i in (3, 5)],
            "naga_kepala": naga()[:1], "naga_ruas": naga()[1:3], "naga_ekor": naga()[3:], "zushi": zushi(), "gembok": [gembok()], "aula": aula(), "aula_siluet": reruntuhan(0), "lampu_minyak": [lampu()], "tanda": emote(), **efek()}
def build():
    LT.mkdir(parents=True, exist_ok=True); BD.mkdir(parents=True, exist_ok=True); M = {"size": [W, H], "view": [180, 320], "origin": [70, 20], "ground_y": GY, "scenes": {}, "props": {}}
    for n, f in LATAR.items():
        M["scenes"][n] = []
        for i, (k, im, p) in enumerate(f()): q = f"{n}_{i}_{k}.png"; im.save(LT/q, optimize=True); M["scenes"][n].append({"file": q, "parallax": p})
    M["scenes"]["peta"][1].update(kota=KOTA, tokyo=TOKYO)
    for n, F in benda().items(): lembar(F).save(BD/f"{n}.png", optimize=True); M["props"][n] = {"w": F[0].width, "h": F[0].height, "frames": len(F)}
    (LT/"kisah.json").write_text(json.dumps(M, indent=1)+"\n"); return M
if __name__ == "__main__": m = build(); print(len(m["scenes"]), "latar,", sum(map(len, m["scenes"].values())), "lapisan,", len(m["props"]), "benda dan efek")
