"""Tokoh pendukung (adik nelayan, kepala desa, biksu) dan figuran (dua anak). Tiap tokoh punya siluet sendiri, tetapi
sengaja lebih tenang dari Raka dan Hana: satu aksesori, paling banyak satu motif, tanpa merah terang dan emas."""
import math
from tokoh_nelayan_kakak import H_, MATA, WJ, SK0, SK1, SK2, SK3, K0, K1, K2, K3, J0, J1, J2, J3
from build_hana_chibi import MATA as MATA_ANAK
O, O2 = H_("33082a"), H_("2a092a")
def ramp(*h): return [H_(x) for x in h]
RA = ramp("3a1f22", "5f3a30", "835440", "a87456")                       # rambut adik: cokelat
OK = ramp("7d5638", "a3764a", "c2965e", "d9b480")                       # baju adik: oker
HJ = ramp("35483c", "4a624e", "648066", "88a080")                       # jubah kepala desa: hijau lumut
UB = ramp("84788c", "aca2ae", "cfc8cc", "ece6e2")                       # uban
CK = ramp("46322e", "644a40", "806254", "9c7e6a")                       # jubah biksu
SW = ramp("8a5a34", "b07c48", "c89a62", "dcb884")                       # selempang biksu
BT = ramp("6b3038", "8f4a44", "ac6656", "c48a74")                       # merah bata redup
TL = ramp("33505a", "4a7078", "669094", "8cb0ae")                     # teal redup
RH = ramp("2a1a2c", "43304a", "5e4862", "7d6680")                       # rambut anak a
RC = ramp("4a2a2a", "6e4436", "8f5f48", "b08062")                       # rambut anak b
def alis_putih(m):
    r = m.strip().split("\n"); r[1] = "sBBBsssssssBBBs"; r[2] = "BBBBBsssssBBBBB" if "kkkk" in r[3] or "s"*9 in r[3] else r[2].replace("k", "B"); return "\n".join(r)
class Lukis:
    """m = condong; turun = badan diturunkan; kx, ky = kepala digeser dari badan (bungkuk, sujud)."""
    def __init__(s, T, b=0, m=0, kx=0, ky=0, fase=0.0, amp=1.0): s.T, s.F, s.b, s.m, s.kx, s.ky, s.fase, s.amp = T, T.Fig(), b, m, kx+round(m*.62), ky, fase, amp
    def g(s, *a): return s.T.bentuk(*a)
    def cond(s, P): return {(x+round(s.m*max(0, 50-y)/30), y): c for (x, y), c in P.items()} if s.m else P
    def badan(s, P, o=O): s.F.put(s.T.geser(s.cond(P), 0, s.b), o)
    def kepala(s, P, o=O2): s.F.put(s.T.geser(P, s.kx, s.b+s.ky), o)
    def tanah(s, P, o=O): s.F.put(P, o)
    def ayun(s, P, x0, y0, z, a, lag=0.0):
        u = lambda x, y: s.amp*a*min(1, math.hypot(x-x0, y-y0)/z); return {(x+round(u(x, y)*math.sin(math.tau*(s.fase-lag))), y+round(.5*u(x, y)*math.cos(math.tau*(s.fase-lag)))): c for (x, y), c in P.items()}
    def pmuka(s, peta, y=23, **w): return {(31+i, y+j): {**WJ, **w}[c] for j, r in enumerate(peta.strip().split("\n")) for i, c in enumerate(r) if c != "."}
    def muka(s, *a, **w): s.kepala(s.pmuka(*a, **w))
    def telinga(s, a=SK2, b=SK1): s.kepala({(28, 28): b, (29, 28): a, (28, 29): SK0, (29, 29): b, (30, 29): a, (29, 30): SK0, (30, 28): a, (30, 30): b})
    def lengan(s, bx, q, depan, C, tebal=6, lebar=False, kulit=4, by=39):
        """Lengan dekat terang, lengan jauh satu tingkat lebih gelap. lebar = lengan jubah menggantung."""
        (e, h) = q; A = (bx+round(s.m*11/30), by+s.b); e, h = (A[0]+e[0], A[1]+e[1]), (A[0]+h[0], A[1]+h[1]); G = s.T.garis; L = math.hypot(h[0]-e[0], h[1]-e[1]) or 1; u, v = (h[0]-e[0])/L, (h[1]-e[1])/L
        k = (SK2, SK1, SK3) if depan else (SK1, SK0, SK1); c, c2, c3 = (C[2], C[1], C[3]) if depan else (C[1], C[0], C[1]); s.F.put(G([e, h], kulit, k[0], k[1])); T_ = G([h, h], 4, k[0]); T_.update(G([(h[0]+u, h[1]+v)]*2, 3, k[0])); T_[round(h[0]+u), round(h[1]+v)-1] = k[2]; s.F.put(T_)
        if lebar:
            w = (h[0]-u*3, h[1]-v*3); P = s.g([(A[0]-3, A[1]-2), (A[0]+2, A[1]-4), (e[0]+2, e[1]-3), (w[0], w[1]-3), (w[0]+1, w[1]+3), (w[0]-1, w[1]+8), (e[0]-3, e[1]+6), (A[0]-4, A[1]+4)], c, [([(A[0]-4, A[1]+4), (e[0]-3, e[1]+6), (w[0]-1, w[1]+8), (w[0]-2, w[1]+5), (e[0]-1, e[1]+2)], c2), (["-", (A[0]+1, A[1]-3), (e[0]+1, e[1]-2)], c3), (["-", (w[0], w[1]-3), (w[0]+1, w[1]+3), (w[0]-1, w[1]+8)], c3)])
        else:
            P = G([(A[0], A[1]-1), e], tebal, c, c2)
            for x, y in P:
                if (x-A[0])*(e[0]-A[0])+(y-A[1])*(e[1]-A[1]) > math.hypot(e[0]-A[0], e[1]-A[1])**2+.5*math.hypot(e[0]-A[0], e[1]-A[1]): P[x, y] = c3
        s.F.put(P)
    def kaki(s, K, xs, tebal=5, hip=50, sandal=True):
        for i, fx in ((1, xs[1]), (0, xs[0])):
            dx, up = K[i]; d = i == 0; x = fx+dx; a, c = (SK2, SK1) if d else (SK1, SK0); s.F.put(s.T.garis([(fx, hip+min(s.b, 8)), (x, 60-up)], tebal, a, c))
            s.F.put({(x+u, 61+v-up): k for v, r in enumerate((".aaaa.", "aacaaaa", "jjjjjjj" if sandal else "aaaaaaa")) for u, z in zip(range(-3, 4), r) if z != "." for k in ({"a": a, "c": (J1 if d else J0) if sandal else c, "j": J2 if d else J1}[z],)})

