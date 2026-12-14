import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 38: Kenji's Secret Santa. FORMAT: Kenji actually wins (one small twist: Mochi, jealous,
# swipes the trophy off the table). Sets: Mom's cozy red living room (tree, fireplace), a snowy
# night street with a fancy shop window, Kenji's dark-blue bedroom desk. Hook style: a number ($3).
# Loops: the last shot is the first framing (living room, Kenji left, Mom right, Mochi front).

FLOOR_Y = 1520
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
GOLD = (255, 205, 70)
RED = (220, 50, 60)
MINT = (120, 235, 190)


# ---------------------------------------------------------------- sets
def fireplace(cv, t, x=150, y=FLOOR_Y):
    draw(cv, rrect(x - 150, y - 330, x + 150, y, 6), (170, 90, 70), w=7)
    for r in range(6):
        for c in range(4):
            off = 37 if r % 2 else 0
            cv.drawRect(skia.Rect(x - 150 + c * 75 + off, y - 330 + r * 55, x - 150 + c * 75 + off + 3, y - 330 + r * 55 + 55),
                        fillp((120, 60, 50)))
    draw(cv, rrect(x - 180, y - 360, x + 180, y - 325, 6), (240, 225, 200), w=6)
    draw(cv, rrect(x - 90, y - 210, x + 90, y, 40), (40, 25, 25), w=6)
    fl = 1 + 0.15 * math.sin(t * 14)
    glow(cv, x, y - 60, 120, (255, 150, 40), 140)
    draw(cv, poly([(x - 50, y - 10), (x, y - 10 - 120 * fl), (x + 50, y - 10)]), (255, 150, 40), w=0)
    draw(cv, poly([(x - 25, y - 10), (x, y - 10 - 70 * fl), (x + 25, y - 10)]), (255, 230, 120), w=0)
    for i, c in enumerate([(220, 50, 60), (60, 160, 90), (220, 50, 60)]):   # stockings
        sx = x - 110 + i * 110
        draw(cv, poly([(sx - 22, y - 325), (sx + 22, y - 325), (sx + 22, y - 250), (sx + 45, y - 235), (sx + 40, y - 212),
                       (sx - 22, y - 222)]), c, w=4)
        cv.drawRect(skia.Rect(sx - 24, y - 330, sx + 24, y - 310), fillp(WHITE))


def living(cv, t):
    room(cv, t, wall=(170, 52, 58), floor=(150, 110, 78), y=FLOOR_Y, window=True, night=True)
    string_lights(cv, t, [(0, 240), (540, 280), (W, 240)], sag=40, n_per=10)
    wreath(cv, 400, 420, 55)
    fireplace(cv, t, 150, FLOOR_Y)
    xmas_tree(cv, t, 930, FLOOR_Y - 10, 0.7)
    for i, (gx, c) in enumerate([(840, (90, 170, 255)), (1010, (255, 215, 60))]):    # presents
        draw(cv, rrect(gx - 50, FLOOR_Y - 80, gx + 50, FLOOR_Y + 10, 4), c, w=5)
        cv.drawRect(skia.Rect(gx - 8, FLOOR_Y - 80, gx + 8, FLOOR_Y + 10), fillp(RED))


LIVING = [(0.0, living), (1.0, Snow(0))]


def street_sky(cv, t):
    sky(cv, (14, 40, 70), (40, 90, 120), 0, 1500)
    stars(cv, t, 60, 7, 600)
    skyline(cv, t, base=900, seed=8, col=(25, 50, 80), lit=(255, 214, 120))


