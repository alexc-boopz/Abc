import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run

# Part 32: Mochi's secret diary. FORMAT: Mochi's POV. Ending: wholesome, then Mochi denies everything (nobody "wins").
HAND = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
PAPER = (252, 244, 222)
LINE = (170, 200, 235)
PEN = (40, 50, 110)
LAV = ((220, 200, 255), (150, 120, 220))
PEACH = ((255, 220, 190), (240, 150, 140))
MINT = ((200, 245, 225), (90, 180, 170))
NIGHT = ((40, 50, 110), (12, 14, 40))
ROSE = ((255, 200, 215), (210, 90, 140))
HOODIE = (255, 110, 60)


def page(day, lines, w=840, size=50, tilt=0, scrawl=None):
    """A diary page in Mochi's handwriting. scrawl: optional big red last line."""
    f = ImageFont.truetype(HAND, size)
    fh = ImageFont.truetype(HAND, 44)
    rows = []
    for ln in lines:
        words, cur = ln.split(" "), ""
        for wd in words:
            test = (cur + " " + wd).strip()
            if f.getbbox(test)[2] > w - 110 and cur:
                rows.append(cur)
                cur = wd
            else:
                cur = test
        rows.append(cur)
    lh = int(size * 1.45)
    hgt = 130 + lh * len(rows) + (110 if scrawl else 0) + 40
    img = Image.new("RGBA", (w + 16, hgt + 16), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([12, 14, w + 15, hgt + 15], 14, fill=(0, 0, 0, 120))
    dr.rounded_rectangle([0, 0, w, hgt], 14, fill=PAPER, outline=INK, width=6)
    dr.line([(70, 6), (70, hgt - 6)], fill=(240, 120, 130), width=4)
    for k in range(len(rows) + (2 if scrawl else 0)):
        y = 130 + lh * (k + 1) - 10
        if y < hgt - 20:
            dr.line([(10, y), (w - 10, y)], fill=LINE, width=3)
    dr.text((95, 40), day, font=fh, fill=(200, 60, 80))
    # little paw signature
    px, py = w - 70, 62
    dr.ellipse([px - 22, py - 12, px + 22, py + 22], fill=(235, 160, 90))
    for dx, dy in ((-24, -26), (-8, -36), (8, -36), (24, -26)):
        dr.ellipse([px + dx - 9, py + dy - 9, px + dx + 9, py + dy + 9], fill=(235, 160, 90))
    y = 130
    for r_ in rows:
        dr.text((95, y + lh - size - 18), r_, font=f, fill=PEN)
        y += lh
    if scrawl:
        fs = ImageFont.truetype(HAND, size + 18)
        dr.text((95, y + 20), scrawl, font=fs, fill=(210, 40, 60))
    return img.rotate(tilt, Image.BICUBIC, expand=True) if tilt else img


def P_(img, t, xy=(SX, 470), pop=True):
    return dict(img=img, t=t, xy=xy, pop=pop)


# ---------------------------------------------------------------- props
def diary(d, cx, cy, s=1.0, ang=0.0, open_=False):
    P = lambda x, y: (cx + (x * math.cos(ang) - y * math.sin(ang)) * s, cy + (x * math.sin(ang) + y * math.cos(ang)) * s)
    if open_:
        for sx in (-1, 1):
            d.poly([P(0, -150), P(sx * 260, -170), P(sx * 260, 150), P(0, 170)], fill=PAPER, width=6)
            for k in range(5):
                d.line([P(sx * 30, -90 + k * 50), P(sx * 230, -105 + k * 50)], fill=LINE, width=3)
        return
    d.poly([P(-180, -240), P(180, -240), P(180, 240), P(-180, 240)], fill=(150, 80, 170), width=7)
    d.poly([P(-180, -240), P(-140, -240), P(-140, 240), P(-180, 240)], fill=(110, 50, 130), width=5)
    d.poly([P(-80, -90), P(120, -90), P(120, 30), P(-80, 30)], fill=PAPER, width=5)
    d.text(P(20, -50), "DIARY", int(52 * s), (150, 80, 170), font=ANTON)
    d.text(P(20, 0), "keep out", int(26 * s), INK, font=HAND)
    def circ(x, y, r, **kw):
        px, py = P(x, y)
        d.ell((px - r * s, py - r * s, px + r * s, py + r * s), **kw)
    circ(170, 20, 40, fill=Y, width=5)  # lock
    for dx, dy in ((-30, 140), (0, 125), (30, 140)):
        circ(dx + 20, dy, 14, fill=(235, 160, 90), outline=None, width=0)
    circ(20, 178, 28, fill=(235, 160, 90), outline=None, width=0)


def pencil(d, x0, y0, x1, y1):
    d.line([(x0, y0), (x1, y1)], fill=INK, width=34)
    d.line([(x0, y0), (x1, y1)], fill=Y, width=24)
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    tip = (x1 + ux * 50, y1 + uy * 50)
    d.poly([(x1 - uy * 15, y1 + ux * 15), (x1 + uy * 15, y1 - ux * 15), tip], fill=(240, 200, 150), width=4)
    d.line([(x0 - ux * 30, y0 - uy * 30), (x0, y0)], fill=(255, 140, 170), width=26)


def stamp(d, cx, cy, text, ang=0):
    d.text((cx, cy), text, 70, (220, 30, 50), font=ANTON)


def pigeon(d, cx, cy, s=1.0, flip=False):
    m = -1 if flip else 1
    P = lambda x, y: (cx + m * x * s, cy + y * s)
    d.ell((*P(-110, -60), *P(110, 80)) if not flip else (*P(110, -60), *P(-110, 80)), fill=(150, 155, 170), width=6)
    hx = (P(40, -150), P(150, -40))
    d.ell((min(hx[0][0], hx[1][0]), hx[0][1], max(hx[0][0], hx[1][0]), hx[1][1]), fill=(150, 155, 170), width=6)
    d.poly([P(145, -100), P(200, -88), P(145, -76)], fill=Y, width=4)
    e = (P(90, -118), P(112, -96))
    d.ell((min(e[0][0], e[1][0]), e[0][1], max(e[0][0], e[1][0]), e[1][1]), fill=INK, width=0, outline=None)
    d.line([P(-30, 80), P(-40, 140)], fill=(255, 140, 120), width=8)
    d.line([P(30, 80), P(40, 140)], fill=(255, 140, 120), width=8)


def tag(d, cx, cy, txt):
    d.poly([(cx - 120, cy - 50), (cx + 90, cy - 50), (cx + 140, cy), (cx + 90, cy + 50), (cx - 120, cy + 50)], fill=Y, width=6)
    d.ell((cx + 70, cy - 12, cx + 94, cy + 12), fill=WH, width=4)
    d.text((cx - 20, cy), txt, 54, INK, font=ANTON)


def tuft(d, x, y, r=40):
    rnd = random.Random(int(x + y))
    for _ in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        q = r * rnd.uniform(0.5, 0.8)
        px, py = x + r * 0.6 * math.cos(a), y + r * 0.6 * math.sin(a)
        d.ell((px - q, py - q, px + q, py + q), fill=CAT, width=4)
    d.ell((x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7), fill=CAT, width=0, outline=None)


def phone_fall(d, cx, cy, ang):
    P = lambda x, y: (cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang))
    d.poly([P(-70, -130), P(70, -130), P(70, 130), P(-70, 130)], fill=(30, 30, 40), width=6)
    d.poly([P(-55, -110), P(55, -110), P(55, 105), P(-55, 105)], fill=(90, 170, 255), width=0, outline=None)
    for k in range(3):
        d.arc((cx - 140 - k * 30, cy - 200 - k * 30, cx + 140 + k * 30, cy + 200 + k * 30), 250, 290, width=5)


