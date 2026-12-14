import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run
from ep33 import pigeon, window
from ep35 import curb_box, house, gerald, HAND

# Part 36: Homeless (+1 cat). FORMAT: You decide (two-choice cliffhanger, comments pick Part 37).
# Pays off Part 35's tease. Built on the Dec 14 research playbook (kit/README.md "What works"):
# - our analytics: most feed viewers swipe in the first seconds, and half the rest leave at
#   5-8 s when old episodes switched from the hook to a setup scene. So: no setup scene,
#   motion + faces in frame 1, a new beat every ~2 s, a gag landing inside the 5-8 s window.
# - standalone for new viewers (no "Part 36" in the hook), ~21 s, little text, a comment
#   question at the end, and the last shot matches the first so the Short loops.
RAINY = ((70, 85, 125), (25, 30, 55))
HOTEL = ((40, 30, 70), (10, 8, 25))
PARK = ((40, 60, 90), (10, 15, 35))
WINDY = ((120, 140, 170), (50, 60, 85))
PHONE = ((255, 120, 170), (120, 30, 110))
CHOICE = ((30, 25, 45), (8, 5, 15))
A_COL = (90, 200, 255)
B_COL = (255, 190, 60)


# ---------------------------------------------------------------- sprites (moving picture items)
def sprite(fn, w, h):
    im = Image.new("RGBA", (w * K, h * K), (0, 0, 0, 0))
    fn(im)
    return im.resize((w, h), Image.LANCZOS)


def S(img, t, xy, to=None, mt=0.5, until=None, pop=False):
    it = dict(img=img, t=t, xy=xy, pop=pop, sprite=True)
    if to:
        it.update(to=to, mt=mt)
    if until:
        it["until"] = until
    return it


def hoodie_spr():
    def f(im):
        d = D(im)
        d.poly([(30, 60), (90, 20), (150, 20), (210, 60), (230, 210), (10, 210)], fill=(255, 110, 60), width=6)
        d.ell((85, 5, 155, 55), fill=(220, 80, 40), width=5)
    return sprite(f, 240, 230)


def lambo_spr():
    def f(im):
        d = D(im)
        d.poly([(10, 70), (40, 35), (120, 25), (170, 45), (190, 70)], fill=(255, 200, 30), width=5)
        d.ell((30, 60, 70, 100), fill=INK, width=0)
        d.ell((130, 60, 170, 100), fill=INK, width=0)
    return sprite(f, 200, 105)


def mochi_spr(expr="neutral", s=0.33, acc=()):
    w, h = int(620 * s), int(640 * s)
    return sprite(lambda im: cat(im, w / 2, h * 0.47, s, expr, acc=acc), w, h)


def box_spr(lbl="KENJI TOWER"):
    def f(im):
        d = D(im)
        d.rect((10, 10, 290, 190), fill=(205, 150, 90), width=6, r=4)
        d.text((150, 100), lbl, 34, INK, font=HAND)
    return sprite(f, 300, 200)


def rain(d, seed=36, n=90, col=(200, 215, 255)):
    rr = random.Random(seed)
    for _ in range(n):
        x, y = rr.uniform(0, 1080), rr.uniform(0, 1900)
        d.line([(x, y), (x - 10, y + 46)], fill=col, width=3)


def rain_layer(seed):
    im = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0))
    rain(D(im), seed, 70, (220, 230, 255))
    return im.resize((W, H), Image.BILINEAR)


def rain_items(dur, step=0.2):
    """Three rain layers that cycle so the rain actually falls."""
    out, t, k = [], 0.0, 0
    while t < dur:
        out.append(dict(img=RAIN_L[k % 3], t=t, xy=(540, 960), pop=False, sprite=True, until=t + step))
        t += step
        k += 1
    return out


RAIN_L = [rain_layer(100 + i) for i in range(3)]


def street(d):
    house(d)
    d.rect((0, 1180, 1080, 1920), fill=(95, 100, 115), width=0, outline=None)
    d.rect((0, 1180, 1080, 1230), fill=(170, 170, 180), width=5)
    for k in range(6):   # puddles
        d.ell((60 + k * 170, 1600 + (k % 2) * 90, 200 + k * 170, 1640 + (k % 2) * 90), fill=(130, 150, 190), width=0, outline=None)


def curb_front(expr="shock", mochi="neutral"):
    def f(img):
        kenji(img, 360, 1130, 0.36, expr)
        curb_box(D(img), 450, 1390)
        cat(img, 700, 1250, 0.33, mochi)
    return f


