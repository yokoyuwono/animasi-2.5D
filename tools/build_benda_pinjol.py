"""Benda kisah "yang datang sekop": motor mogok, asap, paket, ponsel besar, uang, tangan penagih, dompet, kalender,
foto keluarga, kartu kontak, tali, sekop. Keluaran assets/props/pinjol/*.png (frame berjajar) + benda.json.
   python3 tools/build_benda_pinjol.py"""
import json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import build_tokoh_pinjol as Q
import build_tokoh_kisah as T
from build_kisah import K, R, acak, gumpal, lembar, mix
from huruf_piksel import lebar, tulis
from tokoh_ibu_bos import TL
OUT = Path(__file__).resolve().parent.parent/"assets/props/pinjol"; B, G, geser, O = T.bentuk, T.garis, T.geser, Q.O; h = Q.H
class Kn:
    """Kanvas bebas ukuran; tiap bagian bergaris tepi sendiri seperti tokoh."""
    def __init__(s, w, t): s.im = Image.new("RGBA", (w, t)); s.d = ImageDraw.Draw(s.im)
    def put(s, P, o=O):
        w, t = s.im.size; di = lambda q: 0 <= q[0] < w and 0 <= q[1] < t
        if o: [s.im.putpixel(q, o) for x, y in P for q in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)) if q not in P and di(q)]
        [s.im.putpixel(q, c) for q, c in P.items() if di(q)]; return s
    def tempel(s, im, x, y): s.im.alpha_composite(im, (x, y)); return s
def cakram(x, y, r, f): return {(i, j): c for j in range(int(y-r)-1, int(y+r)+2) for i in range(int(x-r)-1, int(x+r)+2) for q in (math.hypot(i-x, j-y),) if q <= r for c in (f(q, i-x, j-y),) if c}
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}
def angka_lebar(t): return sum(4 if k == "." else 6 if k == "1" else 9 for k in t)-1
def angka_besar(d, x, y, t, c, bayang=None):
    """Angka 8x13 setebal 2 px; titik sebagai pemisah ribuan. Dipakai juga oleh video untuk angka yang berjalan."""
    for dy, w in ((1, bayang), (0, c)):
        q = x
        for k in t if w else "":
            if k == ".": R(d, q, y+11+dy, 2, 2, w); q += 4; continue
            if k == "1": R(d, q+2, y+dy, 2, 13, w); R(d, q, y+2+dy, 2, 2, w); R(d, q+1, y+1+dy, 1, 1, w); q += 6; continue
            for g in SEG[k]: R(d, *{"a": (q+1, y+dy, 6, 2), "d": (q+1, y+11+dy, 6, 2), "g": (q+1, y+5+dy, 6, 2), "f": (q, y+1+dy, 2, 5), "b": (q+6, y+1+dy, 2, 5), "e": (q, y+6+dy, 2, 6), "c": (q+6, y+6+dy, 2, 6)}[g], w)
            q += 9
