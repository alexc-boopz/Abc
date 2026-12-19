import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED

# Part 75: HIS LANDLORD IS A CAT. FORMAT: Tier list / ranking. The yarn money (Part 74) bought a house.
# The cat ranks his tenants, worst first. Number 1 is the robot vacuum... who then eats the deed and owns the house.

IND, INDD, LEM, MINT, KN = (92, 80, 214), (70, 58, 176), (255, 214, 70), (150, 236, 206), (240, 120, 60)
POSES["reach"] = ((150, -270), (330, -380))
SN, SN2 = Snow(80, seed=76), Snow(46, seed=77, near=True)


def vac(mood="smile", hat=True, tie=False, r=200):
    """Robot vacuum: a fat disc with an LED face. Origin at the floor."""
    def f(cv, t):
        m = mood(t) if callable(mood) else mood
        shadow(cv, 0, 4, r * 1.1)
        for sd in (-1, 1):
            cv.save(); cv.translate(sd * r * .86, -8); cv.rotate(t * 900 * sd)
            for a in range(3): cv.rotate(120); cv.drawPath(poly([(0, 0), (44, 0)], close=False), strokep(INK, 10))
            cv.restore()
        draw(cv, rrect(-r, -r * .62, r, 0, r * .28), (70, 78, 104), w=11)
        draw(cv, ell(0, -r * .62, r, r * .3), (236, 240, 250), w=11); draw(cv, ell(0, -r * .66, r * .34, r * .1), (70, 220, 190), w=7)
        draw(cv, rrect(-r * .66, -r * .42, r * .66, -r * .06, 26), (16, 20, 40), w=7)
        c = (90, 255, 220) if m != "angry" else (255, 90, 90)
        for sd in (-1, 1):
            x, y = sd * r * .32, -r * .25
            if (t + .4) % 2.3 < .1: cv.drawPath(poly([(x - 16, y), (x + 16, y)], close=False), strokep(c, 9))
            elif m == "happy": cv.drawPath(poly([(x - 20, y + 9), (x, y - 13), (x + 20, y + 9)], close=False), strokep(c, 11))
            else:
                cv.drawPath(ell(x, y, 17, 21), fillp(c))
                if m in ("smug", "angry"): cv.drawRect(skia.Rect(x - 24, y - 26, x + 24, y - 4), fillp((16, 20, 40)))
        p = skia.Path(); p.moveTo(-20, -r * .17); p.quadTo(0, -r * .17 + 20, 20, -r * .17); cv.drawPath(p, strokep(c, 7))
        if tie: draw(cv, poly([(-15, -r * .06), (15, -r * .06), (24, 46), (0, 66), (-24, 46)]), (220, 40, 60), w=6)
        if hat:
            w = 10 * math.sin(t * 5); y = -r * .78
            draw(cv, blob([(-88, y), (0, y - 34), (88, y), (80, y - 40), (70 + w, y - 120), (124 + w, y - 150), (26, y - 92), (-76, y - 30)]), (215, 40, 50), w=8)
            draw(cv, ell(130 + w, y - 150, 24, 24), WHITE, w=7); draw(cv, rrect(-104, y - 24, 104, y + 16, 20), WHITE, w=7)
    return f


def carton(label, c=(222, 172, 112), w=230, h=170):
    def f(cv, t):
        draw(cv, rrect(-w / 2, -h / 2, w / 2, h / 2, 8), c, w=9); cv.drawRect(skia.Rect(-w / 2 + 5, -16 - h * .25, w / 2 - 5, 10 - h * .25), fillp(shade(c, 1.35))); text(cv, label, 0, 26, 56, INK)
    return f


def front(plate):
    """The house front that frame 1 and the last shot share."""
    def f(cv, t):
        sky(cv, (255, 132, 150), (255, 214, 170), 0, 1700)
        draw(cv, rrect(120, 640, 1500, 1760, 6), IND, w=11)
        for j in range(9): cv.drawPath(poly([(126, 760 + j * 112), (1500, 760 + j * 112)], close=False), strokep(INDD, 7))
        draw(cv, poly([(60, 700), (1600, 700), (1600, 600), (110, 600)]), WHITE, w=10)
        string_lights(cv, t, [(80, 716), (420, 724), (800, 716), (1250, 724)], sag=44)
        draw(cv, rrect(400, 930, 880, 1770, 22), WHITE, w=10); draw(cv, rrect(438, 968, 842, 1770, 12), (255, 190, 80), w=9); glow(cv, 640, 1350, 170, (255, 236, 170), 170)
        draw(cv, poly([(842, 968), (960, 1010), (960, 1800), (842, 1770)]), LEM, w=9); draw(cv, ell(936, 1400, 13, 15), WHITE, w=5)
        draw(cv, rrect(414, 826, 866, 920, 14), WHITE, w=9); text(cv, plate, 640, 873, 62, RED)
        ground(cv, 1800, WHITE, (226, 214, 250)); draw(cv, rrect(350, 1750, 930, 1806, 12), (200, 190, 240), w=9); SN(cv, t)
    return f


