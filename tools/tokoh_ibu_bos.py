"""Tokoh pendukung kisah pinjol: ibu Danu dan bos gudang. Siluet khas, satu aksesori, paling banyak satu motif;
tidak memakai kuning marigold atau biru terang milik Danu."""
import math
import build_tokoh_kisah as T
from tokoh_pendukung import Lukis, ramp
import build_tokoh_pinjol as Q
B, G, geser, H = T.bentuk, T.garis, T.geser, Q.H
SK0, SK1, SK2, SK3, O = Q.SK0, Q.SK1, Q.SK2, Q.SK3, Q.O
KR = ramp("2c5258", "44767a", "66a098", "98c8b4")                       # kerudung ibu: toska lembut
DS = ramp("6c2c40", "984658", "c0686c", "e09888")                       # daster: mawar bata
PL = ramp("38452e", "56683c", "7c8e50", "a8b470")                       # kaus polo bos: hijau lumut
CL = ramp("43343c", "64505a", "867078", "a8949a")                       # celana bos
KM = ramp("2a1c2a", "463440", "6c5862", "988890")                       # rambut dan kumis bos, beruban
TL = ramp("7c5434", "b08450", "dcb47c", "f8e0ac")                       # tali
WJ = {**Q.WJ, "m": KM[0], "n": KM[2], "t": KM[1], "q": Q.H("c05058")}
A_ = "ddsssssssssssdd"; Z_ = ".edsssssssssse.\n...eddssdde...."
MATA = {
"ibu": f"{A_}\nsssssssssssssss\nsseeessssseeess\nsssssssssssssss\nskkkkssssskkkks\nskwkkssssskwkks\nswkjissssswkjis\nslsssssdsssssls\nsrrsksssskssrrs\nddssskkkksssssd\n{Z_}",
"ibu_kedip": f"{A_}\nsssssssssssssss\nsseeessssseeess\nsssssssssssssss\nsssssssssssssss\nskssksssssksskS\nsskkssssssskkss\nslsssssdsssssls\nsrrsksssskssrrs\nddssskkkksssssd\n{Z_}".replace("S", "s"),
"ibu_teguh": f"{A_}\nsssskssssskssss\nseeesssssssseee\nsssssssssssssss\nskkkkssssskkkks\nskwkkssssskwkks\nswkjissssswkjis\nslsssssdsssssls\nsrrsksssskssrrs\nddssskkkksssssd\n{Z_}",
"ibu_kaget": f"{A_}\nssskkssssskksss\nskksssssssssskk\nskkkkssssskkkks\nswwwwssssswwwws\nswkkwssssswkkws\nswkkwssssswkkws\nslllssssssslls.\nsssssssdsssssbs\ndssssskkkssssbd\n.edsskqqqksssb.\n...edskkksde...".replace("lls.", "lls"+"s"),
"bos": f"{A_}\nsssssssssssssss\nstmmmssssstmmms\nmmmmmssssstmmmm\nsssssssssssssss\nskkkkssssskkkks\nsswkssssssswkss\nsswkssssssswkss\nsllsssddsssslls\nssssmmnnnmmssss\n.dmmtttmtttmmd.\n..mmdssssdmm...",
"bos_kedip": f"{A_}\nsssssssssssssss\nstmmmssssstmmms\nmmmmmssssstmmmm\nsssssssssssssss\nsssssssssssssss\nsssssssssssssss\nskkkkssssskkkks\nsllsssddsssslls\nssssmmnnnmmssss\n.dmmtttmtttmmd.\n..mmdssssdmm...",
"bos_kaget": f"stmmmssssstmmms\nmmmmmssssstmmmm\nsssssssssssssss\nskkkkssssskkkks\nswwwwssssswwwws\nswkkwssssswkkws\nswkkwssssswkkws\nslllsssssssllls\nsssssssdsssssss\nssssmmnnnmmsssb\n.dmmtttmtttmmdb\n..mmkqqqqkmm...",
}
for k, v in MATA.items(): assert all(len(r) == 15 for r in v.split("\n")) and v.count("\n") == 11, (k, [len(r) for r in v.split("\n")])
E0, E1, E2 = Q.H("8c1830"), Q.H("f03c38"), Q.H("ffc8a0")
def ponsel(x, y): return {**B([(x-2, y-4), (x+3, y-4), (x+3, y+4), (x-2, y+4)], Q.V1, [([(x-1, y-3), (x+2, y-3), (x+2, y+3), (x-1, y+3)], E1), (["-", (x-1, y-3), (x+2, y-3)], E2), (["-", (x-1, y+3), (x+2, y+3)], E0)])}
class Orang(Lukis):
    def muka(s, m, y=23): s.kepala({(31+i, y+j): WJ[c] for j, r in enumerate(MATA[m].split("\n")) for i, c in enumerate(r) if c != "."}, None)
    def sendi(s, bx, q, by=39): A = (bx+round(s.m*11/30), by+s.b); return A, (A[0]+q[0][0], A[1]+q[0][1]), (A[0]+q[1][0], A[1]+q[1][1])
    def telapak(s, h, dpn): s.F.put({**G([h, h], 4.6, *((SK2, SK1) if dpn else (SK1, SK0))), (round(h[0]), round(h[1])-1): SK3 if dpn else SK2})
    def atas(s, bx, q, dpn, C, t=7):
        """Lengan atas dengan lengan baju; selalu berpangkal di bahu."""
        A, e, h = s.sendi(bx, q); c, g, l = (C[2], C[1], C[3]) if dpn else (C[1], C[0], C[2]); P = G([(A[0], A[1]-1), e], t, c, g)
        for _ in range(2): P = {(x, y): k for (x, y), k in P.items() if y > A[1] or ((x, y-1) in P or ((x-1, y) in P and (x+1, y) in P))}      # bahu membulat
        for x, y in P:
            if y <= A[1]-3: P[x, y] = l
        s.F.put(P)
    def bawah(s, bx, q, dpn, C=None, t=5):
        """Lengan bawah: C = lengan baju panjang, None = kulit."""
        A, e, h = s.sendi(bx, q); s.telapak(h, dpn); L = math.hypot(h[0]-e[0], h[1]-e[1]) or 1; u = ((h[0]-e[0])/L, (h[1]-e[1])/L); w = (h[0]-u[0]*2.4, h[1]-u[1]*2.4)
        if C:
            c, g, l = (C[2], C[1], C[3]) if dpn else (C[1], C[0], C[2]); P = G([e, w], t+.6, c, g)
            for x, y in P:
                if (x-e[0])*u[0]+(y-e[1])*u[1] > L-2.6: P[x, y] = l
            s.F.put(P)
        else: P = G([e, h], t-.4, *((SK2, SK1) if dpn else (SK1, SK0))); s.F.put(P)
