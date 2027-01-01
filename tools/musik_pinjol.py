"""Musik dan bunyi 60 detik untuk tools/video_pinjol.py. Semua disintesis di sini, mengikuti detik kejadian di gambar.
   python3 tools/musik_pinjol.py out.wav"""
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
k = .3333                                                                                                          # setengah ketukan, 90 ketukan per menit
def lagu(t0, nada, v=.45): [petik(t0+a*k, m, v, .25*np.sin(a*1.7+t0)) for a, m in nada]
def alas(t0, nada, d, v=.5): [(petik(t0+i*d, m, v, -.15, 2.8), panjang(t0+i*d, m+12, d+.6), panjang(t0+i*d, m+19, d+.6, .026)) for i, m in enumerate(nada)]
def ping(t, v=.16): [taruh(t+a, v*np.sin(2*np.pi*f*x)*np.exp(-x*9)) for x in (np.arange(int(SR*.6))/SR,) for a, f in ((0, 1175), (.11, 1568))]
def getar(t, n=2, v=.16):
    """Dengung ponsel di meja, tanda teror."""
    for i in range(n): x = np.arange(int(SR*.2))/SR; taruh(t+i*.3, v*np.tanh(3*np.sin(2*np.pi*155*x)*(.6+.4*np.sin(2*np.pi*28*x)))*np.minimum(1, np.minimum(x, .2-x)*60))
def sekop(t, v=.2): desis(t, .28, 900, 5200, v, .01); drum(t, v*1.3, 85, .25)
def hitung(a, b, n, m0, m1, v=.07):
    for i in range(n): x = np.arange(int(SR*.05))/SR; taruh(a+(b-a)*i/n, v*np.sin(2*np.pi*hz(m0+(m1-m0)*i/n)*x)*np.exp(-x*70))
# pembuka: dasar lubang
alas(0, (45, 41), 2.0, .5); lagu(.3, [(0, 69), (2, 72), (4, 71), (7, 64)], .3); [sekop(.45+i*.87, .2-.04*i) for i in range(4)]; hitung(1.5, 3.1, 24, 76, 93); drum(3.1, .5, 50, 1)
# gang: hangat tapi cemas, lalu rayuan
alas(4, (48, 45, 41, 43), 1.5); lagu(4.2, [(0, 76), (2, 74), (3, 72), (5, 69), (7, 72), (9, 69), (11, 67), (13, 65), (15, 67)], .38); desis(4, 2.2, 800, 4200, .05, .3); drum(6.97, .2, 110, .2); klik(7.5, .1); [desis(8.1+i*.12, .08, 1500, 5000, .03, .01) for i in range(5)]
ping(9.95); ping(10.3, .1); alas(10, (53, 55), 2.4, .35); desis(12.3, .5, 400, 3000, .09, .2); kilau(12.55, 84); lagu(12.6, [(0, 84), (1, 88), (2, 91), (3, 88), (4, 86), (5, 91)], .4)
# setuju, kontak tersedot
alas(15, (48, 45), 1.0, .35); klik(16.0, .34); drum(16.02, .35, 60, .6); panjang(16.3, 45, 3.8, .07); panjang(16.8, 51, 3.2, .035); [desis(17.75+i*.16, .9, 500, 3500, .045, .7, -.4+i*.08) for i in range(10)]; [petik(18.7+i*.16, 84-i*2, .12, .2, .3) for i in range(10)]
# uang
alas(20, (48, 53, 45, 41), 1.5, .4); [(petik(20.5+i*.13, 72+(0, 2, 4, 7, 9)[i % 5]+12*(i//5), .22, -.3+i*.06, .5), desis(20.5+i*.13, .09, 1200, 5000, .05, .01)) for i in range(10)]; desis(22.35, .6, 200, 1400, .13, .4); klik(23.05, .2); desis(23.2, .9, 300, 2600, .15, .2, .5); hitung(23.2, 24.0, 12, 88, 76); drum(24.1, .4, 55, .9); lagu(24.3, [(0, 69), (2, 68), (4, 64)], .3)
# kalender, tagihan, lantai ambles
[(desis(26.35+i*.4, .18, 900, 4800, .09, .02), klik(26.35+i*.4, .07)) for i in range(6)]; alas(26, (45, 44), 1.4, .4); getar(28.78, 2); panjang(28.8, 40, 3.2, .08); panjang(28.8, 46, 3.0, .03); hitung(29.3, 30.3, 18, 79, 91); drum(30.3, .45, 50, .9); desis(30.4, 1.9, 60, 600, .24, .3); drum(30.6, .4, 44, 1.2)
# menggali: irama sekop jadi drum
w = 25/24/1.5; [sekop(32.25+i*w, .2) for i in range(10)]; [petik(32+i*w/2, (45, 52, 57, 52)[i % 4]-(i//7), .36, -.2, .8) for i in range(20)]; [petik(y, 76-j*3, .35) for j, y in enumerate((32.7, 35.0, 37.4))]; [desis(32.3+i*1.3, .9, 90, 700, .09, .1) for i in range(5)]; panjang(38.4, 33, 2.4, .1)
# cahaya tinggal setitik
panjang(40.3, 38, 3.0, .09); panjang(40.3, 45, 3.0, .05); hitung(40.6, 41.8, 20, 79, 96); drum(41.8, .6, 46, 1.4); petik(42.1, 81, .22); petik(42.5, 80, .18)
# teror
for j, a in enumerate((43.1, 44.95, 46.9)): getar(a, 3); drum(a, .45, 58, .6); petik(a+.02, 57-j, .4); petik(a+.05, 63-j, .3)
[drum(43+i*.5, .2, 48, .3) for i in range(12)]; panjang(43, 33, 6.0, .08); panjang(43, 39, 6.0, .035)
# di balik topeng: lagu rayuan, lalu patah
lagu(49.0, [(0, 84), (1, 88), (2, 91)], .22); desis(49.85, .9, 200, 2200, .12, .5); panjang(50.2, 34, 2.8, .1); drum(51.95, .7, 42, 1.3); [petik(51.95, m, .35) for m in (45, 51, 57, 63)]; klik(52.0, .15)
# berhenti menggali, naik
drum(53.3, .3, 90, .3); genta(53.34, .05, 1180); genta(53.5, .03, 1410); desis(53.5, .9, 700, 3000, .04, .3); drum(54.35, .25, 105, .25)
alas(53.9, (41, 43, 48, 45, 41, 43), .96, .4); lagu(54.3, [(0, 64), (1, 67), (2, 69), (3, 72), (4, 74), (5, 76), (6, 79), (8, 81), (9, 84)], .48); panjang(55.4, 72, 4.4, .035); panjang(55.4, 67, 4.4, .03); [desis(55.7+i*.45, .2, 900, 3000, .03, .05) for i in range(4)]
ping(57.9, .12); klik(58.62, .28); kilau(58.95, 84, .1); alas(58.9, (48,), 1.0, .4); petik(59.15, 76, .3); petik(59.4, 79, .3)
S = np.stack([L, K], 1); g = np.zeros_like(S)
for d, a in ((.13, .22), (.21, .16), (.34, .11)): q = int(d*SR); g[q:] += a*S[:-q, ::-1]
S = (S+g)[:N]; S *= np.minimum(1, np.minimum(np.arange(N)/800, (N-np.arange(N))/(SR*.5)))[:, None]; S = np.tanh(S/np.percentile(np.abs(S), 99.9)*.95)*.82
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S*32767).astype("<i2").tobytes()); w.close()
