import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 50: the family fruitcake nobody has eaten since 1998. FORMAT: Pigeon rivalry (Kenji vs the pigeon vs a cake).
# First BITE wins $500. Beak, hammer, sky drop and a steamroller all lose to the cake. Then Gerald eats a slice with a
# fork... and Mom says that was her DOORSTOP. Ending: Gerald wins (first time); loops into biting the REAL cake.
# Sets: Mom's 1970s avocado-and-orange dining room, a bright daytime snowy backyard, high sky above the clouds.

YELLOW = (255, 225, 40)
RED = (226, 48, 60)
GOLD = (255, 205, 70)
OLIVE = (142, 150, 70)
ORANGE = (236, 132, 48)
BROWN = (120, 70, 44)
TOP = 1490          # table top
GY = 1560           # snow level


# ---------------------------------------------------------------- sets
def wallpaper(cv, t):
    sky(cv, (170, 176, 88), (138, 144, 66), 0, 1500)
    for r_ in range(-2, 12):
        for c in range(-2, 8):
            x, y = c * 190 + (95 if r_ % 2 else 0), r_ * 165
            cv.drawCircle(x, y, 74, fillp(ORANGE, 130))
            cv.drawCircle(x, y, 50, fillp((250, 226, 170), 150))
            cv.drawCircle(x, y, 25, fillp(BROWN, 150))
    draw(cv, rrect(-600, 1330, 1700, 2300, 2), (150, 92, 54), w=9)
    for x in range(-560, 1700, 120):
        cv.drawPath(poly([(x, 1340), (x, 2300)], close=False), strokep((118, 68, 40), 7))


def decor(cv, t):
    string_lights(cv, t, [(-200, 640), (330, 560), (760, 560), (1280, 640)], sag=70, n_per=6, seed=1)
    cv.save(); cv.translate(930, 800)                       # clock
    draw(cv, ell(0, 0, 92, 92), BROWN, w=8); draw(cv, ell(0, 0, 72, 72), (255, 246, 220), w=5)
    for a, l, w in ((t * 200, 56, 7), (t * 30 + 60, 36, 10)):
        a = math.radians(a)
        cv.drawPath(poly([(0, 0), (l * math.cos(a), l * math.sin(a))], close=False), strokep(INK, w))
    cv.restore()


ROOM = [(0.5, wallpaper), (0.75, decor)]


def table(cv, t):
    draw(cv, rrect(-500, 60, 1600, 900, 4), (206, 52, 56), w=9)
    for x in range(-480, 1600, 150):
        cv.drawRect(skia.Rect(x, 64, x + 60, 900), fillp((236, 92, 88), 150))
    draw(cv, rrect(-500, 0, 1600, 64, 10), (255, 248, 232), w=9)
    for x in range(-480, 1600, 64):
        draw(cv, ell(x, 66, 32, 22), (255, 248, 232), w=5)


def table_prop():
    return Prop(table, x=0, y=TOP, z=5)


def daysky(cv, t):
    sky(cv, (84, 176, 240), (206, 236, 252), 0, 1500)
    cv.drawCircle(860, 560, 84, fillp((255, 240, 150)))
    glow(cv, 860, 560, 190, (255, 245, 180), 90)
    clouds(cv, t, 680, a=220, speed=30)


def hills(cv, t):
    for pts, c in (([(-700, 1700), (-400, 1270), (100, 1180), (600, 1300), (1100, 1170), (1700, 1330), (1800, 1800)], (190, 220, 240)),):
        cv.drawPath(blob(pts), fillp(c))
    for x in (-60, 130, 800, 1010, 1180):
        for k in range(3):
            draw(cv, poly([(x - 80 + k * 18, 1330 - k * 70), (x + 80 - k * 18, 1330 - k * 70), (x, 1210 - k * 70)]), (50, 130, 100), w=6)


def fence(cv, t):
    for x in range(-500, 1600, 96):
        draw(cv, poly([(x, GY + 10), (x, 1400), (x + 37, 1360), (x + 74, 1400), (x + 74, GY + 10)]), (255, 190, 110), w=6)
        cv.drawPath(ell(x + 37, 1374, 34, 16), fillp(WHITE))


