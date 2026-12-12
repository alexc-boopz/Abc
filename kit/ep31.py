import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run

# Part 31: the late-night infomercial. FORMAT: Infomercial. Ending: mom wins.
STUDIO = ((255, 60, 170), (40, 10, 110))
TEAL = ((20, 210, 200), (10, 60, 110))
GREY = ((200, 200, 200), (110, 110, 115))
GOLD = ((255, 220, 70), (255, 120, 30))
HOT = (255, 60, 170)
CY = (80, 245, 255)
FUR = (250, 236, 215)


def scanlines(img, a=40):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    for y in range(0, img.size[1], 8):
        dr.rectangle([0, y, img.size[0], y + 3], fill=(0, 0, 0, a))
    img.alpha_composite(ov) if img.mode == "RGBA" else img.paste(ov, (0, 0), ov)


def live_bug(d, label="LIVE  3:00 AM"):
    d.rect((40, 60, 420, 130), fill=(220, 30, 40), width=5, r=12)
    d.ell((62, 80, 92, 110), fill=WH, width=0, outline=None)
    d.text((250, 95), label, 38, WH, font=ANTON)


def hotline(d, y=150):
    d.rect((40, y, 900, y + 70), fill=Y, width=5, r=10)
    d.text((470, y + 35), "CALL NOW  1-800-KENJI", 40, INK, font=ANTON)


def roller(d, cx, cy, s=1.0, ang=0, furry=0):
    P = lambda x, y: (cx + (x * math.cos(ang) - y * math.sin(ang)) * s, cy + (x * math.sin(ang) + y * math.cos(ang)) * s)
    # handle
    d.line([P(0, 60), P(0, 330)], fill=INK, width=int(40 * s) + 10)
    d.line([P(0, 60), P(0, 330)], fill=(230, 50, 60), width=int(40 * s))
    d.line([P(-150, 60), P(0, 60)], fill=INK, width=int(14 * s) + 2)
    # roller drum with duct tape
    d.poly([P(-260, -40), P(260, -40), P(260, 60), P(-260, 60)], fill=(170, 175, 185), width=6)
    for k in range(-240, 260, 70):
        d.line([P(k, -40), P(k + 30, 60)], fill=(130, 135, 145), width=max(3, int(6 * s)))
    if furry:
        rnd = random.Random(furry)
        for _ in range(26):
            x, y = rnd.uniform(-250, 250), rnd.uniform(-35, 55)
            px, py = P(x, y)
            q = 22 * s
            d.ell((px - q, py - q, px + q, py + q), fill=FUR, width=3)


def tuft(d, x, y, r=18):
    d.ell((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=FUR, width=3)
    d.line([(x - r, y), (x - r - 12, y - 8)], width=3)
    d.line([(x + r, y), (x + r + 12, y - 6)], width=3)


def pigeon(d, cx, cy, s=1.0, shades=False):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-110, -60), *P(110, 80)), fill=(150, 155, 170), width=6)
    d.ell((*P(40, -150), *P(150, -40)), fill=(150, 155, 170), width=6)
    d.poly([P(145, -100), P(200, -88), P(145, -76)], fill=Y, width=4)
    d.ell((*P(90, -118), *P(112, -96)), fill=INK, width=0, outline=None)
    d.line([P(-30, 80), P(-40, 140)], fill=(255, 140, 120), width=8)
    d.line([P(30, 80), P(40, 140)], fill=(255, 140, 120), width=8)
    if shades:
        d.rect((*P(70, -125), *P(150, -92)), fill=(15, 15, 20), width=4, r=8)


def furball(img, cx, cy, r):
    d = D(img)
    rnd = random.Random(31)
    for k in range(70):
        a = rnd.uniform(0, 2 * math.pi)
        rr = r * rnd.uniform(0.6, 1.0)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        q = rnd.uniform(40, 80)
        d.ell((x - q, y - q, x + q, y + q), fill=FUR, width=4)
    d.ell((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), fill=FUR, width=0, outline=None)
    # angry eyes peeking out
    for sx in (-1, 1):
        d.ell((cx + sx * 70 - 28, cy - 70, cx + sx * 70 + 28, cy - 14), fill=(120, 190, 90), width=5)
        d.ell((cx + sx * 70 - 6, cy - 64, cx + sx * 70 + 6, cy - 20), fill=INK, width=0, outline=None)
        d.line([(cx + sx * 70 - 34, cy - 80 + sx * -10), (cx + sx * 70 + 34, cy - 80 + sx * 10)], width=8)


