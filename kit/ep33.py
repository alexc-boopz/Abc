import sys, wave
from PIL import ImageChops
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run

# Part 33: The pigeon rematch. FORMAT: Pigeon rivalry (arcade fighting-game parody).
# Ending: the pigeon wins, 3-0, flawless; mom picks the pigeon; Kenji loses his bed.
GREY = (150, 155, 170)
GREY_SH = (115, 120, 140)
NECK = (120, 190, 170)
LEG = (255, 140, 120)
BAND = (230, 30, 50)
CYAN = (90, 240, 255)
MAG = (255, 60, 200)
BREAD = (235, 180, 100)
ARCADE = ((60, 10, 110), (10, 0, 35))
TEAL = ((40, 170, 190), (10, 40, 80))
SUNSET = ((255, 170, 80), (170, 40, 90))
HOTPINK = ((255, 90, 160), (90, 10, 70))
GOLD = ((255, 220, 90), (200, 110, 20))
RAIN = ((70, 90, 130), (20, 25, 50))


def P_(cx, cy, s, flip):
    m = -1 if flip else 1
    return lambda x, y: (cx + m * x * s, cy + y * s)


def box_(a, b):
    return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))


def pigeon(d, cx, cy, s=1.0, flip=False, band=True, one_leg=False, sleep=False, mask=False, bob=0.0):
    """Fighter pigeon. flip=True faces left. bob tilts the head forward."""
    P = P_(cx, cy, s, flip)
    # tail
    d.poly([P(-100, 0), P(-210, 40), P(-200, 80), P(-90, 60)], fill=GREY_SH, width=6)
    d.ell(box_(P(-120, -60), P(120, 90)), fill=GREY, width=6)
    # wing
    d.poly([P(-80, -10), P(60, -20), P(20, 60), P(-90, 50)], fill=GREY_SH, width=5)
    d.line([P(-60, 15), P(20, 10)], fill=(70, 70, 90), width=6)
    d.line([P(-65, 35), P(10, 32)], fill=(70, 70, 90), width=6)
    hx = 60 + bob * 60
    hy = -100 + bob * 30
    # neck shimmer
    d.ell(box_(P(20, -100), P(130, 10)), fill=NECK, width=6)
    d.ell(box_(P(hx - 60, hy - 60), P(hx + 60, hy + 55)), fill=GREY, width=6)
    d.poly([P(hx + 55, hy - 8), P(hx + 110, hy + 4), P(hx + 55, hy + 18)], fill=Y, width=4)
    ex, ey = hx + 22, hy - 15
    if sleep or mask:
        if mask:
            d.rect(box_(P(hx - 40, hy - 40), P(hx + 58, hy + 2)), fill=(240, 120, 180), width=4, r=10)
        else:
            d.line([P(ex - 14, ey), P(ex + 14, ey)], width=6)
    else:
        d.ell(box_(P(ex - 15, ey - 15), P(ex + 15, ey + 15)), fill=(255, 140, 60), width=3)
        d.ell(box_(P(ex - 6, ey - 6), P(ex + 6, ey + 6)), fill=INK, width=0, outline=None)
    if band:
        d.poly([P(hx - 58, hy - 40), P(hx + 50, hy - 48), P(hx + 52, hy - 30), P(hx - 58, hy - 20)], fill=BAND, width=4)
        d.poly([P(hx - 56, hy - 34), P(hx - 120, hy - 60), P(hx - 110, hy - 30)], fill=BAND, width=4)
        d.poly([P(hx - 56, hy - 28), P(hx - 125, hy - 10), P(hx - 100, hy + 6)], fill=BAND, width=4)
    d.line([P(20, 85), P(30, 150)], fill=LEG, width=9)
    d.line([P(10, 150), P(55, 150)], fill=LEG, width=7)
    if not one_leg:
        d.line([P(-30, 85), P(-40, 150)], fill=LEG, width=9)
        d.line([P(-60, 150), P(-15, 150)], fill=LEG, width=7)


def headband(d, cx, cy, s):
    S = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([S(-250, -170), S(250, -170), S(252, -110), S(-252, -110)], fill=BAND, width=max(4, int(7 * s)))
    d.poly([S(240, -150), S(360, -210), S(350, -130)], fill=BAND, width=max(4, int(7 * s)))
    d.poly([S(240, -130), S(370, -90), S(320, -40)], fill=BAND, width=max(4, int(7 * s)))


