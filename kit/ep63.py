import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, santahat, YELLOW, RED
from ep62 import Crab, gift, gifts

# Part 63: HE BROKE SANTA. FORMAT: You decide. The raft lands on Santa, 9 days before Christmas. Kenji has to find a new one:
# tryouts for Mom, the cat, Kenji himself and a tiny crab that turns out to be a genius. Vote: A KENJI or B THE CRAB.

SUIT = dict(GERALD, skin=(255, 214, 190), hair=WHITE, top=RED, top_sh=(165, 25, 40), pants=(190, 35, 48), shoes=(40, 36, 44), mustache=False, tie=None, sash=False, eye=(40, 120, 210))
POSES["hug"] = ((95, -440), (95, -440))
POSES["sled"] = ((200, -420), (200, -420))


class Santa(Human):
    """The real one: round glasses, huge beard, hat. patched=True adds bandages."""
    def __init__(self, *a, patched=False, hat=True, **k): super().__init__(SUIT, *a, **k); self.patched = patched; self.hat = hat

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        j = 12 * abs(math.sin(t * 17)) if self.talking(t) else 0
        draw(cv, blob([(-166, 0), (-100, 50), (0, 44), (100, 50), (166, 0), (172, 130), (100, 240 + j), (0, 290 + j), (-100, 240 + j), (-172, 130)]), (250, 250, 255), w=8)
        draw(cv, ell(0, 112, 34, 14 + j * 1.8 + (16 if expr == "shout" else 0)), (120, 30, 40), w=6)
        draw(cv, blob([(-110, 90), (-50, 42), (0, 58), (50, 42), (110, 90), (40, 94), (0, 76), (-40, 94)]), WHITE, w=7)
        for x in (-74, 0, 74): cv.drawPath(self._arc(x, 196, 26, 10, up=False), strokep((205, 208, 225), 7))
        draw(cv, ell(0, 28, 30, 24), (255, 150, 140), w=6)
        for sd in (-1, 1): cv.drawPath(ell(sd * 62, -18, 54, 54), strokep((235, 180, 60), 9))
        if self.hat: santahat(cv, t, 0, -150, 1.28)
        if self.patched:
            for a in (-24, 20):
                cv.save(); cv.translate(86, -112); cv.rotate(a + 10); draw(cv, rrect(-56, -15, 56, 15, 8), (255, 226, 180), w=6); cv.restore()


# ---------------------------------------------------------------- sets
SN, SN2 = Snow(100, seed=6), Snow(110, seed=9, near=True)


def pole_far(cv, t):
    """Indigo polar night with a huge green and pink aurora, glowing workshop."""
    sky(cv, (26, 22, 96), (92, 70, 190), 0, 1600); stars(cv, t, 80, 8, 900)
    for j, (c, y) in enumerate((((90, 255, 180), 700), ((255, 110, 210), 860), ((90, 220, 255), 1000))):
        for i in range(126):
            x = -200 + i * 12; yy = y + 70 * math.sin(i * .087 + t * 1.2 + j * 2)
            p = skia.Paint(AntiAlias=False, Shader=skia.GradientShader.MakeLinear([skia.Point(0, yy - 330), skia.Point(0, yy)], [C(c, 0), C(c, 125)]))
            cv.drawRect(skia.Rect(x, yy - 330, x + 12, yy), p)
    draw(cv, blob([(-300, 1640), (-100, 1330), (160, 1420), (420, 1290), (700, 1440), (960, 1310), (1400, 1640)]), (150, 160, 236), w=8)


def workshop(cv, t):
    house(cv, t, x0=600, y0=1660, w=560, h=440, wall=(214, 60, 70), roof=(130, 40, 70), door=(255, 190, 80))
    draw(cv, rrect(58, 900, 112, 1660, 10), WHITE, w=9)                                  # the pole
    cv.save(); cv.clipPath(rrect(62, 904, 108, 1656, 8))
    for i in range(10): cv.drawPath(poly([(50, 930 + i * 90), (120, 890 + i * 90), (120, 934 + i * 90), (50, 974 + i * 90)]), fillp(RED))
    cv.restore(); glow(cv, 85, 868, 120, (255, 220, 120), 160); draw(cv, ell(85, 868, 52, 52), (255, 210, 70), w=9)