def yard(cv, t):
    ground(cv, GY - 40, (250, 253, 255), (186, 212, 238))
    snow_piles(cv, GY - 30)


FLAKES = Snow(90, seed=7)
YARD = [(0.2, daysky), (0.5, hills), (0.9, fence), (1.0, yard)]


def highsky(cv, t):
    sky(cv, (50, 130, 220), (170, 222, 250), 0, 1800)
    clouds(cv, t, 1500, a=230, speed=60)
    clouds(cv, t + 9, 700, a=200, speed=90, seed=3)


# ---------------------------------------------------------------- props
def cake(bite=False, tag_=True):
    def f(cv, t):
        body = rrect(-150, -150, 150, 0, 30)
        mouths = ((166, -196, 66), (186, -104, 66)) if bite else ()      # two round bites out of the right side
        cv.save()
        for m_ in mouths:
            cv.clipPath(ell(m_[0], m_[1], m_[2], m_[2]), skia.ClipOp.kDifference, True)
        draw(cv, body, (142, 78, 46), w=9)
        for x, y, c in ((-110, -60, RED), (-70, -24, GOLD), (-96, -100, (70, 180, 90)), (112, -50, GOLD), (90, -96, RED), (70, -22, (70, 180, 90))):
            cv.drawPath(rrect(x - 13, y - 11, x + 13, y + 11, 6), fillp(c))
        draw(cv, blob([(-158, -126), (-110, -184), (0, -198), (110, -184), (158, -126), (120, -98), (70, -120), (20, -96), (-40, -118), (-90, -94)]), (255, 250, 240), w=7)
        for x, c in ((-82, RED), (-28, (70, 180, 90)), (28, RED), (82, (70, 180, 90))):
            draw(cv, ell(x, -192, 21, 21), c, w=6); cv.drawCircle(x - 6, -199, 5, fillp(WHITE))
        if tag_:
            draw(cv, rrect(-62, -84, 62, -22, 8), YELLOW, w=5)
            text(cv, "1998", 0, -53, 54, INK)
        cv.restore()
        for i, (x, y, r) in enumerate(mouths):
            cv.save()
            cv.clipPath(rrect(-150, -186, 150, 0, 30), doAntiAlias=True)
            o = mouths[1 - i]
            cv.clipPath(ell(o[0], o[1], o[2], o[2]), skia.ClipOp.kDifference, True)
            cv.drawCircle(x, y, r + 14, strokep((224, 168, 104), 24)); cv.drawCircle(x, y, r, strokep(INK, 9))
            cv.restore()
    return f


def tooth(cv, t):
    draw(cv, blob([(-30, -34), (0, -26), (30, -34), (34, 0), (20, 44), (6, 10), (-6, 10), (-20, 44), (-34, 0)]), WHITE, w=7)


def burst(col=YELLOW, n=12, r=210):
    def f(cv, t):
        k = 1 + 0.12 * math.sin(t * 40)
        pts = [((r if i % 2 == 0 else r * 0.55) * k * math.cos(i * math.pi / n), (r if i % 2 == 0 else r * 0.55) * k * math.sin(i * math.pi / n)) for i in range(2 * n)]
        draw(cv, poly(pts), col, w=8)
    return f


def stand(cv, t):
    draw(cv, poly([(-40, 0), (40, 0), (24, -70), (-24, -70)]), (190, 220, 240), w=7)
    draw(cv, ell(0, -74, 190, 24), (215, 238, 250), w=7)


def cash(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1] - 46); cv.rotate(6 * math.sin(t * 6))
    draw(cv, rrect(-115, -58, 115, 58, 10), (120, 205, 130), w=7)
    text(cv, "$500", 0, 0, 92, (30, 96, 52))
    cv.restore()


