"""Renderer 2.5D BB-S01E01 (open-source: Pillow + NumPy + FFmpeg).
Teknik: cutout dari master reference, parallax, gerak kamera, idle/breathing, talk-bounce
mengikuti amplitudo dialog, depth-of-field latar. Output klip bisu 1080x1920 30fps (versi)."""
import sys, os, math, json, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageOps

LAY, AUD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ONLY = set(sys.argv[4:])
W, H, FPS = 1080, 1920, 30
os.makedirs(OUT, exist_ok=True)
L = lambda n: Image.open(f"{LAY}/{n}.png").convert("RGBA")

def ease(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def lerp(a, b, x): return a+(b-a)*x

# ---------- latar 9:16 dari plate ----------
def make_bg(mirror=False, blur=5, scale=1.25):
    p = L("plate_yard").convert("RGB")
    BW, BH = int(W*scale), int(H*scale)
    ph = int(p.height*BW/p.width); body = p.resize((BW, ph), Image.LANCZOS)
    top = BH-ph
    # isian atas: tekstur dinding kayu kiri-atas plate (tanpa karakter), diregangkan & diblur
    wood = p.crop((0, int(p.height*0.38), int(p.width*0.1), int(p.height*0.6))).resize((BW, top+200), Image.BICUBIC)
    wood = wood.filter(ImageFilter.GaussianBlur(35))
    bg = Image.new("RGB", (BW, BH)); bg.paste(wood, (0, 0))
    mask = Image.linear_gradient("L").resize((BW, 220))   # gradasi menyatu ke plate
    bg.paste(body, (0, top)); bg.paste(wood.crop((0, top-20, BW, top+200)), (0, top-20), ImageOps.invert(mask))
    if mirror: bg = ImageOps.mirror(bg)
    return bg.filter(ImageFilter.GaussianBlur(blur)).convert("RGBA")

def prep(name, height, mirror=False):
    im = L(name)
    if mirror: im = ImageOps.mirror(im)
    w = int(im.width*height/im.height)
    im = im.resize((w, height), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2)); rgb.putalpha(im.getchannel("A"))
    return rgb

def envelope(sid):
    if not sid: return lambda t: 0.0
    x, sr = sf.read(f"{AUD}/dialog/{sid}.wav"); hop = sr//FPS
    e = np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0, len(x), hop)]); e = e/(e.max()+1e-9)
    return lambda t: float(e[int(t*FPS)]) if 0 <= t*FPS < len(e) else 0.0

# ---------- grade & vignette ----------
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1-0.38*(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.7))**2)).clip(0.55, 1)[..., None].astype(np.float32)
WARM = np.array([1.04, 1.0, 0.93], np.float32)
def grade(img):
    a = np.asarray(img.convert("RGB"), np.float32)*VIG*WARM
    return np.clip(a, 0, 255).astype(np.uint8)

NOTE_FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 90)
def notes(canvas, t, x0, y0, n=4):
    d = ImageDraw.Draw(canvas)
    for i in range(n):
        ph = (t*0.45+i/n) % 1
        x = x0+math.sin((t+i)*2.2)*60+i*40-60; y = y0-ph*500
        a = int(255*math.sin(math.pi*ph))
        d.text((x, y), "♪" if i % 2 else "♫", font=NOTE_FONT, fill=(255, 105, 180, a), stroke_width=4, stroke_fill=(255, 255, 255, a))

def place(canvas, im, cx, cy, s=1.0, sy=1.0, rot=0.0, anchor="bottom", zoom=1.0, cam=(W/2, H/2), par=1.0):
    z = 1+(zoom-1)*par
    w, h = max(1, int(im.width*s*z)), max(1, int(im.height*s*sy*z))
    t = im.resize((w, h), Image.BILINEAR)
    if rot: t = t.rotate(rot, Image.BICUBIC, expand=True)
    sx_ = W/2+(cx-cam[0]*par-(W/2)*(1-par))*z; sy_ = H/2+(cy-cam[1]*par-(H/2)*(1-par))*z
    if anchor == "bottom": pos = (int(sx_-t.width/2), int(sy_-t.height))
    else: pos = (int(sx_-t.width/2), int(sy_-t.height/2))
    canvas.alpha_composite(t, dest=(0, 0), source=(0, 0)) if False else None
    layer = Image.new("RGBA", canvas.size); layer.paste(t, pos, t); canvas.alpha_composite(layer)

