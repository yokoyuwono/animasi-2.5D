"""Latar, benda dan efek kisah Senso-ji. Lapisan 320x360; layar 180x320 berada di tengah (70, 20) sehingga kamera
punya ruang 70 px ke samping dan 20 px ke atas-bawah. Garis tanah y=260. Masa lalu = emas gulungan lukisan."""
import json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from build_asakusa import FONT, atap, lampion, GENTENG, GENTENG2, MERAH, MERAH2, GELAP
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
# ---------- alat lukis ----------
_Y, _X = np.mgrid[0:H, 0:W].astype(float)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16-.47
def acak(s, h=H, w=W, q=3):
    """Derau halus -1..1, butir kira-kira q piksel."""
    g = np.random.default_rng(s).uniform(-1, 1, (h//q+3, w//q+3)); y, x = np.mgrid[0:h, 0:w]/q; i, j = y.astype(int), x.astype(int); a, b = y-i, x-j
    return g[i, j]*(1-a)*(1-b)+g[i+1, j]*a*(1-b)+g[i, j+1]*(1-a)*b+g[i+1, j+1]*a*b
def gumpal(im, B, ramp, s=0, kasar=.35, cahaya=(-.5, -.72, .48), bit=.55, q=2):
    """Gumpalan berisi (daun, asap, batu): tiap (x, y, rx, ry) diberi cahaya seperti bola, lalu dibulatkan ke anak tangga warna ramp (gelap ke terang)."""
    w, h = im.size; Y, X = np.mgrid[0:h, 0:w].astype(float); n = acak(s, h, w, q)*kasar; Z = np.full((h, w), -1e9); T_ = np.zeros((h, w))
    for x, y, rx, ry in B:
        u, v = (X-x)/rx, (Y-y)/ry; d = u*u+v*v+n; z = np.sqrt(np.clip(1-d, 0, 1)); k = (d < 1) & (z*min(rx, ry)+y*.15 > Z); Z[k] = (z*min(rx, ry)+y*.15)[k]; T_[k] = (u*cahaya[0]+v*cahaya[1]+z*cahaya[2])[k]
    m = Z > -1e8; by = np.tile(BAYER, (h//4+1, w//4+1))[:h, :w]; i = np.clip(((T_+.45)/1.35*len(ramp)+by*bit+n*.9).astype(int), 0, len(ramp)-1)
    a = np.array([K(c) for c in ramp], np.uint8)[i]; a[~m] = 0; im.alpha_composite(Image.fromarray(a, "RGBA"))
def sinar(im, cx, cy, R0, C, s=0):
    """Cahaya membulat dengan tepi dither; C = warna dari luar ke dalam, hanya menimpa piksel yang sudah ada."""
    a = np.array(im); d = np.hypot(_X-cx, (_Y-cy))/R0+np.tile(BAYER, (H//4+1, W//4+1))[:H, :W]*.09; n = len(C)
    for i, c in enumerate(C): a[(d < 1-i/n) & (a[..., 3] > 0)] = K(c)
    im.paste(Image.fromarray(a, "RGBA"))
def tangga(C, n=5):
    """Ramp 5 warna dari 3 warna."""
    return [mix(C[0], "#1a1030", .45), C[0], mix(C[0], C[1], .6), C[1], mix(C[1], C[2], .6), C[2], mix(C[2], "#fbe8b0", .35)]
def pinus(w, h, C=("#1f4448", "#2f6a5c", "#6a9a68"), batang="#5a3b3c", s=1):
    im, d = L(w, h); r = random.Random(s); cx = w/2; f = lambda y: cx+w*.09*math.sin(y/h*5+s)+w*.05*math.sin(y/h*11+s)
    for y in range(round(h*.14), h):
        k = 1+w*.055*(y/h)**2+(max(0, y-h+5)*.6); x = f(y)
        for i in range(round(x-k), round(x+k)+1): u = (i-x)/max(1, k); d.point((i, y), fill=mix(batang, "#1f1226", .45) if u > .45 or (y*3+i*5) % 11 == 0 else mix(batang, "#d6a070", .45) if u < -.35 and (y+i) % 5 else batang)
    for i, u in enumerate((.74, .6, .46, .33, .2, .1)):
        y = h*u; q = w*(.15+.3*u); sis = (-1)**(i+s); x = min(w-q*.8, max(q*.8, f(y)+sis*w*.14*(u > .15))); z = max(3, h*.05); d.line((f(y+z*1.6), y+z*1.6, x, y), fill=batang, width=max(1, w//36))
        gumpal(im, [(x+j*q*.42, y+abs(j)*z*.28+r.uniform(-1, 1), q*.45, z*(1.25-.18*abs(j))) for j in (-2, 2, -1, 1, 0)], tangga(C), s*7+i, .5)
    return im
def rumpun(d, x, y, h, r, C):
    """Rumpun rumput: helai mekar dari satu pangkal, yang depan lebih terang."""
    n = max(5, h//2+2)
    for i in range(n):
        u = (i*2.0/(n-1)-1)*(.9 if i % 2 else .6); t = h*(1-.45*abs(u))*r.uniform(.8, 1.1); c = C[min(len(C)-1, i*len(C)//n)]
        P = [(round(x+u*h*.25*k/4+u*h*.65*(k/4)**2), round(y-t*k/4)) for k in range(5)]; d.line(P, fill=c); h > 9 and d.line([(a+1, b) for a, b in P[:3]], fill=c)
def alang(d, x, y, n, t, r, C, bulir=True):
    for i in range(n):
        a = x+r.randint(-20, 20); h = r.randint(round(t*.55), t); m = r.randint(-10, 10); c = C[i*len(C)//n]; P = [(round(a+m*(k/8)**2), round(y-h*k/8)) for k in range(9)]
        d.line(P, fill=c); t > 30 and d.line([(p+1, q) for p, q in P[:6]], fill=mix(c, "#1a2a38", .35)); j = r.randint(3, 5); px, py = P[j]; s = r.choice((-1, 1)); d.line((px, py, px+s*t//9, py-t//10, px+s*t//5, py-t//14), fill=c)
        if bulir and i % 3 == 0:
            px, py = P[-1]; s = 1 if m >= 0 else -1
            for k in range(max(3, t//7)): R(d, px+s*(k//3), py+k, 2, 1, ("#f3cf88", "#d9a056", "#b97a44")[(k+i) % 3])
def semak(im, y, naik, rx, ry, ramp, s, x0=-6, x1=W+8, kasar=.55, celah=None):
    """Rimbun tak beraturan: dua baris gumpalan acak, yang belakang lebih tinggi. naik(x) = lengkung garis atas."""
    r = random.Random(s); B = []
    for baris in (1, 0):
        x = x0
        while x < x1:
            q = r.uniform(.65, 1.25)
            if not (celah and celah[0] < x < celah[1]): B.append((x, y+naik(x)-baris*ry*.75+r.uniform(-.3, .3)*ry, rx*q, ry*q*r.uniform(.8, 1.1)))
            x += rx*r.uniform(.7, 1.25)
    gumpal(im, B, ramp, s, kasar, (-.3, -.85, .4))
def batu(im, x, y, q, C, s=0): gumpal(im, [(x-q*.45, y-q*.3, q*.6, q*.42), (x+q*.4, y-q*.25, q*.65, q*.36), (x, y-q*.45, q*.7, q*.55)], C, s, .22, q=3)
def gubuk(d, x, y, w, h, redup=0.0, s=1):
    """Gubuk jerami: atap bertingkat berserat, dinding kayu, pintu berlampu. (x, y) = tengah alas."""
    m = lambda c: mix(c, "#d9a987", redup); dh = round(h*.46); r = random.Random(s*9+w); a = x-w//2+max(3, w//10); z = x+w//2-max(3, w//10)
    for i in range(a, z): k = (i-a) % max(4, w//14); R(d, i, y-dh, 1, dh, m("#4f2f36" if k == 0 else "#a06a4c" if k == 1 else "#7d4f42"))
    R(d, a, y-dh, z-a, 3, m("#4a2c38")); R(d, a, y-3, z-a, 3, m("#5f3b3c")); pw = max(3, w//9); R(d, x-pw, y-dh+3, pw*2, dh-3, m("#2e1c30")); R(d, x-pw+1, y-dh+4, pw*2-2, dh-4, m("#f0a850")); R(d, x-pw+1, y-dh+4, pw*2-2, max(2, dh//3), m("#8a5a3c"))
    th = h-dh+4; serat = [r.random() for _ in range(W+200)]; tk = max(3, round(th/5))
    for i in range(th):
        t = i//tk; k = round(w*.15+(w*.6-w*.15)*(min(th-1, (t+.55+(i % tk)/tk*.5)*tk)/th)**.9)
        for j in range(-k, k+1):
            if i % tk == tk-1 and serat[(j+i*7) % 300] < .3 and i < th-1: continue
            u = j/max(1, k); v = serat[(j*3+t*37) % 300]; c = "#8a5f3a" if i % tk == 0 and t else "#e0b56c" if u < -.25 and v > .45 else "#a87842" if u > .45 or v < .22 else "#c9985a"; d.point((x+j, y-h+i), fill=m(c))
    q = round(w*.19); R(d, x-q, y-h-3, 2*q, 5, m("#6b4634")); R(d, x-q, y-h-3, 2*q, 1, m("#b58a58")); [R(d, x-q+i, y-h-3, 1, 5, m("#3f2833")) for i in range(2, 2*q, max(4, w//12))]
    for i in range(-1, 2): d.line((x+i*q*.7-3, y-h-max(5, h//9), x+i*q*.7+3, y-h+1), fill=m("#6b4634")); d.line((x+i*q*.7+3, y-h-max(5, h//9), x+i*q*.7-3, y-h+1), fill=m("#8f6044"))
def kasumi(d, x, y, w, c="#f9e3b0", c2="#dca860", n=3):
    """Awan emas gulungan lukisan: lapis bertumpuk, garis tepi emas, bintik serbuk emas."""
    r = random.Random(x*7+y); hi, sh = mix(c, "#fffbe8", .55), mix(c, c2, .35); S_ = [(x+(i*41) % 53-i*9, y+i*8, w-(i*37) % 61) for i in range(n)]
    for a, yy, b in S_: d.rounded_rectangle((a, yy, a+b, yy+10), 5, fill=c2)
    for a, yy, b in S_: d.rounded_rectangle((a+1, yy, a+b-1, yy+8), 4, fill=c); R(d, a+6, yy, b-12, 1, hi); R(d, a+b//2, yy+7, b//2-7, 1, sh)
    for _ in range(w//16): a, yy, b = r.choice(S_); R(d, a+r.randint(6, max(7, b-6)), yy+r.randint(2, 7), 1+(r.random() < .3), 1, c2)
def papan(d, x0, y0, x1, y1, C, r, tegak=True, lebar=20):
    """Papan kayu berserat: C = (celah, gelap, dasar, terang)."""
    for i, a in enumerate(range(x0, x1, lebar) if tegak else range(y0, y1, lebar)):
        b = min(a+lebar, x1 if tegak else y1)-1; v = mix(C[2], C[1], .25*(i*7 % 3)/2)
        box = lambda p, q, u, v_, c: R(d, p, u, q-p, v_-u, c) if tegak else R(d, u, p, v_-u, q-p, c)
        s0, s1 = (y0, y1) if tegak else (x0, x1); box(a, b+1, s0, s1, v); box(b, b+1, s0, s1, C[0]); box(a, a+1, s0, s1, mix(v, C[3], .6))
        for _ in range((s1-s0)*lebar//420+1): p = r.randint(a+3, max(a+3, b-3)); u = r.randint(s0, s1); box(p, p+1, u, min(s1, u+r.randint(10, 46)), r.choice((C[1], C[1], mix(v, C[3], .4))))
        if i % 3 == 1 and lebar > 9:
            p, u = (a+b)//2, r.randint(s0+8, max(s0+9, s1-10)); e = (p-2, u-3, p+2, u+3) if tegak else (u-4, p-1, u+4, p+2); d.ellipse(e, outline=C[1]); d.point((p, u) if tegak else (u, p), fill=C[0])

# ---------- latar ----------
def sungai():
    a, d = L(); pita(d, 0, 200, ["#6f6596", "#947aa0", "#bb8a98", "#dd9f88", "#f2bd88", "#fad59a", "#fde8b8"]); sinar(a, 204, 148, 92, ["#eeb68a", "#f6c890", "#fbd89c", "#fde4ac"]); d.ellipse((181, 125, 227, 171), fill="#fff0c4"); d.ellipse((185, 129, 223, 167), fill="#fffbe8")
    kasumi(d, -20, 42, 170); kasumi(d, 196, 74, 170, n=2); kasumi(d, 60, 104, 60, "#f6cfa0", "#d99a7a", 1)
    b, d = L(); T2 = [(round(x), round(164-34*max(0, 1-abs(x-112)/58)**1.25-30*max(0, 1-abs(x-152)/44)**1.2-4*math.sin(x*.05))) for x in range(W)]     # Gunung Tsukuba, dua puncak
    n = acak(4, q=4)
    for x, t in T2:
        for y in range(t, 200): d.point((x, y), fill="#b28a9a" if n[y, x]+(x-112 if x < 130 else x-146)/26 > .5 else "#c69c9e" if y-t > 2 else "#e6b8a4")
    for i in range(0, W, 46): d.rounded_rectangle((i-14, 168+i % 3*5, i+44, 175+i % 3*5), 4, fill=("#eebf9c", "#f3cda4")[i % 2])
    semak(b, 192, lambda x: -5*math.sin(x*.045), 8, 7, ["#7f6f8c", "#8f8094", "#a3959a", "#b8aa9e"], 3)
    c, d = L(); r = random.Random(6); semak(c, 194, lambda x: 0, 7, 6, ["#3f5f62", "#4f7668", "#6a8f72", "#94aa7c", "#c4be88"], 5, celah=(74, 150))
    R(d, 0, 197, W, 6, "#7f8a5c"); R(d, 0, 197, W, 1, "#b8b478"); R(d, 0, 202, W, 2, "#4f5f50")
    for x, h, s in ((16, 58, 1), (40, 42, 2), (252, 62, 3), (286, 46, 4), (308, 56, 5)): c.alpha_composite(pinus(h*3//4, h, ("#33585c", "#4f7f68", "#8aa878"), "#6b4a4c", s), (x-h*3//8, 200-h))
    gubuk(d, 88, 200, 36, 30, .12); gubuk(d, 122, 200, 28, 23, .2, 2); gubuk(d, 146, 199, 20, 16, .3, 3)
    for i in range(14): gumpal(c, [(91+i*.9+3*math.sin(i*.6), 166-i*4, 1.4+i*.28, 1.6+i*.2)], ["#e8c0a0", "#f6d8b0"], i, .3)     # asap dapur
    for x in (160, 170, 180): R(d, x, 184, 1, 16, "#6b4a4c")
    for x in range(160, 181): yy = 187+round(5*math.sin((x-160)/10*math.pi)**2); [d.point((x, yy+k), fill="#d9b890") for k in range(0, 9, 2) if (x+k) % 4 < 2]; d.point((x, yy), fill="#f3dcae")
    R(d, 104, 203, 34, 2, "#9a6a4c"); R(d, 104, 203, 34, 1, "#d6a06c"); [R(d, x, 204, 2, 7, "#5f3f44") for x in range(106, 138, 8)]; d.polygon([(142, 205), (146, 208), (160, 208), (165, 203), (163, 211), (146, 211)], fill="#6b4440"); d.line((142, 205, 146, 208, 160, 208, 165, 203), fill="#c98f5c")
    [rumpun(d, x, 203, 6+x % 4, r, ("#4f6b54", "#7d8f5c", "#b0ac6c")) for x in range(2, W, 13) if not 100 < x < 140]
    e, d = L(); A = ["#dcbc98", "#b9b49a", "#8fa99c", "#6a989c", "#4f8394", "#3d6c86", "#2f5674", "#25435f"]; pita(d, 202, H, A); nz = acak(8, q=5)
    for y in range(203, 217):                                                          # pantulan tepi sungai
        for x in range(W):
            if nz[y, (x*2) % W]*.8+(217-y)/15 > .75 and (y+x//5) % 3: d.point((x, y), fill=("#8a9a80", "#7a8c7c", "#a3a88c")[(x//4+y) % 3])
    r = random.Random(2); y = 206.0
    while y < H:                                                                          # riak: puncak terang, perut gelap, makin dekat makin besar
        k = (y-202)/158; z = 4+22*k; base = A[min(7, int(k*8))]; x = r.uniform(-20, 0)
        while x < W:
            if r.random() < .62:
                hi = mix(mix(base, "#fbe0b0", .55*(1-k)+.12), "#bfe0d8", .35*k); lo = mix(base, "#16283f", .28)
                for i in range(round(z)): u = i/z; yy = round(y+(1.2+2.2*k)*abs(2*u-1)**1.6); d.point((x+i, yy), fill=hi); k > .25 and .15 < u < .85 and d.point((x+i, yy+1), fill=mix(hi, base, .6)); k > .1 and .2 < u < .9 and d.point((x+i+1, yy+2+(k > .5)), fill=lo)
            x += z*r.uniform(1, 2.1)
        y += 2.5+4.5*k
    for y in range(203, 312, 2): w = 13+8*math.sin(y*.9)+(y-202)*.05; x = 204+3*math.sin(y*1.7)-w/2; k = (y-202)/120; R(d, round(x+w*.5*((y*7) % 5)/5), y, round(w*(1-.55*k)), 1, mix("#fff6d8", "#7fb0a8", min(1, k*.9)))
    f, d = L(); r = random.Random(4)
    for x, y, q in ((14, 362, 26), (52, 366, 17), (306, 362, 26), (270, 367, 15)): batu(f, x, y, q, ["#1a2436", "#26364a", "#35505c", "#4f6f6c", "#7f9a80"], x)
    for x in (6, 30, 62, 262, 290, 314): alang(d, x, H, 17, 96 if x < 20 or x > 300 else 62, r, ("#1d3340", "#2c4a4a", "#45685a", "#6a8a62"))
    return [("langit", a, .1), ("bukit", b, .25), ("tepi", c, .45), ("air", e, .8), ("alang", f, 1.5)]
def bawah_air():
    a, d = L(); pita(d, 0, H, ["#a8d6b8", "#7cbcae", "#58a0a4", "#438694", "#346a84", "#294f70", "#20395c", "#1a2a4a"]); n = acak(11, q=9); m = acak(12, q=5)
    for x in range(W): y = 22+round(3*math.sin(x*.07)+2*math.sin(x*.19)); R(d, x, 0, 1, y, "#fbe3ae"); R(d, x, y, 1, 2, "#fffbe8"); R(d, x, y-4, 1, 1, "#fff3cf")
    for y in range(26, 96):                                                                 # jaring cahaya di bawah permukaan
        for x in range(W):
            if abs(n[min(H-1, y*2), x]+.35*m[y, x]) < .075*(1-(y-26)/80): d.point((x, y), fill="#d8f0cc" if y < 50 else "#a8d8c0")
    d.polygon([(112, 22), (208, 22), (198, 34), (180, 39), (138, 39), (122, 33)], fill="#3b5c68"); d.line((122, 33, 138, 39, 180, 39, 198, 34), fill="#27404f", width=2); R(d, 126, 27, 66, 1, "#527a80"); [R(d, 134, y, 2, 1, "#33525f") for y in range(40, 62)]   # lambung perahu dari bawah
    b, d = L()
    for x, w, s in ((60, 16, 70), (104, 8, 76), (126, 26, 84), (176, 12, 60), (226, 22, 76)):
        for i in range(6): u = Image.new("RGBA", (W, H)); ImageDraw.Draw(u).polygon([(x+i*2, 24), (x+w-i, 24), (x+w+s-i*4, 318-i*26), (x+s-12+i*4, 318-i*26)], fill=(214, 244, 204, 12)); b.alpha_composite(u)
    c, d = L(); C = ["#16294a", "#1f3a5c", "#2a4f6e", "#3a6a80", "#5a8f94"]
    semak(c, 318, lambda x: 9*math.sin(x*.05), 17, 15, C[:4], 21, kasar=.25); r = random.Random(4)
    pas = acak(13, q=4); 
    for y in range(312, H):
        for x in range(W):
            t = 318+5*math.sin(x*.04+1)+2*math.sin(x*.13)
            if y > t: v = math.sin((y-t)*1.15+math.sin(x*.09)*1.6+pas[y, x]); d.point((x, y), fill="#5f8f8c" if y < t+1.5 else "#4a7882" if v > .72 and (y-t) < 26 else "#2b4c6a" if v < -.6 else "#35607a" if y-t < 14 else "#2d5270")
    for x, y, q, s in ((92, 326, 20, 1), (122, 330, 11, 2), (214, 325, 24, 3), (244, 331, 13, 4), (40, 326, 26, 5), (290, 325, 24, 6)): batu(c, x, y, q, C+["#8fc0a8"], s)
    for x, h, s in ((78, 92, 1), (88, 120, 2), (100, 66, 3), (226, 108, 4), (238, 78, 5), (248, 130, 6), (30, 110, 7), (286, 100, 8)):     # rumput laut berdaun
        for k in range(h): y = 326-k; xx = x+5*math.sin(k*.06+s)*k/h*1.6; R(d, round(xx), y, 2, 1, "#2f6b62")
        for k in range(6, h, 7): y = 326-k; xx = x+5*math.sin(k*.06+s)*k/h*1.6; z = (-1)**(k//7); q = 11*(1-.55*k/h); u = math.sin(k*.3+s)*1.5; d.polygon([(xx, y+1), (xx+z*q*.35, y-1), (xx+z*q*.85, y-5+u), (xx+z*q, y-9+u), (xx+z*q*.5, y-7+u), (xx, y-3)], fill=("#3a8069", "#4f9a78")[k//6 % 3 == 0]); d.line((xx, y-3, xx+z*q*.5, y-7+u, xx+z*q, y-9+u), fill="#86c795")
    for x, y in ((150, 340), (176, 336), (190, 346), (132, 348)): d.pieslice((x-4, y-4, x+4, y+5), 180, 360, fill="#e6c8a8"); [d.line((x, y, x+i*2, y-4), fill="#a87f78") for i in (-1, 0, 1)]
    for i in range(13): x, y = 104+i*23 % 110, 120+i*53 % 170; q = 1+i % 3; d.ellipse((x-q, y-q, x+q, y+q), outline="#a8dcd0"); d.point((x-q+1, y-q+1), fill="#f0fff0")
    for i in range(16): x, y = 200+i*17 % 62+i//4*3, 88+i*11 % 44; R(d, x, y, 5, 2, "#2f6678"); R(d, x-2, y-1, 2, 1, "#2f6678"); R(d, x-2, y+2, 2, 1, "#2f6678")     # kawanan ikan jauh
    e, d = L(); D = ["#0f1830", "#16233f", "#1f3352", "#2c4a68", "#41698a"]
    for x, y, q, s in ((66, 366, 34, 1), (20, 360, 40, 2), (256, 364, 36, 3), (304, 358, 42, 4)): batu(e, x, y, q, D, s)
    return [("air", a, .15), ("sinar", b, .3), ("dasar", c, .7), ("batu", e, 1.4)]
def desa():
    a, d = L(); pita(d, 0, 220, ["#7f9aa6", "#a3b0a6", "#c8c09e", "#e6cc98", "#f5dca4", "#fce8bc"]); kasumi(d, 40, 36, 190); kasumi(d, -30, 86, 130, n=2); kasumi(d, 226, 98, 130, n=2); semak(a, 174, lambda x: 9*abs(x-206)/56, 12, 9, ["#eccf9c", "#f6dfae", "#fdefcc"], 2, 158, 256, .25)
    b, d = L(); n = acak(5, q=5)
    for x in range(W):
        t = round(158-26*math.sin(x*.016+.4)-7*math.sin(x*.05))
        for y in range(t, 232): d.point((x, y), fill="#d2cc9c" if y-t < 2 else "#9aa887" if n[y, x]+math.sin(x*.05+y*.03)*.6 > .35 else "#b0b690")
    semak(b, 208, lambda x: 4*math.sin(x*.06), 9, 8, ["#4f6f5f", "#64866a", "#809c74", "#a5b480", "#d0c98c"], 6)
    for i in range(5): R(d, 0, 214+i*4, W, 4, ("#8fa266", "#a5b070")[i % 2]); [R(d, x, 214+i*4, 3, 1, "#c9c880") for x in range(i*5 % 9, W, 9)]                          # sawah
    c, d = L(); r = random.Random(3); J = ["#8a6048", "#a87a54", "#c39464", "#d6ac78", "#ecc890"]; n1, n2 = acak(31, q=7), acak(32, q=2)
    for y in range(226, H):
        for x in range(W):
            k = (y-226)/134; jalan = abs(x-160-16*math.sin(k*2.2))/(24+62*k); v = 2.6+n1[y, x]*.8+n2[y, x]*.55-(k*1.5)+(1.0 if jalan < 1 else -.35)+BAYER[y % 4, x % 4]*.5; d.point((x, y), fill=J[max(0, min(4, int(v)))])
    R(d, 0, 226, W, 1, "#7d8f58")
    gubuk(d, 20, 246, 62, 52, .1, 1); gubuk(d, 306, 244, 58, 48, .1, 2); gubuk(d, 262, 236, 36, 30, .25, 3)
    for x, h, s in ((52, 104, 1), (74, 70, 2), (284, 110, 3)): c.alpha_composite(pinus(h*2//3, h, batang="#6b4540", s=s), (x-h//3, 248-h))
    for x in (222, 250): R(d, x, 214, 2, 34, "#6b4540"); R(d, x, 214, 1, 34, "#a8734c")                                                         # jemuran jala dan ikan
    R(d, 218, 217, 38, 2, "#8a5a44")
    for x in range(224, 250):
        for y in range(219, 219+17-abs(x-237)//2): (x+y) % 4 == 0 or (x-y) % 4 == 0 and d.point((x, y), fill="#f3e0b8"); (x+y) % 4 == 0 and d.point((x, y), fill="#d6b888")
    for x, y, q in ((84, 262, 6), (94, 266, 5), (78, 268, 4)):                                                                                # tempayan
        d.ellipse((x-q, y-q*1.6, x+q, y+q*.5), fill="#8c5240"); d.ellipse((x-q+1, y-q*1.5, x, y), fill="#b8744f"); R(d, x-q+2, round(y-q*1.8), 2*q-3, 2, "#5a3340"); R(d, x-q+2, round(y-q*.6), q, 1, "#e0a46c")
    for i, (x, y) in enumerate((x, 262-j*5) for j in range(3) for x in range(228+j*3, 252-j*3, 6)): d.ellipse((x-3, y-3, x+2, y+2), fill="#7d4f42"); d.ellipse((x-2, y-2, x+1, y+1), fill="#d9a870"); d.point((x, y), fill="#8a5a44")      # kayu bakar
    for _ in range(26): x, y = r.randint(0, W), r.randint(252, 350); k = (y-226)/134; abs(x-160-16*math.sin(k*2.2)) > 30+60*k and rumpun(d, x, y, 5+round(6*k), r, ("#5f7a4c", "#8a9a58", "#bcb86c"))
    for _ in range(22): x, y = r.randint(40, 280), r.randint(262, 352); R(d, x, y, 3, 2, "#9a8478"); R(d, x, y, 2, 1, "#d6c0a4"); R(d, x, y+2, 3, 1, "#7d5644")
    e, d = L()
    for x in range(-6, W, 15):
        if 90 < x < 228: continue
        for i, k in enumerate(("#a8734c", "#7d5548", "#7d5548", "#5a3b3c", "#3f2833")): R(d, x+i, 310+(i == 4)-(i == 1 or i == 2)*3, 1, 50, k)
        R(d, x+1, 318+x*7 % 11, 2, 1, "#4a2c38"); R(d, x+2, 334+x*5 % 9, 1, 4, "#4a2c38")
    for a0, b0 in ((0, 92), (225, 320)):
        for y in (322, 342): R(d, a0, y, b0-a0, 5, "#6b4540"); R(d, a0, y, b0-a0, 1, "#b58258"); R(d, a0, y+4, b0-a0, 1, "#3f2833")
        for x in range(a0+2, b0, 15): x-1 > a0 and [d.line((x-4, y-1, x+1, y+5), fill="#d6b070") for y in (322, 342)]
    for x in (12, 44, 76, 240, 272, 304): rumpun(d, x, 360, 17, r, ("#33483f", "#4f6b4c", "#7d8f58"))
    for s, x0 in ((1, 0), (-1, W)):                                                                                                         # dahan pinus membingkai atas
        d.line([(x0, 6), (x0+s*36, 16), (x0+s*72, 14), (x0+s*96, 24)], fill="#3f2833", width=4); gumpal(e, [(x0+s*q, y, z, z*.5) for q, y, z in ((10, 12, 20), (34, 22, 18), (56, 12, 17), (76, 24, 15), (96, 24, 12))], ["#14282f", "#1d3a3e", "#2a5048", "#426c54", "#6f8f60"], 40+s, .6)
    return [("langit", a, .1), ("bukit", b, .35), ("tanah", c, 1), ("pagar", e, 1.5)]
def hutan():
    a, d = L(); pita(d, 0, 250, ["#191a40", "#20244f", "#293260", "#35456f", "#46607f", "#5c7d8c"]); r = random.Random(8); sinar(a, 214, 78, 74, ["#33406c", "#435580", "#5a6f94", "#7d8fa8"])
    for _ in range(130): x, y, c = r.randint(0, W), r.randint(0, 175), r.choice(("#f3e3d0", "#8fa0c8", "#c8b8e0", "#6f80b0")); R(d, x, y, 1, 1, c); r.random() < .08 and d.point([(x-1, y), (x+1, y), (x, y-1), (x, y+1)], fill="#6f80b0")
    d.ellipse((187, 51, 241, 105), fill="#fdf0cc"); nb = acak(14, q=7)
    for y in range(51, 106):
        for x in range(187, 242):
            q = math.hypot(x-214, y-78)
            if q < 27: v = nb[y, x]+.15*BAYER[y % 4, x % 4]; v > .22 and d.point((x, y), fill="#eed6a4" if v < .5 else "#dcbf90"); q > 24.5 and x+y > 296 and d.point((x, y), fill="#eed6a4")
    b, d = L(); kasumi(d, -30, 62, 180, "#cfae6c", "#8f7050", 3); kasumi(d, 196, 122, 170, "#cfae6c", "#8f7050", 2)
    c, d = L()
    semak(c, 212, lambda x: 5*math.sin(x*.07), 9, 11, ["#22344e", "#2c4560", "#3a5a70", "#55788a"], 3)
    for y in range(208, 250):
        for x in range(W):
            if BAYER[y % 4, x % 4] < .55-abs(y-226)/22+.3*math.sin(x*.05): d.point((x, y), fill="#5f8090")                                       # kabut
    for i, x in enumerate(range(-4, W+14, 24)): h = 62+(i*29) % 40; p = pinus(h*2//3, h, ("#1f3547", "#2f5358", "#5f8a7c"), "#3a2c44", i); c.alpha_composite(p, (max(0, x-h//3), 246-h), (max(0, h//3-x), 0))
    e, d = L(); r = random.Random(5); n1, n2 = acak(41, q=6), acak(42, q=2); G = ["#101728", "#182436", "#203440", "#2c484a", "#3f6256", "#5f8468"]
    for y in range(242, H):
        for x in range(W):
            k = (y-242)/118; j = abs(x-150+22*math.sin(k*2.6))/(12+52*k); v = 3.5+n1[y, x]*.9+n2[y, x]*.6-2.7*k+BAYER[y % 4, x % 4]*.6; d.point((x, y), fill=("#6f8490", "#566e80", "#43596f", "#33465e")[min(3, max(0, int(k*3.2+n1[y, x]*.8+BAYER[y % 4, x % 4])))] if j < 1+n2[y, x]*.14 else G[max(0, min(5, int(v)))])
    for x, y, q, s in ((96, 268, 9, 1), (206, 262, 8, 2), (226, 300, 16, 3), (74, 306, 15, 4), (300, 280, 13, 5), (22, 276, 11, 6)): batu(e, x, y, q, ["#1a2236", "#28364c", "#3c5064", "#5f7888", "#9ab0b0"], s)
    for _ in range(64):
        x, y = r.randint(0, W), r.randint(248, 352); k = (y-242)/118
        if abs(x-150+22*math.sin(k*2.6)) > 16+54*k: rumpun(d, x, y, 6+round(9*k), r, ("#1f3a3e", "#3a6254", "#6f9a78"))
    for x, y in ((84, 322), (90, 325), (242, 284)): R(d, x, y-4, 2, 4, "#e6d8c0"); d.pieslice((x-3, y-8, x+4, y-1), 180, 360, fill="#c8503f"); R(d, x-1, y-7, 1, 1, "#fff3cf")
    f, d = L()
    for s, x0 in ((1, 40), (-1, 280)):                                                                                                       # batang besar di depan
        for y in range(H):
            k = 15+6*(y/H)**3+max(0, y-320)*.35; x = x0+5*math.sin(y*.02)
            for i in range(round(x-k), round(x+k)): u = (i-x)/k*s; t = (math.sin(i*1.3+math.sin(y*.11)*2)+math.sin(y*.35+i*.7)); d.point((i, y), fill="#5a6f84" if u > .86 else "#34384f" if u > .55 and t > -.6 else "#14122a" if t < -.9 else "#211d38")
        d.line([(x0+s*8, 96), (x0+s*44, 62), (x0+s*84, 52)][:3 if s > 0 else 2], fill="#211d38", width=5); gumpal(f, [(x0+s*q, y, z, z*.48) for q, y, z in ((30, 60, 16), (52, 64, 18), (72, 48, 17), (92, 54, 13), (20, 20, 30), (54, 16, 26)) if s > 0 or q < 31], ["#0f1a2a", "#16283a", "#1f3a48", "#2f5558", "#5a8478"], 50+s, .6, (.5*s, -.7, .45))
    return [("langit", a, .08), ("kasumi", b, .2), ("jauh", c, .5), ("tanah", e, 1), ("batang", f, 1.5)]
def kamar():
    a, d = L(); r = random.Random(3); papan(d, 0, 0, W, 240, ("#281a30", "#3a2740", "#4f374a", "#7a5560"), r)
    for y in (64, 196): R(d, 0, y, W, 10, "#6b4544"); R(d, 0, y, W, 2, "#a8745c"); R(d, 0, y+9, W, 2, "#2a1a30"); [R(d, r.randint(0, W), y+r.randint(3, 7), r.randint(8, 30), 1, "#4f3238") for _ in range(22)]
    x0, y0, x1, y1 = 82, 96, 148, 164; pt = Image.new("RGBA", (66, 68)); q = ImageDraw.Draw(pt); pita(q, 0, 68, ["#1d2148", "#293562", "#3c5280", "#5a7594"], 66); q.ellipse((31, 7, 59, 35), fill="#6f86a8"); q.ellipse((34, 10, 56, 32), fill="#fdf0cc"); q.ellipse((39, 15, 45, 20), fill="#eed6a4"); gumpal(pt, [(x, 64, 9, 11+x % 5) for x in range(0, 72, 9)], ["#16243a", "#20384a", "#3a5a68"], 2)
    for _ in range(18): R(q, r.randint(0, 65), r.randint(0, 46), 1, 1, "#f3e3d0")
    a.paste(pt, (x0, y0)); [R(d, x, y0, 3, 68, "#6b4544") or R(d, x, y0, 1, 68, "#b08068") for x in range(x0+9, x1, 12)]; R(d, x0, y0+32, 66, 3, "#5a3a40"); d.rectangle((x0-5, y0-5, x1+4, y1+4), outline="#8a5c50", width=5); d.rectangle((x0-5, y0-5, x1+4, y1+4), outline="#b8846a"); R(d, x0-8, y1+4, x1-x0+16, 5, "#8a5c50"); R(d, x0-8, y1+4, x1-x0+16, 1, "#d6a07c")
    R(d, 176, 76, 30, 78, "#8a5a3c"); R(d, 178, 82, 26, 66, "#f0dcb4"); R(d, 173, 74, 36, 3, "#4a2c38"); R(d, 173, 152, 36, 4, "#4a2c38"); R(d, 190, 68, 1, 6, "#d6b070"); d.rectangle((178, 82, 203, 147), outline="#c9a070")     # lukisan gulung bergambar teratai
    d.line([(190, 142), (191, 128), (189, 114)], fill="#5f7a5c"); d.ellipse((181, 128, 190, 133), fill="#7d9a70"); [d.polygon([(190, 114), (190+i*5-2, 104), (190+i*6, 99+abs(i)*3), (190+i*5+2, 105)], fill=c) for i, c in ((-1, "#d98a8c"), (1, "#d98a8c"), (0, "#f0b8b0"))]; R(d, 197, 88, 1, 12, "#4a3a4a"); R(d, 195, 136, 4, 4, "#c8323a")
    R(d, 74, 206, 84, 4, "#a8745c"); R(d, 74, 210, 84, 28, "#4a2e3c"); R(d, 74, 206, 84, 1, "#dca884"); [R(d, x, 212, 1, 26, "#6b4550") for x in (74, 101, 129, 157)]                                 # rak sutra
    for i in range(7): x = 79+i*6-(i > 3)*0; c = ("#3f6f8c", "#a8443f", "#5f7a58")[i % 3]; d.ellipse((x-2, 200, x+3, 205), fill="#f0dcb4"); d.ellipse((x-1, 201, x+2, 204), fill=c)
    for i in range(3): x = 82+i*6; d.ellipse((x-2, 195, x+3, 200), fill="#f0dcb4"); R(d, x, 197, 1, 1, "#6b4550")
    R(d, 134, 194, 8, 12, "#5f86a0"); R(d, 134, 194, 3, 12, "#8fb4c0"); R(d, 136, 191, 4, 3, "#3f6078"); d.line((138, 191, 141, 178, 146, 172), fill="#5f7a5c"); [d.ellipse((x-2, y-2, x+2, y+2), fill="#f0b8b0") for x, y in ((141, 178), (146, 172), (143, 184))]
    [R(d, 106+i % 2, 198+i*3, 18-i % 2*2, 3, ("#c9a070", "#a87a54", "#e0c090")[i]) for i in range(3)]
    b, d = L(); r = random.Random(5); papan(d, 0, 238, W, H, ("#3f2638", "#5a3840", "#7d5048", "#b07c60"), r, False, 15); R(d, 0, 238, W, 3, "#b8846a"); R(d, 0, 241, W, 2, "#3f2638"); o = b.load()
    for y in range(244, 346):                                                                                                                # cahaya bulan dari jendela
        s = (y-244)*.55; 
        for x in range(round(96+s), round(160+s*1.25)):
            u = (x-96-s)/(64+s*.25)*5.4
            if u % 1 > .17 and BAYER[y % 4, x % 4] < .42-(y-244)/230: o[x, y] = K(mix("#%02x%02x%02x" % o[x, y][:3], "#a8c0e0", .42))
    for y in range(252, 322):                                                                                                                # hangat lampu minyak
        for x in range(40, 150):
            q = math.hypot((x-91)/46, (y-280)/24)+BAYER[y % 4, x % 4]*.3
            if q < 1: o[x, y] = K(mix("#%02x%02x%02x" % o[x, y][:3], "#f8b860", .2 if q > .55 else .34))
    for y in range(276, 292):                                                                                                                # tikar jerami
        for x in range(104+(292-y)//2, 226-(292-y)//2): o[x, y] = K("#3f5f6c" if y in (276, 277, 290, 291) else "#c9a86c" if (x//3+y) % 2 else "#a88850" if x % 9 else "#8a6c44")
    c, d = L()
    for x in (0, 284): papan(d, x, 0, x+36, H, ("#140c20", "#1f1430", "#2e1e3a", "#5f4350"), r, True, 12); R(d, x+(35 if x == 0 else 0), 0, 1, H, "#a8745c")
    R(d, 0, 0, W, 30, "#241830"); R(d, 0, 28, W, 3, "#6b4544"); R(d, 0, 30, W, 1, "#160e22")
    for x in range(64, 260, 3): R(d, x, 31, 2, 17+(x//3 % 2), "#a88850" if x//3 % 2 else "#8a6c44")                                            # tirai bambu tergulung
    for y in (34, 41): R(d, 64, y, 194, 1, "#4f3a34")
    R(d, 64, 46, 194, 5, "#c9a86c"); R(d, 64, 50, 194, 2, "#6b5038"); [R(d, x, 31, 2, 26, "#c8323a") or R(d, x-1, 56, 4, 6, "#a51e2e") for x in (92, 160, 228)]
    return [("dinding", a, .7), ("lantai", b, 1), ("tiang", c, 1.5)]
def perang():
    a, d = L(); pita(d, 0, 262, ["#170a20", "#260f26", "#3c162a", "#5f202c", "#8f3430", "#c4582f", "#ec9440", "#fbc76c"]); sinar(a, 160, 262, 120, ["#9a3a30", "#c4582f", "#ec8a3c", "#fbb85c", "#fddc8c"])
    b, d = L(); r = random.Random(3); api = ["#1a0c20", "#2a1226", "#431a2a", "#6b2830", "#a8442f", "#e8803c"]
    for g, (x0, y0, n, z) in enumerate(((18, 236, 13, 13), (300, 240, 13, 14), (96, 226, 9, 9), (244, 226, 9, 9))): gumpal(b, [(x0+math.sin(i*.7+g)*9+(i*5 if g % 2 == 0 else -i*4), y0-i*15, z+i*2.3, z*.8+i*1.7) for i in range(n)][::-1], api, g, .4, (.25 if g % 2 == 0 else -.25, .8, .2), .8)
    gumpal(b, [(x, 34+10*math.sin(x*.05)+(x*13) % 16, 26, 16) for x in range(-10, W+20, 22)], api[:5], 9, .4, (0, .8, .15), .8)
    c, d = L(); x = -6; r = random.Random(9); n = 0
    while x < W:
        w, h = r.randint(20, 40), r.randint(16, 40); y = 252-h; R(d, x, y, w, h+10, "#2a1022"); atap(d, x+w//2, y-9, max(3, w//2-9), w//2+3, 10, "#1f0c1c", "#8f3430")
        for i in range(x+4, x+w-5, 7): r.random() < .6 and (R(d, i, y+6, 3, 5, "#f8b050"), R(d, i, y+6, 3, 2, "#fde09c"))
        if n % 2 == 0: gumpal(c, [(x+w/2+i, y-10-abs(4-i), 4, 8-abs(i)) for i in (-5, 0, 5)], ["#fff0b8", "#fbc050", "#f08838", "#c8452c"], n, .8, (0, -.9, .1))
        x += w+r.randint(0, 5); n += 1
    for x, h, m in ((48, 66, 3), (206, 74, -4), (290, 60, 6)):                                                                            # tiang listrik miring
        d.line((x, 254, x+m, 254-h), fill="#1a0a1a", width=3); d.line((x+m-9, 258-h, x+m+9, 256-h), fill="#1a0a1a", width=2)
    d.line([(51, 190), (110, 214), (160, 208), (202, 182)], fill="#1a0a1a"); d.line([(202, 184), (240, 222), (250, 250)], fill="#1a0a1a")
    e, d = L(); n1, n2 = acak(51, q=7), acak(52, q=2); G = ["#120816", "#1a0c1e", "#261226", "#3a1a2a", "#5f2a2e", "#9a4030"]
    for y in range(250, H):
        for x in range(W): k = (y-250)/110; v = 3.4-3*k+n1[y, x]+n2[y, x]*.7-abs(x-160)/130+BAYER[y % 4, x % 4]*.45; d.point((x, y), fill=G[max(0, min(5, int(v)))])
    r = random.Random(7); BT = ["#0e0614", "#180a1c", "#2a1224", "#4f2430", "#b04c30"]
    for x, y, q, s in ((88, 278, 15, 1), (118, 284, 9, 2), (216, 276, 16, 3), (240, 290, 12, 4), (40, 296, 24, 5), (290, 300, 26, 6), (150, 326, 12, 7), (100, 342, 20, 8), (232, 344, 22, 9)): gumpal(e, [(x+r.uniform(-.7, .7)*q, y-r.uniform(0, .5)*q, q*.45, q*.32) for _ in range(7)], BT, s, .25, (0, -.9, .2), q=4)
    for _ in range(46):                                                                                                                         # pecahan genting dan balok
        x, y = r.randint(0, W), r.randint(262, 350); z = 3+round(6*(y-250)/110); d.line((x, y, x+z, y-r.randint(-2, 4)), fill="#0e0614", width=2); d.line((x, y-1, x+z, y-2), fill="#7d3430")
    for x, y, m in ((74, 300, 1), (200, 312, -1), (252, 268, 1)): d.line((x, y, x+m*34, y-15), fill="#0e0614", width=5); d.line((x, y-3, x+m*34, y-18), fill="#a8442f")
    f, d = L()                                                                                                                                   # pohon ginkgo hangus membingkai
    def dahan(x, y, a, p, t):
        if p < 9: return
        x2, y2 = x+math.cos(a)*p, y+math.sin(a)*p; x2 = x2 if x2 < 128 or x2 > 246 else (x2+128)/2 if x < 160 else (x2+246)/2; d.line((x, y, x2, y2), fill="#0c0412", width=max(1, t)); t > 2 and d.line((x+t//2, y, x2+t//2, y2), fill="#6b2830")
        for k in (-.45, .38): dahan(x2, y2, a+k*rr.uniform(.7, 1.3), p*rr.uniform(.66, .82), t-2)
    rr = random.Random(12); dahan(40, 360, -1.62, 92, 15); return [("langit", a, .08), ("asap", b, .2), ("kota", c, .5), ("tanah", e, 1), ("pohon", f, 1.5)]
def altar():
    a, d = L(); R(d, 0, 0, W, H, "#1f0f26"); n = acak(61, q=6); E = ["#3a1c2c", "#5a2e2c", "#7d4a30", "#a06a38", "#c48c44", "#e0ae5c"]
    for y in range(20, 292):                                                                                                                   # panel emas berlapis serbuk
        for x in range(W):
            p = x % 32; v = 4.9-math.hypot((x-160)/62, (y-150)/78)*1.75+n[y, x]*.35+BAYER[y % 4, x % 4]*.35-(1.3 if p in (0, 31) else 0)+(.5 if p == 1 else 0); d.point((x, y), fill=E[max(0, min(5, int(v)))])
    for cx in range(16, W, 32):
        for cy in range(60, 280, 44):
            for i in (-2, -1, 0, 1, 2): t = -math.pi/2+i*.5; x, y = cx+math.cos(t)*8, cy+math.sin(t)*8; d.line((cx, cy+3, x, y), fill="#b57c40" if abs(cx-160) < 90 else "#5f3630")
            d.arc((cx-9, cy-1, cx+9, cy+7), 0, 180, fill="#b57c40" if abs(cx-160) < 90 else "#5f3630")
    for x0 in (40, 66, 244, 270):                                                                                                                # tiang pernis merah bergelang emas
        for i, c in enumerate(("#4a1228", "#8f2434", "#c83c40", "#e0604c", "#b83038", "#8f2434", "#6b1a2e", "#4a1228", "#2e0c20", "#1f0818")): R(d, x0+i, 20, 1, 272, c)
        for y in (58, 62, 160, 164, 262, 266): R(d, x0-1, y, 12, 3, "#d6a04c"); R(d, x0+2, y, 3, 1, "#fbe08c")
    for s, x0 in ((1, 0), (1, 20), (1, 284), (1, 304)):                                                                                          # kain brokat
        for i in range(18): R(d, x0+i, 0, 1, 292, ("#5f1830", "#7d2438", "#9a3040", "#7d2438", "#5f1830", "#43102a")[i % 6])
        for y in range(56, 284, 24): d.polygon([(x0+9, y-6), (x0+14, y), (x0+9, y+6), (x0+4, y)], fill="#d6a04c"); d.polygon([(x0+9, y-3), (x0+11, y), (x0+9, y+3), (x0+7, y)], fill="#7d2438")
    for x in (57, 262):                                                                                                                         # untaian hiasan emas
        for y in range(40, 150, 5): R(d, x, y, 1, 3, "#c98a3c"); y % 15 == 0 and (d.ellipse((x-3, y-3, x+3, y+3), fill="#f0b64e"), R(d, x-1, y-2, 1, 2, "#fff3c0"))
        d.polygon([(x-4, 150), (x+4, 150), (x+6, 160), (x-6, 160)], fill="#f0b64e"); R(d, x-6, 160, 13, 2, "#8f5a34"); R(d, x, 162, 1, 4, "#fbe08c")
    for x in range(W):                                                                                                                          # tirai atas berlipit
        u = (x % 40)/40; h = 22+round(17*math.sin(math.pi*u)); [d.point((x, y), fill=("#5f1830", "#7d2036", "#a83040", "#c8444a")[max(0, min(3, int(1.7+1.6*math.sin(x*.62+y*.05)+BAYER[y % 4, x % 4])))]) for y in range(h)]; R(d, x, h, 1, 2, "#f0b64e"); R(d, x, h+2, 1, 2+x % 2*2, "#c98a3c")
    for x in range(0, W, 40): R(d, x-2, 20, 5, 4, "#fbe08c"); R(d, x-1, 24, 3, 9, "#f0b64e"); R(d, x-2, 33, 5, 7, "#c8323a"); R(d, x-1, 33, 1, 7, "#f0584a")
    b, d = L(); R(d, 0, 290, W, 70, "#1f0c20"); R(d, 24, 274, 272, 18, "#8f2434"); R(d, 24, 274, 272, 2, "#fbe08c"); R(d, 24, 276, 272, 2, "#d6903c"); R(d, 24, 289, 272, 2, "#c98a3c"); R(d, 24, 291, 272, 1, "#33102a")
    for x in range(30, 292, 8): d.polygon([(x, 279), (x+6, 279), (x+3, 287)], fill="#d6a04c"); R(d, x+2, 280, 2, 2, "#8f2434")
    for y in range(292, H):
        for x in range(36, 284): u, v = (x-36) % 30, (y-296) % 30; f = math.cos(x*.42)*.5; q = abs(u-15)+abs(v-15); d.point((x, y), fill="#d6a04c" if q in (12, 13) else "#f0b64e" if q < 3 else "#c8444a" if 5 <= q <= 6 and (u+v) % 2 else ("#4a1230", "#5f1a38", "#74243e")[max(0, min(2, int(1.3+f*1.5+BAYER[y % 4, x % 4]-(y-292)/70)))])
    for x in range(36, 284): R(d, x, 292, 1, 4+(x % 5 < 3)*2, "#f0b64e" if x % 5 < 3 else "#8f5a34")
    for x, s in ((80, 1), (240, -1)):                                                                                                           # lilin, vas teratai, persembahan
        R(d, x-3, 238, 6, 30, "#f6e2bf"); R(d, x-3, 238, 2, 30, "#fffbe8"); R(d, x+2, 242, 1, 26, "#c9a88c"); R(d, x-4, 238, 2, 7, "#fffbe8"); d.polygon([(x-7, 274), (x-4, 267), (x+4, 267), (x+7, 274)], fill="#d6a04c"); R(d, x-4, 267, 8, 1, "#fff3c0")
        d.polygon([(x, 222), (x+4, 232), (x, 238), (x-4, 232)], fill="#f89838"); d.polygon([(x, 227), (x+2, 233), (x, 237), (x-2, 233)], fill="#fff6c8")
        z = x-s*20; d.polygon([(z-5, 274), (z-7, 262), (z-3, 256), (z+3, 256), (z+7, 262), (z+5, 274)], fill="#4f7f94"); d.polygon([(z-5, 272), (z-6, 262), (z-3, 257), (z-1, 257), (z-3, 272)], fill="#9accd0"); R(d, z-6, 264, 12, 1, "#f0b64e")
        for i, (p, q, t) in enumerate(((-9, 238, "#e88a94"), (8, 242, "#e88a94"), (0, 230, "#f8c0b8"))): d.line((z, 256, z+p, q), fill="#5f8a5c"); [d.polygon([(z+p, q+3), (z+p+j*4-2, q-3), (z+p+j*5, q-7+abs(j)*2), (z+p+j*4+2, q-2)], fill=mix(t, "#fff6e6", .35*(j == 0))) for j in (-1, 1, 0)]
    return [("ruang", a, .5), ("meja", b, 1)]
LL = {"honshu": [(130.9, 34.0), (131, 34.4), (132.6, 35.4), (133.3, 35.6), (135.2, 35.7), (136, 35.7), (136.1, 36.2), (136.7, 36.8), (136.8, 37.4), (137.3, 37.5), (137, 36.8), (138.2, 37.1), (138.8, 37.8), (139.4, 38.2), (139.8, 39), (140, 39.9), (139.9, 40.6), (140.3, 41.2), (140.8, 40.9), (141.2, 41.3), (141.5, 41.3), (141.5, 40.5), (142, 39.6), (141.5, 38.4), (141, 38.2), (141, 37), (140.6, 36.2), (140.8, 35.7), (140.4, 35.2), (139.8, 34.9), (139.9, 35.6), (139.6, 35.2), (139.1, 35.2), (138.9, 34.6), (138.6, 35.1), (138.2, 34.6), (137.1, 34.6), (136.8, 35), (136.6, 34.7), (136.9, 34.3), (136.2, 34), (135.8, 33.5), (135.1, 33.9), (135.3, 34.6), (134, 34.6), (133, 34.3), (132.4, 34.3), (132.1, 33.8)],
      "shikoku": [(132.1, 33.4), (132.8, 34), (134, 34.35), (134.6, 34.2), (134.7, 33.8), (134.2, 33.3), (133.6, 33.5), (133, 32.75), (132.5, 33)],
      "kyushu": [(130.9, 33.9), (131.7, 33.6), (132, 32.9), (131.4, 31.5), (131.1, 31.3), (130.7, 31.6), (130.6, 31.1), (130.2, 31.3), (130.2, 32.2), (129.8, 32.7), (129.7, 33.3), (130.4, 33.7)],
      "hokkaido": [(140.1, 41.5), (140.1, 42.2), (139.8, 42.6), (140.5, 43.3), (141.3, 43.3), (141.7, 44.5), (141.9, 45.5), (143, 44.6), (144.3, 44), (145.3, 44.3), (145.4, 43.3), (143.3, 42), (142.5, 42.3), (141, 42.5), (140.4, 42.4), (141.1, 41.8), (140.5, 41.5)]}
def titik(lon, lat): return round(79+(lon-129.5)*.79*13), round(290-(lat-31)*13)
KOTA = [titik(*q) for q in ((141.3, 43.1), (143.2, 42.9), (140.7, 40.8), (141.1, 39.7), (140.9, 38.3), (139, 37.9), (136.7, 36.6), (138.2, 36.6), (136.9, 35.2), (135.7, 35), (135.5, 34.7), (133.9, 34.7), (132.5, 34.4), (134, 34.2), (133.5, 33.6), (130.4, 33.6), (130.7, 32.8), (130.6, 31.7))]; TOKYO = titik(139.75, 35.7)
def pantai(P, s, kasar=.16):
    """Garis pantai dihaluskan dengan teluk dan tanjung kecil (pembelahan titik tengah)."""
    r = random.Random(s); Q = [titik(*q) for q in P]
    for _ in range(3):
        o = []
        for (x0, y0), (x1, y1) in zip(Q, Q[1:]+Q[:1]): z = math.hypot(x1-x0, y1-y0); k = r.uniform(-kasar, kasar)*z if z > 2.5 else 0; o += [(x0, y0), ((x0+x1)/2-(y1-y0)/max(z, .1)*k, (y0+y1)/2+(x1-x0)/max(z, .1)*k)]
        Q = o
    return Q
def peta():
    a, d = L(); r = random.Random(7); n1, n2 = acak(71, q=14), acak(72, q=2); P = ["#cf9f68", "#dcb27c", "#e6c18c", "#efcf9e", "#f6dcb0"]
    for y in range(H):
        for x in range(W): d.point((x, y), fill=P[max(0, min(4, int(2.5+n1[y, x]*1.1+n2[y, x]*.5-max(0, math.hypot((x-160)/125, (y-180)/190)-.75)*4+BAYER[y % 4, x % 4]*.7)))])
    for j, y in enumerate(range(10, H+20, 11)):                                                                                                  # ombak seigaiha
        for x in range((j % 2)*11-11, W+11, 22): [d.arc((x+k, y+k, x+22-k, y+22-k), 180, 360, fill=c) for k, c in ((0, "#c79a68"), (4, "#d6ae7c"), (8, "#d6ae7c"))]
    b, d = L(); m = Image.new("L", (W, H)); md = ImageDraw.Draw(m); PP = [pantai(q, i+3) for i, q in enumerate(LL.values())]
    for lon, lat, q in ((138.4, 38.05, 2), (129.3, 34.4, 2), (130.5, 30.4, 1), (129.5, 28.4, 1), (128, 26.5, 1)): x, y = titik(lon, lat); PP.append([(x-q, y), (x, y-q-1), (x+q, y), (x, y+q+1)])
    for Q in PP: md.polygon(Q, fill=255)
    darat = np.array(m) > 0; jar = np.zeros((H, W)); t = darat.copy()
    for _ in range(9): jar += t; t = t & np.roll(t, 1, 0) & np.roll(t, -1, 0) & np.roll(t, 1, 1) & np.roll(t, -1, 1)
    luar = darat.copy(); o = b.load(); n = acak(73, q=4); G = ["#54775f", "#688c68", "#82a274", "#9db682", "#bccb92"]
    for k, c in ((1, "#4a3340"), (2, "#9a7458"), (4, None), (5, "#b88c60")):
        t = luar.copy()
        for _ in range(k): t = t | np.roll(t, 1, 0) | np.roll(t, -1, 0) | np.roll(t, 1, 1) | np.roll(t, -1, 1)
        if c: [o.__setitem__((int(x), int(y)), K(c)) for y, x in zip(*np.nonzero(t & ~darat)) if o[int(x), int(y)][3] == 0 and (k < 5 or (x+y) % 3)]
    by = np.roll(np.roll(darat, 3, 0), 2, 1) & ~darat; [o.__setitem__((int(x), int(y)), K("#7d5644")) for y, x in zip(*np.nonzero(by))]
    for y, x in zip(*np.nonzero(darat)): y, x = int(y), int(x); v = 4.4-min(jar[y, x], 7)*.42+n[y, x]*1.1+BAYER[y % 4, x % 4]*.7; o[x, y] = K("#e6d8a0" if jar[y, x] == 1 else G[max(0, min(4, int(v)))])
    for lon, lat, q in ((142.8, 43.5, 7), (142.1, 43, 5), (140.9, 40.5, 5), (140.8, 39.4, 6), (140.4, 38.1, 5), (139.6, 37.2, 5), (138.6, 36.6, 6), (137.7, 36.2, 7), (137.3, 35.5, 5), (135.9, 34.2, 5), (134.2, 35.2, 4), (132.6, 34.9, 4), (133.5, 33.85, 4), (131.1, 32.9, 5), (130.8, 32, 4), (138.73, 35.36, 8)):
        x, y = titik(lon, lat); fuji = q == 8
        for i in range(q+1):
            for j in range(-i, i+1): c = "#fff6e0" if i < (4 if fuji else 2) or (fuji and i == 4 and j % 3 == 0) else ("#7d93a8" if fuji else "#6f8f78") if j < 0 else ("#4f5f80" if fuji else "#3f5f56"); d.point((x+j, y-q+i+2), fill=c)
        d.line((x-q, y+2, x, y-q+2), fill="#2f3f48"); d.line((x, y-q+2, x+q, y+2), fill="#2f3f48")
    R(d, 82, 92, 24, 56, "#6b3340"); R(d, 84, 94, 20, 52, "#f8e4b8"); d.rectangle((85, 95, 102, 144), outline="#b8444a"); f = ImageFont.truetype(FONT, 16); d.fontmode = "1"; d.text((86, 99), "日", font=f, fill="#33203a"); d.text((86, 120), "本", font=f, fill="#33203a")   # papan nama
    cx, cy = 224, 300; d.ellipse((cx-13, cy-13, cx+13, cy+13), outline="#8a5a4c"); d.ellipse((cx-10, cy-10, cx+10, cy+10), outline="#b88c60")
    for i in range(8): t = math.pi*i/4; z = 15 if i % 2 == 0 else 8; x, y = cx+math.sin(t)*z, cy-math.cos(t)*z; w = 2.4; d.polygon([(x, y), (cx+math.cos(t)*w, cy+math.sin(t)*w), (cx, cy)], fill="#b8444a" if i == 0 else "#6b4a4c"); d.polygon([(x, y), (cx-math.cos(t)*w, cy-math.sin(t)*w), (cx, cy)], fill="#f0a08c" if i == 0 else "#c9a07c")
    for x, y, s in ((112, 196, 1), (222, 232, -1)):                                                                                              # kapal layar
        d.polygon([(x-9*s, y), (x+9*s, y-2), (x+6*s, y+4), (x-6*s, y+4)], fill="#7d4a3c"); d.line((x-9*s, y, x+9*s, y-2), fill="#d99a5c"); R(d, x, y-15, 1, 15, "#4a2c38"); d.polygon([(x-5, y-14), (x+6, y-14), (x+7, y-4), (x-5, y-4)], fill="#fff3d6"); R(d, x-2, y-14, 1, 10, "#d6b888"); R(d, x+3, y-14, 1, 10, "#d6b888"); [d.arc((x-14+i*9, y+3, x-5+i*9, y+8), 180, 360, fill="#8a6a5c") for i in range(3)]
    return [("kertas", a, .9), ("pulau", b, 1)]
LATAR = {"sungai": sungai, "bawah_air": bawah_air, "desa": desa, "hutan": hutan, "kamar": kamar, "perang": perang, "altar": altar, "peta": peta}

# ---------- benda ----------
def baris(im, warna):
    """Tepi kiri dan kanan tiap baris untuk piksel berwarna tertentu."""
    o = im.load(); C = {K(c) for c in warna}; B = {}
    for y in range(im.height):
        X = [x for x in range(im.width) if o[x, y] in C]
        if X: B[y] = (X[0], X[-1], X)
    return B
def genting(im, warna, ramp, rusuk=26):
    """Atap genting: rusuk melengkung mengikuti atap, baris genting, terang dari kiri atas. ramp gelap ke terang (5)."""
    B = baris(im, warna); o = im.load(); y0, y1 = min(B), max(B)
    for y, (a, b, X) in B.items():
        for x in X:
            u = (x-a)/max(1, b-a); f = u*rusuk % 1; v = 2.3-1.5*u+(1.1 if f < .3 else -.9 if f > .75 else 0)-(.9 if (y-y0) % 5 == 4 else 0)+(.7 if (y-y0) % 5 == 0 else 0)+(1 if y == y0 else 0); o[x, y] = K(ramp[max(0, min(4, int(v+.5)))])
        for x in (a, b): o[x, y] = K(ramp[3 if x == a else 0])
    for x in B[y1][2]: o[x, y1] = K("#d6a65c" if x % 4 == 0 else ramp[4])
def jerami(im, warna, s=1):
    B = baris(im, warna); o = im.load(); r = random.Random(s); S_ = [r.random() for _ in range(400)]; y0 = min(B)
    for y, (a, b, X) in B.items():
        for x in X:
            u = (x-a)/max(1, b-a); v = S_[(round(u*90)*3+(y-y0)//7*37) % 400]; o[x, y] = K("#5f4334" if (y-y0) % 7 == 6 and v > .25 else "#d0a468" if u < .4 and v > .5 else "#7d5a3e" if u > .72 or v < .2 else "#a8804f")
def serat(im, warna, gelap, terang, s=1, tegak=True, banyak=.1):
    """Serat kayu pendek pada bidang berwarna tertentu."""
    o = im.load(); r = random.Random(s); C = {K(c) for c in warna}; P = [(x, y) for y in range(im.height) for x in range(im.width) if o[x, y] in C]
    for x, y in r.sample(P, int(len(P)*banyak*.35)):
        c = K(r.choice((gelap, gelap, terang)))
        for i in range(r.randint(3, 9)): q = (x, y+i) if tegak else (x+i, y); q[0] < im.width and q[1] < im.height and o[q] in C and o.__setitem__(q, c)
def perahu():
    """Dua gambar: bagian dalam (di belakang tokoh) dan lambung depan. Telapak tokoh di y=30."""
    bl, d = L(150, 52); d.polygon([(12, 20), (136, 14), (130, 32), (24, 34)], fill="#5a3540"); d.polygon([(20, 26), (130, 22), (126, 32), (26, 34)], fill="#7d4a3c")
    for x in range(36, 124, 14): d.line((x, 24, x-2, 33), fill="#5a3540")
    dp, d = L(150, 52); d.polygon([(4, 16), (12, 20), (30, 29), (76, 31), (118, 27), (138, 12), (146, 6), (142, 18), (128, 40), (112, 47), (34, 47), (16, 36)], fill="#a8693f")
    d.polygon([(16, 36), (34, 47), (112, 47), (128, 40), (132, 34), (110, 41), (36, 41), (12, 29)], fill="#7d4a3c"); d.line([(4, 16), (12, 20), (30, 29), (76, 31), (118, 27), (138, 12), (146, 6)], fill="#d99a5c", width=2)
    d.line([(14, 29), (34, 37), (114, 37), (136, 24)], fill="#8c5638"); [R(d, x, 33, 1, 2, "#5a3540") for x in range(38, 118, 13)]
    serat(dp, ["#a8693f"], "#8c5638", "#c98a52", 3, False, .3); serat(dp, ["#7d4a3c"], "#63383a", "#96604a", 4, False, .3); serat(bl, ["#7d4a3c", "#5a3540"], "#4a2c38", "#96604a", 5, False, .2); d = ImageDraw.Draw(dp)
    d.line([(18, 38), (35, 44), (112, 44), (130, 34)], fill="#4f7f94"); d.line([(18, 39), (35, 45), (112, 45), (130, 35)], fill="#2f5a70")                          # garis cat
    for x, y in ((139, 11), (142, 9), (8, 18), (11, 20)): d.line((x, y, x-1, y+9), fill="#e6c48c"); d.line((x+1, y, x, y+9), fill="#a87a50")                       # lilitan tali haluan dan buritan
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
    [d.line((85+i*3, 32, 85+i*11, 57), fill="#6f5440") for i in range(-6, 7)]; R(d, 62, 22, 46, 7, "#6b4540"); R(d, 62, 22, 46, 2, "#c99a5a"); jerami(b, ["#8a6a48", "#c99a5a", "#6f5440"], 2); serat(b, ["#9c5a44"], "#7d4238", "#b8704e", 2, True, .5); d = ImageDraw.Draw(b)
    for x in (42, 59, 110, 127): R(d, x, 70, 9, 18, "#4a2c38"); [R(d, x+i, 70, 1, 18, "#c9744c") for i in (2, 5, 8)]; R(d, x, 78, 9, 1, "#c9744c")
    R(d, 30, 104, 110, 4, "#7d5548"); R(d, 30, 104, 110, 1, "#c98f6c"); [R(d, x, 98, 2, 7, "#8a4a40") for x in range(32, 140, 9) if not 68 < x < 100]; R(d, 31, 97, 38, 2, "#c9744c"); R(d, 101, 97, 38, 2, "#c9744c")
    for i in range(3): R(d, 72-i*2, 108+i*4, 26+i*4, 4, ("#b5a4a4", "#a39294", "#8f7f86")[i]); R(d, 72-i*2, 108+i*4, 26+i*4, 1, "#d6c8c0")
    for x in (64, 104): R(d, x, 60, 1, 6, "#33202c"); d.ellipse((x-3, 66, x+3, 75), fill="#f0a850"); R(d, x-1, 67, 2, 7, "#ffe2a4"); R(d, x-2, 65, 5, 1, "#33202c"); R(d, x-2, 75, 5, 1, "#33202c")
    for x in range(66, 105): y = 64+round(4*math.sin((x-66)/19*math.pi)**2); d.point((x, y), fill="#f3dcae"); d.point((x, y+1), fill="#b58a58"); (x-66) % 13 == 6 and [d.line((x, y+2, x+k, y+6), fill="#fffbe8") for k in (-1, 1)]
    [d.line((70+i*26, 12, 78+i*26, 24), fill="#8a5a48", width=2) or d.line((78+i*26, 12, 70+i*26, 24), fill="#8a5a48", width=2) for i in (0, 1)]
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
    im, d = L(w, 150); lampion(d, cx, 88, 22, 30, "#b9473f", "#d5624f"); R(d, cx-7, 86, 14, 3, "#d6a65c"); R(d, cx-7, 117, 14, 3, "#d6a65c"); F.append(im)
    G = ["#2c2a52", "#3c3a66", "#54517f", "#75729c", "#a09cc0"]; genting(F[4], [GENTENG, mix(GENTENG, GENTENG2, .4)], G, 24); genting(F[3], [GENTENG], G, 30); im = F[4]; d = ImageDraw.Draw(im)
    for x in range(cx-42, cx+42, 4): R(d, x, 14, 3, 4, "#8f8bb4"); R(d, x, 14, 3, 1, "#c0bcd8")
    for q in (-1, 1): R(d, cx+q*41-3, 7, 7, 12, "#54517f"); R(d, cx+q*41-3, 7, 2, 12, "#a09cc0"); R(d, cx+q*41-1, 11, 3, 3, "#f0b64e")
    d.polygon([(cx-22, 70), (cx, 50), (cx+22, 70)], fill="#a09cc0"); d.polygon([(cx-18, 70), (cx, 54), (cx+18, 70)], fill="#6b2c3c"); d.line((cx-18, 70, cx, 54, cx+18, 70), fill="#f0b64e"); d.ellipse((cx-4, 60, cx+4, 68), fill="#f0b64e"); d.ellipse((cx-2, 62, cx+2, 66), fill="#6b2c3c")
    im = F[1]; d = ImageDraw.Draw(im); [R(d, x+4, 88, 2, 42, "#6b2c3c") or R(d, x, 92, 6, 2, "#f0b64e") or R(d, x, 124, 6, 2, "#d6a65c") or R(d, x-2, 88, 10, 3, "#d5624f") for x in range(26, 164, 22)]
    im = F[2]; d = ImageDraw.Draw(im); R(d, 32, 92, 126, 1, "#d5624f"); [R(d, x, y, 14, 1, "#b98a63") for x in (34, 56, 122, 144) for y in (97, 108, 119, 129)]; R(d, 86, 104, 18, 30, "#fff0c0"); [R(d, x, 97, 1, 34, "#c98a54") for x in (81, 108)]; R(d, 78, 97, 34, 2, "#d6a65c"); R(d, 84, 127, 22, 7, "#7d3d4c"); [R(d, x, 127, 1, 5, "#33203a") for x in range(85, 106, 3)]; R(d, 84, 126, 22, 1, "#d6a65c")
    im = F[3]; d = ImageDraw.Draw(im); [R(d, x, 88, 2, 2, "#f0b64e") for x in range(20, 172, 7)]
    im = F[0]; d = ImageDraw.Draw(im); [R(d, 10+i*3, 148-i*3, w-20-i*6, 1, "#e6d8d4") for i in range(4)]; [R(d, x, 135, 1, 4, "#6f5c74") for x in range(28, 166, 13)]; R(d, 22, 134, 146, 1, "#cfc0c8")
    return F
def satu(F): o = Image.new("RGBA", F[0].size); [o.alpha_composite(f) for f in F]; return o
def tepi_api(im):
    """Cahaya api di tepi siluet: garis terang di sisi yang menghadap langit terbuka, meredup ke dalam, agar lepas dari tanah gelap."""
    o = im.copy(); q, p = im.load(), o.load(); w, h = im.size; gelap = lambda x, y: q[x, y][3] and sum(q[x, y][:3]) < 200; R_ = ("#e8803c", "#a8442f", "#5f2430")
    for y in range(h):
        for x in range(w):
            if not gelap(x, y): continue
            for k in range(3):
                if any(not (0 <= x+s*(k+1) < w) or not q[x+s*(k+1), y][3] for s in (-1, 1)) or (k < 2 and (y-k-1 < 0 or not q[x, y-k-1][3])): p[x, y] = K(R_[k]); break
    return o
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
            "naga_kepala": naga()[:1], "naga_ruas": naga()[1:3], "naga_ekor": naga()[3:], "zushi": zushi(), "gembok": [gembok()], "aula": aula(), "aula_siluet": [tepi_api(i) for i in reruntuhan(0)], "lampu_minyak": [lampu()], "tanda": emote(), **efek()}
def build():
    LT.mkdir(parents=True, exist_ok=True); BD.mkdir(parents=True, exist_ok=True); M = {"size": [W, H], "view": [180, 320], "origin": [70, 20], "ground_y": GY, "scenes": {}, "props": {}}
    for n, f in LATAR.items():
        M["scenes"][n] = []
        for i, (k, im, p) in enumerate(f()): q = f"{n}_{i}_{k}.png"; im.save(LT/q, optimize=True); M["scenes"][n].append({"file": q, "parallax": p})
    M["scenes"]["peta"][1].update(kota=KOTA, tokyo=TOKYO)
    for n, F in benda().items(): lembar(F).save(BD/f"{n}.png", optimize=True); M["props"][n] = {"w": F[0].width, "h": F[0].height, "frames": len(F)}
    (LT/"kisah.json").write_text(json.dumps(M, indent=1)+"\n"); return M
if __name__ == "__main__": m = build(); print(len(m["scenes"]), "latar,", sum(map(len, m["scenes"].values())), "lapisan,", len(m["props"]), "benda dan efek")