class Hurt(Pigeon):
    """The pigeon, red headband; from `wrap` on its beak is in a bandage."""
    wrap = 1e9

    def draw(self, cv, t):
        super().draw(cv, t)
        if t >= self.wrap:
            hx, hy = 70 + 4 * math.sin((t + self.seed) * 1.7), -232 + 2 * math.sin((t + self.seed) * 2.4)
            draw(cv, rrect(hx + 48, hy - 20, hx + 116, hy + 34, 16), WHITE, w=6)
            for k in range(3):
                cv.drawPath(poly([(hx + 60 + k * 18, hy - 16), (hx + 54 + k * 18, hy + 30)], close=False), strokep((190, 190, 205), 5))
            for i in range(4):
                a = t * 6 + i * math.pi / 2
                text(cv, "*", hx + 96 * math.cos(a), hy - 72 + 22 * math.sin(a), 80, YELLOW, stroke=8)


def hammer(up=0.55, broke=0.75):
    def f(cv, hr, hl, t):
        x, y = hr
        if t < up: ang = -35 + 6 * math.sin(t * 30)
        elif t < broke: ang = lerp(-35, 84, (t - up) / (broke - up))
        else: ang = 70
        cv.save(); cv.translate(x, y); cv.rotate(ang)
        draw(cv, rrect(-14, -300 if t < broke else -110, 14, 60, 8), (200, 140, 80), w=7)
        if t < broke:
            draw(cv, rrect(-125, -390, 125, -270, 16), (150, 160, 184), w=9)
            cv.drawPath(rrect(-105, -374, 60, -350, 8), fillp((205, 212, 228)))
        cv.restore()
    return f


def shard(k):
    def f(cv, t):
        draw(cv, poly([(-50, -30), (20, -46), (54, 6), (4, 44), (-40, 24)] if k % 2 else [(-40, -44), (44, -30), (30, 40), (-34, 30)]), (150, 160, 184), w=8)
    return f


def crater(cv, t):
    cv.drawPath(ell(0, 0, 330, 66), fillp((160, 188, 216)))
    draw(cv, ell(0, 6, 270, 50), (84, 60, 56), w=8)
    for sd in (-1, 1):
        for k, l in enumerate((250, 190, 130)):
            cv.drawPath(poly([(sd * 230, 10 + k * 18), (sd * (290 + l / 3), 30 + k * 34), (sd * (300 + l), 22 + k * 62)], close=False), strokep((84, 60, 56), 10))


def puff(cv, t):
    r = random.Random(4)
    for i in range(14):
        a = r.uniform(math.pi, 2 * math.pi); d = min(1, t * 1.1) * r.uniform(120, 460)
        cv.drawCircle(d * math.cos(a), d * math.sin(a) * 0.8, r.uniform(26, 62), fillp(WHITE, 235))


def roller(cv, t):
    draw(cv, rrect(-330, -330, 60, -120, 20), YELLOW, w=9)
    draw(cv, rrect(-310, -300, -120, -200, 10), (255, 244, 190), w=6)
    text(cv, "ROAD CO.", -130, -156, 60, INK)
    for x in range(-320, 60, 70):
        cv.drawPath(poly([(x, -122), (x + 34, -122), (x + 20, -104), (x - 14, -104)]), fillp(INK))
    for x, r_, c in ((-240, 110, (60, 64, 82)), (130, 150, (170, 178, 198))):
        draw(cv, ell(x, -r_, r_, r_), c, w=10)
        a = min(t, 0.9) * 7
        for k in range(3):
            b = a + k * math.pi / 3
            cv.drawPath(poly([(x - r_ * .7 * math.cos(b), -r_ - r_ * .7 * math.sin(b)), (x + r_ * .7 * math.cos(b), -r_ + r_ * .7 * math.sin(b))], close=False), strokep((110, 116, 138), 9))
        draw(cv, ell(x, -r_, 24, 24), GOLD, w=6)


