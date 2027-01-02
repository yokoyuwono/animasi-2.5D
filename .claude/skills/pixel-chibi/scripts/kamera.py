"""Mesin video: kamera halus per piksel video di atas dunia piksel, teks, pemeriksaan, dan render paralel. Contoh pakai: contoh/adegan.py.
Dunia: lapisan 320x360, titik tengah kamera (160, 180), satu piksel seni = 6 piksel video pada zoom 1. Parallax p: 0 diam, 1 tanah, >1 di depan tokoh.
Perlu: pip install numpy pillow opencv-python-headless; ffmpeg di PATH."""
import json, math, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
from huruf import GL, lebar
from latar import K
cv2.setNumThreads(1); U = UP = 6
def u_(t, a, b): return min(1, max(0, (t-a)/(b-a)))
def halus(t, a=0, b=1): u = u_(t, a, b); return u*u*u*(u*(6*u-15)+10)
def jatuh(t, a, d=.32):
    """0 ke 1, dengan pantulan kecil saat mendarat."""
    u = u_(t, a, a+d); return u*u if u < 1 else 1-.05*math.exp(-(t-a-d)*14)*abs(math.sin((t-a-d)*22))

CB = {}
def naik(im):
    """Gambar dibesarkan 6x tajam dan alfa dikalikan; pengambilan halus memberi tepi bersih pada zoom berapa pun."""
    q = CB.get(id(im))
    if q is None:
        if len(CB) > 400: CB.clear()
        a = np.asarray(im); a = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge" if min(im.size) >= 300 else "constant"); a = a.copy(); a[..., :3] = (a[..., :3].astype(np.uint16)*a[..., 3:]//255).astype(np.uint8)
        q = CB[id(im)] = (im, np.repeat(np.repeat(a, UP, 0), UP, 1))
    return q[1]
class Kanvas:
    def __init__(s, k=1.0, ukuran=(1080, 1920), tengah=(160, 180)):
        s.W, s.H = ukuran; s.w, s.h, s.k = round(s.W*k), round(s.H*k), k; s.tx, s.ty = tengah; s.f = np.zeros((s.h, s.w, 3), np.uint8)
    def titik(s, kam, x, y, p=1):
        cx, cy, z = kam; m = U*z*s.k; return s.w/2+((x-s.tx)-(cx-s.tx)*p)*m, s.h/2+((y-s.ty)-(cy-s.ty)*p)*m, m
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
def bayang(w):
    im = Image.new("RGBA", (w, 7)); d = ImageDraw.Draw(im); d.ellipse((0, 1, w-1, 5), fill=(36, 16, 40, 110)); return im

# ---------- tokoh ----------
class Tokoh:
    """Lembar dari piksel.simpan(). tokoh(klip, x, y, t) = daftar isi dunia: bayangan + frame pada detik t; (x, y) = titik di tengah telapak."""
    def __init__(s, berkas):
        p = Path(berkas); s.m = json.loads(p.read_text()); q = Image.open(p.parent/s.m["file"]).convert("RGBA"); s.w, s.h = s.m["frame"]["w"], s.m["frame"]["h"]; s.F = {}
        for k, c in s.m["clips"].items():
            F = [q.crop((i*s.w, c["row"]*s.h, (i+1)*s.w, (c["row"]+1)*s.h)) for i in range(len(c["ticks"]))]; s.F[k] = (F, [f.transpose(Image.FLIP_LEFT_RIGHT) for f in F])
    def ke(s, klip, t):
        c = s.m["clips"][klip]; T = c["ticks"]; q = int(max(0, t)*1000/s.m["tick_ms"]+1e-6); q = q % sum(T) if c["loop"] else min(q, sum(T)-1); i = 0
        while q >= T[i]: q -= T[i]; i += 1
        return i
    def __call__(s, klip, x, y, t=0, balik=False, bayangan=32, **o):
        """balik = hadap kiri; o: a (kebeningan), skala."""
        return ([(1, bayang(bayangan), x-bayangan/2, y-4, {k: v for k, v in o.items() if k == "a"})] if bayangan else [])+[(1, s.F[klip][bool(balik)][s.ke(klip, t)], x-s.w/2, y-s.h, o)]

