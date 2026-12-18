import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, can, Chick, meow, chirp, YELLOW, RED
from ep62 import Crab
from ep69 import Cage, Bird, bread

# Part 70: MY HUMAN IS MISSING. FORMAT: Mochi's POV. He throws a party, destroys the couch... then it's dinner time and
# cans need thumbs. The pigeon pays to give Kenji back. The big slow-motion reunion is for the can opener. Or is it?

TURQ, TURQ2 = (30, 196, 190), (16, 140, 168); ORANGE = (255, 132, 40); LILAC = (196, 160, 255); GRAPE = (74, 40, 130)
POSES["hug"] = ((300, -520), (300, -520)); POSES["lap"] = ((120, -210), (120, -210)); POSES["open"] = ((60, -360), (60, -360)); POSES["bars"] = ((150, -400), (150, -400))
SN = Snow(80, seed=12)


# ---------------------------------------------------------------- sets
def lounge(party=1.0):
    """Turquoise flat with a disco ball, round rug and a checkered kitchen strip."""
    def f(cv, t):
        sky(cv, TURQ, TURQ2, 0, 1600)
        for i in range(-3, 13):
            for j in range(6): draw(cv, poly([(i * 110 + (j % 2) * 55, 640 + j * 170), (i * 110 + 26 + (j % 2) * 55, 680 + j * 170), (i * 110 + (j % 2) * 55, 720 + j * 170), (i * 110 - 26 + (j % 2) * 55, 680 + j * 170)]), (80, 222, 210), w=0, a=110)
        draw(cv, rrect(60, 720, 360, 1110, 14), (255, 244, 220), w=9); cv.save(); cv.clipPath(rrect(88, 748, 332, 1082, 6), doAntiAlias=True)
        sky(cv, (60, 40, 140), (240, 110, 160), 748, 1082); SN(cv, t); cv.restore(); cv.drawPath(poly([(210, 748), (210, 1082)], close=False), strokep((255, 244, 220), 12))
        if party:
            bx, by = 860, 850
            cols = ((255, 80, 150), YELLOW, (120, 255, 160), (150, 120, 255), ORANGE)
            for i in range(10):
                a = t * 1.3 + i * math.pi / 5; cv.drawPath(poly([(bx, by), (bx + 1700 * math.cos(a), by + 1700 * math.sin(a)), (bx + 1700 * math.cos(a + .16), by + 1700 * math.sin(a + .16))]), fillp(cols[i % 5], 95))
            cv.drawPath(poly([(bx, -100), (bx, by)], close=False), strokep(INK, 8)); draw(cv, ell(bx, by, 82, 82), (206, 214, 240), w=9)
            cv.save(); cv.clipPath(ell(bx, by, 78, 78), doAntiAlias=True)
            for i in range(-5, 7):
                for j in range(-4, 5):
                    if (i + j + int(t * 8)) % 3 == 0: cv.drawRect(skia.Rect(bx + i * 24 + (t * 60) % 24, by + j * 20, bx + i * 24 + 18 + (t * 60) % 24, by + j * 20 + 15), fillp(WHITE if (i * j) % 2 else (255, 150, 210)))
            cv.restore()
        string_lights(cv, t, [(-60, 620), (460, 660), (1140, 620)], sag=34, n_per=8)
        ground(cv, 1600, (250, 110, 120), (200, 64, 110)); draw(cv, ell(500, 1790, 560, 120), LILAC, w=9); cv.drawPath(ell(500, 1786, 460, 88), strokep(WHITE, 10))
    return f


def kitchen(cv, t):
    """Grape kitchen at night, a fridge and a hanging lamp cone."""
    sky(cv, GRAPE, (110, 60, 170), 0, 1500)
    for i in range(-4, 12):
        for j in range(5): draw(cv, rrect(i * 130, 760 + j * 130, i * 130 + 118, 878 + j * 130, 8), (124, 74, 186), w=0, a=150)
    draw(cv, rrect(700, 800, 1060, 1640, 30), (190, 240, 236), w=10); cv.drawPath(poly([(700, 1130), (1060, 1130)], close=False), strokep(INK, 9)); draw(cv, rrect(730, 980, 756, 1090, 10), WHITE, w=6); draw(cv, rrect(730, 1170, 756, 1330, 10), WHITE, w=6)
    cv.drawPath(poly([(370, 660), (490, 660), (860, 1900), (0, 1900)]), fillp((255, 240, 160), 60, blur=14))
    cv.drawPath(poly([(430, -100), (430, 600)], close=False), strokep(INK, 9)); draw(cv, poly([(370, 600), (490, 600), (540, 680), (320, 680)]), ORANGE, w=9)
    ground(cv, 1560, (70, 190, 170), (36, 130, 140))