def forkp(cv, hr, hl, t):
    for hnd, kn in ((hr, False), (hl, True)):
        cv.save(); cv.translate(hnd[0], hnd[1])
        cv.drawPath(poly([(0, 40), (0, -90)], close=False), strokep(INK, 24)); cv.drawPath(poly([(0, 40), (0, -90)], close=False), strokep((215, 222, 236), 12))
        if kn:
            draw(cv, blob([(-12, -80), (-14, -190), (14, -200), (18, -80)]), (215, 222, 236), w=6)
        else:
            draw(cv, rrect(-32, -120, 32, -84, 10), (215, 222, 236), w=6)
            for x in (-25, 0, 25):
                draw(cv, rrect(x - 7, -185, x + 7, -110, 6), (215, 222, 236), w=5)
            draw(cv, blob([(-40, -170), (-30, -225), (20, -232), (44, -180), (0, -155)]), (142, 78, 46), w=6) if t < 0.95 else None
        cv.restore()


# ---------------------------------------------------------------- helpers
def cap(s, t, y, size=62, bg=YELLOW, until=1e9, x=SX):
    return dict(CS([s] if isinstance(s, str) else s, t, y, size, bg=bg), until=until)


def big(s, t, y=350, size=116, col=WHITE, until=1e9, **k):
    return dict(XS(s, col, size, t, (465, y), ang=-3, wob=2, maxw=825, **k), until=until)


def keno(x, y, s=0.9, **k):
    a = Human(KENJI, x=x, y=y, s=s, seed=0.6, **k)
    a.look.k = [(0.0, (0.8, 0.4))]
    return a


def pidge(x, y, s=1.15, **k):
    k.setdefault("flip", True)
    a = Hurt(x=x, y=y, s=s, band=True, seed=1.5, **k)
    a.z = 6
    return a


def bite_shot(dur, items, loop=False):
    k = keno(195, 1780, 0.98)
    k.at(0.0, pose="panic", expr="shout", talk=0.5).at(0.75, expr="shock")
    k.rot.k = [(0.0, 9), (0.12, 12), (0.4, -7), (0.7, 0)]
    c = Prop(cake(), x=555, y=TOP + 6, s=1.2, z=6)
    c.rot.k = [(0.0, 5), (0.1, -5), (0.2, 3), (0.32, 0)]
    b = Prop(burst(n=14, r=330), x=420, y=1200, s=1.25, z=-1)
    b.hidden = [(0.5, 99)]
    ts = []
    for i, (x1, y1) in enumerate(((760, 820), (560, 660), (880, 1010))):
        q = Prop(tooth, x=460, y=1250, s=1.15, z=8)
        q.x.k = [(0.0, (620, 560, 720)[i]), (0.9, x1), (1.6, x1 + 130)]
        q.y.k = [(0.0, (1130, 960, 1010)[i]), (0.55, y1), (1.6, 2100)]
        q.rot.k = [(0.0, 0), (1.6, 900 - i * 300)]
        ts.append(q)
    p = pidge(850, TOP + 6, 1.1)
    p.flap = [(0.0, 0.9)]
    return Scene(dur, bg=ROOM, actors=[k, table_prop(), b, c, p] + ts, vig=60,
                 cam=Cam((530, 1080, 1.12), (540, 1125, 1.18), shake=(0, .5, 12)), items=items)


# ---------------------------------------------------------------- scenes
def scene0():
    return bite_shot(2.3, [dict(big("HE BIT A", 0.0, 330, 150), pop=False), dict(big("28-YEAR-OLD CAKE.", 0.0, 490, 132, YELLOW), pop=False), cap("(the cake won.)", 0.9, 1490, 66)])


def scene1():
    mo = Human(MOM, x=265, y=1800, s=1.0, seed=2.0)
    mo.prop = Steps(cash)
    mo.at(0.0, pose="wave", expr="joy", talk=1.6)
    m = Cat(x=830, y=TOP + 6, s=0.62, hat="santa", seed=4.0)
    m.z = 6
    m.at(0.0, expr="neutral").at(1.2, expr="stare")
    m.look.k = [(0.0, (-0.8, 0.2))]
    m.x.k = [(0.0, 790), (1.3, 790), (1.7, 850)]
    c = Prop(cake(), x=545, y=TOP - 66, s=0.95, z=7)
    return Scene(2.6, bg=ROOM, actors=[mo, table_prop(), m, Prop(stand, x=545, y=TOP + 10, z=6), c], vig=60,
                 cam=Cam((530, 1090, 1.08), (545, 1110, 1.18)),
                 items=[big("FIRST BITE WINS $500.", 0.0, 350, 112, YELLOW), cap("uneaten since 1998.", 1.2, 500, 62, bg=WHITE)])