def rank(n, name, c=YELLOW):
    """Big medal on the left + the tenant's name."""
    def f(cv, t):
        cv.rotate(6 * math.sin(t * 5)); draw(cv, poly([((92 if i % 2 else 76) * math.cos(i * math.pi / 12), (92 if i % 2 else 76) * math.sin(i * math.pi / 12)) for i in range(24)]), c, w=9); text(cv, f"#{n}", 0, 0, 92, INK)
    return f


# ---------------------------------------------------------------- scenes
def s0():
    k = Human(KENJI, 250, 1900, 1.0, seed=.4); k.z = 4; k.at(-1, pose="panic", expr="shock", talk=9); k.look.k = [(0, (.8, -.3)), (9, (.8, -.3))]; k.rot.k = [(i * .14, -5 if i % 2 else 3) for i in range(20)]
    c = Cat(650, 1765, .98, hat="santa", acc=("tie",), seed=1.0); c.z = 3; c.at(-1, expr="smug").at(1.1, expr="stare", talk=.9); c.look.k = [(0, (-1, .2)), (9, (-1, .2))]
    bx = []
    for i, (lb, t0, x1) in enumerate((("MY STUFF", -.18, -160), ("SOCKS", .55, 560), ("MORE SOCKS", 1.3, -120))):
        q = Prop(carton(lb, w=250 + 40 * (i == 2)), x=0, y=0, z=8); q.x.k = [(t0, 600), (t0 + .3, 290), (t0 + .9, x1)]; q.y.k = [(t0, 1000), (t0 + .3, 1120), (t0 + .5, 1000), (t0 + .9, 2100)]; q.rot.k = [(t0, 0), (t0 + .9, -150)]; q.hidden = [(-9, t0)] if t0 > 0 else []; bx.append(q)
    return Scene(2.4, bg=[(.95, front("LANDLORD"))], fg=[SN2], actors=[k, c] + bx, vig=10, cam=Cam((470, 1200, 1.0), (500, 1210, 1.08), shake=(0, .4, 12)),
                 items=[dict(big("HIS LANDLORD IS A CAT.", 0, 345, 180), pop=False), dict(cap("(his OWN cat.)", 0, 500, 68, bg=WHITE), pop=False)])


def s1():
    """#5: Kenji pays in scratches and is behind on rent."""
    T = 1.15
    c = Cat(290, 1900, 1.2, hat="santa", acc=("tie",), seed=1.0); c.z = 3; c.at(-1, expr="happy").at(T + .55, expr="stare"); c.rot.k = [(i * .12, 3 if i % 2 else -3) for i in range(12)]
    k = Human(KENJI, 760, 2010, 1.12, seed=.4); k.z = 2; k.at(-1, expr="worried").at(T, expr="sad", talk=1.5); k.look.k = [(0, (-.8, .1)), (9, (-.8, .1))]
    def arm(cv, t):
        j = math.sin(t * 46) if t < T + .5 else 0; h = (420 + 20 * j, 1640 + 14 * j) if t < T + .5 else (520, 1820)
        tube(cv, (650, 1600), (600, 1810), h, 50, KENJI["top"], ow=8); draw(cv, ell(h[0], h[1], 40, 36), KENJI["skin"], w=8)
        if t < T + .5:
            for i in range(3): cv.drawPath(poly([(h[0] - 70 - i * 18, h[1] + 40 + i * 14 + 8 * j), (h[0] - 96 - i * 18, h[1] + 66 + i * 14 + 8 * j)], close=False), strokep(WHITE, 8))
    def sweat(cv, t):
        for i in range(5):
            u = (t * 1.6 + i / 5) % 1; s = 1 if i % 2 else -1; cv.drawPath(ell(765 + s * (130 + 110 * u), 1230 + 240 * u * u - 60 * u, 13, 19), fillp((110, 200, 255)))
    return Scene(2.7, bg=[(.6, rays((255, 120, 40), (255, 170, 80)))], actors=[k, c, Prop(arm, x=0, y=0, z=5), Prop(sweat, x=0, y=0, z=6), hid(Prop(rank(5, ""), x=160, y=980, s=1.1, z=2), T)], vig=10, cam=Cam((480, 1200, 1.0), (470, 1190, 1.08)),
                 items=[big("HE RANKS HIS TENANTS.", 0, 385, 175, until=T), big("HE OWES 900 SCRATCHES.", T, 385, 170, YELLOW)])