def street(cv, t):
    """Lemon dawn street with pastel houses."""
    sky(cv, (255, 226, 110), (255, 170, 120), 0, 1500)
    for i, c in enumerate(((255, 120, 150), (110, 200, 250), (150, 110, 230), (70, 200, 150))):
        x = -180 + i * 340; h = 520 + 90 * (i % 2); draw(cv, rrect(x, 1480 - h, x + 310, 1560, 6), c, w=9)
        draw(cv, poly([(x - 30, 1480 - h), (x + 155, 1330 - h), (x + 340, 1480 - h)]), WHITE, w=9)
        for q in (60, 190): draw(cv, rrect(x + q, 1560 - h, x + q + 66, 1650 - h, 6), (255, 240, 160), w=7)
    ground(cv, 1500, WHITE, (220, 214, 250)); SN(cv, t)


def snowset(cv, t):
    """Sunset hills for the romantic run."""
    sky(cv, (255, 96, 130), (255, 206, 120), 0, 1450); draw(cv, ell(480, 1180, 250, 250), (255, 240, 170), w=0)
    for x, y, r, c in ((60, 1640, 560, (230, 130, 190)), (980, 1660, 600, (210, 110, 190))): draw(cv, ell(x, y, r, 300), c, w=0)
    for i, x in enumerate((-40, 120, 840, 1010)): draw(cv, poly([(x, 1080 + 40 * (i % 2)), (x - 110, 1480), (x + 110, 1480)]), (120, 50, 130), w=0)
    ground(cv, 1460, (255, 236, 244), (236, 190, 226)); SN(cv, t)


# ---------------------------------------------------------------- props
def sofa(wreck=False):
    def f(cv, t):
        c = ORANGE; d = shade(c, .82)
        if not wreck:
            draw(cv, rrect(-380, -430, 380, -60, 60), d, w=10); draw(cv, rrect(-340, -220, 340, -50, 34), c, w=10)
            for sd in (-1, 1): draw(cv, rrect(sd * 390 - 70, -310, sd * 390 + 70, -20, 46), c, w=10)
        else:
            for a in ([(-360, -20), (-360, -400), (360, -400), (360, -20)], [(-360, -180), (360, -180)], [(-120, -400), (-120, -180)], [(120, -400), (120, -180)]): cv.drawPath(poly(a, close=False), strokep(INK, 40)); cv.drawPath(poly(a, close=False), strokep((190, 120, 70), 24))
            for i in range(6):
                x = -290 + i * 116; p = [(x + (22 if k % 2 else -22), -190 - k * (15 + 2 * math.sin(t * 9 + i))) for k in range(8)]; cv.drawPath(poly(p, close=False), strokep(INK, 16)); cv.drawPath(poly(p, close=False), strokep((210, 220, 240), 8))
            for i in range(9): draw(cv, blob([(-400 + i * 98, 0), (-390 + i * 98, -40 - 14 * (i % 3)), (-350 + i * 98, -52), (-316 + i * 98, -20), (-330 + i * 98, 6)]), WHITE if i % 2 else c, w=8)
    return f


def thumb(cv, x, y, s, flip=1):
    cv.save(); cv.translate(x, y); cv.scale(s * flip, s); SK = KENJI["skin"]
    draw(cv, blob([(-20, -10), (-34, -90), (-10, -120), (20, -96), (24, -20)]), SK, w=9); draw(cv, rrect(-60, -30, 66, 80, 34), SK, w=9)
    for j in range(3): cv.drawPath(poly([(14, -2 + j * 26), (58, -2 + j * 26)], close=False), strokep(INK, 7))
    draw(cv, rrect(-56, 80, 60, 130, 8), KENJI["top"], w=8); cv.restore()