def ramen(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-110, -80), P(110, -80), P(80, 120), P(-80, 120)], fill=WH, width=6)
    d.rect((*P(-95, -20), *P(95, 40)), fill=R, width=0, outline=None)
    d.text(P(0, 10), "RAMEN 25c", int(30 * s), WH, font=ANTON)
    d.ell((*P(-110, -100), *P(110, -60)), fill=(240, 200, 120), width=6)
    for k in range(3):
        d.arc((*P(-60 + k * 40, -200), *P(-20 + k * 40, -110)), 100, 260, fill=WH, width=5)


def wrapped_mochi(img, cx, cy, s=1.0):
    cat(img, cx, cy, s, "happy")
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-200, 20), P(200, 20), P(220, 250), P(-220, 250)], fill=HOODIE, width=7)
    d.poly([P(-200, 20), P(-60, 60), P(60, 60), P(200, 20), P(180, 0), P(-180, 0)], fill=(220, 80, 40), width=6)
    d.line([P(-40, 60), P(-50, 170)], width=6)
    d.line([P(40, 60), P(50, 170)], width=6)


def toilet(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-70, -330), *P(170, -150)), fill=WH, width=6, r=10)
    d.ell((*P(-170, -160), *P(170, 20)), fill=WH, width=6)
    d.ell((*P(-130, -130), *P(130, -10)), fill=(150, 210, 255), width=5)
    d.poly([P(-130, 0), P(130, 0), P(90, 160), P(-90, 160)], fill=WH, width=6)


