"""Musik dan efek suara yang disintesis, tanpa berkas contoh suara. Panggil mulai(detik), susun nada, lalu simpan(path).
   Nada memakai nomor MIDI (60 = C4, 69 = A4); t = detik, sama dengan detik kejadian di gambar."""
import wave
import numpy as np
SR = 44100
def mulai(detik, ketukan=90):
    """ketukan per menit; k = lama setengah ketukan."""
    global N, L, K, rng, k; N = int(SR*detik); L, K, rng, k = np.zeros(N+SR*6), np.zeros(N+SR*6), np.random.default_rng(7), 30/ketukan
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
def lagu(t0, nada, v=.45): [petik(t0+a*k, m, v, .25*np.sin(a*1.7+t0)) for a, m in nada]
def alas(t0, nada, d, v=.5): [(petik(t0+i*d, m, v, -.15, 2.8), panjang(t0+i*d, m+12, d+.6), panjang(t0+i*d, m+19, d+.6, .026)) for i, m in enumerate(nada)]
def ping(t, v=.16): [taruh(t+a, v*np.sin(2*np.pi*f*x)*np.exp(-x*9)) for x in (np.arange(int(SR*.6))/SR,) for a, f in ((0, 1175), (.11, 1568))]
def getar(t, n=2, v=.16):
    """Dengung ponsel di meja, tanda teror."""
    for i in range(n): x = np.arange(int(SR*.2))/SR; taruh(t+i*.3, v*np.tanh(3*np.sin(2*np.pi*155*x)*(.6+.4*np.sin(2*np.pi*28*x)))*np.minimum(1, np.minimum(x, .2-x)*60))
def sekop(t, v=.2): desis(t, .28, 900, 5200, v, .01); drum(t, v*1.3, 85, .25)
def hitung(a, b, n, m0, m1, v=.07):
    for i in range(n): x = np.arange(int(SR*.05))/SR; taruh(a+(b-a)*i/n, v*np.sin(2*np.pi*hz(m0+(m1-m0)*i/n)*x)*np.exp(-x*70))
def simpan(path):
    """Campur, beri gema, ratakan volume, tulis WAV stereo."""
    S = np.stack([L, K], 1); g = np.zeros_like(S)
    for d, a in ((.13, .22), (.21, .16), (.34, .11)): q = int(d*SR); g[q:] += a*S[:-q, ::-1]
    S = (S+g)[:N]; S *= np.minimum(1, np.minimum(np.arange(N)/800, (N-np.arange(N))/(SR*.5)))[:, None]; S = np.tanh(S/max(1e-9, np.percentile(np.abs(S), 99.9))*.95)*.82
    with wave.open(str(path), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S*32767).astype("<i2").tobytes())