def scene2():
    c = Prop(cake(), x=420, y=TOP + 6, s=1.55, z=6)
    p = pidge(850, TOP + 6, 1.45)
    p.z = 7
    ks = []
    for i in range(5):
        a = 0.1 + i * 0.22
        ks += [(a, 0), (a + 0.09, -24), (a + 0.2, 0)]
    p.rot.k = [(0.0, 0)] + ks
    p.wrap = 1.35
    k = keno(190, 1800, 0.8)
    k.at(0.0, pose="think", expr="worried").at(1.35, y=1600, move=0.25, pose="cheer", expr="joy")
    bs = []
    for i in range(5):
        b = Prop(burst(r=90, n=8), x=668, y=1235 + (i % 2) * 40, s=0.9, z=8)
        a = 0.19 + i * 0.22
        b.hidden = [(0, a), (a + 0.09, 99)]
        bs.append(b)
    return Scene(2.4, bg=ROOM, actors=[k, table_prop(), c, p] + bs, vig=60, cam=Cam((540, 1090, 1.08), (600, 1110, 1.18), shake=(0.1, 1.3, 7)),
                 items=[big("*TINK TINK TINK*", 0.1, 360, 122, YELLOW, until=1.35), big("BEAK: BROKEN.", 1.35, 360, 130)])


def scene3():
    k = keno(260, 1700, 0.88)
    k.prop = Steps(hammer())
    k.at(0.0, pose="cheer", expr="shout", talk=0.6).at(0.55, pose="point").at(0.95, expr="shock", pose="point")
    c = Prop(cake(), x=720, y=1700, s=1.25, z=2)
    c.rot.k = [(0.0, 0), (0.75, 0), (0.8, 5), (0.9, -4), (1.0, 0)]
    sh = []
    for i, (dx, up) in enumerate(((-300, 500), (-120, 760), (110, 820), (280, 560))):
        q = Prop(shard(i), x=680, y=1400, s=1.1, z=5)
        q.x.k = [(0.0, 680), (0.75, 680), (1.7, 680 + dx)]
        q.y.k = [(0.0, 1400), (0.75, 1400), (1.15, 1400 - up), (1.75, 2100)]
        q.rot.k = [(0.75, 0), (1.75, 700)]
        q.hidden = [(0, 0.75)]
        sh.append(q)
    b = Prop(burst(), x=700, y=1430, s=1.1, z=1); b.hidden = [(0, 0.75), (1.0, 99)]
    p = pidge(985, 1620, 0.7); p.z = 1; p.wrap = -1
    return Scene(2.4, bg=YARD, actors=[k, c, b, p] + sh, fg=[FLAKES], vig=30, cam=Cam((540, 1200, 1.0), (560, 1230, 1.1), shake=(0.75, 1.2, 16)),
                 items=[cap("KENJI'S TURN.", 0.0, 350, 70, until=0.75), big("HAMMER: GONE.", 0.8, 360, 130), cap("CAKE: FINE.", 1.45, 500, 66, bg=WHITE)])


def scene4():
    p = pidge(520, 1130, 1.5, flip=False)
    p.wrap = -1
    p.flap = [(0, 9)]
    p.y.k = [(0.0, 1290), (0.6, 1210), (1.2, 1170)]
    c = Prop(cake(), x=540, y=1430, s=1.15, z=5)
    c.y.k = [(0.0, 1545), (0.65, 1470), (1.25, 2900)]
    c.rot.k = [(0.0, -4), (0.65, 4), (1.25, 50)]
    return Scene(1.2, bg=[(0.3, highsky)], actors=[p, c], vig=30, cam=Cam((540, 1080, 1.0), (540, 1130, 1.08)),
                 items=[big("2 MILES UP.", 0.0, 360, 140, YELLOW)])