def snowfloor(cv, t): ground(cv, 1640, (244, 248, 255), (186, 204, 246)); snow_piles(cv, 1650)


POLE = [(.4, pole_far), (.7, workshop), (.9, snowfloor), (1.0, SN)]


def ward(cv, t):
    """Mint infirmary."""
    sky(cv, (190, 248, 224), (128, 222, 196), 0, 1620)
    for i in range(-2, 9): cv.drawRect(skia.Rect(i * 170, 0, i * 170 + 84, 1620), fillp(WHITE, 90))
    draw(cv, rrect(620, 720, 900, 1010, 20), (60, 50, 150), w=10); moon(cv, 810, 800, 34)
    cv.drawPath(poly([(760, 724), (760, 1006)], close=False), strokep(INK, 8))
    draw(cv, rrect(150, 760, 330, 940, 22), WHITE, w=9); cv.drawRect(skia.Rect(222, 786, 258, 914), fillp(RED)); cv.drawRect(skia.Rect(176, 832, 304, 868), fillp(RED))
    string_lights(cv, t, [(-60, 640), (460, 690), (1140, 640)], sag=44, n_per=8)
    ground(cv, 1600, (255, 190, 170), (236, 146, 134))


def stage(a, b, fl):
    """Audition stage: curtains and spotlights."""
    def f(cv, t):
        rays(a, b, 470, 1200)(cv, t)
        for sd in (-1, 1):
            x = 540 + sd * 650; cone = poly([(x, 300), (470 - 300, 1700), (470 + 300, 1700)]); cv.drawPath(cone, fillp((255, 255, 210), 34))
        ground(cv, 1660, fl, shade(fl, .7)); cv.drawPath(poly([(-400, 1660), (1500, 1660)], close=False), strokep(INK, 10))
        for sd in (-1, 1):
            for i in range(3):
                x = 540 + sd * (470 + i * 70); draw(cv, blob([(x - 50, -60), (x + 50, -60), (x + 44 + 10 * math.sin(t * 2 + i), 900), (x + 60, 1700), (x - 60, 1700), (x - 44, 900)]), shade((196, 30, 70), 1 - .08 * i), w=8)
    return f


def skyride(cv, t):
    """Pink dawn, clouds rushing past."""
    sky(cv, (255, 120, 150), (255, 224, 150), 0, 1920); glow(cv, 200, 760, 320, (255, 250, 200), 190); cv.drawCircle(200, 760, 110, fillp((255, 246, 190)))
    for i in range(9):
        z = .5 + (i % 3) * .35; x = (i * 260 - t * 700 * z) % 1900 - 400; y = 800 + (i * 377) % 1050
        for dx, r in ((-90, 46), (-25, 70), (55, 58), (110, 36)): cv.drawCircle(x + dx * z, y - r * .4 * z, r * z, fillp(WHITE, 220))


def roofs(cv, t):
    """Teal night roofs."""
    sky(cv, (10, 80, 120), (60, 190, 190), 0, 1700); stars(cv, t, 60, 12, 1000); moon(cv, 180, 800, 80); SN(cv, t)
    for i in range(6): draw(cv, poly([(-200 + i * 260, 1500), (-70 + i * 260, 1330 - (i % 2) * 70), (60 + i * 260, 1500)]), (24, 70, 110), w=8)
    draw(cv, poly([(-300, 1960), (460, 1560), (1300, 1960), (1300, 2600), (-300, 2600)]), (214, 84, 90), w=11)
    draw(cv, blob([(-320, 1950), (460, 1545), (1320, 1950), (460, 1630)]), (248, 252, 255), w=9)


# ---------------------------------------------------------------- props
def dizzy(cx, cy, r=170, t0=-1):
    def f(cv, t):
        if t < t0: return
        for i in range(5):
            a = t * 5 + i * 2 * math.pi / 5; x, y = cx + r * math.cos(a), cy + r * .34 * math.sin(a)
            draw(cv, poly([(x + (36 if k % 2 == 0 else 15) * math.sin(k * math.pi / 5), y - (36 if k % 2 == 0 else 15) * math.cos(k * math.pi / 5)) for k in range(10)]), YELLOW, w=6)
    return Prop(f, x=0, y=0, z=8)