def fighter(img, cx, cy, s, expr):
    kenji(img, cx, cy, s, expr)
    headband(D(img), cx, cy, s)


def hp(d, kl, pl, wins_k=0, wins_p=0):
    """Fighting-game health bars at the top (inside the safe column)."""
    d.rect((30, 70, 440, 130), fill=(40, 10, 20), width=6, r=6)
    d.rect((490, 70, 900, 130), fill=(40, 10, 20), width=6, r=6)
    if kl > 0:
        d.rect((440 - 404 * kl, 76, 434, 124), fill=Y if kl > 0.3 else R, width=0, outline=None, r=4)
    if pl > 0:
        d.rect((496, 76, 496 + 404 * pl, 124), fill=Y if pl > 0.3 else R, width=0, outline=None, r=4)
    d.text((48, 162), "KENJI", 40, WH, font=ANTON, anchor="lm", stroke=4)
    d.text((882, 162), "PIGEON", 40, WH, font=ANTON, anchor="rm", stroke=4)
    for k in range(2):
        x = 400 - k * 50
        d.ell((x - 16, 146, x + 16, 178), fill=G if k < wins_k else (60, 60, 70), width=4)
        x = 530 + k * 50
        d.ell((x - 16, 146, x + 16, 178), fill=G if k < wins_p else (60, 60, 70), width=4)
    d.ell((435, 70, 495, 130), fill=(255, 255, 255), width=6)
    d.text((465, 101), "VS", 30, INK, font=ANTON)


def stage_floor(d, col, glow=CYAN):
    d.rect((0, 1560, 1080, 1920), fill=col, width=0, outline=None)
    for k in range(-6, 14):
        d.line([(540 + k * 40, 1560), (540 + k * 160, 1920)], fill=tuple(max(0, c - 40) for c in col), width=4)
    for y in (1620, 1720, 1860):
        d.line([(0, y), (1080, y)], fill=tuple(max(0, c - 40) for c in col), width=4)
    d.line([(0, 1560), (1080, 1560)], fill=glow, width=8)


def bread(d, cx, cy, s=1.0, ang=0.0):
    P = lambda x, y: (cx + (x * math.cos(ang) - y * math.sin(ang)) * s, cy + (x * math.sin(ang) + y * math.cos(ang)) * s)
    pts = [P(-60, 60), P(-60, -20)] + [P(70 * math.cos(a), -20 - 50 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)] + [P(60, -20), P(60, 60)]
    d.poly(pts, fill=(190, 120, 50), width=5)
    pts2 = [P(-44, 46), P(-44, -14)] + [P(54 * math.cos(a), -14 - 38 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)] + [P(44, -14), P(44, 46)]
    d.poly(pts2, fill=(255, 230, 170), width=0, outline=None)


def window(d, x0, y0, x1, y1, inside=(255, 230, 160)):
    d.rect((x0 - 20, y0 - 20, x1 + 20, y1 + 20), fill=(200, 120, 90), width=6)
    d.rect((x0, y0, x1, y1), fill=inside, width=6)
    d.rect((x0 - 40, y1 + 10, x1 + 40, y1 + 40), fill=(230, 230, 230), width=6)


def mom_arm(d, x, y):
    # sleeve and hand reaching down out of the window
    d.poly([(x - 45, y - 170), (x + 45, y - 170), (x + 50, y), (x - 50, y)], fill=(190, 90, 200), width=6)
    d.ell((x - 45, y - 20, x + 45, y + 60), fill=SKIN, width=6)


def bed(d, cx, cy):
    d.rect((cx - 330, cy - 40, cx + 330, cy + 120), fill=(150, 90, 60), width=7, r=12)
    d.rect((cx - 360, cy - 220, cx - 300, cy + 200), fill=(120, 70, 45), width=7, r=8)
    d.rect((cx - 300, cy - 110, cx + 330, cy + 20), fill=(250, 250, 255), width=6, r=20)
    d.rect((cx - 280, cy - 170, cx - 100, cy - 70), fill=WH, width=6, r=30)