def adik(T, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", fase=0.0, amp=1.0, alat=None):
    """Pendek dan kekar: rambut acak, ikat kepala bersimpul di depan, perut dililit kain."""
    s = Lukis(T, bob+4, m, fase=fase, amp=amp); B = s.g; s.lengan(44, jauh, False, OK, 7, kulit=5); s.kaki(kaki, (32, 42), 6)
    s.F.put(T.geser(B([(27, 47), (47, 47), (48, 54), (38, 54), (37, 52), (36, 54), (26, 54)], RA[1], [([(27, 47), (31, 47), (30, 54), (26, 54)], RA[0]), (["-", (26, 54), (36, 54)], RA[2]), (["-", (38, 54), (48, 54)], RA[2])]), 0, min(bob, 1)+2))
    s.badan(B([(30, 34), (44, 34), (46, 48), (29, 48)], SK2, [([(29, 41), (46, 41), (46, 48), (29, 48)], K2), (["-", (29, 44), (46, 45)], K1), (["-", (29, 47), (46, 47)], K1), (["-", (33, 39), (37, 40), (41, 39)], SK1), (["-", (32, 35), (42, 35)], SK0), (["-", (29, 41), (46, 41)], K3)]))
    s.badan(B([(41, 34), (45, 34), (49, 40), (49, 50), (44, 50), (44, 41)], OK[1], [(["-", (44, 41), (44, 50)], OK[3]), (["-", (44, 50), (49, 50)], OK[0])]))
    s.badan(B([(27, 35), (33, 34), (33, 41), (32, 51), (24, 51), (25, 41)], OK[2], [([(24, 51), (25, 41), (27, 35), (28, 42), (27, 51)], OK[1]), (["-", (33, 35), (33, 41), (32, 51)], OK[3]), (["-", (24, 51), (32, 51)], OK[0]), (["-", (30, 44), (30, 49)], OK[1])]))
    s.kepala(B([(22, 16), (17, 18), (20, 22), (15, 25), (20, 28), (18, 32), (24, 32), (27, 35), (45, 34), (50, 31), (49, 26), (52, 22), (50, 18)], RA[1], [([(28, 30), (45, 30), (45, 34), (28, 35)], RA[0]), (["-", (18, 19), (24, 24)], RA[2]), (["-", (17, 25), (24, 28)], RA[2])]))
    s.muka(MATA[mata]); s.telinga()
    s.kepala(B([(21, 21), (16, 17), (20, 15), (16, 10), (22, 10), (22, 4), (28, 7), (32, 2), (36, 6), (42, 3), (43, 8), (49, 8), (48, 13), (52, 16), (50, 21)], RA[1],
        [([(20, 15), (21, 11), (25, 11), (25, 7), (31, 9), (33, 5), (37, 9), (41, 6), (43, 11), (47, 11), (46, 16), (36, 15), (26, 17)], RA[2]), ([(25, 14), (28, 10), (33, 11), (38, 10), (44, 13), (36, 13), (29, 15)], RA[3]), (["-", (23, 6), (28, 13)], RA[0]), (["-", (36, 7), (37, 13)], RA[0]), (["-", (44, 9), (43, 14)], RA[0])]))
    s.kepala({(x, 17+round(((x-35)/15)**2*1.4)+j): (BT[2], BT[1], BT[1])[j] for x in range(20, 51) for j in range(3)})
    s.kepala(B([(22, 21), (49, 21), (50, 27), (47, 30), (46, 24), (43, 25), (40, 22), (37, 25), (34, 22), (31, 27), (29, 24), (26, 32), (23, 28)], RA[1], [(["-", (24, 22), (25, 29)], RA[2]), (["-", (28, 21), (28, 24)], RA[3]), (["-", (36, 21), (37, 23)], RA[2]), (["-", (48, 22), (48, 27)], RA[2])]))
    s.kepala(s.ayun(B([(42, 18), (39, 11), (43, 13), (44, 16), (48, 10), (50, 13), (46, 18), (47, 21), (42, 21)], BT[2], [(["-", (41, 13), (44, 18)], BT[3]), ([(43, 17), (46, 17), (46, 20), (43, 20)], BT[1])]), 44, 18, 8, 1))
    if alat: s.F.put(alat[1])
    s.lengan(29, dekat, True, OK, 8, kulit=5); return s.F.im

def _kepala_desa(s, mata):
    B = s.g; s.kepala(B([(23, 15), (20, 21), (20, 29), (24, 34), (34, 34), (34, 15)], UB[1]))
    KP = B([(27, 31), (26, 18), (29, 11), (35, 8), (42, 9), (47, 14), (48, 22), (46, 31), (40, 34), (32, 34)], SK2, [(["-", (34, 11), (40, 11)], SK3), (["-", (33, 12), (36, 12)], SK3), (["-", (36, 20), (43, 20)], SK1), (["-", (47, 15), (47, 26)], SK1), ([(27, 31), (26, 18), (28, 14), (30, 22), (30, 31)], SK1)]); KP.update(s.pmuka(alis_putih(MATA[mata]), B=UB[3], r=SK1)); s.kepala(KP)
    s.kepala(B([(21, 13), (16, 10), (18, 6), (23, 5), (27, 8), (26, 12)], UB[2], [(["-", (18, 9), (23, 12)], UB[1]), (["-", (20, 6), (24, 7)], UB[3])]))
    s.kepala(B([(20, 24), (20, 16), (24, 11), (30, 9), (32, 11), (29, 16), (29, 23), (27, 26), (28, 32), (25, 35), (25, 31), (21, 33), (22, 28), (18, 29)], UB[2], [([(22, 18), (25, 13), (30, 10), (28, 15), (26, 21)], UB[3]), (["-", (21, 21), (24, 30)], UB[1]), (["-", (28, 16), (26, 26)], UB[1])])); s.telinga()
    s.kepala(s.ayun(B([(31, 32), (35, 31), (38, 33), (41, 31), (46, 32), (46, 39), (43, 46), (39, 53), (36, 47), (32, 40)], UB[2], [([(31, 32), (34, 33), (36, 46), (39, 53), (36, 47), (32, 40)], UB[1]), (["-", (41, 34), (40, 47)], UB[3]), (["-", (44, 34), (42, 44)], UB[1]), (["-", (35, 31), (38, 33), (41, 31)], UB[3]), (["-", (37, 34), (40, 34)], SK0)]), 38, 32, 20, 1.2, .1))
def T_garis(s, P, c, t=1): return s.T.garis(P, t, c)
def kepala_desa(T, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", fase=0.0, tahap=0, tongkat=None):
    """Bungkuk bertongkat, janggut sampai perut, jubah polos. tahap 1 = berlutut, 2 = sujud."""
    if tahap == 2:
        s = Lukis(T, 0, 0, 20, 23, fase); B = s.g; s.tanah(B([(44, 56), (58, 57), (67, 59), (67, 63), (46, 63)], HJ[1])); s.tanah(B([(14, 63), (14, 56), (19, 49), (29, 44), (41, 45), (50, 51), (54, 63)], HJ[2], [([(14, 63), (14, 56), (18, 50), (22, 57), (34, 60), (54, 60), (54, 63)], HJ[1]), (["-", (20, 48), (30, 45), (40, 46)], HJ[3]), (["-", (30, 47), (35, 61)], OK[2]), (["-", (31, 47), (36, 61)], OK[1]), (["-", (43, 49), (46, 59)], HJ[1]), (["-", (24, 48), (22, 56)], HJ[3]), (["-", (25, 48), (24, 57)], HJ[1]), (["-", (38, 47), (41, 59)], HJ[3]), (["-", (18, 53), (17, 62)], HJ[0]), (["-", (27, 58), (28, 62)], HJ[0])]))
        s.tanah({(x, 62+j): J1 if j else J2 for x in range(-7, 15) for j in (0, 1)}); _kepala_desa(s, mata); s.tanah(B([(36, 54), (48, 55), (60, 58), (61, 63), (38, 63)], HJ[2], [(["-", (37, 54), (59, 58)], HJ[3]), (["-", (44, 57), (46, 62)], HJ[1]), (["-", (51, 58), (53, 62)], HJ[1]), (["-", (38, 63), (61, 63)], HJ[1]), (["-", (60, 58), (61, 63)], HJ[3])])); s.tanah({(x, y): SK3 if y == 60 else SK2 for x in range(62, 68) for y in range(60, 64) if (x, y) != (67, 60)}); return s.F.im
    s = Lukis(T, bob+3+(10 if tahap else 0), m+3, 5, 5, fase); B = s.g; s.lengan(44, jauh, False, HJ, lebar=True, by=40)
    if tahap: s.tanah(B([(17, 63), (18, 57), (24, 51), (44, 50), (52, 56), (55, 63)], HJ[2], [([(17, 63), (18, 57), (24, 51), (26, 58), (55, 61), (55, 63)], HJ[1]), (["-", (40, 52), (50, 58)], HJ[3]), (["-", (34, 52), (36, 60)], HJ[1])]))
    else:
        for i, fx in ((1, 41), (0, 32)):
            dx, up = kaki[i]; s.tanah(B([(fx+dx-3, 59-up), (fx+dx+2, 59-up), (fx+dx+5, 61-up), (fx+dx+5, 63-up), (fx+dx-3, 63-up)], J2 if i == 0 else J1, [(["-", (fx+dx-3, 63-up), (fx+dx+5, 63-up)], J0)]))
        a, z = min(d for d, _ in kaki), max(d for d, _ in kaki); kn = 47+max(0, z)*.7; kr = 24+min(0, a)*.7
        s.F.put(B([(28, 46+s.b), (46, 46+s.b), (kn, 60), (kr, 60)], HJ[2], [([(28, 46+s.b), (32, 46+s.b), (kr+4, 60), (kr, 60)], HJ[1]), (["-", (38, 50), (39+z*.5, 59)], HJ[1]), (["-", (43, 50), (kn-3, 59)], HJ[3]), (["-", (kr, 60), (kn, 60)], HJ[0])]))
    s.badan(B([(18, 37), (20, 31), (25, 28), (33, 30), (44, 35), (47, 41), (46, 50), (27, 50), (21, 44)], HJ[2], [([(21, 44), (18, 37), (20, 32), (23, 40), (31, 50), (27, 50)], HJ[1]), (["-", (20, 33), (25, 29), (32, 31)], HJ[3]), (["-", (40, 34), (38, 44)], HJ[3])])); s.badan({(x, y): OK[2] if y == 47 else OK[1] for x in range(27, 47) for y in (47, 48, 49)})
    if tongkat: s.lengan(29, dekat, True, HJ, lebar=True, by=40)
    _kepala_desa(s, mata)
    if tongkat: (hx, tx) = tongkat; A = 29+round((m+3)*11/30); hy = 40+s.b+dekat[1][1]; X = A+dekat[1][0]; s.tanah(T.garis([(X-hx, hy-4), (X, hy), (X+tx, 63)], 2, J2, J1)); s.tanah(B([(X-hx-3, hy-5), (X-hx, hy-7), (X-hx+4, hy-5), (X-hx+2, hy-2), (X-hx-2, hy-2)], J2, [(["-", (X-hx-2, hy-5), (X-hx+1, hy-6)], J3)]))
    if tongkat: s.tanah({**T.garis([(X, hy), (X, hy)], 4, SK2, SK1), (X-1, hy-1): SK3, (X+1, hy+1): SK1})      # tangan menggenggam tongkat di depan janggut
    else: s.lengan(29, dekat, True, HJ, lebar=True, by=40)
    return s.F.im

def _kepala_biksu(s, mata):
    B = s.g; C1, C2, C3 = H_("d8a284"), H_("c48a74"), H_("f4c49a")
    KP = (B([(25, 29), (22, 23), (22, 16), (26, 10), (33, 6), (40, 6), (46, 10), (49, 17), (48, 27), (44, 33), (32, 34), (28, 32)], SK2, [([(23, 24), (22, 16), (26, 10), (33, 6), (40, 6), (46, 10), (48, 14), (40, 11), (32, 13), (28, 20), (29, 30), (25, 29)], C1), ([(23, 24), (22, 16), (25, 11), (25, 18), (27, 30), (25, 29)], C2), (["-", (35, 12), (41, 12)], C3), (["-", (35, 13), (38, 13)], C3)]))
    KP.update(s.pmuka(MATA[mata].replace("\nskkkssssssskkks\nssskkssssskksss\n", "\nsskkssssssskkss\nsssssssssssssss\n"), r=SK2))
    KP.update({**{(x, y): SK2 for x in (28, 29, 30) for y in range(25, 32)}, **{(28, y): SK1 for y in range(25, 33)}, (29, 32): SK1, (29, 27): SK0, (29, 28): SK0, (29, 29): SK1, **{(31, y): SK0 for y in range(25, 32)}, **{(27, y): SK0 for y in range(25, 32)}, (28, 24): SK0, (29, 24): SK0, (30, 24): SK0, (29, 32): SK0, (30, 32): SK0}); s.kepala(KP)
def _ranjang(s):
    """Alas tidur dan bantal, koordinat sama dengan biksu_tidur."""
    B = lambda P, c, I: {(x-s.T.OX, y-s.T.OY): k for (x, y), k in s.T.bentuk(P, c, I).items()}
    s.tanah(B([(2, 68), (93, 68), (93, 71), (2, 71)], K2, [(["-", (2, 71), (93, 71)], K0), (["-", (2, 68), (93, 68)], K3)]))
    s.tanah(B([(4, 64), (7, 62), (35, 62), (39, 64), (39, 67), (4, 67)], UB[1], [(["-", (6, 63), (36, 63)], UB[3]), (["-", (4, 67), (39, 67)], UB[0])]))
def _selimut(s, u):
    """Selimut melorot dari dada (u=0) ke pangkuan (u=1); kaki dan ujung jari kaki tidak bergeser."""
    k = lambda a, b: round(a+(b-a)*u); B = lambda P, c, I: {(x-s.T.OX, y-s.T.OY): z for (x, y), z in s.T.bentuk(P, c, I).items()}
    W_ = [(k(42, 33), 71), (k(41, 33), 66), (k(43, 36), k(55, 62)), (k(48, 42), k(49, 61))]                    # tepi selimut: dari dada turun ke pinggang
    s.tanah(B(W_+[(k(56, 52), k(48, 60)), (64, k(48, 58)), (72, k(50, 56)), (80, k(53, 55)), (84, k(52, 54)), (86, 48), (90, 48), (92, 52), (93, 71)], TL[1],
        [([(k(42, 33), 71), (k(41, 34), 67), (60, 66), (78, 64), (93, 64), (93, 71)], TL[0]), (["-", (k(56, 54), k(49, 61)), (64, k(49, 59)), (72, k(51, 57)), (80, k(54, 56))], TL[3]), (["-", (87, 49), (90, 49)], TL[3]), (["-", (69, k(54, 59)), (65, 66)], TL[0]), (["-", (80, 57), (77, 64)], TL[0]),
         (W_+[(k(53, 53), k(48, 60)), (k(50, 51), k(56, 64)), (k(48, 41), k(64, 66)), (k(48, 38), 71)], K2), (["-", (k(53, 54), k(49, 61)), (k(50, 51), k(56, 64)), (k(48, 41), k(64, 66)), (k(48, 38), 71)], K0), (["-", (k(42, 34), 66), (k(44, 37), k(55, 63)), (k(48, 43), k(50, 62))], K3)]))
def biksu_bangkit(T, x, y, mata, u):
    """Setengah bangkit, bertumpu pada tangan dekat. (x, y) = pangkal leher di gambar; pinggul tetap di x=46. Badan dan lengan satu massa padat, lengan keluar dari bahu."""
    s = Lukis(T, 0, 0, x-T.OX-37, y-T.OY-34); _ranjang(s); B = lambda P, c, I=(): {(a-T.OX, b-T.OY): k for (a, b), k in T.bentuk(P, c, I).items()}
    s.tanah(B([(x-8, y+2), (x-4, y-1), (x+6, y-1), (x+11, y+3), (58, 70), (36, 70)], CK[2], [([(x-8, y+2), (x-4, y-1), (x-2, y+4), (43, 70), (36, 70)], CK[1]), (["-", (x+7, y), (x+10, y+3), (57, 68)], CK[3]),
        ([(x-3, y-1), (x+5, y-1), (x+2, y+4)], SK2), ([(x-3, y+2), (x+2, y+5), (x+7, y+1), (54, 70), (44, 70)], SW[2]), (["-", (x-3, y), (x+2, y+5), (x+6, y)], K2), (["-", (x+2, y+6), (47, 70)], SW[1])])); _kepala_biksu(s, mata); _selimut(s, u)
    bx, by = x-5, y+4; hx, hy = x-15, 66; ex, ey = x-12, (by+hy)//2-1                          # bahu, telapak, siku
    s.tanah(B([(hx-3, hy-3), (hx+3, hy-3), (hx+4, hy+1), (hx-5, hy+1), (hx-5, hy-1)], SK2, [(["-", (hx-5, hy+1), (hx+4, hy+1)], SK1), (["-", (hx-2, hy-3), (hx+2, hy-3)], SK3)]))
    s.tanah(B([(bx-2, by-4), (bx+4, by-3), (bx+6, by+2), (ex+8, ey+3), (hx+5, hy-3), (hx-4, hy-3), (ex-4, ey-1)], CK[2], [([(bx+6, by+2), (ex+8, ey+3), (hx+5, hy-3), (hx+2, hy-3), (ex+4, ey+1), (bx+3, by)], CK[1]), (["-", (bx-2, by-3), (ex-3, ey-1), (hx-3, hy-4)], CK[3]), (["-", (hx-4, hy-3), (hx+5, hy-3)], CK[0])]))
    return s.F.im
def biksu(T, dekat, jauh, bob=0, m=0, mata="kedip", tahap=1, doa=False, selimut=None):
    """Kepala gundul bertelinga panjang, jubah berlapis dua warna, tasbih. Selalu bersimpuh."""
    s = Lukis(T, bob+11, m); B = s.g
    if selimut is not None: _ranjang(s)
    s.lengan(44, jauh, False, CK, lebar=True)
    if selimut is None: s.tanah(B([(14, 63), (16, 57), (24, 51), (45, 50), (54, 56), (59, 63)], CK[2], [([(14, 63), (16, 57), (24, 51), (27, 58), (59, 61), (59, 63)], CK[1]), (["-", (42, 51), (52, 57), (56, 62)], CK[3]), (["-", (33, 53), (36, 61)], CK[1]), ([(26, 52), (40, 51), (44, 60), (32, 62)], SW[2]), (["-", (26, 52), (32, 62), (44, 60)], SW[0]), (["-", (36, 52), (39, 60)], SW[1]), (["-", (29, 57), (42, 56)], SW[1]), (["-", (26, 52), (40, 51)], SW[3]), (["-", (22, 54), (19, 61)], CK[0]), (["-", (48, 54), (51, 61)], CK[1])]))
    s.badan(B([(27, 36), (32, 33), (41, 33), (46, 37), (48, 50), (25, 50)], CK[2], [([(25, 50), (27, 36), (30, 34), (30, 50)], CK[1]), ([(33, 33), (41, 33), (38, 39)], SK2), (["-", (33, 34), (38, 40), (42, 34)], K2), (["-", (32, 34), (37, 41)], K1), ([(28, 35), (33, 34), (47, 46), (48, 50), (34, 50)], SW[2]), (["-", (33, 34), (47, 46)], SW[3]), (["-", (29, 37), (38, 50)], SW[1]), (["-", (31, 36), (43, 49)], SW[1])]))
    _kepala_biksu(s, mata)
    jz = lambda P: s.badan({(round(x), round(y)): (RA[1], RA[3])[i % 2] for i, (x, y) in enumerate(P)})
    if not doa: jz([(37+6*math.cos(t/18*math.pi), 36+9*math.sin(t/18*math.pi)) for t in range(0, 19)])
    if selimut is not None: _selimut(s, selimut)
    s.lengan(29, dekat, True, CK, lebar=True)
    if doa: P = {(42+i, 34+j): c for j, r in enumerate((".nf.", ".nf.", "nnff", "nnff", "nnff", "nnff", "nnff", "gggf")) for i, k in enumerate(r) if k != "." for c in ({"n": SK2, "f": SK1, "g": SK3}[k],)}; s.badan(P); s.badan({(x, 43): RA[3] if x % 2 else RA[1] for x in range(41, 47)}); s.badan({(44+(j > 1), 44+j): RA[3] if j % 2 else RA[1] for j in range(7)}, None); s.badan({(44, 51): BT[2], (45, 51): BT[2], (46, 51): BT[1], (45, 52): BT[1]})
    return s.F.im
def biksu_tidur(T, i, melek=False):
    """Telentang dilihat dari samping: wajah ke atas, ubun-ubun di kiri, kedua tangan di dalam selimut. Koordinat gambar 96x72."""
    n = (0, 1, 2, 1)[i]; s = Lukis(T); C1, C2, C3 = H_("d8a284"), H_("c48a74"), H_("f4c49a")
    B = lambda P, c, I=(): {(x-T.OX, y-T.OY): k for (x, y), k in T.bentuk(P, c, I).items()}; t = lambda D: {(x-T.OX, y-T.OY): c for (x, y), c in D.items()}
    s.tanah(B([(2, 68), (93, 68), (93, 71), (2, 71)], K2, [(["-", (2, 71), (93, 71)], K0), (["-", (2, 68), (93, 68)], K3)]))                                         # alas tidur
    s.tanah(B([(4, 64), (7, 62), (35, 62), (39, 64), (39, 67), (4, 67)], UB[1], [(["-", (6, 63), (36, 63)], UB[3]), (["-", (4, 67), (39, 67)], UB[0])]))             # bantal tipis
    s.tanah(B([(36, 53), (41, 50), (52, 49), (52, 67), (39, 67), (36, 62)], CK[2], [([(36, 62), (39, 60), (52, 60), (52, 67), (39, 67)], CK[1]), (["-", (40, 51), (46, 50)], CK[3]), (["-", (40, 50), (38, 56), (39, 62)], K2), (["-", (41, 50), (39, 56), (40, 62)], K1)]))      # bahu dan kerah
    KP = B([(30, 50), (38, 51), (39, 55), (38, 60), (30, 61)], SK2, [([(30, 57), (39, 57), (38, 60), (30, 61)], SK1)])                                               # leher menyatu dengan kepala
    KP.update(B([(4, 50), (5, 43), (9, 38), (15, 35), (22, 35), (25, 36), (27, 34), (29, 34), (30, 37), (32, 38), (35, 39), (37, 42), (37, 46), (35, 50), (34, 55), (31, 60), (25, 64), (15, 64), (9, 62), (5, 57)], SK2,
        [([(4, 50), (5, 43), (9, 38), (12, 37), (9, 44), (9, 52), (14, 59), (24, 61), (31, 58), (31, 60), (25, 64), (15, 64), (9, 62), (5, 57)], C1), ([(5, 56), (9, 57), (16, 62), (27, 62), (25, 64), (15, 64), (9, 62)], C2), (["-", (12, 39), (17, 37)], C3), (["-", (13, 40), (15, 39)], C3), (["-", (27, 35), (28, 35)], SK3), (["-", (36, 47), (34, 52)], SK1)]))
    G_ = WJ["k"]; KP.update(t({**{(24, y): G_ for y in (41, 42, 43, 44)}, (23, 40): G_, (23, 45): G_, (20, 40): SK0, (20, 41): SK0, (20, 42): SK0, (32, 39): WJ["m"], (32, 40): WJ["m"], (31, 41): WJ["m"], (28, 45): H_("f08a5c"), (28, 46): H_("f08a5c"), (29, 45): H_("f08a5c"), (29, 46): H_("f08a5c")}))      # mata terpejam, alis, mulut, pipi
    if melek: KP.update(t({**{(x, y): SK2 for x in range(19, 26) for y in range(39, 47)}, **{(x, 40): G_ for x in range(20, 25)}, **{(x, 41): G_ for x in (20, 21, 22)}, **{(x, y): WJ["w"] for x in (20, 21, 22, 23) for y in (42, 43)}, (23, 41): WJ["i"], (24, 41): WJ["w"], (20, 42): G_, (17, 40): SK0, (17, 41): SK0, (17, 42): SK0}))
    KP.update(t({**{(x, y): SK2 for x in range(20, 27) for y in range(51, 56)}, **{(x, 56): SK0 for x in range(20, 26)}, **{(x, 50): SK1 for x in range(20, 26)}, **{(19, y): SK0 for y in range(51, 56)}, (26, 55): SK0, (27, 54): SK0, (27, 53): SK0, (27, 52): SK1, (26, 51): SK1, (22, 53): SK0, (23, 53): SK0, (24, 53): SK1, (21, 52): SK1})); s.tanah(KP, O2)      # telinga panjang
    a, b = 47-n, 46-n                                                                                                                                         # selimut: dada, perut naik turun, kaki, ujung jari kaki
    s.tanah(B([(44, 71), (43, 62), (44, 53), (48, a), (56, b), (64, b), (72, 50-n//2), (80, 53), (84, 52), (86, 48), (90, 48), (92, 52), (93, 71)], TL[1], [([(44, 71), (43, 64), (60, 65), (78, 63), (93, 63), (93, 71)], TL[0]), (["-", (50, a), (56, b+1), (64, b+1), (72, 51-n//2), (80, 54)], TL[3]), (["-", (87, 49), (90, 49)], TL[3]),
        (["-", (66, 52), (63, 64)], TL[0]), (["-", (80, 55), (78, 63)], TL[0]), ([(44, 71), (43, 62), (44, 53), (48, a), (52, b), (49, 54), (48, 62), (49, 71)], K2), (["-", (53, b+1), (50, 54), (49, 62), (50, 71)], K0), (["-", (47, a+2), (45, 54), (44, 62)], K3)]))
    return s.F.im

def anak(T, siapa, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", fase=0.0, amp=1.0):
    """a = rambut mangkuk, b = kuncir tinggi. Bentuk bersih, baju satu warna, tanpa motif."""
    a = siapa == "a"; C, R = (BT, RH) if a else (TL, RC); s = Lukis(T, bob+(10 if a else 8), m, fase=fase, amp=amp); B = s.g; s.lengan(42, jauh, False, C, 6); s.kaki(kaki, (33, 40), 4, 48, False)
    s.badan(B([(30, 34), (42, 34), (45, 40), (47, 51), (26, 51), (28, 40)], C[2], [([(26, 51), (28, 40), (30, 34), (31, 51)], C[1]), ([(34, 34), (40, 34), (37, 38)], SK2), (["-", (33, 34), (37, 39), (41, 34)], K2), (["-", (26, 51), (47, 51)], C[0]), (["-", (39, 46), (40, 50)], C[1])])); s.badan({(x, y): K1 if y == 44 else K0 for x in range(28, 46) for y in (43, 44, 45)})
    if not a: s.kepala(s.ayun(B([(27, 9), (20, 3), (13, 4), (9, 10), (11, 18), (14, 15), (17, 19), (19, 12), (25, 13)], R[1], [([(25, 9), (19, 5), (14, 6), (12, 11), (17, 9), (22, 11)], R[2]), (["-", (13, 8), (12, 14)], R[0])]), 26, 10, 14, 1.6, .1))
    s.kepala(B([(23, 16), (21, 23), (22, 31), (29, 33), (45, 32), (49, 30), (49, 18)], R[0])); s.muka(MATA_ANAK[mata], 24, i=H_("7d4a2e"), b=H_("8c4532")); s.telinga()
    if a: P, I = [(18, 28), (20, 17), (24, 10), (30, 7), (29, 2), (33, 5), (37, 1), (37, 6), (47, 10), (51, 17), (53, 26), (49, 25), (48, 29), (46, 23), (43, 26), (41, 23), (38, 26), (35, 23), (32, 26), (31, 25), (30, 32), (27, 29), (24, 33), (23, 29)], [([(22, 19), (26, 12), (33, 8), (41, 9), (47, 14), (48, 18), (40, 14), (31, 14), (25, 20)], R[2]), (["-", (27, 15), (33, 11), (40, 11)], R[3]), (["-", (35, 18), (35, 24)], R[0]), (["-", (41, 18), (41, 24)], R[0]), (["-", (26, 23), (26, 30)], R[0])]
    else: P, I = [(21, 28), (20, 18), (24, 11), (31, 7), (40, 7), (46, 10), (50, 17), (50, 26), (47, 29), (46, 22), (42, 19), (38, 24), (34, 20), (31, 25), (29, 31), (25, 33)], [([(23, 18), (27, 11), (34, 9), (42, 11), (47, 17), (40, 15), (32, 16), (26, 21)], R[2]), (["-", (29, 12), (36, 10)], R[3]), (["-", (26, 10), (23, 22)], R[0]), (["-", (25, 23), (26, 31)], R[2])]
    s.kepala(B(P, R[1], I))
    if not a: s.kepala(B([(25, 7), (29, 7), (29, 13), (25, 13)], C[2], [(["-", (25, 7), (25, 13)], C[1])]))
    s.lengan(30, dekat, True, C, 7); return s.F.im