def poster(big_=True):
    def f(cv, t):
        draw(cv, rrect(-230, -640, 230, 0, 8), (255, 250, 228), w=10); text(cv, "MISSING", 0, -570, 112, RED)
        draw(cv, rrect(-190, -500, 190, -210, 8), (130, 206, 255), w=8)
        for sd in (-1, 1): thumb(cv, sd * 88, -350, .95, sd)
        text(cv, "2 THUMBS", 0, -148, 86, INK); text(cv, "+ 1 human (optional)", 0, -62, 35, INK, path=ARCH)
    return f


def photo(cv, t):
    draw(cv, rrect(-110, -130, 110, 130, 12), (255, 206, 70), w=9); draw(cv, rrect(-84, -104, 84, 104, 6), (130, 206, 255), w=6)
    cv.save(); cv.clipPath(rrect(-84, -104, 84, 104, 6), doAntiAlias=True); cv.translate(0, 30); cv.scale(.46, .46); PK._head(cv, .5, "joy"); cv.restore()


PK = Human(KENJI)


def confetti(n=46, seed=3):
    r = random.Random(seed); P = [(r.uniform(0, 1080), r.uniform(0, 1500), r.uniform(240, 520), r.uniform(0, 6), r.choice((RED, YELLOW, WHITE, (255, 110, 190), (90, 120, 255)))) for _ in range(n)]
    def f(cv, t):
        for x, y, v, a, c in P:
            cv.save(); cv.translate(x + 30 * math.sin(t * 3 + a), 560 + (y + v * t) % 1400); cv.rotate((t * 200 + a * 60) % 360); cv.drawRect(skia.Rect(-13, -7, 13, 7), fillp(c)); cv.restore()
    return Prop(f, x=0, y=0, z=8)


def cash(cv, t):
    for i in range(3):
        cv.save(); cv.rotate(-16 + i * 16); draw(cv, rrect(-80, -40, 80, 40, 8), (120, 210, 120), w=7); draw(cv, ell(0, 0, 24, 24), (220, 250, 210), w=5); cv.restore()


def hop(a, y, h, p, n=34): a.y.k = [(i * p, y - (h if i % 2 else 0)) for i in range(n)]


# ---------------------------------------------------------------- scenes
def party(c):
    """The shared frame-1 cast: crab and chick dancing by the couch."""
    cr = Crab(170, 1890, .8, z=7); cr.snap = [(0, 9)]; cr.rot.k = [(i * .2, 10 if i % 2 else -10) for i in range(22)]
    ch = Chick(850, 1880, 1.15, z=7); ch.at(-1, talk=9, expr="happy"); hop(ch, 1880, 60, .16)
    return [Prop(sofa(), x=500, y=1790, s=1.0, z=1), c, cr, ch, confetti()]


def s0():
    c = Cat(500, 1640, 1.15, hat="santa", acc=("glasses",), seed=1.0); c.z = 5; c.at(-1, talk=4, expr="happy"); c.rot.k = [(i * .18, 7 if i % 2 else -7) for i in range(14)]; hop(c, 1640, 46, .18, 14)
    fl = []
    for i, (x, a) in enumerate(((140, -.3), (880, .1), (170, .7), (870, 1.15))):
        q = Prop(can, x=x, y=0, s=.95, z=6); q.y.k = [(a, 1500), (a + .45, 960), (a + .9, 1560)]; q.rot.k = [(a, 0), (a + .9, 400)]; q.hidden = [(a + .9, 99), (-2, a)]; fl.append(q)
    return Scene(2.2, bg=[(.85, lounge())], actors=party(c) + fl, vig=20, cam=Cam((490, 1130, 1.08), (500, 1110, 1.0)),
                 items=[dict(big("MY HUMAN IS MISSING.", 0, 385, 160), pop=False), dict(cap("(best day EVER.)", 0, 530, 68, bg=WHITE), pop=False)])