def hid(p, t0): p.hidden = [(-9, t0)]; return p


def bath(cv, t):
    sky(cv, (255, 128, 120), (255, 160, 140), 0, 1920)
    for i in range(12): cv.drawPath(poly([(-200 + i * 130, 0), (-200 + i * 130, 1920)], close=False), strokep((255, 196, 184), 7))
    for j in range(15): cv.drawPath(poly([(-300, j * 130), (1500, j * 130)], close=False), strokep((255, 196, 184), 7))
    cv.drawPath(poly([(880, 600), (880, 980)], close=False), strokep(INK, 44)); cv.drawPath(poly([(880, 600), (880, 980)], close=False), strokep((220, 226, 240), 28))


def s2():
    """#4: Gerald floods the bathroom."""
    T = 1.2
    lv = lambda t: 1690 - 210 * smooth(t / 2.4)
    g = Human(GERALD | dict(top=(250, 215, 185), top_sh=(230, 190, 160), tie=None, sash=False), 620, 1900, .95, seed=.6, flip=True); g.z = 3; g.at(-1, pose="cheer", expr="joy", talk=9); g.y.k = [(0, 2010), (2.4, 1800)]; g.rot.k = [(i * .4, 5 if i % 2 else -5) for i in range(10)]
    gd = g.draw
    def clipped(cv, t): cv.save(); cv.clipRect(skia.Rect(-900, -1200, 900, -230)); gd(cv, t); cv.restore()
    g.draw = clipped
    def tub(cv, t):
        y = lv(t); cv.save(); cv.translate(620, y); cv.rotate(4 * math.sin(t * 5))
        draw(cv, blob([(-300, -120), (300, -120), (270, 90), (170, 190), (-170, 190), (-270, 90)]), WHITE, w=11); draw(cv, rrect(-330, -150, 330, -96, 26), (255, 214, 70), w=10)
        for i in range(11): draw(cv, ell(-270 + i * 54, -160 - 12 * math.sin(t * 6 + i * 2), 42, 38), WHITE, w=6)
        cv.restore()
    c = Cat(185, 1500, .62, hat="santa", acc=("tie",), seed=1.0); c.z = 5; c.at(-1, expr="stare").at(T, expr="shock"); c.y.k = [(0, 1660), (2.4, 1450), (3, 1440)]; c.look.k = [(0, (1, 0)), (9, (1, 0))]; c.rot.k = [(i * .4, -6 if i % 2 else 6) for i in range(10)]
    def mat(cv, t): y = c.y(t); draw(cv, rrect(40, y - 10, 340, y + 40, 24), (160, 90, 220), w=9)
    def duck(cv, t):
        y = lv(t) + 20 + 12 * math.sin(t * 6); cv.save(); cv.translate(400 + 40 * math.sin(t * 2), y)
        draw(cv, ell(0, 0, 62, 40), LEM, w=8); draw(cv, ell(38, -50, 36, 34), LEM, w=8); draw(cv, poly([(68, -56), (104, -46), (68, -36)]), KN, w=6); cv.drawCircle(48, -58, 6, fillp(INK)); cv.restore()
    def water(cv, t):
        y = lv(t) + 70; p = skia.Path(); p.moveTo(-300, 2300); p.lineTo(-300, y)
        for i in range(15): p.quadTo(-300 + i * 120 + 60, y + 34 * math.sin(t * 6 + i * 1.9) - 20, -300 + (i + 1) * 120, y)
        p.lineTo(1500, 2300); p.close(); cv.drawPath(p, fillp((50, 150, 255), 205)); cv.drawPath(p, strokep(WHITE, 9))
    def jet(cv, t): cv.drawPath(poly([(880, 990), (880 + 6 * math.sin(t * 30), lv(t) + 90)], close=False), strokep((120, 210, 255), 34))
    return Scene(2.6, bg=[(.8, bath)], actors=[g, Prop(tub, x=0, y=0, z=4), Prop(jet, x=0, y=0, z=2), Prop(mat, x=0, y=0, z=4.5), c, Prop(duck, x=0, y=0, z=6), Prop(water, x=0, y=0, z=7), Prop(rank(4, ""), x=170, y=890, s=1.15, z=8)], vig=10, cam=Cam((480, 1180, 1.0), (480, 1180, 1.06)),
                 items=[big("GERALD TAKES BATHS.", 0, 385, 180, until=T), big("9-HOUR BATHS.", T, 385, 220, YELLOW)])


