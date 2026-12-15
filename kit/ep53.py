import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 53: the family Christmas card photo. FORMAT: Tier list / ranking (Mom ranks the ruined photos, #5 to #1).
# Each shot plays live, then the shutter fires: the picture FREEZES and shrinks into a polaroid on a corkboard.
# 47 photos, all bad: pigeon photobomb, the sneeze (Gerald's wig), the self-timer trip, mixed-up sweater sizes, and
# the accident where everyone is laughing. She picks #1... and crops Kenji out (the pigeon stays). Ending: Mom + pigeon.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
GOLD = (255, 205, 70)
FL = 1600


# ---------------------------------------------------------------- freeze + polaroid
class Frozen:
    """Plays an actor normally until `f`, then holds that instant."""
    def __init__(self, a, f):
        self.a, self.f, self.z = a, f, a.z

    def render(self, cv, t):
        self.a.render(cv, min(t, self.f))


def fz(fn, f):
    return lambda cv, t: fn(cv, min(t, f))


def polaroid(f, rank=None, pin=RED):
    def g(cv, t):
        if t < f:
            return
        u = ease_out_back(min(1, (t - f) / .22))
        x0, x1 = lerp(-60, 62, u), lerp(1140, 1018, u)
        y0, y1 = lerp(-60, 640, u), lerp(1980, 1600, u)
        b = lerp(0, 34, u)
        hole = skia.Rect(x0, y0, x1, y1)
        out = skia.Path(); out.addRect(skia.Rect(-200, -200, W + 200, H + 200)); out.addRect(hole)
        out.setFillType(skia.PathFillType.kEvenOdd)
        cv.drawPath(out, fillp((214, 160, 104)))
        cv.save(); cv.clipPath(out, doAntiAlias=True)
        r = random.Random(5)
        for _ in range(420):
            cv.drawCircle(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 7), fillp((170, 116, 70) if r.random() < .6 else (240, 196, 144), 150))
        cv.restore()
        fr = skia.Path(); fr.addRect(skia.Rect(x0 - b, y0 - b, x1 + b, y1 + b * 4)); fr.addRect(hole)
        fr.setFillType(skia.PathFillType.kEvenOdd)
        cv.drawPath(fr, fillp((252, 250, 244))); cv.drawPath(fr, strokep(INK, 9))
        draw(cv, ell(540, y0 - b + 4, 24, 24), pin, w=7); cv.drawCircle(533, y0 - b - 4, 7, fillp(WHITE, 200))
        a = 1 - min(1, (t - f) / .2)
        if a > 0:
            cv.drawRect(skia.Rect(0, 0, W, H), fillp(WHITE, int(235 * a)))
        if rank:
            k = 2.4 - 1.4 * min(1, max(0, (t - f - .12) / .14))
            if t > f + .12:
                cv.save(); cv.translate(800, 1480); cv.rotate(-12 + 2 * math.sin(t * 9)); cv.scale(k, k)
                draw(cv, ell(0, 0, 112, 112), GOLD if rank == "#1" else RED, w=10)
                cv.drawPath(ell(0, 0, 92, 92), strokep(WHITE, 6))
                text(cv, rank, 0, 0, 118, WHITE, stroke=12); text(cv, rank, 0, 0, 118, WHITE)
                cv.restore()
    return g


# ---------------------------------------------------------------- sets
def softbox(cv, x, y, sd):
    cv.drawPath(poly([(x, y), (x + sd * 20, 1720)], close=False), strokep(INK, 22))
    glow(cv, x - sd * 60, y, 210, (255, 250, 210), 110)
    draw(cv, poly([(x + sd * 40, y - 40), (x + sd * 40, y + 60), (x - sd * 70, y + 170), (x - sd * 110, y - 120)]), (52, 48, 70), w=9)
    draw(cv, poly([(x - sd * 70, y + 170), (x - sd * 110, y - 120), (x - sd * 136, y - 116), (x - sd * 98, y + 180)]), (255, 252, 226), w=7)


