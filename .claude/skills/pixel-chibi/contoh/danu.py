"""CONTOH tokoh utama: Danu, kurir. Pakai sebagai patokan kualitas dan susunan kode, lalu gambar tokohmu sendiri; jangan hanya mengganti warnanya.
   python3 danu.py [folder_tujuan]"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"scripts"))
import piksel as T
from piksel import MATA, rows
B, G, geser, H = T.bentuk, T.garis, T.geser, T.C; O, O2 = H("2a0f2e"), H("221026")           # garis tepi badan, garis tepi kepala
SK0, SK1, SK2, SK3 = map(H, ("a85c46", "d48c56", "f0a064", "ffc790"))                        # kulit
R0, R1, R2, R3, R4 = map(H, ("1b1226", "2e2038", "483250", "6e4c68", "a07888"))             # rambut hitam keunguan
B0, B1, B2, B3, B4 = map(H, ("1c2650", "28407c", "3a62ac", "5c90d4", "a4d0f0"))             # jaket biru
M0, M1, M2, M3 = map(H, ("a85424", "dc8428", "f8b83c", "ffe48c"))                           # kuning marigold
K0, K1, K2, K3 = map(H, ("a8846c", "d4b494", "f4e0bc", "fff6e0"))                           # krem
D0, D1, D2, D3 = map(H, ("242c40", "3a4660", "56688a", "8296b4"))                           # denim
C0, C1, C2, C3 = map(H, ("6a3c30", "96603c", "c48c54", "e8bc80"))                           # kardus
V1, P2, P3 = map(H, ("50227c", "ff94b8", "ffd0d4"))                                          # ponsel
WJ = T.warna_wajah((SK0, SK1, SK2, SK3))
SEPATU = ".kwwm..\nwwwwmw.\nwwkwwww\nooooooo"

def danu(dekat=((-1, 5), (1, 10)), jauh=((1, 5), (2, 10)), bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", fase=0.0, amp=1.0, kotak=True, depan=None, alat=None):
    """dekat/jauh = (siku, tangan) dari bahu; m = condong; depan/belakang = benda di tangan (piksel) di atas/bawah badan."""
    F = T.Fig(); b = bob; kp = round(m*.62)
    cond = lambda P: {(x+round(m*max(0, 50-y)/30), y): c for (x, y), c in P.items()} if m else P
    def ayun(P, x0, y0, z, a, lag=0): return {(x+round(a*min(1, math.hypot(x-x0, y-y0)/z)*math.sin(math.tau*(fase-lag))), y+round(.6*a*min(1, math.hypot(x-x0, y-y0)/z)*math.cos(math.tau*(fase-lag)))): c for (x, y), c in P.items()}
    badan = lambda P, o=O: F.put(geser(cond(P), 0, b), o); kepala = lambda P, o=O2: F.put(geser(P, kp, b), o)
    def lengan(bx, q, dpn):
        (e, h) = q; A = (bx+round(m*11/30), 39+b); e, h = (A[0]+e[0], A[1]+e[1]), (A[0]+h[0], A[1]+h[1]); a, a2, a3 = (SK2, SK1, SK3) if dpn else (SK1, SK0, SK1); J, Jg, Jt = (B2, B1, B3) if dpn else (B1, B0, B2)
        L = math.hypot(h[0]-e[0], h[1]-e[1]) or 1; ux, uy = (h[0]-e[0])/L, (h[1]-e[1])/L
        P = G([h, (h[0]+ux, h[1]+uy)], 4.4, a, a2); P[round(h[0]+ux), round(h[1]+uy)-1] = a3; F.put(P)
        P = G([e, (h[0]-ux*2, h[1]-uy*2)], 5.2, J, Jg)                                         # lengan bawah, manset kuning
        for (x, y) in P:
            u = (x-e[0])*ux+(y-e[1])*uy
            if u > L-2.2: P[x, y] = M2 if dpn else M1
            elif u > L-3.2: P[x, y] = Jg
        F.put(P); P = G([(A[0], A[1]-1), e], 7, J); L2 = math.hypot(e[0]-A[0], e[1]-A[1]) or 1; vx, vy = (e[0]-A[0])/L2, (e[1]-A[1])/L2
        for (x, y) in P:
            u, s = (x-A[0])*vx+(y-A[1])*vy, (x-A[0])*-vy+(y-A[1])*vx
            if y <= A[1]-3: P[x, y] = Jt
            elif 1.2 < u < 2.6: P[x, y] = K3 if dpn else K1                                    # pita pantul
            elif (s > 1.8 if vx >= 0 else s < -1.8): P[x, y] = Jg
        F.put(P)
    if kotak:                                                                                  # ransel kotak kardus, helm tergantung
        P = B([(6, 30), (24, 27), (27, 29), (27, 54), (6, 54)], C2, [([(6, 30), (11, 30), (11, 55), (6, 54)], C1), ([(6, 30), (24, 27), (27, 29), (10, 32)], C3), (["-", (11, 32), (11, 54)], C0), (["-", (12, 32), (26, 30)], K2),
            ([(17, 29), (20, 28), (20, 55), (17, 55)], K1), (["-", (20, 31), (20, 54)], K0), (["-", (17, 31), (17, 54)], K2), (["-", (12, 54), (27, 54)], C1), ([(13, 43), (16, 43), (16, 47), (13, 47)], K3), (["-", (13, 44), (15, 44)], C0), (["-", (13, 46), (14, 46)], C0), (["-", (22, 48), (25, 48)], C0), (["-", (22, 45), (22, 48)], C0), (["-", (25, 45), (25, 48)], C0)]); badan(P)
    lengan(43, jauh, False)
    for i, fx in ((1, 41), (0, 32)):                                                            # jin digulung, sepatu kets
        dx, up = kaki[i]; d = i == 0; x = fx+dx; g = min(b, 1); a, a2, a3 = (D2, D1, D3) if d else (D1, D0, D2)
        S_ = {"k": O, "w": K3 if d else K1, "m": M2 if d else M1, "o": K0 if d else C0}
        P = B([(fx-5, 47+g), (fx+5, 47+g), (x+3, 58-up), (x-3, 58-up)], a, [(["-", (fx-4, 48+g), (x-3, 57-up)], a2), (["-", (fx-3, 48+g), (x-2, 57-up)], a2), (["-", (fx+2, 50+g), (x+1, 55-up)], a3), (["-", (fx, 53), (x+2, 53-up)], a2)])
        for (q, y) in P:
            if y >= 57-up: P[q, y] = D3 if d else D2
        F.put(P); F.put(rows(SEPATU, x-3, 60-up, S_))
    # kaus krem, jaket terbuka, tali tas
    badan(B([(30, 34), (44, 34), (45, 50), (30, 50)], K2, [(["-", (36, 41), (37, 49)], K1), (["-", (33, 46), (41, 48)], K1), (["-", (42, 36), (43, 49)], K0), (["-", (39, 36), (39, 39)], K3)]))
    badan(B([(30, 48), (45, 48), (45, 50), (30, 50)], D1, [(["-", (36, 49), (38, 49)], M2)]))
    badan(B([(40, 33), (44, 34), (48, 39), (48, 50), (42, 51), (42, 42)], B2, [([(46, 38), (49, 38), (49, 51), (46, 51)], B1), (["-", (41, 35), (42, 50)], B3), (["-", (42, 45), (48, 44)], K2), (["-", (42, 46), (48, 45)], K1), (["-", (43, 49), (48, 49)], B0)]))
    badan(B([(28, 34), (33, 33), (35, 39), (35, 51), (25, 52), (26, 41)], B2, [([(25, 52), (26, 41), (28, 34), (29, 38), (28, 52)], B1), (["-", (34, 38), (34, 50)], B3), (["-", (25, 46), (34, 45)], K3), (["-", (25, 47), (34, 46)], K1), (["-", (26, 50), (34, 50)], B0), (["-", (30, 41), (31, 44)], B1)]))
    P = B([(30, 34), (33, 34), (46, 47), (44, 49)], C1, [(["-", (32, 34), (45, 47)], C2)]); badan(P)
    badan(ayun(B([(41, 45), (49, 44), (50, 52), (42, 53)], C1, [([(41, 45), (49, 44), (49, 48), (42, 49)], C2), (["-", (42, 46), (48, 45)], C3), (["-", (45, 47), (46, 49)], M3), (["-", (43, 52), (49, 51)], C0)]), 45, 45, 8, .6*amp, .1))
    # syal leher kuning
    badan(B([(28, 33), (45, 33), (46, 37), (40, 40), (37, 43), (33, 39), (28, 37)], M2, [(["-", (28, 36), (34, 39)], M1), (["-", (34, 39), (37, 42)], M1), (["-", (40, 39), (46, 36)], M1), (["-", (31, 35), (43, 35)], M3), (["-", (36, 37), (38, 37)], M3), (["-", (29, 33), (44, 33)], M0), (["-", (37, 40), (38, 39)], M0)]))
    # kepala: rambut belah tengah yang mengembang, dahi dan alis terlihat
    kepala(B([(22, 14), (21, 21), (23, 27), (27, 32), (29, 35), (33, 34), (45, 33), (48, 27), (49, 18)], R1, [([(28, 30), (45, 30), (45, 34), (30, 35)], R0), (["-", (23, 23), (28, 32)], R2), (["-", (25, 23), (28, 28)], R2), (["-", (22, 25), (27, 33)], R0)]))
    kepala(B([(31, 15), (46, 15), (46, 25), (31, 25)], SK2, [(["-", (31, 16), (46, 16)], SK1), (["-", (31, 17), (36, 17)], SK1), (["-", (43, 17), (46, 20)], SK1)]), None)
    kepala(rows(MATA[mata], 31, 23, WJ)); kepala({(x, 22): SK2 for x in range(32, 46)}, None); kepala({(28, 28): SK1, (29, 28): SK2, (28, 29): SK0, (29, 29): SK1, (30, 29): SK2, (29, 30): SK0, (30, 28): SK2, (30, 30): SK1})
    kepala(ayun(B([(40, 6), (38, 1), (42, -2), (46, -1), (42, 1), (43, 6)], R1, [(["-", (40, 4), (41, 0)], R3)]), 41, 6, 6, 1.1*amp, .25))                          # jambul
    kepala(ayun(B([(21, 23), (17, 22), (20, 18), (17, 14), (20, 12), (21, 7), (26, 4), (32, 2), (38, 3), (44, 3), (49, 7), (52, 12), (53, 19), (50, 22), (46, 16), (40, 12), (33, 15), (28, 20), (25, 24)], R1,
        [([(21, 23), (19, 20), (24, 18), (29, 18), (25, 24)], R0), ([(21, 15), (22, 9), (28, 5), (37, 4), (39, 7), (32, 9), (26, 14), (22, 18)], R2), ([(42, 5), (47, 7), (51, 13), (51, 18), (47, 12), (42, 8)], R2),
         ([(23, 12), (28, 7), (36, 6), (30, 9), (25, 14)], R3), ([(43, 7), (47, 10), (49, 14), (45, 11)], R3), (["-", (27, 8), (32, 6)], R4), (["-", (45, 8), (47, 10)], R4),
         (["-", (40, 4), (40, 11)], R0), (["-", (39, 8), (31, 12), (26, 18)], R0), (["-", (34, 4), (26, 9), (22, 15)], R0), (["-", (42, 9), (48, 14), (51, 20)], R0)]), 38, 18, 20, .4*amp, .1))
    kepala(B([(40, 9), (34, 10), (28, 14), (24, 20), (25, 25), (27, 27), (28, 23), (31, 20), (31, 23), (34, 19), (37, 17), (40, 13)], R1, [(["-", (38, 11), (31, 14), (27, 20), (26, 24)], R2), (["-", (36, 13), (31, 17), (29, 20)], R3), (["-", (35, 11), (30, 14)], R3), (["-", (39, 12), (35, 16), (32, 20)], R0)]))
    kepala(B([(40, 9), (46, 11), (50, 16), (51, 22), (49, 26), (48, 22), (46, 19), (46, 22), (43, 17), (40, 13)], R1, [(["-", (42, 11), (47, 15), (49, 21)], R2), (["-", (44, 12), (48, 17)], R3), (["-", (41, 12), (44, 17)], R0)]))
    if depan: F.put(depan)
    if alat:                                                                                   # benda panjang: di depan badan, kedua tangan menggenggamnya
        F.put(alat[0]); x, y = alat[1]; P = G([(x, y), (x, y)], 4.4, SK1, SK0); P[x, y-1] = SK2; F.put(P)
    lengan(29, dekat, True); return F.im

# ---------- benda di tangan ----------
def sekop(x0, y0, x1, y1):
    """Sekop: gagang dari (x0,y0) ke mata sekop di (x1,y1)."""
    L = math.hypot(x1-x0, y1-y0); ux, uy = (x1-x0)/L, (y1-y0)/L; nx, ny = -uy, ux
    P = G([(x0, y0), (x1, y1)], 2, C2, C1); P.update(G([(x0-nx*3, y0-ny*3), (x0+nx*3, y0+ny*3)], 2, C1, C0)); W = [H(c) for c in ("4c5470", "7c88a8", "b4c0d8", "eef4ff")]
    pt = lambda a, n: (x1+ux*a+nx*n, y1+uy*a+ny*n)
    P.update(B([pt(0, -5), pt(0, 5), pt(8, 5), pt(13, 0), pt(8, -5)], W[2], [([pt(0, 0), pt(0, 5), pt(8, 5), pt(13, 0)], W[1]), (["-", pt(0, -4), pt(8, -4)], W[3]), (["-", pt(0, 0), pt(9, 0)], W[0])])); return P
def ponsel(x, y): return {**B([(x-2, y-4), (x+3, y-4), (x+3, y+4), (x-2, y+4)], V1, [([(x-1, y-3), (x+2, y-3), (x+2, y+3), (x-1, y+3)], P2), (["-", (x-1, y-3), (x+2, y-3)], P3)])}

LANGKAH = [(5, 0), (1, 0), (-3, 0), (-6, 1), (-1, 3), (4, 1)]                             # (geser, angkat): 3 frame menapak mundur 4 px per frame, 3 frame mengayun maju
def kaki_jalan(i): (a, u), (b, v) = LANGKAH[i], LANGKAH[(i+3) % 6]; return (a+4, u), (b-5, v)   # +4 dan -5: kedua telapak berayun di sekitar titik yang sama, jadi dua langkahnya sama lebar
AYUN = (-3, -1, 2, 4, 2, -1)                                                              # lengan dekat; selalu berlawanan dengan kaki dekat. Lengan jauh = kebalikannya
def klip():
    K = {}; D = danu
    K["diam"] = ([D(bob=i % 4//2, mata="kedip" if i == 7 else "buka", fase=i/8) for i in range(8)], [7]*7+[4], True)
    lengan = lambda u: ((round(u*.5), 5), (round(u*1.9), 9-max(0, round(u*.6))))             # maju: siku menekuk, tangan naik; mundur: hampir lurus
    K["jalan"] = ([D(lengan(AYUN[i]), lengan(-AYUN[i]), (1, 0, 0)[i % 3], 1, kaki_jalan(i), fase=i/6) for i in range(6)], [3]*6, True)
    K["cemas"] = ([D(((2, 5), (10, 3)), ((-1, 5), (0, 4)), i % 4//2, 2, mata="kedip" if i == 5 else "cemas", fase=i/6, depan=geser(ponsel(41, 39), 0, i % 4//2)) for i in range(6)], [8]*5+[4], True)
    K["kaget"] = ([D(((-4, 0), (-7, -9+j)), ((5, 0), (9, -9+j)), j, -3, mata="kaget", fase=i/4, amp=1.8) for i, j in enumerate((1, 0, 1, 1))], [3, 4, 4, 4], True)
    g = []                                                                                     # menggali: tancap, injak, ungkit, lempar, kembali. a = tangan di ujung gagang, c = tangan di batang
    for a, c, b, m, e in (((28, 47), (40, 51), 2, 5, "lelah"), ((29, 49), (41, 54), 3, 8, "kuat"), ((26, 47), (40, 47), 2, 3, "kuat"), ((28, 48), (41, 40), 0, -3, "kuat"), ((26, 45), (40, 45), 1, 2, "lelah")):
        A, C_ = (29+round(m*11/30), 39+b), (43+round(m*11/30), 39+b); L = math.hypot(c[0]-a[0], c[1]-a[1]); ux, uy = (c[0]-a[0])/L, (c[1]-a[1])/L; n = (a[0]-ux, a[1]-uy)
        g.append(D(((-3, 4), (a[0]-A[0], a[1]-A[1])), ((1, 5), (c[0]-C_[0], c[1]-C_[1])), b, m, mata=e, kaki=((-3, 0), (3, 0)), kotak=False, fase=len(g)/5, amp=1.4, depan=None, alat=(sekop(*n, n[0]+ux*23, n[1]+uy*23), c)))
    K["gali"] = (g, [5, 6, 4, 5, 5], True)
    return K
if __name__ == "__main__": T.simpan(sys.argv[1] if len(sys.argv) > 1 else "aset/tokoh", "danu", klip())