def knit(cv, path, box, c=KN, c2=(255, 240, 210)):
    x0, y0, x1, y1 = box; draw(cv, path, c, w=10); cv.save(); cv.clipPath(path, doAntiAlias=True)
    for j in range(int((y1 - y0) / 64) + 1):
        for col, dy, w in ((c2, 0, 11), (shade(c, .75), 30, 8)): cv.drawPath(poly([(x0 + i * 24, y0 + j * 64 + dy + (12 if i % 2 else -12)) for i in range(int((x1 - x0) / 24) + 2)], close=False), strokep(col, w))
    cv.restore(); draw(cv, path, None, w=10)


def kitchen(cv, t):
    sky(cv, (255, 216, 64), (255, 232, 130), 0, 1700)
    for i in range(9): cv.drawRect(skia.Rect(-300 + i * 220, 0, -190 + i * 220, 1660), fillp((255, 226, 104)))
    string_lights(cv, t, [(-100, 650), (300, 690), (700, 660), (1200, 690)], sag=46); ground(cv, 1660, (230, 90, 130), (180, 60, 110))


def s3():
    """#3: Mom knits. Everything."""
    T = 1.35
    def fridge(cv, t):
        draw(cv, rrect(-170, -860, 170, 0, 34), (210, 236, 244), w=11); knit(cv, rrect(-184, -660, 184, -90, 40), (-190, -650, 190, -80))
        for sd in (-1, 1): tube(cv, (sd * 176, -560), (sd * 270, -480), (sd * 236, -330 + 14 * math.sin(t * 8)), 74, KN, ow=8); draw(cv, ell(sd * 236, -318 + 14 * math.sin(t * 8), 46, 34), (255, 240, 210), w=8)
        for sd in (-1, 1): draw(cv, ell(sd * 62, -760, 36, 40), WHITE, w=7); cv.drawCircle(sd * 62 + 8 * math.sin(t * 3), -752, 14, fillp(INK))
        draw(cv, blob([(-120, -850), (0, -890), (120, -850), (96, -900), (20, -1020), (-90, -910)]), KN, w=9); draw(cv, ell(20, -1026, 34, 34), WHITE, w=8); draw(cv, rrect(-150, -880, 150, -826, 26), (255, 240, 210), w=9)
    m = Human(MOM, 720, 1890, .98, seed=.3); m.z = 3; m.at(-1, pose="present", expr="joy", talk=1.2).at(T, pose="hips", expr="smile"); m.x.k = [(0, 720), (T, 720), (T + .15, 1250)]
    f = Prop(fridge, x=270, y=1790, s=1.0, z=2); f.rot.k = [(i * .25, 3 if i % 2 else -3) for i in range(14)]; f.x.k = [(0, 270), (T, 270), (T + .15, -500)]
    c = hid(Cat(480, 1880, 1.35, hat=None, seed=1.0), T); c.z = 5; c.at(-1, expr="stare"); c.rot.k = [(0, 0), (T, 0), (T + .1, -5), (T + .25, 4), (T + .4, 0)]
    def catwear(cv, t):
        p = blob([(-158, -36), (-138, -170), (-80, -206), (0, -192), (80, -206), (138, -170), (158, -36), (0, 4)]); knit(cv, p, (-170, -190, 170, 10))
        draw(cv, rrect(-112, -222, 112, -172, 24), (255, 240, 210), w=8)
        draw(cv, blob([(-120, -440), (0, -480), (120, -440), (90, -500), (10, -590), (-90, -500)]), KN, w=8); draw(cv, ell(10, -598, 34, 34), WHITE, w=7); draw(cv, rrect(-150, -474, 150, -420, 26), (255, 240, 210), w=8)
        for sd in (-1, 1): draw(cv, ell(sd * 52, -10, 44, 28), WHITE, w=6)
    w = hid(Prop(catwear, x=480, y=1880, s=1.35, z=6), T); w.rot = c.rot
    return Scene(2.8, bg=[(.8, kitchen)], actors=[f, m, c, w, pow_(T, 480, 1400, 1.6), Prop(rank(3, ""), x=810, y=900, s=1.1, z=1)], vig=10, cam=Cam((480, 1190, 1.0), (480, 1200, 1.07), shake=(T, T + .25, 12)),
                 items=[big("MOM DRESSED THE FRIDGE.", 0, 385, 165, until=T), big("AND THE LANDLORD.", T, 385, 185, YELLOW)])


