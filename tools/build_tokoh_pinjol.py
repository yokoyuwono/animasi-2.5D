"""Tokoh kisah "Dia butuh tali, yang datang sekop": Danu (kurir) dan Si Penolong (maskot ponsel bertopeng).
Kanvas 96x72, pivot (48, 72), hadap kanan; sisi dan lapisan mengikuti docs/ATURAN_GERAK.md.
   python3 tools/build_tokoh_pinjol.py"""
import json, math
from pathlib import Path
from PIL import Image
import build_tokoh_kisah as T
import tokoh_nelayan_kakak as kakak
OUT = Path(__file__).resolve().parent.parent/"assets/characters/pinjol"
H = kakak.H_; B, G, geser = T.bentuk, T.garis, T.geser; O, O2 = H("2a0f2e"), H("221026")
SK0, SK1, SK2, SK3 = map(H, ("a85c46", "d48c56", "f0a064", "ffc790"))                        # kulit
R0, R1, R2, R3, R4 = map(H, ("1b1226", "2e2038", "483250", "6e4c68", "a07888"))             # rambut hitam keunguan
B0, B1, B2, B3, B4 = map(H, ("1c2650", "28407c", "3a62ac", "5c90d4", "a4d0f0"))             # jaket biru
M0, M1, M2, M3 = map(H, ("a85424", "dc8428", "f8b83c", "ffe48c"))                           # kuning marigold
K0, K1, K2, K3 = map(H, ("a8846c", "d4b494", "f4e0bc", "fff6e0"))                           # krem
D0, D1, D2, D3 = map(H, ("242c40", "3a4660", "56688a", "8296b4"))                           # denim
C0, C1, C2, C3 = map(H, ("6a3c30", "96603c", "c48c54", "e8bc80"))                           # kardus
WJ = {**kakak.WJ, "s": SK2, "d": SK1, "e": SK0, "h": SK3, "b": H("8cc8f0"), "i": H("6a3a24"), "j": H("b06c34"), "l": H("b0705c")}
MATA = {**kakak.MATA, "cemas": """
ddsssssssssssdd
ssskkssssskksss
skksssssssssskk
skkkkssssskkkks
skwkkssssskwkks
swkiissssswkiis
swkjissssswkjis
ssssssdssssssss
erssssssssssbrs
ddssskkkssssbbe
.edskssskssssbe
...eddssdde....""", "tengadah": """
ddskkssssskksdd
sskksssssssskks
sssssssssssssss
skkkkssssskkkks
swkjwssssswkjws
swiiwssssswiiws
swwwwssssswwwws
sssssssssssssss
srrsssssssssrrs
ssssssdssssssss
ddssskkkkssssdd
...eddssdde....""", "lelah": """
ddsssssssssssdd
ssskkssssskksss
skksssssssssskk
sssssssssssssss
skkkkssssskkkks
skwkkssssskwkks
slkilssssslkils
sslllsdssslllss
essssssssssssss
ddsssskkksssssd
.edsssssssssse.
...eddssdde...."""}
def rows(s, x, y, W): return {(x+i, y+j): W[c] for j, r in enumerate(s.strip("\n").split("\n")) for i, c in enumerate(r) if c not in ". "}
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