def scene5():
    c = Prop(cake(), x=540, y=-200, s=1.25, z=4)
    c.y.k = [(0.0, 300), (0.22, 1690), (0.9, 1690)]
    cr = Prop(crater, x=540, y=1690, z=2); cr.hidden = [(0, 0.2)]
    b = Prop(burst(n=14, r=330), x=540, y=1560, z=3); b.hidden = [(0, 0.2), (0.42, 99)]
    pf = Prop(lambda cv, t: puff(cv, t - 0.2), x=540, y=1690, z=5); pf.hidden = [(0, 0.2), (0.85, 99)]
    k = keno(170, 1640, 0.72)
    k.y.k = [(0, 1640), (0.2, 1640), (0.45, 1330), (0.75, 1640)]
    k.at(0.0, pose="idle", expr="worried").at(0.2, pose="panic", expr="shock")
    p = pidge(900, 1630, 0.95); p.wrap = -1; p.z = 1
    p.y.k = [(0, 1630), (0.2, 1630), (0.45, 1330), (0.75, 1630)]
    p.flap = [(0.2, 0.75)]
    return Scene(2.0, bg=YARD, actors=[k, p, cr, b, c, pf], fg=[FLAKES], vig=30, cam=Cam((540, 1200, 1.04), (540, 1260, 1.14), shake=(0.2, .9, 30)),
                 items=[big("THE PLANET: CRACKED.", 0.55, 360, 120), cap("CAKE: STILL FINE.", 1.0, 500, 66, bg=WHITE)])


def scene6():
    c = Prop(cake(), x=790, y=1700, s=0.95, z=2)
    r = Prop(roller, x=150, y=1700, s=1.05, z=3)
    r.x.k = [(0.0, 230), (0.95, 490), (1.2, 470), (2.4, 470)]
    r.rot.k = [(0.0, 0), (0.9, 0), (1.2, -24), (1.4, -19), (2.4, -22)]
    k = keno(0, 1390, 0.6); k.z = 2
    k.at(0.0, pose="point", expr="intense").at(0.95, pose="panic", expr="shock", talk=1)
    k.x.k = [(0.0, 50), (0.95, 310), (1.2, 225), (2.4, 225)]
    k.y.k = [(0.0, 1430), (0.95, 1430), (1.2, 1560), (2.4, 1550)]
    p = pidge(0, 1350, 0.75, flip=False); p.wrap = -1; p.z = 4
    p.x.k = [(0.0, 270), (0.95, 530), (1.2, 600), (1.7, 900)]
    p.y.k = [(0.0, 1352), (0.95, 1352), (1.3, 1000), (1.7, 900)]
    p.flap = [(0.95, 9)]
    return Scene(2.4, bg=YARD, actors=[c, r, k, p], fg=[FLAKES], vig=30, cam=Cam((520, 1200, 1.0), (540, 1230, 1.08), shake=(0.95, 1.4, 18)),
                 items=[cap("so they teamed up.", 0.0, 350, 68, until=0.95), big("CAKE 4. EVERYONE 0.", 0.95, 360, 108, YELLOW)])


def scene7():
    g = Human(GERALD, x=360, y=1830, s=1.15, seed=3.0)
    g.prop = Steps(forkp)
    g.at(0.0, pose="hold", expr="neutral", talk=0.95).at(1.0, expr="smile", talk=1.0)
    g.look.k = [(0.0, (0.5, 0.6)), (0.9, (0, 0))]
    c = Prop(cake(True), x=735, y=TOP + 6, s=1.0, z=7)
    tb = table_prop()
    return Scene(2.5, bg=ROOM, actors=[g, tb, c], vig=70, cam=Cam((500, 1090, 1.08), (480, 1070, 1.2)),
                 items=[big("*MUNCH MUNCH*", 0.0, 350, 124, YELLOW, until=1.0), dict(BS(["\"Bit dry.\""], 1.0, (460, 350), 96), until=2.5),
                        cap("GERALD. ATE IT. WITH A FORK.", 1.4, 1480, 54, bg=WHITE)])


