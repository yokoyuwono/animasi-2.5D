"""Latar paralaks Asakusa senja. Potret 9:16 (180x320), telapak Raka di y=240. Tiap lapisan 720 px dan berulang tanpa sambungan."""
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT/"assets/backgrounds/asakusa"
W, H, VW = 720, 180, 320
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
GELAP, KAYU, KAYU2, MERAH, MERAH2, GENTENG, GENTENG2 = "#3b2c52", "#7d566c", "#9c6f7b", "#a8504f", "#7d3d4c", "#4f4a74", "#6c6793"
TEAL, KRIM, LAMPU, SAK, SAK2, SAK3 = "#4a7c88", "#f3d9b8", "#ffd58a", "#c77f9f", "#e3a0b3", "#f5c4c6"
OFF, TINGGI = 80, 320                      # adegan inti digambar di koordinat 0..180, lalu digeser 80 px ke bawah
class Kuas:
    """ImageDraw yang menggeser y sebesar OFF; y negatif = langit tambahan, y > 180 = jalan tambahan."""
    def __init__(s, im): s.__dict__["d"] = ImageDraw.Draw(im)
    def __setattr__(s, k, v): setattr(s.d, k, v)
    def g(s, P): return [(x, y+OFF) for x, y in P] if isinstance(P[0], tuple) else [v+OFF if i % 2 else v for i, v in enumerate(P)]
    def rectangle(s, P, **k): s.d.rectangle(s.g(P), **k)
    def ellipse(s, P, **k): s.d.ellipse(s.g(P), **k)
    def line(s, P, **k): s.d.line(s.g(P), **k)
    def point(s, P, **k): s.d.point(s.g(P), **k)
    def text(s, P, t, **k): s.d.text((P[0], P[1]+OFF), t, **k)
def L(): im = Image.new("RGBA", (W, TINGGI)); return im, Kuas(im)
def R(d, x, y, w, h, c): d.rectangle((x, y, x+w-1, y+h-1), fill=c)