# ---------- teks ----------
def huruf(t):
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
        for w, a in b: g = huruf(w); (e if a else m)[y+3:y+12, x:x+g.shape[1]] |= g; x += g.shape[1]+6
    g = _tebal(m | e); o[g] = K("#1b0a22"); o[m] = K(c); o[e] = K(c2); return np.repeat(np.repeat(o, s, 0), s, 1)
@lru_cache(None)
def papan(t, s=6, c="#f6e2bf", tinta="#3a1a34", tepi="#33082a", garis="#d9a24c"):
    """Papan nama kecil bergaya jendela permainan."""
    g = huruf(t); W, H = g.shape[1]+12, 17; im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, W-1, H-1), 2, fill=tepi); d.rounded_rectangle((1, 1, W-2, H-2), 2, fill=garis); d.rectangle((2, 2, W-3, H-3), fill=c)
    o = np.array(im); o[5:14, 6:6+g.shape[1]][g] = K(tinta); return np.repeat(np.repeat(o, s, 0), s, 1)
def label(k, kam, t, x, y, a, b, t0, dx=0, dy=-26, p=1):
    """Papan nama yang menunjuk titik (x, y) di dunia dan ikut kamera; muncul antara a dan b."""
    e = halus(t0, a, a+.22)*(1-halus(t0, b-.18, b))
    if e <= 0: return
    X, Y, m = k.titik(kam, x, y, p); X, Y = X/k.k, Y/k.k; q = papan(t); w, h = q.shape[1], q.shape[0]; px = min(k.W-40-w, max(40, X+dx*6-w/2)); py = Y+dy*6-h-(1-e)*18; n = max(1, round((Y-py-h)/6)); g = np.zeros((n*6, 18, 4), np.uint8); g[:] = K("#33082a"); g[:, 6:12] = K("#ffe2a0")
    k.tempel(g, min(px+w-40, max(px+22, X-9)), py+h-6, e); k.tempel(q, px, py, e)

# ---------- film ----------
def _pchip(X, Y, q):
    X, Y = np.array(X, float), np.array(Y, float); h = np.diff(X); d = np.diff(Y)/h; m = np.zeros(len(X))
    for i in range(1, len(X)-1):
        if d[i-1]*d[i] > 0: w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (w1+w2)/(w1/d[i-1]+w2/d[i])
    i = np.clip(np.searchsorted(X, q, "right")-1, 0, len(h)-1); s = np.clip((q-X[i])/h[i], 0, 1); return Y[i]*(1+2*s)*(1-s)**2+h[i]*m[i]*s*(1-s)**2+Y[i+1]*s*s*(3-2*s)+h[i]*m[i+1]*s*s*(s-1)
