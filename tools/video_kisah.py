"""Video kisah Senso-ji, 60 detik, 1080x1920, 60 fps. Kamera selalu bergeser atau mendekat ke benda yang sedang dijelaskan.
   python3 tools/video_kisah.py cek                 -> periksa kamera (lapisan tidak habis, gerak tidak patah)
   python3 tools/video_kisah.py lembar out.png t... -> lembar kontak pada detik tertentu
   python3 tools/video_kisah.py video out.mp4 [suara.wav]
   Perlu: pip install opencv-python-headless"""
import math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw
import json
import pratinjau_kisah as P
from build_kisah import K, kasumi, satu
from huruf_piksel import GL, lebar
cv2.setNumThreads(1); FPS, LW, LH, U = 60, 1080, 1920, 6
B, PO = lru_cache(None)(P.B), P.O; buka = P.buka; M = P.M; KOTA, TOKYO = M["scenes"]["peta"][1]["kota"], M["scenes"]["peta"][1]["tokyo"]
@lru_cache(None)
def _O(n, klip, i, balik): return PO(n, klip, 0, 0, i/24, balik)
def O(n, klip, x, y, t=0, balik=False): im, a, b = _O(n, klip, max(0, int(t*24+1e-6)), balik); return im, x+a, y+b
P.B, P.O = B, O
PL = P.latar
@lru_cache(None)
def alang(): q = buka("assets/backgrounds/kisah/sungai_4_alang.png").copy(); q.paste((0, 0, 0, 0), (150, 0, 320, 360)); return q          # rumpun kanan dibuang: menutupi jala
def lapis(n, depan=None):
    q = PL(n, depan); return (q[0], [(1.5, alang(), 0, 0)]) if n == "sungai" and depan else q
P.latar = lapis
def u_(t, a, b): return min(1, max(0, (t-a)/(b-a)))
def halus(t, a=0, b=1): u = u_(t, a, b); return u*u*u*(u*(6*u-15)+10)
def jatuh(t, a, d=.32):
    """0 ke 1, dengan pantulan kecil saat mendarat."""
    u = u_(t, a, a+d); return u*u if u < 1 else 1-.05*math.exp(-(t-a-d)*14)*abs(math.sin((t-a-d)*22))

# ---------- alat gambar ----------
CB = {}
def naik(im):
    """Gambar dibesarkan 6x tajam dan alfa dikalikan; pengambilan halus memberi tepi bersih pada zoom berapa pun."""
    q = CB.get(id(im))
    if q is None:
        if len(CB) > 400: CB.clear()
        a = np.asarray(im); a = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge" if min(im.size) >= 300 else "constant"); a = a.copy(); a[..., :3] = (a[..., :3].astype(np.uint16)*a[..., 3:]//255).astype(np.uint8)
        q = CB[id(im)] = (im, np.repeat(np.repeat(a, UP, 0), UP, 1))
    return q[1]
UP = U
class Kanvas:
    def __init__(s, k=1.0): s.w, s.h, s.k = round(LW*k), round(LH*k), k; s.f = np.zeros((s.h, s.w, 3), np.uint8)
    def titik(s, kam, x, y, p=1):
        cx, cy, z = kam; m = U*z*s.k; return s.w/2+((x-160)-(cx-160)*p)*m, s.h/2+((y-180)-(cy-180)*p)*m, m
    def gambar(s, kam, p, im, x, y, a=1.0, skala=1.0, tambah=False):
        if a <= .004: return
        if skala != 1: x, y = x+im.width*(1-skala)/2, y+im.height*(1-skala)                                           # tumbuh dari alas
        X, Y, m = s.titik(kam, x, y, p); m *= skala; q = naik(im); r = m/UP; X -= m; Y -= m; W, H = q.shape[1]*r, q.shape[0]*r
        x0, y0, x1, y1 = max(0, math.floor(X)), max(0, math.floor(Y)), min(s.w, math.ceil(X+W)), min(s.h, math.ceil(Y+H))
        if x1 <= x0 or y1 <= y0 or r <= 0: return
        v = cv2.warpAffine(q, np.float32([[r, 0, X-x0+(r-1)/2], [0, r, Y-y0+(r-1)/2]]), (x1-x0, y1-y0), flags=cv2.INTER_LINEAR if r > .7 else cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT); d = s.f[y0:y1, x0:x1]
        if tambah: cv2.add(d, cv2.convertScaleAbs(v[..., :3], alpha=a), d); return
        if a < 1: v = cv2.convertScaleAbs(v, alpha=a)
        i = cv2.cvtColor(255-v[..., 3], cv2.COLOR_GRAY2BGR); cv2.add(cv2.multiply(d, i, scale=1/255), v[..., :3], d)
    def warna(s, c):
        """Kalikan seluruh gambar dengan warna (suasana waktu)."""
        if c != (1, 1, 1): s.f = cv2.multiply(s.f, np.array([*c, 0], np.float64))
    def tempel(s, q, X, Y, a=1.0):
        """q = RGBA alfa-terkali, ukuran video."""
        if s.k != 1: q = cv2.resize(q, None, fx=s.k, fy=s.k, interpolation=cv2.INTER_AREA)
        X, Y = round(X*s.k), round(Y*s.k); x0, y0, x1, y1 = max(0, X), max(0, Y), min(s.w, X+q.shape[1]), min(s.h, Y+q.shape[0])
        if x1 <= x0 or y1 <= y0 or a <= .004: return
        v = q[y0-Y:y1-Y, x0-X:x1-X]; d = s.f[y0:y1, x0:x1]
        if a < 1: v = cv2.convertScaleAbs(v, alpha=a)
        cv2.add(cv2.multiply(d, cv2.cvtColor(255-v[..., 3], cv2.COLOR_GRAY2BGR), scale=1/255), v[..., :3], d)