def shadow(canvas, cx, cy, w, alpha=110):
    sh = Image.new("RGBA", (int(w), int(w*0.22)))
    ImageDraw.Draw(sh).ellipse((0, 0, sh.width-1, sh.height-1), fill=(20, 12, 5, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); layer = Image.new("RGBA", canvas.size)
    layer.paste(sh, (int(cx-sh.width/2), int(cy-sh.height/2)), sh); canvas.alpha_composite(layer)

def bg_draw(canvas, bg, zoom, cam):
    BW, BH = bg.size; vw, vh = W/zoom, H/zoom
    cx = min(max(cam[0]+(BW-W)/2, vw/2), BW-vw/2); cy = min(max(cam[1]+(BH-H)/2, vh/2), BH-vh/2)
    crop = bg.crop((int(cx-vw/2), int(cy-vh/2), int(cx+vw/2), int(cy+vh/2))).resize((W, H), Image.BILINEAR)
    canvas.paste(crop, (0, 0))

# ---------- definisi shot ----------
def shot_S01():
    bg = make_bg(mirror=True); baim = prep("baim_thumb", 820); E = envelope("S01"); off = 0.4
    def f(t, c):
        z = lerp(1.0, 1.07, ease(t/3)); bg_draw(c, bg, z, (80, 160))
        e = E(t-off); br = 1+0.008*math.sin(t*2*math.pi*0.5)
        place(c, baim, 360+8*math.sin(t*1.3), 1950, sy=br+0.03*e, rot=2*e*math.sin(t*20), zoom=z, par=1.2)
    return 3.0, f
def shot_S02():
    bg = make_bg(blur=7); zayn = prep("zayn_hero", 1620); E = envelope("S02"); off = 0.8
    def f(t, c):
        k = ease(t/5); z = lerp(1.12, 1.02, k); bg_draw(c, bg, z, (0, lerp(250, 0, k)))
        e = E(t-off); br = 1+0.01*math.sin(t*2*math.pi*0.45)
        place(c, zayn, 540, lerp(2080, 2000, k), sy=br+0.035*e, rot=-1.5*k+2*e*math.sin(t*18), zoom=1.0)
    return 5.0, f
def shot_S03():
    bg = make_bg(mirror=True, blur=8); lulu = prep("lulu_hero", 1600); E = envelope("S03"); off = 0.8
    def f(t, c):
        z = lerp(1.0, 1.06, ease(t/6)); bg_draw(c, bg, z, (0, 0))
        e = E(t-off); sway = 3.2*math.sin(t*2*math.pi*0.9)
        place(c, lulu, 560, 2000, sy=1+0.03*e, rot=sway, zoom=z, par=0.4)
        notes(c, t, 860, 900)
    return 6.0, f
def shot_S04():
    bgc = make_bg(blur=14); goat = prep("goat", 1250)
    bg = make_bg(mirror=True); baim = prep("baim_thumb", 820); E = envelope("S04"); off = 3.35
    def f(t, c):
        if t < 3.0:
            z = lerp(1.0, 1.08, t/3); bg_draw(c, bgc, 1.1, (-200, 300))
            chew = math.sin(t*2*math.pi*4)
            place(c, goat, 560, 2060, sy=1+0.012*chew, rot=1.5*chew, zoom=z, par=0.6)
        else:
            tt = t-3; z = lerp(1.04, 1.0, ease(tt/3)); bg_draw(c, bg, z, (80, 160))
            e = E(t-off)
            place(c, baim, 360+14*math.sin(tt*9)*E(t-off), 1960, sy=1+0.035*e, rot=3*e*math.sin(t*22), zoom=z, par=1.2)
    return 6.0, f
def shot_S05():
    bg = make_bg(blur=4); zayn = prep("zayn_thumb", 1300); lulu = prep("lulu_front", 1050)
    E = envelope("S05"); off = 0.6
    def f(t, c):
        z = lerp(1.0, 1.04, ease(t/7)); bg_draw(c, bg, z, (-230, 260))
        hop = abs(math.sin(t*2*math.pi*1.1))
        shadow(c, 830, 1985, 360, 90)
        place(c, lulu, 830, 1995-30*hop, rot=4*math.sin(t*2*math.pi*0.55), zoom=z, par=1.1)
        notes(c, t, 860, 1000, 3)
        e = E(t-off); panic = (0.6 < t < 2.6)
        jx = (10*math.sin(t*60)) if panic else 3*math.sin(t*1.5)
        place(c, zayn, 230+jx, 2060, sy=1+0.03*e, rot=(2.5*math.sin(t*25) if panic else 0), zoom=z, par=1.3)
    return 7.0, f
def shot_S06():
    bg = make_bg(blur=3); baim = prep("baim_side", 1250); E = envelope("S06"); off = 0.5
    def f(t, c):
        k = ease(t/8); z = lerp(1.0, 1.1, k); cam = (lerp(-40, 90, k), lerp(150, 0, k))
        bg_draw(c, bg, z, cam)
        k2 = min(t/8, 1); x = lerp(170, 640, k2); y = lerp(1995, 1955, k2); s = lerp(1.0, 0.9, k2)
        step = abs(math.sin(t*2*math.pi*1.3)); e = E(t-off)
        shadow(c, *((W/2+(x-cam[0]-W/2)*z), (H/2+(y-cam[1]-H/2)*z)), 260*s*z, 100)
        place(c, baim, x, y-22*step*s, s=s, sy=1+0.03*e, rot=2.5*math.sin(t*2*math.pi*1.3), zoom=z, cam=(W/2+cam[0], H/2+cam[1]))
    return 8.0, f
def shot_S07():
    bg = make_bg(blur=3); baim = prep("baim_thumb", 1000); E = envelope("S07"); off = 3.0
    def f(t, c):
        if t < 2.6:
            k = ease(min(t/0.8, 1)); z = lerp(1.0, 1.3, k); bg_draw(c, bg, z, (lerp(0, 900, k), lerp(0, 1500, k)))  # offset relatif jendela kiri-atas
        else:
            tt = t-2.6; z = lerp(1.0, 1.05, ease(tt/4.4)); bg_draw(c, bg, z, (0, 0))
            e = E(t-off); turn = ease(min(tt/0.4, 1))
            place(c, baim, lerp(300, 440, turn), 1960, sy=1+0.035*e, rot=lerp(-6, 0, turn)+2*e*math.sin(t*20), zoom=z, par=1.2)
    return 7.0, f
def shot_S08():
    face = L("baim_face_penasaran").convert("RGB")
    back = face.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40)).convert("RGBA")
    fg = face.resize((1040, 1050), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 80, 2)).convert("RGBA")
    m = Image.new("L", fg.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fg.width-1, fg.height-1), 60, fill=255)
    fg.putalpha(m.filter(ImageFilter.GaussianBlur(6)))
    def f(t, c):
        z = lerp(1.0, 1.06, ease(min(t/1.2, 1)))  # dorong lalu freeze
        c.paste(back, (0, 0)); place(c, fg, W/2, H/2-120, s=z, anchor="center")
    return 3.0, f

SHOTS = dict(S01=shot_S01, S02=shot_S02, S03=shot_S03, S04=shot_S04, S05=shot_S05, S06=shot_S06, S07=shot_S07, S08=shot_S08)
for sid, mk in SHOTS.items():
    if ONLY and sid not in ONLY: continue
    dur, fn = mk(); n = int(round(dur*FPS)); path = f"{OUT}/{sid}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(n):
        c = Image.new("RGBA", (W, H), (0, 0, 0, 255)); fn(i/FPS, c); p.stdin.write(grade(c).tobytes())
    p.stdin.close(); p.wait(); print(sid, n, "frames ->", path, flush=True)