def phone(d, cx, cy, s=1.0, caller="MOM"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-110, -200), *P(110, 200)), fill=(30, 30, 40), width=7, r=int(30 * s))
    d.rect((*P(-92, -170), *P(92, 160)), fill=(60, 200, 120), width=0, outline=None, r=int(14 * s))
    d.text(P(0, -110), "INCOMING", int(30 * s), WH, font=ANTON)
    d.text(P(0, -40), caller, int(64 * s), WH, font=ANTON)
    for k in (1, 2):
        d.arc((*P(-110 - 40 * k, -230 - 40 * k), *P(110 + 40 * k, -30 + 40 * k)), 230, 310, fill=Y, width=8)


def shipbox(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-230, -150), *P(230, 170)), fill=(200, 150, 95), width=7, r=6)
    d.line([P(-230, -40), P(230, -40)], fill=(160, 110, 60), width=10)
    d.rect((*P(-150, 10), *P(150, 120)), fill=WH, width=5, r=6)
    d.text(P(0, 45), "RETURN TO:", int(28 * s), INK, font=ARCH)
    d.text(P(0, 92), "SENDER", int(40 * s), R, font=ANTON)


# ---------------------------------------------------------------- props per scene
def p_hook(img):
    d = D(img)
    live_bug(d)
    roller(d, 700, 1130, 0.75, ang=0.5)
    for (x, y) in ((180, 1150), (300, 1300), (120, 1420), (420, 1180), (360, 1460)):
        tuft(d, x, y, 22)
    hotline(d)
    scanlines(img)


def p_before(img):
    d = D(img)
    d.rect((40, 60, 360, 130), fill=(80, 80, 85), width=5, r=12)
    d.text((200, 95), "BEFORE", 44, WH, font=ANTON)
    rnd = random.Random(5)
    for _ in range(30):
        tuft(d, rnd.uniform(60, 880), rnd.uniform(700, 1560), rnd.uniform(12, 24))
    scanlines(img, 55)


def p_intro(img):
    d = D(img)
    for k in range(14):
        a = k * math.pi / 7
        d.poly([(560, 1150), (560 + 900 * math.cos(a), 1150 + 900 * math.sin(a)),
                (560 + 900 * math.cos(a + 0.18), 1150 + 900 * math.sin(a + 0.18))],
               fill=(255, 240, 150), outline=None, width=0)
    roller(d, 560, 1050, 1.15, ang=-0.25)
    for (x, y, r) in ((230, 900, 34), (860, 980, 28), (300, 1380, 26), (840, 1360, 36)):
        sparkle(d, x, y, r, fill=WH)
    scanlines(img, 25)


def p_testi(img):
    d = D(img)
    d.rect((80, 1250, 880, 1300), fill=(120, 80, 60), width=5, r=4)
    pigeon(d, 470, 1110, 1.5, shades=True)
    live_bug(d, "TESTIMONIAL")
    scanlines(img)


def p_price(img):
    d = D(img)
    live_bug(d)
    hotline(d)
    scanlines(img)


def p_more(img):
    d = D(img)
    for i in range(4):
        for j in range(3):
            roller(d, 230 + j * 230, 1500 - i * 110, 0.38, ang=0)
    scanlines(img)


def p_fine(img):
    d = D(img)
    d.rect((30, 230, 930, 1560), fill=(15, 15, 30), width=0, outline=None)
    scanlines(img, 30)


def p_demo(img):
    d = D(img)
    live_bug(d, "LIVE DEMO")
    d.rect((140, 1350, 930, 1420), fill=(120, 80, 60), width=6, r=6)
    scanlines(img)