# ---------- Si Penolong ----------
V0, V1, V2, V3, V4 = map(H, ("2c1448", "50227c", "8038b4", "b45ce0", "e8a4ff"))             # badan ponsel ungu
P0, P1, P2, P3 = map(H, ("c03c8c", "f060a4", "ff94b8", "ffd0d4"))                           # layar merah muda
G0, G1, G2 = map(H, ("a8a0c8", "e4e0f4", "ffffff"))                                         # sarung tangan
E0, E1, E2, E3 = map(H, ("3c0c1c", "8c1830", "f03c38", "ffb04c"))                           # layar jahat
TP = {"k": O, "t": K2, "T": K3, "u": K1, "r": H("ff9c8c"), "m": H("c03048"), "g": G2, "v": K0, "y": M2}
TOPENG = """
....uTTTTTTTTT....
..uTTTTTTTTTTTTt..
.uTTTTTTTTTTTTTTt.
.uTTkkTTTTTTkkTTt.
utTkttkTTTTkttkTtt
utkTTTTkTTkTTTTktt
utTTTTTTTTTTTTTTtt
utrrTTTTTTTTTTrrtt
utrrkTTTTTTTTkrrtt
.utTkkkkkkkkkkTtt.
.uttkggggggggkttt.
..uttkggggggktttv.
...uuttkkkkttttv..
....vuuttttttvv..."""
SERINGAI = """
kk...............kk
kErk...........krEk
kErTkkkkkkkkkkkTrEk
.krTTrTTrTTrTTrTrk.
..krTrrTrrTrrTrrk..
...kkrrrrrrrrrkk...
.....kkkkkkkkk....."""
def sekop(x0, y0, x1, y1):
    """Sekop: gagang dari (x0,y0) ke mata sekop di (x1,y1)."""
    L = math.hypot(x1-x0, y1-y0); ux, uy = (x1-x0)/L, (y1-y0)/L; nx, ny = -uy, ux
    P = G([(x0, y0), (x1, y1)], 2, C2, C1); P.update(G([(x0-nx*3, y0-ny*3), (x0+nx*3, y0+ny*3)], 2, C1, C0)); W = [H(c) for c in ("4c5470", "7c88a8", "b4c0d8", "eef4ff")]
    pt = lambda a, n: (x1+ux*a+nx*n, y1+uy*a+ny*n)
    P.update(B([pt(0, -5), pt(0, 5), pt(8, 5), pt(13, 0), pt(8, -5)], W[2], [([pt(0, 0), pt(0, 5), pt(8, 5), pt(13, 0)], W[1]), (["-", pt(0, -4), pt(8, -4)], W[3]), (["-", pt(0, 0), pt(9, 0)], W[0])])); return P
def uang(x, y):
    P = {}
    for k, (dx, dy) in enumerate(((3, -3), (1, -1), (-1, 1))):
        q = B([(x-6+dx, y-3+dy), (x+6+dx, y-3+dy), (x+6+dx, y+3+dy), (x-6+dx, y+3+dy)], H("f4908c") if k == 2 else H("d86c74"), [(["-", (x-6+dx, y-3+dy), (x+6+dx, y-3+dy)], H("ffc4b0")), (["-", (x-6+dx, y+3+dy), (x+6+dx, y+3+dy)], H("a8405c"))]); P.update({k_: v for k_, v in q.items()})
    P.update({(x-1+i, y+1+j): K3 for i in (-1, 0, 1) for j in (-1, 0, 1)}); P[x-1, y+1] = H("d86c74"); return P
def tangan(F, A, e, h, jempol=-1, telapak=False):
    F.put(G([A, e, h], 3, V1, V0))
    P = G([h, h], 6, G1, G0); P.update(G([(h[0], h[1]-1)]*2, 4, G2)); P[h[0]+jempol*3, h[1]-2] = G1; P[h[0]+jempol*3, h[1]-1] = G1
    if telapak: P.update({(h[0]-2+2*i, h[1]-4): G2 for i in range(3)}); P.update({(h[0]-2+2*i, h[1]-3): G2 for i in range(3)})
    F.put(P)
