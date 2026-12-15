import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music
from ep48 import placard

# Part 49: Mochi returns his human to the gift-returns desk. FORMAT: Mochi's POV (first-person cat captions).
# Subverts the Part 48 tease (Hana puts Kenji ON the returns desk). Hook: Kenji rides the returns belt with a gift bow on.
# Sets: mint returns department with a moving belt, a hot-yellow clearance aisle, a navy kitchen lit by the fridge.
# Ending: nobody wins; Mochi buys him back (he has thumbs). Loops on the belt.

YELLOW = (255, 225, 40)
RED = (226, 48, 60)
CORAL = (255, 120, 100)
MINT = (150, 226, 206)
TEAL = (30, 130, 130)
GOLD = (255, 205, 70)
PAPER = (255, 250, 236)
BELT = 1500


# ---------------------------------------------------------------- sets
def dept(cv, t):
    sky(cv, (176, 238, 220), (116, 204, 190), 0, 1500)
    for x in range(-240, 1400, 160):
        for y in range(-100, 1500, 160):
            cv.drawPath(rrect(x + 5, y + 5, x + 155, y + 155, 6), fillp(WHITE, 34))
    for k in range(3):                                                         # shelves of returned gifts
        y = 900 + k * 190
        r = random.Random(20 + k)
        x = -220
        while x < 1300:
            w, h = r.uniform(80, 150), r.uniform(70, 135)
            c = r.choice([CORAL, YELLOW, (90, 150, 235), WHITE, (240, 130, 190)])
            draw(cv, rrect(x, y - h, x + w, y, 6), c, w=6)
            cv.drawPath(poly([(x + w / 2, y - h), (x + w / 2, y)], close=False), strokep(shade(c, 0.75), 12))
            for sd in (-1, 1):
                draw(cv, ell(x + w / 2 + sd * 17, y - h - 9, 17, 11), RED, w=4)
            x += w + r.uniform(14, 46)
        draw(cv, rrect(-300, y, 1400, y + 24, 4), TEAL, w=6)


def sign(cv, t):
    r = 2.2 * math.sin(t * 2)
    cv.save(); cv.translate(540, 235); cv.rotate(r)
    for x in (-260, 260):
        cv.drawPath(poly([(x, -900), (x, 70)], close=False), strokep(INK, 8))
    draw(cv, rrect(-350, 60, 350, 190, 18), RED, w=9)
    text(cv, "RETURNS", 0, 133, 106, WHITE)
    cv.restore()
    string_lights(cv, t, [(-200, 640), (190, 350)], sag=50, n_per=6, seed=2)
    string_lights(cv, t, [(890, 350), (1280, 640)], sag=50, n_per=6, seed=1)


def belt(speed=170):
    def f(cv, t):
        draw(cv, rrect(-400, BELT, 1500, BELT + 78, 20), (66, 70, 92), w=9)
        off = (t * speed) % 90
        for i in range(-5, 18):
            x = i * 90 + off
            cv.drawPath(poly([(x, BELT + 8), (x - 18, BELT + 70)], close=False), strokep((104, 110, 138), 9))
        draw(cv, rrect(-400, BELT + 78, 1500, 2400, 2), TEAL, w=9)
        for i in range(-1, 5):
            x = i * 290 + 20
            draw(cv, ell(x, BELT + 78, 34, 34), (215, 220, 230), w=7)
            a = t * speed / 34
            cv.drawPath(poly([(x - 24 * math.cos(a), BELT + 78 - 24 * math.sin(a)), (x + 24 * math.cos(a), BELT + 78 + 24 * math.sin(a))], close=False), strokep(INK, 6))
        for i in range(-6, 24):                                                # hazard stripe
            x = i * 80
            cv.drawPath(poly([(x, BELT + 150), (x + 40, BELT + 150), (x + 10, BELT + 200), (x - 30, BELT + 200)]), fillp(YELLOW))
    return f


BG = [(0.6, dept), (0.8, sign)]


def aisle(cv, t):
    sky(cv, (255, 214, 60), (255, 170, 50), 0, 1500)
    cv.save(); cv.translate(540, 900)
    for k in range(14):
        cv.rotate(360 / 14)
        cv.drawPath(poly([(0, 0), (1700, -170), (1700, 170)]), fillp((255, 236, 130), 120))
    cv.restore()
    for x in (-60, 1140):
        draw(cv, rrect(x - 22, 500, x + 22, 2100, 4), (220, 224, 236), w=7)