def studio(wall, paper, kind="hills"):
    snow = Snow(120, seed=3)

    def f(cv, t):
        sky(cv, shade(wall, 1.1), shade(wall, .82), 0, FL)
        for x in range(-400, 1500, 120):
            cv.drawPath(poly([(x, 0), (x, FL)], close=False), strokep(shade(wall, .86), 7))
        ground(cv, FL, shade(wall, .62), shade(wall, .4))
        sw = 5 * math.sin(t * 2)
        draw(cv, rrect(40, 590, 1040, 636, 22), (120, 90, 80), w=9)
        pp = poly([(70, 630), (1010, 630), (1016 + sw, FL + 20), (1130, 1900), (-50, 1900), (64 + sw, FL + 20)])
        draw(cv, pp, paper, w=9)
        cv.save(); cv.clipPath(pp, doAntiAlias=True)
        if kind == "hills":
            cv.drawCircle(820, 800, 66, fillp((255, 246, 190)))
            cv.drawPath(ell(220, 1560, 560, 300), fillp(WHITE, 150)); cv.drawPath(ell(900, 1590, 520, 280), fillp(WHITE, 210))
            for x, y, s in ((170, 1290, 70), (330, 1320, 50), (940, 1340, 64)):
                for j in range(3):
                    cv.drawPath(poly([(x - s, y - j * s * .6), (x + s, y - j * s * .6), (x, y - s * 1.3 - j * s * .6)]), fillp((60, 160, 110)))
        elif kind == "rays":
            for k in range(14):
                a = k * math.pi / 7
                cv.drawPath(poly([(540, 1200), (540 + 1500 * math.cos(a), 1200 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a + .22), 1200 + 1500 * math.sin(a + .22))]), fillp(WHITE, 90))
        elif kind == "dots":
            for i in range(9):
                for j in range(11):
                    cv.drawCircle(90 + i * 120 + (j % 2) * 60, 690 + j * 110, 20, fillp(WHITE, 130))
        elif kind == "plaid":
            for k in range(-2, 12):
                cv.drawRect(skia.Rect(k * 130, 600, k * 130 + 52, 1900), fillp((20, 90, 60), 110))
                cv.drawRect(skia.Rect(0, 600 + k * 130, 1100, 652 + k * 130), fillp((20, 90, 60), 110))
                cv.drawRect(skia.Rect(k * 130 + 84, 600, k * 130 + 92, 1900), fillp(YELLOW, 150))
        cv.restore()
        softbox(cv, 30, 900, -1); softbox(cv, 1050, 900, 1)
        snow(cv, t)
    return f


def yard(cv, t):
    sky(cv, (40, 150, 255), (190, 232, 255), 0, 1450)
    cv.drawCircle(830, 720, 80, fillp((255, 236, 120))); glow(cv, 830, 720, 190, (255, 240, 150), 90)
    clouds(cv, t, 780, a=170)
    for x, s in ((60, 1.0), (260, .7), (980, 1.1)):
        for j in range(3):
            draw(cv, poly([(x - 130 * s, 1400 - j * 110 * s), (x + 130 * s, 1400 - j * 110 * s), (x, 1210 * 1 - j * 110 * s + 190 * (1 - s))]), (34, 130, 100), w=7)
    ground(cv, 1390, (250, 253, 255), (170, 206, 245)); snow_piles(cv, 1400)