class Film:
    """adegan = daftar dict: mulai (detik), isi(t) -> daftar (p, gambar, x, y[, dict(a, skala, tambah)]) atau fungsi(kanvas, kam),
         kamera = [(t, x, y, zoom), ...] detik lokal; pudar = lama peralihan masuk; atas(kanvas, kam, t) = teks/angka di atas gambar.
       narasi = daftar (mulai, selesai, "teks dengan *kata kunci*"[, y])."""
    def __init__(s, adegan, narasi=(), durasi=60, fps=60, ukuran=(1080, 1920), tengah=(160, 180), y_narasi=300):
        s.A, s.narasi, s.durasi, s.fps, s.ukuran, s.tengah, s.y = adegan, narasi, durasi, fps, ukuran, tengah, y_narasi; s._j = {}
        assert adegan[0]["mulai"] == 0 and all(a["mulai"] < b["mulai"] for a, b in zip(adegan, adegan[1:])), "adegan harus urut dan mulai dari 0"
    def akhir(s, i): return s.A[i+1]["mulai"] if i+1 < len(s.A) else s.durasi
    def jalur(s, i):
        """Lintasan per 1/60 detik dari t=-1: melewati kunci tanpa berhenti mendadak, lalu dihaluskan."""
        if i not in s._j:
            k = s.A[i]["kamera"]; k = k if len(k) > 1 else [k[0], (k[0][0]+1, *k[0][1:])]; q = np.arange(-60, round((s.akhir(i)-s.A[i]["mulai"]+1)*60)+1)/60; T = [a[0] for a in k]; g = np.exp(-.5*(np.arange(-36, 37)/s.A[i].get("halus", 9))**2); g /= g.sum(); o = []
            for j in (1, 2, 3): v = _pchip(T, [math.log(a[3]) if j == 3 else a[j] for a in k], np.clip(q, T[0], T[-1])); v = np.convolve(np.pad(v, 36, mode="edge"), g, "valid"); o.append(np.exp(v) if j == 3 else v)
            s._j[i] = np.stack(o, 1)
        return s._j[i]
    def kamera(s, i, t): q = s.jalur(i); u = min(len(q)-1.001, max(0, (t+1)*60)); j = int(u); return tuple(q[j]*(1-u+j)+q[j+1]*(u-j))
    def lukis(s, i, t, k, dasar=None, teks_=True):
        c = Kanvas(k, s.ukuran, s.tengah); kam = s.kamera(i, t); a = s.A[i]
        if dasar: c.f[:] = dasar
        for it in a["isi"](max(0, t)): it(c, kam) if callable(it) else c.gambar(kam, *it[:4], **(it[4] if len(it) > 4 else {}))
        if teks_ and a.get("atas"): a["atas"](c, kam, t)
        return c
    def ke(s, t): return max(j for j, a in enumerate(s.A) if a["mulai"] <= t+1e-9)
    def frame(s, n, k=1.0):
        t = n/s.fps; i = s.ke(t); c = None
        for j in (i, i+1):
            if 0 < j < len(s.A) and abs(t-s.A[j]["mulai"]) < s.A[j].get("pudar", .35)/2:
                m = s.A[j]["mulai"]; e = halus((t-m)/s.A[j].get("pudar", .35)+.5); x, y = s.lukis(j-1, t-s.A[j-1]["mulai"], k), s.lukis(j, t-m, k); x.f = cv2.addWeighted(x.f, 1-e, y.f, e, 0); c = x
        c = c or s.lukis(i, t-s.A[i]["mulai"], k)
        for a, b, w, *y in s.narasi:
            if a <= t < b: e = halus(t, a, a+.16)*(1-halus(t, b-.12, b)); q = teks(w); c.tempel(q, (s.ukuran[0]-q.shape[1])/2, (y or [s.y])[0]+(1-e)*26, e)
        return c.f
    def cek(s, cepat=45, sentak=1.6):
        """Celah latar (dilukis di atas magenta), kecepatan dan perubahan gerak kamera, teks yang keluar layar."""
        G = []; M = (0, 0); S = (0, 0)
        for i, a in enumerate(s.A):
            n = round((s.akhir(i)-a["mulai"])*60); J = s.jalur(i)[60:60+n]; z = J[:, 2:]; d = np.diff(np.hstack([J[:, :2], np.log(z)]), axis=0)*np.hstack([U*z[1:], U*z[1:], np.full((n-1, 1), 960.)])
            if len(d): q = np.abs(d).max(1); M = max(M, (q.max(), a["mulai"]+q.argmax()/60))
            if len(d) > 1: q = np.abs(np.diff(d, axis=0)).max(1); S = max(S, (q.max(), a["mulai"]+q.argmax()/60))
            bolong = [t for t in np.arange(0, n/60, .1) if (s.lukis(i, t, .1, (255, 0, 255), False).f == (255, 0, 255)).all(2).sum() > 3]
            if bolong: G.append(f"adegan {i+1}: latar tidak menutup layar pada detik {a['mulai']+bolong[0]:.1f} sampai {a['mulai']+bolong[-1]:.1f}")
        if M[0] > cepat: G.append(f"kamera terlalu cepat: {M[0]:.0f} px/frame di detik {M[1]:.1f} (batas {cepat})")
        if S[0] > sentak: G.append(f"kamera menyentak: {S[0]:.2f} di detik {S[1]:.1f} (batas {sentak})")
        for a, b, w, *_ in s.narasi:
            if teks(w).shape[1] > s.ukuran[0]-40: G.append(f"teks terlalu lebar: {w}")
            if (b-a)*17 < len(w.replace("*", "")): G.append(f"teks terlalu singkat untuk dibaca ({b-a:.1f} detik): {w}")
        print("\n".join("GAGAL "+g for g in G) or "Lolos", f"\ngerak terbesar {M[0]:.1f} px/frame di {M[1]:.1f} s, perubahan gerak terbesar {S[0]:.2f} di {S[1]:.1f} s"); return bool(G)
    def main(s, a=None):
        """cek | lembar keluar.png [detik...] | satu keluar.png detik | video keluar.mp4 [suara.wav]"""
        a = a or sys.argv[1:]; N = round(s.durasi*s.fps); inti = os.cpu_count() or 2; diri = [sys.executable, os.path.abspath(sys.argv[0])]
        def banyak(P):
            with ThreadPoolExecutor(inti) as ex: list(ex.map(lambda q: subprocess.run(diri+[str(x) for x in q], check=True), P))
        if not a: sys.exit(Film.main.__doc__)
        if a[0] in ("lembar", "video"): [s.lukis(i, 0, .1) for i in range(len(s.A))]                         # kesalahan muncul sekali di sini, bukan dari tiap proses
        if a[0] == "cek": sys.exit(s.cek())
        if a[0] == "satu": Image.fromarray(s.frame(round(float(a[2])*s.fps))).save(a[1])
        if a[0] == "_kecil": [np.save(f"{a[1]}/{j}.npy", s.frame(min(N-1, round(float(t)*s.fps)), .25)) for j, t in (q.split(":") for q in a[2:])]
        if a[0] == "lembar":
            T = [float(q) for q in a[2:]] or [(j+.5)*s.durasi/24 for j in range(24)]; w, h = round(s.ukuran[0]*.25)+4, round(s.ukuran[1]*.25)+4; kol = min(8, len(T))
            with tempfile.TemporaryDirectory() as d:
                Q = [f"{j}:{t}" for j, t in enumerate(T)]; banyak([["_kecil", d, *Q[j::inti]] for j in range(min(inti, len(Q)))]); o = Image.new("RGB", (kol*w, math.ceil(len(T)/kol)*h))
                for j in range(len(T)): o.paste(Image.fromarray(np.load(f"{d}/{j}.npy")), (j % kol*w, j//kol*h))
            o.save(a[1])
        if a[0] == "_bagian":
            p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % s.ukuran, "-r", str(s.fps), "-i", "-", "-c:v", "libx264", "-crf", "22", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", a[3]], stdin=subprocess.PIPE)
            for n in range(int(a[1]), int(a[2])): p.stdin.write(s.frame(n).tobytes())
            p.stdin.close(); sys.exit(p.wait())
        if a[0] == "video":
            with tempfile.TemporaryDirectory() as d:
                B = min(N, inti*6); banyak([["_bagian", j*N//B, (j+1)*N//B, f"{d}/{j:03d}.mp4"] for j in range(B)]); Path(d, "isi.txt").write_text("".join(f"file '{j:03d}.mp4'\n" for j in range(B))); w = a[2:3]
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/isi.txt", *(["-i", w[0], "-c:a", "aac", "-b:a", "192k"] if w else []), "-c:v", "copy", "-t", str(s.durasi), "-movflags", "+faststart", a[1]], check=True)