def shelf(cv, t):
    draw(cv, rrect(-500, 0, 1600, 46, 6), (236, 240, 250), w=9)
    draw(cv, rrect(-500, 46, 1600, 130, 4), RED, w=8)
    for i in range(-3, 10):
        text(cv, "CLEARANCE", i * 330 + 60 - (t * 60) % 330, 88, 56, WHITE)


def floor_y(cv, t):
    ground(cv, 1790, (196, 120, 50), (150, 80, 40))


def kitchen(cv, t):
    sky(cv, (22, 28, 66), (36, 44, 92), 0, 1500)
    draw(cv, rrect(90, 640, 400, 980, 8), (60, 66, 110), w=9)
    cv.save(); cv.clipPath(rrect(108, 658, 382, 962, 4), doAntiAlias=True)
    sky(cv, (12, 16, 46), (48, 52, 110), 650, 970); stars(cv, t, 60, 9, 950); moon(cv, 300, 760, 36)
    cv.restore()
    cv.drawPath(poly([(245, 645), (245, 975)], close=False), strokep((60, 66, 110), 12))
    ground(cv, 1500, (46, 48, 88), (24, 26, 56))
    draw(cv, rrect(720, 720, 1130, 1520, 16), (150, 190, 220), w=9)            # fridge, door open
    glow(cv, 830, 1150, 420, (210, 240, 255), 90)
    draw(cv, rrect(750, 750, 1120, 1490, 8), (236, 250, 255), w=6)
    for y in (960, 1180):
        cv.drawPath(poly([(752, y), (1120, y)], close=False), strokep((160, 200, 220), 10))
    cv.drawPath(poly([(740, 1500), (1130, 1500), (900, 1920), (200, 1920)]), fillp((210, 240, 255), 40))


SNF = Snow(110, seed=9, near=True)


# ---------------------------------------------------------------- characters
class GiftKenji(Human):
    """Kenji with a big red gift bow on his head and an optional price tag."""
    tag = None

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        s = 1 + 0.06 * math.sin(t * 7)
        cv.save(); cv.translate(10, -235); cv.scale(1.25 * s, 1.25)
        for sd in (-1, 1):
            draw(cv, poly([(0, 10), (sd * 45, 95), (sd * 82, 78)]), RED, w=6)
            draw(cv, blob([(0, 0), (sd * 60, -62), (sd * 128, -42), (sd * 124, 34), (sd * 56, 40)]), RED, w=7)
            cv.drawPath(poly([(sd * 32, -8), (sd * 92, -14)], close=False), strokep((150, 20, 36), 7))
        draw(cv, ell(0, 0, 30, 30), (255, 90, 100), w=7)
        cv.restore()

    def draw(self, cv, t):
        super().draw(cv, t)
        if self.tag and self.tag[0] <= t:
            cv.save(); cv.translate(0, -300); cv.rotate(7 * math.sin(t * 4))
            draw(cv, rrect(-105, -62, 105, 72, 12), YELLOW, w=7)
            text(cv, self.tag[1], 0, 4, 100, RED)
            cv.restore()


def kenji(x=330, y=BELT + 14, s=0.86, **k):
    k.setdefault("seed", 0.6)
    a = GiftKenji(KENJI, x=x, y=y, s=s, **k)
    a.z = 3
    return a


def mochi(x=780, y=BELT + 14, s=0.78, **k):
    a = Cat(x=x, y=y, s=s, hat="santa", seed=4.0, **k)
    a.z = 4
    return a


def belt_prop(speed=170):
    return Prop(belt(speed), x=0, y=0, z=2)


# ---------------------------------------------------------------- props
def form(cv, t):
    draw(cv, rrect(-300, -10, 300, 800, 10), PAPER, w=9)
    draw(cv, rrect(-120, -50, 120, 26, 12), (170, 176, 196), w=7)
    text(cv, "WHY RETURN?", 0, 95, 96, RED)
    for i, (l, t0) in enumerate([("TOO LOUD", 0.35), ("BROKE", 0.8), ("SINGS", 1.25), ("HUGS ME", 1.7)]):
        y = 235 + i * 145
        draw(cv, rrect(-260, y - 44, -172, y + 44, 8), WHITE, w=7)
        text(cv, l, -135, y, 100, INK, align="l")
        if t >= t0:
            k = min(1, (t - t0) / 0.12)
            cv.drawPath(poly([(-248, y - 4), (-222, y + 28)], close=False), strokep(RED, 18))
            cv.drawPath(poly([(-222, y + 28), (-222 + 74 * k, y + 28 - 96 * k)], close=False), strokep(RED, 18))