def stars(d, seed=3, n=40):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(20, 1060), rnd.uniform(20, 900)
        r = rnd.uniform(3, 8)
        d.ell((x - r, y - r, x + r, y + r), fill=(255, 250, 220), width=0, outline=None)


def tear(d, x, y, s=1.0):
    d.poly([(x, y - 40 * s), (x + 22 * s, y), (x, y + 24 * s), (x - 22 * s, y)], fill=(120, 200, 255), width=4)


def floor(d, col=(200, 160, 120)):
    d.rect((0, 1500, 1080, 1920), fill=col, width=0, outline=None)
    for k in range(0, 1080, 180):
        d.line([(k, 1500), (k - 120, 1920)], fill=tuple(c - 30 for c in col), width=4)


# ---------------------------------------------------------------- scene props
def p_hook(img):
    d = D(img)
    floor(d, (190, 150, 210))
    diary(d, 330, 1270, 0.9, ang=-0.15)
    pencil(d, 900, 1000, 700, 1180)


def p_mon(img):
    d = D(img)
    floor(d)
    for (x, y) in ((140, 1020), (900, 900), (80, 1350)):
        d.text((x, y), "z", 70, WH, font=ANTON, stroke=4)


def p_tue(img):
    d = D(img)
    floor(d, (170, 200, 190))
    tuft(d, 300, 1200, 70)
    tag(d, 330, 1080, "$40")
    d.text((300, 1360), "SOLD: 0", 64, R, font=ANTON, stroke=5)


def p_wed(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(150, 150, 160), width=0, outline=None)
    d.line([(0, 1300), (1080, 1300)], width=8)
    pigeon(d, 760, 1210, 1.1, flip=False)
    for k in range(3):
        d.line([(560 - k * 60, 1180 + k * 30), (620 - k * 60, 1180 + k * 30)], width=6)


def p_thu(img):
    d = D(img)
    d.rect((0, 1220, 1080, 1290), fill=(150, 100, 70), width=6)
    phone_fall(d, 700, 1450, 0.6)


def p_fri(img):
    d = D(img)
    floor(d, (230, 180, 140))
    ramen(d, 250, 1300, 1.0)
    tuna(img, 760, 1420, 0.9)
    D(img).text((760, 1290), "the GOOD one", 34, INK, font=HAND)


def p_sat(img):
    d = D(img)
    stars(d)
    d.ell((760, 180, 900, 320), fill=(255, 250, 220), width=0, outline=None)
    floor(d, (50, 50, 90))