def planks(t0, x=480, y=1560):
    r = random.Random(5); ps = [(r.uniform(-620, 620), r.uniform(500, 1000), r.uniform(-500, 500), i % 2) for i in range(9)]
    def f(cv, t):
        u = t - t0 + .12
        if u < .12: return
        for vx, vy, w, c in ps:
            cv.save(); cv.translate(x + vx * u * 1.3, y - vy * u + 900 * u * u); cv.rotate(w * u); draw(cv, rrect(-100, -22, 100, 22, 14), (212, 146, 90) if c else (190, 122, 74), w=8); cv.restore()
    return Prop(f, x=0, y=0, z=7)


def puff(t0, y=1780):
    def f(cv, t):
        u = (t - t0) / .7
        if 0 <= u < 1:
            for i in range(10): cv.drawCircle(480 + (i - 4.5) * 110 * (1 + u), y - 130 * math.sin(i * 1.7) ** 2 * u, 90 * (1 - u) + 4, fillp(WHITE, int(235 * (1 - u))))
    return Prop(f, x=0, y=0, z=2)


def squash(T):
    """Kenji standing on a flat Santa, from time T."""
    k = Human(KENJI, 560, 1735, .98, seed=.9); k.z = 3
    k.rot.k = [(T + i * .18, 5 if i % 2 else -5) for i in range(26)]
    s = Santa(890, 1845, .98, seed=.2); s.z = 4; s.rot.k = [(-9, -86), (99, -86)]
    return k, s


# ---------------------------------------------------------------- scenes
def s0():
    k, s = squash(-.1); k.at(-1, pose="panic", expr="shock", talk=4); s.at(-1, pose="cheer", expr="shock"); k.look.k = [(0, (-.3, 1)), (1, (-.3, 1)), (1.2, (0, 0))]
    return Scene(2.3, bg=POLE, fg=[SN2], actors=[k, s, planks(-.12), puff(-.12), pow_(-.12, 480, 1600, 1.2), dizzy(300, 1590)], vig=20, cam=Cam((470, 1190, 1.1), (490, 1170, 1.0), shake=(0, .45, 20)),
                 items=[dict(big("HE BROKE SANTA.", 0, 380, 190), pop=False), dict(cap("9 days before Christmas.", 0, 550, 70), pop=False)])


def s1():
    """Infirmary: Santa in plaster."""
    s = Santa(400, 2010, 1.0, seed=.2, patched=True); s.z = 2; s.at(0, pose="idle", expr="sad", talk=1.1).at(1.15, pose="point", expr="shout", talk=1.2); s.look.k = [(0, (0, 0)), (1.1, (0, 0)), (1.3, (1, 0))]
    def bed(cv, t):
        draw(cv, rrect(40, 1640, 800, 2300, 60), (110, 120, 240), w=10); draw(cv, rrect(30, 1620, 810, 1710, 40), WHITE, w=10)
        for i in range(5): draw(cv, ell(130 + i * 145, 1830, 30, 30), (255, 220, 90), w=0)
        for q in (0, 1):                                                                 # plastered feet, hanging
            y = 1570 + 12 * math.sin(t * 3 + q); x = 620 + q * 130
            draw(cv, blob([(x - 55, 1760), (x - 50, y), (x, y - 50), (x + 50, y), (x + 55, 1760)]), WHITE, w=9)
            for j in range(3): cv.drawPath(poly([(x - 44, y + 34 + j * 44), (x + 44, y + 14 + j * 44)], close=False), strokep((190, 200, 220), 6))
    k = Human(KENJI, 850, 1900, .66, seed=.9); k.z = 5; k.at(0, pose="beg", expr="sad").at(1.2, expr="shock", pose="panic"); k.look.k = [(0, (-1, 0)), (9, (-1, 0))]
    return Scene(2.5, bg=[(.85, ward)], actors=[s, Prop(bed, x=0, y=0, z=3), k], vig=30, cam=Cam((490, 1190, 1.0), (470, 1190, 1.08), shake=(1.15, 1.5, 12)),
                 items=[cap("\"8 BILLION gifts. my BACK.\"", 0, 390, 66, bg=WHITE, until=1.15), big("\"FIND A NEW ME!\"", 1.15, 390, 180, YELLOW)])