def desk(cv, t):
    """Mom's lilac kitchen with the wall of rejected photos."""
    sky(cv, (176, 140, 236), (214, 190, 250), 0, 1920)
    r = random.Random(8)
    C_ = [(255, 160, 170), (120, 214, 230), (255, 214, 100), (150, 226, 160)]
    for j in range(6):
        for i in range(5):
            x, y = 20 + i * 240, 560 + j * 230
            cv.save(); cv.translate(x, y); cv.rotate(r.uniform(-9, 9) + 2 * math.sin(t * 3 + i + j))
            draw(cv, rrect(-90, -90, 90, 110, 4), WHITE, w=6); cv.drawRect(skia.Rect(-74, -74, 74, 64), fillp(C_[(i + j * 2) % 4]))
            cv.drawCircle(-20, 0, 24, fillp((255, 222, 196))); cv.drawPath(poly([(-46, -8), (-34, -44), (-20, -26), (-6, -46), (8, -6)]), fillp((38, 42, 78)))
            cv.drawPath(poly([(-55, -62), (60, 54)], close=False), strokep(RED, 13)); cv.drawPath(poly([(60, -62), (-55, 54)], close=False), strokep(RED, 13))
            cv.restore()


def hall(cv, t):
    sky(cv, (255, 150, 130), (255, 204, 170), 0, 1920)
    for x in range(-100, 1300, 160):
        cv.drawRect(skia.Rect(x, 0, x + 70, 1920), fillp(WHITE, 46))
    string_lights(cv, t, [(-60, 560), (540, 520), (1140, 560)], sag=60, n_per=9)


# ---------------------------------------------------------------- props
def tree(cv, t):
    xmas_tree(cv, t, 0, 0, 1.6)


def photo(c):
    def f(cv, t):
        draw(cv, rrect(-95, -110, 95, 120, 5), WHITE, w=7); cv.drawRect(skia.Rect(-76, -92, 76, 66), fillp(c))
        cv.drawCircle(0, 0, 34, fillp((255, 222, 196))); cv.drawPath(poly([(-40, -8), (-30, -60), (-8, -34), (12, -64), (40, -8)]), fillp((38, 42, 78)))
    return f


def wig(cv, t):
    draw(cv, blob([(-150, 30), (-160, -60), (-90, -130), (0, -150), (90, -130), (160, -60), (150, 30), (90, -40), (0, -20), (-90, -40)]), (200, 110, 40), w=8)
    for x in (-70, 0, 70):
        cv.drawPath(poly([(x - 20, -110), (x + 10, -50)], close=False), strokep((240, 160, 80), 9))


def spray(t0):
    def f(cv, t):
        if t < t0: return
        u = min(1, (t - t0) / .35)
        r = random.Random(2)
        for i in range(46):
            a = r.uniform(0, 6.28); d = r.uniform(60, 560) * u
            x, y = d * math.cos(a), d * .8 * math.sin(a)
            draw(cv, ell(x, y, r.uniform(9, 26), r.uniform(9, 26)), (190, 240, 255), w=4)
        draw(cv, poly([((260 if k % 2 == 0 else 130) * u * math.cos(k * math.pi / 12), (260 if k % 2 == 0 else 130) * u * math.sin(k * math.pi / 12)) for k in range(24)]) if u > .02 else ell(0, 0, 4, 4), WHITE, w=8)
    return f


def tiny_sweater(cv, hr, hl, t):
    b = rrect(-124, -432, 124, -352, 26)
    draw(cv, b, RED, w=8)
    cv.save(); cv.clipPath(b, doAntiAlias=True)
    cv.drawPath(poly([(-130 + i * 26, -384 if i % 2 else -404) for i in range(11)], close=False), strokep(WHITE, 11)); cv.restore()
    for sd in (-1, 1):
        draw(cv, ell(sd * 122, -396, 36, 34), RED, w=7)
    cv.drawPath(poly([(-5, -286), (5, -280)], close=False), strokep((190, 130, 110), 10))