def p_sun(img):
    d = D(img)
    floor(d, (230, 170, 170))


def p_read(img):
    d = D(img)
    floor(d, (220, 180, 200))


def p_deny(img):
    d = D(img)
    floor(d, (170, 210, 255))
    for k in range(4):
        d.line([(520 - k * 40, 1080 + k * 50), (420 - k * 40, 1140 + k * 50)], width=7)


def p_end(img):
    d = D(img)
    pigeon(d, 760, 1330, 0.95, flip=True)
    d.text((760, 1110), "?!", 80, Y, font=ANTON, stroke=6)


# ---------------------------------------------------------------- scenes
S0 = scene(LAV, 3.0, ht=(255, 255, 255, 30), props=p_hook,
           front=lambda img: cat(img, 640, 1300, 0.62, "smug", acc=("glasses",)),
           items=[XS("POV:", WH, 120, 0.05, (230, 250), ang=-6, wob=3),
                  TS([("you're the CAT", WH), ("and you keep", Y), ("a DIARY", (255, 120, 200))], 112, 0.2, 560),
                  XS("TOP SECRET", R, 90, 1.1, (465, 900), ang=-8, wob=5)],
           fx=dict(zoom=(1.12, 1.0), speed=dict(cx=540, cy=1200, color=(255, 255, 255, 110), inner=360)))

scenes = [
    S0,
    # Monday: cat-height view, the human is a giant
    scene(PEACH, 3.6, props=p_mon,
          kenji_=dict(cx=640, cy=1080, s=1.0, expr="neutral"),
          items=[P_(page("MONDAY", ["The human woke up at 2PM.", "He called it a \"grindset.\""], tilt=2), 0.1, (SX, 330))]),
    scene(MINT, 3.6, props=p_tue,
          front=lambda img: cat(img, 720, 1330, 0.45, "stare"),
          items=[P_(page("TUESDAY", ["He tried to sell my fur.", "$40?! I am worth $41. Minimum."], tilt=-2), 0.1, (SX, 330))]),
    scene(((210, 225, 245), (140, 160, 200)), 3.6, props=p_wed,
          kenji_=dict(cx=260, cy=1180, s=0.55, expr="intense"),
          items=[P_(page("WEDNESDAY", ["He explained crypto to the", "pigeon for 2 hours."], tilt=1), 0.1, (SX, 310)),
                 XS("the pigeon left.", WH, 74, 1.9, (465, 720), ang=-3, wob=3)]),
    scene(((255, 235, 180), (255, 170, 90)), 3.4, props=p_thu,
          front=lambda img: cat(img, 420, 1100, 0.45, "smug"),
          items=[P_(page("THURSDAY", ["I pushed his phone off", "the table. Slowly."], tilt=-1), 0.1, (SX, 290)),
                 XS("\"MOCHI!!!\"", R, 110, 1.6, (520, 680), ang=4, wob=6)],
          fx=dict(shake=(1.6, 2.1, 12))),
    scene(PEACH, 3.8, props=p_fri,
          items=[P_(page("FRIDAY", ["He ate the 25 cent ramen.", "He gave ME the good tuna."], tilt=2), 0.1, (SX, 300)),
                 XS("...noted.", (150, 80, 170), 96, 2.2, (465, 680), ang=-4, wob=2)]),
    scene(NIGHT, 4.0, props=p_sat,
          kenji_=dict(cx=290, cy=1250, s=0.5, expr="shock", outfit="suit"),
          front=lambda img: wrapped_mochi(img, 660, 1310, 0.5),
          items=[P_(page("SATURDAY, 3 AM", ["It was cold. He put his only", "hoodie on me. Then shivered", "all night. Idiot."], tilt=-1), 0.2, (SX, 330))],
          fx=dict(zoom=(1.0, 1.08))),
    scene(((255, 90, 90), (120, 10, 40)), 3.0, ht=(255, 255, 255, 25), props=p_sun,
          kenji_=dict(cx=465, cy=1050, s=0.75, expr="shock"),
          front=lambda img: diary(D(img), 660, 1500, 0.55, ang=0.2),
          items=[XS("SUNDAY:", WH, 100, 0.05, (300, 230), ang=-5, wob=2),
                 TS([("HE FOUND", Y), ("THE DIARY.", WH)], 120, 0.5, 450)],
          fx=dict(shake=(0.5, 1.2, 18), zoom=(1.15, 1.0))),
    scene(ROSE, 4.2, props=p_read,
          front=lambda img: (kenji(img, 300, 1300, 0.55, "shock"), tear(D(img), 210, 1240), tear(D(img), 390, 1290, 0.8),
                             cat(img, 760, 1430, 0.38, "stare")),
          items=[P_(page("LAST PAGE", ["He is broke. He is loud.", "He has 0 push-ups."], tilt=0,
                         scrawl="He is MY human."), 0.15, (SX, 420))]),
    scene(((190, 230, 255), (90, 140, 230)), 3.8, props=p_deny,
          kenji_=dict(cx=280, cy=1230, s=0.5, expr="joy"),
          front=lambda img: (cat(img, 680, 1380, 0.42, "stare"), diary(D(img), 900, 1080, 0.45, ang=0.9)),
          items=[BS(["Mochi...", "you LOVE me?"], 0.1, (420, 330), 44, tail="left"),
                 XS("*swipe*", WH, 90, 1.3, (620, 700), ang=-10),
                 CS(["Mochi: I deny everything."], 2.1, 880, 40, bg=Y)],
          fx=dict(shake=(1.3, 1.7, 14))),
]


