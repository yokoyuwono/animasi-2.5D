"""Musik 15 detik untuk cerita: petikan ala koto, nada panjang lembut, dan genta saat berdoa. Semua disintesis di sini."""
import sys, wave
import numpy as np
SR, T = 44100, 15; N = SR*T; L = np.zeros(N+SR*4); K = np.zeros(N+SR*4); rng = np.random.default_rng(7)
def hz(m): return 440*2**((m-69)/12)
def petik(t, m, v=.5, pan=0.0, d=1.8):
    """Karplus-Strong: senar dipetik."""
    f = hz(m); p = int(SR/f); n = int(SR*d); b = rng.uniform(-1, 1, p); b = (b+np.roll(b, 1)+np.roll(b, 2))/3; o = np.empty(n)
    for i in range(0, n, p): k = min(p, n-i); o[i:i+k] = b[:k]; b = .996*.5*(b+np.roll(b, 1))
    o *= np.minimum(1, np.arange(n)/60)*np.linspace(1, 0, n)**.5; taruh(t, o*v, pan)
def taruh(t, o, pan=0.0): i = int(t*SR); L[i:i+len(o)] += o*(1-pan)*.5; K[i:i+len(o)] += o*(1+pan)*.5
def panjang(t, m, d, v=.05):
    x = np.arange(int(SR*d))/SR; e = np.minimum(1, x/.6)*np.minimum(1, (d-x)/.8); g = 1+.003*np.sin(2*np.pi*4.5*x)
    taruh(t, v*e*(np.sin(2*np.pi*hz(m)*x*1.0+.25*np.sin(2*np.pi*4.5*x))+.25*np.sin(4*np.pi*hz(m)*x))*g)
def genta(t, v=.16):
    x = np.arange(SR*4)/SR; taruh(t, v*sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f, a, k in ((392, 1, 1.1), (790, .5, 1.8), (1180, .3, 2.6), (1750, .15, 4))))
def bicara(t, m, n):
    for i in range(n):
        x = np.arange(int(SR*.05))/SR; taruh(t+i*.085, .045*np.sign(np.sin(2*np.pi*hz(m+(i*5) % 4)*x))*np.exp(-x*50), -.3 if m < 70 else .3)
k = .375                                     # setengah ketukan; 80 ketukan per menit
melodi = [(0, 69), (1, 70), (2, 74), (4, 76), (5, 74), (6, 70), (8, 69), (10, 65), (11, 69), (12, 70), (14, 74), (16, 77), (17, 76), (18, 74), (20, 70), (21, 69), (23, 74), (24, 76), (26, 77), (27, 81),
          (29, 76), (30, 74), (32, 81), (33, 77), (34, 76), (35, 74), (36, 70), (37, 69), (38, 74)]
for a, m in melodi: petik(a*k, m, .5, .2*np.sin(a))
for a, m in [(0, 50), (4, 57), (8, 53), (12, 50), (16, 46), (20, 50), (24, 45), (28, 50), (32, 53), (36, 50), (38, 38)]: petik(a*k, m, .55, -.15, 2.6); panjang(a*k, m+12, 1.9 if a < 38 else 1)
genta(10.5)
bicara(1.35, 66, 16); bicara(4.8, 76, 16); bicara(8.05, 66, 14); bicara(11.7, 76, 10)
S = np.stack([L, K], 1); g = np.zeros_like(S)
for d, a in ((.13, .22), (.21, .16), (.34, .11)): q = int(d*SR); g[q:] += a*S[:-q, ::-1]        # gema ruang
S = (S+g)[:N]; S *= np.minimum(1, np.minimum(np.arange(N)/800, (N-np.arange(N))/(SR*.7)))[:, None]; S = np.tanh(S/np.abs(S).max()*1.1)*.8
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S*32767).astype("<i2").tobytes()); w.close()