def penolong(rupa="depan", bob=0, fase=0.0, kedip=False, sembunyi=True, angkat=0):
    """rupa: depan (bertopeng, menawarkan uang), belakang (sekop di balik punggung), asli (topeng tersingkap)."""
    F = T.Fig(); b = bob; blk = rupa == "belakang"; asli = rupa == "asli"; g = lambda P: geser(P, 0, b); s = round(math.sin(math.tau*fase)); q = 1 if not blk else -1
    def halo():                                                                                # lingkaran cahaya palsu: dari belakang terlihat kawatnya
        y = -3+(s if not blk else 0)*1
        P = {}
        xh = 42 if asli else 37
        for i in range(120):
            a = math.tau*i/120; P[round(xh+10*math.cos(a)), round(y+2.6*math.sin(a))] = M2 if math.sin(a) > 0 else M1
        P.update({(x, y+3): M3 for x in range(xh-4, xh+4)}); F.put(g(P), M0)
    kawat = lambda: F.put(g({**G([(47, 0), (50, 4), (47, 12)], 1, G0), **{(x, y): G1 for x in range(44, 51) for y in (11, 12)}}), O)
    for i, x in ((1, 42), (0, 31)):                                                             # kaki setelan gelap, sepatu mengilap
        F.put(G([(x, 48), (x, 58)], 5, V1 if i == 0 else V0, V0)); F.put(rows(".aab...\naaabaa.\naaaaaba\nooooooo" if not blk else "..aab..\n.aabaa.\n.aaaaa.\n.ooooo.", x-3, 60, {"a": O if i else H("3c2450"), "b": V3, "o": V0}))
    if asli: F.put(g(sekop(61, 12, 55, 42)))
    if not blk: halo()
    if not blk: tangan(F, (50, 30+b), (54, 36+b), (58, 30+b+s) if not asli else (58, 30+b), 1)
    X0, X1 = 22, 51; bd = B([(X0+2, 4), (X1-2, 4), (X1, 6), (X1, 50), (X1-2, 52), (X0+2, 52), (X0, 50), (X0, 6)], V2, [([(X0, 4), (X0+2, 4), (X0+2, 52), (X0, 52)], V1), (["-", (X0+3, 4), (X1-2, 4)], V4), (["-", (X0+2, 6), (X0+2, 50)], V3), (["-", (X1, 6), (X1, 50)], V1), (["-", (X0+3, 52), (X1-2, 52)], V0), (["-", (X0, 14), (X0, 18)], V4), (["-", (X0, 21), (X0, 25)], V4)])
    if blk:
        bd = B([(X0+2, 4), (X1-2, 4), (X1, 6), (X1, 50), (X1-2, 52), (X0+2, 52), (X0, 50), (X0, 6)], V1, [(["-", (X0+3, 4), (X1-2, 4)], V3), (["-", (X0, 6), (X0, 50)], V2), ([(X1-3, 5), (X1, 6), (X1, 51), (X1-3, 51)], V0), (["-", (X0+3, 52), (X1-2, 52)], V0)]); F.put(g(bd))
        for (x, y) in ((27, 9), (27, 17)): F.put(g({**G([(x+1, y+1)]*2, 6, O), **G([(x+1, y+1)]*2, 4, H("3c4a78")), (x, y): G2, (x+2, y+2): V3}), V2)
        F.put(g({(x, y): M1 for x in (33,) for y in (9, 10)}), None)
        for P_ in ([(50, 24), (44, 28), (45, 33), (38, 37)], [(45, 33), (48, 38), (46, 42)], [(44, 28), (40, 26)]): F.put(g(G(P_, 1, O)), None)                   # retak
        for y, c in ((21, K1), (30, K1)): F.put(g(G([(X0-1, y), (36, 26), (X1+1, y)], 2, c, K0)), O)                                                       # tali topeng
        F.put(g({**G([(36, 26)]*2, 5, K2, K1), **G([(35, 28), (32, 33)], 2, K1), **G([(38, 28), (40, 34)], 2, K1)}), O); kawat(); halo()
        F.put(g(sekop(20, 32, 46, 42))) ; tangan(F, (21, 30+b), (18, 38+b), (28, 36+b), 1); tangan(F, (52, 30+b), (56, 37+b), (43, 41+b), -1); return F.im
    F.put(g(bd)); L = {}; by = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5)); W = (E0, H("5c1024"), E1) if asli else (P3, P2, P1, P0)
    for y in range(8, 48):
        for x in range(X0+5, X1-2): v = (y-8)/40*(len(W)-1); L[x, y] = W[min(len(W)-1, int(v+(by[y % 4][x % 4]+.5)/16))]
    F.put(g(L), V0); F.put(g({(x, 6): V0 for x in range(34, 41)}), None)
    if asli:
        for y in range(10, 47, 4): F.put(g({(x, y): E1 for x in range(28+(y*7) % 5, 47-(y*5) % 9) if (x*3+y) % 7 not in (0, 3)}), None)               # deretan angka berjalan
        for x, d in ((30, 1), (40, -1)): F.put(g(B([(x, 20 if d > 0 else 23), (x+7, 23 if d > 0 else 20), (x+6 if d > 0 else x+7, 26), (x+1, 26)], E2, [(["-", (x+2, 24), (x+5, 24)], E3)])), O)
        F.put(g(rows(SERINGAI, 28, 31, {"k": O, "r": E2, "T": K3, "E": E3})), None)
        F.put(g(G([(X0-1, 9), (27, 6)], 2, K1, K0)), O); F.put(rows(TOPENG, 11, -6+b+s, TP), O)                                                       # topeng melorot ke samping
    else:
        for y in (20,): F.put(g({**G([(X0-1, y), (28, y)], 2, K1, K0), **G([(46, y), (X1+1, y)], 2, K1, K0)}), O)
        F.put(g(rows(TOPENG, 28, 12, TP)), O)
        u = B([(29, 33), (45, 33), (46, 35), (45, 40), (29, 40), (28, 35)], M2, [(["-", (29, 33), (45, 33)], M3), (["-", (29, 40), (45, 40)], M1)]); F.put(g(u), M0)     # tombol "AMBIL"
        F.put(g({(x, 36): M0 for x in range(32, 43)} | {(x, 37): M0 for x in range(32, 43)} | {(40, 34): M0, (41, 35): M0, (41, 38): M0, (40, 39): M0}), None)
        F.put(g({(x, 44): K3 for x in range(30, 45, 2)}), None)
    F.put(g({**B([(33, 50), (37, 52), (33, 55)], M2, [(["-", (33, 53), (35, 53)], M1)]), **B([(41, 50), (37, 52), (41, 55)], M2, [(["-", (41, 53), (39, 53)], M1)]), (37, 52): M3, (37, 53): M1}), M0)                                         # dasi kupu-kupu
    if asli: tangan(F, (23, 31+b), (18, 37+b), (15, 30+b+s), -1, True)
    else: F.put(g(geser(uang(64, 24), 0, s))); tangan(F, (57, 31+b), (57, 31+b), (59, 29+b+s), 1); tangan(F, (23, 31+b), (17, 34+b), (14, 25+b-s), 1, True)
    return F.im