def blanket(d, cx, cy):
    d.rect((cx - 100, cy - 140, cx + 340, cy + 40), fill=(90, 160, 255), width=6, r=26)
    for k in range(4):
        d.line([(cx - 60 + k * 100, cy - 130), (cx - 60 + k * 100, cy + 30)], fill=(70, 130, 220), width=10)


def rain(d, seed=33):
    rnd = random.Random(seed)
    for _ in range(70):
        x, y = rnd.uniform(0, 1080), rnd.uniform(0, 1900)
        d.line([(x, y), (x - 16, y + 50)], fill=(170, 200, 255), width=4)


def ref_mochi(img, cx, cy, s=0.5, expr="stare", whistle=True):
    cat(img, cx, cy, s, expr)
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-170, 50), P(170, 50), P(190, 230), P(-190, 230)], fill=WH, width=7)
    for k in range(5):
        x = -150 + k * 75
        d.poly([P(x, 50), P(x + 34, 50), P(x + 40, 230), P(x - 2, 230)], fill=INK, width=0, outline=None)
    if whistle:
        d.line([P(-40, 30), P(0, 60), P(40, 30)], fill=(80, 80, 90), width=4)
        d.rect((*P(-30, -30), *P(40, 0)), fill=(220, 220, 230), width=4, r=6)


def sparks(d, cx, cy, r=140, col=Y, seed=1):
    rnd = random.Random(seed)
    for k in range(12):
        a = k * math.pi / 6 + rnd.uniform(-0.15, 0.15)
        r0, r1 = r * 0.5, r * rnd.uniform(0.9, 1.3)
        d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], fill=col, width=10)


# ---------------------------------------------------------------- scene props
def p_hook(img):
    d = D(img)
    # diagonal split: left magenta, right cyan
    d.poly([(0, 0), (700, 0), (380, 1920), (0, 1920)], fill=(120, 20, 120), width=0, outline=None)
    d.poly([(700, 0), (1080, 0), (1080, 1920), (380, 1920)], fill=(20, 90, 140), width=0, outline=None)
    d.line([(700, 0), (380, 1920)], fill=WH, width=14)
    sparks(d, 520, 1030, 200, WH, 4)


def f_hook(img):
    fighter(img, 250, 1320, 0.62, "shout")
    pigeon(D(img), 800, 1450, 1.45, flip=True)


def p_rules(img):
    d = D(img)
    stage_floor(d, (40, 30, 80), MAG)
    d.rect((120, 1080, 340, 1180), fill=(255, 200, 70), width=6, r=10)
    d.text((230, 1130), "1 TUNA", 44, INK, font=ANTON)


def p_r1(img):
    d = D(img)
    hp(d, 1.0, 1.0)
    stage_floor(d, (30, 70, 90))
    # the pigeon is staring at the WALL
    d.rect((900, 900, 1080, 1560), fill=(80, 120, 140), width=6)
    pigeon(d, 760, 1420, 1.05, flip=False)
    d.line([(860, 1330), (895, 1330)], fill=(255, 255, 255), width=4)


def p_r1b(img):
    d = D(img)
    hp(d, 0.0, 1.0, 0, 1)
    stage_floor(d, (30, 70, 90))
    pigeon(d, 760, 1420, 1.05, flip=True)


def p_r2(img):
    d = D(img)
    hp(d, 1.0, 1.0, 0, 1)
    stage_floor(d, (120, 50, 60), Y)
    pigeon(d, 750, 1360, 1.05, flip=True, one_leg=True, sleep=True)
    for i, (x, y) in enumerate(((820, 1130), (870, 1060), (930, 990))):
        d.text((x, y), "z", 50 + i * 12, WH, font=ANTON, stroke=4)


def f_r2(img):
    # Kenji wobbling on one leg, tilted
    fighter(img, 260, 1180, 0.5, "intense")
    d = D(img)
    for k in range(3):
        d.arc((90 - k * 30, 980 - k * 30, 430 + k * 30, 1320 + k * 30), 200, 240, fill=WH, width=6)


def p_r2b(img):
    d = D(img)
    hp(d, 0.0, 1.0, 0, 2)
    stage_floor(d, (120, 50, 60), Y)
    pigeon(d, 760, 1360, 1.05, flip=True, one_leg=True, sleep=True)
    sparks(d, 260, 1500, 160, WH, 7)


