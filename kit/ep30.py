import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run

# Part 30: the time machine. FORMAT: Flashback (how Kenji first met Mochi).
ROOM = ((245, 230, 205), (205, 185, 160))
SEPIA = ((250, 232, 200), (205, 165, 120))
RAIN = ((150, 160, 175), (95, 100, 120))
PORTAL = ((40, 10, 90), (10, 120, 140))
CYAN = (90, 240, 255)
TAN = (240, 200, 140)
CARD = (200, 150, 95)


def washer(img, cx, cy, s=1.0, portal=False, spin=0):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-200, -230), *P(200, 230)), fill=(240, 242, 248), width=7, r=int(26 * s))
    d.rect((*P(-200, -230), *P(200, -150)), fill=(205, 210, 222), width=7, r=int(26 * s))
    for i, c in enumerate(((255, 80, 80), (255, 210, 60), (90, 220, 120))):
        d.ell((*P(-160 + i * 50, -205), *P(-130 + i * 50, -175)), fill=c, width=4)
    d.rect((*P(40, -210), *P(170, -170)), fill=(20, 30, 30), width=4, r=6)
    d.text(P(105, -190), "10 YRS AGO", int(22 * s), (90, 255, 140), font=ANTON)
    d.ell((*P(-150, -110), *P(150, 190)), fill=(150, 155, 170), width=8)
    if portal:
        for k, c in enumerate(((40, 0, 90), (110, 40, 200), (60, 160, 255), (120, 255, 240), (255, 255, 255))):
            r = 125 - k * 24
            d.ell((*P(-r, 40 - r), *P(r, 40 + r)), fill=c, outline=None, width=0)
        for k in range(6):
            a = spin + k * math.pi / 3
            d.arc((*P(-100, -60), *P(100, 140)), math.degrees(a), math.degrees(a) + 40, fill=WH, width=max(3, int(8 * s)))
    else:
        d.ell((*P(-120, -80), *P(120, 160)), fill=(120, 190, 230), width=6)
        d.arc((*P(-90, -50), *P(60, 100)), 200, 260, fill=WH, width=8)


def drink(d, x, y, s=1.0, c=(60, 220, 120)):
    d.rect((x - 18 * s, y - 40 * s, x + 18 * s, y + 40 * s), fill=c, width=4, r=6)
    d.text((x, y), "Z", int(30 * s), INK, font=ANTON)


def kid_cap(img, cx, cy, s):
    d = D(img)
    S = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([S(-250, -230), S(-200, -380), S(0, -430), S(200, -380), S(250, -230)], fill=(230, 50, 60), width=5)
    d.poly([S(150, -260), S(420, -250), S(400, -210), S(150, -220)], fill=(200, 40, 50), width=5)


def little_kenji(img, cx, cy, s=0.3, expr="smug"):
    kenji(img, cx, cy, s, expr, outfit="suit")
    kid_cap(img, cx, cy, s)


def kbox(d, cx, cy, s=1.0, sign=True):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-170, -60), P(170, -60), P(150, 120), P(-150, 120)], fill=CARD, width=6)
    d.poly([P(-170, -60), P(-230, -120), P(-120, -110)], fill=(220, 175, 120), width=5)
    d.poly([P(170, -60), P(230, -130), P(110, -110)], fill=(220, 175, 120), width=5)
    if sign:
        d.text(P(0, 50), "FREE KITTEN", int(36 * s), INK, font=ANTON)
        d.text(P(0, 95), "(bites)", int(24 * s), (150, 40, 40), font=ARCH)


def rain(img, seed=3, n=70, c=(220, 230, 255)):
    d = D(img)
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, 1080), rnd.uniform(0, 1900)
        d.line([(x, y), (x - 14, y + 60)], fill=c, width=3)


def couch(d, cx, cy):
    d.rect((cx - 420, cy - 160, cx + 420, cy + 40), fill=(120, 90, 170), width=7, r=40)
    d.rect((cx - 470, cy - 40, cx + 470, cy + 140), fill=(140, 110, 190), width=7, r=36)