def hotel_bldg(d):
    d.rect((140, 260, 940, 1300), fill=(150, 60, 70), width=8)
    for j in range(3):
        for i in range(4):
            d.rect((200 + i * 185, 420 + j * 170, 300 + i * 185, 520 + j * 170), fill=(255, 225, 140), width=5)
    d.rect((130, 180, 950, 290), fill=(40, 30, 40), width=7, r=10)
    d.text((540, 235), "HOTEL", 80, (255, 210, 80), font=ANTON)
    d.rect((420, 1000, 660, 1300), fill=(60, 35, 30), width=7)     # door
    d.rect((0, 1300, 1080, 1920), fill=(60, 60, 75), width=0, outline=None)


def bench(d, y=1260):
    d.rect((80, y, 1000, y + 60), fill=(150, 100, 60), width=7, r=10)
    d.rect((80, y - 140, 1000, y - 90), fill=(150, 100, 60), width=7, r=10)
    for x in (170, 910):
        d.rect((x - 20, y + 60, x + 20, y + 260), fill=(60, 60, 70), width=6)
    d.line([(980, 300), (980, y + 260)], fill=(70, 70, 80), width=14)       # lamp post
    d.ell((930, 240, 1030, 330), fill=(255, 240, 170), width=6)


def phone_big(d, cx, cy):
    d.rect((cx - 230, cy - 400, cx + 230, cy + 400), fill=(30, 30, 40), width=8, r=50)
    d.rect((cx - 200, cy - 340, cx + 200, cy + 330), fill=(240, 245, 255), width=4, r=20)


def nest(d, cx, cy):
    d.ell((cx - 230, cy - 60, cx + 230, cy + 90), fill=(150, 110, 60), width=7)
    for k in range(9):
        d.line([(cx - 220 + k * 50, cy - 40), (cx - 180 + k * 50, cy + 70)], fill=(110, 80, 40), width=8)
    d.ell((cx - 170, cy - 90, cx + 170, cy + 10), fill=(120, 90, 50), width=6)


def mansion(d, cx, cy):
    d.rect((cx - 220, cy - 160, cx + 220, cy + 160), fill=(240, 235, 220), width=7)
    d.poly([(cx - 250, cy - 160), (cx, cy - 300), (cx + 250, cy - 160)], fill=(90, 100, 140), width=7)
    for i in range(4):
        d.rect((cx - 190 + i * 100, cy - 100, cx - 130 + i * 100, cy + 160), fill=(255, 255, 255), width=5)
    d.rect((cx - 40, cy + 40, cx + 40, cy + 160), fill=(110, 70, 50), width=5)


# ---------------------------------------------------------------- scene props
def p_curb(img):
    d = D(img)
    street(d)
    rain(d, 3)


def p_hotel(img):
    d = D(img)
    hotel_bldg(d)
    rain(d, 5, 50)


def f_hotel(img):
    kenji(img, 830, 1250, 0.33, "shock")


def p_bench(img):
    d = D(img)
    bench(d)
    rain(d, 7, 50)


def f_bench(img):
    d = D(img)
    pigeon(d, 560, 1170, 0.95, flip=False, band=False, mask=True)
    d.rect((300, 1230, 820, 1290), fill=(90, 160, 255), width=6, r=20)     # tiny blanket
    kenji(img, 170, 1240, 0.3, "shock")


def p_tower(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(95, 100, 115), width=0, outline=None)
    for k in range(10):                     # wind streaks
        y = 200 + k * 110
        d.line([(60 + (k % 3) * 80, y), (420 + (k % 3) * 80, y - 30)], fill=(230, 240, 255), width=6)


def p_phone(img):
    d = D(img)
    phone_big(d, 465, 900)


def p_choice(img):
    d = D(img)
    d.rect((0, 0, 540, 1920), fill=(20, 60, 100), width=0, outline=None)
    d.rect((540, 0, 1080, 1920), fill=(110, 70, 10), width=0, outline=None)
    d.line([(540, 0), (540, 1920)], fill=WH, width=10)
    nest(d, 270, 1000)
    pigeon(d, 270, 900, 0.6, flip=False, band=False)
    mansion(d, 760, 980)


def f_choice(img):
    gerald(img, 760, 1330, 0.4)


