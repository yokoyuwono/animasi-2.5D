"""Bangun demo/index.html (satu file mandiri) dari demo/template.html dan aset. Jalankan: python3 tools/build_demo.py"""
import base64, io, json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
import build_raka, build_raka_iso

ROOT = Path(__file__).resolve().parent.parent
def uri(im):
    b = io.BytesIO(); im.save(b, "PNG", optimize=True); return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()

def layers(H=180, HZ=112):
    """Latar tampak samping; lebar tile 96/192/288/384 untuk kecepatan 1/2/3/4 px per frame."""
    tau = 2*math.pi; rnd = random.Random(4)
    sky = Image.new("RGBA", (320, H)); d = ImageDraw.Draw(sky)
    for i, k in enumerate(("#3b3a6b","#5a4a80","#86598c","#b96f8c","#e59383","#f7bf8c")): d.rectangle((0, i*19, 320, i*19+19), fill=k)
    d.ellipse((222, 48, 262, 88), fill="#ffe3b0")
    def ridge(w, fn, col, hi):
        t = Image.new("RGBA", (w, H)); d = ImageDraw.Draw(t)
        for x in range(w): y = round(fn(x)); d.line((x, y, x, H), fill=col); d.point((x, y), fill=hi)
        return t, d
    far, _ = ridge(96, lambda x: 88-14*abs(math.sin(tau*x/96))-7*abs(math.sin(tau*x/48+1)), "#8a6496", "#a87aa2")
    mid, d = ridge(192, lambda x: 100-5*math.sin(tau*x/192)-3*math.sin(tau*3*x/192), "#5a4d7e", "#6f5c8e")
    for x in range(8, 192, 23):
        y, h = 100-5*math.sin(tau*x/192), rnd.randint(16, 26)
        for j in range(h): w = j*6//h; d.line((x-w, y-h+j, x+w, y-h+j), fill="#4a4272")
    gnd = Image.new("RGBA", (288, H)); d = ImageDraw.Draw(gnd)
    d.rectangle((0, HZ, 288, H), fill="#4d6b63"); d.rectangle((0, HZ, 288, HZ+1), fill="#7fa07a")
    d.rectangle((0, 134, 288, 164), fill="#a8876b"); d.line((0, 134, 288, 134), fill="#c9a884"); d.rectangle((0, 164, 288, 165), fill="#6b5550")
    for _ in range(70): x, y = rnd.randint(2, 283), rnd.choice((rnd.randint(116, 131), rnd.randint(168, 177))); d.line((x, y, x+2, y), fill="#6a8c70")
    for _ in range(30): x, y = rnd.randint(2, 283), rnd.randint(137, 161); d.line((x, y, x+3, y), fill="#8c6e5a")
    fore = Image.new("RGBA", (384, H)); d = ImageDraw.Draw(fore)
    for x0 in (30, 150, 285):
        for k in range(-14, 15, 2): h = int(16-abs(k)*.7+rnd.randint(0, 4)); d.line((x0+k, H, x0+k+k//5, H-h), fill="#221c38", width=2)
    return dict(sky=sky, far=far, mid=mid, gnd=gnd, fore=fore)

def dummy():
    im = Image.new("RGBA", (64, 64)); d = ImageDraw.Draw(im)
    d.rectangle((30, 44, 33, 58), fill="#74404f"); d.rectangle((22, 30, 41, 32), fill="#74404f")
    d.rounded_rectangle((26, 26, 37, 47), 3, fill="#c9a884"); d.rectangle((27, 28, 29, 45), fill="#a8876b"); d.rectangle((26, 36, 37, 37), fill="#a52a45")
    d.ellipse((25, 13, 38, 26), fill="#c9a884"); d.rectangle((27, 17, 28, 23), fill="#a8876b")
    for x in (30, 34): d.point([(x, 18), (x+2, 18), (x+1, 19), (x, 20), (x+2, 20)], fill="#1f1a2e")
    return build_raka.outline(im)
def sign():
    im = Image.new("RGBA", (64, 64)); d = ImageDraw.Draw(im)
    d.rectangle((30, 20, 33, 58), fill="#74404f"); d.line((33, 20, 33, 58), fill="#b0644f"); d.rectangle((23, 10, 40, 22), fill="#ffd6a5"); d.rectangle((23, 20, 40, 22), fill="#f0a878")
    d.line((27, 15, 36, 15), fill="#74404f"); d.point([(34, 13), (35, 14), (35, 16), (34, 17)], fill="#74404f")
    return build_raka.outline(im)

if __name__ == "__main__":
    _, side, _ = build_raka.build(); _, T, iso = build_raka_iso.build()
    img = {"side": side, "iso": iso, **layers(), **T, "dummy": dummy(), "sign": sign()}
    A = ROOT/"assets/characters/raka"
    data = {"side": json.loads((A/"raka.json").read_text()), "iso": json.loads((A/"iso/raka_iso.json").read_text())}
    t = (ROOT/"demo/template.html").read_text()
    t = t.replace("/*IMG*/{}", json.dumps({k: uri(v) for k, v in img.items()})).replace("/*DATA*/{}", json.dumps(data, separators=(",", ":")))
    (ROOT/"demo/index.html").write_text(t); print("OK: demo/index.html", len(t)//1024, "KB")