def letter(cv, r, l, t):
    cv.save(); cv.translate(r[0] - 10, r[1] - 60); cv.rotate(-6 + 3 * math.sin(t * 5)); draw(cv, rrect(-100, -130, 100, 110, 8), (255, 250, 230), w=8); text(cv, "PONY", 0, -50, 62, RED); text(cv, "PLS", 0, 40, 62, RED); cv.restore()


class HatMom(Human):
    def _head(self, cv, t, e): super()._head(cv, t, e); santahat(cv, t, 0, -190, 1.2)


def s2():
    T = 1.2
    m = HatMom(MOM, 350, 1860, 1.0, seed=.4); m.z = 3; m.at(0, pose="point", expr="neutral", talk=1.0).at(T, pose="hips", expr="smug", talk=1.1); m.prop.set(-1, letter); m.prop.set(T, None)
    m.look.k = [(0, (.9, 0)), (T, (.9, 0)), (T + .2, (0, 0))]
    c = Cat(x=800, y=1870, s=.72, seed=1.0); c.z = 4; c.y.k = [(0, 2900), (T, 2900), (T + .25, 1850), (T + .35, 1870)]; c.at(0, expr="stare")
    def sign(cv, t):
        if t > T + .2: cv.save(); cv.translate(800, 1800); cv.rotate(3 * math.sin(t * 5)); draw(cv, rrect(-120, -50, 120, 50, 10), (255, 250, 230), w=8); text(cv, "PONY", 0, 2, 76, INK); cv.restore()
    return Scene(2.5, bg=[(.8, stage((110, 60, 220), (150, 100, 255), (255, 200, 120)))], actors=[m, c, Prop(sign, x=0, y=0, z=5)], vig=30, cam=Cam((490, 1190, 1.0), (500, 1200, 1.06)),
                 items=[big("TRYOUT 1: MOM", 0, 375, 150), cap("\"we have a pony", T, 520, 68, bg=WHITE), cap("AT HOME.\"", T + .1, 625, 80)])


def s3():
    """The cat in the sleigh, pushing gifts off."""
    def sleigh(cv, t):
        draw(cv, blob([(-330, -190), (-360, -330), (-250, -250), (40, -220), (230, -200), (330, -330), (380, -270), (290, -60), (0, -30), (-270, -50)]), RED, w=11)
        cv.drawPath(poly([(-250, -130), (240, -120)], close=False), strokep((255, 210, 80), 14))
        p = skia.Path(); p.moveTo(-330, 20); p.lineTo(260, 20); p.cubicTo(380, 20, 400, -90, 330, -90); cv.drawPath(p, strokep(INK, 34)); cv.drawPath(p, strokep((255, 210, 80), 18))
        for x in (-180, 150): cv.drawPath(poly([(x, -40), (x, 16)], close=False), strokep(INK, 18))
    bob = [(i * .35, 1720 + (22 if i % 2 else -10)) for i in range(9)]
    sl = Prop(sleigh, x=440, z=4, s=1.12); sl.y.k = bob; sl.rot.k = [(0, -5), (9, -5)]
    c = Cat(x=350, s=.98, hat="santa", seed=1.0); c.z = 3; c.y.k = [(a, y - 165) for a, y in bob]; c.at(0, expr="stare").at(1.3, expr="smug"); c.look.k = [(0, (1, .6)), (1.2, (1, .6)), (1.5, (0, 0))]
    gs = []
    for i, col in enumerate(((110, 90, 240), (40, 190, 150), (255, 150, 40))):
        T = .35 + i * .42; g = Prop(lambda cv, t, c=col: gift(cv, t, 78, 150, c), x=0, y=0, z=5); g.x.k = [(0, 560 + i * 12), (T - .25, 600), (T, 740), (T + .6, 830)]; g.y.k = [(0, 1480 if i == 0 else 1480), (T, 1470), (T + .25, 1640), (T + .6, 2250)]; g.rot.k = [(T - .05, 0), (T + .6, 150)]
        if i: g.hidden = [(-1, T - .3)]
        gs.append(g)
    return Scene(2.4, bg=[(.6, skyride)], actors=[sl, c, *gs], vig=20, cam=Cam((500, 1250, 1.08), (490, 1230, 1.0)),
                 items=[big("TRYOUT 2: THE CAT", 0, 375, 150), cap("he pushed them ALL off.", .5, 520, 68, bg=WHITE, until=1.5), big("\"delivered.\"", 1.5, 530, 130, YELLOW)])


