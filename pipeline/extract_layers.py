"""Ekstrak layer 2.5D (cutout karakter + plate latar) dari master reference.
Master TIDAK diubah; output ditulis ke folder versi. Jalankan lokal (rembg, open-source)."""
import sys, os
from PIL import Image, ImageFilter
from rembg import remove, new_session

A, OUT = sys.argv[1], sys.argv[2]   # folder assets/, folder output versi
os.makedirs(OUT, exist_ok=True)
sess = new_session("isnet-general-use")

# nama: (file master, box crop full-res (x0,y0,x1,y1), perlu cutout?)
CROPS = {
  "baim_hero":   ("baim_v2.png", (277, 0, 742, 839), True),
  "lulu_hero":   ("lulu.png",    (277, 37, 742, 839), True),
  "zayn_hero":   ("zayn.png",    (292, 0, 742, 824), True),
  "baim_front":  ("baim_v2.png", (30, 850, 192, 1232), True),
  "baim_side":   ("baim_v2.png", (540, 850, 700, 1232), True),
  "lulu_front":  ("lulu.png",    (30, 855, 205, 1235), True),
  "zayn_front":  ("zayn.png",    (18, 845, 190, 1245), True),
  "baim_thumb":  ("episode_01_thumbnail.png", (150, 345, 560, 790), True),
  "zayn_thumb":  ("episode_01_thumbnail.png", (840, 200, 1150, 941), True),
  "nenek":       ("episode_01_thumbnail.png", (1240, 300, 1660, 625), True),
  "goat":        ("episode_01_thumbnail.png", (1160, 560, 1480, 941), True),
  "baim_face_penasaran": ("baim_v2.png", (754, 292, 962, 502), False),
  "plate_yard":  ("episode_01_thumbnail.png", (1175, 330, 1672, 941), False),
}
ONLY = set(sys.argv[3:])
for name, (src, box, cut) in CROPS.items():
    if ONLY and name not in ONLY: continue
    im = Image.open(os.path.join(A, src)).convert("RGB").crop(box)
    if cut:
        im = remove(im, session=sess, alpha_matting=True,
                    alpha_matting_foreground_threshold=240,
                    alpha_matting_background_threshold=15)
        bb = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
        if bb: im = im.crop(bb)
    im.save(os.path.join(OUT, f"{name}.png"))
    print(name, im.size)