def p_r3(img):
    d = D(img)
    hp(d, 1.0, 1.0, 0, 2)
    stage_floor(d, (90, 20, 70), MAG)
    window(d, 560, 380, 900, 720)
    d.text((730, 550), "MOM", 70, (190, 90, 200), font=ANTON, stroke=5, sfill=WH)
    pigeon(d, 780, 1430, 0.8, flip=True)


def p_mom(img):
    d = D(img)
    hp(d, 1.0, 1.0, 0, 2)
    stage_floor(d, (90, 20, 70), MAG)
    window(d, 600, 470, 940, 780)
    mom_arm(d, 700, 930)
    bread(d, 690, 1150, 0.8, 0.5)
    bread(d, 610, 1290, 0.65, -0.4)
    for k in range(3):
        d.line([(760 + k * 30, 1040 + k * 20), (800 + k * 30, 1110 + k * 20)], fill=WH, width=6)
    pigeon(d, 800, 1450, 0.8, flip=True)


def p_win(img):
    d = D(img)
    d.rect((0, 1560, 1080, 1920), fill=(110, 70, 50), width=0, outline=None)
    bed(d, 520, 1360)
    pigeon(d, 440, 1290, 0.7, flip=False, band=False, mask=True)
    blanket(d, 520, 1360)
    window(d, 70, 300, 400, 640, inside=(40, 50, 90))
    rr = random.Random(5)
    for _ in range(14):
        x, y = rr.uniform(80, 390), rr.uniform(310, 630)
        d.line([(x, y), (x - 8, y + 26)], fill=(170, 200, 255), width=3)


def f_win(img):
    # Kenji's sad face pressed on the window, outside in the rain
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0))
    kenji(tmp, 235, 560, 0.42, "shock")
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rectangle([73 * K, 303 * K, 397 * K, 637 * K], fill=255)
    img.paste(tmp, (0, 0), Image.composite(tmp.getchannel("A"), mask, mask) if False else ImageChops.multiply(tmp.getchannel("A"), mask))
    ref_mochi(img, 860, 1480, 0.36, "smug", whistle=False)


def p_end(img):
    d = D(img)
    rain(d)
    stage_floor(d, (30, 30, 60), Y)
    # clock
    d.ell((620, 1010, 900, 1290), fill=WH, width=10)
    d.line([(760, 1150), (760, 1050)], width=12)
    d.line([(760, 1150), (835, 1150)], width=10)
    d.text((760, 1210), "60:00", 34, R, font=ANTON)


# ---------------------------------------------------------------- scenes
S0 = scene(ARCADE, 3.0, props=p_hook, front=f_hook,
           items=[XS("KENJI", (255, 150, 230), 120, 0.05, (230, 260), ang=-8, wob=2),
                  XS("vs", WH, 100, 0.2, (465, 380), wob=4),
                  XS("THE PIGEON", CYAN, 120, 0.35, (520, 520), ang=-6, wob=2),
                  TS([("record: 0 - 47", Y)], 90, 0.9, 720, wob=2),
                  XS("REMATCH.", R, 130, 1.5, (440, 900), ang=-5, wob=5)],
           fx=dict(zoom=(1.14, 1.0), shake=(1.5, 1.9, 16)))

