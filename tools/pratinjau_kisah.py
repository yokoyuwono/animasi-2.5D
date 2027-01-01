"""Susun aset kisah menjadi gambar adegan dan uji kamera halus.
   python3 tools/pratinjau_kisah.py gambar            -> concepts/kisah/*.png
   python3 tools/pratinjau_kisah.py kamera out.mp4    -> 6 detik sungai, 1080x1920, 60 fps"""
import json, math, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image
from build_kisah import satu
A = Path(__file__).resolve().parent.parent; M = json.loads((A/"assets/backgrounds/kisah/kisah.json").read_text()); KT = json.loads((A/"assets/characters/kisah/kisah.json").read_text())
@lru_cache(None)
def buka(p): return Image.open(A/p).convert("RGBA")
def B(n, k=0, balik=False):
    q = M["props"][n]; im = buka(f"assets/props/kisah/{n}.png").crop((k*q["w"], 0, k*q["w"]+q["w"], q["h"])); return im.transpose(0) if balik else im
def frame(c, t):
    s = t*24; n = sum(c["ticks"]); s = s % n if c["loop"] else min(s, n-.01)
    for i, q in enumerate(c["ticks"]):
        if s < q: return i
        s -= q
def O(n, klip, x, y, t=0, balik=False):
    """Tokoh dengan telapak di (x, y)."""
    if n in ("raka", "hana"): d = f"assets/characters/{n}_chibi/{n}_chibi"; c = json.loads((A/(d+".json")).read_text())["clips"][klip]; im = buka(d+"_sheet.png"); w, h, px = 64, 64, 34
    else: c = KT["characters"][n]["clips"][klip]; im = buka(f"assets/characters/kisah/{n}.png"); w, h, px = 96, 72, 48
    i = frame(c, t); im = im.crop((i*w, c["row"]*h, i*w+w, c["row"]*h+h)); im = im.transpose(0) if balik else im; return im, x-(w-px if balik else px), y-h
def latar(n, depan=None):
    """Lapisan latar; depan = indeks lapisan yang digambar setelah tokoh."""
    L = [(l["parallax"], buka("assets/backgrounds/kisah/"+l["file"]), 0, 0) for l in M["scenes"][n]]; return L if depan is None else (L[:depan], L[depan:])
def naga(t, x0=206, y0=150, n=40):
    P = []
    for i in range(n+8):
        u = i*6; P.append((x0-u*.3-44*math.sin(u*.03)*(.9+.1*math.sin(t)), y0-u*.42+13*math.sin(u*.05-t*2.2)))
    o = []
    for i in range(n-1, 2, -1):
        a = math.degrees(math.atan2(P[i-1][1]-P[i+1][1], P[i-1][0]-P[i+1][0])); im = B("naga_ruas", int(i in (9, 24))); k = min(1, .45+(n-i)*.07)
        if k < 1: im = im.resize((round(24*k), round(30*k)), 0)
        o.append((.6, im, P[i][0]-im.width/2, P[i][1]-im.height/2+3))
    e = B("naga_ekor"); a = math.degrees(math.atan2(P[n-2][1]-P[n+1][1], P[n-2][0]-P[n+1][0])); e = e.rotate(-a, 0, expand=True); o.insert(0, (.6, e, P[n+1][0]-e.width/2, P[n+1][1]-e.height/2)); return o+[(.6, B("naga_kepala"), P[2][0]-22, P[2][1]-26)]
def sungai(t, lempar=1.2):
    bl, dp = latar("sungai", 4); a = 1.6*math.sin(t*1.9); by = 250+a; s = t-lempar; o = bl+[(.3, B("bangau", int(t*7+i*1.3) % 4), 96+i*26+t*13, 92+i*11+3*math.sin(t*2+i)) for i in range(3)]
    o += [(1, B("riak", min(4, int(t*3) % 6)), 74, by+32)] if int(t*3) % 6 < 5 else []
    o += [(1, B("perahu_dalam"), 66, by-2), (1, *O("nelayan_b", "dayung", 102, by+26, t))]
    if s < 0: o.append((1, *O("nelayan_a", "diam", 148, by+26, t)))
    else: o.append((1, *O("nelayan_a", "lempar", 148, by+26, s)))
    o.append((1, B("perahu_depan"), 66, by-4))
    if s > .7:
        u = min(1, (s-.7)/.75); x, y = 142+62*u, 202-120*u*(1-u)+72*u; k = 1 if u < .25 else 2
        if u < 1: o.append((1, B("jala", k), x, y-10))
        elif s < 2.1: o.append((1, B("jala", 3), 206, 264+(s-1.45)*9))
        if 1.4 < s < 2: o.append((1, B("percik", min(5, int((s-1.4)*10))), 204, 260))
        if 1.45 < s < 3.2: o.append((1, B("riak", min(4, int((s-1.45)*3))), 196, 288))
    return o+dp
