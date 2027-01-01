"""Video kisah "Dia butuh tali, yang datang sekop", 60 detik, 1080x1920, 60 fps. Mesin kamera dan teks dari video_kisah.py.
   python3 tools/video_pinjol.py cek | lembar out.png t... | satu out.png t | video out.mp4 [suara.wav]"""
import json, math, os, random, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
import video_kisah as V
from build_benda_pinjol import LAYAR, angka_besar, angka_lebar
from build_kisah import K, mix
ROOT = V.P.ROOT if hasattr(V.P, "ROOT") else __import__("pathlib").Path(__file__).resolve().parent.parent
FPS, LW, LH, N = V.FPS, V.LW, V.LH, 60*V.FPS; halus, u_, nyala, label, papan, jatuh = V.halus, V.u_, V.nyala, V.label, V.papan, V.jatuh
ML = json.loads((ROOT/"assets/backgrounds/pinjol/pinjol.json").read_text()); MB = json.loads((ROOT/"assets/props/pinjol/benda.json").read_text())["props"]; MB.update(ML["props"]); MT = json.loads((ROOT/"assets/characters/pinjol/pinjol.json").read_text())["characters"]
@lru_cache(None)
def buka(p): return Image.open(ROOT/p).convert("RGBA")
@lru_cache(None)
def B(n, i=0, balik=False): m = MB[n]; q = buka(f"assets/props/pinjol/{n}.png").crop((i*m["w"], 0, (i+1)*m["w"], m["h"])); return q.transpose(0) if balik else q
@lru_cache(None)
def _O(n, k, i, balik): q = buka(f"assets/characters/pinjol/{n}.png").crop((i*96, MT[n]["clips"][k]["row"]*72, i*96+96, MT[n]["clips"][k]["row"]*72+72)); return q.transpose(0) if balik else q
def ke(n, k, t):
    T = MT[n]["clips"][k]["ticks"]; q = int(max(0, t)*24+1e-6) % sum(T); i = 0
    while q >= T[i]: q -= T[i]; i += 1
    return i
def O(n, k, x, y, t=0, balik=False, **o): return 1, _O(n, k, ke(n, k, t), balik), x-48, y-72, o
def orang(n, k, x, y, t=0, balik=False, w=32, **o): return [(1, V.bayang(w), x-w/2, y-4, {q: o[q] for q in ("a",) if q in o}), O(n, k, x, y, t, balik, **o)]
def pusat(im, cx, cy, s=1.0, a=1.0, p=1): return (p, im, cx-im.width/2, cy-im.height+im.height*s/2, dict(skala=s, a=a))
def L(n, sampai=9): return [(q["parallax"], buka("assets/backgrounds/pinjol/"+q["file"]), 0, 0) for q in ML["scenes"][n] if q["parallax"] <= sampai]
def depan(n): return [(q["parallax"], buka("assets/backgrounds/pinjol/"+q["file"]), 0, 32 if n == "gang" else 0) for q in ML["scenes"][n] if q["parallax"] > 1]
def muncul(t, a, d=.35): u = u_(t, a, a+d); return max(.02, 1+2.2*(u-1)**3+1.2*(u-1)**2) if t > a else 0                            # membesar dengan lompatan kecil
def lyr(n): return LAYAR.index(n)
@lru_cache(None)
def angka_im(t, c, b): im = Image.new("RGBA", (angka_lebar(t)+2, 16)); angka_besar(ImageDraw.Draw(im), 1, 1, t, c, b); return im
def rp(v): return f"{int(v):,}".replace(",", ".")
def kartu_angka(c, teks, t, a, b, c1="#ffe48c", c2="#5c1024", y=560, s=12, ket="simulasi"):
    """Angka besar di layar, dengan kata "simulasi" di bawahnya."""
    e = halus(t, a, a+.2)*(1-halus(t, b-.2, b))
    if e <= 0: return
    im = angka_im(teks, c1, c2); W, H = im.width+14, 24; k = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(k); d.rounded_rectangle((0, 0, W-1, H-1), 3, fill="#1b0a22"); d.rounded_rectangle((1, 1, W-2, H-2), 2, fill=c2); k.alpha_composite(im, (7, 4)); q = np.repeat(np.repeat(np.asarray(k), s, 0), s, 1); yy = y+(1-e)*24; c.tempel(q, (LW-q.shape[1])/2, yy, e)
    if ket: q = papan(ket, 5, "#2a1438", "#e8c8e0", "#1b0a22", "#5c3868"); c.tempel(q, (LW-q.shape[1])/2, yy+H*s-4, e)