# ---------------------------------------------------------------- scenes
# 0 hook (2.2 s): mid-action, no title card. Door slam, his stuff flies into the box, rain falls.
hook_items = rain_items(2.2) + [
    S(hoodie_spr(), 0.0, (930, 520), to=(380, 1300), mt=0.55, until=0.6),
    S(lambo_spr(), 0.35, (950, 520), to=(560, 1290), mt=0.55, until=0.95),
    dict(XS("MOM KICKED HIM OUT", WH, 92, 0.0, (465, 230), ang=-3, wob=2, maxw=840), pop=False),
    CS(["his cat came too."], 0.9, 390, 46, bg=(255, 200, 120)),
]
scenes = [
    scene(RAINY, 2.2, props=p_curb, front=curb_front("shock", "neutral"), items=hook_items,
          fx=dict(zoom=(1.4, 1.15), shake=(0.0, 0.35, 16), flash=False)),
    # 1 (2.0 s): "I have a plan." / he has $3
    scene(RAINY, 2.0, props=p_curb, front=curb_front("smug", "stare"),
          items=rain_items(2.0) + [BS(["Relax.", "I have a plan."], 0.05, (330, 420), 44, tail="left"),
                                   XS("he has $3.", Y, 96, 1.0, (465, 700), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.06))),
    # 2 (2.6 s): hotel, pets free, humans $200 -> Mochi walks in alone (gag lands at ~5-7 s)
    scene(HOTEL, 2.6, props=p_hotel, front=f_hotel,
          items=rain_items(2.6, 0.25) + [
              CS(["PETS: FREE", "HUMANS: $200"], 0.05, 420, 50, bg=WH),
              S(mochi_spr("smug", 0.3), 0.5, (760, 1350), to=(540, 1200), mt=0.9, until=1.5),
              XS("*door closes*", WH, 70, 1.5, (465, 700), ang=-4, wob=3)],
          fx=dict(shake=(1.5, 1.8, 12))),
    # 3 (2.0 s): park bench taken by the pigeon (sleep mask)
    scene(PARK, 2.0, props=p_bench, front=f_bench,
          items=[CS(["the bench?"], 0.05, 380, 46, bg=WH),
                 XS("TAKEN.", (255, 120, 200), 120, 0.8, (465, 620), ang=-5, wob=3)]),
    # 4 (2.6 s): builds a cardboard tower, the wind takes it; Mochi sleeps in the last box
    scene(WINDY, 2.6, props=p_tower,
          front=lambda img: kenji(img, 250, 1300, 0.36, "joy"),
          items=[XS("KENJI TOWER", WH, 90, 0.05, (465, 300), ang=-3, wob=2),
                 S(box_spr(), 0.05, (640, 1250), to=(1300, 700), mt=0.6, until=1.4),
                 S(box_spr("FLOOR 2"), 0.05, (640, 1050), to=(1350, 400), mt=0.5, until=1.4),
                 S(box_spr("PENTHOUSE"), 0.05, (640, 850), to=(1400, 150), mt=0.45, until=1.4),
                 XS("*WHOOSH*", WH, 90, 0.7, (520, 620), ang=8, wob=4),
                 S(box_spr("(Mochi's)"), 1.4, (690, 1420)),
                 S(mochi_spr("happy", 0.24), 1.4, (690, 1300))],
          fx=dict(shake=(0.6, 1.1, 14))),
    # 5 (2.4 s): two offers arrive
    scene(PHONE, 2.4, props=p_phone,
          front=lambda img: kenji(img, 830, 1450, 0.3, "shock"),
          items=[XS("2 OFFERS", Y, 110, 0.05, (465, 260), ang=-3, wob=2),
                 CS(["THE PIGEON:", "\"my nest. 1 bread/day.\""], 0.5, 760, 38, bg=(210, 240, 255)),
                 CS(["GERALD (ex-mayor):", "\"be my butler.\""], 1.2, 1010, 38, bg=(255, 235, 190))]),
    # 6 (3.4 s): you decide
    scene(CHOICE, 3.4, props=p_choice, front=f_choice,
          items=[XS("A", A_COL, 170, 0.05, (250, 300), wob=3),
                 XS("B", B_COL, 170, 0.25, (700, 300), wob=3),
                 CS(["pigeon roommate"], 0.4, 520, 34, bg=WH, x=260, maxw=400),
                 CS(["Gerald's butler"], 0.6, 520, 34, bg=WH, x=690, maxw=400),
                 XS("YOU DECIDE.", WH, 100, 1.3, (465, 690), ang=-3, wob=3)],
          fx=dict(zoom=(1.0, 1.05))),
    # 7 (3.0 s): back to the curb (matches the first frame, so the Short loops)
    scene(RAINY, 3.0, props=p_curb, front=curb_front("shock", "stare"),
          items=rain_items(3.0) + [
              XS("A or B?", WH, 130, 0.05, (465, 260), ang=-3, wob=3),
              CS(["comment below.", "winner = next episode."], 0.5, 450, 46, bg=Y, maxw=700),
              dict(img=text_block([("not financial advice.", (230, 230, 245))], 32, font=ARCH, stroke=4,
                                  shadow=False, maxw=700), t=1.2, xy=(SX, 600), pop=False)],
          fx=dict(zoom=(1.0, 1.1))),
]