def atap(d, cx, y, a, b, h, c=GENTENG, c2=GENTENG2):
    """Atap Jepang: melebar ke bawah, ujungnya terangkat."""
    for i in range(h):
        w = round(a+(b-a)*(i/(h-1))**1.7); R(d, cx-w, y+i, 2*w, 1, c)
        if i == 0: R(d, cx-w, y, 2*w, 1, c2)
    for s in (-1, 1):
        for k in range(4): d.point((cx+s*(b+k-1)-(s > 0), y+h-2-k//2), fill=c)
    R(d, cx-b, y+h-1, 2*b, 1, c2)
def lampion(d, cx, y, w, h, c=MERAH, hi="#cf6a5c"):
    for i in range(h):
        k = round(w/2*min(1, math.sin(math.pi*(i+1.2)/(h+1.4))**.45)); R(d, cx-k, y+i, 2*k, 1, c)
        R(d, cx-k+max(1, k//3), y+i, max(1, k//2), 1, hi)
        if h > 14 and i % 4 == 3: R(d, cx-k, y+i, 2*k, 1, MERAH2)
    R(d, cx-w//4, y-1, w//2, 2, GELAP); R(d, cx-w//4, y+h-1, w//2, 2, GELAP)
def pohon(d, cx, y, r, rnd, batang=True, gy=150):
    if batang: d.line((cx, y, cx-2, gy), fill=GELAP, width=4); d.line((cx, y+r//2, cx+r//2, y), fill=GELAP, width=2)
    B = [(cx+rnd.randint(-r, r), y+rnd.randint(-r//2, r//2), rnd.randint(r//3, r//2+1)) for _ in range(9)]
    for c, o in ((SAK, 0), (SAK2, -2), (SAK3, -4)):
        for x, yy, q in B:
            q2 = q+o
            if q2 > 0: d.ellipse((x-q2+o//2, yy-q2+o, x+q2+o//2, yy+q2+o), fill=c)

def langit():
    im, d = L(); C = ["#6d5c96", "#8b6aa1", "#ad78a4", "#d38a99", "#efa588", "#f9c48c", "#fcdca6"]; h = 22
    for i, c in enumerate(C): R(d, 0, i*h, W, H, c)
    mix = lambda a, b: "#"+"".join("%02x" % ((int(a[k:k+2], 16)+int(b[k:k+2], 16))//2) for k in (1, 3, 5))
    for i in range(1, 7): R(d, 0, i*h-3, W, 6, mix(C[i-1], C[i]))                            # pita peralihan
    T = ["#3a3168", "#463a76", "#534684", "#605191"]
    for i, c in enumerate(T): R(d, 0, -80+i*20, W, 20, c); i and R(d, 0, -82+i*20, W, 4, mix(T[i-1], c))
    R(d, 0, -3, W, 6, mix(T[-1], C[0])); rnd = random.Random(5)
    for _ in range(95):
        x, y = rnd.randrange(W), -80+int(rnd.random()**1.5*100); R(d, x, y, 1, 1, rnd.choice(("#b9a8d6", "#8f80bd", "#f3e3d0")))
        if rnd.random() < .1: d.point([(x-1, y), (x+1, y), (x, y-1), (x, y+1)], fill="#7d6fae")
    d.ellipse((58, 64, 104, 110), fill="#ffeec4")
    for x, y, w in ((24, -34, 76), (112, -14, 60), (196, -44, 90), (380, -24, 80), (520, -40, 70), (610, 10, 66)):
        R(d, x, y, w, 2, "#6f5c9c"); R(d, x+10, y-2, w//2, 2, "#8470ab"); R(d, x+w//3, y+2, w//2, 2, "#6f5c9c")
    for x, y, w in ((20, 30, 60), (150, 22, 80), (255, 52, 54), (118, 60, 40), (330, 34, 70)):
        R(d, x, y, w, 2, "#c98fae"); R(d, x+8, y-2, w//2, 2, "#e0a5b2"); R(d, x+w//3, y+2, w//2, 2, "#c98fae")
    return im
def jauh():
    im, d = L(); cx, top = 196, 58
    for y in range(top, 150):
        w = round(6+(y-top)*1.35+(y-top)**2*.012); R(d, cx-w, y, 2*w, 1, "#b184b0")
        if y < top+17:
            s = w-1-(3*((y//2) % 3) if y > top+8 else 0); R(d, cx-s, y, max(2, 2*s-(y-top)//2), 1, "#f1d3d2")
    rnd = random.Random(4); x = 0
    while x < W:
        w = rnd.randint(8, 20); h = rnd.randint(8, 30); R(d, x, 128-h, w, 60, "#a97cae" if rnd.random() < .5 else "#9f74a9"); x += w
    return im
def menara():
    im, d = L(); c, c2 = "#8d6ba0", "#a684b2"
    def rangka(cx, top, bot, bw, col, hi):
        for y in range(top, bot):
            u = (y-top)/(bot-top); w = max(1, round(1+bw*u**2)); R(d, cx-w, y, 2*w, 1, col); d.point((cx-w, y), fill=hi)
            if w > 3 and y % 6 < 3: R(d, cx-w+2, y, 2*w-4, 1, hi)
    rangka(100, 2, 140, 9, c, c2); R(d, 99, -36, 2, 40, c); R(d, 98, -14, 4, 18, c)                                     # Skytree
    for y, w in ((30, 7), (31, 8), (32, 8), (33, 7), (34, 5), (12, 4), (13, 5), (14, 4)): R(d, 100-w, y, 2*w, 1, c2)
    R(d, 93, 32, 14, 1, LAMPU); R(d, 96, 13, 8, 1, LAMPU)
    rangka(302, 40, 140, 17, "#b9626c", "#dd8c7c"); R(d, 301, 26, 2, 16, "#dd8c7c")               # Tokyo Tower
    R(d, 292, 88, 20, 5, "#f1d3c0"); R(d, 293, 90, 18, 1, "#b9626c"); R(d, 298, 62, 8, 3, "#f1d3c0")
    rnd = random.Random(11); x = 0
    while x < W:
        w = rnd.randint(14, 30); h = rnd.randint(14, 44); y = 138-h; b = rnd.choice(("#86659a", "#7d5f94", "#917099")); R(d, x, y, w, 60, b); R(d, x, y, w, 1, "#a684b2")
        if rnd.random() < .4: R(d, x+w//2, y-6, 1, 6, b)
        for wy in range(y+4, 138, 6):
            for wx in range(x+3, x+w-3, 5):
                if rnd.random() < .42: R(d, wx, wy, 2, 2, "#f3bd88" if rnd.random() < .7 else "#b58fb5")
        x += w
    return im
def pagoda():
    im, d = L(); cx = 146; y = 46
    rnd = random.Random(7)
    for x in range(-10, W, 45):
        R(d, x, 122, 44, 40, "#765477"); atap(d, x+22, 112, 15, 25, 11, "#57507d", "#7f78a5"); R(d, x+8, 127, 10, 9, "#f3bd88"); R(d, x+12, 127, 1, 9, "#765477"); R(d, x+26, 127, 10, 9, "#8c678a")
    R(d, cx-1, 26, 2, 20, "#c99a6a")
    for i in range(5): R(d, cx-2, 29+i*3, 4, 1, "#c99a6a")
    for k in range(5):
        b = 17+k*3; a = b-9; atap(d, cx, y, a-2 if k else 2, b, 7, "#57507d", "#7f78a5")
        R(d, cx-a, y+7, 2*a, 10, "#9b5a68"); R(d, cx-a, y+14, 2*a, 1, "#c98078")
        for x in range(cx-a+2, cx+a-2, 5): R(d, x, y+9, 2, 4, "#f3bd88")
        y += 17
    for x in (118, 216, 262, 352, 420, 505): pohon(d, x, 112, 15, rnd, True, 150)
    return im

def tulis(d, cx, y, teks, c, z=10):
    f = ImageFont.truetype(FONT, z); d.fontmode = "1"; d.text((cx-len(teks)*z//2, y), teks, font=f, fill=c)
# Benda yang bergoyang dipisah dari lapisan: [jenis, x, y (titik gantung)]. Cahaya: [x, y, jari-jari, jenis, kuat]; y memakai koordinat layar 0..320.
BENDA = {"jalan": [], "kuil": []}; CAHAYA = {"jalan": [], "kuil": []}
SEL = (20, 26); JENIS = ["merah", "kuning", "toko", "noren_teal", "noren_ungu", "jendela"]
def sprite(j):
    im = Image.new("RGBA", SEL); d = ImageDraw.Draw(im)
    if j in ("merah", "kuning"):
        lampion(d, 10, 1, 11, 13, *(("#c9503f", "#ef8a5c") if j == "merah" else ("#e3a24e", "#ffdf9c"))); R(d, 10, 14, 1, 3, KRIM)
    elif j == "toko": lampion(d, 10, 1, 9, 13)
    elif j == "jendela":
        R(d, 10, 0, 1, 3, "#33082a"); lampion(d, 10, 4, 11, 14, "#c9503f", "#f08a5c"); R(d, 8, 7, 5, 8, LAMPU); R(d, 9, 8, 1, 6, MERAH2); R(d, 11, 8, 1, 6, MERAH2); R(d, 10, 18, 1, 2, "#f0b64e"); R(d, 9, 20, 3, 4, "#c9503f")
    else: R(d, 4, 0, 12, 15, TEAL if j == "noren_teal" else "#8a4a66"); R(d, 15, 0, 1, 15, GELAP); R(d, 8, 5, 4, 4, KRIM)
    return im
def goyang(im, k):
    """Pangkal diam, ujung bergeser k piksel (-2..2)."""
    o = Image.new("RGBA", im.size); h = im.getbbox()[3]
    for y in range(h): r = im.crop((0, y, im.width, y+1)); o.paste(r, (round(k*(y/(h-1))**1.2), y))
    return o
def untai(d, adegan, ruas):
    """Tali lampion menggantung di antara tiang; ruas = (x awal, x akhir, lendutan)."""
    for a, z, turun in ruas:
        f = lambda x: -40+round(turun*math.sin(math.pi*(x-a)/(z-a))); n = round((z-a)/24)
        for x in range(a, z): d.point((x % W, f(x)), fill=GELAP)
        for i in range(n):
            x = round(a+(i+.5)*(z-a)/n); BENDA[adegan].append([("kuning", "merah")[i % 2], x % W, f(x)+1+OFF]); CAHAYA[adegan].append([x % W, f(x)+9+OFF, 20, "hangat", .5])
def tempel(o, cam, adegan="jalan"):
    """Gambar benda pada posisi diam, untuk gambar konsep."""
    for j, x, y in BENDA[adegan]:
        a = (x-cam+30) % W-30
        if a < o.width+20: o.alpha_composite(sprite(j), (a-10, y)) if a >= 10 else o.alpha_composite(sprite(j).crop((min(20, 10-a), 0, 20, 26)), (0, y))
    return o
def toko(d, x, w, noren, rnd, papan, nama):
    R(d, x, 84, w, 66, KAYU); atap(d, x+w//2, 68, w//2-8, w//2+4, 15)
    for i in range(x+4, x+w, 7): R(d, i, 74, 1, 7, GENTENG2)
    R(d, x+6, 86, w-12, 11, papan); R(d, x+6, 96, w-12, 1, GELAP)
    tulis(d, x+w//2, 86, nama, KRIM)
    R(d, x+6, 101, w-12, 49, "#e9ae7c"); R(d, x+6, 101, w-12, 3, "#c98a72")
    for i in range(x+6, x+w-6, 12): R(d, i, 101, 2, 49, KAYU2)
    for i in range(x+8, x+w-15, 13): BENDA["jalan"].append(["noren_teal" if noren == TEAL else "noren_ungu", i+6, 101+OFF])
    R(d, x+4, 134, w-8, 16, KAYU2); R(d, x+4, 134, w-8, 2, "#c4948c")
    for i in range(x+8, x+w-10, 7): R(d, i, 130, 5, 4, rnd.choice(("#c96f62", "#dba25f", "#6f9a8c", KRIM)))
    R(d, x+6, 100, w-12, 1, GELAP); CAHAYA["jalan"] += [[x+w//2, 122+OFF, 50, "hangat", .9], [x+w//2, 158+OFF, 52, "lantai", .8]]
    for i in (x+1, x+w-2): BENDA["jalan"].append(["toko", i, 97+OFF]); CAHAYA["jalan"].append([i, 104+OFF, 18, "merah", .5])
def gerbang(d, x, teks="雷門"):
    """Kaminarimon: dua pilar merah, atap besar, lampion raksasa."""
    w = 148; cx = x+w//2; atap(d, cx, 30, 44, 86, 20); R(d, cx-46, 27, 92, 4, GENTENG2); R(d, cx-46, 30, 92, 1, GELAP)
    for i in range(cx-76, cx+77, 8): R(d, i, 44, 1, 5, GENTENG2)
    R(d, cx-76, 50, 152, 4, MERAH2)
    for i in range(cx-74, cx+74, 7): R(d, i, 51, 3, 3, KRIM)
    R(d, cx-70, 54, 140, 11, MERAH); R(d, cx-70, 64, 140, 1, GELAP); R(d, cx-19, 50, 38, 15, GELAP); R(d, cx-17, 52, 34, 11, "#d6a65c"); tulis(d, cx, 52, "山龍金", GELAP)
    for s in (-1, 1):
        a = cx-68 if s < 0 else cx+32
        R(d, a, 65, 36, 85, "#8d4b56"); R(d, a+7, 72, 22, 62, GELAP)
        for i in range(a+9, a+29, 4): R(d, i, 72, 1, 62, "#b98a63")
        R(d, a+7, 132, 22, 2, "#d6a65c")
        for q in (a, a+29): R(d, q, 65, 7, 85, MERAH); R(d, q+1, 65, 2, 85, "#cf6a5c"); R(d, q-1, 145, 9, 5, GELAP)
    lampion(d, cx, 68, 42, 50, "#b9473f", "#d5624f"); R(d, cx-15, 66, 30, 4, "#d6a65c"); R(d, cx-15, 115, 30, 4, "#d6a65c")
    z = 20 if len(teks) == 2 else 11; f = ImageFont.truetype(FONT, z); d.fontmode = "1"
    for i, k in enumerate(teks): d.text((cx-z//2, 72+i*(z+1)-(len(teks) > 2)*2), k, font=f, fill="#2b1a38")
def lantai(d, rnd):
    R(d, 0, 150, W, 30, "#a58b9f"); R(d, 0, 150, W, 1, "#c9aeb0"); R(d, 0, 151, W, 1, "#836c8c")
    for j, (y, h) in enumerate(((152, 6), (158, 9), (167, 13))):
        R(d, 0, y+h-1, W, 1, "#836c8c")
        for x in range(j*18 % 36, W, 36): R(d, x, y, 1, h, "#836c8c"); R(d, x+1, y, 34, 1, "#b79dab")
    for j, (y, h, p, c, hi) in enumerate(((180, 16, 48, "#9a8097", "#ab90a4"), (196, 20, 60, "#8d738d", "#9e839a"), (216, 24, 72, "#7e6682", "#8f768f"))):
        R(d, 0, y, W, h, c); R(d, 0, y+h-1, W, 1, "#6a5474")                                  # lempeng makin besar ke arah pemain
        for x in range(j*24 % p, W, p): R(d, x, y, 1, h, "#6a5474"); R(d, x+1, y, p-1, 1, hi)
    for _ in range(130): R(d, rnd.randrange(W), rnd.randrange(153, 238), 2, 1, SAK3)
def jalan():
    im, d = L(); rnd = random.Random(3)
    for y0 in (33, 43):
        for x in range(W): d.point((x, y0+round(16*math.sin(math.pi*((x-400) % 240)/240))), fill=GELAP)
    untai(d, "jalan", ((160, 400, 26), (400, 640, 26), (640, 880, 26)))
    CAHAYA["jalan"] += [[250, 93+OFF, 46, "merah", .9], [250, 160+OFF, 50, "lantai", .6], [365, 122+OFF, 30, "dingin", .8], [365, 157+OFF, 32, "lantai_dingin", .7]]
    for q in (160, 400, 640): R(d, q-2, -44, 4, 194, GELAP); R(d, q-3, -46, 6, 3, GENTENG2); R(d, q-14, 34, 28, 2, GELAP); R(d, q-10, 44, 20, 2, GELAP); R(d, q+2, 50, 7, 11, GELAP)
    for x in range(0, W, 12): R(d, x, 128, 3, 22, KAYU2)                                        # pagar di celah
    R(d, 0, 131, W, 3, KAYU); R(d, 0, 141, W, 3, KAYU)
    pohon(d, 92, 108, 11, rnd); pohon(d, 548, 98, 20, rnd); pohon(d, 690, 104, 13, rnd)
    toko(d, 4, 74, TEAL, rnd, "#5d4468", "おみやげ"); gerbang(d, 176); toko(d, 420, 86, "#8a4a66", rnd, TEAL, "らーめん"); toko(d, 586, 78, TEAL, rnd, "#5d4468", "だんご")
    for x, c in ((346, "#5f8f9b"), (366, "#c9786a")):                                             # mesin minuman
        R(d, x, 106, 19, 44, GELAP); R(d, x+1, 107, 17, 42, c); R(d, x+3, 110, 13, 19, KRIM)
        for j in range(3):
            for i in range(4): R(d, x+4+i*3, 111+j*6, 2, 4, rnd.choice(("#b9473f", TEAL, "#dba25f", "#6f9a8c")))
        R(d, x+3, 139, 13, 5, GELAP); R(d, x+12, 132, 4, 4, LAMPU)
    lantai(d, rnd)
    return im
def lentera_batu(d, x):
    c, hi, lo = "#8d7f9c", "#b3a3b8", "#665a7c"
    R(d, x-9, 144, 19, 6, lo); R(d, x-7, 141, 15, 4, c); R(d, x-3, 120, 7, 22, c); R(d, x-3, 120, 2, 22, hi); R(d, x-7, 117, 15, 4, c); R(d, x-7, 117, 15, 1, hi)
    R(d, x-5, 107, 11, 10, lo); R(d, x-3, 109, 7, 7, LAMPU); R(d, x, 109, 1, 7, lo); atap(d, x, 99, 3, 10, 8, lo, hi); R(d, x-1, 95, 3, 5, c)
def kuil():
    """Halaman kuil Senso-ji: sisi dalam gerbang, aula utama, dan tempat dupa."""
    im, d = L(); rnd = random.Random(21)
    for x in range(0, W, 12): R(d, x+2, 134, 8, 16, "#a9605f"); R(d, x, 130, 2, 20, MERAH2)
    R(d, 0, 129, W, 3, GENTENG); R(d, 0, 129, W, 1, GENTENG2); R(d, 0, 146, W, 4, KAYU)
    pohon(d, 196, 102, 15, rnd); pohon(d, 528, 98, 18, rnd); pohon(d, 672, 100, 19, rnd)
    untai(d, "kuil", ((194, 526, 32), (526, 724, 22), (724, 914, 22)))
    for q in (194, 526, 4): R(d, q-2, -44, 4, 194, GELAP); R(d, q-3, -46, 6, 3, GENTENG2)
    CAHAYA["kuil"] += [[94, 93+OFF, 46, "merah", .9], [94, 160+OFF, 50, "lantai", .6], [360, 118+OFF, 62, "hangat", 1], [360, 160+OFF, 80, "lantai", 1], [580, 114+OFF, 20, "merah", .6]]
    for q in (212, 508, 640): CAHAYA["kuil"] += [[q, 112+OFF, 30, "hangat", .8], [q, 157+OFF, 30, "lantai", .6]]
    gerbang(d, 20, "風雷神門")                                                       # sisi belakang lampion memang bertulisan ini
    cx = 360; R(d, cx-112, 62, 224, 76, "#8d4b56")                                 # aula utama
    R(d, cx-108, 88, 216, 50, GELAP)
    for x in range(cx-106, cx+100, 12): R(d, x, 92, 9, 42, "#c98a5e"); R(d, x+4, 92, 1, 42, GELAP); R(d, x, 105, 9, 1, GELAP); R(d, x, 118, 9, 1, GELAP)
    R(d, cx-34, 88, 68, 50, "#4a2340"); R(d, cx-28, 94, 56, 44, "#d99a5c"); R(d, cx-20, 100, 40, 38, LAMPU); R(d, cx-3, 108, 6, 16, "#a8703f"); R(d, cx-6, 122, 12, 4, "#a8703f")
    for x in (-112, -74, -38, 31, 67, 105): R(d, cx+x, 70, 7, 68, MERAH); R(d, cx+x+1, 70, 2, 68, "#cf6a5c")
    R(d, cx-118, 70, 236, 8, MERAH); R(d, cx-118, 77, 236, 1, GELAP)
    for x in range(cx-114, cx+112, 8): R(d, x, 72, 4, 3, "#d6a65c")
    atap(d, cx, 20, 62, 138, 46); R(d, cx-64, 16, 128, 5, GENTENG2); R(d, cx-64, 20, 128, 1, GELAP)
    for x in range(cx-120, cx+121, 8): R(d, x, 54, 1, 10, GENTENG2)
    atap(d, cx, 48, 6, 46, 20, GENTENG, "#8f8ab5"); R(d, cx-3, 54, 6, 6, "#d6a65c")     # atap depan
    R(d, cx-122, 66, 244, 4, MERAH2)
    for x in range(cx-120, cx+120, 7): R(d, x, 67, 3, 2, KRIM)
    lampion(d, cx, 72, 30, 36, "#b9473f", "#d5624f"); f = ImageFont.truetype(FONT, 10); d.fontmode = "1"
    for i, k in enumerate("志ん橋"): d.text((cx-5, 75+i*10), k, font=f, fill="#2b1a38")
    for i in range(4): R(d, cx-60-i*5, 138+i*3, 120+i*10, 3, "#b3a3b8"); R(d, cx-60-i*5, 140+i*3, 120+i*10, 1, "#836c8c")
    for s in (-1, 1): a = cx-118 if s < 0 else cx+62; R(d, a, 138, 56, 12, "#8d7f9c"); R(d, a, 138, 56, 1, "#b3a3b8")
    for x in (212, 508, 640): lentera_batu(d, x)
    x = 580; R(d, x-17, 142, 35, 8, "#665a7c"); R(d, x-17, 142, 35, 1, "#b3a3b8")          # tempat dupa
    for q in (x-11, x+8): R(d, q, 134, 4, 8, "#7a5a3c")
    for j in range(14): k = round(17-(j/13)**3*7); R(d, x-k, 122+j, 2*k+1, 1, "#a8703f")
    R(d, x-19, 120, 39, 3, "#d6a65c"); R(d, x-12, 126, 24, 1, "#d6a65c"); R(d, x-3, 128, 6, 4, "#d6a65c")
    for q in range(x-11, x+12, 4): R(d, q, 114, 1, 6, MERAH2); R(d, q, 113, 1, 1, LAMPU)
    lantai(d, rnd); return im
def depan():
    im, d = L(); c = "#33264b"
    for x0 in (-60, 300, 660):
        for i in range(110):
            y = round(-76+10*math.sin(i/30)); R(d, x0+i, y, 1, 4-(i > 60)-(i > 90), c)
        rnd = random.Random(x0 % W)
        B = [(x0+rnd.randint(10, 112), rnd.randint(-79, -60), rnd.randint(3, 6)) for _ in range(24)]
        for col, o in (("#6f4474", 0), ("#8f5686", 1), ("#b0709a", 3)):
            for x, y, q in B:
                if q-o > 0: d.ellipse((x-q+o-o//2, y-q, x+q-o-o//2, y+q-2*o), fill=col)
    return im
LAPIS = [("Langit dan matahari", 0, langit), ("Gunung Fuji dan kota jauh", .08, jauh), ("Skytree dan Tokyo Tower", .2, menara), ("Pagoda, atap rumah, sakura", .45, pagoda), ("Gerbang, toko, jalan", 1, jalan), ("Ranting depan", 1.25, depan)]

def main():
    for k in BENDA: BENDA[k].clear(); CAHAYA[k].clear()
    OUT.mkdir(parents=True, exist_ok=True); M = []
    for i, (n, p, f) in enumerate(LAPIS):
        im = f(); im.save(OUT/f"lapis_{i}.png", optimize=True); M.append({"file": f"lapis_{i}.png", "name": n, "speed": p, "front": p > 1})
    M[4]["scene"] = "jalan"; kuil().save(OUT/"lapis_4_kuil.png", optimize=True)
    M.insert(5, {"file": "lapis_4_kuil.png", "name": "Halaman kuil", "speed": 1, "front": False, "scene": "kuil"})
    s = Image.new("RGBA", (SEL[0]*5, SEL[1]*len(JENIS)))                                       # kolom = goyangan -2..2
    for r, j in enumerate(JENIS):
        for k in range(5): s.paste(goyang(sprite(j), k-2), (k*SEL[0], r*SEL[1]))
    s.save(OUT/"benda.png", optimize=True)
    (OUT/"asakusa.json").write_text(json.dumps({"tile": {"w": W, "h": TINGGI}, "props": {"file": "benda.png", "w": SEL[0], "h": SEL[1], "kinds": JENIS}, "objects": BENDA, "lights": CAHAYA, "off": OFF, "ground_y": 160+OFF, "layers": M}, indent=1)+"\n")
if __name__ == "__main__": main()