def huge_sweater(cv, t):
    """On a cat at the origin (s=1): only the head sticks out."""
    for sd in (-1, 1):
        w = 10 * math.sin(t * 5 + sd)
        tube(cv, (sd * 150, -170), (sd * 330, -150 + w), (sd * 400, -20), 96, RED, ow=8)
        draw(cv, rrect(sd * 400 - 62, -52, sd * 400 + 62, 14, 14), WHITE, w=8)
    b = blob([(-130, -235), (0, -222), (130, -235), (230, -120), (290, 10), (0, 34), (-290, 10), (-230, -120)])
    draw(cv, b, RED, w=9)
    cv.save(); cv.clipPath(b, doAntiAlias=True)
    for y in (-140, -50):
        cv.drawPath(poly([(-320 + i * 46, y + (22 if i % 2 else -18)) for i in range(15)], close=False), strokep(WHITE, 17))
    cv.restore()
    draw(cv, rrect(-118, -256, 118, -206, 24), WHITE, w=8)


def mom_sweater(cv, hr, hl, t):
    cv.drawPath(poly([(-104 + i * 26, -330 if i % 2 else -352) for i in range(9)], close=False), strokep(WHITE, 13))


def lights_on(cv, t):
    for y, sg in ((-330, 50), (-230, -40), (-150, 46)):
        string_lights(cv, t, [(-150, y), (150, y + sg)], sag=44, n_per=5, seed=abs(y))


def star(cv, t):
    pts = [((78 if a % 2 == 0 else 35) * math.cos(a * math.pi / 5 - math.pi / 2), (78 if a % 2 == 0 else 35) * math.sin(a * math.pi / 5 - math.pi / 2)) for a in range(10)]
    glow(cv, 0, 0, 100, (255, 230, 120), 120); draw(cv, poly(pts), (255, 220, 60), w=7)


# ---------------------------------------------------------------- text helpers
def cap(s, t, y, size=62, bg=YELLOW, until=1e9, x=SX):
    return dict(CS([s], t, y, size, bg=bg), until=until, xy=(x, y))


def big(s, t, y=380, size=116, col=WHITE, until=1e9, **k):
    return dict(XS(s, col, size, t, (465, y), ang=-3, wob=2, maxw=825, **k), until=until)


def shot(dur, f, rank, bg, actors, items, cam, fg=(), vig=40):
    return Scene(dur, bg=[(1.0, fz(bg, f))], actors=[Frozen(a, f) for a in actors], fg=[fz(x, f) for x in fg] + [polaroid(f, rank)],
                 items=items, cam=cam, vig=vig)


# ---------------------------------------------------------------- scenes
PINK_ST = studio((232, 84, 130), (120, 206, 255))


def family(dur, t_hit, items, freeze=None):
    m = Human(MOM, x=215, y=1760, s=.92, seed=2.2)
    m.at(0, pose="hips", expr="smile").at(max(.05, t_hit - .45), expr="shock", pose="panic")
    k = Human(KENJI, x=560, y=1800, s=1.0, seed=.6); k.z = 3
    k.at(0, pose="panic", expr="shout", talk=dur)
    k.look.k = [(0, (.9, -.6))]
    c = Cat(x=345, y=1875, s=.56, hat="santa", seed=1.0); c.z = 5
    c.at(0, expr="stare")
    tr = Prop(tree, x=1010, y=1760, z=4)
    tr.rot.k = [(0, -14), (t_hit * .55, -22), (t_hit, -54), (t_hit + .12, -48), (9, -48)]
    k.rot.k = [(0, -4), (t_hit - .05, -6), (t_hit + .15, -24), (9, -24)]
    p = Pigeon(x=860, y=1010, s=.95, flip=True, seed=1.5); p.z = 6
    p.flap = [(0, 9)]
    p.x.k = [(0, 890), (t_hit + .2, 760), (9, 740)]; p.y.k = [(0, 1000), (t_hit + .2, 1090), (9, 1040)]
    acts = [m, k, tr, c, p]
    cam = Cam((530, 1170, 1.06), (510, 1180, 1.13), shake=(t_hit, t_hit + .45, 24))
    if freeze:
        return shot(dur, freeze, None, PINK_ST, acts, items, cam)
    return Scene(dur, bg=[(1.0, PINK_ST)], actors=acts, items=items, cam=cam, vig=40)