# ---------------------------------------------------------------- custom score: rainy pizzicato, 104 BPM, A minor
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=36):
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

    def pizz(m, dur=0.35):
        t = np.arange(int(dur * SR)) / SR
        f = note(m)
        s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.1 * np.sin(6 * np.pi * f * t)
        return s * np.exp(-t * 11) * np.minimum(1, t / 0.002)

    def tuba(m, dur):
        t = np.arange(int(dur * SR)) / SR
        ph = note(m) * t
        s = (2 * (ph % 1) - 1) * 0.5 + np.sin(2 * np.pi * ph) * 0.5
        return s * np.minimum(1, t / 0.02) * np.exp(-t * 3)

    def thud():
        t = np.arange(int(0.5 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 18)) / SR) * np.exp(-t * 8)

    def slam():
        n = int(0.4 * SR)
        return thud()[:n] * 1.2 + rng.standard_normal(n) * np.exp(-np.linspace(0, 12, n)) * 0.6

    def wind(d=1.0):
        n = int(d * SR)
        s = np.cumsum(rng.standard_normal(n))
        s -= np.linspace(s[0], s[-1], n)
        s /= np.max(np.abs(s)) + 1e-9
        return s * np.sin(np.linspace(0, np.pi, n)) * 0.8

    def drum_roll(d):
        n = int(d * SR)
        s = rng.standard_normal(n) * (0.5 + 0.5 * np.sin(2 * np.pi * 28 * np.arange(n) / SR) ** 2)
        return s * np.linspace(0.1, 0.6, n)

    # soft rain bed the whole way
    rn = rng.standard_normal(N)
    rn = np.convolve(rn, np.ones(30) / 30, mode="same")
    mix += rn * 0.5
    beat = 60 / 104
    line = [57, 60, 64, 60, 62, 65, 64, 60, 57, 59, 60, 64, 62, 60, 59, 56]
    bass = [45, 45, 41, 41, 43, 43, 40, 40]
    t, b = 0.15, 0
    while t < tension[0] - 0.05:
        add(pizz(line[b % 16] + 12), t, 0.22)
        if b % 2 == 0:
            add(tuba(bass[(b // 2) % 8] - 12, beat * 1.6), t, 0.3)
        b += 1
        t += beat / 2
    # choice: drum roll + rising pizz, ending on an open question chord
    add(drum_roll(tension[1] - tension[0] - 0.3), tension[0], 0.7)
    for k in range(8):
        add(pizz(57 + k * 2 + 12, 0.3), tension[0] + k * 0.3, 0.2)
    for m in (69, 72, 76, 78):
        add(pizz(m, 1.2), tension[1] - 0.25, 0.18)
    # back on the curb: the opening groove again (so the loop point sounds continuous)
    t, b = twist, 0
    while t < end - 0.1:
        add(pizz(line[b % 16] + 12), t, 0.22)
        if b % 2 == 0:
            add(tuba(bass[(b // 2) % 8] - 12, beat * 1.6), t, 0.3)
        b += 1
        t += beat / 2
    add(slam(), 0.0, 1.0)
    add(slam(), fail + 1.35, 0.9)             # hotel door closes (scene 2 at 1.5 s)
    for s in starts[1:]:
        add(wind(0.25), s - 0.12, 0.35)
    for t in booms:
        add(wind(0.9), t, 0.8)
    for t in dings:
        add(pizz(88, 0.5), t, 0.3)
        add(pizz(95, 0.5), t + 0.06, 0.25)
    fo = int(0.25 * SR)
    mix[-fo:] *= np.linspace(1, 0.4, fo)      # short fade: keeps the loop seamless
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
    # tension = the choice (6), fail = hotel door closes (2; +1.35 s), twist = back on the curb (7)
    run("ep36", scenes, tension_idx=6, fail_idx=2, twist_idx=7,
        dings=[(5, 0.5), (5, 1.2), (6, 0.05), (6, 0.25)], booms=[(4, 0.6)],
        check="--check" in sys.argv)