def pigeon(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-50, -30), *P(50, 35)), fill=(150, 155, 170), width=5)
    d.ell((*P(25, -60), *P(65, -20)), fill=(150, 155, 170), width=5)
    d.poly([P(63, -42), P(85, -36), P(63, -32)], fill=Y, width=3)
    d.ell((*P(42, -48), *P(52, -38)), fill=INK, width=0, outline=None)


# ---------------------------------------------------------------- props per scene
def p_hook(img):
    washer(img, 650, 1180, 1.05, portal=True, spin=0.4)
    d = D(img)
    for (x, y, r) in ((420, 900, 30), (880, 960, 22), (500, 1430, 26), (860, 1420, 34)):
        sparkle(d, x, y, r, fill=CYAN)


def p_build(img):
    washer(img, 700, 1250, 0.75)
    d = D(img)
    d.rect((450, 720, 910, 1010), fill=WH, width=7, r=12)
    d.text((680, 765), "KENJI-TIME 1", 44, (110, 40, 200), font=ANTON)
    for i, (a, b) in enumerate([("body:", "mom's washer"), ("clock:", "a microwave"), ("fuel:", "400 energy drinks")]):
        d.text((560, 830 + i * 58), a, 26, INK, font=ARCH)
        d.text((760, 830 + i * 58), b, 26, (110, 40, 200), font=ARCH)
    for i in range(5):
        drink(d, 460 + i * 46, 1450, 0.8, c=((60, 220, 120), (255, 90, 60))[i % 2])


def p_plan(img):
    d = D(img)
    d.rect((600, 1120, 930, 1540), fill=(185, 140, 95), width=7, r=8)
    cat(img, 770, 1100, 0.32, "stare", acc=("glasses",))


def p_spin(img):
    washer(img, 540, 1080, 1.45, portal=True, spin=1.3)


def p_kid(img):
    d = D(img)
    d.rect((470, 820, 900, 1200), fill=WH, width=7, r=10)
    d.text((685, 880), "SCIENCE FAIR", 46, (40, 90, 200), font=ANTON)
    d.text((685, 950), "Is the moon cheese?", 28, INK, font=ARCH)
    d.ell((620, 990, 750, 1110), fill=(255, 230, 120), width=5)
    for (x, y) in ((660, 1030), (710, 1060), (650, 1080)):
        d.ell((x - 10, y - 10, x + 10, y + 10), fill=(230, 190, 70), width=3)
    d.text((685, 1160), "conclusion: YES", 30, R, font=ANTON)
    d.rect((640, 1200, 660, 1380), fill=(150, 110, 70), width=4)
    d.rect((710, 1200, 730, 1380), fill=(150, 110, 70), width=4)


def p_box(img):
    rain(img, 7)
    d = D(img)
    d.rect((0, 1480, 1080, 1920), fill=(110, 110, 125), width=0, outline=None)
    cat(img, 640, 1330, 0.2, "neutral")
    kbox(d, 640, 1400, 1.4)


def p_sneeze(img):
    d = D(img)
    kbox(d, 465, 1440, 2.0, sign=False)
    cat(img, 465, 1180, 0.62, "neutral")
    for (x, y, r) in ((180, 900, 40), (760, 880, 34), (130, 1250, 26), (800, 1220, 30)):
        sparkle(d, x, y, r, fill=WH)


def p_cave(img):
    rain(img, 11, 40)


def p_name(img):
    d = D(img)
    for (x, y, r) in ((560, 1100, 26), (840, 1150, 20)):
        sparkle(d, x, y, r, fill=WH)


def p_home(img):
    d = D(img)
    d.rect((620, 720, 900, 940), fill=(170, 220, 255), width=7, r=8)
    d.line([(760, 720), (760, 940)], width=6)
    couch(d, 465, 1520)


def p_mom(img):
    washer(img, 700, 1260, 0.8)
    d = D(img)
    for i, (x, y) in enumerate(((560, 1560), (620, 1600), (840, 1570), (900, 1610), (760, 1630))):
        drink(d, x, y, 0.9, c=((60, 220, 120), (255, 90, 60))[i % 2])


def p_end(img):
    washer(img, 800, 1170, 0.4, portal=True, spin=2.0)