def shopfront(cv, t):
    draw(cv, rrect(-40, 360, 1120, 1500, 0), (30, 60, 70), w=8)
    draw(cv, rrect(60, 400, 1020, 520, 10), (240, 230, 210), w=6)
    text(cv, "MAISON LUXE", 540, 470, 78, (30, 60, 70), path=CB)
    draw(cv, rrect(120, 600, 960, 1380, 8), (90, 60, 40), w=8)
    cv.save()
    cv.clipPath(rrect(140, 620, 940, 1360, 4), doAntiAlias=True)
    sky(cv, (255, 238, 200), (250, 210, 160), 620, 1360)
    glow(cv, 540, 900, 380, (255, 240, 200), 140)
    # mannequin bust with a scarf
    draw(cv, ell(540, 820, 70, 85), (235, 225, 215), w=6)
    draw(cv, rrect(430, 900, 650, 1200, 50), (235, 225, 215), w=6)
    draw(cv, rrect(440, 900, 640, 970, 30), RED, w=6)
    draw(cv, rrect(560, 930, 620, 1130, 16), RED, w=6)
    draw(cv, rrect(480, 1240, 600, 1320, 10), WHITE, w=5)
    text(cv, "$300", 540, 1292, 52, RED, path=CB)
    cv.restore()
    string_lights(cv, t, [(120, 600), (540, 620), (960, 600)], sag=20, n_per=9, seed=3)


def street_ground(cv, t):
    ground(cv, 1480, (225, 232, 245), (170, 185, 215))
    snow_piles(cv, 1490, seed=6)


STREET = [(0.0, street_sky), (0.7, shopfront), (1.0, street_ground), (1.0, Snow(150, seed=9, wind=30))]


def bedroom(cv, t):
    room(cv, t, wall=(42, 52, 96), floor=(70, 60, 70), y=FLOOR_Y, window=True, night=True)
    # poster on the wall
    draw(cv, rrect(90, 330, 380, 720, 6), (255, 225, 40), w=6)
    text(cv, "GRIND", 235, 470, 70, INK, path=CB)
    text(cv, "SET", 235, 570, 70, INK, path=CB)


def desk(cv, t):
    # origin = middle of the desk top
    draw(cv, rrect(-380, 0, 380, 50, 8), (150, 100, 60), w=6)
    draw(cv, rrect(-360, 50, 360, 330, 6), (130, 85, 50), w=6)
    cv.drawPath(poly([(-360, 190), (360, 190)], close=False), strokep((100, 65, 40), 5))
    glow(cv, 300, -60, 260, (255, 220, 140), 110)
    cv.drawPath(poly([(260, 0), (280, -180), (340, -200)], close=False), strokep((60, 60, 70), 12))
    draw(cv, poly([(300, -220), (380, -220), (410, -150), (270, -150)]), (255, 205, 90), w=5)


BEDROOM = [(0.0, bedroom)]


# ---------------------------------------------------------------- props
def names_hat(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, max(hr[1], hl[1]) - 10
    draw(cv, poly([(x - 120, y), (x + 120, y), (x + 40, y - 170), (x - 30, y - 120)]), RED, w=6)
    draw(cv, rrect(x - 135, y - 20, x + 135, y + 26, 20), WHITE, w=6)
    cv.drawCircle(x + 50, y - 175, 24, fillp(WHITE))
    for i in range(3):
        draw(cv, rrect(x - 70 + i * 50, y - 52 - (i % 2) * 14, x - 30 + i * 50, y - 18, 3), WHITE, w=3)


def slip(cv, t):
    draw(cv, rrect(-120, -60, 120, 60, 6), WHITE, w=6)
    text(cv, "MOM", 0, 24, 66, RED, path=CB)


def wallet_in_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 90, y - 70, x + 90, y + 30, 12), (130, 80, 50), w=6)
    cv.drawPath(poly([(x - 90, y - 30), (x + 90, y - 30)], close=False), strokep((90, 55, 35), 5))


def moth(cv, t):
    fl = math.sin(t * 40)
    for sd in (-1, 1):
        draw(cv, ell(sd * 30, -10 * fl, 30, 22 + 8 * fl), (200, 190, 170), w=4)
    draw(cv, ell(0, 0, 10, 26), (120, 100, 80), w=4)


def crayon_in_hand(cv, hr, hl, t):
    x, y = hr
    a = 8 * math.sin(t * 22)
    cv.drawPath(poly([(x + a, y), (x + 40 + a, y - 110)], close=False), strokep(RED, 22))
    cv.drawPath(poly([(x + 40 + a, y - 110), (x + 50 + a, y - 135)], close=False), strokep(shade(RED, 0.7), 10))