def scanner(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1])
    draw(cv, rrect(-26, -10, 26, 110, 12), (60, 66, 90), w=6)
    draw(cv, rrect(-40, -62, 118, 8, 16), (80, 90, 120), w=6)
    if 0.35 < t < 1.15:
        e = 130 * math.sin(t * 16)
        cv.drawPath(poly([(118, -28), (640, -60 + e), (640, 60 + e)]), fillp((255, 40, 60), 80))
        cv.drawPath(poly([(118, -28), (640, e)], close=False), strokep((255, 40, 60), 9))
    cv.restore()


def clip(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, hr[1]
    draw(cv, rrect(x - 85, y - 120, x + 85, y + 90, 8), (190, 130, 80), w=7)
    draw(cv, rrect(x - 66, y - 92, x + 66, y + 74, 4), PAPER, w=4)
    for k in range(4):
        cv.drawPath(poly([(x - 46, y - 60 + k * 34), (x + 40, y - 60 + k * 34)], close=False), strokep((150, 150, 170), 7))


def fruitcake(cv, t):
    draw(cv, rrect(-130, -130, 130, 0, 26), (150, 86, 50), w=8)
    draw(cv, blob([(-136, -110), (-90, -160), (0, -172), (90, -160), (136, -110), (60, -92), (0, -108), (-60, -90)]), WHITE, w=6)
    for x, c in ((-70, RED), (0, (70, 180, 90)), (70, RED)):
        draw(cv, ell(x, -166, 19, 19), c, w=5)
    for x, y in ((-80, -50), (-20, -36), (50, -56), (96, -30)):
        cv.drawCircle(x, y, 11, fillp(GOLD))


def lamp_toy(cv, t):
    """A sad one-eyed robot toy."""
    a = 8 * math.sin(t * 5)
    draw(cv, rrect(-80, -140, 80, 0, 12), (110, 160, 235), w=7)
    cv.save(); cv.translate(0, -140); cv.rotate(a)
    draw(cv, rrect(-64, -100, 64, 0, 14), (190, 205, 230), w=7)
    draw(cv, ell(-26, -54, 18, 18), WHITE, w=5); cv.drawCircle(-24, -52, 7, fillp(INK))
    cv.drawPath(poly([(14, -66), (40, -42)], close=False), strokep(INK, 7)); cv.drawPath(poly([(40, -66), (14, -42)], close=False), strokep(INK, 7))
    cv.restore()


def tag(s):
    def f(cv, t):
        cv.save(); cv.rotate(4 * math.sin(t * 4 + len(s)))
        draw(cv, rrect(-80, -46, 80, 50, 10), WHITE, w=6)
        text(cv, s, 0, 2, 78, INK)
        cv.restore()
    return f


def tuna(cv, t):
    draw(cv, rrect(-115, -90, 115, 0, 16), (80, 160, 220), w=8)
    draw(cv, ell(0, -92, 115, 30), (225, 232, 240), w=7)
    draw(cv, ell(0, -96, 24, 10), (170, 180, 196), w=5)
    text(cv, "TUNA", 0, -38, 66, WHITE)


def crumb(cv, t):
    draw(cv, blob([(-40, -10), (-30, -44), (6, -54), (38, -36), (42, -6), (0, 0)]), (226, 170, 100), w=6)


def cane_cash(cv, t):
    for i in range(3):
        cv.save(); cv.rotate(-16 + i * 16)
        draw(cv, rrect(-105, -130, 105, -22, 8), (120, 205, 130), w=6)
        text(cv, "$1", 0, -78, 78, (40, 110, 60))
        cv.restore()


def me(s, t, y, size=62, bg=YELLOW, until=1e9):
    return dict(CS([s] if isinstance(s, str) else s, t, y, size, bg=bg), until=until)


# ---------------------------------------------------------------- scenes
CAM0 = (530, 1150, 1.06)


def scene0():
    k = kenji(x=190)
    k.pose = Steps("panic")
    k.at(0.0, expr="shock", talk=2.3)
    k.look.k = [(0.0, (0.8, 0.2))]
    k.x.k = [(0.0, 235), (2.4, 350)]
    m = mochi(x=700)
    m.at(0.0, expr="stare")
    m.x.k = [(0.0, 690), (2.4, 790)]
    return Scene(2.4, bg=BG, actors=[belt_prop(), k, m], fg=[], vig=50, cam=Cam(CAM0, (545, 1170, 1.14), shake=(0, .5, 7)),
                 items=[dict(XS("I'M RETURNING MY HUMAN.", WHITE, 104, 0.0, (465, 345), ang=-3, wob=2, maxw=850), pop=False),
                        me("(I'm the cat. he's defective.)", 0.9, 480, 54)])


def scene1():
    f = Prop(form, x=390, y=640, z=5)
    f.rot.k = [(0.0, -2.5)]
    k = kenji(x=825, s=0.8, seed=1.1)
    k.at(0.0, pose="shrug", expr="worried", talk=0.9).at(1.7, pose="cheer", expr="joy")
    k.look.k = [(0.0, (-0.9, 0.0))]
    m = mochi(x=250, y=1860, s=0.72)
    m.z = 7
    m.at(0.0, expr="smug")
    return Scene(2.7, bg=BG, actors=[belt_prop(0), k, f, m], vig=60, cam=Cam((530, 1130, 1.0), (520, 1150, 1.07)),
                 items=[me("I filled out the form.", 0.0, 375, 64)])


def scene2():
    h = Human(HANA, x=215, y=1560, s=0.86, seed=2.2)
    h.prop = Steps(scanner)
    h.at(0.0, pose="point", expr="neutral").at(1.25, expr="smug", talk=0.7)
    k = kenji(x=765, s=0.86, seed=1.4)
    k.at(0.0, pose="hips", expr="smug", talk=1.1).at(1.25, pose="facepalm", expr="sad")
    k.tag = (1.2, "$3")
    return Scene(2.5, bg=BG, actors=[h, belt_prop(0), k], vig=60, cam=Cam((520, 1150, 1.04), (560, 1160, 1.16), shake=(1.2, 1.5, 8)),
                 items=[dict(BS(["I'm PRICELESS!"], 0.1, (560, 400), 74), until=1.2),
                        XS("*BEEP* $3.", YELLOW, 160, 1.2, (465, 360), ang=-4, wob=3, maxw=800)])


def scene3():
    mo = Human(MOM, x=-260, y=1960, s=1.12, seed=2.0)
    mo.at(0.0, pose="idle", expr="neutral", x=370, move=0.4, walk=0.4).at(0.85, pose="panic", expr="shout", talk=1.5)
    mo.z = 6
    k = kenji(x=850, s=0.72, seed=1.4)
    k.at(0.0, pose="idle", expr="worried").at(0.9, pose="shrug", expr="shock", talk=0.8)
    k.look.k = [(0.0, (-0.9, 0.2))]
    return Scene(2.5, bg=BG, actors=[belt_prop(0), k, mo], vig=70, cam=Cam((520, 1180, 1.0), (500, 1200, 1.1), shake=(0.85, 1.4, 9)),
                 items=[me("\"got a RECEIPT?\"", 0.0, 360, 68, bg=WHITE, until=0.85),
                        XS("I'VE LOOKED FOR 29 YEARS!", WHITE, 100, 0.85, (465, 345), ang=-3, wob=3, maxw=850),
                        me("(his mom.)", 1.25, 480, 54)])


def scene4():
    sh = Prop(shelf, x=0, y=1440, z=1)
    k = kenji(x=530, y=1446, s=0.74, seed=0.4)
    k.tag = (-1, "$3")
    k.at(0.0, pose="wave", expr="joy").at(1.6, pose="idle", expr="sad")
    k.look.k = [(0.0, (0, 0)), (1.2, (0, 0)), (1.5, (0.9, 0))]
    r = Prop(lamp_toy, x=190, y=1444, s=1.05, z=2)
    rt = Prop(tag("$9"), x=190, y=1385, z=3)
    c = Prop(fruitcake, x=845, y=1444, s=0.95, z=6)
    c.x.k = [(0.0, 845), (1.2, 845), (1.75, 1010), (2.2, 1500)]
    c.y.k = [(0.0, 1444), (1.2, 1444), (1.5, 1370), (2.2, 1370)]
    ct = Prop(tag("$5"), x=845, y=1385, z=7)
    ct.x.k = c.x.k
    ct.y.k = [(a, b - 50) for a, b in c.y.k]
    g = Human(GERALD, x=1300, y=1990, s=0.8, seed=3.0, flip=True)
    g.z = 5
    g.x.k = [(0.0, 1300), (0.6, 1300), (1.1, 960), (1.6, 960), (2.2, 1500)]
    g.at(0.6, walk=0.5, pose="present", expr="joy").at(1.6, walk=0.8)
    return Scene(2.8, bg=[(0.5, aisle), (1.0, floor_y)], actors=[sh, r, rt, k, c, ct, g], vig=60, cam=Cam((530, 1170, 1.0), (535, 1170, 1.08)),
                 items=[me(["90% OFF.", "nobody wants him."], 0.0, 450, 66, bg=WHITE, until=1.4),
                        XS("THE FRUITCAKE SOLD.", WHITE, 112, 1.4, (465, 470), ang=-3, wob=3, maxw=840)])


def scene5():
    sh = Prop(shelf, x=0, y=1540, z=1)
    k = kenji(x=290, y=1546, s=0.86, seed=0.4)
    k.tag = (-1, "$1")
    k.at(0.0, pose="beg", expr="smile", talk=0.9).at(1.25, pose="panic", expr="shock")
    k.look.k = [(0.0, (0.9, 0.2))]
    p = Pigeon(x=1250, y=1000, s=1.35, flip=True, seed=1.5)
    p.z = 4
    p.flap = [(0.0, 0.6)]
    p.at(0.0, x=755, y=1546, move=0.55)
    c = Prop(crumb, x=540, y=1546, s=1.2, z=5)
    c.y.k = [(0.0, 900), (0.6, 1100), (0.85, 1546)]
    c.hidden = [(0, 0.6)]
    return Scene(2.5, bg=[(0.5, aisle), (1.0, floor_y)], actors=[sh, k, p, c], grade=(40, 20, 90, 50), vig=110,
                 cam=Cam((530, 1200, 1.02), (540, 1220, 1.14), shake=(1.25, 1.6, 7)),
                 items=[me("finally, a buyer.", 0.0, 400, 64, until=1.2),
                        dict(BS(["\"coo.\""], 0.65, (720, 800), 76, ), until=1.2),
                        XS("\"JUST FOR PARTS.\"", YELLOW, 122, 1.2, (465, 410), ang=-3, wob=3, maxw=830)])


def scene6():
    m = mochi(x=420, y=1800, s=1.15)
    m.at(0.0, expr="neutral").at(1.1, expr="stare")
    m.look.k = [(0.0, (0.6, 0.8)), (1.1, (0.6, 0.8)), (1.3, (0, 0))]
    c = Prop(tuna, x=730, y=1830, s=1.1, z=6)
    c.rot.k = [(0.0, 0), (0.2, 0), (0.28, -14), (0.4, 0), (0.6, 0), (0.68, -18), (0.85, 0)]
    paw = Prop(lambda cv, t: (tube(cv, (-110, 30), (-60, -50), (0, 0), 58, CAT_C), draw(cv, ell(0, 0, 44, 34), WHITE, w=6)) if t < 1.0 else None,
               x=600, y=1700, z=7)
    paw.x.k = [(0.0, 570), (0.18, 570), (0.28, 625), (0.42, 570), (0.58, 570), (0.68, 630), (0.85, 570)]
    return Scene(2.7, bg=[(0.8, kitchen)], actors=[m, c, paw], vig=130, cam=Cam((530, 1260, 1.0), (500, 1300, 1.16)),
                 items=[me(["8 PM. so peaceful.", "the tuna won't open."], 0.0, 420, 64, bg=WHITE, until=1.3),
                        XS("...HE HAD THUMBS.", WHITE, 128, 1.3, (465, 430), ang=-3, wob=2, maxw=840)])


def scene7():
    k = kenji(x=300, s=0.9, seed=0.8)
    k.at(0.0, pose="cheer", expr="joy").at(0.9, x=500, move=0.35, pose="hold")
    k.tag = (-1, "SOLD")
    m = mochi(x=720, s=0.8)
    m.at(0.0, expr="neutral").at(1.2, expr="stare")
    h = Human(HANA, x=905, y=1500, s=0.7, seed=2.2)
    h.prop = Steps(clip)
    h.at(0.0, pose="hold", expr="smile")
    h.z = 1
    d = Prop(cane_cash, x=560, y=BELT + 10, s=0.95, z=6)
    d.x.k = [(0.0, 560), (0.5, 560), (0.9, 1010)]
    d.hidden = [(0.95, 9)]
    return Scene(2.8, bg=BG, actors=[h, belt_prop(0), k, m, d], vig=50, cam=Cam((530, 1160, 1.04), (590, 1170, 1.2)),
                 items=[me("I paid full price. $3.", 0.0, 365, 64, until=0.95),
                        dict(BS(["YOU CAME BACK!"], 0.95, (430, 350), 76), until=2.8),
                        me("(for the thumbs.)", 1.6, 1480, 64)])


def scene8():
    k = kenji(x=235)
    k.at(0.0, pose="cheer", expr="shout", talk=1.1).at(1.1, pose="panic", expr="shock", talk=2)
    k.look.k = [(0.0, (0.8, 0.2))]
    k.x.k = [(0.0, 215), (3.4, 235)]
    m = mochi(x=690)
    m.at(0.0, expr="stare")
    m.x.k = [(0.0, 670), (3.4, 690)]
    return Scene(3.4, bg=BG, actors=[belt_prop(), k, m], vig=50, cam=Cam((545, 1170, 1.14), CAM0),
                 items=[dict(XS("NEXT DAY: HE SANG.", WHITE, 116, 0.0, (465, 345), ang=-3, wob=2, maxw=840), until=1.15),
                        XS("WHO WOULD YOU RETURN?", WHITE, 106, 1.15, (465, 345), ang=-3, wob=2, maxw=850),
                        CS(["comment below.", "no receipt needed."], 1.35, 1470, 58, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("we_wish_you", 0.0, st[1], style="jolly", bpm=190)
    m.cue("we_wish_you", st[1], st[3], style="sneaky", bpm=176)
    m.cue("carol_of_the_bells", st[3], st[4], style="tension", bpm=184)
    m.cue("jingle_bells", st[4], st[5], style="jolly", bpm=180)
    m.cue("jingle_bells", st[5], st[6], style="sneaky", bpm=150, minor=True)
    m.cue("silent_night", st[6], st[7], style="musicbox", bpm=112)
    m.cue("joy_to_the_world", st[7], st[8], style="triumph", bpm=152)
    m.cue("we_wish_you", st[8], end, style="jolly", bpm=190)
    m.sfx("thud", 0.02, 0.6); m.sfx("pop", 0.9, 0.7)
    for d in (0.35, 0.8, 1.25, 1.7):
        m.sfx("scratch", st[1] + d, 0.35); m.sfx("pop", st[1] + d + 0.1, 0.6)
    m.sting(st[2] + 1.2, "ding", 0.9)
    m.sfx("pop", st[2] + 1.25, 0.8)
    m.sfx("slam", st[3] + 0.85, 0.8)
    m.sting(st[4] + 1.5, "sad", 0.6)
    m.sfx("whoosh", st[5] + 0.05, 0.7)
    m.sfx("pop", st[5] + 0.85, 0.6)
    m.sfx("slam", st[5] + 1.25, 0.7)
    m.sfx("thud", st[6] + 0.28, 0.6); m.sfx("thud", st[6] + 0.68, 0.7)
    m.sting(st[6] + 1.35, "question", 0.6)
    m.sfx("whoosh", st[7] + 0.5, 0.6)
    m.sting(st[7] + 0.95, "fanfare", 0.6)
    m.sfx("scratch", st[8] + 1.1, 0.5)
    m.sting(st[8] + 1.2, "ding", 0.6)
    m.bed("crowd", 0.0, st[5], 0.14)
    m.bed("crowd", st[7], end, 0.14)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep49", scenes, score, check="--check" in sys.argv)