def adegan():
    t = .9; D = {}; D["03_lempar_jala"] = sungai(2.2)
    bl, dp = latar("bawah_air", 3); D["04_cahaya_di_jala"] = bl+[(1, B("ikan", k, f), x, y) for k, x, y, f in ((0, 92, 128, 1), (4, 204, 150, 0), (2, 82, 190, 1), (3, 214, 206, 0), (1, 104, 232, 1), (5, 196, 108, 0))]+[(1, B("jala", 5), 124, 146)]+[(1, B("kilau", k), x, y) for k, x, y in ((2, 118, 150), (1, 186, 162), (2, 178, 196), (0, 132, 206))]+dp
    bl, dp = latar("desa", 3); D["06_desa"] = bl+[(1, B("rumah", 1), 75, 124), (1, B("kuil_rumput", 3), 176, 242), (1, *O("kepala_desa", "sujud", 94, 286, 2)), (1, *O("anak_a", "susun", 162, 292, .6)), (1, *O("anak_b", "senang", 240, 292, .2, True))]+dp
    bl, dp = latar("hutan", 4); D["07_naga_emas"] = bl+[(1, B("pinus_sedang", 0), 74, 176), (1, B("pinus_besar", 1), 176, 148)]+naga(.5)+[(1, B("pinus_besar", 0), 56, 166), (1, B("pinus_sedang", 1), 150, 200)]+[(1, B("kilau", i % 3), 90+i*23 % 140, 90+i*37 % 110) for i in range(8)]+dp
    bl, dp = latar("kamar", 2); z = B("zushi", 1).crop((0, 0, 150, 214)).resize((75, 107), 0); D["08_mimpi_biksu"] = bl+[(1, z, 168, 138), (1, B("lampu_minyak"), 82, 236), (1, *O("biksu", "bangun", 132, 282, 2))]+[(1, B("kilau", i % 3), 150+i*17 % 70, 150+i*29 % 80) for i in range(6)]+dp
    bl, dp = latar("perang", 4); D["09_perang_1945"] = bl+[(1, B("aula_siluet", 1), 65, 118)]+[(1, B("bara", i % 4), 74+i*41 % 176, 40+i*67 % 200) for i in range(34)]+dp
    k = latar("peta"); D["10a_sumbangan"] = k+[(1, B("kilau", i % 3), x-7, y-7) for i, (x, y) in enumerate(M["scenes"]["peta"][1]["kota"])]+[(1, B("kilau", 2).resize((30, 30), 0), M["scenes"]["peta"][1]["tokyo"][0]-15, M["scenes"]["peta"][1]["tokyo"][1]-15)]
    F = [B("aula", i) for i in range(6)]; S_ = [(1, buka(f"assets/backgrounds/asakusa/lapis_{i}.png").crop((0, 0, 320, 320)), 0, 20) for i in (0, 1)]
    g = [(1, buka("assets/backgrounds/asakusa/lapis_4_kuil.png").crop((400, 230, 720, 320)), 0, 250)]
    D["10b_dibangun_lagi"] = S_+g+[(1, satu(F[:3]), 65, 112), (1, F[3], 65, 104), (1, F[4], 65, 62), (1, B("debu", 2), 60, 244), (1, B("debu", 2), 220, 244)]
    k = latar("altar"); D["01_altar"] = k+[(1, B("zushi", 0), 85, 62), (1, B("gembok"), 145, 166)]+[(1, B("kilau", i % 3), 84+i*43 % 150, 70+i*59 % 170) for i in range(9)]+[(1, *O("raka", "intip", 112, 338, .5))]
    D["11_intip"] = k+[(1, B("zushi", 0), 85, 62), (1, B("gembok"), 145, 166), (1, *O("raka", "tarik", 181, 332, .2)), (1, *O("hana", "tarik", 128, 334, .2))]
    return D
def lukis(o, cx=0.0, cy=0.0, s=1):
    """Kamera (cx, cy) dalam piksel seni, pecahan boleh. s=6: posisi dibulatkan ke piksel video, bukan piksel seni."""
    f = Image.new("RGBA", (180*s, 320*s), (0, 0, 0, 255))
    for p, im, x, y in o:
        q = besar(im, s); X, Y = round((x-70-cx*p)*s), round((y-20-cy*p)*s); a, b = max(0, -X), max(0, -Y)
        if X < f.width and Y < f.height and a < q.width and b < q.height: f.alpha_composite(q, (max(0, X), max(0, Y)), (a, b, min(q.width, a+f.width-max(0, X)), min(q.height, b+f.height-max(0, Y))))
    return f
CB = {}
def besar(im, s):
    if s == 1: return im
    k = (im.size, hash(im.tobytes())) if im.width < 300 else id(im)
    if k not in CB: CB[k] = im.resize((im.width*s, im.height*s), 0)
    return CB[k]
def halus(u): u = min(1, max(0, u)); return u*u*u*(u*(6*u-15)+10)
def jalur(t): return -34+68*halus(t/6), 8-14*halus(t/6)
def potong(a):
    i, n, out = a; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for k in range(i, n): t = k/60; p.stdin.write(lukis(sungai(t), *jalur(t), 6).convert("RGB").tobytes())
    p.stdin.close(); assert p.wait() == 0; return out
if __name__ == "__main__":
    if sys.argv[1] == "gambar":
        D = adegan(); T = A/"concepts/kisah"; T.mkdir(parents=True, exist_ok=True); N = sorted(D); w = Image.new("RGB", (5*184-4, 2*324-4), "#1c1226")
        for i, n in enumerate(N): f = lukis(D[n]).convert("RGB"); f.resize((1080, 1920), 0).save(T/f"{n}.png", optimize=True); w.paste(f, (i % 5*184, i//5*324))
        w.resize((w.width*2, w.height*2), 0).save(T/"semua_adegan.png", optimize=True)
    else:
        out = Path(sys.argv[2]); J = [(i*90, i*90+90, f"{out}.{i}.mp4") for i in range(4)]
        with ProcessPoolExecutor(4) as ex: F = list(ex.map(potong, J))
        d = Path(f"{out}.txt"); d.write_text("".join(f"file '{Path(f).resolve()}'\n" for f in F)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d), "-c", "copy", "-movflags", "+faststart", str(out)], check=True); [Path(f).unlink() for f in (*F, d)]