def s4():
    """Kenji stuck head first in a chimney, then launched."""
    T = 1.35
    def legs(cv, t):
        for sd in (-1, 1):
            a = 60 * math.sin(t * 16 + sd); tube(cv, (sd * 48, 60), (sd * 90, -90), (sd * 70 + a, -230), 68, RED); cv.save(); cv.translate(sd * 70 + a, -250); cv.rotate(a * .5); draw(cv, ell(14, 0, 64, 34), (245, 245, 250), w=8); cv.drawPath(rrect(-46, -34, 76, -18, 6), fillp((220, 60, 60))); cv.restore()
    L = Prop(legs, x=470, y=1330, s=1.25, z=2); L.hidden = [(T, 9)]
    def chim(cv, t):
        j = 5 * math.sin(t * 50) if T - .4 < t < T + .2 else 0
        draw(cv, rrect(300 + j, 1330, 640 + j, 1800, 6), (186, 78, 66), w=11)
        cv.save(); cv.clipPath(rrect(305 + j, 1335, 635 + j, 1795, 6))
        for r in range(5):
            for q in range(4): draw(cv, rrect(306 + j + q * 84 - (r % 2) * 30, 1410 + r * 76, 376 + j + q * 84 - (r % 2) * 30, 1470 + r * 76, 6), (216, 104, 84), w=5)
        cv.restore()
        draw(cv, rrect(270 + j, 1310, 670 + j, 1390, 12), (248, 252, 255), w=11)
    def fire(cv, t):
        u = t - T
        if u > -.35:
            h = 180 if u < 0 else 620 * max(.3, 1 - u)
            glow(cv, 470, 1250, 300, (255, 170, 60), 190)
            for w, c, q in ((150, (255, 90, 40), 1), (100, (255, 170, 40), .75), (54, (255, 240, 140), .5)):
                draw(cv, blob([(470 - w, 1330), (470 - w * .9, 1330 - h * q * .4), (470 + 30 * math.sin(t * 30), 1330 - h * q), (470 + w * .9, 1330 - h * q * .4), (470 + w, 1330)]), c, w=0)
    k = Human(dict(KENJI, top=RED, top_sh=(165, 25, 40)), 470, 1400, .8, seed=.9); k.z = 3; k.hidden = [(-1, T)]; k.at(0, pose="cheer", expr="shout", talk=4); k.y.k = [(T, 1500), (T + .3, 1330), (T + .75, 900), (T + 1.2, 420)]; k.x.k = [(T, 470), (T + 1.2, 560)]; k.rot.k = [(T, 0), (T + .3, -8), (T + 1.2, 60)]
    f = Prop(fire, x=0, y=0, z=1)
    return Scene(2.5, bg=[(.7, roofs)], actors=[L, f, k, Prop(chim, x=0, y=0, z=4)], vig=40, cam=Cam((480, 1230, 1.08), (490, 1200, 1.0), shake=(T, T + .5, 24)),
                 items=[big("TRYOUT 3: KENJI", 0, 375, 150, until=T), cap("stuck. (the fire is ON.)", .5, 520, 68, bg=WHITE, until=T), big("*FWOOOSH*", T, 385, 210, YELLOW)])


