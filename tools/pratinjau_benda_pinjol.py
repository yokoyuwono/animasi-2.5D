"""Pratinjau benda pinjol: python3 tools/pratinjau_benda_pinjol.py -> concepts/pinjol/benda*.png dan benda.gif"""
from PIL import Image, ImageDraw
import build_benda_pinjol as N
from huruf_piksel import tulis
from pratinjau_latar_pinjol import KELUAR, F, lukis, orang
D = N.build(); A = N.LAYAR.index
def taruh(n, i, x, y): return D[n][i], x, y
def danu_diam(i=0): return orang("danu", "diam", i % 8, 220, 312)
def gang(t): return lukis("gang", 164, 180, [taruh("paket", 0, 80, 182), taruh("motor", 0, 82, 232), taruh("asap", t % 8, 114, 214), danu_diam(t//3)], 3)
def kamar(l, isi=()): return lukis("kamar", 150, 180, [orang("danu", "cemas", 0, 98, 306), taruh("ponsel_besar", A(l), 128, 92), *isi], 3)
def tali(): return lukis("lubang", 150, 1130, [*[taruh("tali", 0, 167, y) for y in range(966, 1180, 32)], taruh("tali_ujung", 0, 150, 1190), orang("danu", "diam", 0, 128, 1241)], 3)
def lembar(n, L): w, h = L[0].size; o = Image.new("RGB", (len(L)*(w+12)-12, h), "#17122a"); [o.paste(a, (i*(w+12), 0)) for i, a in enumerate(L)]; o.save(KELUAR/f"{n}.png", optimize=True)
def rinci():
    o = Image.new("RGBA", (452, 262), "#8d86a6"); x = y = b = 0
    for im in D["motor"]+D["asap"][::4]+D["paket"]+D["foto"]+D["dompet"][:3]+[D["dompet"][5]]+D["tangan_ambil"]+[D["uang"][0]]+D["tali_ujung"]+D["sekop"][1:2]+D["kontak"]:
        if x+im.width > 452: x = 0; y += b+3; b = 0
        y+im.height <= 262 and o.alpha_composite(im, (x, y)); x += im.width+3; b = max(b, im.height)
    o.resize((1808, 1048), 0).convert("RGB").save(KELUAR/"benda.png", optimize=True)
def ponsel(): o = Image.new("RGB", (6*100+4, 190), "#8d86a6"); [o.paste(D["ponsel_besar"][A(l)], (4+i*100, 4), D["ponsel_besar"][A(l)]) for i, l in enumerate(("pesan", "setuju", "cair", "tagihan", "teror4", "hapus"))]; o.resize((o.width*3, 570), 0).save(KELUAR/"benda_ponsel.png", optimize=True)
def gif():
    L = []
    for t in range(62):
        o = Image.new("RGB", (300, 120), "#6c6488")
        for im, x, y in (taruh("motor", 0, 4, 46), taruh("asap", t % 8, 38, 30), taruh("dompet", (0, 0, 1, 2, 2, 3, 4, 5, 6, 2, 2, 2)[t//2 % 12], 114, 48), taruh("kalender", min(30, t//2), 206, 4)): o.paste(im, (x, y), im)
        L.append(o.resize((900, 360), 0))
    p = L[40].quantize(128, dither=0); L = [f.quantize(palette=p, dither=0) for f in L]; L[0].save(KELUAR/"benda.gif", save_all=True, append_images=L[1:], duration=100, loop=0)
if __name__ == "__main__": rinci(); ponsel(); gif(); lembar("benda_adegan", [gang(2), kamar("setuju"), kamar("tagihan", [taruh("kalender", 30, 66, 130)]), tali()])