def den(cv, t):
    sky(cv, (22, 150, 170), (40, 190, 196), 0, 1700)
    for i in range(7):
        for j in range(9): cv.drawCircle(-60 + i * 200 + 100 * (j % 2), 120 + j * 180, 22, fillp((90, 220, 214)))
    draw(cv, rrect(300, 820, 660, 1660, 14), (120, 60, 160), w=11); ground(cv, 1650, (250, 170, 90), (214, 120, 70))


def s4():
    """#2: the pigeon signed for one bird."""
    T = 1.15
    P = [Pigeon(480, 1700, 1.35, seed=1)]; P[0].z = 2; P[0].hidden = [(T, 99)]
    r = random.Random(5); fl = []
    for j in range(7):
        for i in range(6):
            t0 = T + .02 + .055 * j * 1.4 + r.random() * .12; x = 20 + i * 190 + (95 if j % 2 else 0); y = 1960 - j * 135
            q = Pigeon(x, y, .82, flip=(i + j) % 2 == 0, seed=i + j * 3.1); q.hidden = [(-9, t0)]; q.x.k = [(t0, 480), (t0 + .22, x)]; q.y.k = [(t0, 1300)] + [(t0 + .22 + n * .16, y - (34 if n % 2 else 0)) for n in range(12)]; q.z = 4 + (7 - j) * .1; fl.append(q)
    c = Cat(480, 1985, .95, hat="santa", acc=("tie",), seed=1.0); c.z = 4.55; c.hidden = [(-9, T)]; c.at(-1, expr="shock"); c.y.k = [(0, 1985), (T, 1985), (T + 1.0, 1700), (3, 1690)]
    cl = Cat(850, 1890, .72, hat="santa", acc=("tie",), seed=1.0, flip=True); cl.z = 3; cl.hidden = [(T, 99)]; cl.at(-1, expr="neutral", talk=1); cl.look.k = [(0, (1, -.5)), (9, (1, -.5))]
    return Scene(2.7, bg=[(.8, den)], actors=P + [cl, c, pow_(T, 480, 1300, 1.8)] + fl + [Prop(rank(2, ""), x=160, y=890, s=1.1, z=9)], vig=10, cam=Cam((480, 1190, 1.0), (480, 1190, 1.06), shake=(T, T + .8, 12)),
                 items=[big("THE PIGEON PAID FOR 1.", 0, 385, 175, until=T), big("HE BROUGHT 60 COUSINS.", T, 385, 170, YELLOW)])


def s5():
    """#1: the vacuum."""
    T = 1.2
    X = [(0, 480)] + [(.35 + i * .45, 700 if i % 2 else 270) for i in range(9)]
    v = Prop(vac(lambda t: "happy", hat=False, r=270), x=0, y=1840, z=4); v.x.k = X; v.rot.k = [(0, 0)] + [(.2 + i * .45, -7 if i % 2 else 7) for i in range(9)]
    c = Cat(480, 1650, .92, hat="santa", acc=("tie", "glasses"), seed=1.0); c.z = 5; c.x.k = X; c.y.k = [(0, 1658), (9, 1658)]; c.rot.k = [(0, 0)] + [(.2 + i * .45, 14 if i % 2 else -14) for i in range(9)]; c.at(-1, expr="happy"); c.tailspeed.k = [(0, 3), (9, 3)]
    def conf(cv, t):
        r = random.Random(4)
        for i in range(46):
            x, y = r.uniform(-60, 1060), (r.uniform(0, 1500) + t * r.uniform(420, 760)) % 1500 + 560; cv.save(); cv.translate(x, y); cv.rotate(t * 300 + i * 40); cv.drawRect(skia.Rect(-14, -9, 14, 9), fillp((YELLOW, WHITE, (90, 220, 255), (150, 255, 120))[i % 4])); cv.restore()
    return Scene(2.6, bg=[(.6, rays((214, 30, 130), (246, 80, 170)))], actors=[Prop(conf, x=0, y=0, z=1), v, c, Prop(rank(1, "", (255, 204, 60)), x=190, y=950, s=1.35, z=3)], vig=10, cam=Cam((480, 1190, 1.0), (480, 1200, 1.07)),
                 items=[big("THE VACUUM!", 0, 385, 235, until=T), big("IT GIVES FREE RIDES.", T, 385, 180, YELLOW)])