# ---------- 1. pembuka: dasar lubang ----------
def s1(t): return L("lubang", 1)[3:]+[nyala(142, 1214, 60, "#3c4c8c", .5)]+orang("danu", "gali", 140, 1241, t*1.2)+bongkah(t, 140, 1241, 9)+depan("lubang")
def s1_atas(c, kam, t):
    v = 600000+(5825000-600000)*halus(t, 1.5, 3.1); v = round(v/25000)*25000; kartu_angka(c, rp(v), t, .25, 4.2, "#9cf0c0" if t < 1.5 else "#ffe48c", "#1c4c44" if t < 1.5 else "#8c1830")
# ---------- 2-3. gang: motor mogok, dompet, pesan, Si Penolong ----------
def gang(t):
    o = L("gang", 1)+[(1, B("paket"), 176, 190), (1, V.bayang(84), 92, 295), (1, B("motor"), 84, 231)]+[(1, B("asap", int(t*8) % 8), 114, 213, dict(a=1-.0*t))]
    bx = 214; k = "diam" if t < 2.2 else "cemas"; o += orang("danu", k, bx, 308, t, t > 2.9 and False)
    if 2.9 < t < 6.0:                                                                                                                   # dompet kosong di atas kepala Danu
        s = muncul(t, 2.95)*(1-halus(t, 5.65, 5.95)); i = 0 if t < 3.5 else 1 if t < 3.65 else 2 if t < 4.1 else min(6, 3+int((t-4.1)*6)) if t < 4.75 else 2; o += [nyala(206, 196, 54, "#a86c30", .7*min(1, s)), pusat(B("dompet", i), 206, 196, max(.02, s))]
    if t > 5.9:                                                                                                                         # ponsel besar, lalu Si Penolong keluar dari layarnya
        s = muncul(t, 5.95, .4)*(1-halus(t, 8.35, 8.85)); g = halus(t, 8.3, 8.9)
        o += [nyala(134, 190, 118, "#b85c98", .55*min(1, s))]
        if s > .03: o += [pusat(B("ponsel_besar", lyr("pesan")), 134, 168+60*halus(t, 8.35, 8.85), s)]
        if g > 0: o += [nyala(134, 262, 116, "#f0a850", .8*g), *orang("penolong", "depan", 134, 306, t, w=38, a=1, skala=max(.05, muncul(t, 8.5, .45)))]
    return o+depan("gang")
# ---------- 4. kamar: tombol setuju, kontak tersedot ----------
def s4(t):
    px, py = 128, 84; tekan = 1.0 < t < 1.28; o = L("kamar"); o += orang("danu", "cemas", 98, 306, t); g = halus(t, 2.3, 2.8)
    o += [nyala(176, 176, 118, "#a84c90", .5)]
    if t > 2.0: o += [(1, B("foto", 1 if t > 3.75 else 0), 42, 112, dict(a=g))]
    o += [(1, B("ponsel_besar", lyr("setuju_tekan") if tekan else lyr("setuju")), px, py+(1 if tekan else 0))]
    for i in range(10):                                                                                                                 # kartu kontak dan wajah-wajah tertarik ke layar
        a = 2.75+i*.16; u = u_(t, a, a+1.0)
        if 0 < u < 1:
            x0, y0 = 62+(i*29) % 62, 128+(i*41) % 74; e = u*u*(3-2*u); x = x0+(176-x0)*e; y = y0+(150-y0)*e-26*math.sin(math.pi*u); o.append(pusat(B("kontak", i % 5), x, y, (1 if u < .5 else 1-1.7*(u-.5))*min(1, u*6), 1))
    if t > 3: o.append(nyala(176, 150, 46, "#f080b0", .5*abs(math.sin(t*6))))
    return o