scenes = [
    S0,
    # rules, referee Mochi
    scene(((50, 30, 110), (15, 10, 40)), 3.2, ht=(255, 255, 255, 25), props=p_rules,
          front=lambda img: ref_mochi(img, 640, 1300, 0.62, "stare"),
          items=[XS("BEST OF 3", Y, 120, 0.05, (465, 300), ang=-3, wob=2),
                 TS([("loser leaves", WH), ("the APARTMENT", R)], 92, 0.6, 520),
                 CS(["Referee: Mochi (paid 1 tuna)"], 1.4, 780, 40, bg=WH)]),
    # round 1: staring contest
    scene(TEAL, 3.8, props=p_r1,
          front=lambda img: fighter(img, 250, 1260, 0.55, "intense"),
          items=[XS("ROUND 1", WH, 110, 0.05, (465, 300), ang=-4, wob=2),
                 TS([("STARING CONTEST", CYAN)], 82, 0.35, 440),
                 CS(["Kenji: 0 blinks. 41 seconds."], 1.2, 620, 40, bg=Y),
                 CS(["the pigeon was looking at the WALL"], 2.4, 780, 38, bg=WH)]),
    scene(TEAL, 2.6, props=p_r1b,
          front=lambda img: fighter(img, 250, 1260, 0.55, "shock"),
          items=[XS("K.O.", R, 200, 0.05, (465, 420), ang=-6, wob=6),
                 CS(["he blinked first. (his eyes dried out)"], 0.9, 700, 38, bg=WH)],
          fx=dict(shake=(0.05, 0.6, 22))),
    # round 2: one-leg stand
    scene(SUNSET, 3.8, props=p_r2, front=f_r2,
          items=[XS("ROUND 2", WH, 110, 0.05, (465, 300), ang=4, wob=2),
                 TS([("STAND ON", WH), ("ONE LEG", Y)], 92, 0.35, 480),
                 CS(["the pigeon fell ASLEEP like this"], 1.6, 720, 40, bg=WH),
                 XS("0:04", R, 90, 2.6, (260, 860), ang=-8, wob=6)],
          fx=dict(shake=(2.6, 3.8, 6))),
    scene(SUNSET, 2.6, props=p_r2b,
          items=[XS("*THUD*", WH, 150, 0.05, (440, 430), ang=-8, wob=6),
                 TS([("PIGEON: 2", CYAN), ("KENJI: 0", R)], 90, 0.7, 720)],
          fx=dict(shake=(0.05, 0.6, 24))),
    # final round: Kenji picks the event
    scene(HOTPINK, 3.6, ht=(255, 255, 255, 25), props=p_r3,
          front=lambda img: fighter(img, 250, 1260, 0.55, "smug"),
          items=[XS("FINAL ROUND", Y, 110, 0.05, (440, 260), ang=-4, wob=2),
                 TS([("WHO DOES", WH), ("MOM LOVE MORE?", (255, 220, 250))], 80, 0.45, 950, x=440),
                 BS(["I'm her SON.", "Easy."], 1.5, (270, 560), 44, tail="left")]),
    scene(HOTPINK, 3.8, props=p_mom,
          front=lambda img: fighter(img, 230, 1280, 0.5, "shock"),
          items=[BS(["Lunch, sweetie!"], 0.1, (620, 330), 42, tail="right"),
                 XS("...to the PIGEON.", WH, 80, 1.3, (320, 840), ang=-4, wob=3),
                 CS(["Mom: \"Kenji, you're 29.", "Make a sandwich.\""], 2.3, 1010, 38, bg=WH, x=290)],
          fx=dict(shake=(1.3, 1.8, 10))),
    # the pigeon wins flawless, takes the bed
    scene(GOLD, 4.2, ht=(255, 255, 255, 35), props=p_win, front=f_win,
          items=[XS("PIGEON WINS", WH, 120, 0.05, (500, 760), ang=-4, wob=2),
                 TS([("FLAWLESS VICTORY", R)], 78, 0.5, 900, x=500),
                 CS(["new owner of Kenji's bed"], 1.6, 1040, 40, bg=WH, x=500),
                 CS(["Referee Mochi: \"Fair.\""], 2.7, 170, 40, bg=Y, x=560)],
          fx=dict(zoom=(1.0, 1.06))),
]


def endcard33(dur=3.6):
    return scene(RAIN, dur, ht=(255, 255, 255, 20), props=p_end,
                 kenji_=dict(cx=290, cy=1420, s=0.55, expr="intense"),
                 items=[TS([("PART 34:", Y), ("60 MINUTES", WH), ("TO GET MY", (255, 150, 230)), ("BED BACK", (255, 150, 230))], 100, 0.1, 440),
                        CS(["Follow. The clock starts now."], 0.9, 820, 38, bg=Y, fg=INK, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (230, 230, 245))], 38, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 950), pop=False)])


scenes.append(endcard33())


