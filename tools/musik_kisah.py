"""Musik dan bunyi 60 detik untuk tools/video_kisah.py. Semua disintesis di sini; petikan dan genta mengikuti detik kejadian di gambar.
   python3 tools/musik_kisah.py out.wav"""
import sys, wave
import numpy as np
SR, T = 44100, 60; N = SR*T; L, K = np.zeros(N+SR*6), np.zeros(N+SR*6); rng = np.random.default_rng(7)
hz = lambda m: 440*2**((m-69)/12)
def taruh(t, o, pan=0.0): i = int(t*SR); L[i:i+len(o)] += o*(1-pan)*.5; K[i:i+len(o)] += o*(1+pan)*.5
def petik(t, m, v=.5, pan=0.0, d=1.8):
    f = hz(m); p = int(SR/f); n = int(SR*d); b = rng.uniform(-1, 1, p); b = (b+np.roll(b, 1)+np.roll(b, 2))/3; o = np.empty(n)
    for i in range(0, n, p): k = min(p, n-i); o[i:i+k] = b[:k]; b = .996*.5*(b+np.roll(b, 1))
    taruh(t, v*o*np.minimum(1, np.arange(n)/60)*np.linspace(1, 0, n)**.5, pan)
def panjang(t, m, d, v=.045):
    x = np.arange(int(SR*d))/SR; e = np.clip(x/.7, 0, 1)*np.clip((d-x)/.9, 0, 1); taruh(t, v*e*(np.sin(2*np.pi*hz(m)*x+.25*np.sin(2*np.pi*4.5*x))+.25*np.sin(4*np.pi*hz(m)*x)))
def genta(t, v=.14, f0=392):
    x = np.arange(SR*4)/SR; taruh(t, v*sum(a*np.sin(2*np.pi*f0*f*x)*np.exp(-x*k) for f, a, k in ((1, 1, 1.1), (2.01, .5, 1.8), (3.01, .3, 2.6), (4.46, .15, 4))))
def drum(t, v=.5, f=62, d=.7): x = np.arange(int(SR*d))/SR; taruh(t, v*np.sin(2*np.pi*(f*x+1.6*(1-np.exp(-x*26))))*np.exp(-x*6.5))
def desis(t, d, a, b, v, naik=.1, pan=0.0):
    """Derau yang disaring antara a dan b Hz: cipratan, angin, runtuhan."""
    n = int(SR*d); F = np.fft.rfft(rng.normal(size=n)); q = np.fft.rfftfreq(n, 1/SR); F *= np.exp(-(np.log(np.maximum(q, 1)/np.sqrt(a*b))/np.log(b/a)*2)**2); o = np.fft.irfft(F, n); x = np.arange(n)/SR
    taruh(t, v*o/np.abs(o).max()*np.clip(x/naik, 0, 1)*np.clip((d-x)/(d-naik), 0, 1)**2, pan)
def klik(t, v=.3): x = np.arange(int(SR*.16))/SR; taruh(t, v*(np.sin(2*np.pi*2100*x)+.6*np.sin(2*np.pi*3370*x))*np.exp(-x*60)); drum(t, v*.6, 120, .2)
def kilau(t, m=86, v=.10):
    for i, q in enumerate((0, 5, 7, 12)): x = np.arange(SR)/SR; taruh(t+i*.07, v*np.sin(2*np.pi*hz(m+q)*x)*np.exp(-x*5), -.3+i*.2)
def bicara(t, m, n):
    for i in range(n): x = np.arange(int(SR*.05))/SR; taruh(t+i*.085, .035*np.sign(np.sin(2*np.pi*hz(m+(i*5) % 4)*x))*np.exp(-x*50), -.3 if m < 70 else .3)