# ---------- motor ----------
def motor():
    k = Kn(100, 70); p = k.put; BL = [h(c) for c in ("1c3c54", "2c6480", "4490a4", "84c8c8")]; CR = [Q.K0, Q.K1, Q.K2, Q.K3]; BS = [h(c) for c in ("2c2c40", "50546c", "8088a0", "b8c0cc", "eef0ec")]
    def roda(x, y):
        def f(q, a, b):
            if q > 8.2: return h("3c3448") if a+b < -6 else h("241c30")
            if q > 6.6: return BS[4] if a+b < 0 else BS[2]
            if q < 2.3: return BS[3] if a+b < 0 else BS[1]
            return BS[2] if round(math.atan2(b, a)/math.pi*6*4) % 4 == 0 else None
        p(cakram(x, y, 7, lambda q, a, b: h("4c4458")), None); p(cakram(x, y, 11, f))
    roda(22, 56); roda(80, 56)
    p(G([(38, 60), (32, 67)], 2, BS[2], BS[1]))                                                        # standar
    p(G([(70, 30), (79, 55)], 3, BS[3], BS[1]))                                                        # garpu depan
    p(B([(68, 47), (72, 43), (80, 42), (88, 45), (92, 51), (89, 51), (85, 48), (78, 47), (72, 50)], BL[2], [(["-", (72, 44), (80, 43), (87, 46)], BL[3]), (["-", (70, 48), (78, 47), (86, 49)], BL[1])]))
    p(B([(39, 50), (56, 48), (59, 54), (56, 62), (42, 62), (38, 57)], BS[2], [(["-", (41, 52), (56, 50)], BS[4]), (["-", (40, 55), (58, 54)], BS[1]), (["-", (40, 58), (57, 57)], BS[1]), (["-", (42, 61), (56, 61)], BS[0])])); p(cakram(47, 57, 3.3, lambda q, a, b: BS[4] if a+b < -1 else BS[3]))      # mesin
    p(G([(52, 61), (40, 64), (26, 63)], 2, BS[3], BS[1])); p(B([(6, 59), (27, 61), (27, 65), (6, 63)], BS[3], [(["-", (7, 60), (26, 62)], BS[4]), (["-", (7, 63), (26, 65)], BS[1]), (["-", (6, 59), (6, 63)], BS[0])]))             # knalpot
    p(B([(62, 22), (69, 22), (66, 34), (58, 46), (46, 51), (34, 49), (20, 45), (9, 47), (7, 43), (12, 38), (22, 35), (36, 36), (47, 41), (56, 35)], BL[2], [([(7, 43), (9, 47), (20, 45), (34, 49), (46, 51), (58, 46), (52, 45), (44, 46), (30, 43), (20, 41)], BL[1]), (["-", (12, 38), (22, 35), (36, 36), (47, 41), (56, 35), (62, 23)], BL[3]), (["-", (24, 39), (36, 41)], CR[2]), (["-", (24, 40), (34, 42)], CR[1])]))
    p(B([(65, 24), (70, 23), (73, 29), (71, 40), (63, 50), (53, 56), (49, 55), (58, 48), (64, 38)], CR[2], [([(70, 24), (73, 29), (71, 40), (63, 50), (53, 56), (60, 49), (67, 39), (69, 30)], CR[1]), (["-", (65, 25), (65, 37), (59, 47)], CR[3])]))                                      # sayap kaki
    p(B([(6, 41), (10, 40), (10, 45), (6, 45)], h("dc5848"), [(["-", (7, 41), (9, 41)], h("ffb090"))]))
    p(B([(24, 30), (40, 29), (48, 32), (50, 36), (44, 38), (24, 36), (21, 33)], h("6a4438"), [(["-", (24, 31), (40, 30), (47, 33)], h("a87458")), ([(21, 34), (44, 36), (49, 36), (44, 38), (24, 37)], h("442838")), (["-", (34, 30), (34, 36)], h("442838"))]))            # jok
    p(B([(64, 13), (72, 12), (77, 16), (77, 22), (72, 26), (65, 25), (62, 19)], BL[2], [(["-", (65, 14), (72, 13)], BL[3]), (["-", (64, 24), (72, 25)], BL[1])])); p(cakram(76, 19, 3.6, lambda q, a, b: h("fff8dc") if a+b < -1 else h("f0cc84")), BS[1])
    p(G([(66, 13), (59, 11), (54, 13)], 2, BS[3], BS[1])); p(G([(56, 12), (51, 14)], 3, h("382c40"))); p(G([(63, 11), (60, 4)], 1, BS[3])); p(B([(55, 1), (61, 0), (62, 4), (56, 5)], BS[1], [(["-", (56, 2), (60, 1)], BS[3])]))
    p({(x, 31+y): BS[2] for x in range(4, 24) for y in (0, 1)}); p({(x, y): BS[2] for x in (8, 20) for y in range(33, 38)})
    p(B([(2, 12), (21, 12), (21, 29), (2, 29)], Q.C2, [([(2, 12), (21, 12), (21, 15), (2, 15)], Q.C3), ([(17, 15), (21, 15), (21, 29), (17, 29)], Q.C1), ([(9, 12), (12, 12), (12, 29), (9, 29)], Q.K1), (["-", (9, 12), (9, 29)], Q.K2), ([(3, 21), (7, 21), (7, 26), (3, 26)], Q.K3), (["-", (4, 23), (6, 23)], Q.C0), (["-", (4, 25), (5, 25)], Q.C0)]))
    for a, b in (((1, 11), (22, 30)), ((22, 11), (1, 30))): k.put(G([a, b], 1, h("38283c")), None)                                            # tali pengikat
    return [k.im]
def asap():
    """8 frame berulang: gumpal keluar dari mesin, mengembang, lalu berlubang dan hilang."""
    F = []; lubang = np.array(acak(21, 72, 56, 4))*.5+.5
    for i in range(8):
        im = Image.new("RGBA", (56, 72))
        for j in range(4, -1, -1):
            u = (i/8+j)/5; r = random.Random(j % 5+2); q = 3+7.5*u**.7; x, y = 16+u*22+4*math.sin(u*7), 66-52*u; t = Image.new("RGBA", im.size)
            gumpal(t, [(x+q*.7*math.cos(w+u*2), y+q*.5*math.sin(w+u*2), q*.66, q*.6) for w in (0, 2.1, 4.2)]+[(x, y-q*.2, q*.8, q*.7)], ("#6c5c78", "#8c7e94", "#b4a8b4", "#dcd4d4"), j, .3); a = np.array(t); a[np.roll(lubang, j*9, 0) < (u-.35)*1.25] = 0; im.alpha_composite(Image.fromarray(a))
        F.append(im)
    return F