def s6():
    """It cleans everything. Even the deed."""
    T = 1.25
    v = Prop(vac(lambda t: "happy" if t < T else "smug", hat=False, r=250), x=-200, y=1850, z=4); v.x.k = [(0, -160), (T, 350), (T + .5, 330), (3, 330)]; v.rot.k = [(0, 0), (T, 0), (T + .1, -8), (T + .3, 5), (T + .45, 0)]
    v.s.k = [(0, 1), (T, 1), (T + .12, 1.16), (T + .3, .95), (T + .45, 1.05)]
    def deed(cv, t):
        u = smooth((t - .9) / .35); cv.save(); cv.translate(lerp(690, 520, u), lerp(1640, 1800, u)); cv.rotate(-6 + 20 * u); cv.scale(1 - .75 * u, 1 - .9 * u)
        draw(cv, rrect(-200, -250, 200, 190, 10), (255, 248, 222), w=10); text(cv, "HOUSE DEED", 0, -180, 78, RED); text(cv, "OWNER:", 0, -80, 60, INK); text(cv, "whoever", 0, 0, 62, INK); text(cv, "HAS THIS", 0, 76, 78, INK); cv.restore()
    d = Prop(deed, x=0, y=0, z=3); d.hidden = [(T, 99)]
    c = Cat(760, 1960, .9, hat="santa", acc=("tie",), seed=1.0); c.z = 6; c.hidden = [(-9, T)]; c.x.k = [(0, 1200), (T, 1150), (T + .22, 800)]; c.at(-1, expr="shock", talk=0); c.talks = [(T, 9)]; c.look.k = [(0, (-1, 0)), (9, (-1, 0))]; c.rot.k = [(0, 0)] + [(T + i * .12, 5 if i % 2 else -5) for i in range(14)]
    def bits(cv, t):
        for i in range(10):
            u = (t * 2 + i / 10) % 1; x = v.x(t) + 250 + 260 * (1 - u); cv.drawPath(ell(x, 1830 - 30 * (i % 3), 9, 7), fillp((150, 110, 90), int(255 * u)))
    return Scene(2.7, bg=[(.8, lambda cv, t: (sky(cv, (40, 120, 70), (70, 170, 90), 0, 1700), [cv.drawRect(skia.Rect(-300 + i * 160, 0, -230 + i * 160, 1640), fillp((60, 150, 86))) for i in range(12)], ground(cv, 1640, (150, 90, 200), (110, 60, 160))))],
                 actors=[v, d, c, Prop(bits, x=0, y=0, z=3.5), pow_(T, 440, 1700, 1.5)], vig=10, cam=Cam((480, 1200, 1.0), (500, 1230, 1.1), shake=(T, T + .35, 18)),
                 items=[big("IT CLEANS EVERYTHING.", 0, 385, 175, until=T), big("EVEN THE DEED.", T, 385, 215, YELLOW)])


