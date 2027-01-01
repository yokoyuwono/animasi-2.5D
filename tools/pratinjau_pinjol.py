"""Lembar konsep dan GIF tokoh pinjol: python3 tools/pratinjau_pinjol.py -> concepts/pinjol/"""
from pathlib import Path
from PIL import Image, ImageDraw
import build_tokoh_pinjol as Q
from huruf_piksel import lebar, tulis
OUT = Path(__file__).resolve().parent.parent/"concepts/pinjol"; OUT.mkdir(parents=True, exist_ok=True); K = Q.build()
SEL = [("danu", "diam", "Danu, kurir"), ("danu", "cemas", "Butuh dana cepat"), ("danu", "gali", "Terus menggali"), ("penolong", "depan", "Dari depan: menolong"), ("penolong", "belakang", "Dari belakang: sekop"), ("penolong", "asli", "Topeng lepas")]
SEL2 = [("ibu", "diam", "Ibu Danu"), ("ibu", "teror", "Ibu ikut diteror"), ("ibu", "tali", "Ibu mengulur tali"), ("danu", "diam", "Danu, utama"), ("bos", "diam", "Bos gudang"), ("bos", "teror", "Bos ikut diteror")]
W, H = 112, 104
def lembar(t, SEL=SEL):
    o = Image.new("RGB", (W*3, H*2), "#2a1a3c"); d = ImageDraw.Draw(o)
    for i, (n, c, j) in enumerate(SEL):
        x, y = i%3*W, i//3*H; F, T, _ = K[n, c]; u = t % sum(T); k = 0
        while u >= T[k]: u -= T[k]; k += 1
        d.rectangle((x+2, y+2, x+W-3, y+H-3), fill="#8d86a6" if n != "penolong" else "#6c5c8e"); d.rectangle((x+2, y+82, x+W-3, y+H-3), fill="#5b4a6e"); d.ellipse((x+38, y+80, x+78, y+86), fill="#45365a")
        o.paste(F[k], (x+8, y+11), F[k]); tulis(d, x+(W-lebar(j))//2, y+89, j, "#fff6e0", "#2a1a3c")
    return o
for nama, D in (("tokoh", SEL), ("pendukung", SEL2)):
    lembar(0, D).resize((W*18, H*12), 0).save(OUT/f"{nama}.png"); F = [lembar(t, D).resize((W*12, H*8), 0) for t in range(0, 120, 2)]
    p = F[0].quantize(200, dither=0); F = [f.quantize(palette=p, dither=0) for f in F]; F[0].save(OUT/f"{nama}.gif", save_all=True, append_images=F[1:], duration=83, loop=0)