def paket():
    k = Kn(76, 70); r = random.Random(2)
    for x, y, w, t in ((34, 38, 36, 30), (6, 44, 30, 24), (12, 22, 26, 20), (42, 16, 26, 21), (20, 6, 17, 15)):
        a = x+w*3//5; k.put(B([(x, y), (x+w, y), (x+w, y+t), (x, y+t)], Q.C2, [([(x, y), (x+w, y), (x+w, y+3), (x, y+3)], Q.C3), ([(x+w-5, y+4), (x+w, y+4), (x+w, y+t), (x+w-5, y+t)], Q.C1), ([(a-3, y), (a, y), (a, y+t), (a-3, y+t)], Q.K1), (["-", (a-3, y), (a-3, y+t)], Q.K2), (["-", (x, y+t), (x+w, y+t)], Q.C0), ([(x+3, y+t-9), (x+9, y+t-9), (x+9, y+t-4), (x+3, y+t-4)], Q.K3), (["-", (x+4, y+t-7), (x+8, y+t-7)], Q.C0), (["-", (x+4, y+t-5), (x+6, y+t-5)], Q.C0)]))
    return [k.im]
# ---------- ponsel besar ----------
LW, LT_ = 84, 160                                                                                      # ukuran layar; layar dimulai di (6, 10)
def rangka(layar):
    k = Kn(96, 182); d = k.d; d.rounded_rectangle((1, 1, 94, 180), 9, fill=O); d.rounded_rectangle((2, 2, 93, 179), 8, fill=Q.V2); d.rounded_rectangle((3, 3, 92, 178), 8, outline=Q.V3); R(d, 91, 12, 2, 158, Q.V1); d.line((10, 2, 84, 2), fill=Q.V4); R(d, 2, 24, 1, 14, Q.V4); R(d, 2, 44, 1, 14, Q.V4); d.rounded_rectangle((5, 9, 90, 170), 3, fill=O); R(d, 40, 5, 16, 2, Q.V0); k.im.paste(layar, (6, 10)); R(d, 38, 174, 20, 2, Q.V0)
    return k.im
def dasar(C): 
    im = Image.new("RGBA", (LW, LT_)); by = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5)); C = [K(c) for c in C]; n = len(C)-1
    for y in range(LT_):
        for x in range(LW): im.putpixel((x, y), C[min(n, int(y/LT_*n+(by[y % 4][x % 4]+.5)/16))])
    return im, ImageDraw.Draw(im)
