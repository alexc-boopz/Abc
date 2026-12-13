import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run
from ep33 import pigeon, bed, blanket, window, sparks, rain

# Part 34: Kenji has 60 minutes to get his bed back. FORMAT: Against the clock.
# Pays off Part 33's tease. Ending: Kenji actually wins (callback to Part 32's diary:
# "he explained crypto to the pigeon for 2 hours, the pigeon left"). Mochi is jealous.
LED = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
LEDR = (255, 50, 40)
LEDG = (60, 255, 120)
BOMB = ((60, 10, 20), (8, 0, 8))
MINT = ((150, 235, 200), (20, 110, 110))
PEACH = ((255, 205, 130), (210, 80, 70))
INDIGO = ((110, 140, 255), (35, 25, 100))
LIME = ((210, 255, 120), (40, 140, 60))
STORM = ((90, 90, 110), (25, 25, 40))
NIGHT = ((40, 20, 60), (5, 5, 15))
SKY = ((140, 220, 255), (60, 110, 220))
CREAM = ((255, 240, 200), (250, 170, 120))


def timer_img(txt, col=LEDR, size=110):
    f = ImageFont.truetype(LED, size)
    tw = int(f.getlength(txt))
    w, h = tw + 80, int(size * 1.35)
    im = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([8, 10, w + 8, h + 8], 22, fill=(0, 0, 0, 150))
    dr.rounded_rectangle([0, 0, w, h], 22, fill=(15, 10, 12), outline=(200, 200, 210), width=6)
    # faint "88:88" ghost segments
    dr.text((w / 2, h / 2), "88:88", font=f, fill=tuple(c // 6 for c in col), anchor="mm")
    dr.text((w / 2, h / 2), txt, font=f, fill=col, anchor="mm")
    return im


def ticks(seq, t0=0.0, step=0.5, xy=(465, 160), size=110, cols=None):
    """Countdown badge: each item covers the previous one."""
    out = []
    for i, s in enumerate(seq):
        c = cols[i % len(cols)] if cols else LEDR
        out.append(dict(img=timer_img(s, c, size), t=t0 + i * step, xy=xy, pop=False))
    return out


def floor(d, col, y=1560):
    d.rect((0, y, 1080, 1920), fill=col, width=0, outline=None)
    for k in range(12):
        d.line([(k * 100, y), (k * 100 - 60, 1920)], fill=tuple(max(0, c - 30) for c in col), width=4)


def room(d, wall_y=1560):
    floor(d, (150, 100, 70), wall_y)


def notice(d, cx, cy, ang=0.0):
    pts = [(-70, -90), (70, -90), (70, 90), (-70, 90)]
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    d.poly(P, fill=WH, width=5)
    for k in range(4):
        y = -50 + k * 30
        d.line([(cx + -45 * ca - y * sa, cy + -45 * sa + y * ca), (cx + 45 * ca - y * sa, cy + 45 * sa + y * ca)],
               fill=(120, 120, 140), width=5)


def phone(d, cx, cy, s=1.0):
    d.rect((cx - 45 * s, cy - 80 * s, cx + 45 * s, cy + 80 * s), fill=(40, 40, 60), width=5, r=14)
    d.rect((cx - 35 * s, cy - 62 * s, cx + 35 * s, cy + 55 * s), fill=(120, 220, 255), width=0, outline=None, r=6)


def shoebox_suite(d, cx, cy):
    d.rect((cx - 170, cy - 90, cx + 170, cy + 90), fill=(230, 150, 70), width=6, r=6)
    d.rect((cx - 150, cy - 60, cx + 150, cy + 70), fill=(255, 220, 240), width=4, r=10)
    d.rect((cx - 120, cy - 40, cx - 20, cy + 10), fill=WH, width=4, r=14)   # tiny pillow
    d.rect((cx - 40, cy - 10, cx + 140, cy + 60), fill=(255, 120, 170), width=4, r=10)  # tiny blanket
    d.rect((cx - 150, cy - 170, cx + 150, cy - 105), fill=(40, 30, 40), width=5, r=8)
    d.text((cx, cy - 137), "PIGEON SUITE", 38, Y, font=ANTON)
    for k in range(5):
        sparkle(d, cx - 100 + k * 50, cy + 130, 22, fill=Y)


def landlord_frame(img, cx, cy):
    d = D(img)
    d.rect((cx - 190, cy - 260, cx + 190, cy + 210), fill=(255, 215, 120), width=8, r=10)
    d.rect((cx - 165, cy - 235, cx + 165, cy + 185), fill=(70, 60, 110), width=5)
    cat(img, cx, cy + 40, 0.62, "smug", acc=("tie",))
    d = D(img)
    d.rect((cx - 150, cy + 220, cx + 150, cy + 290), fill=(40, 30, 40), width=5, r=8)
    d.text((cx, cy + 255), "LANDLORD", 44, Y, font=ANTON)


def flock_window(d, x0, y0, x1, y1):
    window(d, x0, y0, x1, y1, inside=(150, 200, 255))
    rr = random.Random(41)
    for j in range(4):
        for i in range(4):
            x = x0 + 50 + i * (x1 - x0 - 100) / 3 + rr.uniform(-12, 12)
            y = y0 + 60 + j * (y1 - y0 - 110) / 3
            pigeon(d, x, y, 0.28, flip=bool((i + j) % 2), band=False)


def flying_pigeon(d, cx, cy, s=1.0):
    pigeon(d, cx, cy, s, flip=False, band=False)
    # flapping wings
    for sx in (-1, 1):
        d.poly([(cx - 20 * s, cy - 20 * s), (cx + sx * 40 * s - 60 * s, cy - 220 * s),
                (cx + sx * 60 * s + 60 * s, cy - 180 * s), (cx + 40 * s, cy)], fill=(130, 135, 150), width=5)
    for k in range(3):
        d.line([(cx - 260 * s - k * 40, cy - 60 + k * 50), (cx - 160 * s - k * 40, cy - 60 + k * 50)], fill=WH, width=8)


# ---------------------------------------------------------------- scene props
def p_hook(img):
    d = D(img)
    room(d)
    bed(d, 640, 1400)
    pigeon(d, 560, 1330, 0.7, flip=False, band=False, mask=True)
    blanket(d, 640, 1400)
    for i, (x, y) in enumerate(((620, 1100), (680, 1030), (750, 960))):
        d.text((x, y), "z", 50 + i * 14, WH, font=ANTON, stroke=4)


def f_hook(img):
    kenji(img, 200, 1250, 0.45, "shout")


def p_a(img):
    d = D(img)
    room(d)
    bed(d, 640, 1420)
    pigeon(d, 600, 1300, 0.85, flip=True, band=False)
    notice(d, 450, 1250, 0.5)       # half-eaten notice in its beak
    d.text((450, 1250), "LEAVE", 30, R, font=ANTON)
    blanket(d, 640, 1420)


def p_b(img):
    d = D(img)
    room(d)
    bed(d, 680, 1420)
    pigeon(d, 640, 1300, 0.8, flip=True, band=False)
    blanket(d, 680, 1420)
    shoebox_suite(d, 470, 1440)


def p_c(img):
    d = D(img)
    floor(d, (60, 50, 110))
    landlord_frame(img, 690, 1180)


def f_c(img):
    kenji(img, 220, 1300, 0.45, "shock")
    phone(D(img), 330, 1270, 1.0)


def p_d(img):
    d = D(img)
    room(d)
    window(d, 560, 460, 900, 800, inside=(150, 200, 255))
    bed(d, 700, 1450)
    pigeon(d, 660, 1340, 0.7, flip=True, band=False, mask=True)
    blanket(d, 700, 1450)


def p_d2(img):
    d = D(img)
    room(d)
    flock_window(d, 170, 380, 910, 1020)
    bed(d, 640, 1450)
    rr = random.Random(7)
    for k in range(9):
        pigeon(d, 380 + k * 60 + rr.uniform(-10, 10), 1330 - (k % 2) * 40, 0.4, flip=bool(k % 2), band=False)
    blanket(d, 640, 1450)


def p_t(img):
    d = D(img)
    rain(d, 34)
    floor(d, (40, 30, 50))
    bed(d, 720, 1440)
    pigeon(d, 690, 1330, 0.75, flip=True, band=False)
    blanket(d, 720, 1440)


def f_t(img):
    kenji(img, 220, 1300, 0.46, "intense")


def p_go(img):
    d = D(img)
    floor(d, (90, 70, 60))
    window(d, 520, 330, 900, 760, inside=(150, 220, 255))
    flying_pigeon(d, 780, 520, 0.55)
    bed(d, 680, 1450)
    blanket(d, 680, 1450)


def f_go(img):
    kenji(img, 220, 1300, 0.46, "shout")


def p_win(img):
    d = D(img)
    floor(d, (170, 120, 80))
    # doorway on the right with Mochi peeking
    d.rect((800, 900, 1080, 1560), fill=(110, 70, 50), width=6)
    d.rect((830, 930, 1080, 1560), fill=(40, 30, 35), width=4)


def f_win(img):
    kenji(img, 470, 1120, 0.42, "joy")
    d = D(img)
    bed(d, 470, 1440)
    blanket(d, 360, 1450)
    cat(img, 945, 1420, 0.38, "stare")
    for k in range(5):
        sparkle(d, 180 + k * 120, 900 + (k % 2) * 60, 26, fill=Y)


def p_end(img):
    d = D(img)
    floor(d, (60, 30, 70))
    window(d, 560, 1020, 880, 1320, inside=(255, 220, 160))
    d.text((720, 1170), "MOM", 70, (190, 90, 200), font=ANTON, stroke=5, sfill=WH)


# ---------------------------------------------------------------- scenes
def T60(t0=0.0):
    return ticks(["60:00", "59:59", "59:58", "59:57", "59:56", "59:55"], t0, 0.5, xy=(465, 250), size=170)


scenes = [
    # hook: big number, pigeon asleep in Kenji's bed
    scene(BOMB, 2.8, props=p_hook, front=f_hook,
          items=T60() + [XS("60 MINUTES", WH, 110, 0.15, (465, 470), ang=-4, wob=2),
                         TS([("to get his BED back", Y)], 74, 0.5, 610),
                         CS(["from THE PIGEON."], 1.1, 760, 46, bg=WH)],
          fx=dict(zoom=(1.12, 1.0), shake=(0.0, 0.4, 14))),
    # plan A
    scene(MINT, 3.0, props=p_a, kenji_=dict(cx=200, cy=1280, s=0.42, expr="neutral"),
          items=ticks(["58:41", "58:40", "58:39", "58:38", "58:37", "58:36"]) +
                [XS("PLAN A", WH, 110, 0.05, (465, 340), ang=-3, wob=2),
                 CS(["a polite eviction notice"], 0.45, 480, 44, bg=WH),
                 XS("it ATE it.", R, 96, 1.5, (465, 640), ang=4, wob=4)]),
    # plan B
    scene(PEACH, 3.2, props=p_b,
          front=lambda img: kenji(img, 140, 1260, 0.36, "smug"),
          items=ticks(["47:15", "47:14", "47:13", "47:12", "47:11", "47:10", "47:09"]) +
                [XS("PLAN B", WH, 110, 0.05, (465, 340), ang=3, wob=2),
                 CS(["a luxury decoy bed ($4 shoebox)"], 0.45, 480, 40, bg=Y),
                 CS(["pigeon's review: 1 star.", "did not move."], 1.6, 650, 42, bg=WH)]),
    # plan C: the landlord (Mochi bought the building in Part 6)
    scene(INDIGO, 3.6, ht=(255, 255, 255, 25), props=p_c, front=f_c,
          items=ticks(["31:02", "31:01", "31:00", "30:59", "30:58", "30:57", "30:56", "30:55"]) +
                [XS("PLAN C", Y, 110, 0.05, (465, 340), ang=-3, wob=2),
                 CS(["call the LANDLORD"], 0.45, 480, 46, bg=WH),
                 BS(["He pays rent.", "In bread."], 1.4, (430, 700), 42, tail="right"),
                 CS(["(Mochi bought the building in Part 6)"], 2.4, 880, 32, bg=(255, 170, 200))]),
    # plan D: coo
    scene(LIME, 2.2, props=p_d, front=lambda img: kenji(img, 220, 1290, 0.44, "shout"),
          items=ticks(["12:30", "12:29", "12:28", "12:27", "12:26"]) +
                [XS("PLAN D", WH, 110, 0.05, (465, 340), ang=4, wob=2),
                 CS(["lure it out with pigeon noises"], 0.4, 480, 40, bg=WH),
                 XS("COO? COO.", WH, 100, 1.0, (330, 660), ang=-5, wob=5)]),
    scene(STORM, 2.8, props=p_d2,
          items=ticks(["12:21", "12:20", "12:19", "12:18", "12:17", "12:16"]) +
                [XS("+40 PIGEONS", R, 110, 0.1, (465, 1150), ang=-4, wob=5),
                 CS(["now there are 41."], 1.2, 1300, 46, bg=WH)],
          fx=dict(shake=(0.1, 0.7, 20))),
    # last 10 seconds: one move left (Part 32 callback)
    scene(NIGHT, 3.4, props=p_t, front=f_t,
          items=ticks(["00:10", "00:09", "00:08", "00:07", "00:06", "00:05", "00:04"], 0, 0.5,
                      cols=[LEDR, (255, 200, 40)]) +
                [XS("ONE MOVE LEFT.", WH, 92, 0.1, (465, 330), ang=-3, wob=3),
                 CS(["Mochi's diary, Part 32:", "\"he explained crypto to", "the pigeon. it LEFT.\""], 0.8, 560, 40, bg=(255, 240, 200)),
                 XS("...", Y, 120, 2.3, (300, 820), wob=4)],
          fx=dict(zoom=(1.0, 1.12))),
    scene(SKY, 3.0, props=p_go, front=f_go,
          items=ticks(["00:03", "00:02", "00:01"], 0, 0.6) +
                [BS(["So. Blockchain", "is basically..."], 0.1, (330, 560), 42, tail="left"),
                 XS("*FLAP FLAP*", WH, 96, 1.2, (640, 880), ang=6, wob=5),
                 CS(["gone in 4 words."], 1.9, 1030, 44, bg=Y)],
          fx=dict(shake=(1.2, 1.7, 10))),
    # Kenji actually wins; Mochi jealous in the doorway
    scene(CREAM, 4.0, ht=(255, 255, 255, 40), props=p_win, front=f_win,
          items=ticks(["00:01"], 0, 1, cols=[LEDG]) +
                [XS("KENJI WINS", (40, 190, 90), 130, 0.2, (465, 340), ang=-3, wob=3),
                 CS(["first win in 34 parts"], 0.8, 500, 44, bg=WH),
                 CS(["Mochi: \"...hm.\""], 2.3, 640, 42, bg=(255, 200, 120), x=560)],
          fx=dict(zoom=(1.0, 1.06))),
]


def endcard34(dur=3.4):
    return scene(((120, 40, 110), (30, 10, 40)), dur, ht=(255, 255, 255, 20), props=p_end,
                 kenji_=dict(cx=270, cy=1430, s=0.5, expr="shock"),
                 items=[TS([("PART 35:", Y), ("MOM", WH), ("TELLS ALL", (255, 170, 230))], 110, 0.1, 420),
                        CS(["Follow. Mom has receipts."], 0.9, 760, 40, bg=Y, fg=INK, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (230, 230, 245))], 38, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 880), pop=False)])