def ponsel(x, y): return {**B([(x-2, y-4), (x+3, y-4), (x+3, y+4), (x-2, y+4)], V1, [([(x-1, y-3), (x+2, y-3), (x+2, y+3), (x-1, y+3)], P2), (["-", (x-1, y-3), (x+2, y-3)], P3)])}
def klip():
    K = {}; D = danu
    K["danu", "diam"] = ([D(bob=i % 4//2, mata="kedip" if i == 7 else "buka", fase=i/8) for i in range(8)], [7]*7+[4], True)
    K["danu", "cemas"] = ([D(((2, 5), (10, 3)), ((-1, 5), (0, 4)), i % 4//2, 2, mata="kedip" if i == 5 else "cemas", fase=i/6, depan=geser(ponsel(41, 39), 0, i % 4//2)) for i in range(6)], [8]*5+[4], True)
    g = []                                                                                     # menggali: tancap, injak, ungkit, lempar, kembali. a = tangan di ujung gagang, c = tangan di batang
    for a, c, b, m, e in (((28, 47), (40, 51), 2, 5, "lelah"), ((29, 49), (41, 54), 3, 8, "kuat"), ((26, 47), (40, 47), 2, 3, "kuat"), ((28, 48), (41, 40), 0, -3, "kuat"), ((26, 45), (40, 45), 1, 2, "lelah")):
        A, C_ = (29+round(m*11/30), 39+b), (43+round(m*11/30), 39+b); L = math.hypot(c[0]-a[0], c[1]-a[1]); ux, uy = (c[0]-a[0])/L, (c[1]-a[1])/L; n = (a[0]-ux, a[1]-uy)
        g.append(D(((-3, 4), (a[0]-A[0], a[1]-A[1])), ((1, 5), (c[0]-C_[0], c[1]-C_[1])), b, m, mata=e, kaki=((-3, 0), (3, 0)), kotak=False, fase=len(g)/5, amp=1.4, depan=None, alat=(sekop(*n, n[0]+ux*23, n[1]+uy*23), c)))
    import tokoh_ibu_bos as IB
    K["danu", "teror"] = ([D(((2, 5), (10, 3)), ((-1, 5), (0, 4)), (0, 0, 1, 1, 0, 0)[i], 1, mata="kaget", fase=i/6, kotak=False, depan=IB.ponsel(41+(0, 1, 0, -1, 0, 0)[i], 39+(0, 0, 1, 1, 0, 0)[i])) for i in range(6)], [3, 3, 3, 3, 8, 8], True)
    K["danu", "lega"] = ([D(((2, 5), (10, 3)), ((-1, 5), (0, 4)), i % 4//2, 0, mata="senang" if i > 1 else "buka", fase=i/6, kotak=False, depan=geser(ponsel(41, 39), 0, i % 4//2)) for i in range(6)], [8]*6, True)
    K["danu", "tengadah"] = ([D(((-2, 5), (-1, 10)), ((2, 5), (4, 10)), i % 4//2, -3, mata="kedip" if i == 5 else "tengadah", fase=i/6, kotak=False) for i in range(6)], [8]*5+[4], True)
    t = {(x, y): IB.TL[1] if (x+y) % 4 == 0 else IB.TL[3] if (x+y) % 4 == 2 else IB.TL[2] for x in (51, 52, 53) for y in range(-10, 66)}                 # tali tegak lurus di x=52 (16 px di depan pivot)
    K["danu", "naik"] = ([D(((8, 7), (21, 6)), ((5, 3), (8, 2)), (0, 0, 1, 1)[i], 2, mata="senang" if i == 3 else "tengadah", kaki=((8, 0), (8, 0)), fase=i/4, kotak=False, alat=(t, (52, 41+(0, 0, 1, 1)[i]))) for i in range(4)], [8]*4, True)
    K["danu", "gali"] = (g, [5, 6, 4, 5, 5], True)
    for r in ("depan", "belakang", "asli"): K["penolong", r] = ([penolong(r, (0, 0, 1, 1, 0, 0, -1, -1)[i], i/8) for i in range(8)], [4]*8, True)
    import tokoh_ibu_bos; K.update(tokoh_ibu_bos.klip()); return K
def build():
    OUT.mkdir(parents=True, exist_ok=True); K = klip(); M = {}; W, Hh = T.W, T.H
    for n in ("danu", "penolong", "ibu", "bos"):
        C_ = {c: v for (q, c), v in K.items() if q == n}; s = Image.new("RGBA", (W*max(len(v[0]) for v in C_.values()), Hh*len(C_))); M[n] = {"file": f"{n}.png", "clips": {}}
        for r, (c, (F, t, loop)) in enumerate(C_.items()):
            for i, f in enumerate(F): s.paste(f, (i*W, r*Hh))
            M[n]["clips"][c] = {"row": r, "ticks": t, "loop": loop}
        s.save(OUT/f"{n}.png", optimize=True)
    (OUT/"pinjol.json").write_text(json.dumps({"frame": {"w": W, "h": Hh}, "pivot": {"x": 48, "y": 72}, "tick_ms": 41.6667, "characters": M}, indent=1)+"\n"); return K
if __name__ == "__main__": import build_tokoh_pinjol; build_tokoh_pinjol.build()
