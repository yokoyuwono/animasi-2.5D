"""Alat lukis latar: lapisan 320x360 (layar 180x320 di tengah), garis tanah y=260. Semua bentuk diberi cahaya lalu dibulatkan ke tangga warna."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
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
def rumpun(d, x, y, h, r, C):
    """Rumpun rumput: helai mekar dari satu pangkal, yang depan lebih terang."""
    n = max(5, h//2+2)
    for i in range(n):
        u = (i*2.0/(n-1)-1)*(.9 if i % 2 else .6); t = h*(1-.45*abs(u))*r.uniform(.8, 1.1); c = C[min(len(C)-1, i*len(C)//n)]
        P = [(round(x+u*h*.25*k/4+u*h*.65*(k/4)**2), round(y-t*k/4)) for k in range(5)]; d.line(P, fill=c); h > 9 and d.line([(a+1, b) for a, b in P[:3]], fill=c)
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
def papan(d, x0, y0, x1, y1, C, r, tegak=True, lebar=20):
    """Papan kayu berserat: C = (celah, gelap, dasar, terang)."""
    for i, a in enumerate(range(x0, x1, lebar) if tegak else range(y0, y1, lebar)):
        b = min(a+lebar, x1 if tegak else y1)-1; v = mix(C[2], C[1], .25*(i*7 % 3)/2)
        box = lambda p, q, u, v_, c: R(d, p, u, q-p, v_-u, c) if tegak else R(d, u, p, v_-u, q-p, c)
        s0, s1 = (y0, y1) if tegak else (x0, x1); box(a, b+1, s0, s1, v); box(b, b+1, s0, s1, C[0]); box(a, a+1, s0, s1, mix(v, C[3], .6))
        for _ in range((s1-s0)*lebar//420+1): p = r.randint(a+3, max(a+3, b-3)); u = r.randint(s0, s1); box(p, p+1, u, min(s1, u+r.randint(10, 46)), r.choice((C[1], C[1], mix(v, C[3], .4))))
        if i % 3 == 1 and lebar > 9:
            p, u = (a+b)//2, r.randint(s0+8, max(s0+9, s1-10)); e = (p-2, u-3, p+2, u+3) if tegak else (u-4, p-1, u+4, p+2); d.ellipse(e, outline=C[1]); d.point((p, u) if tegak else (u, p), fill=C[0])
