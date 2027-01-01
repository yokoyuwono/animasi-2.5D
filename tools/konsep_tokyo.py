"""Konsep latar paralaks Asakusa senja. Tampilan 320x180, garis tanah y=160, Raka 64x64."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT/"concepts/tokyo_asakusa"
W, H, VW = 720, 180, 320
GELAP, KAYU, KAYU2, MERAH, MERAH2, GENTENG, GENTENG2 = "#3b2c52", "#7d566c", "#9c6f7b", "#a8504f", "#7d3d4c", "#4f4a74", "#6c6793"
TEAL, KRIM, LAMPU, SAK, SAK2, SAK3 = "#4a7c88", "#f3d9b8", "#ffd58a", "#c77f9f", "#e3a0b3", "#f5c4c6"
def L(): im = Image.new("RGBA", (W, H)); return im, ImageDraw.Draw(im)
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
    d.ellipse((58, 64, 104, 110), fill="#ffeec4")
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
    rangka(100, 30, 140, 8, c, c2); R(d, 99, 8, 2, 24, c)                                     # Skytree
    for y, w in ((46, 7), (47, 8), (48, 8), (49, 7), (50, 5), (34, 4), (35, 5), (36, 4)): R(d, 100-w, y, 2*w, 1, c2)
    R(d, 93, 48, 14, 1, LAMPU); R(d, 96, 35, 8, 1, LAMPU)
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
    im, d = L(); cx = 146; y = 46; R(d, cx-1, 26, 2, 20, "#c99a6a")
    for i in range(5): R(d, cx-2, 29+i*3, 4, 1, "#c99a6a")
    for k in range(5):
        b = 17+k*3; a = b-9; atap(d, cx, y, a-2 if k else 2, b, 7, "#57507d", "#7f78a5")
        R(d, cx-a, y+7, 2*a, 10, "#9b5a68"); R(d, cx-a, y+14, 2*a, 1, "#c98078")
        for x in range(cx-a+2, cx+a-2, 5): R(d, x, y+9, 2, 4, "#f3bd88")
        y += 17
    rnd = random.Random(7)
    for x in range(-10, W, 46):
        if abs(x-cx) < 20: continue
        R(d, x, 122, 44, 40, "#765477"); atap(d, x+22, 112, 15, 25, 11, "#57507d", "#7f78a5"); R(d, x+8, 127, 10, 9, "#f3bd88"); R(d, x+12, 127, 1, 9, "#765477"); R(d, x+26, 127, 10, 9, "#8c678a")
    for x in (118, 216, 262, 352, 420, 505): pohon(d, x, 112, 15, rnd, True, 150)
    return im

def toko(d, x, w, noren, rnd, papan):
    R(d, x, 84, w, 66, KAYU); atap(d, x+w//2, 68, w//2-8, w//2+4, 15)
    for i in range(x+4, x+w, 7): R(d, i, 74, 1, 7, GENTENG2)
    R(d, x+6, 86, w-12, 11, papan); R(d, x+6, 96, w-12, 1, GELAP)
    for i in range(x+12, x+w-14, 9): R(d, i, 89, 5, 1, KRIM); R(d, i+2, 88, 1, 6, KRIM); R(d, i, 92, 5, 1, KRIM)
    R(d, x+6, 101, w-12, 49, "#e9ae7c"); R(d, x+6, 101, w-12, 3, "#c98a72")
    for i in range(x+6, x+w-6, 12): R(d, i, 101, 2, 49, KAYU2)
    for i in range(x+8, x+w-15, 13): R(d, i, 101, 12, 15, noren); R(d, i+11, 101, 1, 15, GELAP); R(d, i+4, 106, 4, 4, KRIM)
    R(d, x+4, 134, w-8, 16, KAYU2); R(d, x+4, 134, w-8, 2, "#c4948c")
    for i in range(x+8, x+w-10, 7): R(d, i, 130, 5, 4, rnd.choice(("#c96f62", "#dba25f", "#6f9a8c", KRIM)))
    for i in (x+1, x+w-2): lampion(d, i, 98, 9, 13)
def gerbang(d, x):
    """Kaminarimon: dua pilar merah, atap besar, lampion raksasa."""
    w = 148; cx = x+w//2; atap(d, cx, 30, 44, 86, 20); R(d, cx-46, 27, 92, 4, GENTENG2); R(d, cx-46, 30, 92, 1, GELAP)
    for i in range(cx-76, cx+77, 8): R(d, i, 44, 1, 5, GENTENG2)
    R(d, cx-76, 50, 152, 4, MERAH2)
    for i in range(cx-74, cx+74, 7): R(d, i, 51, 3, 3, KRIM)
    R(d, cx-70, 54, 140, 11, MERAH); R(d, cx-70, 64, 140, 1, GELAP); R(d, cx-15, 52, 30, 12, GELAP); R(d, cx-13, 54, 26, 8, "#d6a65c")
    for i in range(3): R(d, cx-10+i*8, 56, 5, 1, GELAP); R(d, cx-8+i*8, 55, 1, 6, GELAP); R(d, cx-10+i*8, 59, 5, 1, GELAP)
    for s in (-1, 1):
        a = cx-68 if s < 0 else cx+32
        R(d, a, 65, 36, 85, "#8d4b56"); R(d, a+7, 72, 22, 62, GELAP)
        for i in range(a+9, a+29, 4): R(d, i, 72, 1, 62, "#b98a63")
        R(d, a+7, 132, 22, 2, "#d6a65c")
        for q in (a, a+29): R(d, q, 65, 7, 85, MERAH); R(d, q+1, 65, 2, 85, "#cf6a5c"); R(d, q-1, 145, 9, 5, GELAP)
    lampion(d, cx, 68, 42, 50, "#b9473f", "#d5624f"); R(d, cx-15, 66, 30, 4, "#d6a65c"); R(d, cx-15, 115, 30, 4, "#d6a65c")
    f = ImageFont.truetype("/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf", 20); d.fontmode = "1"
    for i, k in enumerate("雷門"): d.text((cx-10, 72+i*21), k, font=f, fill="#2b1a38")
def jalan():
    im, d = L(); rnd = random.Random(3)
    for x in range(0, W, 12): R(d, x, 128, 3, 22, KAYU2)                                        # pagar di celah
    R(d, 0, 131, W, 3, KAYU); R(d, 0, 141, W, 3, KAYU)
    pohon(d, 92, 108, 11, rnd); pohon(d, 548, 98, 20, rnd); pohon(d, 690, 100, 18, rnd)
    toko(d, 4, 74, TEAL, rnd, "#5d4468"); gerbang(d, 176); toko(d, 420, 86, "#8a4a66", rnd, TEAL); toko(d, 586, 78, TEAL, rnd, "#5d4468")
    for x, c in ((346, "#5f8f9b"), (366, "#c9786a")):                                             # mesin minuman
        R(d, x, 106, 19, 44, GELAP); R(d, x+1, 107, 17, 42, c); R(d, x+3, 110, 13, 19, KRIM)
        for j in range(3):
            for i in range(4): R(d, x+4+i*3, 111+j*6, 2, 4, rnd.choice(("#b9473f", TEAL, "#dba25f", "#6f9a8c")))
        R(d, x+3, 139, 13, 5, GELAP); R(d, x+12, 132, 4, 4, LAMPU)
    R(d, 398, 24, 4, 126, GELAP); R(d, 386, 34, 28, 2, GELAP); R(d, 390, 44, 20, 2, GELAP); R(d, 402, 50, 7, 11, GELAP)
    for y0 in (33, 43):                                                                        # kabel listrik
        for x in range(402, W): d.point((x, y0+round(14*math.sin(math.pi*((x-402) % 190)/190))), fill=GELAP)
    R(d, 0, 150, W, 30, "#a58b9f"); R(d, 0, 150, W, 1, "#c9aeb0"); R(d, 0, 151, W, 1, "#836c8c")
    for j, (y, h) in enumerate(((152, 6), (158, 9), (167, 13))):
        R(d, 0, y+h-1, W, 1, "#836c8c")
        for x in range(-(j*17) % 34, W, 34): R(d, x, y, 1, h, "#836c8c"); R(d, x+1, y, 32, 1, "#b79dab")
    for _ in range(70): R(d, rnd.randrange(W), rnd.randrange(153, 179), 2, 1, SAK3)
    return im
def depan():
    im, d = L(); c = "#33264b"
    for x0 in (-40, 300, 640):
        for i in range(110):
            y = round(4+10*math.sin(i/30)); R(d, x0+i, y, 1, 4-(i > 60)-(i > 90), c)
        rnd = random.Random(x0)
        B = [(x0+rnd.randint(10, 112), rnd.randint(1, 19), rnd.randint(3, 6)) for _ in range(24)]
        for col, o in (("#6f4474", 0), ("#8f5686", 1), ("#b0709a", 3)):
            for x, y, q in B:
                if q-o > 0: d.ellipse((x-q+o-o//2, y-q, x+q-o-o//2, y+q-2*o), fill=col)
    return im
LAPIS = [("Langit dan matahari", 0, langit), ("Gunung Fuji dan kota jauh", .08, jauh), ("Skytree dan Tokyo Tower", .2, menara), ("Pagoda, atap rumah, sakura", .45, pagoda), ("Gerbang, toko, jalan", 1, jalan), ("Ranting depan", 1.25, depan)]

def main():
    OUT.mkdir(parents=True, exist_ok=True); A = [(n, p, f()) for n, p, f in LAPIS]
    sheet = Image.open(ROOT/"assets/characters/raka_chibi/raka_chibi_sheet.png")
    for i, (n, p, im) in enumerate(A): im.save(OUT/f"lapis_{i}.png")
    def lihat(cam, fr=(0, 0), sx=128):
        o = Image.new("RGBA", (VW, H))
        for i, (_, p, im) in enumerate(A):
            if i == 5:
                ImageDraw.Draw(o).ellipse((sx-15, 157, sx+14, 163), fill="#6d587c")
                o.alpha_composite(sheet.crop((fr[1]*64, fr[0]*64, fr[1]*64+64, fr[0]*64+64)), (sx-34, 97))
            x = round(p*cam); o.alpha_composite(im.crop((x, 0, x+VW, H)))
        return o.convert("RGB")
    a, b = lihat(0), lihat(300, (1, 3)); a.resize((1280, 720), 0).save(OUT/"konsep_a.png"); b.resize((1280, 720), 0).save(OUT/"konsep_b.png")
    F = [lihat(round(i*3), (1, i % 6)).resize((640, 360), 0) for i in range(100)]                   # 36 px/detik, sama dengan jalan
    pal = Image.new("RGB", (640, 720)); pal.paste(F[0]); pal.paste(F[-1], (0, 360)); pal = pal.quantize(128)
    F = [f.quantize(palette=pal, dither=0) for f in F]; F[0].save(OUT/"konsep_gerak.gif", save_all=True, append_images=F[1:], duration=80, loop=0)
if __name__ == "__main__": main()
