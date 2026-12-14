import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run
from ep33 import pigeon, window
from ep35 import curb_box, house, gerald, HAND
import music

# Part 36: Homeless (+1 cat). FORMAT: You decide (two-choice cliffhanger, comments pick Part 37).
# CHRISTMAS EDITION (Dec 14): snow, lights, Santa hat on Mochi, score from music.py with
# public-domain carols (Jingle Bells in a sad minor music box, Carol of the Bells for the vote).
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
    w, h = int(620 * s), int(760 * s)
    return sprite(lambda im: (cat(im, w / 2, h * 0.47, s, expr, acc=acc), santa_hat(im, w / 2, h * 0.47, s)), w, h)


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


def snow_layer(seed, n, r0, r1, alpha=235):
    im = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0))
    d = D(im)
    rr = random.Random(seed)
    for _ in range(n):
        x, y, r = rr.uniform(0, 1080), rr.uniform(0, 1920), rr.uniform(r0, r1)
        for yy in (y, y - 1920, y + 1920):      # wraps cleanly when it scrolls
            d.ell((x - r, yy - r, x + r, yy + r), fill=(255, 255, 255, alpha), width=0, outline=None)
    return im.resize((W, H), Image.LANCZOS)


SNOW_BIG = snow_layer(1, 60, 7, 12)
SNOW_SMALL = snow_layer(2, 140, 2.5, 5, 200)


def rain_items(dur, step=None, phase=0.0):
    """Falling snow: two layers at different speeds (parallax)."""
    return [dict(img=SNOW_SMALL, t=0.0, xy=(540, 960), pop=False, sprite=True, fall=110, phase=phase),
            dict(img=SNOW_BIG, t=0.0, xy=(540, 960), pop=False, sprite=True, fall=240, phase=phase)]


def lights(d, pts, seed=1):
    cols = [(255, 60, 60), (60, 220, 90), (255, 210, 40), (80, 160, 255)]
    d.line(pts, fill=(30, 40, 30), width=4)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        for k in range(6):
            x, y = x0 + (x1 - x0) * (k + .5) / 6, y0 + (y1 - y0) * (k + .5) / 6 + 14
            c = cols[(i * 6 + k) % 4]
            d.ell((x - 16, y - 16, x + 16, y + 16), fill=tuple(min(255, v + 60) for v in c) + (90,), width=0, outline=None)
            d.ell((x - 9, y - 9, x + 9, y + 9), fill=c, width=3)


def wreath(d, cx, cy, r=60):
    d.ell((cx - r, cy - r, cx + r, cy + r), fill=(40, 140, 70), width=6)
    d.ell((cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5), fill=(120, 70, 50), width=5)
    for k in range(8):
        a = k * math.pi / 4
        d.ell((cx + r * .75 * math.cos(a) - 8, cy + r * .75 * math.sin(a) - 8,
               cx + r * .75 * math.cos(a) + 8, cy + r * .75 * math.sin(a) + 8), fill=(230, 40, 50), width=0, outline=None)
    d.poly([(cx - 25, cy + r - 10), (cx + 25, cy + r - 10), (cx, cy + r + 20)], fill=(230, 40, 50), width=4)


def santa_hat(img, cx, cy, s):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-150, -210), P(150, -210), P(60, -360), P(230, -330)], fill=(220, 40, 50), width=max(4, int(7 * s)))
    d.ell((*P(195, -370), *P(265, -300)), fill=WH, width=max(3, int(5 * s)))
    d.rect((*P(-165, -250), *P(165, -190)), fill=WH, width=max(3, int(6 * s)), r=int(28 * s))


def street(d):
    house(d)
    lights(d, [(480, 290), (800, 50), (1120, 290)])
    wreath(d, 700, 800)
    d.rect((0, 1180, 1080, 1920), fill=(225, 232, 245), width=0, outline=None)
    d.rect((0, 1180, 1080, 1230), fill=(245, 248, 255), width=5)
    for k in range(6):   # snow drifts
        d.ell((40 + k * 180, 1560 + (k % 2) * 110, 260 + k * 180, 1650 + (k % 2) * 110), fill=(245, 248, 255), width=0, outline=None)


def curb_front(expr="shock", mochi="neutral"):
    def f(img):
        kenji(img, 360, 1130, 0.36, expr)
        curb_box(D(img), 450, 1390)
        cat(img, 700, 1250, 0.33, mochi)
        santa_hat(img, 700, 1250, 0.33)
    return f