def tengah(d, y, t, c, b=None, x0=0, w=LW): tulis(d, x0+(w-lebar(t))//2, y, t, c, b)
def topeng(im, x, y): k = Kn(20, 16); k.put({(i+1, j+1): Q.TP[c] for j, r in enumerate(Q.TOPENG.strip("\n").split("\n")) for i, c in enumerate(r) if c != "."}); im.alpha_composite(k.im, (x, y))
def tombol(d, x, y, w, t, teks, C=("#a85424", "#f8b83c", "#ffe48c", "#dc8428", "#5c2038")): d.rounded_rectangle((x, y, x+w-1, y+t-1), 4, fill=C[0]); d.rounded_rectangle((x+1, y+1, x+w-2, y+t-3), 3, fill=C[1]); R(d, x+4, y+1, w-8, 1, C[2]); R(d, x+3, y+t-3, w-6, 1, C[3]); tengah(d, y+(t-8)//2, teks, C[4], None, x, w)
def kartu(im, d, y, t):
    d.rounded_rectangle((2, y+1, LW-3, y+t), 4, fill="#2a1438"); d.rounded_rectangle((2, y, LW-3, y+t-2), 4, fill="#fff6e8"); R(d, 6, y+t-3, LW-12, 1, "#dcc4b8"); topeng(im, 4, y+11); tulis(d, 27, y+5, "Butuh dana?", "#b0306c"); tulis(d, 27, y+16, "Cair 5 menit,", "#5c4468"); tulis(d, 27, y+26, "modal KTP!", "#5c4468")
def layar_pesan(hapus=False):
    im, d = dasar(("#241c54", "#443078", "#844c90", "#d87c88", "#f8b880")); r = random.Random(6); [R(d, r.randint(0, 83), r.randint(0, 60), 1, 1, "#d8c8f0") for _ in range(26)]
    for x, w, t in ((0, 16, 26), (14, 12, 40), (28, 18, 20), (44, 11, 34), (56, 15, 24), (70, 14, 44)): R(d, x, LT_-t, w, t, "#3c2058"); [r.random() < .5 and R(d, a, b, 2, 2, "#f8c878") for a in range(x+2, x+w-2, 4) for b in range(LT_-t+4, LT_-3, 6)]
    angka_besar(d, 21, 20, "17", "#fff6e8", "#442c68"); R(d, 38, 24, 2, 2, "#fff6e8"); R(d, 38, 30, 2, 2, "#fff6e8"); angka_besar(d, 43, 20, "42", "#fff6e8", "#442c68"); kartu(im, d, 56, 40)
    if hapus: tombol(d, 20, 104, 44, 17, "Hapus", ("#843040", "#e85850", "#ffa890", "#b83c48", "#fff6e8"))
    return im
def layar_setuju(tekan=False):
    im, d = dasar(("#ffe0d8", "#ffc0c8", "#ff94b8", "#f068a8", "#b84094")); R(d, 0, 0, LW, 15, "#8038b4"); R(d, 0, 15, LW, 1, "#50227c"); tengah(d, 4, "Pinjaman Cepat", "#fff6e8", "#50227c"); topeng(im, 32, 22)
    d.rounded_rectangle((6, 43, 77, 73), 4, fill="#fff6e8"); R(d, 9, 73, 66, 1, "#c8587c"); tengah(d, 47, "Jumlah", "#8c6088"); angka_besar(d, (LW-angka_lebar("1.000.000"))//2, 57, "1.000.000", "#50227c")
    if tekan: d.rounded_rectangle((8, 86, 75, 108), 5, outline="#fff6e8", width=1); tombol(d, 11, 89, 62, 17, "SETUJU", ("#7c3424", "#dc8428", "#f8b83c", "#a85424", "#5c2038"))
    else: tombol(d, 8, 85, 68, 22, "SETUJU")
    R(d, 2, 113, 80, 44, "#e87cb0"); R(d, 2, 113, 80, 1, "#c85098")
    for i, t in enumerate(("dengan ini kamu", "mengizinkan akses", "kontak, foto, dan", "lokasi tanpa batas")): tengah(d, 116+i*10, t, "#7c2874" if i < 2 else "#5c1858")      # tulisan kecil, sengaja samar
    return im
def layar_cair():
    im, d = dasar(("#ffe0d8", "#ffc0c8", "#ff94b8", "#f068a8")); R(d, 0, 0, LW, 15, "#8038b4"); R(d, 0, 15, LW, 1, "#50227c"); tengah(d, 4, "Disetujui!", "#fff6e8", "#50227c"); d.rounded_rectangle((4, 24, 79, 142), 4, fill="#fff6e8"); R(d, 7, 142, 70, 1, "#c8587c")
    for y, a, b, c in ((29, "Pinjaman", "1.000.000", "#50227c"), (62, "Biaya admin", "400.000", "#d83c50"), (102, "Kamu terima", "600.000", "#2c7c68")):
        tulis(d, 9, y, a, "#8c6088"); angka_besar(d, 75-angka_lebar(b), y+11, b, c); b == "400.000" and R(d, 75-angka_lebar(b)-7, y+16, 5, 2, c)
    [R(d, x, 94, 3, 1, "#c8a8b8") for x in range(8, 76, 5)]; tengah(d, 148, "simulasi", "#8c2c78"); return im
def layar_tagihan(angka=None):
    """angka=None: bidang angka kosong, angka berjalan digambar video di (6+, 10+66) dengan angka_besar."""
    im, d = dasar(("#5c1024", "#8c1830", "#6c1028", "#3c0c1c")); R(d, 0, 0, LW, 15, "#f03c38"); R(d, 0, 15, LW, 1, "#3c0c1c"); tengah(d, 4, "TAGIHAN", "#fff6e8", "#8c1830"); d.polygon([(42, 23), (55, 45), (29, 45)], fill="#3c0c1c"); d.polygon([(42, 25), (53, 44), (31, 44)], fill="#ffb04c"); R(d, 41, 31, 3, 7, "#5c1024"); R(d, 41, 40, 3, 2, "#5c1024")
    tengah(d, 51, "Total bayar", "#ffb0a0"); d.rounded_rectangle((3, 61, 80, 83), 3, fill="#3c0c1c"); R(d, 6, 83, 72, 1, "#c83038")
    if angka: angka_besar(d, (LW-angka_lebar(angka))//2, 66, angka, "#ffe48c", "#8c1830")
    tengah(d, 92, "Jatuh tempo", "#ffb0a0"); tengah(d, 102, "HARI INI", "#fff6e8", "#3c0c1c"); tombol(d, 8, 120, 68, 20, "BAYAR", ("#3c0c1c", "#f03c38", "#ff9c84", "#a82030", "#fff6e8")); tengah(d, 148, "simulasi", "#c86068"); return im
def layar_teror(n=4):
    im, d = dasar(("#3c0c1c", "#5c1024", "#8c1830", "#5c1024")); R(d, 0, 0, LW, 15, "#1c0814"); tengah(d, 4, "Nomor tak dikenal", "#ffb0a0")
    y = 21
    for i, B_ in enumerate((("BAYAR", "SEKARANG!"), ("Kami tahu", "nomor ibumu"), ("Bosmu juga", "sudah kami", "hubungi"), ("JANGAN LARI!",))[:n]):
        w = max(map(lebar, B_))+10; t = len(B_)*10+5; x = 4; d.rounded_rectangle((x, y+1, x+w, y+t+1), 4, fill="#1c0814"); d.rounded_rectangle((x, y, x+w, y+t), 4, fill="#f03c38" if i % 3 == 0 else "#ffd8c8"); [tulis(d, x+5, y+4+j*10, q, "#fff6e8" if i % 3 == 0 else "#5c1024") for j, q in enumerate(B_)]; y += t+5
    return im
def ponsel(): return [rangka(f) for f in (layar_pesan(), layar_setuju(), layar_setuju(True), layar_cair(), layar_tagihan("1.280.000"), layar_tagihan(), layar_teror(1), layar_teror(2), layar_teror(3), layar_teror(4), layar_pesan(True))]
# ---------- uang, tangan, dompet ----------
def uang():
    """4 frame berputar: depan, serong, tipis, serong belakang. Uang karangan, bukan tiruan uang asli."""
    F = []
    for i, w in enumerate((40, 30, 8, 30)):
        k = Kn(44, 24); x0 = 22-w//2; C = [h(c) for c in (("a83c5c", "dc6c74", "f49890", "ffd0bc") if i < 3 else ("8c3454", "c05868", "dc7c80", "f4b4a8"))]; s = round((40-w)/10); P = {}
        for x in range(w):
            dy = round(x/w*s) if i == 1 else round((1-x/w)*s) if i == 3 else 0
            for y in range(16):
                c = C[2]
                if y in (0, 15) or x in (0, w-1): c = C[3] if y == 0 or x == 0 else C[0]
                elif y in (2, 13) and 2 <= x < w-2 or x in (2, w-3) and 2 <= y <= 13: c = C[1]
                elif ((x-w/2)/(w*.16))**2+((y-7.5)/4.4)**2 < 1: c = C[3] if ((x-w/2)/(w*.16))**2+((y-7.5)/4.4)**2 < .5 else C[1]
                elif w > 20 and (abs(x-w*.2) < w*.07 or abs(x-w*.8) < w*.07) and y in (5, 7, 9, 10): c = C[0]
                P[x0+x, 2+y+dy] = c
        k.put(P); F.append(k.im)
    return F
def tangan_ambil():
    """Tangan bersarung putih dari kanan: 0 terbuka, 1 menjepit."""
    F = []; G_ = [h(c) for c in ("8c84b0", "c4bcdc", "ecE8f8".lower(), "ffffff")]
    for i in (0, 1):
        k = Kn(92, 52); p = k.put; p(B([(56, 15), (91, 11), (91, 42), (56, 36)], Q.V1, [([(56, 15), (91, 11), (91, 18), (56, 21)], Q.V2), (["-", (57, 15), (91, 11)], Q.V3), ([(56, 32), (91, 36), (91, 42), (56, 36)], Q.V0), (["-", (72, 20), (70, 38)], Q.V0)])); p(B([(50, 13), (57, 13), (57, 38), (50, 38)], Q.M2, [(["-", (50, 13), (50, 38)], Q.M3), (["-", (57, 14), (57, 38)], Q.M1), (["-", (51, 38), (57, 38)], Q.M0)]))
        g = 0 if i else 6; jari = lambda P_, t=7: p(G(P_, t, G_[2], G_[1]))
        jari([(34, 32), (22, 34+g//2), (10, 27+g)], 6.6)                                            # jempol di bawah
        p(B([(28, 14), (40, 11), (50, 15), (50, 36), (38, 38), (29, 33)], G_[2], [([(29, 30), (50, 31), (50, 36), (38, 38), (30, 34)], G_[1]), (["-", (30, 14), (40, 12), (49, 15)], G_[3])]))
        for y, e in ((29, 15), (23, 8), (16, 6)): jari([(34, y), (20, y-g//2), (e, y+(4 if i else -3)-g//2)], 6); p({(x, round(y-2-g//2)): G_[3] for x in range(e+4, 24)}, None)
        for y in (18, 24): p({(x, y): G_[0] for x in range(34, 40)}, None)
        F.append(k.im)
    return F
def dompet():
    """0 tertutup, 1 setengah terbuka, 2 kosong, 3-6 ngengat terbang keluar."""
    A = [h(c) for c in ("3c2028", "6a3c30", "96603c", "c48c54", "e0b478")]; F = []
    for i in range(7):
        k = Kn(72, 64); p = k.put
        if i == 0: p(B([(12, 32), (16, 29), (56, 29), (60, 32), (60, 58), (56, 61), (16, 61), (12, 58)], A[2], [([(12, 52), (60, 52), (60, 58), (56, 61), (16, 61), (12, 58)], A[1]), (["-", (16, 29), (56, 29)], A[4]), (["-", (13, 31), (13, 56)], A[3])])); p({(x, y): A[4] for x in range(15, 58, 3) for y in (32, 58)} | {(x, y): A[4] for y in range(33, 58, 3) for x in (15, 57)}, None); p(B([(50, 41), (63, 41), (63, 49), (50, 49)], A[1], [(["-", (50, 41), (63, 41)], A[3])])); p(cakram(54, 45, 2, lambda q, a, b: Q.M3 if a+b < 0 else Q.M1)); F.append(k.im); continue
        t = 8 if i == 1 else 20; y0 = 36-t
        p(B([(8, y0), (64, y0), (66, 38), (6, 38)], A[1], [([(11, y0+3), (61, y0+3), (63, 38), (9, 38)], A[0]), (["-", (8, y0), (64, y0)], A[3])]))
        if i > 1: [p({(x, y): h("54303c") for x in range(13, 60) for y in (yy,)}, None) for yy in (24, 29, 34)]; p(B([(44, 24), (56, 24), (56, 29), (44, 29)], Q.K2, [(["-", (46, 26), (54, 26)], Q.K0)]))     # slot kosong, selembar struk
        p(B([(6, 38), (66, 38), (65, 59), (60, 62), (12, 62), (7, 59)], A[2], [([(7, 54), (65, 54), (65, 59), (60, 62), (12, 62), (7, 59)], A[1]), (["-", (6, 38), (66, 38)], A[4]), (["-", (7, 41), (8, 57)], A[3])])); p({(x, 59): A[4] for x in range(11, 62, 3)} | {(x, 41): A[4] for x in range(11, 62, 3)}, None); p(cakram(36, 50, 3, lambda q, a, b: A[3] if a+b < 0 else A[0]), None)
        if i > 2:
            u = (i-3)/3; x, y = round(24+u*26), round(25-u*17); s = i % 2; M_ = Q.K2; p({(x+e, y+j): A[0] for j in range(5) for e in (0, 1)} | {(x+z*a, y+b-(a if s else -a//3)): M_ if a < 4 else Q.K0 for z in (-1, 1) for a in range(1, 7 if s else 5) for b in range(4 if a < 5 else 2)})
        F.append(k.im)
    return F
# ---------- kalender ----------
def kalender():
    """Hari 1-7. Frame n*5 = hari n+1 diam, n*5+1..4 = lembar dibalik ke atas. Hari 7 melingkar merah."""
    def kertas(n):
        im = Image.new("RGBA", (64, 66), K("#fff6e0")); d = ImageDraw.Draw(im); m = n == 7; R(d, 0, 0, 64, 18, "#d83c50" if m else "#4490a4"); R(d, 0, 17, 64, 1, "#8c1830" if m else "#1c3c54"); tengah(d, 7, "HARI KE", "#fff6e8", None, 0, 64); R(d, 0, 64, 64, 2, "#d4b494"); R(d, 62, 18, 2, 48, "#f0dcb8")
        g = Image.new("RGBA", (30, 34)); q = ImageDraw.Draw(g); c = "#d83c50" if m else "#4c2c50"
        for s in SEG[str(n)]: R(q, *{"a": (5, 2, 20, 5), "d": (5, 27, 20, 5), "g": (5, 14, 20, 5), "f": (4, 3, 5, 15), "b": (21, 3, 5, 15), "e": (4, 15, 5, 16), "c": (21, 15, 5, 16)}[s], c)
        if n == 1: q.rectangle((0, 0, 30, 34), fill=(0, 0, 0, 0)); R(q, 13, 2, 5, 30, c); R(q, 9, 5, 4, 5, c); R(q, 8, 27, 15, 5, c)
        im.alpha_composite(g, (17, 24))
        if m: [d.arc((10+a, 20+a, 53-a, 62-a), 12, 350, fill="#f03c38") for a in (0, 1)]; d.line((52, 32, 58, 24), fill="#f03c38", width=2)
        return im
    F = []; P = {n: kertas(n) for n in range(1, 8)}
    def rak(isi, naik=None):
        k = Kn(76, 112); d = k.d; R(d, 4, 38, 68, 71, "#2a0f2e"); R(d, 5, 39, 66, 69, "#8c6858"); R(d, 7, 39, 62, 67, "#d4b494"); k.im.paste(isi, (6, 39)); naik and naik(k)
        R(d, 5, 35, 66, 6, "#2a0f2e"); R(d, 6, 36, 64, 4, "#a8846c"); R(d, 6, 36, 64, 1, "#e8bc80")
        for x in (16, 30, 44, 58): R(d, x-1, 31, 4, 12, "#2a0f2e"); R(d, x, 32, 2, 10, "#c0c8d8"); R(d, x, 32, 1, 10, "#ffffff")
        return k.im
    for n in range(1, 8):
        F.append(rak(P[n]))
        if n < 7:
            for u in (.18, .38, .64, .88):
                c = math.cos(u*math.pi); t = max(3, round(66*abs(c)))
                def naik(k, c=c, t=t, n=n):
                    if c > 0: q = P[n].resize((64, t), 0); k.im.paste(q, (6, 39)); R(k.d, 6, 39+t, 64, 3, "#c0a088"); R(k.d, 5, 38+t, 66, 1, "#2a0f2e")
                    else: t = min(t, 36); R(k.d, 5, 38-t, 66, t, "#2a0f2e"); R(k.d, 6, 39-t, 64, t, "#e4ccac"); R(k.d, 6, 39-t, 64, 2, "#fff6e0"); [R(k.d, 10, y, 56, 1, "#d4b494") for y in range(44-t, 37, 6)]
                F.append(rak(P[n+1], naik))
    return F
# ---------- foto, kontak, tali, sekop ----------
def foto():
    """Ibu dan Danu dalam bingkai; frame 1 = tinggal bingkai kosong setelah datanya diambil."""
    KL = Q.klip(); F = []
    for i in (0, 1):
        k = Kn(96, 74); d = k.d; d.rounded_rectangle((1, 1, 94, 72), 2, fill=O); R(d, 2, 2, 92, 70, Q.C2); R(d, 2, 2, 92, 2, Q.C3); R(d, 2, 69, 92, 3, Q.C0); R(d, 2, 2, 2, 70, Q.C3); R(d, 91, 2, 3, 70, Q.C1); R(d, 6, 6, 84, 62, O); isi = Image.new("RGBA", (82, 60), K("#f8d09c" if not i else "#5c4868")); q = ImageDraw.Draw(isi)
        if not i:
            q.ellipse((8, 4, 74, 70), fill="#fce4b4"); gumpal(isi, [(x, 58, 12, 9) for x in (0, 18, 66, 82)], ("#5c9078", "#84b088", "#b4cc94"), 3, .4); a = Q.danu(mata="senang", kotak=False).crop((26, 0, 72, 54)); b = KL["ibu", "diam"][0][0].crop((29, 0, 70, 62)); isi.alpha_composite(a, (37, 7)); isi.alpha_composite(b, (1, 3))
        else: [q.line((x, 0, x-60, 60), fill="#6c5878") for x in range(0, 150, 9)]; [R(q, x, 28, 4, 2, "#c8a8c0") for x in range(20, 62, 8)]
        k.im.paste(isi, (7, 7)); [d.line((7+x, 7, 7+x-14, 21), fill="#fff6e0") for x in (70, 72)] if not i else None; F.append(k.im)
    return F
def kontak():
    """Kartu kontak yang tersedot: ibu, bos, teman, teman, saudara."""
    F = []
    for j, (ky, rb, gaya) in enumerate((("66a098", "44767a", "kr"), ("7c8e50", "463440", "bt"), ("c0686c", "2e2038", "pj"), ("7868b0", "5c3828", "pd"), ("d08c50", "2e2038", "kc"))):
        k = Kn(30, 36); d = k.d; d.rounded_rectangle((1, 1, 28, 34), 3, fill=O); d.rounded_rectangle((2, 2, 27, 33), 2, fill="#fff6e8"); R(d, 3, 33, 24, 1, "#d4b494"); R(d, 4, 4, 22, 21, ("#b8dcd0", "#dce0b4", "#f8d0c0", "#d0c8ec", "#f8e0b4")[j]); q = Kn(22, 21); q.put(B([(3, 21), (5, 16), (16, 16), (19, 21)], h(ky), [(["-", (5, 17), (4, 21)], h(rb) if gaya == "kr" else h(ky))]), h("4c2c50"))
        if gaya in ("kr", "pj"): q.put(cakram(11, 9, 7, lambda *a: h(ky) if gaya == "kr" else h(rb)) | ({(x, y): h(rb) for x in range(4, 19) for y in range(9, 18) if abs(x-11) > 4} if gaya == "pj" else {}), h("4c2c50"))
        q.put(cakram(11, 10, 5, lambda a, x, y: Q.SK2 if x < 3 else Q.SK1), None if gaya in ("kr", "pj") else h("4c2c50"))
        if gaya == "pj": q.put({(x, y): h(rb) for x in range(6, 17) for y in range(4, 8)}, None)
        elif gaya in ("pd", "kc"): q.put({(x, y): h(rb) for x in range(5, 18) for y in range(3, 8) if math.hypot(x-11, y-9) < 6.8}, None)
        elif gaya == "bt": q.put({(x, y): h(rb) for x in (5, 6, 16, 17) for y in range(8, 12)} | {(x, 12): h(rb) for x in range(9, 14)}, None)
        q.put({(9, 10): O, (13, 10): O}, None); k.im.alpha_composite(q.im, (4, 4)); R(d, 5, 27, (17, 13, 19, 15, 12)[j], 2, "#8c7088"); R(d, 5, 30, 9, 1, "#c8a8b8"); F.append(k.im)
    return F
def pola(x, y): return TL[1] if (x+y) % 4 == 0 else TL[3] if (x+y) % 4 == 2 else TL[2]
def tali():
    """Ruas 7x32 yang menyambung ke atas dan bawah; disambung tepat di x=63 klip ibu/tali."""
    k = Kn(7, 32); k.put({(x, y): pola(x, y) for x in (2, 3, 4) for y in range(-2, 35)}); return [k.im]
def tali_ujung():
    """Papan pijakan kayu di ujung tali. Jangan pernah berbentuk lingkaran atau simpul jerat."""
    k = Kn(41, 44); k.put({(x, y): pola(x, y) for x in (19, 20, 21) for y in range(-1, 32)})
    k.put(B([(5, 30), (35, 30), (36, 31), (36, 35), (4, 35), (4, 31)], Q.C2, [(["-", (5, 30), (35, 30)], Q.C3), (["-", (4, 35), (36, 35)], Q.C0), (["-", (4, 34), (36, 34)], Q.C1), (["-", (9, 32), (15, 32)], Q.C1), (["-", (25, 33), (32, 33)], Q.C1)]))
    k.put({(x, y): pola(x, y+x) for x in range(18, 23) for y in range(26, 30)}); k.put({(x, y): pola(x, y+x) for x in range(18, 23) for y in range(36, 40)}); k.put({(19, 41): TL[2], (21, 41): TL[1], (20, 42): TL[2]}, None); return [k.im]
def sekop():
    F = []
    for i in range(8): a = math.tau*i/8; k = Kn(52, 52); c, s = math.cos(a), math.sin(a); k.put(Q.sekop(26-c*18, 26-s*18, 26+c*8, 26+s*8)); F.append(k.im)
    return F
SEMUA = {"motor": motor, "asap": asap, "paket": paket, "ponsel_besar": ponsel, "uang": uang, "tangan_ambil": tangan_ambil, "dompet": dompet, "kalender": kalender, "foto": foto, "kontak": kontak, "tali": tali, "tali_ujung": tali_ujung, "sekop": sekop}
LAYAR = ["pesan", "setuju", "setuju_tekan", "cair", "tagihan", "tagihan_kosong", "teror1", "teror2", "teror3", "teror4", "hapus"]
def build():
    OUT.mkdir(parents=True, exist_ok=True); F = {n: f() for n, f in SEMUA.items()}; [lembar(v).save(OUT/f"{n}.png", optimize=True) for n, v in F.items()]
    (OUT/"benda.json").write_text(json.dumps({"props": {n: {"w": v[0].width, "h": v[0].height, "frames": len(v)} for n, v in F.items()}, "layar_ponsel": LAYAR}, indent=1)+"\n"); return F
if __name__ == "__main__": build()