def p_fail(img):
    furball(img, 560, 1080, 330)
    d = D(img)
    hotline(d)
    roller(d, 640, 1260, 0.6, ang=0.7, furry=3)
    live_bug(d, "LIVE ...STILL")
    scanlines(img)


def p_ring(img):
    d = D(img)
    phone(d, 690, 1130, 1.05, "UNKNOWN")
    hotline(d)
    scanlines(img)


def p_mom(img):
    d = D(img)
    phone(d, 700, 1150, 1.05, "MOM")
    scanlines(img)


def p_return(img):
    d = D(img)
    scanlines(img, 30)


def p_end(img):
    d = D(img)
    roller(d, 790, 1080, 0.45, ang=0.9, furry=7)
    scanlines(img, 25)


def fine_print():
    lines = ["*does not work on cats.", "*was only tested on a cat.", "*the cat was not consulted.",
             "*Kenji is not a scientist.", "*or a salesman.", "*'9000' is not a number we checked.",
             "*no refunds. (see refunds.)", "*product may be a paint roller.", "*it is a paint roller."]
    tb = text_block([(l, (230, 230, 240)) for l in lines], 40, font=ARCH, stroke=0, shadow=False, maxw=840, gap=20)
    return tb


S0 = scene(STUDIO, 3.0, ht=(255, 255, 255, 25), props=p_hook,
           kenji_=dict(cx=270, cy=1250, s=0.62, expr="shout", outfit="suit"),
           items=[TS([("IS YOUR CAT", WH), ("RUINING", Y), ("YOUR LIFE?", WH)], 128, 0.05, 470),
                  XS("$19.99", G, 120, 0.6, (700, 820), ang=-8, wob=6)],
           fx=dict(zoom=(1.12, 1.0), shake=(0, 0.35, 14), speed=dict(cx=540, cy=1100, color=(255, 200, 255, 120), inner=320)))