def s5():
    """A very small crab, a very large pile."""
    c = Crab(470, 1780, .78, z=6); c.snap = [(.75, 3)]; c.y.k = [(0, 1780), (.7, 1780), *[(.8 + i * .1, 1780 - (34 if i % 2 else 0)) for i in range(18)]]
    cols = [(255, 160, 40), (110, 90, 240), (255, 120, 200), (40, 180, 220), (90, 200, 110)]; pile = []
    for i in range(18):
        col, row = i % 6, i // 6; T = .75 + i * .075; x = 80 + col * 156 + row % 2 * 30; y = 1690 - row * 180
        g = Prop(lambda cv, t, k=cols[(i * 3 + row) % 5], h=150 + 20 * (i % 2): gift(cv, t, 72, h, k), x=x, y=y, z=2 + row * .1); g.hidden = [(-1, T)]; g.y.k = [(T, y - 500), (T + .16, y + 14), (T + .24, y)]; g.x.k = [(T, 470), (T + .16, x)]; pile.append(g)
    return Scene(2.6, bg=[(.8, stage((0, 150, 170), (40, 200, 210), (255, 236, 190)))], actors=[*pile, c], vig=30, cam=Cam((470, 1400, 1.35), (490, 1230, 1.0), shake=(.8, 2, 6)),
                 items=[big("TRYOUT 4: ...A CRAB?", 0, 375, 130), big("400 GIFTS. 9 SECONDS.", 1.0, 530, 125, YELLOW)])


def s6():
    """Santa in love, Kenji furious."""
    s = Santa(430, 2080, 1.22, seed=.2, patched=True); s.z = 3; s.at(0, pose="hug", expr="joy", talk=1.1); s.rot.k = [(i * .4, 4 if i % 2 else -4) for i in range(8)]
    c = Crab(430, 1660, .58, z=5); c.y.k = [(i * .2, 1800 - (14 if i % 2 else 0)) for i in range(14)]
    k = Human(KENJI, 1010, 1990, .84, seed=.9); k.z = 6; k.x.k = [(1.0, 1300), (1.25, 830), (9, 830)]; k.at(0, pose="panic", expr="shout", talk=3); k.look.k = [(0, (-1, 0)), (9, (-1, 0))]
    def hearts(cv, t):
        for i in range(7):
            u = (t * .8 + i * .29) % 1; x = 120 + i * 120 + 24 * math.sin(t * 4 + i); y = 1500 - u * 800
            cv.save(); cv.translate(x, y); cv.scale(.8, .8); draw(cv, blob([(0, 50), (-56, -4), (-34, -50), (0, -22), (34, -50), (56, -4)]), (255, 70, 120), w=8); cv.restore()
    return Scene(2.2, bg=[(.6, rays((255, 130, 170), (255, 176, 200)))], actors=[s, c, k, Prop(hearts, x=0, y=0, z=1)], vig=20, cam=Cam((470, 1230, 1.0), (500, 1230, 1.06)),
                 items=[big("\"HE'S PERFECT.\"", 0, 380, 185, YELLOW), cap("\"HE IS 4 INCHES TALL!\"", 1.1, 550, 70, bg=WHITE)])


def s7():
    """Face-off: A vs B."""
    def split(cv, t):
        sky(cv, (255, 130, 50), (255, 90, 60), 0, 1920); p = poly([(1700, -300), (620 + 14 * math.sin(t * 8), -300), (400 + 14 * math.sin(t * 8), 2300), (1700, 2300)]); draw(cv, p, (40, 130, 240), outline=WHITE, w=26)
    k = Human(KENJI, 255, 1880, .78, seed=.9); k.z = 3; k.x.k = [(0, -300), (.2, 270), (.3, 250)]; k.at(0, pose="hips", expr="intense"); k.look.k = [(0, (1, 0)), (9, (1, 0))]
    santah = Prop(lambda cv, t: santahat(cv, t, 0, 0, .9), x=255, y=1318, z=4); santah.x.k = k.x.k
    c = Crab(735, 1860, .98, z=3); c.x.k = [(0, 1400), (.2, 715), (.3, 735)]; c.snap = [(.4, 3)]
    L = lambda s, x, y, col: Prop(lambda cv, t: text(cv, s, x, y, 220, col, stroke=26), x=0, y=0, z=8)
    return Scene(1.9, bg=[(.3, split)], actors=[k, santah, c, L("A", 190, 990, YELLOW), L("B", 760, 990, YELLOW)], vig=20, cam=Cam((490, 1200, 1.0), (490, 1210, 1.06), shake=(.18, .5, 14)),
                 items=[big("SANTA CAN'T DECIDE.", 0, 380, 150), cap("so YOU decide.", .6, 530, 72)])


