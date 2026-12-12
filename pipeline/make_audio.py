"""Audio BB-S01E01 v1: dialog (Piper TTS lokal, open-source) + SFX & musik prosedural original.
Semua dibuat lokal; tidak ada kloning suara anak asli; tidak ada musik berhak cipta."""
import sys, os, subprocess, json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

MODEL, OUT = sys.argv[1], sys.argv[2]   # path .onnx Piper, folder output
SR = 48000
os.makedirs(f"{OUT}/dialog", exist_ok=True); os.makedirs(f"{OUT}/sfx", exist_ok=True)
rng = np.random.default_rng(1)

# ---------- dialog ----------
VOICE = {  # pitch ratio (rubberband), length_scale Piper, efek ekstra
  "Baim":  dict(pitch=1.42, length=0.95, extra=""),
  "Zayn":  dict(pitch=1.18, length=0.85, extra=""),
  "Lulu":  dict(pitch=1.04, length=1.9,  extra=",vibrato=f=5.5:d=0.35"),
  "Nenek": dict(pitch=0.90, length=1.0,  extra=""),
}
LINES = [
  ("S01", "Baim", "Kok jemput Baim pakai kambing?"),
  ("S02", "Zayn", "Ini mobil sultan!"),
  ("S03", "Lulu", "Selamat datang, Baim!"),
  ("S04", "Baim", "Abang! Mobilnya dimakan!"),
  ("S05", "Zayn", "Yaaah! Mobil aku!"),
  ("S06", "Baim", "Udah, Baim jalan aja."),
  ("S06n", "Nenek", "Ha ha ha ha!"),
  ("S07", "Baim", "Ini siapa lagi?"),
]
meta = {}
for sid, who, text in LINES:
    v = VOICE[who]; raw = f"{OUT}/dialog/{sid}_raw.wav"; dst = f"{OUT}/dialog/{sid}.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", MODEL, "-c", MODEL + ".json",
                    "--length-scale", str(v["length"]), "-f", raw], input=text.encode(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    af = f"aresample={SR},rubberband=pitch={v['pitch']}:formant=shifted," \
         "highpass=f=90,acompressor=threshold=-18dB:ratio=3,silenceremove=start_periods=1:start_threshold=-45dB," \
         f"areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse{v['extra']},loudnorm=I=-16:TP=-1.5"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ac", "1", "-ar", str(SR), dst], check=True)
    os.remove(raw)
    d = sf.info(dst).duration
    meta[sid] = dict(who=who, text=text, file=f"dialog/{sid}.wav", dur=round(d, 3))
    print(sid, who, round(d, 2), "s")

# ---------- helpers ----------
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)
def env_adsr(n, a=0.01, r=0.1):
    e = np.ones(n); na, nr = int(a*SR), int(r*SR)
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def save(name, x, peak=0.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak; sf.write(f"{OUT}/sfx/{name}.wav", x.astype(np.float32), SR)

# ---------- SFX ----------
def bleat(dur=1.1, f0=330):
    t = np.arange(int(dur*SR))/SR
    f = f0*(1+0.06*np.sin(2*np.pi*7*t))*(1-0.15*t/dur)
    ph = 2*np.pi*np.cumsum(f)/SR
    x = sum(np.sin(k*ph)/k for k in range(1, 12))
    x *= 0.6+0.4*np.sin(2*np.pi*24*t)           # getaran khas "mbeek"
    x = bp(x, 500, 2600) + 0.3*bp(x, 200, 600)
    return x*env_adsr(len(t), 0.05, 0.3)
save("goat_bleat", bleat())
chew = np.zeros(int(3.0*SR))
for k in range(12):
    s = int((0.1+k*0.24+rng.uniform(-0.02, 0.02))*SR); n = int(0.09*SR)
    chew[s:s+n] += bp(rng.standard_normal(n), 300, 2500)*np.hanning(n)
save("goat_chew", chew, 0.5)
def crow():
    segs = [(0.18, 700, 900), (0.18, 900, 1000), (0.22, 1000, 950), (1.0, 1100, 650)]
    out = []
    for dur, a, b in segs:
        t = np.arange(int(dur*SR))/SR; f = np.linspace(a, b, len(t))*(1+0.02*np.sin(2*np.pi*30*t))
        ph = 2*np.pi*np.cumsum(f)/SR
        x = sum(np.sin(k*ph)*(0.7**k) for k in range(1, 8))*(1+0.3*rng.standard_normal(len(t))*0.2)
        out += [x*env_adsr(len(t), 0.02, 0.06), np.zeros(int(0.03*SR))]
    return bp(np.concatenate(out), 400, 4500)
save("rooster_crow", crow())
t = np.arange(int(0.35*SR))/SR
save("whoosh", bp(rng.standard_normal(len(t)), 300, 3000)*np.sin(np.pi*t/t[-1])**2, 0.5)
t = np.arange(int(0.6*SR))/SR
save("sting", sum(np.sin(2*np.pi*f*t)*np.exp(-4*t) for f in (523.25, 659.25, 783.99, 1046.5)), 0.6)

# ---------- ambience 45 s ----------
L = 46.0; N = int(L*SR)
amb = lp(rng.standard_normal(N), 400)*0.25
for _ in range(40):  # kicau burung
    s = int(rng.uniform(0, L-0.5)*SR); n = int(rng.uniform(0.08, 0.18)*SR); tt = np.arange(n)/SR
    f = rng.uniform(2500, 4500)+rng.uniform(-1500, 1500)*tt/tt[-1]
    amb[s:s+n] += 0.15*np.sin(2*np.pi*np.cumsum(f)/SR)*np.hanning(n)
sf.write(f"{OUT}/ambience.wav", (amb/np.max(np.abs(amb))*0.3).astype(np.float32), SR)

# ---------- musik komedi original (ukulele Karplus-Strong) ----------
BPM = 112; beat = 60/BPM
def pluck(freq, dur, bright=0.5):
    n = int(dur*SR); p = max(2, int(SR/freq)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.996*0.5*(buf[i % p]+buf[(i+1) % p])
    return lp(out, 2500+3000*bright)
note = lambda m: 440*2**((m-69)/12)
CH = {"C": [60, 64, 67, 72], "G": [55, 59, 62, 67], "Am": [57, 60, 64, 69], "F": [53, 57, 60, 65]}
prog = ["C", "G", "Am", "F"]
mus = np.zeros(N+SR*2)
cache = {}
def P(m, d, b=0.5):
    k = (m, round(d, 2), b)
    if k not in cache: cache[k] = pluck(note(m), d, b)
    return cache[k]
mel_scale = [72, 74, 76, 79, 81, 84]
bar = 0; tpos = 0.0
while tpos < L:
    ch = CH[prog[bar % 4]]
    for b8 in range(8):  # strum 8-an: pola D . D U . U D U
        if b8 in (0, 2, 3, 5, 6, 7):
            s = int((tpos+b8*beat/2)*SR)
            for j, m in enumerate(ch):
                x = P(m, 0.6, 0.4)*0.18; o = s+int(j*0.008*SR); mus[o:o+len(x)] += x
    s = int(tpos*SR); x = P(ch[0]-24, 1.2, 0.2)*0.5; mus[s:s+len(x)] += x       # bass
    s = int((tpos+2*beat)*SR); x = P(ch[0]-17, 1.0, 0.2)*0.4; mus[s:s+len(x)] += x
    for b4 in range(4):  # melodi peluit-ukulele
        if rng.random() < 0.7:
            m = mel_scale[rng.integers(0, len(mel_scale))]; s = int((tpos+b4*beat)*SR)
            x = P(m, 0.5, 0.8)*0.22; mus[s:s+len(x)] += x
    for b8 in range(8):  # shaker
        s = int((tpos+b8*beat/2)*SR); n = int(0.05*SR)
        mus[s:s+n] += bp(rng.standard_normal(n), 5000, 12000)*np.hanning(n)*(0.05 if b8 % 2 else 0.03)
    tpos += 4*beat; bar += 1
mus = mus[:N]
fade = int(1.5*SR); mus[-fade:] *= np.linspace(1, 0, fade)
sf.write(f"{OUT}/music.wav", (mus/np.max(np.abs(mus))*0.7).astype(np.float32), SR)
json.dump(meta, open(f"{OUT}/dialog/dialog.json", "w"), indent=1, ensure_ascii=False)
print("ok")