S0 = scene(PORTAL, 3.2, ht=(255, 255, 255, 30), props=p_hook,
           kenji_=dict(cx=230, cy=1330, s=0.72, expr="shock"),
           items=[TS([("POV:", Y), ("THE WASHING", WH), ("MACHINE", WH), ("WORKS.", G)], 118, 0.05, 440)],
           fx=dict(zoom=(1.1, 1.0), shake=(0, 0.4, 16), speed=dict(cx=650, cy=1200, color=(160, 255, 255, 140), inner=300)))

scenes = [
    S0,
    scene(ROOM, 4.0, props=p_build, kenji_=dict(cx=230, cy=1470, s=0.48, expr="joy"),
          items=[B("THE BUILD", 0.05, xy=(270, 250), color=CYAN),
                 CS(["Mission: go back 10 years.", "Warn little Kenji."], 0.35, 470, 38)]),
    scene(((255, 205, 120), (230, 120, 60)), 3.4, props=p_plan,
          kenji_=dict(cx=260, cy=1380, s=0.62, expr="intense"),
          items=[CS(["The warning:"], 0.1, 300, 44),
                 BS(["Never.", "Trust.", "The cat."], 0.6, (360, 650), 48)],
          fx=dict(zoom=(1.0, 1.1))),
    scene(((15, 0, 40), (0, 40, 70)), 3.0, ht=(120, 255, 255, 40), props=p_spin,
          items=[CS(["Mochi presses START."], 0.1, 300, 42),
                 XS("SPIN CYCLE: 1,200 RPM", CYAN, 84, 0.9, (465, 1640 - 250), ang=-5, wob=5)],
          fx=dict(zoom=(1.0, 1.25), shake=(0.6, 3.0, 26), speed=dict(cx=540, cy=1120, color=(200, 255, 255, 170), inner=260))),
    scene(SEPIA, 4.2, ht=(150, 100, 60, 25), props=p_kid,
          front=lambda img: little_kenji(img, 270, 1180, 0.33, "smug"),
          items=[B("10 YEARS AGO", 0.05, xy=(290, 250), color=TAN),
                 CS(["Little Kenji. Age 12.", "Already confident.", "Already wrong."], 0.4, 500, 38)]),
    scene(SEPIA, 4.0, ht=(150, 100, 60, 25),
          kenji_=dict(cx=270, cy=1330, s=0.58, expr="shout"),
          front=lambda img: little_kenji(img, 720, 1250, 0.3, "neutral"),
          items=[BS(["Kid. I'm you.", "From the future."], 0.2, (330, 440), 42),
                 CS(['Kid: "Are we cool?"'], 1.7, 800, 38),
                 XS("...no.", WH, 120, 2.8, (300, 980), ang=-3)]),
    scene(RAIN, 4.0, props=p_box,
          front=lambda img: kenji(img, 200, 1500, 0.42, "intense"),
          items=[CS(["Then he sees it.", "The box."], 0.15, 330, 42),
                 BS(["Walk away.", "WALK. AWAY."], 1.6, (420, 700), 42, tail="left")]),
    scene(((255, 200, 215), (240, 150, 180)), 3.4, ht=(255, 255, 255, 40), props=p_sneeze,
          items=[CS(["The kitten sneezes."], 0.1, 300, 42),
                 XS("*achoo*", WH, 120, 1.3, (465, 560), ang=4)],
          fx=dict(zoom=(1.0, 1.12))),
    scene(((60, 60, 90), (30, 30, 50)), 3.8, props=p_cave,
          kenji_=dict(cx=330, cy=1330, s=0.62, expr="joy"),
          front=lambda img: (kbox(D(img), 330, 1560, 1.3, sign=False), cat(img, 330, 1450, 0.16, "happy"),
                             sweat(D(img), 560, 1150, 1.2)),
          items=[CS(["Future Kenji lasts", "4 seconds."], 0.15, 300, 42),
                 XS("MISSION FAILED", R, 116, 1.5, (465, 600), ang=-4, wob=3)],
          fx=dict(shake=(1.5, 2.3, 18))),
    scene(SEPIA, 4.0, ht=(150, 100, 60, 25), props=p_name,
          kenji_=dict(cx=260, cy=1380, s=0.52, expr="shock"),
          front=lambda img: (little_kenji(img, 700, 1240, 0.3, "joy"), cat(img, 700, 1440, 0.13, "happy")),
          items=[CS(['Kid: "I\'ll name him..."'], 0.15, 320, 40),
                 XS("MOCHI.", Y, 170, 1.4, (465, 620), ang=-3),
                 CS(["Oh no."], 2.6, 860, 44, bg=R, fg=WH)],
          fx=dict(zoom=(1.0, 1.06))),
    scene(ROOM, 4.6, props=p_home,
          kenji_=dict(cx=380, cy=1180, s=0.5, expr="smug"),
          front=lambda img: cat(img, 470, 1500, 0.3, "happy", acc=("crown",)),
          items=[B("TODAY", 0.05, xy=(220, 250), color=G),
                 CS(["Nothing changed.", "Still broke. Still has the cat."], 0.35, 450, 36),
                 CS(["Worth it."], 2.4, 650, 46, bg=Y)]),
    scene(((255, 120, 90), (190, 40, 60)), 3.0, props=p_mom,
          kenji_=dict(cx=230, cy=1450, s=0.48, expr="shock"),
          items=[CS(["MOM, from the laundry room:"], 0.1, 290, 36, bg=WH),
                 XS("WHO PUT 400 ENERGY", WH, 80, 0.5, (465, 520), ang=-3, wob=3),
                 XS("DRINKS IN MY WASHER", WH, 80, 0.7, (465, 640), ang=-3, wob=3)],
          fx=dict(shake=(0.5, 1.4, 20))),
]