def scene0():
    return family(2.2, .85, [dict(big("47 FAMILY PHOTOS.", 0, 350, 130), pop=False), dict(big("ALL BAD.", 0, 500, 170, YELLOW), pop=False)], 1.15)


def scene1():
    m = Human(MOM, x=470, y=2010, s=1.3, seed=2.2)
    m.at(0, pose="present", expr="smug", talk=1.5).at(.7, pose="shrug").at(1.2, pose="present")
    ps = []
    cols = [(255, 160, 170), (120, 214, 230), (255, 214, 100), (150, 226, 160), (255, 190, 120), (190, 170, 255)]
    for i in range(9):
        a = i * .19 - .25
        q = Prop(photo(cols[i % 6]), x=0, y=0, s=1.1, z=3)
        sd = 1 if i % 2 else -1
        q.x.k = [(a, 470 + sd * 300), (a + .75, 470 + sd * 800)]
        q.y.k = [(a, 1480), (a + .35, 1080 + 40 * (i % 3)), (a + .75, 1500)]
        q.rot.k = [(a, 0), (a + .75, sd * 400)]; q.hidden = [(0, max(0, a)), (a + .75, 99)]
        ps.append(q)
    return Scene(1.9, bg=[(.7, desk)], actors=[m] + ps, vig=50, cam=Cam((520, 1080, 1.0), (500, 1090, 1.1)),
                 items=[big("MOM RANKS THEM.", 0, 350, 130, YELLOW), cap("\"worst to best, honey.\"", .3, 490, 66, bg=WHITE)])


def scene2():
    F = .95
    m = Human(MOM, x=170, y=1760, s=.85, seed=2.2); m.at(0, pose="wave", expr="joy")
    k = Human(KENJI, x=500, y=1770, s=.9, seed=.6); k.at(0, pose="cheer", expr="joy").at(.6, pose="panic", expr="shock")
    p = Pigeon(x=1500, y=1980, s=3.7, flip=True, seed=1.45); p.z = 5; p.flap = [(0, .6)]
    p.x.k = [(0, 1800), (.3, 1650), (.75, 900), (9, 880)]; p.rot.k = [(0, -16), (.75, 5), (9, 5)]
    c = Cat(x=330, y=1840, s=.5, hat="santa"); c.at(0, expr="neutral").at(.6, expr="shock"); c.z = 2
    return shot(2.2, F, "#5", studio((90, 70, 190), (255, 206, 50), "rays"), [m, k, c, p],
                [big("THE PHOTOBOMB.", 0, 345, 134), cap("who invited the PIGEON?", F + .1, 522, 64)],
                Cam((540, 1150, 1.0), (540, 1150, 1.04)))


def scene3():
    S, F = .8, 1.08
    g = Human(GERALD, x=175, y=1740, s=.88, seed=1.0); g.at(0, pose="hips", expr="smile").at(S, pose="panic", expr="shock")
    g.rot.k = [(0, 0), (S, 0), (S + .25, -15), (9, -15)]
    w = Prop(wig, x=175, y=1150, s=.96, z=4)
    w.x.k = [(0, 175), (S, 175), (S + .3, 290), (9, 290)]; w.y.k = [(0, 1162), (S, 1162), (S + .3, 900), (9, 900)]; w.rot.k = [(0, 0), (S, 0), (S + .3, 70), (9, 70)]
    m = Human(MOM, x=880, y=1750, s=.85, seed=2.2); m.at(0, pose="hips", expr="smile").at(S, pose="panic", expr="shock")
    m.rot.k = [(0, 0), (S, 0), (S + .25, 16), (9, 16)]
    k = Human(KENJI, x=525, y=1790, s=1.0, seed=.6); k.z = 3
    k.at(0, pose="hold", expr="worried", talk=S).at(S, pose="shrug", expr="shout")
    k.rot.k = [(0, 0), (S - .12, -13), (S, 6), (9, 4)]; k.y.k = [(0, 1790), (S - .1, 1810), (S + .1, 1780), (9, 1780)]
    sp = Prop(spray(S), x=535, y=1330, z=2)
    c = Cat(x=700, y=1860, s=.5, hat="santa"); c.z = 6; c.at(0, expr="stare").at(S, expr="shock")
    c.x.k = [(0, 700), (S, 700), (S + .3, 780), (9, 780)]; c.y.k = [(0, 1860), (S, 1860), (S + .3, 1150), (9, 1150)]; c.rot.k = [(0, 0), (S, 0), (S + .3, 50), (9, 50)]
    return shot(2.4, F, "#4", studio((255, 120, 80), (70, 206, 170), "dots"), [sp, g, m, k, w, c],
                [big("\"ah... AH...\"", 0, 370, 150, until=S), big("HE SNEEZED.", S, 335, 150), cap("RIP, Gerald's WIG.", F + .1, 522, 68)],
                Cam((540, 1150, 1.0), (540, 1150, 1.05), shake=(S, F, 26)))