# ---------------------------------------------------------------- custom score: 8-bit arcade fight, 160 BPM
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=33):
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

    def sq(m, dur, duty=0.5, dec=4.0):
        t = np.arange(int(dur * SR)) / SR
        ph = (note(m) * t) % 1
        s = np.where(ph < duty, 0.5, -0.5)
        return s * np.exp(-t * dec) * np.minimum(1, t / 0.003)

    def tri(m, dur):
        t = np.arange(int(dur * SR)) / SR
        ph = (note(m) * t) % 1
        return (4 * np.abs(ph - 0.5) - 1) * np.minimum(1, (dur - t) / 0.02) * 0.6

    def noise(dur, dec):
        n = int(dur * SR)
        # 8-bit style stepped noise
        v = np.repeat(rng.choice([-1.0, 1.0], n // 8 + 1), 8)[:n]
        return v * np.exp(-np.linspace(0, dec, n)) * 0.4

    def kick():
        t = np.arange(int(0.18 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(60 + 200 * np.exp(-t * 40)) / SR) * np.exp(-t * 16)

    def boom():
        t = np.arange(int(1.0 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(35 + 90 * np.exp(-t * 8)) / SR) * np.exp(-t * 4) + noise(1.0, 10) * 0.6

    def ko(t0):
        # descending zap
        n = int(0.5 * SR)
        tt = np.arange(n) / SR
        f = 1200 * np.exp(-tt * 6)
        s = np.where((np.cumsum(f) / SR) % 1 < 0.5, 0.5, -0.5) * np.exp(-tt * 3)
        add(s * 0.6, t0)
        add(boom(), t0, 0.8)

    def bell(t0):
        for k in range(3):
            add(sq(88, 0.25, 0.25, 8) * 0.25, t0 + k * 0.12)

    beat = 60 / 160
    # E minor fight theme
    bass = [40, 40, 52, 40, 43, 43, 55, 43, 38, 38, 50, 38, 47, 47, 45, 43]
    lead = [64, None, 67, 69, 71, None, 69, 67, 64, None, 62, 64, 67, 66, 64, 62]

    def theme(t0, t1, tr=0, lead_on=True):
        t, b = t0, 0
        while t < t1 - 0.01:
            add(tri(bass[b % 16] + tr, beat * 0.9), t, 0.5)
            add(kick(), t, 0.7) if b % 2 == 0 else add(noise(0.12, 12), t, 0.5)
            add(noise(0.03, 20), t + beat / 2, 0.25)
            m = lead[b % 16]
            if lead_on and m is not None:
                add(sq(m + 12 + tr, beat * 0.95, 0.25, 2.0) * 0.18, t)
            b += 1
            t += beat

    theme(0.25, tension[0])
    # final round: tense heartbeat + rising arpeggio
    t, k = tension[0], 0
    while t < tension[1] - 0.05:
        add(kick(), t, 0.8 if k % 2 == 0 else 0.5)
        add(sq(52 + (k % 4) * 3 + (k // 4), 0.18, 0.125, 6) * 0.2, t + 0.1)
        k += 1
        t += 0.3
    # mom gives the bread to the pigeon: boom + sad 8-bit "wah wah"
    add(boom(), fail, 1.0)
    for i, m in enumerate([67, 66, 65, 64]):
        add(sq(m, 0.45 if i < 3 else 1.2, 0.5, 1.2) * 0.25, fail + 1.0 + i * 0.45)
    # victory fanfare (for the pigeon) then the theme in major
    fan = [(60, 0.15), (64, 0.15), (67, 0.15), (72, 0.45), (67, 0.15), (72, 0.8)]
    tt = twist
    for m, dd in fan:
        add(sq(m + 12, dd, 0.5, 1.5) * 0.25, tt)
        add(tri(m - 12, dd), tt, 0.4)
        tt += dd
    theme(tt, end - 0.3, tr=4, lead_on=False)
    # round bells / whooshes
    for s in starts[1:]:
        add(noise(0.2, 6), s - 0.12, 0.35)
    add(boom(), 0.0, 1.0)
    for t in booms:
        ko(t)
    for t in dings:
        bell(t)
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
    # tension = final round (6), fail = mom feeds the pigeon (7), twist = pigeon wins (8)
    run("ep33", scenes, tension_idx=6, fail_idx=7, twist_idx=8,
        dings=[(2, 0.05), (4, 0.05), (6, 0.05)], booms=[(3, 0.05), (5, 0.05)],
        check="--check" in sys.argv)