k = .375                                                                                                           # setengah ketukan, 80 ketukan per menit
def lagu(t0, nada, v=.45): [petik(t0+a*k, m, v, .25*np.sin(a*1.7+t0)) for a, m in nada]
def alas(t0, nada, d, v=.5): [(petik(t0+i*d, m, v, -.15, 2.8), panjang(t0+i*d, m+12, d+.6), panjang(t0+i*d, m+19, d+.6, .026)) for i, m in enumerate(nada)]
# altar, halaman: pelan dan misterius
genta(.05); alas(0, (50, 50, 53, 50), 2.0); lagu(.75, [(0, 69), (1, 70), (3, 74), (5, 70), (6, 69)]); lagu(4.1, [(0, 65), (2, 69), (4, 70), (6, 69), (8, 65), (9, 62)], .3)
# sungai: riang mengalir
alas(8, (53, 50, 46, 48), 1.5); lagu(8.25, [(0, 69), (1, 72), (2, 74), (4, 77), (5, 74), (6, 72), (8, 69), (9, 72), (10, 74), (12, 72), (13, 69), (14, 67)])
# bawah air, lalu jala berulang
alas(14, (46, 50), 2.5, .4); lagu(14.3, [(0, 74), (2, 70), (4, 69), (7, 74), (8, 77), (9, 81)], .35); alas(19, (53, 50, 46, 48, 50), 1.45); lagu(19, [(0, 69), (1, 72), (2, 74), (3, 77), (6, 74), (7, 77), (8, 79), (9, 81), (12, 77), (13, 79), (14, 81), (15, 84), (17, 81)])
# desa: hangat
alas(26, (46, 53, 48, 50), 1.5); lagu(26.3, [(0, 74), (2, 77), (3, 74), (5, 72), (6, 69), (8, 72), (10, 74), (11, 77), (12, 81), (14, 77)])
# pinus tumbuh dan naga
alas(32, (50, 53, 46), 1.8); [petik(32.25+i*.2, m, .3, -.4+i*.1) for i, m in enumerate((62, 65, 69, 70, 74, 77, 81, 82))]; lagu(34.4, [(0, 86), (1, 84), (2, 81), (3, 79), (4, 77), (5, 74), (6, 77)], .5)
# kamar biksu: sangat pelan
alas(37.4, (45, 46, 50), 1.9, .35); lagu(38.0, [(0, 69), (3, 70), (6, 76), (8, 74), (10, 70)], .28)
# 1945: hampir tanpa melodi
panjang(43, 38, 5.3, .10); panjang(43, 45, 5.3, .05); panjang(43.6, 51, 4.4, .035); petik(43.3, 62, .3); petik(44.6, 63, .25); petik(47.2, 62, .25)
# sumbangan dan berdiri lagi: naik
alas(48, (46, 48, 50, 53), .78); lagu(48.1, [(0, 69), (1, 70), (2, 74), (3, 76), (4, 77), (5, 81), (6, 82)], .4); alas(51.1, (46, 48), 1.4); lagu(52.9, [(0, 81), (1, 82), (2, 86)], .5); panjang(51, 74, 3.1, .03)
# penutup, kembali ke nada awal
alas(54, (50, 46), 2.0, .4); alas(58, (50,), 2.0, .4); lagu(54.4, [(0, 69), (2, 70), (3, 74), (5, 70)], .3); lagu(58.4, [(0, 74), (1, 70), (2, 69)], .3)
# bunyi yang menempel pada gambar
klik(2.75, .12); genta(4.15, .05, 523)
desis(7.3, 1.4, 300, 2200, .10, .5); desis(25.3, 1.4, 300, 2200, .10, .5)                                          # awan lewat
for t0, v in ((12.5, .26), (20.12, .24)): desis(t0-.65, .6, 500, 3000, .07, .3, .2); desis(t0, .8, 500, 5200, v, .01, .3); drum(t0, .22, 90, .3)
desis(13.6, 1.3, 90, 500, .16, .5); [petik(14.4+i*.23, 88+(i*5) % 7, .05, .3, .3) for i in range(9)]
for t0 in (16.3, 21.9, 24.1): kilau(t0, 86 if t0 < 20 else 88)
desis(21.15, .6, 400, 3500, .09, .1); desis(23.4, .6, 400, 3500, .09, .1); petik(24.35, 93, .3); petik(24.43, 98, .3)
kilau(29.95, 81); drum(29.75, .25, 80); [drum(32.25+a, .14, 95, .25) for a in (0, .2, .45, .65, .85, 1.05, 1.3)]
desis(34.4, 2.4, 120, 900, .15, 1.1); drum(34.6, .4, 50, 1.2); genta(36.0, .05, 587)
kilau(38.2, 81, .05); drum(41.72, .3, 75, .4); klik(41.97, .3)
desis(43, 5.2, 70, 400, .12, 1.0); desis(45.6, 2.4, 50, 420, .32, .1); drum(45.7, .6, 46, 1.4); drum(46.1, .45, 52, 1.2)
[petik(48.2+i*.09, 81+(i*7) % 12, .09, -.5+i*.055, .5) for i in range(18)]; kilau(49.6, 86)
for a in (.1, .38, .66, .98, 1.34): drum(51+a+.3, .38 if a < 1.3 else .6, 70, .5)
petik(52.95, 74, .3); genta(53.2, .12); genta(54.3, .06, 523); petik(56.92, 93, .28); petik(57.0, 98, .28); desis(57.9, 1.3, 400, 2400, .05, .3)
bicara(4.55, 66, 9); bicara(6.05, 76, 15); bicara(56.05, 66, 11); bicara(57.5, 79, 4)
S = np.stack([L, K], 1); g = np.zeros_like(S)
for d, a in ((.13, .22), (.21, .16), (.34, .11)): q = int(d*SR); g[q:] += a*S[:-q, ::-1]
S = (S+g)[:N]; S *= np.minimum(1, np.minimum(np.arange(N)/800, (N-np.arange(N))/(SR*.5)))[:, None]; S = np.tanh(S/np.percentile(np.abs(S), 99.9)*.95)*.82
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S*32767).astype("<i2").tobytes()); w.close()