scenes = [
    S0,
    scene(GREY, 3.4, props=p_before,
          kenji_=dict(cx=330, cy=1320, s=0.6, expr="shock"),
          front=lambda img: cat(img, 700, 1420, 0.36, "smug"),
          items=[CS(["Has this ever", "happened to you?"], 0.15, 330, 46),
                 XS("*sweater: 80% cat*", WH, 70, 1.5, (465, 620), ang=3, wob=3)]),
    scene(GOLD, 3.8, props=p_intro,
          items=[B("INTRODUCING", 0.05, xy=(300, 230), color=CY),
                 TS([("THE FUR-B-GONE", WH), ("9000", HOT)], 116, 0.35, 470),
                 CS(["(a paint roller with tape on it)"], 2.0, 1500 - 40, 32, bg=WH)],
          fx=dict(zoom=(1.0, 1.1))),
    scene(TEAL, 3.6, props=p_testi,
          items=[CS(["REAL customer review:"], 0.1, 260, 40, bg=Y),
                 XS('"coo."', WH, 150, 0.8, (465, 560), ang=-3),
                 CS(["paid in 3 breadcrumbs"], 2.0, 1400, 34, bg=WH)]),
    scene(STUDIO, 3.4, props=p_price,
          kenji_=dict(cx=270, cy=1320, s=0.55, expr="intense", outfit="suit"),
          items=[CS(["Only..."], 0.1, 260, 46),
                 XS("$19.99", WH, 140, 0.45, (560, 560), ang=-5, wob=3),
                 XS("NOW $9.99", G, 120, 1.6, (580, 820), ang=4, wob=6)],
          fx=dict(shake=(1.6, 2.2, 14))),
    scene(((255, 150, 40), (200, 30, 60)), 3.6, props=p_more,
          kenji_=dict(cx=300, cy=1000, s=0.5, expr="joy", outfit="suit"),
          items=[XS("BUT WAIT...", WH, 120, 0.05, (465, 300), ang=-4),
                 XS("THERE'S MORE!", Y, 120, 0.7, (465, 470), ang=3),
                 CS(["Order now: get a 2nd one FREE", "(he made 40,000)"], 1.8, 640, 34, bg=WH)],
          fx=dict(zoom=(1.0, 1.08))),
    scene(((10, 10, 25), (25, 10, 40)), 2.6, props=p_fine,
          items=[B("FINE PRINT", 0.05, xy=(280, 300), color=R),
                 dict(img=fine_print(), t=0.25, xy=(465, 900), pop=False)]),
    scene(TEAL, 3.4, props=p_demo,
          kenji_=dict(cx=260, cy=1240, s=0.55, expr="smug", outfit="suit"),
          front=lambda img: (cat(img, 700, 1180, 0.4, "stare"), roller(D(img), 560, 980, 0.45, ang=1.2)),
          items=[CS(["Live on air. One roll.", "Watch closely."], 0.1, 290, 42),
                 XS("*roll*", WH, 90, 1.6, (465, 560), ang=-6),
                 XS("*roll*", WH, 90, 2.4, (520, 680), ang=6)],
          fx=dict(zoom=(1.0, 1.15))),
    scene(((40, 0, 30), (10, 0, 10)), 3.8, ht=(255, 60, 120, 35), props=p_fail,
          front=lambda img: kenji(img, 220, 1430, 0.42, "shock", outfit="suit"),
          items=[XS("STATIC: 9000%", Y, 100, 0.15, (465, 270), ang=-4, wob=5),
                 CS(["Kenji is now stuck", "to the cat."], 1.1, 470, 40),
                 XS("CALLS: 0", R, 110, 2.2, (465, 640), ang=3, wob=3)],
          fx=dict(shake=(0.1, 1.2, 26), zoom=(1.15, 1.0))),
    scene(STUDIO, 3.2, props=p_ring,
          kenji_=dict(cx=250, cy=1280, s=0.55, expr="joy", outfit="suit"),
          items=[CS(["Then... the hotline rings."], 0.1, 280, 40),
                 XS("A CALLER!!", G, 130, 1.0, (465, 470), ang=-4, wob=5)]),
    scene(((255, 230, 240), (255, 170, 200)), 4.0, props=p_mom,
          kenji_=dict(cx=250, cy=1300, s=0.55, expr="shock", outfit="suit"),
          items=[BS(["Hi sweetie.", "Can I return", "my son?"], 0.3, (500, 440), 44, tail="right"),
                 CS(["Kenji: \"...30-day", "money-back guarantee.\""], 2.3, 860, 36, bg=Y)]),
    scene(((120, 200, 255), (60, 110, 200)), 3.6, props=p_return,
          front=lambda img: (kenji(img, 440, 1150, 0.38, "neutral"), shipbox(D(img), 440, 1390, 1.25),
                             cat(img, 640, 1150, 0.22, "smug", acc=("crown",))),
          items=[XS("SOLD.", G, 150, 0.1, (465, 300), ang=-5),
                 CS(["Mom got her refund.", "The cat got the roller."], 0.9, 520, 38)],
          fx=dict(zoom=(1.0, 1.06))),
]


def endcard31(dur=3.8):
    return scene(((30, 10, 60), (255, 60, 170)), dur, ht=(255, 255, 255, 25), props=p_end,
                 kenji_=dict(cx=300, cy=1420, s=0.58, expr="smug", outfit="suit"),
                 front=lambda img: cat(img, 720, 1440, 0.42, "stare", acc=("glasses",)),
                 items=[TS([("PART 32:", Y), ("MOCHI'S", WH), ("SECRET DIARY", CY)], 108, 0.1, 440),
                        CS(["Follow. The cat is writing it down."], 0.9, 820, 36, bg=CY, fg=INK, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (240, 230, 245))], 38, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 960), pop=False)])


scenes.append(endcard31())