def scene8():
    mo = Human(MOM, x=300, y=1830, s=1.05, seed=2.0)
    mo.at(0.0, pose="shrug", expr="neutral", talk=1.0).at(1.0, expr="worried", talk=1.0)
    g = Human(GERALD, x=800, y=1800, s=0.92, seed=3.0)
    g.prop = Steps(None)
    g.at(0.0, pose="idle", expr="smile").at(1.0, pose="panic", expr="shock")
    g.look.k = [(0.0, (-0.8, 0))]
    c = Prop(cake(True), x=560, y=TOP + 6, s=0.85, z=7)
    return Scene(2.6, bg=ROOM, actors=[g, mo, table_prop(), c], vig=70, cam=Cam((530, 1090, 1.08), (525, 1100, 1.16), shake=(1.0, 1.4, 8)),
                 items=[cap("\"that's not the cake.\"", 0.0, 350, 68, bg=WHITE, until=1.0), big("\"THAT'S MY DOORSTOP.\"", 1.0, 360, 118),
                        cap("he gets the $500.", 1.7, 1480, 60)])


def scene9():
    return bite_shot(3.2, [dict(big("OK. THE REAL CAKE.", 0.0, 350, 120), until=1.05),
                           big("OLDEST THING", 1.05, 330, 140), big("IN YOUR FRIDGE?", 1.05, 480, 130, YELLOW),
                           cap("comment it below.", 1.3, 1490, 64)], True)


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8(), scene9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("jingle_bells", 0.0, st[2], style="jolly", bpm=182)
    m.cue("carol_of_the_bells", st[2], st[3], style="sneaky", bpm=178)
    m.cue("god_rest_ye", st[3], st[4], style="triumph", bpm=168)
    m.cue("silent_night", st[4], st[5], style="musicbox", bpm=150)
    m.cue("god_rest_ye", st[5], st[6], style="tension", bpm=176)
    m.cue("deck_the_halls", st[6], st[7], style="triumph", bpm=186)
    m.cue("we_wish_you", st[7], st[8], style="musicbox", bpm=140)
    m.cue("jingle_bells", st[8], st[9], style="sneaky", bpm=140, minor=True)
    m.cue("jingle_bells", st[9], end, style="jolly", bpm=182)
    m.sfx("boom", 0.02, 0.5); m.sfx("thud", 0.02, 0.8); m.sfx("pop", 0.9, 0.6)
    m.sting(st[1] + 0.1, "ding", 0.8)
    for i in range(5):
        m.sting(st[2] + 0.19 + i * 0.22, "ding", 0.45)
    m.sting(st[2] + 1.35, "sad", 0.6)
    m.sfx("whoosh", st[3] + 0.5, 0.8); m.sfx("boom", st[3] + 0.75, 0.9)
    m.sfx("pop", st[3] + 1.45, 0.6)
    m.sfx("whoosh", st[4] + 0.65, 0.8)
    m.sfx("slam", st[5] + 0.2, 1.0); m.sfx("boom", st[5] + 0.22, 0.7); m.sfx("thud", st[5] + 0.75, 0.6)
    m.sfx("boom", st[6] + 0.95, 0.7); m.sfx("thud", st[6] + 1.2, 0.8)
    for d in (0.1, 0.35, 0.6, 0.85):
        m.sfx("scratch", st[7] + d, 0.35)
    m.sfx("slam", st[8] + 1.0, 0.7); m.sting(st[8] + 1.7, "fanfare", 0.5)
    m.sfx("boom", st[9] + 0.02, 0.5); m.sfx("thud", st[9] + 0.02, 0.8); m.sting(st[9] + 1.05, "question", 0.6)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep50", scenes, score, check="--check" in sys.argv)