def s1():
    """The couch."""
    T = 1.15
    a = Prop(sofa(), x=480, y=1770, s=1.05, z=2); a.at(T, hide=9); b = Prop(sofa(True), x=480, y=1770, s=1.05, z=2); b.at(-1, hide=1 + T)
    a.rot.k = [(i * .07, 2.5 if i % 2 else -2.5) for i in range(18)]
    c = Cat(480, 1650, 1.0, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="shock").at(T, expr="smug"); c.x.k = [(0, 230), (.28, 720), (.56, 230), (.84, 720), (T, 480)]; c.rot.k = [(0, 20), (.28, -20), (.56, 20), (.84, -20), (T, 0)]
    def fluff(cv, t):
        r = random.Random(5)
        for i in range(34):
            q = r.uniform(0, T); u = t - q; x0, vx, vy = r.uniform(160, 800), r.uniform(-360, 360), r.uniform(500, 1000); k = r.choice((WHITE, ORANGE)); z = r.uniform(16, 34)
            if 0 < u < 1.3: draw(cv, ell(x0 + vx * u, 1520 - vy * u + 800 * u * u, z, z * .8), k, w=6)
    return Scene(2.3, bg=[(.85, lounge(0))], actors=[a, b, c, Prop(fluff, x=0, y=0, z=7), pow_(T, 480, 1400, 1.2)], vig=20, cam=Cam((480, 1180, 1.04), (480, 1210, 1.14), shake=(0, T, 9)),
                 items=[big("NO HUMAN. NO RULES.", 0, 385, 165, until=T), big("(it was a couch.)", T, 385, 150, YELLOW)])


def s2():
    """Dinner time."""
    T, U = 1.0, 2.0
    c = Cat(300, 1800, 1.15, hat="santa", seed=1.0); c.z = 4; c.at(-1, expr="neutral").at(T, expr="stare").at(U, expr="shock"); c.look.k = [(0, (.9, .3)), (U, (.9, .3)), (U + .1, (0, .2))]
    k = Prop(can, x=720, y=1800, s=2.0, z=5); k.rot.k = [(T, 0), (T + .12, -12), (T + .25, 0), (T + .4, 0), (T + .52, -16), (T + .66, 0)]
    def paw(cv, t):
        e = max(0, math.sin((t - T) * math.pi / .4)) if T <= t < U - .2 else 0
        if e: tube(cv, (420, 1720), (500, 1640), (lerp(470, 590, e), 1690), 58, CAT_C); draw(cv, ell(lerp(470, 590, e), 1690, 46, 40), WHITE, w=8)
        if t >= U:
            for x, f in ((120, 1), (480, -1)):
                tube(cv, (300 - f * 110, 1650), (x, 1640), (x, 1500), 58, CAT_C); draw(cv, ell(x, 1490, 62, 58), WHITE, w=8); draw(cv, ell(x, 1506, 24, 19), (255, 150, 170), w=0)
                for j in (-1, 0, 1): cv.drawCircle(x + j * 27, 1472 - (6 if j == 0 else 0), 10, fillp((255, 150, 170)))
    return Scene(3.0, bg=[(.8, kitchen)], actors=[c, k, Prop(paw, x=0, y=0, z=6), pow_(U, 300, 1420, 1.1)], vig=50, cam=Cam((480, 1190, 1.0), (440, 1250, 1.12), shake=(U, U + .25, 12)),
                 items=[big("THEN: DINNER TIME.", 0, 385, 165, until=T), big("OPEN. ...OPEN!", T, 385, 190, until=U), big("I HAVE NO THUMBS.", U, 385, 178, YELLOW)])


def s3():
    """The poster."""
    p = Prop(poster(), x=350, y=1640, s=1.2, z=4); p.s.k = [(0, 2.4), (.16, 1.2)]; p.rot.k = [(0, -14), (.16, -3)]
    sm = [Prop(poster(), x=x, y=y, s=.42, z=2) for x, y in ((40, 1330), (720, 1270), (940, 1330))]
    for i, q in enumerate(sm): q.at(-1, hide=1.5 + i * .16); q.rot.k = [(0, (-6, 4, 8)[i])]
    c = Cat(810, 1830, .95, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="worried" if 0 else "neutral").at(1.0, expr="smug", talk=.7); c.look.k = [(0, (-.9, -.4)), (1, (-.9, -.4)), (1.2, (0, 0))]
    return Scene(2.6, bg=[(.85, street)], actors=[p, c] + sm, fg=[Snow(40, seed=3, near=True)], vig=20, cam=Cam((480, 1140, 1.0), (470, 1190, 1.08), shake=(.14, .4, 16)),
                 items=[big("SO I WANT HIM BACK.", 0, 385, 165, until=1.1), big("(parts of him.)", 1.1, 385, 175, YELLOW)])