def s8():
    """Loop: he is healed, for one second."""
    T = .95
    k, s = squash(T); k.y.k = [(T - .22, 500), (T, 1735)]; k.hidden = [(-1, T - .22)]; k.at(-1, pose="panic", expr="shock", talk=9)
    s.rot.k = [(-9, 0), (T, 0), (T + .1, -86)]; s.x.k = [(-9, 480), (T, 480), (T + .1, 890)]; s.y.k = [(-9, 1800), (T, 1800), (T + .1, 1845)]
    s.at(-1, pose="cheer", expr="joy", talk=1.8).at(T, expr="shock")
    return Scene(4.2, bg=POLE, fg=[SN2], actors=[k, s, planks(T), puff(T), pow_(T, 480, 1600, 1.2), dizzy(300, 1590, t0=T)], vig=20, cam=Cam((490, 1170, 1.0), (470, 1190, 1.1), shake=(T, T + .45, 24)),
                 items=[cap("\"my back is BETTER!\"", 0, 390, 76, bg=WHITE, until=T), big("AGAIN?!", T, 370, 170, until=9), CS(["NEW SANTA?", "A: KENJI  B: THE CRAB"], T + .5, 570, 72, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, st[1], style="triumph", bpm=190, minor=True)
    m.cue("silent_night", st[1], st[1] + 1.15, style="musicbox", bpm=96, minor=True)
    m.cue("carol_of_the_bells", st[1] + 1.15, st[2], style="tension", bpm=200)
    m.cue("we_wish_you", st[2], st[3], style="sneaky", bpm=186)
    m.cue("jingle_bells", st[3], st[4], style="jolly", bpm=198)
    m.cue("god_rest_ye", st[4], st[4] + 1.35, style="sneaky", bpm=200)
    m.cue("carol_of_the_bells", st[4] + 1.35, st[5], style="triumph", bpm=220)
    m.cue("silent_night", st[5], st[5] + .75, style="sneaky", bpm=130)
    m.cue("deck_the_halls", st[5] + .75, st[6], style="jolly", bpm=224)
    m.cue("silent_night", st[6], st[7], style="musicbox", bpm=120)
    m.cue("god_rest_ye", st[7], st[8], style="triumph", bpm=196)
    m.cue("we_wish_you", st[8], st[8] + .9, style="jolly", bpm=200)
    m.cue("joy_to_the_world", st[8] + .95, end, style="triumph", bpm=190, minor=True)
    m.sfx("slam", 0, 1.0); m.sfx("boom", 0, .8); m.sfx("scratch", .25, .3)
    m.sfx("slam", st[1] + 1.15, .8)
    m.sfx("pop", st[2] + 1.3, .9); m.sting(st[2] + 1.45, "ding", .5)
    m.bed("wind", st[3], st[4], .4)
    for i in range(3): m.sfx("whoosh", st[3] + .33 + i * .42, .8); m.sfx("pop", st[3] + .3 + i * .42, .6)
    for i in range(4): m.sfx("thud", st[4] + .15 + i * .28, .4)
    m.sfx("boom", st[4] + 1.35, 1.0); m.sfx("whoosh", st[4] + 1.4, 1.0)
    for i in range(18): m.sfx("pop", st[5] + .75 + i * .075, .5)
    m.sting(st[5] + 2.15, "ding", .6)
    m.sting(st[6], "chime", .6); m.sfx("whoosh", st[6] + 1.0, .8)
    m.sfx("slam", st[7] + .2, 1.0)
    m.sfx("whoosh", st[8] + .7, .9); m.sfx("slam", st[8] + .95, 1.0); m.sfx("boom", st[8] + .95, .8); m.sting(st[8] + 1.5, "question", .6)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep63", scenes, score, check="--check" in sys.argv)