# ---------------------------------------------------------------- custom score: cheesy infomercial jingle
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=31):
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

    def brass(m, dur):
        t = np.arange(int(dur * SR)) / SR
        s = sum((2 * ((note(m) * d * t) % 1) - 1) for d in (1, 1.004, 0.996)) / 3
        return s * np.minimum(1, t / 0.03) * np.exp(-t * 3)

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

    def whoosh(d=0.3):
        n = int(d * SR)
        s = rng.standard_normal(n)
        out = np.zeros(n)
        a = 0.0
        for i in range(n):
            a += (0.02 + 0.5 * i / n) * (s[i] - a)
            out[i] = a
        return out * np.sin(np.linspace(0, np.pi, n)) * 0.9

    def ring(t0, dur):
        t = t0
        while t < t0 + dur:
            for k in range(8):
                add(tone(1300 if k % 2 else 1000, 0.05, "sq", 1) * 0.25, t + k * 0.05)
            t += 0.8

    # infomercial jingle: 148 BPM in Bb, brass stabs on the 1 and the "and of 2"
    beat = 60 / 148
    t, b = 0.0, 0
    bass = [0, 0, 7, 0, 5, 0, 7, 9]
    prog = [(0, 4, 7), (5, 9, 12), (7, 11, 14), (5, 9, 12)]
    while t < tension[0] - 0.01:
        add(kick(), t, 0.85) if b % 2 == 0 else add(snare(), t, 0.45)
        add(hat(), t + beat / 2, 0.55)
        add(tone(note(34 + bass[b % 8]), beat * 0.8, "saw") * 0.22, t)
        if b % 4 in (0, 1):
            ch = prog[(b // 4) % 4]
            off = 0 if b % 4 == 0 else beat / 2
            for m in ch:
                add(brass(58 + m, beat * 0.5) * 0.07, t + off)
        b += 1
        t += beat
    # live demo: music drops to a tiptoe pizzicato and a drum roll
    td = tension[1] - tension[0]
    t = tension[0]
    k = 0
    while t < tension[1] - 0.05:
        add(tone(note((62, 65, 62, 69)[k % 4]), 0.15, "sine", 9) * 0.3, t)
        t += 0.3
        k += 1
    nroll = int(1.2 * SR)
    roll = rng.standard_normal(nroll) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 18 * np.arange(nroll) / SR)))
    add(roll * np.linspace(0.05, 0.35, nroll), tension[1] - 1.2)
    # fail: boom, static hiss and a sinking slide whistle
    add(boom(), fail, 1.1)
    nh = int(1.6 * SR)
    add(rng.standard_normal(nh) * np.exp(-np.linspace(0, 3, nh)) * 0.25, fail + 0.1)
    ns = int(1.4 * SR)
    fsl = np.linspace(1400, 180, ns)
    add(np.sin(2 * np.pi * np.cumsum(fsl) / SR) * 0.3 * np.minimum(1, np.linspace(4, 0, ns)), fail + 0.9)
    # phone ring at the twist, then a sweet slow jingle reprise for mom (96 BPM in Eb)
    ring(twist + 0.1, 2.2)
    beat = 60 / 96
    t, b = twist + 2.6, 0
    while t < end - 0.3:
        add(kick(), t, 0.6) if b % 2 == 0 else add(snare(), t, 0.3)
        add(hat(), t + beat / 2, 0.4)
        add(tone(note(39 + (0, 0, 7, 5)[b % 4]), beat * 0.85, "saw") * 0.18, t)
        add(tone(note(63 + (0, 4, 7, 12, 7, 4, 2, 4)[b % 8]), beat * 0.5, "sine") * 0.18, t)
        b += 1
        t += beat
    for s in starts[1:]:
        add(whoosh(), s - 0.18, 0.55)
    add(boom(), 0.0, 1.0)
    for t in booms:
        add(boom(), t, 0.9)
    for t in dings:
        add(tone(1568, 0.5, "sine") * 0.5 + tone(2093, 0.5, "sine") * 0.35, t)
    # cash-register ka-ching on SOLD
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
    # tension = live demo (7), fail = furball (8), twist = phone rings (9)
    run("ep31", scenes, tension_idx=7, fail_idx=8, twist_idx=9,
        dings=[(4, 1.6), (5, 0.7), (11, 0.1), (11, 0.25)], booms=[(10, 2.3)],
        check="--check" in sys.argv)
