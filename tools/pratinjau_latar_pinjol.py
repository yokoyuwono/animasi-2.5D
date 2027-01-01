"""Pratinjau latar kisah pinjol bersama tokohnya.
   python3 tools/pratinjau_latar_pinjol.py gambar   -> concepts/pinjol/latar_*.png
   python3 tools/pratinjau_latar_pinjol.py turun    -> concepts/pinjol/turun.mp4 (uji kamera menyusuri lubang)"""
import json, math, random, subprocess, sys
from pathlib import Path
from PIL import Image
import build_tokoh_pinjol as TK
ROOT = Path(__file__).resolve().parent.parent; LT, BD, KELUAR = ROOT/"assets/backgrounds/pinjol", ROOT/"assets/props/pinjol", ROOT/"concepts/pinjol"
M = json.loads((LT/"pinjol.json").read_text()); KL = TK.klip(); CACHE = {}
def F(tokoh, klip, i=0): return KL[tokoh, klip][0][i]
def lapis(f, k):
    if (f, k) not in CACHE: im = Image.open(LT/f).convert("RGBA"); CACHE[f, k] = im.resize((im.width*k, im.height*k), 0)
    return CACHE[f, k]
def benda(n, i): p = M["props"][n]; return Image.open(BD/f"{n}.png").convert("RGBA").crop((i*p["w"], 0, (i+1)*p["w"], p["h"]))
def lukis(adegan, cx, cy, isi=(), k=4):
    """Kamera berpusat di (cx, cy). isi = [(gambar, x, y)] koordinat dunia, pojok kiri atas."""
    o = Image.new("RGBA", (180*k, 320*k)); sudah = False
    def taruh():
        for im, x, y in isi: q = im.resize((im.width*k, im.height*k), 0); t = Image.new("RGBA", o.size); t.paste(q, (round((x-cx+90)*k), round((y-cy+160)*k))); o.alpha_composite(t)
    for l in M["scenes"][adegan]:
        p = l["parallax"]
        if p > 1 and not sudah and adegan != "atas": taruh(); sudah = True
        x, y = round((160+(cx-160)*p-90)*k), round((180+(cy-180)*p-160)*k); im = lapis(l["file"], k)
        if y < im.height: o.alpha_composite(im.crop((x, y, x+180*k, y+320*k)))
    sudah or taruh(); return o.convert("RGB")
def orang(t, klip, i, x, y): return (F(t, klip, i), x-48, y-72)
def gambar():
    KELUAR.mkdir(parents=True, exist_ok=True)
    def lembar(n, A): w, h = A[0].size; o = Image.new("RGB", (len(A)*(w+12)-12, h), "#17122a"); [o.paste(a, (i*(w+12), 0)) for i, a in enumerate(A)]; o.save(KELUAR/f"latar_{n}.png", optimize=True)
    lembar("gang", [lukis("gang", x, 180, t, 3) for x, t in ((100, ()), (160, [orang("danu", "diam", 0, 152, 306)]), (220, ()))])
    lembar("kamar", [lukis("kamar", x, 180, t, 3) for x, t in ((104, ()), (150, [orang("danu", "cemas", 0, 158, 304)]), (212, ()))])
    lembar("pendukung", [lukis("gang", 190, 180, [orang("ibu", "teror", 1, 196, 300)], 3), lukis("gang", 110, 180, [orang("bos", "teror", 1, 118, 300)], 3), lukis("lubang", 130, 200, [orang("ibu", "tali", 2, 82, 263)], 3)])
    lembar("lubang", [lukis("lubang", x, y, t, 3) for x, y, t in ((190, 200, [orang("penolong", "depan", 0, 250, 263)]), (165, 500, ()), (170, 800, ()), (150, 1150, [orang("danu", "gali", 1, 140, 1241)]))]+[lukis("atas", 160, 180, (), 3)])
def turun():
    fps, D = 60, 9; halus = lambda u: u*u*u*(u*(u*6-15)+10); r = random.Random(4)
    G = [(r.uniform(98, 222), r.uniform(0, D), r.randrange(12), r.uniform(0, 1)) for _ in range(34)]; B = {n: [benda(n, i) for i in range(12)] for n in ("gumpal", "gumpal_dalam")}
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "720x1280", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", KELUAR/"turun.mp4"], stdin=subprocess.PIPE)
    for n in range(fps*D):
        t = n/fps; u = halus(min(1, max(0, (t-.6)/(D-2)))); cy, cx = 190+(1150-190)*u, 160+8*math.sin(u*math.pi*2)-12*u; isi = []
        for x, t0, j, f in G:                                                                     # bongkah jatuh lebih cepat daripada kamera
            w = (t-t0+D) % D; y = 250+w*190+w*w*60
            if 262 < y < 1222: isi.append((B["gumpal" if y < 800 else "gumpal_dalam"][j//4*4+int(w*6+f*4) % 4], x-14, y-14))
        isi.append(orang("danu", "gali", (0, 0, 1, 2, 3, 4)[int(t*5) % 6], 140, 1241)); p.stdin.write(lukis("lubang", cx, cy, isi).tobytes())
    p.stdin.close(); p.wait()
if __name__ == "__main__": {"gambar": gambar, "turun": turun}[sys.argv[1] if len(sys.argv) > 1 else "gambar"]()