def coupon_desk(cv, t):
    draw(cv, rrect(-210, -110, 210, 0, 8), (255, 250, 230), w=5)
    n = min(1.0, t / 2.0)
    for i in range(3):
        if n > i / 3:
            w = 300 * min(1.0, (n - i / 3) * 3)
            cv.drawPath(poly([(-150, -78 + i * 28), (-150 + w, -78 + i * 28 + 6 * math.sin(i))], close=False),
                        strokep(RED, 9))


def coupon_big(cv, t):
    draw(cv, rrect(-330, -230, 330, 230, 14), (255, 250, 230), w=8)
    for i in range(14):
        cv.drawCircle(-330 + i * 51, -230, 8, fillp((170, 52, 58)))
    text(cv, "COUPON", 0, -120, 92, RED, path=CB)
    text(cv, "1 (ONE) KENJI", 0, -10, 66, INK, path=CB)
    text(cv, "MOVES OUT", 0, 80, 80, INK, path=CB)
    text(cv, "(for real this time)", 0, 160, 40, (90, 90, 100), path=CB)


def coupon_in_hands(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
    cv.save()
    cv.translate(x, y - 120)
    cv.scale(-0.42, 0.42)       # Mom is always flipped; un-mirror the text
    coupon_big(cv, t)
    cv.restore()


def trophy(cv, t):
    draw(cv, rrect(-70, -40, 70, 0, 6), (90, 60, 40), w=5)
    draw(cv, rrect(-20, -110, 20, -40, 4), GOLD, w=5)
    draw(cv, poly([(-90, -260), (90, -260), (60, -140), (0, -110), (-60, -140)]), GOLD, w=6)
    for sd in (-1, 1):
        cv.drawPath(poly([(sd * 90, -240), (sd * 130, -220), (sd * 80, -160)], close=False), strokep(GOLD, 12))
    text(cv, "#1", 0, -175, 52, INK, path=CB)
    glow(cv, -40, -230, 40, WHITE, int(120 + 100 * math.sin(t * 6)))


def trophy_in_hands(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
    cv.save()
    cv.translate(x, y + 10)
    cv.scale(0.9, 0.9)
    trophy(cv, t)
    cv.restore()


def side_table(cv, t):
    draw(cv, rrect(-130, -190, 130, -160, 8), (150, 100, 60), w=6)
    for lx in (-100, 100):
        cv.drawRect(skia.Rect(lx - 10, -160, lx + 10, 0), fillp((110, 70, 40)))


def confetti(seed=3, t0=0.0):
    r = random.Random(seed)
    bits = [(r.uniform(60, 1020), r.uniform(-600, 0), r.uniform(200, 420), r.uniform(0, 6.28),
             [(255, 80, 90), GOLD, MINT, (120, 170, 255)][i % 4]) for i in range(70)]

    def f(cv, t):
        if t < t0:
            return
        tt = t - t0
        for x, y, sp, ph, c in bits:
            yy = y + tt * sp
            if yy > H:
                continue
            xx = x + 30 * math.sin(tt * 3 + ph)
            cv.save()
            cv.translate(xx, yy)
            cv.rotate(math.degrees(tt * 4 + ph))
            cv.drawRect(skia.Rect(-10, -5, 10, 5), fillp(c))
            cv.restore()
    return f


# ---------------------------------------------------------------- scenes
def living_cast(seed=0.0):
    k = Human(KENJI, x=330, y=1730, s=0.56, seed=seed)
    mo = Human(MOM, x=760, y=1730, s=0.54, seed=seed + 2, flip=True)
    m = Cat(x=560, y=1800, s=0.3, hat="santa", seed=seed + 1)
    return k, mo, m


def scene0():
    k, mo, m = living_cast()
    mo.at(0.0, pose="hold", expr="smile")
    mo.prop.set(0.0, names_hat)
    k.at(0.0, pose="cheer", expr="joy").at(0.9, pose="panic", expr="shock")
    m.at(0.0, expr="happy").at(1.0, expr="smug")
    sl = Prop(slip, x=520, y=880, s=0.75)
    sl.z = 3
    sl.y.k = [(0.0, 1130), (0.9, 1290)]
    sl.x.k = [(0.0, 520), (0.9, 470)]
    sl.rot.k = [(0.0, -25), (0.9, 8)]
    return Scene(2.6, bg=LIVING, actors=[k, mo, m, sl],
                 cam=Cam((520, 1420, 1.4), (520, 1400, 1.5)),
                 items=[dict(XS("$3 SECRET SANTA.", WHITE, 98, 0.0, (465, 230), ang=-3, wob=2, maxw=840), pop=False),
                        XS("he pulled... MOM.", GOLD, 80, 1.0, (465, 420), ang=3, wob=3, maxw=800)])


def scene1():
    mo = Human(MOM, x=600, y=2200, s=1.0, seed=3.0, flip=True)
    mo.at(0.0, pose="hips", expr="smile", talk=1.0).at(1.4, expr="smug")
    return Scene(2.4, bg=LIVING, actors=[mo], cam=Cam((560, 1250, 1.0), (560, 1250, 1.08)),
                 items=[BS(["I want", "NOTHING."], 0.15, (330, 560), 54, tail="right"),
                        CS(["translation:", "EVERYTHING."], 1.3, 1180, 46, bg=(255, 225, 40), x=330)])


def scene2():
    k = Human(KENJI, x=-120, y=1720, s=0.58, seed=4.0)
    k.at(0.0, x=380, move=0.8, walk=0.8, pose="idle", expr="joy").at(0.9, pose="point", expr="smug")
    k.at(1.5, pose="phone", expr="worried").at(2.2, expr="shock")
    k.prop.set(1.5, wallet_in_hand)
    mt = Prop(moth, x=560, y=1180, s=0.9)
    mt.z = 3
    mt.at(0.0, hide=2.0)
    mt.x.k = [(2.0, 560), (3.2, 840)]
    mt.y.k = [(2.0, 1180), (3.2, 900)]
    return Scene(3.2, bg=STREET, actors=[k, mt], fg=[Snow(70, seed=12, near=True, wind=30)],
                 cam=Cam((540, 1100, 1.05), (560, 1120, 1.12)),
                 items=[dict(CS(["the perfect gift:"], 0.1, 640, 46, bg=WHITE, x=330), until=2.0),
                        XS("budget: $3", (255, 120, 90), 92, 1.5, (465, 480), ang=-4, wob=3),
                        XS("*a moth*", WHITE, 80, 2.1, (360, 680), ang=5, wob=3)])


def scene3():
    k = Human(KENJI, x=470, y=1500, s=0.58, seed=5.0)
    k.at(0.0, pose="type", expr="intense").at(1.9, pose="cheer", expr="joy")
    k.prop.set(0.0, crayon_in_hand); k.prop.set(1.9, None)
    dk = Prop(desk, x=540, y=1440, s=1.0)
    dk.z = 2
    cp = Prop(coupon_desk, x=560, y=1440, s=0.7)
    cp.z = 3
    return Scene(2.8, bg=BEDROOM, actors=[k, dk, cp], cam=Cam((540, 1150, 1.15), (540, 1170, 1.05)),
                 items=[XS("PLAN B: CRAYONS.", GOLD, 92, 0.1, (465, 260), ang=-3, wob=2),
                        CS(["3 hours later..."], 1.0, 420, 42, bg=WHITE)])


def scene4():
    k, mo, m = living_cast(seed=1.0)
    k.at(0.0, pose="beg", expr="worried")
    mo.at(0.0, pose="hold", expr="neutral").at(1.1, pose="cheer", expr="joy")
    mo.prop.set(0.0, coupon_in_hands); mo.prop.set(1.1, None)
    big = Prop(coupon_big, x=540, y=1000, s=0.9)
    big.z = 3
    big.at(0.0, hide=1.1)
    big.s.k = [(1.1, 0.4), (1.4, 0.95)]
    m.at(0.0, expr="stare")
    return Scene(3.2, bg=LIVING, actors=[k, mo, m, big], fg=[confetti(5, 1.5)],
                 cam=Cam((620, 1250, 1.2), (560, 1180, 1.1), shake=(1.1, 1.4, 8)),
                 items=[dict(CS(["gift time."], 0.05, 260, 46, bg=WHITE), until=1.7),
                        XS("BEST. GIFT. EVER.", (255, 225, 40), 96, 1.8, (465, 330), ang=-4, wob=3, maxw=840)])


def scene5():
    tb = Prop(side_table, x=560, y=1730, s=1.0)
    k, mo, m = living_cast(seed=2.0)
    k.at(0.0, pose="cheer", expr="joy")
    k.prop.set(0.0, trophy_in_hands)
    mo.at(0.0, pose="wave", expr="joy")
    m.at(0.0, x=560, y=1540, s=0.3, expr="stare")
    return Scene(2.6, bg=LIVING, actors=[tb, k, mo, m], fg=[confetti(8, 0.0)],
                 cam=Cam((480, 1150, 1.2), (500, 1150, 1.12)),
                 items=[XS("KENJI WINS.", GOLD, 120, 0.1, (465, 260), ang=-4, wob=3),
                        CS(["first win of Christmas.", "the cat: watching."], 1.0, 460, 42, bg=WHITE, maxw=720)])


def scene6():
    tb = Prop(side_table, x=560, y=1730, s=1.0)
    k, mo, m = living_cast(seed=3.0)
    k.at(0.0, pose="hips", expr="smug").at(1.2, pose="panic", expr="shock")
    mo.at(0.0, pose="idle", expr="smile").at(1.2, expr="shock")
    m.at(0.0, x=500, y=1540, s=0.3, expr="smug")
    tr = Prop(trophy, x=600, y=1540, s=0.75)
    tr.z = 3
    tr.x.k = [(0.9, 600), (1.3, 720)]
    tr.y.k = [(0.9, 1540), (1.05, 1470), (1.4, 1760)]
    tr.rot.k = [(0.9, 0), (1.4, 160)]
    return Scene(3.6, bg=LIVING, actors=[tb, k, mo, m, tr],
                 cam=Cam((520, 1400, 1.3), (520, 1420, 1.4), shake=(1.4, 1.7, 14)),
                 items=[XS("*paw*", WHITE, 70, 0.8, (330, 640), ang=-6, wob=3),
                        XS("*CLANG*", (255, 120, 90), 100, 1.4, (600, 800), ang=5, wob=4),
                        XS("BEST GIFT UNDER $3?", WHITE, 84, 2.0, (465, 260), ang=-3, wob=2, maxw=840),
                        CS(["comment yours below."], 2.2, 430, 44, bg=(255, 225, 40))])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("we_wish_you", 0.0, st[2], style="jolly", bpm=168)
    m.cue("god_rest_ye", st[2], st[3], style="tension", bpm=120, minor=True)
    m.cue("we_wish_you", st[3], st[4], style="sneaky", bpm=150)
    m.cue("joy_to_the_world", st[4], st[6], style="triumph", bpm=126)
    m.cue("we_wish_you", st[6], end, style="jolly", bpm=168)
    m.sting(st[0] + 1.0, "question")             # he pulled... MOM
    m.sting(st[1] + 1.3, "ding")                 # translation
    m.sting(st[2] + 1.5, "sad", 0.8)             # budget $3
    m.sfx("whoosh", st[2] + 2.0, 0.4)            # moth
    m.sting(st[3] + 1.9, "chime")                # coupon done
    m.sting(st[4] + 1.8, "fanfare", 0.9)         # best gift ever
    m.bed("crowd", st[4] + 1.6, st[5] + 2.0, 0.5)
    m.sfx("whoosh", st[6] + 0.9, 0.5)            # paw
    m.sfx("slam", st[6] + 1.4, 0.8)              # clang
    m.sting(st[6] + 2.0, "question")
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep38", scenes, score, check="--check" in sys.argv)