def endcard30(dur=4.0):
    def front(img):
        cat(img, 760, 1430, 0.5, "smug", acc=("crown",))
    return scene(((10, 60, 80), (10, 15, 40)), dur, ht=(120, 255, 255, 30), props=p_end,
                 kenji_=dict(cx=320, cy=1420, s=0.6, expr="joy"), front=front,
                 items=[TS([("PART 31:", Y), ("KENJI'S LATE-", WH), ("NIGHT INFOMERCIAL", CYAN)], 100, 0.1, 440),
                        CS(["Follow. He's selling something."], 0.9, 840, 40, bg=(255, 70, 110), fg=WH, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (230, 230, 240))], 40, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 1000), pop=False)])


scenes.append(endcard30())


# ---------------------------------------------------------------- custom score for this episode
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=30):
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

    def env(n, k=6):
        e = np.exp(-np.linspace(0, k, n))
        na = max(1, int(0.005 * SR))
        e[:na] *= np.linspace(0, 1, na)
        return e

    def tone(f, dur, kind="sq", k=6):
        t = np.arange(int(dur * SR)) / SR
        ph = 2 * np.pi * f * t
        s = np.sign(np.sin(ph)) * 0.5 if kind == "sq" else (2 * ((f * t) % 1) - 1 if kind == "saw" else np.sin(ph))
        return s * env(len(t), k)

    def kick():
        t = np.arange(int(0.25 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(50 + 120 * np.exp(-t * 30)) / SR) * np.exp(-t * 14)

    def hat():
        n = int(0.05 * SR)
        return np.diff(np.concatenate([[0], rng.standard_normal(n)])) * np.exp(-np.linspace(0, 8, n)) * 0.25

    def snare():
        t = np.arange(int(0.18 * SR)) / SR
        return (rng.standard_normal(len(t)) * 0.5 + np.sin(2 * np.pi * 190 * t) * 0.5) * np.exp(-t * 22)

    def boom():
        t = np.arange(int(1.2 * SR)) / SR
        return (np.sin(2 * np.pi * np.cumsum(40 + 80 * np.exp(-t * 8)) / SR) * np.exp(-t * 3.5)
                + rng.standard_normal(len(t)) * np.exp(-t * 18) * 0.4)

    def whoosh(d=0.35):
        n = int(d * SR)
        s = rng.standard_normal(n)
        out = np.zeros(n)
        a = 0.0
        for i in range(n):
            a += (0.02 + 0.5 * i / n) * (s[i] - a)
            out[i] = a
        return out * np.sin(np.linspace(0, np.pi, n)) * 0.9

    # present day: bouncy 116 BPM groove in D
    beat = 60 / 116
    t, b = 0.0, 0
    bass = [0, 0, 12, 0, 7, 0, 10, 12]
    while t < tension[0] - 0.01:
        add(kick(), t, 0.8) if b % 2 == 0 else add(snare(), t, 0.4)
        add(hat(), t + beat / 2, 0.5)
        add(tone(note(38 + bass[b % 8]), beat * 0.8, "saw") * 0.2, t)
        if b % 2 == 0:
            add(tone(note(62 + (0, 4, 7, 9)[(b // 2) % 4]), beat * 0.9) * 0.1, t)
        b += 1
        t += beat
    # time travel: rising drone and an accelerating clock tick
    td = tension[1] - tension[0]
    tt = np.arange(int(td * SR)) / SR
    f = 70 * 4 ** (tt / td)
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + (2 * ((np.cumsum(f * 1.5) / SR) % 1) - 1) * 0.07)
        * np.linspace(0.2, 1, len(tt)), tension[0])
    t = tension[0]
    gap = 0.3
    while t < tension[1]:
        add(tone(2400, 0.03, "sine", 3) * 0.35, t)
        t += gap
        gap = max(0.05, gap * 0.85)
    # flashback: slow 84 BPM music box in C (I - vi - IV - V)
    fb0, fb1 = tension[1], twist
    beat = 60 / 84
    chords = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]
    t, b = fb0, 0
    while t < fb1 - 0.05:
        ch = chords[(b // 4) % 4]
        for k, m in enumerate((ch[0], ch[1], ch[2], ch[1] + 12)):
            add(tone(note(m + 12), beat * 0.9, "sine", 5) * 0.16, t + k * beat / 4)
        if b % 4 == 0:
            add(tone(note(ch[0] - 12), beat * 3.5, "sine", 2) * 0.22, t)
        b += 1
        t += beat
    # soft rain in the rain scenes
    for si in (6, 8):
        n = int((starts[si + 1] - starts[si]) * SR)
        r = rng.standard_normal(n)
        r = np.convolve(r, np.ones(30) / 30, mode="same")
        add(r * 0.5 * np.minimum(1, np.linspace(0, 6, n)) * np.minimum(1, np.linspace(6, 0, n)), starts[si])
    # mission failed: sad trombone
    add(boom(), fail, 0.8)
    for i, (m, dd) in enumerate([(58, 0.4), (57, 0.4), (56, 0.4), (55, 1.2)]):
        n = int(dd * SR)
        tq = np.arange(n) / SR
        fr = np.ones(n) * note(m) * (1 + (0.012 * np.sin(2 * np.pi * 6 * tq) if i == 3 else 0))
        s = 2 * ((np.cumsum(fr) / SR) % 1) - 1
        s *= np.minimum(1, tq / 0.04) * np.minimum(1, (dd - tq) / 0.1)
        add(s * 0.2, fail + 0.5 + i * 0.42)
    # back home: warm 100 BPM groove in F major
    beat = 60 / 100
    t, b = twist, 0
    while t < end - 0.3:
        add(kick(), t, 0.7) if b % 2 == 0 else add(snare(), t, 0.35)
        add(hat(), t, 0.3)
        add(hat(), t + beat / 2, 0.45)
        add(tone(note(41 + (0, 0, 7, 9, 5, 5, 7, 4)[b % 8]), beat * 0.85, "saw") * 0.2, t)
        add(tone(note(65 + (0, 4, 7, 12, 9, 7, 4, 2)[b % 8]), beat * 0.5) * 0.1, t)
        b += 1
        t += beat
    for s in starts[1:]:
        add(whoosh(), s - 0.2, 0.6)
    add(boom(), 0.0, 1.0)
    for t in booms:
        add(boom(), t, 1.0)
    for t in dings:
        add(tone(1568, 0.5, "sine") * 0.5 + tone(2093, 0.5, "sine") * 0.35, t)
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
    # tension = the spin cycle (3), fail = MISSION FAILED (8), twist = back home (10)
    run("ep30", scenes, tension_idx=3, fail_idx=8, twist_idx=10,
        dings=[(7, 1.3), (9, 1.4), (10, 2.4)], booms=[(11, 0.5)],
        check="--check" in sys.argv)
