"""Nelayan kakak (Hamanari), tokoh pendukung: rambut jabrik dengan ikat kepala pilin, caping di punggung,
jaket nila dengan satu motif ombak di ujungnya. Sengaja lebih tenang dari Raka dan Hana."""
import math
H_ = lambda h: tuple(int(h[i:i+2], 16) for i in (0, 2, 4))+(255,)
O, O2 = H_("33082a"), H_("2a092a")
R0, R1, R2, R3, R4 = map(H_, ("23101f", "3d2434", "5c3840", "84564c", "b07c5c"))         # rambut hitam hangat
SK0, SK1, SK2, SK3 = map(H_, ("b56a50", "de9b61", "f8a15a", "ffc488"))                     # kulit
I0, I1, I2, I3, I4 = map(H_, ("1d2f4e", "28466c", "356690", "5d96b4", "a9d2d4"))          # nila
K0, K1, K2, K3 = map(H_, ("b58a6c", "dcb58c", "f4d8ac", "fff0cf"))                         # kain krem
J0, J1, J2, J3 = map(H_, ("6b4434", "9a6a3e", "c9964e", "ecc678"))                         # jerami
WJ = {"s": SK2, "d": SK1, "e": SK0, "h": SK3, "k": H_("1f0a14"), "w": H_("ffffff"), "i": H_("9a4f22"), "j": H_("d98a36"), "r": H_("e0664a"), "m": H_("8c3a34"), "p": K3, "q": K1, "g": H_("fffaf0")}
MATA = {"buka": """
ddsssssssssssdd
skkkssssssskkks
ssskkssssskksss
skkkkssssskkkks
skwkkssssskwkks
swkiissssswkiis
swkjissssswkjis
ssssssdssssssss
ersssssssssssrs
ddsssmmmsssssse
.edsssssssssse.
...eddssdde....""", "kedip": """
ddsssssssssssdd
skkkssssssskkks
ssskkssssskksss
sssssssssssssss
sssssssssssssss
skssskssskssskk
sskkksssskkksss
ssssssdssssssss
ersssssssssssrs
ddsssmmmsssssse
.edsssssssssse.
...eddssdde....""", "kuat": """
ddsssssssssssdd
skssssssssssskk
skkksssssskkkss
ssskkssssskksss
skksssssssssskk
ssskkksssskkkss
skkssssssssskkk
ssssssdssssssss
erssskkkkssssrs
ddsskgggkssssse
.edsskkkkssssse
...eddssdde....""", "kaget": """
dkkkssssssskkkd
kssssssssssssks
skkkkssssskkkks
kwwwwksssswwwwk
kwkkwksssswkkwk
kwkiwksssswkiwk
skwwksssssswwss
ssssssdssssssss
erssssmmsssssrs
ddsssmrrmssssse
.edssmrrmssssse
...eddmmdde....""", "senang": """
ddsssssssssssdd
skkkssssssskkks
sssssssssssssss
sskkssssssskkss
skssksssssksskk
kssssksssksssss
sssssssssssssss
ssssssdssssssss
errskkkkkksssrs
ddsskgggrssssse
.edsskrrkssssse
...eddssdde...."""}
def gambar(T, W, H, OX, OY, dekat, jauh, bob=0, m=0, kaki=((0, 0), (0, 0)), mata="buka", fase=0.0, amp=1.0, alat=None):
    """T = modul build_tokoh_kisah (Fig, bentuk, garis, geser). dekat/jauh = (siku, tangan) relatif bahu; m = condong."""
    F = T.Fig(); B, G = T.bentuk, T.garis; b = bob; kp = round(m*.62)                     # kepala bergeser utuh
    def cond(P): return {(x+round(m*max(0, 50-y)/30), y): c for (x, y), c in P.items()} if m else P
    def ayun(P, x0, y0, z, a, lag=0): return {(x+round(a*min(1, math.hypot(x-x0, y-y0)/z)*math.sin(math.tau*(fase-lag))), y+round(.6*a*min(1, math.hypot(x-x0, y-y0)/z)*math.cos(math.tau*(fase-lag)))): c for (x, y), c in P.items()}
    def badan(P, o=O): F.put(T.geser(cond(P), 0, b), o)
    def kepala(P, o=O2): F.put(T.geser(P, kp, b), o)
    def lengan(bx, q, depan):
        (e, h) = q; A = (bx+round(m*11/30), 39+b); e, h = (A[0]+e[0], A[1]+e[1]), (A[0]+h[0], A[1]+h[1]); a, a2, a3 = (SK2, SK1, SK3) if depan else (SK1, SK0, SK1)
        L = math.hypot(h[0]-e[0], h[1]-e[1]) or 1; ux, uy = (h[0]-e[0])/L, (h[1]-e[1])/L
        P = G([e, h], 4, a, a2)
        for (x, y) in P:                                                                  # pembalut pergelangan berselang
            u = ((x-e[0])*ux+(y-e[1])*uy)/L
            if .42 < u < .86: P[x, y] = K2 if depan else K1
        F.put(P); q = G([h, h], 4, a); hx, hy = round(h[0]+ux), round(h[1]+uy); q.update(T.geser(G([(0, 0), (0, 0)], 3, a), hx, hy)); q[hx, hy-1] = a3; q[round(h[0]), round(h[1])+1] = a2; F.put(q)
        L2 = math.hypot(e[0]-A[0], e[1]-A[1]) or 1; vx, vy = (e[0]-A[0])/L2, (e[1]-A[1])/L2; P = G([(A[0], A[1]-1), (e[0], e[1])], 7, I2 if depan else I1)
        for (x, y) in P:
            u = (x-A[0])*vx+(y-A[1])*vy; s = (x-A[0])*-vy+(y-A[1])*vx
            if u > L2+1.2: P[x, y] = K3 if depan else K1
            elif u > L2+.2: P[x, y] = I0
            elif (s > 1.6 if vx >= 0 else s < -1.6) and depan: P[x, y] = I1
            elif y <= A[1]-3 and depan: P[x, y] = I3
        F.put(P)
    # caping jerami di punggung
    C = {}
    for y in range(-11, 12):
        for x in range(-10, 11):
            d = math.hypot(x/9.6, y/11)
            if d <= 1:
                c = J3 if d < .2 else J1 if .5 < d < .6 else J2 if x-y < 9 else J1
                if d > .87: c = J3 if y < 0 else J2
                C[18+x, 41+y] = c
    badan(ayun(C, 27, 36, 20, .9*amp, .12)); lengan(43, jauh, False)
    # kaki: celana pendek, lutut, pembalut bersilang, sandal jerami
    for i, fx in ((1, 41), (0, 32)):
        dx, up = kaki[i]; d = i == 0; x = fx+dx; g = min(b, 1)
        F.put(G([(fx, 50+g), (x, 56-up)], 5, SK2 if d else SK1, SK1 if d else SK0)); P = {(x+u, v-up): c for v in range(56, 62) for u in range(-2, 3) for c in ((K2 if d else K1) if u < 1 else (K1 if d else K0),)}
        for v in (57, 60): P.update({(x+u, v-up): K1 if d else K0 for u in range(-2, 3)})
        F.put(P); F.put({(x+u, 61+v-up): c for v, r in enumerate((".sxssx.", "ssxssSS", "jjjjjjj")) for u, k in zip(range(-3, 4), r) if k != "." for c in ({"s": SK2 if d else SK1, "S": SK3 if d else SK1, "h": SK1 if d else SK0, "j": J2 if d else J1, "J": J1 if d else J0, "x": J0 if d else R1}[k],)})
        F.put(T.geser(B([(fx-5, 48), (fx+5, 48), (fx+dx*.5+5, 55), (fx+dx*.5-5, 55)], I1 if d else I0, [(["-", (fx-4, 50), (fx+dx*.5-3, 55)], I0), (["-", (fx+1, 50), (fx+dx*.5+2, 55)], I0), (["-", (fx+dx*.5-5, 55), (fx+dx*.5+5, 55)], I3 if d else I2), (["-", (fx+3, 50), (fx+dx*.5+4, 54)], I2)]), 0, g))
    # badan: lilitan dada, lalu jaket
    badan(B([(31, 34), (43, 34), (44, 46), (31, 46)], K2, [(["-", (31, 42), (44, 43)], K1), ([(33, 34), (41, 34), (38, 38), (35, 37)], SK2), (["-", (33, 35), (40, 35)], SK0), (["-", (36, 37), (38, 38)], SK1), (["-", (43, 37), (43, 46)], K0)]))
    for P, sisi in (([(40, 34), (44, 35), (47, 40), (48, 52), (41, 53), (42, 44)], 1), ([(28, 35), (33, 34), (35, 40), (35, 53), (25, 54), (26, 42)], 0)):
        Q = B(P, I2, [([(25, 54), (26, 42), (28, 35), (29, 38), (28, 54)], I1), ([(46, 40), (48, 52), (46, 52), (45, 40)], I1), (["-", (30, 47), (29, 52)], I1), (["-", (33, 47), (33, 52)], I1)])
        for (x, y) in Q:
            if y >= 46:                                                                   # ombak seigaiha
                s = (y-40)//4; ax = (x+(s % 2)*3) % 6-2.5; r = math.hypot(ax, (y-40) % 4-4)
                if 2.6 < r < 3.5: Q[x, y] = I3
        yy = {}
        for x, y in Q: yy[x] = max(yy.get(x, 0), y)
        for x, y in list(Q):
            if y == yy[x]: Q[x, y] = K3 if x < 40 else K2
            elif y == yy[x]-1: Q[x, y] = I1
        badan(Q)
        if not sisi: badan({q: c for q, c in B([(32, 34), (34, 34), (36, 40), (36, 52), (34, 52), (34, 41)] if not sisi else [(40, 34), (42, 34), (43, 40), (42, 52), (41, 52), (41, 42)], K3 if not sisi else K2, [(["-", (34, 41), (34, 52)], K1)] if not sisi else []).items()}, I0)
    P = {(x, y): (J3, J2, J1)[y-45] for x in range(26, 48) for y in (45, 46, 47)}; badan(P)      # tali jerami terpilin
    badan(ayun({**{(36+(y > 50), y): J2 for y in range(47, 54)}, **{(39+(y > 49), y): J1 for y in range(47, 53)}, **{(x, 54): J3 for x in (36, 37, 38)}}, 38, 46, 9, .8*amp, .1)); badan({(36, 45): J2, (37, 45): J3, (38, 45): J3, (39, 45): J2, (36, 46): J3, (37, 46): J1, (38, 46): J2, (39, 46): J1, (36, 47): J1, (37, 47): J2, (38, 47): J2, (39, 47): J1})
    # kepala
    ek = B([(21, 18), (14, 15), (8, 17), (12, 19), (6, 23), (13, 23), (19, 21)], K2, [(["-", (19, 18), (10, 17)], K3), (["-", (19, 21), (9, 22)], K0), (["-", (14, 19), (19, 20)], K1)]); kepala(ayun(ek, 21, 19, 13, 1.7*amp, .15))
    kepala(B([(23, 18), (18, 21), (22, 23), (17, 27), (22, 28), (20, 33), (25, 31), (28, 35), (32, 34), (45, 33), (48, 27), (49, 18)], R1, [(["-", (19, 21), (26, 24)], R2), (["-", (19, 27), (26, 26)], R2), (["-", (22, 31), (27, 29)], R2), (["-", (23, 25), (27, 27)], R0), ([(28, 30), (45, 30), (45, 34), (30, 35)], R0)]))
    kepala({(31+i, 23+j): WJ[c] for j, r in enumerate(MATA[mata].strip().split("\n")) for i, c in enumerate(r) if c != "."})
    kepala({(28, 28): SK1, (29, 28): SK2, (28, 29): SK0, (29, 29): SK1, (30, 29): SK2, (29, 30): SK0, (30, 28): SK2, (30, 30): SK1})                      # telinga
    kepala(B([(21, 20), (14, 14), (20, 14), (14, 7), (22, 9), (20, 2), (28, 6), (33, 2), (37, 5), (43, 5), (47, 9), (49, 14), (49, 20), (35, 20)], R1,       # jabrik tersapu ke belakang
        [([(21, 20), (19, 15), (25, 16), (30, 20)], R0), ([(20, 13), (17, 9), (25, 12), (23, 5), (31, 9), (36, 6), (43, 8), (46, 12), (47, 16), (38, 14), (28, 16)], R2),
         ([(24, 12), (26, 8), (33, 11), (39, 8), (44, 11), (45, 14), (36, 12), (29, 14)], R3), (["-", (36, 9), (42, 11)], R4),
         (["-", (21, 4), (27, 9), (34, 13)], R0), (["-", (29, 6), (35, 9), (43, 14)], R0), (["-", (17, 9), (23, 13), (30, 17)], R0), (["-", (38, 6), (44, 9), (47, 14)], R0)]))
    L = {}                                                                                # ikat kepala kain pilin
    for x in range(20, 51):
        y = 17+round(((x-35)/15)**2*1.4)
        for j in range(3): L[x, y+j] = (K3, K2, K1)[j] if (x+j) % 10 != 6 else K1
    kepala(L); kepala({(20, 18): K2, (21, 18): K3, (20, 19): K1, (21, 19): K2, (19, 19): K2, (19, 18): K3, (20, 20): K1, (21, 20): K1, (19, 20): K0})
    kepala(B([(22, 21), (48, 20), (49, 25), (48, 30), (46, 25), (45, 22), (43, 23), (41, 22), (39, 22), (36, 24), (34, 22), (32, 23), (31, 26), (29, 24), (28, 31), (25, 28), (24, 32), (22, 27)], R1,      # poni pendek di bawah ikat kepala
        [(["-", (26, 21), (26, 29)], R2), (["-", (35, 21), (36, 24)], R3), (["-", (47, 21), (48, 27)], R2), (["-", (38, 21), (40, 21)], R0)]))
    kepala(B([(36, 13), (40, 14), (41, 19), (38, 23), (37, 19)], R2, [(["-", (38, 14), (39, 19), (38, 22)], R3), (["-", (38, 15), (38, 16)], R4)]))                                       # sehelai jatuh menutupi ikat kepala
    if alat: F.put(alat[1])
    lengan(29, dekat, True); return F.im