def endcard32(dur=3.8):
    return scene(((20, 40, 70), (255, 150, 60)), dur, ht=(255, 255, 255, 25), props=p_end,
                 kenji_=dict(cx=290, cy=1420, s=0.55, expr="intense"),
                 items=[TS([("PART 33:", Y), ("THE PIGEON", WH), ("REMATCH", (120, 230, 255))], 110, 0.1, 430),
                        CS(["Follow. The pigeon never forgets."], 0.9, 800, 36, bg=(120, 230, 255), fg=INK, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (240, 235, 245))], 38, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 940), pop=False)])


scenes.append(endcard32())


# ---------------------------------------------------------------- custom score: lo-fi diary beat
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=32):
    SR = 44100
    N = int(SR * end)
    mix = np.zeros(N)
    rng = np.random.default_rng(seed)
    note = lambda m: 440 * 2 ** ((m - 69) / 12)

    def add(sig, t, g=1.0):
        i = int(t * SR)
        if 0 <= i < N:
            j = min(N, i + len(sig))
            mix[i:j] += sig[: j - i] * g

    def keys(m, dur, k=3.5):
        t = np.arange(int(dur * SR)) / SR
        f = note(m)
        s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
        s *= 1 + 0.15 * np.sin(2 * np.pi * 5 * t)
        return s * np.exp(-t * k) * np.minimum(1, t / 0.01)

    def kick():
        t = np.arange(int(0.3 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(45 + 90 * np.exp(-t * 25)) / SR) * np.exp(-t * 10)

    def snare():
        t = np.arange(int(0.2 * SR)) / SR
        n = rng.standard_normal(len(t))
        n = np.convolve(n, np.ones(6) / 6, "same")
        return n * np.exp(-t * 18) * 0.7

    def hat():
        n = int(0.04 * SR)
        return np.diff(np.concatenate([[0], rng.standard_normal(n)])) * np.exp(-np.linspace(0, 8, n)) * 0.18

    def scratch(t0):
        n = int(0.45 * SR)
        tt = np.arange(n) / SR
        f = 300 + 900 * np.abs(np.sin(2 * np.pi * 3.3 * tt))
        s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + rng.standard_normal(n) * 0.25
        add(s * np.sin(np.linspace(0, np.pi, n)), t0)

    def boom():
        t = np.arange(int(1.0 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(40 + 70 * np.exp(-t * 8)) / SR) * np.exp(-t * 4)

    def pluck(t0):
        add(keys(84, 0.4, 9) * 0.25, t0)

    # vinyl crackle bed
    cr = np.zeros(N)
    idx = rng.integers(0, N, int(end * 30))
    cr[idx] = rng.uniform(-0.5, 0.5, len(idx))
    mix += cr * 0.35 + rng.standard_normal(N) * 0.006

    # lo-fi groove, 84 BPM, swung, in F (Fmaj7 Em7 Dm7 Cmaj7)
    beat = 60 / 84
    chords = [(53, 57, 60, 64), (52, 55, 59, 62), (50, 53, 57, 60), (48, 52, 55, 59)]
    t, b = 0.0, 0
    while t < tension[0] - 0.05:
        ch = chords[(b // 4) % 4]
        if b % 4 == 0:
            for i, m in enumerate(ch):
                add(keys(m + 12, beat * 3.6, 1.2) * 0.09, t + i * 0.025)
            add(keys(ch[0] - 12, beat * 3.6, 1.0) * 0.22, t)
        add(kick(), t, 0.7) if b % 2 == 0 else add(snare(), t, 0.5)
        add(hat(), t + beat * 0.62, 0.7)
        add(hat(), t, 0.4)
        if b % 2 == 1:
            add(keys(ch[(b // 2) % 4] + 24, beat * 0.6, 6) * 0.07, t + beat * 0.62)
        b += 1
        t += beat
    # SUNDAY: he found the diary -> record stop + suspense pulse
    add(boom(), tension[0], 1.0)
    for k in range(int((tension[1] - tension[0]) / 0.35)):
        add(keys(41, 0.3, 8) * 0.3, tension[0] + 0.3 + k * 0.35)
    # last page: soft solo music box melody
    mel = [72, 76, 79, 77, 76, 74, 72, 71, 72, 74, 76, 72]
    for i, m in enumerate(mel):
        add(keys(m + 12, 0.9, 3.0) * 0.16, fail + 0.2 + i * 0.32)
        if i % 4 == 0:
            add(keys(m - 12, 1.4, 1.5) * 0.15, fail + 0.2 + i * 0.32)
    # twist: needle scratch on the swipe, then the groove comes back double-time
    scratch(twist + 1.25)
    beat = 60 / 168
    t, b = twist + 1.75, 0
    while t < end - 0.3:
        ch = chords[(b // 8) % 4]
        add(kick(), t, 0.7) if b % 2 == 0 else add(snare(), t, 0.55)
        add(hat(), t + beat / 2, 0.6)
        if b % 2 == 0:
            add(keys(ch[(b // 2) % 4] + 12, beat * 1.5, 4) * 0.12, t)
            add(keys(ch[0] - 12, beat * 1.8, 2) * 0.18, t)
        b += 1
        t += beat
    # soft page-turn swishes between entries
    for s in starts[1:]:
        n = int(0.25 * SR)
        sw = np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same") * np.sin(np.linspace(0, np.pi, n))
        add(sw * 0.6, s - 0.12)
    add(boom(), 0.0, 0.8)
    for t in booms:
        add(boom(), t, 0.8)
    for t in dings:
        pluck(t)
        pluck(t + 0.12)
    fo = int(0.6 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix * 1.1)
    mix /= np.max(np.abs(mix)) + 1e-9
    pcm = (mix * 0.89 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.repeat(pcm[:, None], 2, axis=1).tobytes())


run_ep.build_audio = score

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    # tension = he found the diary (7), fail = last page (8), twist = "you love me?" (9)
    run("ep32", scenes, tension_idx=7, fail_idx=8, twist_idx=9,
        dings=[(3, 1.9), (5, 2.2), (9, 2.1)], booms=[(4, 1.6)],
        check="--check" in sys.argv)