def scene4():
    T, F = 1.0, 1.36
    m = Human(MOM, x=640, y=1720, s=.9, seed=2.2); m.at(0, pose="wave", expr="joy").at(T, expr="shock", pose="panic")
    c = Cat(x=880, y=1750, s=.6, hat="santa", seed=1.0); c.at(0, expr="smug").at(T, expr="smug")
    k = Human(KENJI, x=-60, y=1800, s=1.0, seed=.6); k.z = 4
    k.at(0, pose="cheer", expr="joy", walk=T, talk=T).at(T, pose="panic", expr="shock")
    k.x.k = [(0, -40), (T, 330), (F, 250), (9, 250)]; k.y.k = [(0, 1800), (T, 1800), (T + .14, 1560), (F, 1430), (9, 1430)]
    k.rot.k = [(0, 8), (T, 14), (F, 126), (9, 126)]
    near = Snow(150, seed=6, near=True)

    def count(cv, t):
        if t >= T + .05: return
        n = 3 - int(t / (T / 3)) if t < T else 1
        u = (t % (T / 3)) / (T / 3)
        s = 1.5 - .5 * min(1, u * 3)
        cv.save(); cv.translate(790, 850); cv.scale(s, s)
        draw(cv, ell(0, 0, 110, 110), RED, w=10); text(cv, str(max(1, n)), 0, 0, 170, WHITE); cv.restore()
    return shot(2.7, F, "#3", yard, [m, c, k],
                [big("THE SELF-TIMER.", 0, 340, 140), cap("he ALMOST made it.", F + .1, 522, 68)],
                Cam((540, 1150, 1.0), (540, 1150, 1.04), shake=(T, F, 14)), fg=[near, count])


def scene5():
    F = 1.15
    st = dict(KENJI, top=(255, 222, 196), top_sh=(242, 200, 172), hood=False)
    ms = dict(MOM, top=RED, top_sh=(190, 34, 50))
    m = Human(ms, x=190, y=1740, s=.88, seed=2.2); m.prop = Steps(mom_sweater); m.at(0, pose="hips", expr="smile").at(.6, expr="shock", pose="facepalm")
    k = Human(st, x=500, y=1750, s=.98, seed=.6); k.prop = Steps(tiny_sweater)
    k.at(0, pose="cheer", expr="joy", talk=.6).at(.65, pose="cold", expr="worried"); k.z = 2
    k.y.k = [(0, 1750), (.2, 1680), (.4, 1750), (9, 1750)]
    c = Cat(x=800, y=1700, s=.74, seed=1.0, hat="santa"); c.at(0, expr="stare").at(.65, expr="stare"); c.z = 3
    sw = Prop(huge_sweater, x=800, y=1700, s=.74, z=4)
    h = [(0, 1900), (.3, 1650), (.45, 1700), (9, 1700)]
    c.y.k = h; sw.y.k = list(h)
    return shot(2.5, F, "#2", studio((150, 30, 60), (60, 170, 100), "plaid"), [m, k, c, sw],
                [big("MATCHING SWEATERS.", 0, 350, 128), cap("he mixed up the SIZES.", F + .1, 522, 66)],
                Cam((540, 1150, 1.0), (540, 1150, 1.05)))