def hotel_bldg(d):
    d.rect((140, 260, 940, 1300), fill=(150, 60, 70), width=8)
    for j in range(3):
        for i in range(4):
            d.rect((200 + i * 185, 420 + j * 170, 300 + i * 185, 520 + j * 170), fill=(255, 225, 140), width=5)
    d.rect((130, 180, 950, 290), fill=(40, 30, 40), width=7, r=10)
    d.text((540, 235), "HOTEL", 80, (255, 210, 80), font=ANTON)
    d.rect((420, 1000, 660, 1300), fill=(60, 35, 30), width=7)     # door
    d.rect((0, 1300, 1080, 1920), fill=(220, 228, 242), width=0, outline=None)
    lights(d, [(130, 300), (540, 330), (950, 300)])
    wreath(d, 540, 1060, 45)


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


def p_hotel(img):
    d = D(img)
    hotel_bldg(d)


def f_hotel(img):
    kenji(img, 830, 1250, 0.33, "shock")


def p_bench(img):
    d = D(img)
    bench(d)
    d.rect((0, 1500, 1080, 1920), fill=(225, 232, 245), width=0, outline=None)
    d.rect((80, 1250, 1000, 1275), fill=WH, width=0, outline=None)   # snow on the bench


def f_bench(img):
    d = D(img)
    pigeon(d, 560, 1170, 0.95, flip=False, band=False, mask=True)
    d.rect((300, 1230, 820, 1290), fill=(90, 160, 255), width=6, r=20)     # tiny blanket
    kenji(img, 170, 1240, 0.3, "shock")


def p_tower(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(225, 232, 245), width=0, outline=None)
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
    CS(["a week before Christmas.", "his cat came too."], 0.9, 410, 44, bg=(255, 200, 120)),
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
              CS(["PETS: FREE", "HUMANS: $400", "(holiday rate)"], 0.05, 450, 46, bg=WH),
              S(mochi_spr("smug", 0.3), 0.5, (760, 1350), to=(540, 1200), mt=0.9, until=1.5),
              XS("*door closes*", WH, 70, 1.5, (465, 700), ang=-4, wob=3)],
          fx=dict(shake=(1.5, 1.8, 12))),
    # 3 (2.0 s): park bench taken by the pigeon (sleep mask)
    scene(PARK, 2.0, props=p_bench, front=f_bench,
          items=rain_items(2.0, phase=3.0) + [CS(["the bench?"], 0.05, 380, 46, bg=WH),
                 XS("TAKEN.", (255, 120, 200), 120, 0.8, (465, 620), ang=-5, wob=3)]),
    # 4 (2.6 s): builds a cardboard tower, the wind takes it; Mochi sleeps in the last box
    scene(WINDY, 2.6, props=p_tower,
          front=lambda img: kenji(img, 250, 1300, 0.36, "joy"),
          items=rain_items(2.6, phase=5.0) + [XS("KENJI TOWER", WH, 90, 0.05, (465, 300), ang=-3, wob=2),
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


# ---------------------------------------------------------------- Christmas score (music.py, public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    # sad, slow, minor-key Jingle Bells on a music box while he's on the curb / at the hotel / bench / tower
    m.cue("jingle_bells", 0.0, st[5], style="musicbox", bpm=112, minor=True)
    m.bed("wind", 0.0, end, 0.5)
    # hope: two offers arrive -> Jingle Bells turns major and jolly with sleigh bells
    m.sting(st[5] + 0.02, "chime")
    m.cue("jingle_bells", st[5], st[6], style="jolly", bpm=160)
    # the vote: Carol of the Bells ostinato, timpani and heartbeat
    m.cue("carol_of_the_bells", st[6], st[7], style="tension", bpm=165)
    m.sting(st[7] - 0.12, "question")
    # back on the curb: the opening music again from the top, so the loop point is seamless
    m.cue("jingle_bells", st[7], end, style="musicbox", bpm=112, minor=True)
    # sound effects on the gags
    m.sfx("slam", 0.0, 1.0)
    m.sfx("whoosh", 0.02, 0.8)
    m.sfx("whoosh", 0.37, 0.7)
    m.sting(st[1] + 1.0, "sad")              # "he has $3."
    m.sfx("slam", st[2] + 1.5, 0.9)          # hotel door closes on him
    m.sfx("scratch", st[3] + 0.8, 0.7)       # TAKEN.
    m.sfx("wind", st[4] + 0.5, 1.0)          # *WHOOSH*
    m.sting(st[6] + 1.3, "ding", 0.8)        # YOU DECIDE.
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.35)
    m.save(path, fade=0.15)


run_ep.build_audio = score

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    # tension = the choice (6), fail = hotel door closes (2; +1.35 s), twist = back on the curb (7)
    run("ep36", scenes, tension_idx=6, fail_idx=2, twist_idx=7,
        dings=[(5, 0.5), (5, 1.2), (6, 0.05), (6, 0.25)], booms=[(4, 0.6)],
        check="--check" in sys.argv)