def s4():
    """The pigeon returns its pet."""
    T, U = .9, 1.95
    g = Cage(310, 1760, .96, shades=True); g.k.at(-1, pose="cheer", expr="joy", talk=3); g.x.k = [(0, -420), (.4, 310)]; g.rot.k = [(0, 10), (.4, -4), (.55, 0)]
    b = Bird(650, 1800, 1.05); b.z = 7; b.x.k = [(0, -60), (.4, 650)]; b.walks = [(0, .4)]; b.flap = [(T, T + .7), (U, 9)]; b.expr.set(-1, "angry")
    m = Prop(cash, x=700, y=1400, s=1.0, z=8); m.at(-1, hide=1 + U); m.rot.k = [(i * .15, 9 if i % 2 else -9) for i in range(24)]; m.s.k = [(U, .2), (U + .2, 1.25)]
    c = Cat(900, 1920, .62, hat="santa", seed=1.0); c.z = 9; c.at(-1, expr="neutral").at(U, expr="shock"); c.look.k = [(0, (-.9, -.2))]
    br = Prop(bread, x=0, y=0, s=1.2, z=9); br.x.k = [(T, 330), (T + .4, 640)]; br.y.k = [(T, 1200), (T + .2, 1080), (T + .4, 1500)]; br.rot.k = [(T, 0), (T + .4, 400)]; br.hidden = [(-1, T), (T + .4, 99)]
    return Scene(3.0, bg=[(.6, rays((60, 110, 240), (100, 160, 255), 480, 1250))], actors=[g, b, m, c, br], vig=20, cam=Cam((480, 1170, 1.0), (520, 1200, 1.06), shake=(T + .4, T + .6, 12)),
                 items=[cap("pigeon: \"take him BACK.\"", 0, 385, 74, bg=WHITE, until=T), big("\"MORE SOURDOUGH!\"", T, 385, 170, until=U), big("\"I'LL PAY YOU!!\"", U, 385, 195, YELLOW)])


def s5():
    """The slow-motion reunion."""
    T = 1.75
    k = Human(KENJI, 60, 1790, .92, seed=.9); k.z = 4; k.x.k = [(0, 110), (T, 330)]; k.walks = [(0, T)]; k.at(-1, pose="hug", expr="joy", talk=2.6).at(T + .12, expr="shock"); k.look.k = [(0, (.9, .3)), (9, (.9, .3))]
    c = Cat(950, 1840, .9, hat="santa", seed=1.0); c.z = 5; c.x.k = [(0, 930), (T, 720)]; c.walks = [(0, T)]; c.at(-1, expr="happy").at(T, expr="stare"); c.look.k = [(0, (-.9, -.3))]; hop(c, 1840, 46, .29, 7)
    q = Prop(can, x=545, y=1840, s=1.25, z=7); q.at(-1, hide=1 + T); q.y.k = [(T, 1200), (T + .16, 1840)]; q.rot.k = [(T, -50), (T + .16, 0)]
    def hearts(cv, t):
        if t > T: return
        for i in range(8):
            u = (t * .5 + i * .125) % 1; x = 70 + i * 120; y = 1480 - 760 * u; r = 24 + 8 * (i % 3); p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - 2 * r, y - r * .2, x - r, y - r * 1.5, x, y - r * .4); p.cubicTo(x + r, y - r * 1.5, x + 2 * r, y - r * .2, x, y + r); draw(cv, p, (255, 70, 120), w=6)
    return Scene(3.1, bg=[(.6, snowset), (1, hearts)], actors=[k, c, q, pow_(T + .16, 545, 1780, .8)], vig=30, cam=Cam((500, 1220, 1.0), (500, 1270, 1.12), shake=(T + .16, T + .4, 14)),
                 items=[big("\"MOCHIII!!\"", 0, 385, 210, until=T), big("OPEN THIS.", T, 385, 230, YELLOW)])