def sandal(s, i, x, up, C):
    d = i == 0; a, c = (SK2, SK1) if d else (SK1, SK0); s.tanah({(x+u, 60+v-up): {"a": a, "c": c, "j": C[2] if d else C[1], "J": C[0]}[z] for v, r in enumerate((".aaa...", "ajjaaa.", "aajjaaa", "JJJJJJJ")) for u, z in zip(range(-3, 4), r) if z != "."})

def ibu(dekat=((-2, 5), (2, 9)), jauh=((1, 5), (1, 9)), bob=0, m=0, mata="ibu", fase=0.0, amp=1.0, benda=None, angkat=False, kaki=(0, 0), genggam=False):
    """benda = piksel di depan badan, di bawah tangan dekat; angkat = lengan bawah di depan kerudung."""
    s = Orang(T, bob+4, m, 0, 0, fase, amp); b = s.b
    s.atas(43, jauh, False, DS); s.bawah(43, jauh, False, DS)
    for i, x in ((1, 42), (0, 33)): sandal(s, i, x+kaki[i], 0, KR)
    a = round(amp*math.sin(math.tau*(fase-.2))*.9); y1 = 60
    P = B([(30, 36+b), (44, 36+b), (47, 47+b), (50+a, y1), (24+a, y1), (27, 47+b)], DS[2], [([(30, 36+b), (27, 47+b), (24+a, y1), (29+a, y1), (31, 47+b)], DS[1]), ([(46, 43+b), (47, 47+b), (50+a, y1), (47+a, y1)], DS[1]), (["-", (36, 48+b), (35+a, y1)], DS[1]), (["-", (41, 47+b), (42+a, y1)], DS[1]), (["-", (32, 48+b), (31+a, 58)], DS[3]), (["-", (43, 46+b), (45+a, 57)], DS[3])])
    for x in range(20, 54):
        for dy, c in ((0, DS[0]), (-2, DS[3])):
            if (x, y1+dy) in P: P[x, y1+dy] = c
    for x, y in ((33, 52), (39, 55), (45, 52), (38, 47)):                                     # satu motif: bunga kecil
        for dx, dy, c in ((0, -1, 1), (-1, 0, 1), (1, 0, 1), (0, 1, 1), (0, 0, 0)):
            k = (x+dx+round(a*(y-40)/20), y+dy+(b-4)//2)
            if k in P: P[k] = Q.K2 if c else DS[0]
    s.tanah(P); s.atas(30, dekat, True, DS, 7.4)
    if not angkat: s.bawah(30, dekat, True, DS)
    # kerudung: jatuh di dada dan bahu, ujungnya ikut angin
    s.kepala(s.ayun(B([(24, 24), (22, 33), (24, 40), (29, 44), (36, 46), (43, 43), (49, 38), (50, 30), (48, 22)], KR[2], [([(24, 24), (22, 33), (24, 40), (30, 44), (29, 36), (28, 28)], KR[1]), (["-", (31, 37), (36, 44)], KR[1]), (["-", (46, 35), (39, 42)], KR[1]), (["-", (34, 37), (39, 40), (45, 36)], KR[3]), (["-", (25, 41), (30, 44), (36, 46), (43, 43)], KR[0])]), 37, 32, 14, .9))
    s.kepala(B([(21, 24), (21, 16), (25, 9), (31, 5), (36, 4), (41, 4), (46, 6), (50, 11), (52, 18), (51, 27), (47, 34), (40, 38), (32, 37), (25, 33)], KR[2],
        [([(21, 24), (21, 16), (25, 10), (27, 16), (26, 26), (31, 36), (25, 33)], KR[1]), ([(27, 11), (32, 7), (39, 6), (45, 8), (39, 9), (32, 11), (28, 15)], KR[3]), (["-", (29, 14), (27, 22), (29, 31)], KR[1]), (["-", (25, 14), (24, 24), (28, 32)], KR[0]), (["-", (50, 15), (50, 26), (46, 33)], KR[1])]))
    s.kepala(B([(31, 19), (34, 15), (39, 13), (44, 15), (47, 20), (47, 29), (44, 34), (38, 36), (32, 33), (30, 27)], SK2, [(["-", (33, 17), (39, 15), (45, 17)], SK1), (["-", (47, 21), (46, 30)], SK1)]), KR[0])
    s.kepala(B([(32, 17), (35, 14), (39, 12), (43, 14), (46, 17), (42, 16), (36, 16)], KR[0]), None)     # ciput
    s.muka(mata)
    if benda: s.F.put(benda)
    if genggam: s.telapak(s.sendi(43, jauh)[2], False)                                        # tangan jauh menggenggam dari balik tali
    if angkat: s.bawah(30, dekat, True, DS)
    return s.F.im

def papan(x, y, r=0):
    P = B([(x-5, y-7), (x+5, y-7), (x+5, y+7), (x-5, y+7)], Q.C2, [([(x-4, y-5), (x+4, y-5), (x+4, y+6), (x-4, y+6)], Q.K2), (["-", (x-5, y+7), (x+5, y+7)], Q.C1), (["-", (x-2, y-7), (x+2, y-7)], CL[3]), (["-", (x-2, y-6), (x+2, y-6)], CL[1])])
    for j, w in enumerate((5, 3, 5, 4)): P.update({(x-3+i, y-3+j*2): Q.K0 for i in range(w)})
    return P
def bos(dekat=((-3, 5), (3, 9)), jauh=((2, 5), (1, 9)), bob=0, m=0, mata="bos", fase=0.0, belakang=None, benda=None):
    s = Orang(T, bob+2, m, 0, 0, fase); b = s.b; s.atas(45, jauh, False, PL, 8)
    if belakang: s.F.put(belakang)
    s.bawah(45, jauh, False, None, 5.6)
    for i, x in ((1, 42), (0, 31)):
        d = i == 0; a, c = (CL[2], CL[1]) if d else (CL[1], CL[0]); s.tanah(B([(x-5, 48+b), (x+5, 48+b), (x+3, 60), (x-4, 60)], a, [([(x-5, 48+b), (x-3, 48+b), (x-2, 60), (x-4, 60)], c), (["-", (x+1, 52+b), (x+1, 58)], CL[3] if d else CL[2])]))
        s.tanah({(x-3+u, 60+v): {"a": KM[1] if d else KM[0], "b": KM[2] if d else KM[1], "o": KM[0]}[z] for v, r in enumerate((".aaab...", "aaaaaba.", "aaaaaaaa", "oooooooo")) for u, z in enumerate(r) if z != "."})
    s.badan(B([(28, 34), (45, 34), (49, 38), (53, 44), (53, 48), (50, 52), (26, 52), (22, 48), (22, 43), (25, 37)], PL[2], [([(28, 34), (25, 37), (22, 43), (22, 48), (26, 52), (33, 52), (28, 47), (28, 40)], PL[1]), (["-", (53, 47), (49, 51), (33, 52)], PL[1]), ([(43, 40), (48, 42), (50, 46), (47, 45)], PL[3]), (["-", (40, 37), (41, 44)], PL[0]), ([(32, 34), (36, 39), (39, 36), (43, 39), (47, 34)], PL[3]), ([(37, 33), (39, 36), (42, 33)], SK1), (["-", (41, 40), (41, 40)], Q.K2)]))
    s.badan(B([(27, 51), (49, 51), (48, 53), (28, 53)], KM[1], [(["-", (39, 52), (42, 52)], Q.K0)]))
    # kepala: ubun-ubun licin dan bulat, rambut tinggal melingkar di samping, kumis tebal
    s.kepala(B([(29, 35), (24, 32), (22, 26), (23, 19), (28, 17), (32, 33)], KM[1], [(["-", (24, 24), (26, 31)], KM[0])]))
    s.kepala(B([(26, 30), (24, 22), (25, 15), (29, 10), (34, 7), (41, 7), (46, 10), (50, 15), (51, 24), (50, 31), (46, 36), (41, 38), (34, 38), (29, 35)], SK2, [([(26, 30), (24, 22), (25, 15), (29, 10), (28, 18), (30, 34)], SK1), ([(36, 9), (41, 9), (45, 12), (41, 11), (36, 11)], SK3), (["-", (34, 18), (44, 18)], SK1), (["-", (50, 20), (50, 30), (46, 35)], SK1), (["-", (34, 38), (42, 38)], SK1)]))
    s.muka(mata); s.kepala(B([(33, 35), (44, 35), (42, 37), (35, 37)], SK2, [(["-", (36, 37), (41, 37)], SK1)]), None)
    s.kepala(B([(21, 27), (21, 21), (24, 16), (28, 15), (30, 18), (30, 24), (28, 26), (27, 31), (24, 32)], KM[1], [([(23, 21), (26, 17), (28, 17), (26, 20), (24, 24)], KM[2]), (["-", (29, 18), (29, 23)], KM[0]), (["-", (23, 26), (26, 30)], KM[0])]))
    s.kepala(B([(49, 17), (52, 19), (52, 25), (50, 27)], KM[1], [(["-", (51, 19), (51, 23)], KM[2])]))
    s.kepala({(x, y): c for x0, y0, x1, y1, xx, yy in ((27, 15, 34, 9, 45, 10), (27, 17, 35, 12, 46, 13)) for i in range(25) for u in (i/24,) for x, y, c in ((round((1-u)**2*x0+2*u*(1-u)*x1+u*u*xx), round((1-u)**2*y0+2*u*(1-u)*y1+u*u*yy), KM[1]),)}, None)      # dua helai disisir menyeberang
    s.telinga(SK2, SK1)
    s.atas(28, dekat, True, PL, 8.6)
    if benda: s.F.put(benda)
    s.bawah(28, dekat, True, None, 6); return s.F.im

def tali(a, c, geser_=0):
    """Tali dari gulungan di tanah lewat kedua tangan, lalu turun lurus di x=63 (disambung benda tali di video)."""
    titik = [(18, 58), (23, 54), a, c, (61, c[1]+2), (63, c[1]+6), (63, 71)]; P = G(titik, 2.2, TL[2], TL[1])
    for x, y in P:
        if (x+y+geser_) % 4 == 0: P[x, y] = TL[1]
        elif (x+y+geser_) % 4 == 2: P[x, y] = TL[3]
    for cy, r in ((61, 8), (58, 7)):                                                           # gulungan di tanah
        for x in range(17-r, 18+r):
            t = round(1.6*math.sqrt(max(0, 1-((x-17)/r)**2))); P.update({(x, cy+t): TL[2 if (x+cy) % 3 else 1], (x, cy+t+1): TL[1], (x, cy-t): TL[3 if (x+cy) % 3 else 2]}); P.update({(x, y): TL[0] for y in range(cy-t+1, cy+t)})
    return P
def klip():
    K = {}; BB = (0, 0, 1, 1, 0, 0, 1, 1)
    K["ibu", "diam"] = ([ibu(((-1, 6), (7, 8)), ((-1, 6), (-4, 8)), BB[i], mata="ibu_kedip" if i == 6 else "ibu", fase=i/8, angkat=True) for i in range(8)], [7]*6+[4, 7], True)
    f = []
    for i in range(6): g = (0, 1, 0, -1, 0, 0)[i]; f.append(ibu(((0, 6), (14+g, 4)), ((1, 5), (4+g, 4)), BB[i], 2, "ibu_kaget", i/6, 1.2, ponsel(46+g, 42+BB[i]), True))
    K["ibu", "teror"] = (f, [3, 3, 3, 3, 8, 8], True)
    f = []                                                                                     # mengulur tali: tangan bergantian, badan condong
    for i, (n, j, b, m) in enumerate((((13, 8), (14, 5), 0, 1), ((16, 6), (11, 7), 0, 3), ((19, 6), (8, 8), 1, 4), ((17, 8), (12, 6), 1, 3), ((14, 9), (16, 5), 1, 1), ((12, 9), (16, 5), 0, 0))):
        A, C = (30+round(m*11/30), 43+b), (43+round(m*11/30), 43+b); a, c = (A[0]+n[0], A[1]+n[1]), (C[0]+j[0], C[1]+j[1]); f.append(ibu(((3, 7), n), ((5, 6), j), b, m, "ibu_teguh", i/6, 1.1, tali(a, c, i), True, (-3, 3), True))
    K["ibu", "tali"] = (f, [5]*6, True)
    K["bos", "diam"] = ([bos(((-4, 5), (-2, 11)), ((4, 5), (9, 4)), BB[i]//1, mata="bos_kedip" if i == 6 else "bos", fase=i/8, belakang=papan(57, 41+BB[i])) for i in range(8)], [7]*6+[4, 7], True)
    f = []
    for i in range(6): g = (0, 1, 0, -1, 0, 0)[i]; f.append(bos(((1, 7), (18+g, 5)), ((4, 5), (9, 9)), BB[i], 1, "bos_kaget", i/6, papan(57, 50+BB[i]), ponsel(47+g, 41+BB[i])))
    K["bos", "teror"] = (f, [3, 3, 3, 3, 8, 8], True); return K