# ---------- 5. uang dipotong ----------
def s5(t):
    o = L("kamar")+[nyala(160, 170, 120, "#a8703c", .45)]; m = 1-(1-u_(t, 2.35, 2.95))**3; tr = halus(t, 3.2, 4.1); hx = 330-148*m+190*tr
    for i in range(10):
        a = .15+i*.13; u = u_(t, a, a+.42)
        if t <= a: continue
        x, y = 116+(i % 2)*44, 112+(i//2)*20; amb = i//2 >= 3; dx = 190*tr if amb else 0; o.append((1, B("uang", 0 if u > .8 else int(u*12) % 4), x+dx, y-130*(1-jatuh(t, a, .42))))
    if t > 2.3: o.append((1, B("tangan_ambil", 1 if t > 3.05 else 0), hx, 164))
    return o
def s5_atas(c, kam, t):
    v = 1000000*min(1, max(0, int((t-.3)/.13))/10) if t < 3.2 else 1000000-400000*tr_(t); kartu_angka(c, rp(round(v/10000)*10000) if v else "0", t, .2, 6.2, "#ffe48c" if t < 3.2 else "#9cf0c0", "#50227c" if t < 3.2 else "#1c4c44", 1440); label(c, kam, "Biaya admin 400.000", 230, 160, 2.75, 4.0, t, dx=-26, dy=-6)
def tr_(t): return halus(t, 3.2, 4.0)
# ---------- 6. tujuh hari, tagihan, lantai ambles ----------
def s6(t):
    o = L("kamar"); i = min(30, int(max(0, t-.35)*12.5)); g = halus(t, 4.7, 6.1); pg = halus(t, 4.15, 4.6)
    if t > 4.3: r = halus(t, 4.4, 5.3); o += [(1, lubang_lantai(round(8+38*r)), 104-round(8+38*r), 304-round((8+38*r)*.28))]
    kd = "cemas" if t < 4.6 else "teror"; d = O("danu", kd, 104, 308+44*g, t); im = d[1]; ptg = max(1, 72-round(44*g)); o += [(1, im if g == 0 else potong_bawah("danu", kd, ke("danu", kd, t), ptg), d[2], d[3] if g == 0 else 236+round(44*g))]
    if t > 4.5: o += [(1, B("debu", min(7, int((t-4.5-j*.3)*9))), x, 282, dict(a=.85)) for j, x in enumerate((60, 88)) if 0 < t-4.5-j*.3 < .88]
    o += [nyala(196, 178, 110, "#8c2030", .6*halus(t, 2.9, 3.3)), (1, B("kalender", i), 62, 92, dict(a=1-pg))]
    if t > 2.7:
        y = 84+(1-min(1, muncul(t, 2.75, .4)))*0; s = muncul(t, 2.75, .4); o += [pusat(B("ponsel_besar", lyr("tagihan_kosong")), 196, 176, s, 1-pg)]
        if s > .9: v = 1000000+280000*halus(t, 3.3, 4.3); q = angka_im(rp(round(v/10000)*10000), "#ffe48c", "#8c1830"); o.append((1, q, 196-48+6+42-q.width/2, 176-91+10+65, dict(a=1-pg)))
    return o
@lru_cache(None)
def lubang_lantai(r):
    im = Image.new("RGBA", (2*r+2, round(r*.56)+6)); d = ImageDraw.Draw(im); h = round(r*.56); d.ellipse((0, 0, 2*r, h), fill="#1b1030"); d.ellipse((1, 2, 2*r-1, h+1), outline="#7c8498"); d.ellipse((2, 3, 2*r-2, h), fill="#0e0a20"); return im
@lru_cache(None)
def potong_bawah(n, k, i, h): im = _O(n, k, i, False); q = im.copy(); q.paste((0, 0, 0, 0), (0, h, 96, 72)); return q
# ---------- 7. menggali: tanah habis mengikuti sekop ----------
GK = [(-.5, 320), (0, 330), (1.9, 540), (2.3, 541), (4.3, 870), (4.7, 871), (6.9, 1240), (8.5, 1240)]
def dasar(t): return float(V._pchip([a for a, _ in GK], [b for _, b in GK], np.array([t]))[0])
def gx(y): return float(np.interp(y, (300, 540, 600, 870, 930, 1240), (160, 166, 176, 158, 142, 140)))
def tanah_utuh(c, kam, d):
    """Tanah yang belum digali: hanya terlihat di bawah garis galian d."""
    Y = max(0, min(c.h, round(c.titik(kam, 0, d)[1])))
    if Y >= c.h: return
    atas = c.f[:Y].copy(); c.gambar(kam, 1, buka("assets/backgrounds/pinjol/lubang_penuh.png"), 0, 0); c.f[:Y] = atas
    X0, _, m = c.titik(kam, 78, d); X1 = c.titik(kam, 246, d)[0]; a, b = max(0, round(X0)), min(c.w, round(X1)); g = .8-.45*min(1, max(0, (d-380)/900))
    for k, w in ((0, (252, 200, 150)), (1, (190, 130, 110))): y0, y1 = min(c.h, Y+round(k*m)), min(c.h, Y+round((k+1)*m)); c.f[y0:y1, a:b] = (c.f[y0:y1, a:b]*(1-g)+np.array(w)*g).astype(np.uint8)
def bongkah(t, x, y, n=14, laju=1.0):
    o = []; nm = "gumpal" if y < 800 else "gumpal_dalam"
    for i in range(n):
        per = 1.0; u = ((t*laju+i/n) % per); j = int(t*laju+i/n); r = random.Random(i*31+j); vx, vy = r.uniform(-58, 22), r.uniform(80, 135); yy = y-16-vy*u+190*u*u; xx = x+22*(-1 if i % 3 else 1)+vx*u
        if yy < y-2: o.append((1, B(nm, r.randrange(2)*4+int(u*9) % 4), xx-14, yy-14))
    return o
def s7(t):
    d = dasar(t); gali = t < 6.9; o = L("lubang", 1)[:-1]+[lambda c, kam: tanah_utuh(c, kam, d), L("lubang", 1)[-1], nyala(gx(d), d-26, 62, "#4c4470", .35+.3*halus(d, 700, 1200))]
    o += [O("danu", "gali", gx(d), d+1, t*1.5)]+(bongkah(t, gx(d), d, 15, 1.3) if gali else bongkah(t, gx(d), d, 6)); k = int(t*8)
    o += [(1, B("debu", int(t*9+j*4) % 8), gx(d)-32+z, d-34, dict(a=.55)) for j, z in ((0, -14), (1, 14))] if gali else []
    return o+depan("lubang")
def s7_atas(c, kam, t):
    for y, a, x, s in ((452, .7, 196, "Pinjaman 1: 1.000.000"), (770, 3.0, 206, "Pinjaman 2: 2.133.000"), (1120, 5.4, 176, "Pinjaman 3: 4.551.000")): label(c, kam, s, x, y, a, a+1.75, t, dx=-20, dy=-6)
# ---------- 8. cahaya tinggal satu titik ----------
def s8_lukis(c, t):
    u = halus(t, -.3, 2.6)
    for j, (p, im, _, _) in enumerate(L("atas")): z = math.exp(math.log(2.5)*(1-u)+math.log(1.27)*u)*(1+.05*(4-min(4, j))*(1-u))*(1-.5*u*(max(0, 5-j)/5)**1.2); c.gambar((160, 132, z), 1, im, 0, 0)
    c.gambar((160, 132, 1.27), 1, V.sinar(60, "#f8c070"), 100, 72, a=.35+.1*math.sin(t*3), tambah=True)
    for i in range(7):
        q = ((t*.55+i/7) % 1); w = i*2.4; r = 8+130*q*q; c.gambar((160, 132, 1.27), 1, B("gumpal_dalam", (i*3+int(t*8)) % 12), 160+r*math.cos(w)-14, 132+r*math.sin(w)-14, skala=.3+1.2*q)
def s8_atas(c, kam, t): v = 2731000+(5825000-2731000)*halus(t, .2, 1.4); kartu_angka(c, rp(round(v/25000)*25000) if t < 1.4 else "5.825.000", t, .05, 2.6, y=1380)
# ---------- 9. teror menjalar: Danu, ibu, bos ----------
@lru_cache(None)
def lorong():
    """Tiga ruang berjajar, dipisah dinding gelap: kamar, rumah ibu, gudang bos."""
    o = Image.new("RGBA", (588, 360), "#0e0a20"); d = ImageDraw.Draw(o)
    def rata(n): q = Image.new("RGBA", (320, 360)); [q.alpha_composite(im) for p, im, _, _ in L(n, 1)]; return q
    g = rata("gang"); g2 = g.copy(); g2.alpha_composite(B("paket"), (140, 196))
    for x, q, c, a in ((0, rata("kamar"), (.62, .6, .8), 80), (204, g, (.42, .36, .62), 112), (408, g2, (.42, .36, .62), 28)): o.paste(malam(q, c).crop((a, 0, a+180, 360)), (x, 0))
    for x in (180, 384): d.rectangle((x, 0, x+23, 359), fill="#141028"); d.rectangle((x, 0, x+1, 359), fill="#3c3054"); d.rectangle((x+22, 0, x+23, 359), fill="#08061a")
    return o
def malam(q, c): a = np.array(q).astype(float); a[..., :3] *= np.array(c); return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
TR = ((90, "danu", .1, "BAYAR SEKARANG!"), (294, "ibu", 1.95, "Anak Ibu berutang!"), (498, "bos", 3.9, "Karyawanmu kabur!"))
def s9(t):
    o = [(1, lorong(), 0, 0)]
    for x, n, a, _ in TR:
        on = halus(t, a, a+.3); k = "teror" if t > a+.1 else "diam" if n != "danu" else "lega"; o += orang(n, k, x, 304, max(0, t-a)); o += [nyala(x+12, 274, 92, "#c82838", (.55+.2*math.sin(t*14))*on), nyala(x+12, 274, 30, "#ff6858", .5*on)]
    return o
def s9_atas(c, kam, t):
    for x, n, a, s in TR:
        e = muncul(t, a+.15, .3) if t > a+.15 else 0
        if e <= 0 or t > a+2.2: continue
        X, Y, m = c.titik(kam, x+6, 226); q = papan(s, 8, "#f03c38", "#fff6e8", "#1b0a22", "#ff9c84"); c.tempel(q, X/c.k-q.shape[1]/2+2*math.sin(t*40)*(1-halus(t, a+.3, a+.7)), Y/c.k-q.shape[0]-8, min(1, e))
# ---------- 10. di balik topeng ----------
@lru_cache(None)
def pipih(n, k, i, s): im = _O(n, k, i, False); w = max(3, round(96*s)); q = im.resize((w, 72), 0); o = Image.new("RGBA", (96, 72)); o.paste(q, ((96-w)//2, 0)); return o
def s10(t):
    o = L("lubang", 1); x, y = 262, 263; u = halus(t, .85, 1.75); c = math.cos(math.pi*u); k = "depan" if c > 0 else "belakang"; s = round(max(.19, abs(c))*16)/16
    if t > 3.0: k = "asli"
    f = O("penolong", k, x, y, t); o += [nyala(x, 228, 96, "#f0a850", .5*(1-u)), nyala(x, 228, 110, "#a02038", .6*halus(t, 2.9, 3.3)), (1, f[1] if s > .97 else pipih("penolong", k, ke("penolong", k, t), s), x-48, y-72)]; return o
# ---------- 11. tali, naik, hapus ----------
def tali(x, y0, y1): return [(1, B("tali"), x-3, y) for y in range(round(y1)-32, round(y0)-32, -32)]
def s11a(t):
    """Sekop dilepas, papan pijakan turun, Danu naik."""
    x, y = 132, 1241; o = L("lubang", 1)[3:]; n = halus(t, 1.55, 3.3); yd = y-150*n*n; g = halus(t, .5, 1.5); o += [nyala(150, 1120, 150, "#c89858", .55*g), nyala(150, 1190, 90, "#e8b870", .4*g)]
    o += [(1, B("sekop", 2 if t < .25 else 1 if t < .4 else 0), 152, y-50+(18*jatuh(t, .1, .3)))]
    if t > .5:
        py = 1241-6-190*(1-(1-u_(t, .45, 1.35))**3*0-halus(t, .45, 1.35))-(y-yd); o += tali(115, 960, py+6)+[(1, B("tali_ujung"), 95, py-30)]
    naik = t > 1.5; o += [O("danu", "naik" if naik else "tengadah", 132, yd-6*halus(t, 1.45, 1.6), t, True)] if naik else orang("danu", "tengadah", 132, y, t, True); return o+depan("lubang")
def s11b(t):
    """Ibu menarik; Danu sampai ke permukaan."""
    o = L("lubang", 1)[:-1]; n = halus(t, -.5, 2.0); yd = 510-196*n; o += [L("lubang", 1)[-1], nyala(120, 236, 120, "#f8c070", .45)]; o += [(1, B("tali"), 94, y) for y in range(250, round(yd)-20, 32) if y+32 < yd+6]+[(1, B("tali"), 94, yd-26), (1, B("tali_ujung"), 77, yd-36)]
    return o+[O("ibu", "tali", 82, 263, t*1.3), O("danu", "naik", 114, yd-5, t+2.6, True)]+depan("lubang")
def s11c(t):
    s = muncul(t, .15, .35)*(1-halus(t, .95, 1.2)); o = L("gang", 1)+[(1, V.bayang(84), 92, 295), (1, B("motor"), 84, 231)]+orang("ibu", "diam", 176, 306, t)+orang("danu", "lega", 218, 308, t+(.0 if t < .9 else .7), True)
    if t > .15 and s > .03: o += [nyala(140, 182, 100, "#b85c98", .4*s), pusat(B("ponsel_besar", lyr("hapus")), 140, 194+6*halus(t, .9, 1.0), s, 1)]
    return o+depan("gang")
def s11c_atas(c, kam, t):
    e = halus(t, 1.2, 1.45)
    if e > 0: q = papan("Kontak OJK 157", 11, "#fff6e0", "#1c5c54", "#1b0a22", "#66c0a0"); c.tempel(q, (LW-q.shape[1])/2, 620+(1-e)*30, e)

# ---------- jadwal: (mulai, isi, kunci kamera, lama pudar masuk, lapisan atas, warna) ----------
k7 = [(t, 160+.35*(gx(dasar(t-.12))-160), dasar(t-.12)-34, 1.5-.12*math.sin(t*.9)) for t in np.arange(-.5, 8.6, .35)]
J = [
 (0, s1, [(0, 142, 1196, 2.4), (.8, 142, 1194, 2.25), (3.3, 159, 1010, .66), (4.4, 160, 985, .6)], 0, s1_atas),
 (4, gang, [(0, 130, 256, 2.1), (.9, 134, 254, 2.0), (2.1, 206, 252, 1.9), (2.8, 208, 246, 1.9), (3.7, 206, 214, 2.2), (5.1, 204, 208, 2.35), (5.9, 170, 190, 1.35), (6.9, 134, 158, 1.78), (8.0, 134, 158, 1.84), (9.0, 168, 246, 1.55), (10.2, 150, 262, 1.9), (11.6, 142, 264, 2.05)], .35, None),
 (15, s4, [(0, 168, 164, 1.5), (.95, 176, 157, 1.86), (1.35, 176, 160, 1.9), (2.1, 176, 206, 2.08), (3.0, 134, 181, 1.0), (5.5, 134, 180, 1.03)], .35, None),
 (20, s5, [(0, 160, 158, 1.5), (1.5, 160, 169, 1.36), (2.7, 178, 171, 1.36), (3.5, 180, 171, 1.36), (4.7, 160, 166, 1.5), (6.4, 160, 164, 1.6)], .35, s5_atas),
 (26, s6, [(0, 104, 158, 2.0), (2.1, 102, 156, 2.25), (3.1, 196, 154, 1.9), (3.9, 196, 155, 2.0), (4.8, 112, 254, 1.75), (6.5, 105, 270, 1.95)], .35, None),
 (32, s7, k7, .5, s7_atas),
 (40.4, None, [(0, 160, 180, 1), (1, 160, 180, 1)], .5, s8_atas),
 (43, s9, [(0, 97, 244, 1.9), (.9, 97, 242, 2.0), (2.4, 299, 242, 1.95), (2.9, 300, 242, 2.0), (4.4, 503, 242, 1.95), (6.6, 505, 242, 2.1)], .4, s9_atas),
 (49, s10, [(0, 236, 214, 1.5), (.9, 250, 222, 1.9), (1.9, 262, 224, 2.3), (2.8, 262, 225, 2.55), (3.6, 256, 218, 2.0), (4.5, 252, 214, 1.9)], .4, None),
 (53, s11a, [(0, 151, 1200, 1.95), (.6, 149, 1198, 1.9), (1.5, 142, 1172, 1.6), (2.6, 141, 1096, 1.5), (4.0, 141, 960, 1.5)], .4, None),
 (55.6, s11b, [(-.3, 124, 436, 1.5), (1.6, 108, 262, 1.6), (3.0, 106, 262, 1.7)], .6, None),
 (57.7, s11c, [(0, 158, 188, 1.35), (.7, 152, 187, 1.38), (1.5, 178, 232, 1.5), (3.0, 184, 240, 1.7)], .4, s11c_atas),
]
NARASI = [(.15, 1.75, "Uang *600 ribu*"), (1.8, 2.95, "bisa jadi utang *5,8 juta.*"), (3.0, 3.95, "Cuma *tiga minggu.*"),
 (4.25, 5.95, "Motor Danu *mogok.*"), (6.0, 7.75, "Tanpa motor, dia *tak bisa kerja.*"), (7.8, 9.8, "Butuh *sejuta,* hari ini juga."), (10.0, 12.2, "Lalu ada pesan: *butuh dana?*", 1290), (12.5, 14.85, "Cair lima menit, *modal KTP!*"),
 (15.2, 16.75, "Danu klik *setuju.*"), (16.9, 19.8, "Tak sadar, *semua kontaknya* ikut diambil."), (20.2, 21.7, "Pinjam *sejuta,*"), (21.8, 24.2, "yang cair cuma *600 ribu.*"), (24.3, 25.85, "Sisanya: *biaya admin.*"),
 (26.2, 28.5, "*Tujuh hari* kemudian,"), (28.9, 31.6, "tagihannya *1,28 juta.*"), (32.3, 35.0, "Buat menutupnya, dia pinjam di *aplikasi lain.*"), (35.2, 36.9, "*Dipotong* lagi."), (37.1, 38.9, "*Pinjam* lagi."), (40.6, 42.85, "Minggu ketiga: *5,8 juta.*"),
 (43.15, 44.7, "Begitu telat, *teror* datang."), (44.8, 46.6, "Ke dia, *ibunya,*"), (46.7, 48.8, "sampai *bosnya.*"), (49.2, 50.75, "Yang tadi *mengulurkan tangan,*"), (50.85, 52.85, "ternyata memberinya *sekop.*"),
 (53.15, 54.9, "*Berhenti menggali.*"), (55.1, 56.3, "*Simpan bukti,*"), (56.35, 57.6, "*cerita ke keluarga,*"), (57.8, 60.3, "hubungi *OJK 157.*")]
@lru_cache(None)
def jalur(i):
    k = J[i][2]; lama = (J[i+1][0] if i+1 < len(J) else 60)-J[i][0]; q = np.arange(-60, round((lama+1)*60)+1)/60; T = [a[0] for a in k]; g = np.exp(-.5*(np.arange(-36, 37)/(13 if i == 5 else 9))**2); g /= g.sum(); o = []
    for j in (1, 2, 3): y = [math.log(a[3]) if j == 3 else a[j] for a in k]; v = V._pchip(T, y, np.clip(q, T[0], T[-1])); v = np.convolve(np.pad(v, 36, mode="edge"), g, "valid"); o.append(np.exp(v) if j == 3 else v)
    return np.stack(o, 1)
def kamera(i, t): q = jalur(i); u = min(len(q)-1.001, max(0, (t+1)*60)); j = int(u); return tuple(q[j]*(1-u+j)+q[j+1]*(u-j))
def lukis(i, t, k):
    c = V.Kanvas(k); kam = kamera(i, t); f = J[i][1]
    if f is None: s8_lukis(c, t)
    else:
        for it in f(max(0, t)): it(c, kam) if callable(it) else c.gambar(kam, *it[:4], **(it[4] if len(it) > 4 else {}))
    if i == 8: c.warna((.82, .7, .86))
    J[i][4] and J[i][4](c, kam, t); return c
def frame(n, k=1.0):
    t = n/FPS; i = max(j for j, q in enumerate(J) if q[0] <= t+1e-9); c = None
    for j in (i, i+1):
        if 0 < j < len(J) and abs(t-J[j][0]) < J[j][3]/2:
            e = halus((t-J[j][0])/J[j][3]+.5); x, y = lukis(j-1, t-J[j-1][0], k), lukis(j, t-J[j][0], k); x.f = V.cv2.addWeighted(x.f, 1-e, y.f, e, 0); c = x
    c = c or lukis(i, t-J[i][0], k)
    for a, b, s, *yy in NARASI:
        if a <= t < b: e = halus(t, a, a+.16)*(1-halus(t, b-.12, b)); q = V.teks(s, 8); c.tempel(q, (LW-q.shape[1])/2, (yy or [300])[0]+(1-e)*26, e)
    return c.f
def cek():
    G = 0; sent = (0, 0); cep = (0, 0)
    for i, q in enumerate(J):
        z_ = (J[i+1][0] if i+1 < len(J) else 60)-q[0]; lalu = None
        for n in range(round(z_*60)):
            t = n/60; cx, cy, z = kamera(i, t)
            if q[1]:
                for it in q[1](t):
                    if callable(it) or it[1].width < 320 or it[1].height < 360: continue
                    p, im = it[0], it[1]; x = 160+(cx-160)*p; kiri = x-90/z; kanan = im.width-x-90/z; y = 180+(cy-180)*p; bawah = it[3]+im.height-y-160/z; atas = y-it[3]-160/z if im.height == 360 else 9
                    if p > 1 and im.height > 360: continue
                    if "lubang" in str(getattr(q[1], "__name__", "")) or (q[1] in (s1, s7, s10, s11a, s11b) and im.height == 360): bawah = 9
                    if min(kiri, kanan, bawah, atas) < (-8 if p > 1 else 0): G += 1; n % 12 == 0 and print(f"detik {q[0]+t:.2f} {q[1].__name__}: lapisan {p} habis", [round(w, 1) for w in (kiri, kanan, atas, bawah)])
            v = np.array((cx, cy, math.log(z)))
            if lalu is not None:
                d = (v-lalu[0])*np.array((6*z, 6*z, 960)); cep = max(cep, (abs(d).max(), q[0]+t))
                if lalu[1] is not None: sent = max(sent, (abs(d-lalu[1]).max(), q[0]+t))
                lalu = (v, d)
            else: lalu = (v, None)
    print(f"gerak terbesar {cep[0]:.1f} px/frame di {cep[1]:.1f} s, perubahan gerak terbesar {sent[0]:.2f} di {sent[1]:.1f} s, celah {G}"); return G
def bagian(a):
    i, n, out = a; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW}x{LH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "22", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for k in range(i, n): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); assert p.wait() == 0; return out
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "satu": Image.fromarray(frame(round(float(sys.argv[3])*FPS))).save(sys.argv[2])
    if m == "cek": sys.exit(bool(cek()))
    if m == "lembar":
        T = [float(q) for q in sys.argv[3:]]; kol = 8; w = Image.new("RGB", (kol*274-4, math.ceil(len(T)/kol)*484-4))
        with ProcessPoolExecutor(4) as ex: F = list(ex.map(frame, [round(q*FPS) for q in T], [.25]*len(T)))
        for j, f in enumerate(F): w.paste(Image.fromarray(f), (j % kol*274, j//kol*484))
        w.save(sys.argv[2])
    if m == "video":
        out = sys.argv[2]; C = 24; Q = [(j*N//C, (j+1)*N//C, f"{out}.{j:02d}.mp4") for j in range(C)]
        with ProcessPoolExecutor(os.cpu_count()) as ex: F = list(ex.map(bagian, Q))
        open(out+".txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in F)); s = sys.argv[3:4]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", out+".txt", *(["-i", s[0], "-c:a", "aac", "-b:a", "192k"] if s else []), "-c:v", "copy", "-t", "60", "-movflags", "+faststart", out], check=True); [os.remove(f) for f in F+[out+".txt"]]
