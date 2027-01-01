"""Latar kisah "yang datang sekop": gang kampung (sore), kamar kos (malam), lubang tinggi, dan mulut lubang dilihat dari dasar.
Lapisan 320 px lebar, layar 180x320 di tengah, tanah y=260. Lubang setinggi 1560 px: kamera turun dari y=180 sampai sekitar 1290.
   python3 tools/build_latar_pinjol.py [gang|kamar|lubang|atas]"""
import json, math, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from build_kisah import BAYER, K, L, R, acak, batu, gumpal, lembar, mix, pita, rumpun, semak, sinar, tepi, W, H
ROOT = Path(__file__).resolve().parent.parent; LT, BD = ROOT/"assets/backgrounds/pinjol", ROOT/"assets/props/pinjol"; T = "#2a0f2e"
BY = lambda h, w=W: np.tile(BAYER, (h//4+1, w//4+1))[:h, :w]
def isi(w, h, ramp, v):
    """Bidang bertekstur: v (0..1) dibulatkan ke anak tangga warna dengan dither."""
    i = np.clip((v*len(ramp)+BY(h, w)*.8).astype(int), 0, len(ramp)-1); return Image.fromarray(np.array([K(c) for c in ramp], np.uint8)[i], "RGBA")
def genting(d, x0, x1, y0, n, C, lereng=0, s=1):
    """Genting tanah liat: baris lengkung bertumpuk. C = (gelap, dasar, terang, sorot)."""
    r = random.Random(s); h = 6
    for j in range(n):
        a, b, y = x0-round(j*lereng), x1+round(j*lereng), y0+j*h
        R(d, a, y, b-a, h, C[1])
        for x in range(a-(j % 2)*3, b, 7):
            c = mix(C[1], C[0], .35) if r.random() < .2 else mix(C[1], C[2], .35) if r.random() < .25 else C[1]
            for i in range(7):
                if a <= x+i < b: z = (0, 1, 2, 2, 2, 1, 0)[i]; R(d, x+i, y, 1, h-2+min(1, z), C[2] if i in (1, 2) else c); d.point((x+i, y+h-3+min(2, z)), fill=C[3] if i == 2 else C[2] if i in (1, 3) else c); d.point((x+i, y+h-2+min(1, z)), fill=C[0])
            if a <= x < b: R(d, x, y, 1, h, C[0])
    R(d, x0-2, y0-3, x1-x0+4, 4, C[2]); R(d, x0-2, y0-3, x1-x0+4, 1, C[3]); [R(d, x, y0-3, 1, 4, C[0]) for x in range(x0+4, x1, 9)]
def seng(d, x0, x1, y0, y1, C, s=1):
    """Atap seng bergelombang, berkarat di beberapa lembar."""
    r = random.Random(s)
    for x in range(x0, x1):
        k = (x-x0) % 5; R(d, x, y0, 1, y1-y0, (C[2], C[1], C[1], C[0], C[1])[k])
    for _ in range((x1-x0)//7): x, y = r.randint(x0, x1-4), r.randint(y0, y1-3); q = r.randint(2, 7); [R(d, x+i, y, 1, min(y1-y, r.randint(2, q+3)), ("#a85c38", "#8a4430", "#c47c48")[(x+i) % 3]) for i in range(min(q, x1-x))]
    for y in range(y0+12, y1, 17): R(d, x0, y, x1-x0, 1, C[0])
    R(d, x0, y1-1, x1-x0, 1, C[0]); R(d, x0, y0, x1-x0, 1, C[2])
def tembok(im, x0, y0, x1, y1, C, s=1, bata=()):
    """Tembok plester bernoda; bata = daftar (x, y, rx, ry) tempat plester terkelupas."""
    w, h = x1-x0, y1-y0; Y, X = np.mgrid[0:h, 0:w]; v = .62+acak(s, h, w, 13)*.28+acak(s+1, h, w, 3)*.1-np.clip((Y-h*.78)/h, 0, 1)*1.7-np.clip(1-Y/9, 0, 1)*.3; im.paste(isi(w, h, C, v), (x0, y0)); d = ImageDraw.Draw(im); n = acak(s+2, h, w, 4)
    for bx, by, rx, ry in bata:
        for y in range(max(0, by-ry-y0), min(h, by+ry-y0)):
            for x in range(max(0, bx-rx-x0), min(w, bx+rx-x0)):
                q = ((x+x0-bx)/rx)**2+((y+y0-by)/ry)**2+n[y, x]*.45
                if q < .8: a = (y+y0) % 5 == 0 or (x+x0+((y+y0)//5 % 2)*5) % 10 == 0; d.point((x+x0, y+y0), fill="#c49a80" if a else ("#b4583c", "#c86c48", "#a04a38")[((x+x0+((y+y0)//5 % 2)*5)//10*7+(y+y0)//5*3) % 3])
                elif q < .95: d.point((x+x0, y+y0), fill=C[0])
def jendela(d, x, y, w, h, nyala=True, kaca="#3c4a6c"):
    R(d, x-3, y-3, w+6, h+6, "#4a2c30"); R(d, x-2, y-2, w+4, h+4, "#b07850"); R(d, x-2, y-2, w+4, 1, "#dcaa70"); R(d, x, y, w, h, "#f4b454" if nyala else kaca)
    if nyala: R(d, x, y, w, h//3, "#fcd888"); R(d, x+2, y, 4, h, "#e08c5c"); R(d, x+2, y, 1, h, "#f4b07c"); R(d, x+w-6, y, 4, h, "#e08c5c")
    else: d.line((x+2, y+h-3, x+w//2, y+1), fill="#6c80a4"); d.line((x+4, y+h-2, x+w//2+2, y+1), fill="#54688c")
    for i in range(1, 3): R(d, x+w*i//3, y, 1, h, "#4a2c30")
    R(d, x, y+h//2, w, 1, "#4a2c30"); R(d, x-5, y+h+2, w+10, 3, "#d4ac7c"); R(d, x-5, y+h+4, w+10, 1, "#6c4438")
def pot(im, x, y, q, C=("#1c3c3c", "#2c6048", "#4c8c50", "#88b85c", "#c8dc7c"), pt="#c0603c", s=1, daun="bulat"):
    d = ImageDraw.Draw(im)
    if daun == "bulat": gumpal(im, [(x+i*q*.5, y-q*1.55-abs(i)*-q*.16, q*.62, q*.6) for i in (-1, 1, 0)]+[(x, y-q*2, q*.6, q*.55)], C, s, .5)
    else:
        r = random.Random(s)
        for i in range(9):
            u = (i-4)/4; t = q*(2.6-abs(u)); P = [(round(x+u*q*1.3*(k/5)**1.3), round(y-q*.8-t*math.sin(k/5*1.9)/1)) for k in range(6)]; d.line(P, fill=C[1+i % 3], width=2); d.line([(a, b-1) for a, b in P[1:4]], fill=C[min(4, 2+i % 3)])
    d.polygon([(x-q*.55, y-q*.9), (x+q*.55, y-q*.9), (x+q*.38, y), (x-q*.38, y)], fill=pt); R(d, round(x-q*.62), round(y-q*.95), round(q*1.24), 2, mix(pt, "#ffd8a0", .4)); d.line((x-q*.4, y-q*.6, x-q*.28, y-1), fill=mix(pt, "#ffd8a0", .35)); d.line((x+q*.4, y-q*.6, x+q*.28, y-1), fill=mix(pt, "#2a0f2e", .45), width=2)
def kabel(d, x0, y0, x1, y1, t, c): d.line([(x0+(x1-x0)*i/24, y0+(y1-y0)*i/24+t*4*(i/24)*(1-i/24)) for i in range(25)], fill=c)

def pagar_gang():
    """Ujung gang di belakang lubang: tembok rendah, pagar bambu, pot."""
    c, d = L(); r = random.Random(8); tembok(c, 0, 222, W, 254, ["#7c4c50", "#a86c58", "#cc9068", "#ecb880"], 51, ((70, 240, 16, 9), (228, 236, 20, 10), (150, 246, 12, 6))); R(d, 0, 219, W, 4, "#dca878"); R(d, 0, 219, W, 1, "#fcdca0"); R(d, 0, 223, W, 1, "#5c3448")
    for x in range(2, W, 8): h = 190+r.randint(-3, 3); R(d, x, h, 4, 219-h, "#a87448"); R(d, x, h, 1, 219-h, "#e0b070"); R(d, x+3, h, 1, 219-h, "#6c4040"); R(d, x, h, 4, 1, "#f4d090"); [R(d, x, y, 4, 1, "#7c5040") for y in range(h+5+x % 5, 218, 11)]
    for y in (198, 211): R(d, 0, y, W, 2, "#7c4c40"); R(d, 0, y, W, 1, "#c89058")
    a = np.array(isi(W, H-250, ["#5c4058", "#7c5868", "#98706c", "#b48c78", "#d0a884"], .5+acak(53, H-250, W, 6)*.3)); c.paste(Image.fromarray(a), (0, 250)); R(d, 0, 250, W, 1, "#4c3450")
    for i, x in enumerate((38, 54, 262, 284, 112, 206)): pot(c, x, 258, (10, 8, 9, 11, 7, 7)[i], s=i+2, daun="bulat" if i % 2 else "b", pt=("#c0603c", "#e8dcc0", "#5c98b0")[i % 3])
    return c

# ---------- gang kampung, sore ----------
def langit_gang():
    a, d = L(); pita(d, 0, 236, ["#4c6c9c", "#7488ac", "#a89cac", "#d8a49c", "#f4b080", "#fcc878", "#fee09c"]); sinar(a, 168, 176, 138, ["#e4a88c", "#f0b080", "#f8bc78", "#fccc80", "#fed890", "#fee6a8", "#fff2c8"]); d.ellipse((150, 158, 186, 194), fill="#fff8dc"); R(d, 0, 236, W, H, "#e8a078")
    for i, (x, y, z) in enumerate(((52, 62, 26), (250, 44, 34), (206, 112, 20), (18, 128, 22), (300, 142, 20), (120, 100, 13))): gumpal(a, [(x+j*z*.62, y+abs(j)*z*.11, z*(.62-.1*abs(j)), z*(.3-.06*abs(j))) for j in (-2, 2, -1, 1, 0)], ["#b8849c", "#dca098", "#f4bc98", "#fcd8a8", "#fff0cc"], i+3, .4, (-.2, -.8, .4))
    for x, y in ((96, 78), (105, 84), (84, 88), (222, 88)): d.line((x-4, y-2, x, y, x+4, y-2), fill="#6c5878")                       # burung
    d.polygon([(132, 38), (139, 46), (132, 58), (125, 46)], fill="#e84848"); d.polygon([(132, 38), (132, 58), (125, 46)], fill="#fcc048"); R(d, 125, 46, 15, 1, "#7c3040"); d.line([(132, 58), (134, 64), (131, 70), (134, 76)], fill="#7c3040"); kabel(d, 132, 50, 214, 190, 12, "#e8c8b0")     # layang-layang
    return a
def kota_gang():
    b, d = L(); C = ("#b88498", "#a87490", "#986888"); r = random.Random(5)
    for x, w, h in ((-4, 26, 74), (24, 16, 108), (44, 30, 58), (78, 18, 92), (214, 22, 84), (240, 15, 120), (258, 30, 66), (292, 32, 96)):
        y = 224-h; c = C[x % 3]; R(d, x, y, w, 240, c); R(d, x, y, 2, 240, mix(c, "#ffd8b0", .4)); R(d, x+w-3, y, 3, 240, mix(c, "#5c3c68", .35)); x % 2 or R(d, x+w//2, y-9, 1, 9, c)
        for yy in range(y+5, 226, 6): [r.random() < .55 and R(d, xx, yy, 2, 3, "#fce0a0" if r.random() < .35 else mix(c, "#5c3c68", .3)) for xx in range(x+4, x+w-4, 5)]
    c = "#8c6488"; d.pieslice((118, 168, 150, 204), 180, 360, fill=c); R(d, 114, 186, 40, 40, c); d.polygon([(134, 160), (131, 170), (137, 170)], fill=c); d.arc((130, 153, 138, 161), 30, 330, fill=c); d.arc((122, 172, 146, 200), 190, 260, fill="#c898a8")     # kubah dan menara
    for x in (106, 158): R(d, x, 158, 6, 70, c); R(d, x-2, 172, 10, 3, mix(c, "#ffd8b0", .3)); d.polygon([(x, 158), (x+3, 146), (x+6, 158)], fill=c); R(d, x, 158, 1, 70, "#c090a4")
    semak(b, 226, lambda x: 4*math.sin(x*.05), 9, 9, ["#6c5c7c", "#806c80", "#988488", "#b8a090"], 9); R(d, 0, 230, W, 130, "#806c80"); return b
def atap_gang():
    c, d = L(); TL = (("#7c3438", "#b45440", "#dc7c50", "#f8b070"), ("#6c3038", "#9c4840", "#c46c50", "#e89c68"), ("#5c3040", "#8c4844", "#b06854", "#d89874")); SG = ("#54688c", "#7c90ac", "#b4c4cc")
    def rumah(x0, x1, y, n, k, s, t=46):
        tembok(c, x0+5, y+n*6, x1-5, y+n*6+t, [mix(v, "#8c5c70", .25) for v in (("#8c6868", "#b48c7c", "#d8b494", "#f0d4ac"), ("#50747c", "#70989c", "#98bcb0", "#c4dcc4"), ("#a06c50", "#c8905c", "#e8b874", "#f8d898"))[s % 3]], s); genting(d, x0, x1, y, n, TL[k], .6, s) if k < 3 else seng(d, x0-3, x1+3, y, y+n*6, SG, s)
        R(d, x0-3, y+n*6, x1-x0+6, 2, "#4c2c40"); xx = x0+14
        while xx < x1-16: jendela(d, xx, y+n*6+10, 11, 13, (xx+s) % 3 != 0); xx += 27
    def toren(x, y, cc): R(d, x-2, y, 1, 12, "#5c3c50"); R(d, x+13, y, 1, 12, "#5c3c50"); d.line((x-2, y+11, x+13, y), fill="#5c3c50"); R(d, x-3, y-1, 18, 2, "#8c6468"); d.rounded_rectangle((x-1, y-20, x+12, y-2), 3, fill=cc); R(d, x, y-18, 2, 15, mix(cc, "#fff0d0", .5)); R(d, x+9, y-18, 3, 16, mix(cc, "#3c1c40", .4)); [R(d, x-1, y-j, 14, 1, mix(cc, "#3c1c40", .3)) for j in (6, 11, 16)]; R(d, x+3, y-22, 6, 2, mix(cc, "#3c1c40", .3))
    def antena(x, y): R(d, x, y-26, 1, 26, "#5c3c50"); [R(d, x-7+i, y-26+i*3, 14-2*i, 1, "#5c3c50") for i in (0, 1, 2)]
    rumah(-8, 62, 168, 5, 1, 1); rumah(238, 330, 162, 5, 2, 2); toren(40, 168, "#f08844"); antena(262, 162); rumah(52, 118, 186, 4, 3, 3); rumah(196, 252, 184, 4, 0, 4); toren(218, 184, "#5490bc"); antena(74, 186); rumah(106, 158, 202, 3, 2, 5, 30); rumah(164, 204, 204, 3, 1, 6, 30)
    kabel(d, 66, 182, 200, 180, 7, "#5c3c50")                                                                                      # jemuran di atap
    for i, (cc, h) in enumerate((("#e85c5c", 12), ("#f4e4c4", 15), ("#5ca0c4", 11), ("#f4c04c", 13), ("#7cb47c", 14), ("#f4e4c4", 10))):
        x = 82+i*19; u = (x-66)/134; y = round(182-2*u+28*u*(1-u)); R(d, x, y, 10, h, cc); R(d, x+7, y+1, 3, h-1, mix(cc, "#5c3060", .3)); R(d, x-2, y, 14, 4, cc) if i % 2 == 0 else None; R(d, x, y, 10, 1, mix(cc, "#ffffff", .4))
    R(d, 0, 238, W, 122, "#8c6468"); return c
def gang():
    c, d = L(); r = random.Random(3); Y, X = np.mgrid[0:H, 0:W].astype(float)
    k = np.clip((Y-232)/128, 0, 1); im = isi(W, H, ["#5c4058", "#7c5868", "#98706c", "#b48c78", "#d0a884", "#ecc898"], .5+acak(31, q=9)*.25+acak(32, q=2)*.13-k*.12+np.clip(1-np.abs(X-164-10*np.sin(k*2))/(16+70*k), -.25, .35)); a = np.array(im); a[:232] = 0; c.paste(Image.fromarray(a), (0, 0))
    y = 236.0; j = 0
    while y < H:                                                                                                                   # paving blok, makin dekat makin besar
        z = (y-226)/134; h = 3+10*z; R(d, 0, round(y), W, 1, "#6c4c60"); R(d, 0, round(y)+1, W, 1, "#d4ac88") if z > .25 else None
        for i in range(-12, 13): x = 164+(i+(j % 2)*.5)*(9+30*z); x2 = 164+(i+(j % 2)*.5)*(9+30*(z+h/134)); d.line((x, y, x2, y+h), fill="#6c4c60")
        y += h; j += 1
    for x0, x1, s in ((94, 112, 1), (212, 234, 2)):                                                                                # selokan kecil di tepi
        for yy in range(236, H): z = (yy-236)/124; q = round(108-z*96) if s == 1 else round(216+z*92); R(d, q-round(2+4*z), yy, round(4+8*z), 1, "#4c3854"); R(d, q-round(2+4*z), yy, 1, 1, "#c8a088"); R(d, q-round(4*z), yy, round(2+4*z), 1, "#5c7488" if (yy*7 % 11) else "#a4bcb8")
    # kiri: warung
    tembok(c, -2, 128, 98, 248, ["#2c6068", "#3c8484", "#5cac9c", "#8cd0b0", "#b8e4c0"], 11, ((84, 232, 18, 16), (8, 150, 16, 12)))
    seng(d, -4, 112, 112, 134, ("#5c7090", "#8ca0b4", "#c8d4d4"), 5); R(d, -4, 134, 117, 3, "#4c2c40")
    R(d, 6, 152, 76, 66, "#3c2034"); R(d, 8, 154, 72, 62, "#6c3c34"); R(d, 8, 154, 72, 20, "#8c5038")
    for yy in (172, 188): R(d, 8, yy, 72, 2, "#c88450"); R(d, 8, yy+2, 72, 1, "#4c2830")
    PAL = ("#e85050", "#f8c048", "#58a8d0", "#78c068", "#f48cac", "#f4ecd0", "#a874c8")
    for yy, t in ((172, 9), (188, 10)):
        x = 10
        while x < 74: w, cc, hh = r.randint(4, 7), r.choice(PAL), r.randint(t-3, t); R(d, x, yy-hh, w, hh, cc); R(d, x, yy-hh, 1, hh, mix(cc, "#ffffff", .45)); R(d, x+w-1, yy-hh, 1, hh, mix(cc, "#3c1030", .4)); R(d, x+1, yy-hh//2-1, w-2, 2, mix(cc, "#ffffff", .6)); x += w+1
    for i, x in enumerate(range(10, 80, 6)):                                                                                       # renteng saset
        cc = PAL[(i*3) % 7]; [(R(d, x, 154+q*5, 4, 4, cc), R(d, x, 154+q*5, 4, 1, mix(cc, "#ffffff", .5)), R(d, x+3, 155+q*5, 1, 3, mix(cc, "#3c1030", .35))) for q in range((2, 3, 2, 1)[i % 4])]
    R(d, 2, 206, 86, 5, "#e0a060"); R(d, 2, 206, 86, 1, "#fcd898"); R(d, 2, 211, 86, 34, "#a05c40"); [R(d, x, 212, 1, 33, "#6c3834") for x in range(2, 88, 11)]; R(d, 2, 243, 86, 2, "#4c2830")
    for i, x in enumerate((8, 22, 36)): d.rounded_rectangle((x, 192, x+10, 205), 2, fill="#a8ccc8"); R(d, x+2, 197, 7, 8, ("#d88848", "#f0c868", "#c05c4c")[i]); R(d, x+1, 191, 8, 3, "#d84848"); R(d, x+1, 194, 1, 10, "#eefaf0")      # stoples
    for x in (52, 59, 66): R(d, x, 196, 5, 10, "#58b4d8"); R(d, x+1, 193, 3, 3, "#f4f4e4"); R(d, x, 196, 1, 10, "#c0ecf4"); R(d, x, 200, 5, 2, "#f4f4e4")
    for x in range(-4, 112): u = (x+4) % 16; yy = 137+(3 if 3 < u < 12 else 2); R(d, x, 137, 1, yy-130, ("#e85450", "#fcecc8")[((x+4)//8) % 2]); d.point((x, yy+6), fill=("#a83848", "#d4ac8c")[((x+4)//8) % 2])                     # tenda bergaris
    R(d, 88, 138, 3, 110, "#6c3c38"); R(d, 88, 138, 1, 110, "#c88858")
    d.polygon([(93, 226), (108, 226), (106, 230), (95, 230)], fill="#dc5050"); R(d, 92, 224, 17, 3, "#f47c64"); [R(d, x, 230, 2, 16, "#a83c4c") for x in (94, 105)]; R(d, 94, 238, 12, 1, "#a83c4c")                                     # kursi plastik
    # kanan: rumah kos
    tembok(c, 226, 116, 324, 252, ["#a4684c", "#cc9058", "#ecb870", "#fcd898", "#feeab8"], 21, ((236, 236, 16, 22), (306, 136, 20, 14), (262, 126, 10, 7)))
    genting(d, 224, 328, 86, 5, ("#6c2c38", "#a84c40", "#d47450", "#f8ac70"), 1.2, 9); R(d, 217, 116, 110, 3, "#4c2c40"); R(d, 217, 119, 110, 2, "#8c5c50")
    jendela(d, 240, 150, 24, 30); R(d, 276, 148, 30, 98, "#4a2c30"); R(d, 278, 150, 26, 96, "#4c84a0"); R(d, 278, 150, 2, 96, "#84bcc8"); R(d, 301, 150, 3, 96, "#305c80"); [(R(d, 282, yy, 17, 24, "#3c6c90"), R(d, 283, yy+1, 15, 1, "#2c5074"), R(d, 283, yy+22, 15, 1, "#7cb0c0")) for yy in (156, 186, 216)]; R(d, 299, 200, 2, 4, "#f8d070")
    R(d, 266, 138, 46, 4, "#8c5c50"); R(d, 266, 138, 46, 1, "#f8dca4")
    for x in (270, 312): pass
    R(d, 222, 134, 15, 2, "#6c3c38"); R(d, 226, 136, 1, 7, "#6c3c38"); d.rounded_rectangle((220, 143, 233, 158), 4, outline="#b07848"); [R(d, x, 144, 1, 14, "#b07848") for x in (223, 226, 229)]; R(d, 219, 157, 16, 2, "#7c4c38"); R(d, 225, 151, 4, 4, "#f4e4a0"); R(d, 228, 150, 2, 2, "#f4a048")                         # sangkar burung
    d.polygon([(228, 196), (246, 196), (246, 214), (228, 214)], fill="#f4f0e0"); R(d, 228, 196, 18, 5, "#dc4c4c"); [R(d, 231, y, 12-(y % 5), 1, "#7c6c80") for y in (204, 207, 210)]; R(d, 228, 214, 19, 1, "#8c5c50")                                 # papan "terima kos" (tanpa tulisan)
    for x, y, q, s, da in ((232, 262, 10, 3, "b"), (252, 258, 9, 5, "bulat"), (270, 262, 8, 6, "bulat"), (316, 262, 11, 8, "b")): pot(c, x, y, q, s=s, daun=da, pt=("#c0603c", "#e8dcc0", "#5c98b0")[s % 3])
    # tiang listrik dan kabel kusut
    R(d, 205, 30, 5, 218, "#6c5468"); R(d, 205, 30, 2, 218, "#b49494"); R(d, 209, 30, 1, 218, "#4c3450"); R(d, 192, 42, 31, 3, "#6c5468"); R(d, 194, 52, 27, 3, "#6c5468"); [R(d, x, 38, 2, 4, "#d8e4dc") for x in (194, 200, 213, 219)]
    for i, (x1, y1, t) in enumerate(((-10, 24, 20), (-10, 40, 26), (-10, 62, 15), (-10, 50, 32), (330, 20, 12), (330, 34, 18), (330, 62, 12), (330, 48, 9))): kabel(d, 207, 40+i % 4*5, x1, y1, t, "#4c3450")
    d.ellipse((196, 58, 208, 74), outline="#4c3450"); d.ellipse((199, 60, 212, 73), outline="#4c3450"); R(d, 212, 62, 12, 15, "#8c7c8c"); R(d, 212, 62, 12, 2, "#c4b0ac"); R(d, 215, 68, 6, 1, "#5c4860"); R(d, 196, 82, 12, 2, "#6c5468"); d.polygon([(188, 82), (198, 82), (201, 87), (185, 87)], fill="#5c4860"); R(d, 187, 87, 12, 2, "#fff0b0")
    e, d = L(); G = ("#152c34", "#1f4440", "#2f6048", "#508450", "#8cb05c")
    for x, y, q, s in ((14, 372, 34, 4), (306, 374, 36, 7)): pot(e, x, y, q, G, "#8c4438", s, "b")
    for s, x0 in ((1, 0), (-1, W)): gumpal(e, [(x0+s*q, y, z, z*.55) for q, y, z in ((4, 4, 24), (30, 10, 18), (54, 4, 15), (14, 24, 15))], ["#142c34", "#1d4440", "#2f6448", "#5c8c50", "#a4bc64"], 30+s, .6)
    return [("langit", langit_gang(), .1), ("kota", kota_gang(), .25), ("atap", atap_gang(), .5), ("gang", c, 1), ("depan", e, 1.5)]

# ---------- kamar kos, malam ----------
def kamar():
    c, d = L(); c.paste(isi(W, H, ["#1c2444", "#28385c", "#385070", "#4c6c84", "#6c9098", "#9cb8a4"], .5+acak(41, q=23)*.11+acak(42, q=3)*.05-np.clip((np.mgrid[0:H, 0:W][0]-200)/90, 0, 1)*.25+np.clip(1-np.hypot(np.mgrid[0:H, 0:W][1]-176, np.mgrid[0:H, 0:W][0]-66)/120, 0, 1)*.42), (0, 0))
    R(d, 0, 0, W, 22, "#181c38"); R(d, 0, 22, W, 3, "#485878")
    R(d, 68, 68, 84, 84, "#1c1830"); R(d, 70, 70, 80, 80, "#8c6050"); R(d, 70, 70, 80, 2, "#c89468"); im, q = L(72, 72); pita(q, 0, 72, ["#141838", "#1c2450", "#2c3468", "#4c4880", "#845c8c"], 72); r = random.Random(4)     # jendela: kota malam
    for _ in range(22): R(q, r.randint(0, 71), r.randint(0, 36), 1, 1, r.choice(("#f4e8d0", "#8494c8")))
    q.ellipse((44, 8, 60, 24), fill="#fcecc0"); q.ellipse((49, 7, 67, 25), fill="#1c2450")
    for x, w, h in ((0, 13, 30), (15, 9, 44), (26, 15, 24), (43, 11, 36), (56, 16, 28)): R(q, x, 72-h, w, h, "#201c44"); [r.random() < .5 and R(q, xx, yy, 2, 2, r.choice(("#fcc860", "#f4a058", "#8cc0dc"))) for xx in range(x+2, x+w-2, 4) for yy in range(75-h, 70, 5)]
    c.paste(im, (74, 74)); R(d, 109, 70, 3, 80, "#8c6050"); R(d, 74, 108, 72, 2, "#8c6050"); [R(d, x, 74, 1, 72, "#3c2c44") for x in range(83, 146, 9)]; R(d, 64, 150, 92, 4, "#a87458"); R(d, 64, 150, 92, 1, "#dca878"); R(d, 64, 154, 92, 1, "#1c1830")
    for s, x in ((1, 62), (-1, 144)):                                                                                              # gorden
        for i in range(16): h = 88+round(2*math.sin(i*.9)); R(d, x+i, 64, 1, h, ("#a84858", "#c86068", "#e08478", "#c86068", "#883850")[i % 5]); d.point((x+i, 64+h), fill="#3c1c38")
    R(d, 56, 61, 110, 3, "#c89468"); R(d, 56, 61, 110, 1, "#f4cc94"); R(d, 54, 60, 3, 5, "#f4cc94"); R(d, 165, 60, 3, 5, "#f4cc94")
    # lampu gantung, kabel, sakelar
    R(d, 176, 0, 1, 46, "#141428"); d.polygon([(172, 46), (181, 46), (187, 54), (166, 54)], fill="#28304c"); d.line((172, 46, 166, 54), fill="#5c7490"); R(d, 165, 54, 24, 1, "#141428"); d.ellipse((171, 51, 182, 62), fill="#fff0b0"); R(d, 173, 53, 3, 3, "#ffffff")
    kabel(d, 176, 8, 320, 34, 10, "#141c34"); R(d, 206, 156, 9, 11, "#d4d4c4"); R(d, 208, 159, 5, 5, "#8c98a0"); R(d, 208, 159, 5, 2, "#f4f4e4")
    # gantungan: jaket, helm, handuk
    R(d, 222, 100, 76, 5, "#8c5c48"); R(d, 222, 100, 76, 1, "#c89468"); [R(d, x, 105, 2, 4, "#d4c0a0") for x in (230, 254, 282)]
    d.pieslice((218, 108, 246, 138), 180, 360, fill="#f0b03c"); R(d, 218, 122, 29, 6, "#f0b03c"); R(d, 218, 126, 29, 2, "#a86428"); d.arc((221, 110, 236, 130), 190, 260, fill="#ffe08c", width=2); d.polygon([(232, 118), (248, 120), (247, 126), (233, 126)], fill="#284060"); d.line((235, 120, 245, 121), fill="#8cb8d8")
    d.polygon([(250, 110), (262, 110), (270, 118), (268, 158), (246, 158), (243, 118)], fill="#3a62ac"); d.polygon([(262, 110), (270, 118), (268, 158), (262, 158)], fill="#28407c"); R(d, 256, 112, 1, 46, "#1c2650"); R(d, 245, 132, 24, 3, "#f4e0bc"); R(d, 244, 120, 2, 30, "#5c90d4"); R(d, 246, 156, 22, 2, "#f8b83c")
    R(d, 277, 109, 15, 42, "#e0b0a0"); R(d, 277, 109, 3, 42, "#f8d8c0"); R(d, 288, 109, 4, 42, "#a87484"); R(d, 277, 140, 15, 3, "#c85c68"); R(d, 277, 145, 15, 1, "#c85c68")
    # kalender
    R(d, 178, 84, 32, 42, "#1c1830"); R(d, 179, 85, 30, 40, "#f4ecd4"); R(d, 179, 85, 30, 10, "#d84c50"); R(d, 179, 94, 30, 1, "#983448"); [R(d, x, 82, 2, 5, "#c0c8d0") for x in (185, 201)]; [R(d, 182+i*4, 99+j*5, 2, 3, "#d84c50" if i == 6 else "#a89c9c") for i in range(7) for j in range(5)]
    e, d = L(); k = np.mgrid[0:H, 0:W]; im = isi(W, H, ["#242444", "#343858", "#4c5070", "#6c7088", "#949ca4"], .42+acak(51, q=11)*.18+acak(52, q=2)*.06+np.clip(1-np.hypot((k[1]-170)/110, (k[0]-280)/50), 0, 1)*.42); a = np.array(im); a[:236] = 0; e.paste(Image.fromarray(a), (0, 0))
    y = 236.0
    while y < H: z = (y-236)/124; R(d, 0, round(y), W, 1, "#242444"); R(d, 0, round(y)+1, W, 1, "#7c8498") if z > .1 else None; y += 7+20*z                            # ubin
    for i in range(-14, 15): d.line((160+i*20, 236, 160+i*58, H), fill="#242444")
    R(d, 0, 228, W, 8, "#5c4050"); R(d, 0, 228, W, 1, "#94706c"); R(d, 0, 235, W, 1, "#1c1830")
    # kasur tipis, bantal, sarung
    d.polygon([(6, 262), (112, 262), (96, 290), (-14, 290)], fill="#6c5c94"); d.polygon([(-14, 290), (96, 290), (96, 298), (-14, 298)], fill="#443c70"); d.polygon([(112, 262), (112, 269), (96, 298), (96, 290)], fill="#342c58"); [d.line((6+i*13, 262, -14+i*13, 290), fill="#8474ac") for i in range(1, 8)]; [d.line((-4-j*5+4, 268+j*7, 108-j*5, 268+j*7), fill="#584c84") for j in range(3)]; d.line((6, 262, 112, 262), fill="#a898cc")
    gumpal(e, [(20, 266, 15, 7), (30, 268, 13, 6)], ["#a87c84", "#d0a89c", "#f0d4b8", "#fcecd4"], 3, .15); 
    P = lambda u, v: (51+u*56-v*20, 262+v*28)                                                                                       # sarung kotak-kotak dilipat di kaki kasur
    d.polygon([P(0, .06), P(1, .06), P(1, .94), P(0, .94)], fill="#2c6c74"); [d.polygon([P(u, .06), P(u+.11, .06), P(u+.11, .94), P(u, .94)], fill="#3c8c88") for u in (.06, .32, .58, .82)]; [d.line((*P(0, v), *P(1, v)), fill=q, width=2) for v, q in ((.25, "#8c4460"), (.52, "#d88c60"), (.78, "#8c4460"))]
    d.line((*P(0, .06), *P(1, .06)), fill="#84ccb8"); d.polygon([P(0, .94), P(1, .94), (P(1, .94)[0], P(1, .94)[1]+3), (P(0, .94)[0], P(0, .94)[1]+3)], fill="#1c4858"); d.line([P(.44, .06), P(.47, .4), P(.43, .94)], fill="#1c4858"); d.line([P(.46, .06), P(.49, .4), P(.45, .94)], fill="#6cb4a4")
    # lemari plastik, paket, galon, kipas
    R(d, 264, 168, 58, 82, "#1c1830"); [(R(d, 266, yy, 56, 24, ("#c86480", "#58a0b0", "#c86480")[i]), R(d, 266, yy, 56, 2, ("#f49cac", "#94d0d0", "#f49cac")[i]), R(d, 288, yy+9, 16, 3, "#fce4d4"), R(d, 266, yy+22, 56, 2, ("#843c60", "#306c84", "#843c60")[i])) for i, yy in enumerate((170, 196, 222))]
    for x, y, w, h in ((212, 226, 40, 30), (222, 202, 26, 24), (190, 240, 22, 18)): R(d, x-1, y-1, w+2, h+2, "#1c1830"); R(d, x, y, w, h, "#b07c50"); R(d, x, y, w, 4, "#dcac74"); R(d, x+w-5, y+4, 5, h-4, "#845438"); R(d, x+w//2-3, y, 6, h, "#d4b48c"); R(d, x+4, y+h-10, 8, 6, "#f4e8d0"); R(d, x+5, y+h-8, 5, 1, "#6c4438")
    d.rounded_rectangle((132, 214, 152, 250), 5, fill="#4c94bc"); R(d, 134, 219, 3, 27, "#a8dcec"); R(d, 148, 218, 3, 30, "#2c6490"); [R(d, 133, y, 19, 1, "#2c6490") for y in (226, 234, 242)]; R(d, 138, 208, 8, 7, "#4c94bc"); R(d, 137, 206, 10, 3, "#e8f0e4")
    R(d, 167, 224, 3, 30, "#a8b4bc"); R(d, 159, 253, 19, 4, "#68788c"); R(d, 159, 253, 19, 1, "#c8d4d8"); d.ellipse((155, 200, 181, 226), fill="#28304c", outline="#a8b4bc"); [d.pieslice((157, 202, 179, 224), a0, a0+62, fill="#5ca4b8") for a0 in (20, 140, 260)]; d.ellipse((165, 210, 171, 216), fill="#f4f0dc"); [d.arc((157+i*3, 202+i*3, 179-i*3, 224-i*3), 0, 360, fill="#8494a8") for i in (1, 2)]
    for x, h in ((196, 5), (203, 7)): R(d, x, 272-h, 5, h, "#e8e4d4"); R(d, x+4, 272-h, 1, h, "#a098a4"); R(d, x, 272-h, 5, 1, "#6c3c34")                                                                         # gelas kopi
    return [("dinding", c, .8), ("lantai", e, 1)]

# ---------- lubang tinggi ----------
PENUH = None; LH = 1560; LANTAI = (540, 870, 1240); MUKA = 260
RUANG = ((MUKA, 540, 92, 228), (540, 556, 130, 228), (556, 870, 112, 242), (870, 886, 112, 194), (886, 1240, 82, 204))                # (y0, y1, kiri, kanan)
TN = ((300, ("#4c3050", "#6c4858", "#8c6460", "#b08870", "#d4b088")), (470, ("#54283c", "#7c3c40", "#a85848", "#cc7c54", "#eca86c")), (700, ("#44243c", "#683444", "#8c4c4c", "#ac6c58", "#cc9470")), (930, ("#302440", "#4c3450", "#684860", "#88646c", "#ac8880")), (1160, ("#241f40", "#383054", "#504468", "#6c5c7c", "#8c7c94")), (LH, ("#171a38", "#242848", "#343a5c", "#4a5274", "#687494")))
def redup(y): return min(1, max(0, (y-380)/900))
def gelapkan(a, kuat=.72, y0=0):
    """Makin dalam makin gelap dan kebiruan, dalam delapan anak tangga ber-dither."""
    h, w = a.shape[:2]; y = np.arange(y0, y0+h)[:, None]; u = np.clip((y-380)/900, 0, 1)*kuat; q = np.clip(np.floor(u*14+acak(99, h, w, 2)*.55+.5), 0, 14)/14; c = np.array((14, 16, 44)); o = a.astype(float); o[..., :3] = o[..., :3]*(1-q[..., None])+c*q[..., None]; return o.astype(np.uint8)
def lubang():
    Y, X = np.mgrid[0:LH, 0:W]; r = random.Random(7); n1, n2, n3 = acak(61, LH, W, 15), acak(62, LH, W, 5), acak(63, LH, W, 2); ramps = [np.array([K(c) for c in t[1]], np.uint8) for t in TN]
    yy = Y+n1*16+7*np.sin(X*.03); st = np.searchsorted([t[0] for t in TN], np.clip(yy, 0, LH-1), "right"); st = np.minimum(st, len(TN)-1); RP = np.stack(ramps)
    kiri, kanan = np.zeros(LH), np.full(LH, -1.0)
    for a, b, l, k in RUANG: kiri[a:b] = l; kanan[a:b] = k
    for y0 in (556, 886):                                                                                                          # langit-langit cekungan melengkung, tidak bersudut
        for i in range(26): u = math.sqrt(1-(1-i/26)**2); kiri[y0+i] = kiri[y0-1]+(kiri[y0+26]-kiri[y0-1])*u; kanan[y0+i] = kanan[y0-1]+(kanan[y0+26]-kanan[y0-1])*u
    g = 2.6*np.sin(np.arange(LH)*.21)+np.array([acak(64, LH, 4, 4)[i, 0] for i in range(LH)])*4; h2 = 2.6*np.sin(np.arange(LH)*.17+2)+np.array([acak(65, LH, 4, 4)[i, 0] for i in range(LH)])*4
    rongga = (X >= (kiri+g)[:, None]) & (X <= (kanan+h2)[:, None]) & (Y >= MUKA); rongga[LANTAI[2]:] = False
    # dinding belakang: bekas galian melengkung
    v = .36+n1*.22+n2*.12+n3*.06+np.clip(1-abs(X-160)/110, 0, 1)*.16; i = np.clip((v*5+BY(LH)*.7).astype(int), 0, 4); bk = RP[st, i].copy()
    for _ in range(720):
        sx, sy, pj, mr, tb = r.randint(66, 262), r.randint(MUKA+6, LANTAI[2]-4), r.randint(5, 15), r.choice((-1, 1))*r.uniform(.25, .7), r.randint(2, 4)
        for a in range(pj):
            x, y = sx+a, round(sy+a*mr+math.sin(a*1.1+sx)*.6)
            if x < W and MUKA < y < LH-8: q = st[y, x]; bk[y, x] = RP[q, 0]; 1 <= a < pj-1 and [bk.__setitem__((y+k, x), RP[q, (1, 3, 2, 2)[k-1]]) for k in range(1, tb+1)]
    bk[..., :3] = (bk[..., :3]*.66+np.array((30, 14, 44))*.34).astype(np.uint8); bk[:MUKA] = 0
    # tanah berpenampang
    v = .5+n1*.3+n2*.16+n3*.1; i = np.clip((v*5+BY(LH)*.7).astype(int), 0, 4); tn = RP[st, i].copy(); im = Image.fromarray(tn, "RGBA"); d = ImageDraw.Draw(im)
    for _ in range(150):                                                                                                          # batu tertanam, makin dalam makin besar
        y = r.randint(MUKA+24, LH-20); x = r.choice((r.randint(0, 110), r.randint(205, W))) if y < LANTAI[2] else r.randint(0, W); q = r.uniform(4, 7+8*redup(y)); t = Image.new("RGBA", (48, 48)); C = TN[st[y, min(W-1, x)]][1]; batu(t, 24, 30, q, (C[0], C[1], mix(C[2], "#8c94a8", .4), mix(C[3], "#a8b0c0", .5), mix(C[4], "#d0d8dc", .5)), r.randint(0, 99)); im.alpha_composite(tepi(t, C[0]), (max(0, x-24), max(0, y-30)), (max(0, 24-x), 0))
    for x0, y0, s in ((36, 282, 1), (70, 276, 2), (258, 280, 3), (292, 284, 4), (20, 330, 5), (300, 350, 6), (246, 300, 7)):           # akar
        P = [(x0, y0)]; [P.append((P[-1][0]+r.randint(-6, 6), P[-1][1]+r.randint(5, 11))) for _ in range(r.randint(5, 10))]; d.line(P, fill="#3c2038", width=2); d.line([(a-1, b) for a, b in P], fill="#b88468"); [d.line((a, b, a+r.randint(-13, 13), b+r.randint(3, 10)), fill="#8c5c50") for a, b in P[2::2]]
    R(d, 0, 322, 92, 9, "#5c7088"); R(d, 0, 322, 92, 2, "#a8c0c8"); R(d, 0, 329, 92, 2, "#34445c"); [R(d, x, 320, 6, 13, "#748ca0") for x in (26, 74)]; R(d, 228, 356, 92, 7, "#b87048"); R(d, 228, 356, 92, 2, "#e8a870"); R(d, 228, 361, 92, 2, "#6c3438")              # pipa
    BW = Image.new("RGBA", (W, LH)); b = ImageDraw.Draw(BW)
    for j in range(64):                                                                                                           # yang terkubur: koin, nota, ponsel
        y = 430+j*12+r.randint(-5, 5); x = r.choice((r.randint(4, 100), r.randint(214, 314))); k = j % 4
        if k in (0, 2): b.ellipse((x-3, y-3, x+3, y+3), fill="#c88838"); b.arc((x-3, y-3, x+3, y+3), 150, 300, fill="#fce08c"); R(b, x-1, y-1, 2, 3, "#8c5428")
        elif k == 1: b.polygon([(x, y), (x+9, y+2), (x+7, y+14), (x-2, y+12)], fill="#e4d8c4"); [b.line((x+1, y+3+q*3, x+6, y+4+q*3), fill="#a04858" if q == 2 else "#9c8c94") for q in range(3)]
        else: b.polygon([(x, y), (x+8, y+2), (x+5, y+16), (x-3, y+14)], fill="#3c2464"); b.polygon([(x+1, y+2), (x+6, y+3), (x+4, y+13), (x-1, y+12)], fill="#c05ca0"); b.line((x+1, y+2, x+6, y+3), fill="#ffb4d0")
    im.alpha_composite(tepi(BW, "#241434")); tn = np.array(im)
    # permukaan: paving dan tanah gembur
    im = Image.fromarray(tn, "RGBA"); d = ImageDraw.Draw(im); R(d, 0, MUKA, W, 15, "#8c7078"); R(d, 0, MUKA, W, 2, "#f0cca0"); [(R(d, x, MUKA, 1, 11, "#4c3450"), R(d, x+1, MUKA+2, 1, 8, "#b89890")) for x in range(3, W, 17)]; R(d, 0, MUKA+11, W, 2, "#4c3450"); R(d, 0, MUKA+13, W, 5, "#c89c74"); [d.point((x, MUKA+13+(x*7) % 5), fill="#8c6458") for x in range(0, W, 2)]; tn = np.array(im)
    a = tn; a[:MUKA] = 0; global PENUH; PENUH = Image.fromarray(gelapkan(a.copy(), .62), "RGBA"); a[rongga] = 0; m = ~rongga; m[:MUKA] = False
    def geser(M, dx, dy): o = np.zeros_like(M); h, w = M.shape; o[max(0, dy):h+min(0, dy), max(0, dx):w+min(0, dx)] = M[max(0, -dy):h-max(0, dy), max(0, -dx):w-max(0, dx)]; return o
    for dx, dy, w, c in ((0, 3, 0, 4), (0, 2, 0, 4), (0, 1, 0, 4)): e = m & geser(rongga, dx, dy); a[e] = RP[st[e], c]                # lantai kena cahaya
    for dx in (1, 2, 3): e = m & (geser(rongga, dx, 0) | geser(rongga, -dx, 0)); a[e] = RP[st[e], 0 if dx == 1 else 1 if dx == 2 else a[e].shape[1]-2] if dx < 3 else a[e]
    bay = rongga & (geser(m, 0, 0) | geser(m, 3, 0) | geser(m, 2, 0) | geser(m, 4, 0) | geser(m, -3, 0) | geser(m, -5, 0) | geser(m, 0, 4) | geser(m, 0, 9)); bk[bay, :3] = (bk[bay, :3]*.62).astype(np.uint8)
    im = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(im)
    for x0, x1, y in ((94, 128, 540), (196, 240, 870), (84, 202, 1240)):                                                              # gundukan dan kerikil di tiap lantai
        C = TN[st[y+6, x0]][1]; t = Image.new("RGBA", (W, 60)); gumpal(t, [(x, 44+r.randint(-1, 2), r.uniform(7, 11), r.uniform(4, 7)) for x in (range(x0+4, x1-2, 11) if y < 1200 else (88, 97, 108, 184, 194))], C, y, .35); im.alpha_composite(t, (0, y-40)); [(R(d, x, y-2, 3, 2, C[3]), R(d, x, y-2, 2, 1, C[4])) for x in range(x0+2, x1, 13)]
    for s, x0 in ((-1, 74), (1, 246)):                                                                                             # tanah galian di bibir lubang
        t = Image.new("RGBA", (W, 70)); gumpal(t, [(x0+s*q, 58-h*.4, 15, h) for q, h in ((-4, 8), (12, 15), (30, 19), (48, 12), (62, 7))], TN[1][1], 70+s, .35); im.alpha_composite(t, (0, MUKA-58)); ImageDraw.Draw(im)
    a = gelapkan(np.array(im), .62); bk = gelapkan(bk, .8); bk[:MUKA] = 0
    u = np.clip(1-np.abs(X-160-(Y-MUKA)*.01)/(64-22*redup(0)-np.clip((Y-MUKA)/1000, 0, 1)*40), 0, 1)*np.clip(1-(Y-MUKA)/760, 0, 1)      # tiang cahaya dari atas
    q = (np.clip(np.floor(u*9+acak(98, LH, W, 2)*.6+.3), 0, 9)/9)[..., None]*.5; bk = bk.astype(float); bk[..., :3] = bk[..., :3]*(1-q)+np.array((252, 196, 128))*q; bk[:MUKA] = 0; bk = Image.fromarray(np.clip(bk, 0, 255).astype(np.uint8), "RGBA")
    FH = 1760; f = Image.new("RGBA", (W, FH)); 
    for j in range(26):
        y = 420+j*52; C = ("#120c26", "#1c1434", "#281e44", "#382c58") if y < 900 else ("#0a0c22", "#10142e", "#191f3e", "#252d52"); s = j % 2; q = r.uniform(17, 28); t = Image.new("RGBA", (W, 120)); batu(t, 62 if s else 258, 70, q, C, j); f.alpha_composite(t, (0, min(FH-120, y-60)))
    return [("langit", langit_gang(), .1), ("kota", kota_gang(), .25), ("atap", atap_gang(), .5), ("pagar", pagar_gang(), .8), ("dinding", bk, 1), ("tanah", Image.fromarray(a, "RGBA"), 1), ("batu", f, 1.25)]

# ---------- mulut lubang dari dasar ----------
def atas():
    Y, X = np.mgrid[0:H, 0:W].astype(float); cx, cy = 160, 132; x, y = X-cx, Y-cy; rr = np.hypot(x, y); th = np.arctan2(y, x); q = ((th+math.pi)/math.tau*256).astype(int) % 256; F = []
    g = np.random.default_rng(3); cincin = lambda s, k: np.interp(np.arange(256), np.linspace(0, 256, k+1), (lambda v: np.append(v, v[0]))(np.random.default_rng(s).uniform(-1, 1, k)))
    a, d = L(); a.paste(isi(W, H, ["#f4a468", "#fcc47c", "#fee0a0", "#fff4cc"], np.clip(1.15-rr/30, 0, 1)), (0, 0)); F.append(("langit", a, .5))
    JR = [18, 30, 50, 82, 130, 330]; CC = [("#6c3444", "#98504c", "#c87c58", "#f0b47c", "#fcdca0"), ("#44243c", "#683c48", "#8c5450", "#b47460", "#dca070"), ("#2c1c38", "#42294a", "#5c3c50", "#7c5458", "#a47464"), ("#1c1630", "#2a2244", "#3c3254", "#524664", "#70627c"), ("#0e1028", "#161a38", "#222648", "#30365a", "#444c70")]
    for j in range(5):
        r0 = JR[j]*(1+.09*cincin(j+10, 9+j)[q]+.05*cincin(j+20, 34)[q]+.02*cincin(j+25, 90)[q]); u = (rr-r0)/(JR[j+1]-JR[j]); m = (rr >= r0) & (u < 1.35)
        alur = np.take_along_axis(acak(80+j, H, 256, 2), q, 1)*.0+np.interp(th, np.linspace(-math.pi, math.pi, 120+j*40), np.random.default_rng(j+40).uniform(-1, 1, 120+j*40))      # alur sekop memusat
        v = .74-u*.72+alur*(.1+.16*np.clip(u, 0, 1))+acak(70+j, q=3+j)*.13+np.sin(u*17+alur*2)*.05+np.sin(th)*.13; im = np.array(isi(W, H, CC[j], np.clip(v, 0, .99)))
        sisi = acak(90+j, q=5); tb = 1.1+j*.35+sisi*1.4; tp = (rr-r0 < tb) & m; im[tp] = K(CC[j][4]); tp2 = tp & (np.sin(th)+sisi*.7 > .25); im[tp2] = K(mix(CC[j][4], "#ffe8b0", .4-.07*j)); bw = (rr-r0 >= tb) & (rr-r0 < tb+1+j*.5) & (sisi > -.25) & m; im[bw] = K(CC[j][1]); im[~m] = 0
        o = Image.fromarray(im, "RGBA"); r = random.Random(j+5)
        for k in range((0, 5, 7, 9, 12)[j]):                                                                                         # batu menempel di dinding
            w_ = r.uniform(0, math.tau); z = JR[j]*1.15+(JR[j+1]-JR[j])*r.uniform(.25, .8) if j < 4 else r.uniform(160, 220); t = Image.new("RGBA", (60, 60)); batu(t, 30, 36, 1.6+j*1.5, CC[j], k+j); o.alpha_composite(t, (max(0, round(cx+math.cos(w_)*z)-30), max(0, round(cy+math.sin(w_)*z)-30)))
        A = np.array(o); A[rr < r0] = 0; F.append((f"cincin{j}", Image.fromarray(A, "RGBA"), (.58, .68, .8, .92, 1.1)[j]))
    return F

# ---------- tanah dan debu ----------
def tanah():
    """gumpal: 6 bongkah (2 warna x 3 ukuran) dengan 4 putaran; debu: 8 frame mengembang lalu pudar; kerikil: 4 butir."""
    G = {}; TA = (("#4c2438", "#7c3c40", "#a85848", "#cc7c54", "#eca86c"), ("#1c1c38", "#30304e", "#484c6c", "#646c8a", "#8c98ac"))
    for n, C in zip(("gumpal", "gumpal_dalam"), TA):
        F = []
        for q in (4, 6.5, 9):
            r = random.Random(int(q*9)+3); B = [(r.uniform(-.55, .55), r.uniform(-.45, .45), r.uniform(.45, .7)) for _ in range(4)]
            for k in range(4): w = k*math.pi/2; im = Image.new("RGBA", (28, 28)); gumpal(im, [(14+(x*math.cos(w)-y*math.sin(w))*q, 14+(x*math.sin(w)+y*math.cos(w))*q, z*q, z*q*.9) for x, y, z in B], C, int(q)+k, .28); F.append(tepi(im, mix(C[0], "#140a20", .5)))
        G[n] = F
    F = []
    for k in range(8):
        im = Image.new("RGBA", (64, 40)); r = random.Random(5); u = k/7
        gumpal(im, [(32+x*(6+20*u**.6), 32-y*(3+15*u)-3, z*(3.5+5.5*math.sin(min(1, u*1.5+.2)*math.pi/2)), z*(3+4*math.sin(min(1, u*1.5+.2)*math.pi/2))) for x, y, z in ((r.uniform(-1, 1), r.uniform(0, 1), r.uniform(.6, 1)) for _ in range(9))], ("#8c6068", "#b08478", "#d4ac90", "#f0d4ac"), k, .35)
        a = np.array(im); a[(acak(17, 40, 64, 3)*.5+.5 < max(0, u-.3)*1.3)] = 0; F.append(Image.fromarray(a, "RGBA"))
    G["debu"] = F; return G

SEMUA = {"gang": gang, "kamar": kamar, "lubang": lubang, "atas": atas}
def build(pilih=()):
    LT.mkdir(parents=True, exist_ok=True); p = LT/"pinjol.json"; M = json.loads(p.read_text()) if p.exists() else {"size": [W, H], "view": [180, 320], "origin": [70, 20], "ground_y": 260, "scenes": {}}
    for n, f in SEMUA.items():
        if pilih and n not in pilih: continue
        M["scenes"][n] = [{"file": f"{n}_{i}_{j}.png", "parallax": q} for i, (j, im, q) in enumerate(f()) if im.save(LT/f"{n}_{i}_{j}.png", optimize=True) is None]
    if PENUH: PENUH.save(LT/"lubang_penuh.png", optimize=True)                                        # tanah utuh: dipotong mengikuti galian di video
    if not pilih or "tanah" in pilih:
        BD.mkdir(parents=True, exist_ok=True); M["props"] = {}
        for n, F in tanah().items(): lembar(F).save(BD/f"{n}.png", optimize=True); M["props"][n] = {"w": F[0].width, "h": F[0].height, "frames": len(F)}
    M["lubang"] = {"tinggi": LH, "lantai": LANTAI, "ruang": RUANG}; p.write_text(json.dumps(M, indent=1)+"\n")
if __name__ == "__main__": build(sys.argv[1:])