def happy_cast(kenji=True):
    tr = Prop(tree, x=1010, y=1650, s=.92, z=0); tr.rot.k = [(0, -62), (9, -62)]
    m = Human(MOM, x=215, y=1740, s=.88, seed=2.2); m.at(0, pose="hold", expr="joy", talk=3); m.z = 1
    p = Pigeon(x=760, y=1090, s=1.0, flip=True, seed=1.5); p.flap = [(0, 9)]; p.z = 5
    p.y.k = [(0, 1060), (.6, 1110), (1.2, 1060), (9, 1060)]
    c = Cat(x=800, y=1720, s=.66, hat="santa", seed=1.0); c.at(0, expr="happy"); c.z = 5
    k = Human(KENJI, x=500, y=1850, s=1.0, seed=.6); k.at(0, pose="shrug", expr="joy", talk=3); k.z = 3
    k.rot.k = [(i * .2, 5 if i % 2 else -5) for i in range(14)]
    li = Prop(lights_on, x=500, y=1850, z=4); li.rot.k = list(k.rot.k)
    st = Prop(star, x=505, y=1010, s=1.0, z=4)
    return [tr, m, k, li, st, p, c] if kenji else [m, p, c]


def scene6():
    return shot(2.8, 1.35, "#1", studio((190, 90, 40), (255, 190, 110), "dots"), happy_cast(),
                [big("THE ACCIDENT.", 0, 335, 145, YELLOW), cap("nobody was posing.", .6, 522, 68, bg=WHITE)],
                Cam((540, 1150, 1.0), (540, 1150, 1.06)))


def scene7():
    inner = studio((190, 90, 40), (255, 190, 110), "dots")
    cm, cp, cc = Human(MOM, x=0, y=0, s=.62, seed=2.2), Pigeon(x=0, y=0, s=1.15, seed=1.5), Cat(x=0, y=0, s=.56, hat="santa", seed=1.0)
    cm.at(0, expr="joy", pose="hips"); cc.at(0, expr="smug")
    cm.x.k = [(0, -215)]; cm.y.k = [(0, 250)]; cp.x.k = [(0, 40)]; cp.y.k = [(0, 205)]; cc.x.k = [(0, 255)]; cc.y.k = [(0, 225)]

    def card(cv, t):
        draw(cv, rrect(-430, -370, 430, 400, 14), (255, 252, 240), w=10)
        cv.save(); r = rrect(-390, -330, 390, 215, 8); cv.clipPath(r, doAntiAlias=True)
        cv.save(); cv.translate(-540 * .8, -1180 * .8 - 60); cv.scale(.8, .8); inner(cv, 0.5); cv.restore()
        for a in (cm, cp, cc):
            a.render(cv, 0.5)
        tube(cv, (-420, 130), (-400, -60), (-345, -110 + 6 * math.sin(t * 9)), 40, (255, 112, 60)) if False else None
        tube(cv, (395, -60), (350, -110), (322, -190), 42, (255, 112, 60)); draw(cv, ell(318, -206, 34, 34), (255, 222, 196), w=7)
        cv.restore()
        cv.drawPath(r, strokep(INK, 7))
        text(cv, "MERRY CHRISTMAS!", 0, 268, 76, RED); text(cv, "love, Mom, Mochi + the pigeon", 0, 346, 52, (40, 120, 80))
        if t > 1.35:
            k = 1 + .08 * math.sin(t * 12)
            cv.drawPath(ell(320, -190, 76 * k, 76 * k), strokep(WHITE, 24)); cv.drawPath(ell(320, -190, 76 * k, 76 * k), strokep(RED, 14))
    cd = Prop(card, x=475, y=980, s=.96, z=2)
    cd.y.k = [(0, 300), (.3, 985), (.42, 965), (9, 965)]; cd.rot.k = [(0, -20), (.42, -3), (3, 2)]
    k = Human(KENJI, x=480, y=2240, s=1.0, seed=.6); k.z = 3
    k.at(0, pose="hold", expr="joy").at(.95, expr="shock", pose="panic").at(1.9, expr="sad", pose="hold")
    k.look.k = [(0, (0, -1))]
    k.y.k = [(0, 2260), (.95, 2260), (1.1, 2190), (1.3, 2245), (9, 2245)]
    return Scene(2.9, bg=[(.7, hall)], actors=[cd, k], vig=40, cam=Cam((540, 960, 1.0), (530, 970, 1.04), shake=(.95, 1.3, 12)),
                 items=[big("THE CARD:", 0, 350, 150, until=.95), big("SHE CROPPED HIM OUT.", .95, 330, 112, YELLOW), cap("(that's his hand.)", 1.35, 455, 62, bg=WHITE)])