def s7():
    """Loop: frame-1 house, new landlord. Both are out."""
    k = Human(KENJI, 190, 1900, .95, seed=.4); k.z = 4; k.at(-1, pose="cold", expr="shock").at(1.2, expr="smug"); k.look.k = [(0, (.8, 0)), (9, (.8, 0))]
    c = Cat(800, 1950, .85, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="shock", talk=1.2).at(1.3, expr="stare"); c.look.k = [(0, (-.6, -.5)), (9, (-.6, -.5))]; c.x.k = [(0, 640), (.35, 800), (9, 800)]; c.y.k = [(0, 1650), (.18, 1500), (.35, 1950), (9, 1950)]
    v = Prop(vac("smug", hat=True, tie=True, r=185), x=620, y=1700, z=3); v.y.k = [(i * .28, 1700 - (14 if i % 2 else 0)) for i in range(20)]
    b = Prop(carton("MUGS", w=250), x=0, y=0, z=8); b.x.k = [(.5, 600), (.85, 780), (1.3, 1250)]; b.y.k = [(.5, 1500), (.85, 1440), (1.05, 1300), (1.4, 2100)]; b.rot.k = [(.5, 0), (1.4, 170)]; b.hidden = [(-9, .5)]
    return Scene(4.2, bg=[(.95, front("LANDLORD"))], fg=[SN2], actors=[k, c, v, b, pow_(.35, 800, 1850, 1.2)], vig=10, cam=Cam((490, 1200, 1.06), (470, 1200, 1.0)),
                 items=[big("NEW LANDLORD.", 0, 345, 215), CS(["WHO WAS YOUR", "WORST ROOMMATE?"], .9, 512, 56, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def hum(m, t, d, g=.18, f0=150):
    tt = np.arange(int(d * music.SR)) / music.SR; f = f0 + 40 * np.sin(2 * np.pi * 2.2 * tt); ph = 2 * np.pi * np.cumsum(f) / music.SR
    m._add((np.sin(ph) + .4 * np.sin(2 * ph) + .15 * m.rng.standard_normal(len(tt))) * np.minimum(1, np.minimum(tt, d - tt) * 12) * .5, t, g)


def slurp(m, t, g=.6):
    tt = np.arange(int(.35 * music.SR)) / music.SR; f = 180 + 1500 * (tt / .35) ** 2; m._add((np.sin(2 * np.pi * np.cumsum(f) / music.SR) + .5 * m.rng.standard_normal(len(tt))) * np.sin(np.pi * tt / .35) * .5, t, g)


def coo(m, t, g=.3, k=1.0):
    tt = np.arange(int(.4 * music.SR)) / music.SR; f = k * (420 + 60 * np.sin(2 * np.pi * 5 * tt)); m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.sin(np.pi * tt / .4) * (.6 + .4 * np.sin(2 * np.pi * 28 * tt)) * .5, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="jolly", bpm=214)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=186)
    m.cue("joy_to_the_world", s[2], s[3], style="sneaky", bpm=196)
    m.cue("silent_night", s[3], s[3] + 1.3, style="musicbox", bpm=150)
    m.cue("deck_the_halls", s[3] + 1.5, s[4], style="sneaky", bpm=170, minor=True)
    m.cue("carol_of_the_bells", s[4], s[4] + 1.12, style="sneaky", bpm=180)
    m.cue("carol_of_the_bells", s[4] + 1.15, s[5], style="triumph", bpm=224)
    m.cue("jingle_bells", s[5], s[6], style="triumph", bpm=218)
    m.cue("jingle_bells", s[6], s[6] + 1.2, style="jolly", bpm=218)
    m.cue("silent_night", s[6] + 1.5, s[7], style="tension", bpm=170, minor=True)
    m.cue("we_wish_you", s[7], end, style="jolly", bpm=214)
    m.sfx("thud", .14, .7); m.sfx("thud", .85, .6); m.sfx("thud", 1.6, .6); meow(m, 1.15, .35)
    for i in range(12): m.sfx("pop", s[1] + i * .13, .16)
    m.sting(s[1] + 1.2, "sad", .45); m.bed("rain", s[2], s[3], .35); m.sting(s[2] + 1.22, "ding", .5)
    m.sting(s[3] + .1, "chime", .5); m.sfx("slam", s[3] + 1.36, .6); coo(m, s[4] + .2); coo(m, s[4] + .65, .3, 1.15)
    m.sfx("boom", s[4] + 1.16, .7)
    for i in range(9): coo(m, s[4] + 1.2 + i * .14, .2, .85 + .09 * (i % 5))
    m.sting(s[5] + .05, "fanfare", .5); hum(m, s[5], 2.5); hum(m, s[6], 1.2, .25); slurp(m, s[6] + .95, .8); m.sfx("slam", s[6] + 1.27, .6); meow(m, s[6] + 1.45, .5)
    m.sfx("thud", s[7] + .35, .8); m.sfx("thud", s[7] + .87, .5); m.sting(s[7] + .95, "question", .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep75", scenes, score, check="--check" in sys.argv)
