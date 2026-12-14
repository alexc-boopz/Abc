import sys; sys.path.insert(0, "/home/claude/video")
from safe import *
from ep33 import pigeon
OUTD = "/home/claude/video/profile"

def grad(w, h, top, bot):
    a = np.linspace(0, 1, h * K)[:, None, None]
    arr = (np.array(top) * (1 - a) + np.array(bot) * a).astype(np.uint8)
    return Image.fromarray(np.repeat(arr, w * K, axis=1), "RGB").convert("RGBA")

# ---- avatar 800x800: Mochi (crown, smug) in front of Kenji (shock); read as a circle
im = grad(800, 800, (255, 150, 90), (200, 60, 120))
halftone(im, (255, 255, 255, 30)) if False else None
d = D(im)
for k in range(14):
    a = k * math.pi / 7
    d.poly([(400, 400), (400 + 700 * math.cos(a), 400 + 700 * math.sin(a)),
            (400 + 700 * math.cos(a + 0.2), 400 + 700 * math.sin(a + 0.2))], fill=(255, 200, 120), width=0, outline=None)
kenji(im, 250, 330, 0.42, "shock")
cat(im, 500, 470, 0.95, "smug", acc=("crown",))
im.resize((800, 800), Image.LANCZOS).convert("RGB").save(f"{OUTD}/avatar.png")

# ---- banner 2560x1440; everything important inside the 1546x423 centre safe area (507..2053, 508..931)
W2, H2 = 2560, 1440
b = grad(W2, H2, (60, 30, 110), (240, 90, 120))
d = D(b)
rr = random.Random(4)
for _ in range(120):
    x, y = rr.uniform(0, W2), rr.uniform(0, H2)
    d.ell((x - 6, y - 6, x + 6, y + 6), fill=(255, 255, 255, 90), width=0, outline=None)
d.rect((0, 1000, W2, H2), fill=(40, 20, 70), width=0, outline=None)
kenji(b, 700, 520, 0.42, "joy")
cat(b, 1900, 760, 0.7, "smug", acc=("crown",))
pigeon(d, 2180, 850, 0.6, flip=True, band=False)
d.text((1280, 610), "KENJI & MOCHI", 150, WH, font=ANTON, stroke=10)
d.text((1280, 770), "a broke guy, his genius cat, and one pigeon", 54, (255, 225, 40), font=ARCH, stroke=5)
d.rect((1010, 845, 1550, 920), fill=(255, 60, 90), width=5, r=36)
d.text((1280, 882), "NEW EPISODE DAILY", 44, WH, font=ANTON)
b.resize((W2, H2), Image.LANCZOS).convert("RGB").save(f"{OUTD}/banner.jpg", quality=92)
print("ok")