@lru_cache(None)
def sinar(r, c="#ffcf70", n=6):
    """Cahaya bulat bertingkat dengan tepi dither, untuk ditambahkan."""
    y, x = np.mgrid[-r:r, -r:r]+.5; d = np.hypot(x, y)/r; by = np.tile(np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16-.47, (r//2+1, r//2+1))[:2*r, :2*r]
    v = np.clip(np.floor((1-d)*n+by*.9+.3), 0, n)/n; a = np.zeros((2*r, 2*r, 4), np.uint8); a[..., :3] = (np.array(K(c)[:3])*(v**1.3)[..., None]).astype(np.uint8); a[..., 3] = 255; return Image.fromarray(a, "RGBA")
def nyala(x, y, r, c="#ffcf70", a=1.0, p=1): return (p, sinar(r, c), x-r, y-r, dict(a=a, tambah=True))
@lru_cache(None)
def polos(c): return Image.new("RGBA", (320, 120), c)
@lru_cache(None)
def bayang(w):
    im = Image.new("RGBA", (w, 7)); d = ImageDraw.Draw(im); d.ellipse((0, 1, w-1, 5), fill=(36, 16, 40, 110)); return im
def orang(n, klip, x, y, t=0, balik=False, w=30, a=1.0): return [(1, bayang(w), x-w/2, y-4, dict(a=a)), (1, *O(n, klip, x, y, t, balik), dict(a=a))]
@lru_cache(None)
def setengah(n, k): q = B(n, k); q = q.crop((0, 0, 150, 214)) if n == "zushi" else q; return q.resize((q.width//2, q.height//2), 0)

# ---------- teks ----------
def huruf(t, c):
    w = lebar(t); m = np.zeros((9, w), bool); x = 0
    for k in t:
        if k == " ": x += 3; continue
        for j, r in enumerate(GL[k]):
            for i, q in enumerate(r):
                if q == "#": m[j, x+i] = True
        x += len(GL[k][0])+1
    return m
def _tebal(m): q = m.copy(); q[1:] |= m[:-1]; q[:-1] |= m[1:]; q[:, 1:] |= q[:, :-1].copy(); q[:, :-1] |= q[:, 1:].copy(); return q
@lru_cache(None)
def teks(t, s=8, c="#fff6e0", c2="#ffcf5c", lebar_maks=118):
    """Kata kunci diapit *bintang* berwarna emas. Garis tepi gelap 1 piksel huruf."""
    K_, on = [], False
    for w in t.split():
        a = on or w.startswith("*"); on = (on or w.startswith("*")) and not w.rstrip(".,!?:").endswith("*"); K_.append((w.replace("*", ""), a))
    lb = lambda b: sum(lebar(q)+6 for q, _ in b)-6; n = len(K_); potong = min(range(1, n), key=lambda i: max(lb(K_[:i]), lb(K_[i:]))) if lb(K_) > lebar_maks else n
    L = [b for b in (K_[:potong], K_[potong:]) if b]; W = max(map(lb, L))+12; H = len(L)*13+5; m, e, o = np.zeros((H, W), bool), np.zeros((H, W), bool), np.zeros((H, W, 4), np.uint8)
    for j, b in enumerate(L):
        x = (W-lb(b))//2; p, q, y = x-5, x+lb(b)+5, j*13+1; o[y:y+14, p+1:q-1] = o[y+1:y+13, p:q] = [22, 8, 28, 196]                  # pita gelap di belakang huruf
        for w, a in b: g = huruf(w, None); (e if a else m)[y+3:y+12, x:x+g.shape[1]] |= g; x += g.shape[1]+6
    g = _tebal(m | e); o[g] = K("#1b0a22"); o[m] = K(c); o[e] = K(c2); return np.repeat(np.repeat(o, s, 0), s, 1)
@lru_cache(None)
def papan(t, s=6, c="#f6e2bf", tinta="#3a1a34", tepi="#33082a", garis="#d9a24c"):
    """Papan nama kecil bergaya jendela permainan."""
    g = huruf(t, None); W, H = g.shape[1]+12, 17; im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, W-1, H-1), 2, fill=tepi); d.rounded_rectangle((1, 1, W-2, H-2), 2, fill=garis); d.rectangle((2, 2, W-3, H-3), fill=c)
    o = np.array(im); o[5:14, 6:6+g.shape[1]][g] = K(tinta); return np.repeat(np.repeat(o, s, 0), s, 1)
def label(k, kam, t, x, y, a, b, t0, dx=0, dy=-26, p=1):
    """Papan nama yang menunjuk titik (x, y) di dunia dan ikut kamera; muncul antara a dan b."""
    e = halus(t0, a, a+.22)*(1-halus(t0, b-.18, b))
    if e <= 0: return
    X, Y, m = k.titik(kam, x, y, p); X, Y = X/k.k, Y/k.k; q = papan(t); w, h = q.shape[1], q.shape[0]; px = min(LW-40-w, max(40, X+dx*6-w/2)); py = Y+dy*6-h-(1-e)*18; n = max(1, round((Y-py-h)/6)); g = np.zeros((n*6, 18, 4), np.uint8); g[:] = K("#33082a"); g[:, 6:12] = K("#ffe2a0")
    k.tempel(g, min(px+w-40, max(px+22, X-9)), py+h-6, e); k.tempel(q, px, py, e)

# ---------- adegan: tiap fungsi mengembalikan isi dunia pada detik lokal t ----------
def kilau(t, P_, laju=3.0): return [(1, B("kilau", int(t*laju*2+i*1.7) % 4), x-7, y-7) for i, (x, y) in enumerate(P_) if math.sin(t*laju+i*2.1) > -.1]
def a_altar(t): return lapis("altar")+[nyala(160, 170, 120, "#6b3a10", .5+.08*math.sin(t*2))]
def lilin(t): return [nyala(x, 231, 30, "#c8742c", .5+.12*math.sin(t*9+x)+.06*math.sin(t*23+x)) for x in (80, 240)]
def a1(t):
    k = .5+.5*math.sin(t*2.4); return a_altar(t)+[(1, B("zushi", 0), 85, 62)]+[nyala(160, 168, 46, "#a8701c", .25+.25*k*halus(t, .8, 2.6))]+[(1, B("gembok"), 145, 166)]+lilin(t)+kilau(t, [(103, 92), (222, 110), (96, 200), (226, 214), (186, 150)])+([(1, B("kilau", min(3, int((t-2.7)*9) % 5)), 160, 163)] if 2.7 < t < 3.25 else [])
LJ = ("lapis_0", 0), ("lapis_1", .08), ("lapis_2", .2), ("lapis_3", .45), ("lapis_4_kuil", 1), ("lapis_5", 1.25)
@lru_cache(None)
def halaman(f, s):
    q = buka(f"assets/backgrounds/asakusa/{f}.png"); x = round(270*s-70) % 720; o = Image.new("RGBA", (320, 360)); w = Image.new("RGBA", (1440, 320)); w.paste(q, (0, 0)); w.paste(q, (720, 0)); w = w.crop((x, 0, x+320, 320)); o.paste(w, (0, 20))
    if s == 0: o.paste(w.crop((0, 0, 320, 1)).resize((320, 20)), (0, 0))
    if s == 1: o.paste(w.crop((0, 300, 320, 320)), (0, 340))
    return o
def a2(t):
    L_ = [(s, halaman(f, s), 0, 0) for f, s in LJ]; q = L_[:5]+[nyala(160, 224, 44, "#b8702c", .5), nyala(94, 212, 20, "#a8642c", .5), nyala(226, 212, 20, "#a8642c", .5)]
    r = orang("raka", "kaget", 132, 290, t-.5) if .5 < t < 1.0 else orang("raka", "bicara", 132, 290, t) if 1.0 <= t < 1.75 else orang("raka", "idle", 132, 290, t)
    h = orang("hana", "bicara", 182, 290, t, True) if 2.1 < t < 3.9 else orang("hana", "idle", 182, 290, t+.5, True)
    return q+h+r+([(1, B("tanda", 1), 135, 207-3*abs(math.sin((t-.5)*5)))] if .55 < t < 1.9 else [])+L_[5:]
def a3(t): return P.sungai(t, 3.1)
def a4(t):
    bl, dp = lapis("bawah_air", 3); g = halus(t, 1.9, 2.9); y = 40+112*(1-(1-u_(t, 0, 2.0))**2)+2*math.sin(t*2); x = 160+5*math.sin(t*2.2)*(1-g); o = list(bl)
    for i, (k, fx, fy, v) in enumerate(((0, 96, 136, 9), (4, 214, 150, -8), (2, 84, 196, 12), (3, 226, 214, -10), (1, 108, 236, 8), (5, 204, 108, -11))): lari = 46*halus(t, 2.0, 3.2)*(1 if fx > 160 else -1); o.append((1, B("ikan", k, 1 if (v > 0) != (abs(lari) > 2 and fx < 160) else 0), fx+v*(t-1.5)+lari, fy+3*math.sin(t*2.4+i)))
    o += [nyala(x, y+32, 118, "#a07a34", .75*g*(1+.07*math.sin(t*5))), nyala(x, y+32, 54, "#f0c060", .6*g)]
    o += [(1, B("jala", 4), x-36, y, dict(a=1-g)), (1, B("jala", 5), x-36, y, dict(a=g))]+[(1, gelembung(1+i % 3), x-30+i*17 % 60, y+20-((t*34+i*23) % 130)) for i in range(9)]
    return o+(kilau(t, [(x-36, y+10), (x+38, y+18), (x-28, y+58), (x+32, y+64)]) if g > .5 else [])+dp
@lru_cache(None)
def gelembung(r): im = Image.new("RGBA", (2*r+3, 2*r+3)); d = ImageDraw.Draw(im); d.ellipse((0, 0, 2*r, 2*r), outline="#c8f0e0"); d.point((r-1, 1), fill="#ffffff"); return im
def tarik_jala(t, kaget=9.0):
    """Jala ditarik naik dan ternyata bercahaya lagi. Jala di kanan haluan, cahaya makin terang."""
    bl, dp = lapis("sungai", 4); a = 1.6*math.sin(t*1.9); by = 250+a; g = halus(t, .5, 1.3); k = t > kaget; q = "kaget" if k else "tarik"; jy = 262-34*halus(t, .35, kaget+.1 if kaget < 9 else 1.9); dx = 0 if k else 1.2*math.sin(t*16)
    o = bl+[(1, B("riak", int(t*6) % 5), 176, by+36), (1, B("perahu_dalam"), 66, by-2), (1, *O("nelayan_b", q if k else "dayung", 102, by+26, t)), (1, *O("nelayan_a", q, 148+dx, by+26, t)), (1, B("perahu_depan"), 66, by-4)]
    o += [nyala(212, jy+30, 120, "#a07030", .62*g), nyala(212, jy+30, 48, "#f0c060", .55*g), (1, B("jala", 4), 176, jy, dict(a=1-g)), (1, B("jala", 5), 176, jy, dict(a=g)), (1, B("riak", int(t*5) % 5), 172, 300)]
    if k: o += [(1, B("tanda", 0), x, y-4*abs(math.sin((t-kaget)*7))*math.exp(-(t-kaget)*2)) for x, y in ((98, by-51), (146, by-56))]
    return o+kilau(t, [(190, jy+8), (236, jy+16), (186, jy+54), (240, jy+50)])*(g > .6)+dp
def a5(t):
    if t < 2.1: return P.sungai(1.2+t*1.45, 1.3)
    if t < 4.3: return tarik_jala(t-2.1)
    return tarik_jala(t-4.3, .95)
def s5(t):
    """Suasana waktu: siang, senja, malam."""
    return (1, 1, 1) if t < 2.1 else (.93, .74, .86) if t < 4.3 else (.5, .58, .92)
def a6(t):
    bl, dp = lapis("desa", 3); k = halus(t, 3.75, 4.35); jy = 232; jalan = t < 1.45; x = 56+46*u_(t, 0, 1.45); o = list(bl)
    o += [(1, B("rumah", 0), 75, 124, dict(a=1)), (1, B("rumah", 1), 75, 124, dict(a=k)), nyala(160, 206, 60, "#a8742c", .55*k)]
    if 3.6 < t < 4.7: o += [(1, B("debu", min(2, int((t-3.6)*4))), q, 226+i % 2*6, dict(a=.75*(1-u_(t, 4.1, 4.7)))) for i, q in enumerate((66, 92, 196, 224))]
    o += orang("nelayan_a", "diam", 234, 274, t+.4, True, 36)+orang("nelayan_b", "diam", 207, 290, t, True, 36)+[nyala(172, jy+32, 62, "#a07030", .6+.05*math.sin(t*5)), (1, B("jala", 5), 136, jy)]
    o += orang("kepala_desa", "jalan", x, 288, t, w=34) if jalan else orang("kepala_desa", "sujud", x, 288, t-1.45, w=40 if t < 2.4 else 70)
    return o+kilau(t, [(150, 244), (196, 250), (148, 280)])+(kilau(t, [(104, 150), (216, 150), (160, 132), (130, 200), (192, 200)]) if k > .5 else [])+dp
PN = [("besar", 0, 62, 262, .25), ("sedang", 1, 112, 268, .45), ("besar", 1, 150, 264, .7), ("sedang", 0, 196, 272, .9), ("besar", 0, 234, 264, 1.1), ("sedang", 1, 278, 270, 1.3), ("sedang", 0, 88, 288, 1.0), ("besar", 1, 256, 290, 1.55)]
def a7(t):
    bl, dp = lapis("hutan", 4); o = [bl[0], bl[1], (.5, polos("#24443f"), 0, 236), (bl[2][0], bl[2][1], 0, 46*(1-halus(t, 0, 2.0))), bl[3]]
    d = halus(t, 2.4, 4.6); nx, ny = 84+118*d, -46+190*d
    naga = P.naga(t*1.6, nx, ny) if t > 2.3 else []; o += naga+([nyala(nx, ny, 60, "#8a5a20", .6*min(1, d*3), .6)] if naga else [])
    for n, k, x, y, a in PN:
        u = u_(t, a, a+.5); s = 0 if u <= 0 else (1+1.9*(u-1)**3+.9*(u-1)**2) if u < 1 else 1                       # tumbuh lalu sedikit melenting
        if s > .03: im = B("pinus_"+n, k); o.append((1, im, x-im.width/2, y-im.height, dict(skala=s)))
        if 0 < t-a < .6: o.append((1, B("debu", min(2, int((t-a)*6))), x-20, y-20, dict(a=.6*(1-u_(t, a+.25, a+.6)))))
    return o+(kilau(t, [(90, 120), (150, 90), (220, 130), (250, 170), (110, 190)]) if t > 3 else [])+dp
def a8(t):
    bl, dp = lapis("kamar", 2); tutup = u_(t, 3.65, 4.35); f = 3 if t < 3.65 else max(0, 3-int(tutup*3.99)); g = (1 if f else 0)*(f/3)*1; m = halus(t, .7, 1.5)
    z = [(1, setengah("zushi", f), 168, 138), nyala(205, 198, 66, "#8a5a20", .7*g*m), nyala(205, 198, 30, "#d09038", .4*g*m)]
    b = [(1, *O("biksu", "tidur", 152, 290, t+.2))] if t < 1.75 else [(1, *O("biksu", "bangun", 152, 290, (t-1.75)*1.55))] if t < 3.4 else [(1, *O("biksu", "doa", 152, 290, t-3.4))]
    if t > 4.38: y = 184-22*(1-jatuh(t, 4.38, .2)); z.append((1, setengah("gembok", 0), 205-7.5, y+6))
    return bl+z+[(1, B("lampu_minyak"), 82, 236), nyala(91, 244, 46, "#8a4a1c", .5+.1*math.sin(t*8))]+b+(kilau(t, [(176, 160), (236, 168), (182, 226), (230, 222)]) if t < 3.7 else [(1, B("kilau", int((t-4.6)*10) % 4), 210, 186)] if 4.6 < t < 5.0 else [])+dp
def a9(t):
    bl, dp = lapis("perang", 4); api = .5+.1*math.sin(t*11)+.07*math.sin(t*23); o = list(bl)+[nyala(160, 210, 130, "#8a3414", api)]
    k1, k2 = halus(t, 1.5, 1.9), u_(t, 2.7, 3.6)**2; gy = 1.2*math.sin(t*50) if 2.5 < t < 3.6 else 0
    if t < 3.6: o += ([(1, B("aula_siluet", 1), 65+gy, 118+112*k2)] if k1 else [])+[(1, B("aula_siluet", 0), 65, 118, dict(a=1-k1))]
    if t > 2.7: o += [bl[3], (1, B("aula_siluet", 2), 65, 118)]                                                          # atap ambles ke balik sisa dinding
    return o+[(1+.15*(i % 3), B("bara", (i+int(t*5)) % 4), 40+(i*41+8*math.sin(t*1.5+i)+t*7) % 240, 300-(i*67+t*(26+i % 5*7)) % 290) for i in range(44)]+dp
def a10(t):
    """Peta: tiap kota menyala lalu mengirim setitik cahaya ke Tokyo."""
    o = lapis("peta"); g = 0
    for i, (x, y) in enumerate(KOTA):
        a = .1+i*.075; u = u_(t, a+.25, a+1.05)
        if t > a: o += [nyala(x, y, 11, "#c08430", .8), (1, B("kilau", min(3, 1+int((t-a)*7) % 3)), x-7, y-7)]
        if 0 < u < 1:
            e = u*u*(3-2*u)
            for j in range(4): v = max(0, e-j*.045); o.append((1, butir(2 if j == 0 else 1), x+(TOKYO[0]-x)*v-1, y+(TOKYO[1]-y)*v-30*math.sin(math.pi*v)*(1 if i % 2 else .6)-1, dict(a=1-j*.22)))
        g += u >= 1
    g /= len(KOTA); return o+[nyala(*TOKYO, 34, "#d09038", .15+.85*g), nyala(*TOKYO, 14, "#ffe090", g), (1, B("kilau", 2+int(t*6) % 2), TOKYO[0]-7, TOKYO[1]-7)]
@lru_cache(None)
def butir(r): im = Image.new("RGBA", (2*r, 2*r), "#fff3c0"); return im
AU = [(0, .1), (1, .38), (2, .66), (3, .98), (4, 1.34), (5, 1.62)]
def a11(t):
    o = [(s, halaman(f, s), 0, 0) for f, s in LJ[:3]]+[(1, lantai(), 0, 250)]
    for k, a in AU: u = jatuh(t, a, .3); o += [(1, B("aula", k), 65, 112-150*(1-u))] if t > a else []
    for k, a in AU[:5]:
        v = t-a-.3
        if 0 < v < .5: o += [(1, B("debu", min(2, int(v*7))), q, (244, 236, 232, 190, 158)[k], dict(a=.8*(1-u_(v, .2, .5)))) for q in (56, 224)]
    return o+([nyala(160, 232, 50, "#b8803c", .6*halus(t, 1.7, 2.2))]+kilau(t, [(90, 140), (230, 140), (160, 120), (116, 200), (206, 200)]) if t > 1.7 else [])
@lru_cache(None)
def lantai(): q = buka("assets/backgrounds/asakusa/lapis_4_kuil.png").crop((400, 230, 720, 320)); o = Image.new("RGBA", (320, 110)); o.paste(q, (0, 0)); o.paste(q.crop((0, 70, 320, 90)), (0, 90)); return o
def a12(t):
    o = a_altar(t)+[(1, B("zushi", 0), 85, 62), (1, B("gembok"), 145, 166)]+lilin(t)+kilau(t, [(103, 92), (222, 110), (96, 200), (226, 214), (186, 150)]); y = 326; s = 120*halus(t, 3.95, 5.35)
    r = orang("raka", "doa", 192, y, .55+t) if t < 1.15 else orang("raka", "endap", 192-24*u_(t, 1.15, 2.0), y, t, True) if t < 2.0 else orang("raka", "intip", 168, y, t-2.0) if t < 3.4 else orang("raka", "kaget", 168, y, t-3.4) if t < 3.75 else orang("raka", "tarik", 168-s, y, t)
    h = orang("hana", "doa", 128, y+2, .5+t) if t < 2.9 else orang("hana", "kaget", 128-13*halus(t, 3.3, 3.7), y+2, t-2.9) if t < 3.75 else orang("hana", "tarik", 115-s, y+2, t)
    return o+r+h+([(1, B("tanda", 0), 121, y-82-4*abs(math.sin((t-2.9)*7)))] if 2.95 < t < 3.7 else [])

# ---------- jadwal: (mulai, lama, isi, kunci kamera (t, x, y, zoom), peralihan masuk) ----------
def bulan(z=2.2):
    """Kamera kamar yang menaruh bulan jendela tepat di tempat bulan hutan terakhir."""
    cx, cy, zz = JADWAL_[6][3][-1][1:]; sx = ((214-160)-(cx-160)*.08)*zz; sy = ((78-180)-(cy-180)*.08)*zz; return 160+((127-160)-sx/z)/.7, 180+((117-180)-sy/z)/.7, z
JADWAL_ = [
 (0, 4, a1, [(0, 160, 182, 1), (.5, 160, 182, 1.03), (3.0, 160, 180, 2.35), (4.2, 160, 181, 2.6)], ("pudar", .25)),
 (4, 4, a2, [(0, 160, 204, 1.2), (.8, 148, 238, 1.72), (1.7, 146, 239, 1.78), (2.6, 172, 238, 1.95), (3.6, 174, 238, 2.0), (4.6, 166, 222, 1.5)], ("pudar", .3)),
 (8, 6, a3, [(-.5, 104, 168, 1.5), (1.7, 122, 178, 1.48), (2.5, 126, 230, 1.9), (3.4, 130, 232, 1.9), (4.55, 198, 240, 1.75), (6.2, 226, 282, 2.9)], ("awan", 1.5)),
 (14, 5, a4, [(0, 160, 142, 1.6), (1.7, 160, 176, 1.5), (3.2, 160, 181, 2.35), (5.2, 160, 183, 2.65)], ("pudar", .45)),
 (19, 7, a5, None, ("pudar", .3)),
 (26, 6, a6, [(-.4, 204, 234, 1.6), (.3, 196, 236, 1.65), (1.5, 120, 240, 1.9), (2.9, 120, 246, 2.15), (4.0, 164, 194, 1.13), (4.7, 163, 192, 1.15), (6.2, 160, 204, 1.7)], ("awan", 1.5)),
 (32, 5.4, a7, [(0, 104, 226, 1.6), (2.0, 206, 224, 1.55), (3.0, 180, 168, 1.3), (4.1, 160, 172, 1.12), (5.7, 176, 178, 1.3)], ("pudar", .5)),
 (37.4, 5.6, a8, None, ("pudar", .6)),
 (43, 5, a9, [(0, 160, 178, 1.02), (1.3, 160, 176, 1.12), (2.7, 160, 168, 1.3), (3.6, 160, 200, 1.36), (5.4, 160, 184, 1.08)], ("pudar", .5)),
 (48, 3, a10, [(0, 200, 146, 2.1), (1.0, 166, 204, 1.75), (1.7, 150, 220, 1.75), (3.2, 184, 229, 4.2)], ("pudar", .6)),
 (51, 3, a11, [(0, 160, 222, 1.75), (1.5, 160, 184, 1.08), (2.0, 160, 184, 1.1), (3.3, 160, 228, 2.9)], ("pudar", .35)),
 (54, 6, a12, [(0, 160, 232, 1.45), (1.0, 160, 252, 1.7), (2.3, 164, 258, 1.95), (3.1, 148, 257, 1.9), (4.1, 136, 246, 1.55), (5.45, 160, 182, 1), (6.5, 160, 182, 1)], ("pudar", .35)),
]
K5 = [[(-.3, 132, 226, 1.5), (1.05, 190, 236, 1.6), (2.3, 218, 262, 2.1)], [(0, 184, 236, 1.35), (1.3, 196, 246, 1.9), (2.4, 200, 248, 2.05)], [(0, 200, 248, 2.05), (.9, 190, 242, 1.9), (1.7, 168, 228, 1.27), (2.8, 168, 228, 1.33)]]
def _pchip(X, Y, q):
    X, Y = np.array(X, float), np.array(Y, float); h = np.diff(X); d = np.diff(Y)/h; m = np.zeros(len(X))
    for i in range(1, len(X)-1):
        if d[i-1]*d[i] > 0: w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (w1+w2)/(w1/d[i-1]+w2/d[i])
    i = np.clip(np.searchsorted(X, q, "right")-1, 0, len(h)-1); s = np.clip((q-X[i])/h[i], 0, 1); return Y[i]*(1+2*s)*(1-s)**2+h[i]*m[i]*s*(1-s)**2+Y[i+1]*s*s*(3-2*s)+h[i]*m[i+1]*s*s*(s-1)
@lru_cache(None)
def jalur(i, bagian=0):
    """Lintasan kamera per 1/60 detik dari t=-1: melewati kunci tanpa berhenti mendadak, lalu dihaluskan (sigma 0,13 detik)."""
    k = K5[bagian] if i == 4 else JADWAL_[i][3]
    if i == 7: b = bulan(); k = [(0, *b), (.15, *b), (1.0, 148, 250, 1.75), (1.7, 149, 250, 1.9), (3.2, 156, 244, 1.9), (4.15, 202, 204, 2.15), (6.0, 205, 199, 2.5)]
    q = np.arange(-60, 541)/60; T = [a[0] for a in k]; g = np.exp(-.5*(np.arange(-30, 31)/7.8)**2); g /= g.sum(); o = []
    for j in (1, 2, 3): y = [math.log(a[3]) if j == 3 else a[j] for a in k]; v = _pchip(T, y, q); v = np.convolve(np.pad(v, 30, mode="edge"), g, "valid"); o.append(np.exp(v) if j == 3 else v)
    return np.stack(o, 1)
def kamera(i, t):
    b = 0
    if i == 4: b = 0 if t < 2.1 else 1 if t < 4.3 else 2; t -= (0, 2.1, 4.3)[b]
    q = jalur(i, b); u = min(len(q)-1.001, max(0, (t+1)*60)); j = int(u); return tuple(q[j]*(1-u+j)+q[j+1]*(u-j))

# ---------- narasi: (mulai, selesai, teks, pembicara) dan papan nama ----------
NARASI = [(.15, 1.75, "Di kuil ini ada patung", ""), (1.8, 3.85, "yang *tak boleh dilihat* siapa pun.", ""), (4.5, 5.75, "Hah? Kenapa?", "RAKA"), (5.95, 7.5, "Ceritanya hampir *1.400 tahun* lalu.", "HANA"),
 (8.6, 10.6, "Tahun *628*, dua nelayan bersaudara", ""), (10.7, 13.7, "menebar jala di *Sungai Sumida.*", ""), (14.3, 16.1, "Yang tersangkut *bukan ikan,*", ""), (16.3, 18.7, "tapi sebuah *patung.*", ""),
 (19.15, 20.95, "Mereka lempar lagi,", ""), (21.2, 23.1, "pindah tempat,", ""), (23.5, 25.45, "eh, patung itu *muncul terus!*", ""), (26.6, 27.75, "Kepala desa mengenalinya", ""), (27.85, 29.5, "sebagai *Kannon,* sosok welas asih.", ""), (29.6, 31.7, "Rumahnya pun *dijadikan kuil.*", ""),
 (32.2, 34.1, "Konon, *seribu pinus* tumbuh dalam semalam,", ""), (34.3, 37.0, "lalu *naga emas* turun dari langit.", ""), (37.7, 39.5, "Lalu seorang biksu *bermimpi:*", ""), (39.6, 41.5, "patung itu harus *disembunyikan.*", ""), (41.7, 42.85, "*Sampai sekarang.*", ""),
 (43.5, 45.5, "Tahun *1945,* aula utamanya", ""), (45.6, 47.6, "*hancur* karena perang.", ""), (48.3, 50.8, "Tapi orang dari *seluruh Jepang* menyumbang,", ""), (51.1, 53.7, "dan tahun *1958* ia *berdiri lagi.*", ""), (56.0, 57.3, "Intip sedikit, boleh?", "RAKA"), (57.45, 58.7, "*Raka!*", "HANA")]
def papan_nama(k, i, t, kam):
    L = lambda *a, **b: label(k, kam, *a, t, **b)
    if i == 2: label(k, kam, "Takenari, adik", 101, 213, 2.2, 3.7, t, dx=-4, dy=-5); label(k, kam, "Hamanari, kakak", 150, 208, 2.4, 3.7, t, dx=14, dy=-5)
    if i == 5: label(k, kam, "Haji no Nakatomo", 112, 250, 1.9, 3.4, t, dy=-14)
    if i == 7: label(k, kam, "Biksu Shokai, tahun 645", 126, 246, .95, 2.2, t, dx=14, dy=-7)
    if i == 8: label(k, kam, "10 Maret 1945", 160, 150, .7, 2.5, t, dy=-14)
    if i == 9: label(k, kam, "Asakusa, Tokyo", *TOKYO, 1.45, 2.8, t, dy=-14)
def lukis_adegan(i, t, k):
    c = Kanvas(k); kam = kamera(i, t)
    for it in JADWAL_[i][2](max(0, t)): c.gambar(kam, *it[:4], **(it[4] if len(it) > 4 else {}))
    if i == 4:
        c.warna(s5(t))
        if t >= 4.3: j = tarik_jala(t-4.3, .95); [c.gambar(kam, *it[:4], a=it[4]["a"]*.55, tambah=True) for it in j if len(it) > 4 and it[4].get("tambah")]
        if 2.1 <= t < 4.3: c.f = cv2.flip(c.f, 1)
        for b in (2.1, 4.3):
            if abs(t-b) < .16: c.f = cv2.convertScaleAbs(c.f, alpha=abs(t-b)/.16)
    papan_nama(c, i, t, kam); return c
@lru_cache(None)
def awan():
    o = []
    for i in range(18): im = Image.new("RGBA", (400, 46)); kasumi(ImageDraw.Draw(im), 12+i*11 % 23, 2, 372-i*29 % 40, ("#f9e3b0", "#f2cf90", "#fdeecb")[i*2 % 3], ("#c98a3c", "#b87a38", "#d9a24c")[i % 3], 4); o.append(im)
    return o
def frame(n, k=1.0):
    t = n/FPS; i = max(j for j, q in enumerate(JADWAL_) if q[0] <= t+1e-9); a, d, _, _, (jenis, lama) = JADWAL_[i]; c = None
    for j in (i, i+1):                                                                                             # peralihan berpusat di batas adegan
        if 0 < j < len(JADWAL_):
            b, (jn, lm) = JADWAL_[j][0], JADWAL_[j][4]; h = lm/2
            if abs(t-b) < h:
                u = (t-b+h)/lm
                if jn == "pudar": x, y = lukis_adegan(j-1, t-JADWAL_[j-1][0], k), lukis_adegan(j, t-b, k); e = halus(u); x.f = cv2.addWeighted(x.f, 1-e, y.f, e, 0); c = x
                else:
                    c = lukis_adegan(j-1 if u < .5 else j, t-JADWAL_[j-1 if u < .5 else j][0], k); g = halus(min(1, (1-abs(2*u-1))*1.08))
                    for q, im in enumerate(awan()): s = -1 if q % 2 else 1; c.gambar((160, 180, 1), 1, im, -38+s*(330 if u < .5 else -330)*(1-g)*(1+.08*(q % 3)), 8+(q*7 % 18)*18.5)
    if c is None: c = lukis_adegan(i, t-a, k)
    for a, b, s, w in NARASI:
        if a <= t < b:
            e = halus(t, a, a+.16)*(1-halus(t, b-.12, b)); q = teks(s, 9 if w else 8); y = (1330 if "naga" in s else 330)+(1-e)*26; c.tempel(q, (LW-q.shape[1])/2, y, e)
            if w: p = papan(w, 6, "#f6e2bf", "#a51e2e" if w == "RAKA" else "#1f6b73"); c.tempel(p, (LW-p.shape[1])/2, y-p.shape[0]+14, e)
    return c.f
def cek():
    G = 0; lalu = None; cepat = 0; sentak = 0
    for n in range(60*FPS):
        t = n/FPS; i = max(j for j, q in enumerate(JADWAL_) if q[0] <= t+1e-9); u = t-JADWAL_[i][0]; cx, cy, z = kamera(i, u)
        for it in JADWAL_[i][2](u):
            if it[1].size == (320, 360):
                p = it[0]; a = (160-abs(cx-160)*p)-90/z; b = (180-abs(cy-180)*p)-160/z-(20 if JADWAL_[i][2] in (a2,) and p not in (0, 1) else 0)
                if min(a, b) < 0 and p <= 1: G += 1; print(f"detik {t:.2f} adegan {i+1}: lapisan {p} habis ({a:.1f}, {b:.1f})") if n % 6 == 0 else None
                elif min(a, b) < -8 and n % 12 == 0: print(f"  catatan detik {t:.2f} adegan {i+1}: lapisan depan {p} ({a:.1f}, {b:.1f})")
        potong = (i, 0 if i != 4 else (u >= 2.1)+(u >= 4.3)); v = (cx, cy, z)
        if lalu and lalu[0] == potong:
            a = lalu[1]; d = np.array([(cx-a[0])*6*z, (cy-a[1])*6*z, math.log(z/a[2])*960]); cepat = max(cepat, abs(d).max())
            if lalu[2] is not None: s = abs(d-lalu[2]).max(); sentak = max(sentak, s)
            lalu = (potong, v, d)
        else: lalu = (potong, v, None)
    print(f"gerak terbesar {cepat:.1f} piksel video per frame, perubahan gerak terbesar {sentak:.2f}"); return G
def bagian(a):
    i, n, out = a; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW}x{LH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "22", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for k in range(i, n): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out
if __name__ == "__main__":
    if sys.argv[1] == "satu": Image.fromarray(frame(round(float(sys.argv[3])*FPS))).save(sys.argv[2])
    if sys.argv[1] == "cek": sys.exit(bool(cek()))
    if sys.argv[1] == "lembar":
        T = [float(q) for q in sys.argv[3:]]; kol = 6; w = Image.new("RGB", (kol*274-4, math.ceil(len(T)/kol)*484-4), "#000")
        with ProcessPoolExecutor(4) as ex: F = list(ex.map(frame, [round(q*FPS) for q in T], [.25]*len(T)))
        for j, f in enumerate(F): w.paste(Image.fromarray(f), (j % kol*274, j//kol*484))
        w.save(sys.argv[2])
    if sys.argv[1] == "video":
        out = sys.argv[2]; N = 60*FPS; C = 24; Q = [(j*N//C, (j+1)*N//C, f"{out}.{j:02d}.mp4") for j in range(C)]
        with ProcessPoolExecutor(os.cpu_count()) as ex: F = list(ex.map(bagian, Q))
        open(out+".txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in F)); s = sys.argv[3:4]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out+".txt", *(["-i", s[0], "-c:a", "aac", "-b:a", "192k"] if s else []), "-c:v", "copy", "-t", "60", "-movflags", "+faststart", out], check=True); [os.remove(f) for f in F+[out+".txt"]]