scenes.append(endcard34())


# ---------------------------------------------------------------- custom score: ticking countdown, 140 BPM, D minor
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=34):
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

    def tick(hi=True):
        n = int(0.03 * SR)
        t = np.arange(n) / SR
        return np.sin(2 * np.pi * (3200 if hi else 2400) * t) * np.exp(-t * 220)

    def pluck(m, dur, dec=5.0):
        t = np.arange(int(dur * SR)) / SR
        ph = note(m) * t
        s = (2 * (ph % 1) - 1) * 0.6 + np.sin(2 * np.pi * ph) * 0.4
        return s * np.exp(-t * dec) * np.minimum(1, t / 0.004)

    def sub(m, dur):
        t = np.arange(int(dur * SR)) / SR
        return np.sin(2 * np.pi * note(m) * t) * np.minimum(1, (dur - t) / 0.03) * np.minimum(1, t / 0.01)

    def kick():
        t = np.arange(int(0.22 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(48 + 150 * np.exp(-t * 35)) / SR) * np.exp(-t * 15)

    def clap():
        n = int(0.15 * SR)
        return rng.standard_normal(n) * np.exp(-np.linspace(0, 9, n)) * 0.5

    def boom():
        t = np.arange(int(1.2 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(38 + 80 * np.exp(-t * 7)) / SR) * np.exp(-t * 3.5) + \
            rng.standard_normal(len(t)) * np.exp(-t * 16) * 0.4

    def whoosh(d=0.3):
        n = int(d * SR)
        s = np.cumsum(rng.standard_normal(n))
        s -= np.linspace(s[0], s[-1], n)
        s /= np.max(np.abs(s)) + 1e-9
        return s * np.sin(np.linspace(0, np.pi, n)) * 0.6

    beat = 60 / 140
    bassline = [38, 38, 50, 38, 41, 41, 53, 41, 36, 36, 48, 36, 45, 45, 44, 45]
    stab = [62, None, 65, None, 69, None, 67, 65, 62, None, 60, None, 64, None, 65, 64]

    def groove(t0, t1, tr=0, major=False):
        t, b = t0, 0
        while t < t1 - 0.01:
            add(tick(b % 2 == 0), t, 0.5)
            add(tick(False), t + beat / 2, 0.25)
            add(kick(), t, 0.8) if b % 4 in (0, 2) else add(clap(), t, 0.4)
            m = bassline[b % 16] + tr
            if major and m % 12 in (5, 0):
                m += 1 if m % 12 == 5 else 0
            add(sub(m, beat * 0.85), t, 0.45)
            s = stab[b % 16]
            if s is not None:
                add(pluck(s + tr + (4 if major and s == 65 else 0), beat * 0.9), t, 0.16)
            b += 1
            t += beat

    groove(0.2, fail)
    # 40 pigeons: boom + descending detuned plucks
    add(boom(), fail, 1.0)
    for i, m in enumerate([57, 56, 55, 54]):
        add(pluck(m, 0.6 if i < 3 else 1.1, 2.0), fail + 0.4 + i * 0.4, 0.35)
        add(pluck(m + 0.3, 0.6 if i < 3 else 1.1, 2.0), fail + 0.4 + i * 0.4, 0.25)
    # last seconds: accelerating ticks + heartbeat + rising pluck (tension start .. twist)
    t, k = tension[0], 0
    while t < twist - 0.05:
        gap = max(0.12, 0.5 - k * 0.025)
        add(tick(True), t, 0.7)
        if k % 2 == 0:
            add(kick(), t, 0.7)
        add(pluck(50 + (k % 6) * 2 + k // 6, 0.15, 10), t, 0.12)
        t += gap
        k += 1
    # win: bright fanfare, then the groove in D major
    tt = twist
    for m, dd in [(62, 0.14), (66, 0.14), (69, 0.14), (74, 0.5), (73, 0.14), (74, 0.7)]:
        add(pluck(m + 12, dd + 0.2, 2.5), tt, 0.3)
        add(sub(m - 12, dd), tt, 0.35)
        tt += dd
    groove(tt, end - 0.2, tr=0, major=True)
    for s in starts[1:]:
        add(whoosh(), s - 0.15, 0.6)
    add(boom(), 0.0, 1.0)
    for t in booms:
        add(boom(), t, 0.9)
    for t in dings:
        add(pluck(86, 0.5, 6), t, 0.3)
        add(pluck(93, 0.5, 6), t + 0.08, 0.25)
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
    # tension = last 10 s (6), fail = +40 pigeons (5), twist = Kenji wins (8)
    run("ep34", scenes, tension_idx=6, fail_idx=5, twist_idx=8,
        dings=[(1, 0.05), (2, 0.05), (3, 0.05), (4, 0.05)], booms=[(1, 1.5), (7, 1.2)],
        check="--check" in sys.argv)