def scene8():
    return family(3.3, 2.9, [big("PHOTO #48...", 0, 350, 150), CS(["which goes on the CARD?", "comment #1 to #5"], .5, 525, 60, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("deck_the_halls", 0, st[1], style="jolly", bpm=190)
    m.cue("we_wish_you", st[1], st[2], style="sneaky", bpm=172)
    m.cue("we_wish_you", st[2], st[3], style="jolly", bpm=198)
    m.cue("carol_of_the_bells", st[3], st[3] + .8, style="tension", bpm=190)
    m.cue("jingle_bells", st[3] + .8, st[4], style="jolly", bpm=200)
    m.cue("god_rest_ye", st[4], st[5], style="jolly", bpm=206)
    m.cue("jingle_bells", st[5], st[6], style="sneaky", bpm=180)
    m.cue("silent_night", st[6], st[7], style="musicbox", bpm=126)
    m.cue("joy_to_the_world", st[7], st[7] + .95, style="triumph", bpm=180)
    m.cue("silent_night", st[7] + .95, st[8], style="musicbox", bpm=126, minor=True)
    m.cue("deck_the_halls", st[8], end, style="jolly", bpm=190)
    m.sfx("whoosh", .25, .9); m.sfx("slam", .85, 1.0); m.sfx("boom", .85, .6)
    for i, f in ((0, 1.15), (2, .95), (3, 1.08), (4, 1.36), (5, 1.15), (6, 1.35)):
        a = st[i] + f
        m.sfx("pop", a, .9); m.sfx("scratch", a + .03, .35)
        if i: m.sfx("thud", a + .24, .8)
    for i in range(6):
        m.sfx("whoosh", st[1] + .05 + i * .25, .4)
    m.sfx("whoosh", st[2] + .4, 1.0)
    m.sfx("boom", st[3] + .8, 1.0); m.sfx("wind", st[3] + .78, .8)
    for i in range(3):
        m.sting(st[4] + i * .333, "ding", .45)
    m.sfx("thud", st[4] + 1.02, 1.0); m.sfx("thud", st[4] + 1.3, .7)
    m.sting(st[5] + .65, "question", .6)
    m.sting(st[6] + 1.6, "chime", .7)
    m.sfx("whoosh", st[7] + .1, .7); m.sfx("scratch", st[7] + .95, .8); m.sting(st[7] + 1.3, "sad", .5)
    m.sting(st[8] + .5, "ding", .6); m.sfx("whoosh", st[8] + 2.4, .8); m.sfx("slam", st[8] + 2.9, .9)
    for t in st[1:]:
        m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep53", scenes, score, check="--check" in sys.argv)