def s6():
    """I did not miss him."""
    T = 1.5
    k = Human(KENJI, 400, 1860, .96, seed=.9); k.z = 3; k.at(-1, pose="lap", expr="sleep"); k.rot.k = [(0, -5), (1.5, -3), (3.2, -5)]
    c = Cat(640, 1860, .95, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare").at(T, expr="sleep"); c.rot.k = [(0, 0), (T, 0), (T + .5, -13)]
    f = Prop(photo, x=640, y=1730, s=1.15, z=6); f.at(-1, hide=1 + T - .25); f.y.k = [(T - .25, 2100), (T + .15, 1740)]; f.rot.k = [(T, 10), (T + .5, -10)]
    e = [Prop(can, x=x, y=y, s=.75, z=6) for x, y in ((150, 1900), (90, 1830), (880, 1900))]
    def zz(cv, t):
        for i in range(3): u = (t * .5 + i / 3) % 1; text(cv, "z", 560 + 110 * u, 1260 - 240 * u, 56 + 46 * u, WHITE, stroke=12)
    return Scene(3.1, bg=[(.8, kitchen)], actors=[k, c, f, Prop(zz, x=0, y=0, z=8)] + e, vig=70, cam=Cam((480, 1200, 1.0), (530, 1300, 1.15)),
                 items=[big("I DID NOT MISS HIM.", 0, 385, 165), cap("(delete this part.)", T + .35, 535, 72, bg=WHITE)])


def s7():
    """Loop: the same party, but the human is home."""
    c = Cat(500, 1640, 1.15, hat="santa", acc=("glasses",), seed=1.0); c.z = 5; c.at(-1, expr="neutral")
    c.acc = (); c.at(0, expr="stare")
    k = Human(KENJI, 760, 1800, 1.0, seed=.9); k.z = 4; k.at(-1, pose="cheer", expr="joy", talk=9); k.rot.k = [(i * .2, 9 if i % 2 else -9) for i in range(24)]; hop(k, 1800, 60, .2)
    c.x.k = [(0, 330)]
    a = party(c); a.insert(1, k); a[3].x.k = [(0, 120)]; a[4].x.k = [(0, 560)]
    return Scene(3.8, bg=[(.85, lounge())], actors=a, vig=20, cam=Cam((500, 1110, 1.0), (490, 1130, 1.08)),
                 items=[big("HOW DO I LOSE HIM AGAIN?", 0, 350, 140), CS(["your pet loves:", "YOU or your THUMBS?"], .9, 550, 66, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="jolly", bpm=220)
    m.cue("jingle_bells", s[1], s[1] + 1.15, style="tension", bpm=224); m.cue("jingle_bells", s[1] + 1.35, s[2], style="musicbox", bpm=130)
    m.cue("god_rest_ye", s[2], s[2] + 2.0, style="sneaky", bpm=168)
    m.cue("we_wish_you", s[3], s[4], style="sneaky", bpm=196, minor=True)
    m.cue("deck_the_halls", s[4], s[5], style="triumph", bpm=214)
    m.cue("joy_to_the_world", s[5], s[5] + 1.75, style="triumph", bpm=112)
    m.cue("silent_night", s[6], s[7], style="musicbox", bpm=104)
    m.cue("jingle_bells", s[7], end, style="jolly", bpm=220)
    for a in (.15, .55, 1.15, 1.6): m.sfx("pop", a, .5)
    for i in range(6): chirp(m, .1 + i * .32, .25)
    for i in range(4): m.sfx("scratch", s[1] + i * .28, .5)
    m.sfx("boom", s[1] + 1.15, .7); m.sting(s[1] + 1.35, "ding", .6)
    m.sfx("thud", s[2] + 1.15, .7); m.sfx("thud", s[2] + 1.55, .7); m.sting(s[2] + 2.02, "sad", .8); meow(m, s[2] + 2.05, .7)
    m.sfx("slam", s[3] + .14, 1.0); m.sting(s[3] + 1.15, "ding", .6)
    for i in range(3): m.sfx("pop", s[3] + 1.5 + i * .16, .5)
    m.sfx("whoosh", s[4] + .02, .8); m.sfx("thud", s[4] + .4, .8); m.sfx("pop", s[4] + 1.3, .8); m.sting(s[4] + 1.98, "chime", .7)
    m.sfx("slam", s[5] + 1.9, 1.1); m.sfx("scratch", s[5] + 1.74, .7); m.sting(s[5] + 2.2, "question", .5); meow(m, s[5] + 2.3, .6)
    m.sting(s[6] + 1.6, "chime", .6)
    for i in range(11): chirp(m, s[7] + .1 + i * .32, .22)
    meow(m, s[7] + .9, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep70", scenes, score, check="--check" in sys.argv)
