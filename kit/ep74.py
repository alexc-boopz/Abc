import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep73 import chunk, inhand, crunch

# Part 74: 3 PEOPLE. 1 SWEATER. FORMAT: Infomercial. Kenji took the bite (Part 73, option B), so he has no house.
# The fix, live on TV: a sweater you LIVE in. It has a door, a heater (Gerald) and one loose thread. The cat sees it.

KNIT, KNITD, GRN, CRM, GOLD = (226, 44, 62), (184, 26, 50), (28, 150, 98), (255, 246, 226), (255, 204, 60)
POSES["tuck"] = ((20, -330), (20, -330)); POSES["bite"] = ((70, -445), (70, -445))
SN, SN2 = Snow(80, seed=74), Snow(50, seed=75, near=True)
def johns(st, c): return dict(st, top=c, top_sh=shade(c, .85), pants=c, shoes=CRM, sole=shade(CRM, .8), tie=None, sash=False, hood=False, pearls=False)
JK, JM, JG = johns(KENJI, (255, 120, 170)), johns(MOM, (120, 200, 255)), johns(GERALD, (150, 220, 90))


def buttons(cv, a, b, t):
    for i in range(4): draw(cv, ell(0, -400 + i * 42, 11, 11), WHITE, w=5)


# ---------------------------------------------------------------- the sweater
def sweater(cv, t, necks, s, bottom, door=True, sleeves=((-1, 0), (1, 0)), edge=None, wave=1.0):
    """One sweater over any number of necks [(x, y)]. edge = unravelled up to this y."""
    n = len(necks); l, r = necks[0], necks[-1]; pad = 190 * s
    p = skia.Path(); p.moveTo(l[0] - pad * .5, l[1] - 4)
    for (ax, ay), (bx, by) in zip(necks, necks[1:]): p.quadTo((ax + bx) / 2, max(ay, by) + 46, bx, by)
    p.lineTo(r[0] + pad * .5, r[1] - 4); p.quadTo(r[0] + pad, r[1] + 20, r[0] + pad * 1.08, r[1] + 130)
    p.quadTo(r[0] + pad * 1.2, (r[1] + bottom) / 2 + 60, r[0] + pad * .98, bottom); p.quadTo((l[0] + r[0]) / 2, bottom + 34, l[0] - pad * .98, bottom)
    p.quadTo(l[0] - pad * 1.2, (l[1] + bottom) / 2 + 60, l[0] - pad * 1.08, l[1] + 130); p.quadTo(l[0] - pad, l[1] + 20, l[0] - pad * .5, l[1] - 4); p.close()
    cv.save()
    if edge is not None: cv.clipRect(skia.Rect(-3000, -3000, 4000, edge))
    for (sd, up), nk in zip(sleeves, (l, r)):
        a = (nk[0] + sd * pad * .8, nk[1] + 80); h = (nk[0] + sd * (pad * 1.25), nk[1] + 40 - up * 330 + wave * 26 * math.sin(t * 13 + sd))
        draw(cv, ell(h[0], h[1], 46 * s + 8, 46 * s + 8), (255, 222, 196), w=8)
        q = (lerp(a[0], h[0], .82), lerp(a[1], h[1], .82)); tube(cv, a, (a[0] + sd * 60, (a[1] + h[1]) / 2 + 30), q, 92 * s, KNIT, ow=8); draw(cv, ell(q[0], q[1], 54 * s, 40 * s), GRN, w=8)
    draw(cv, p, KNIT, w=12); cv.save(); cv.clipPath(p, doAntiAlias=True)
    x0, x1 = l[0] - pad * 1.3, r[0] + pad * 1.3; top = min(y for _, y in necks)
    for j in range(int((bottom - top) / 34) + 1):
        for i in range(int((x1 - x0) / 40) + 1): x = x0 + i * 40 + 20 * (j % 2); y = top + j * 34; cv.drawPath(poly([(x - 9, y - 8), (x, y + 6), (x + 9, y - 8)], close=False), strokep(KNITD, 6))
    my = max(y for _, y in necks)
    for y, c in ((my + 108, CRM), (bottom - 120, GOLD)): cv.drawPath(poly([(x0 + i * 38, y + (22 if i % 2 else -22)) for i in range(int((x1 - x0) / 38) + 2)], close=False), strokep(c, 17))
    cv.drawRect(skia.Rect(x0, bottom - 62, x1, bottom + 60), fillp(GRN))
    for i in range(int((x1 - x0) / 34) + 1): cv.drawPath(poly([(x0 + i * 34, bottom - 60), (x0 + i * 34, bottom + 40)], close=False), strokep(shade(GRN, .78), 7))
    cv.restore(); draw(cv, p, None, w=12)
    if door:
        cx = necks[n // 2][0]; y = bottom - 66; h = min(230, bottom - necks[n // 2][1] - 130)
        draw(cv, rrect(cx - 66, y - h, cx + 66, y, 30), (120, 66, 36), w=9); draw(cv, ell(cx + 40, y - h * .45, 11, 11), GOLD, w=5)
        cv.drawPath(ell(cx, y - h * .7, 25, 25), strokep(INK, 22)); cv.drawPath(ell(cx, y - h * .7, 25, 25), strokep(GRN, 13))
    for x, y in necks:
        draw(cv, rrect(x - 112 * s, y - 34 * s, x + 112 * s, y + 34 * s, 30 * s), GRN, w=9)
        for i in range(-4, 5): cv.drawPath(poly([(x + i * 23 * s, y - 22 * s), (x + i * 23 * s, y + 22 * s)], close=False), strokep(shade(GRN, .78), 6))
    cv.restore()


def trio(xs=(170, 480, 790), ys=(1870, 1790, 1870), s=.86, styles=(MOM, KENJI, GERALD), bottom=1800, **k):
    hs = []
    for i, (x, y, st) in enumerate(zip(xs, ys, styles)): h = Human(st, x, y, s, flip=i == 2, seed=.3 + i * .4); h.z = 3 + (i == 1) * .5; h.at(-1, pose="tuck"); hs.append(h)
    sw = Prop(lambda cv, t: sweater(cv, t, [(h.x(t), h.y(t) - 415 * s) for h in hs], s, bottom, **{a: (b(t) if callable(b) else b) for a, b in k.items()}), x=0, y=0, z=5)
    return hs, sw


def jiggle(h, a, f=.13, n=40, p=0): h.rot.k = [(i * f, a if (i + p) % 2 else -a) for i in range(n)]


def burst(l1, l2, c=YELLOW, r=150, fc=RED):
    def f(cv, t):
        cv.rotate(9 * math.sin(t * 6)); k = 1 + .06 * math.sin(t * 14); cv.scale(k, k)
        draw(cv, poly([(r * (1 if i % 2 else .8) * math.cos(i * math.pi / 14), r * (1 if i % 2 else .8) * math.sin(i * math.pi / 14)) for i in range(28)]), c, w=10)
        text(cv, l1, 0, -r * .2, r * .58, fc); text(cv, l2, 0, r * .33, r * .34, INK)
    return f


def studio(a=(0, 190, 200), b=(120, 240, 230), fl=(255, 140, 60)):
    r = rays(a, b)
    def f(cv, t): r(cv, t); string_lights(cv, t, [(-100, 640), (300, 680), (700, 660), (1200, 630)], sag=50); ground(cv, 1660, fl, shade(fl, .75))
    return f


# ---------------------------------------------------------------- scenes
def s0():
    hs, sw = trio(sleeves=((-1, .9), (1, .9)))
    for i, (h, e) in enumerate(zip(hs, ("joy", "shout", "shock"))): h.at(-1, expr=e, talk=9); jiggle(h, 5, p=i)
    hs[1].y.k = [(i * .17, 1790 - (45 if i % 2 else 0)) for i in range(16)]
    c = Cat(850, 1930, .5, hat="santa", seed=1.0); c.z = 8; c.at(-1, expr="stare")
    return Scene(2.3, bg=[(.7, studio())], actors=hs + [sw, c, Prop(burst("$19.99", "CALL NOW"), x=790, y=1010, s=.95, z=2)], vig=10, cam=Cam((480, 1170, 1.0), (480, 1170, 1.06), shake=(0, .35, 12)),
                 items=[dict(big("3 PEOPLE. 1 SWEATER.", 0, 345, 190), pop=False), dict(cap("(it's also their HOUSE.)", 0, 505, 64, bg=WHITE), pop=False)])


def s1():
    """He ate the old house. Now he wears one."""
    T = 1.25
    k = Human(KENJI, 470, 1950, 1.2, seed=.4); k.z = 3; k.at(-1, pose="bite", expr="smug", talk=1.2, hide=0).at(T, pose="tuck", expr="joy", talk=1.5); k.prop.set(-1, inhand(0, 120)); k.prop.set(T, None); k.hidden = []
    jiggle(k, 3)
    sw = Prop(lambda cv, t: sweater(cv, t, [(k.x(t), k.y(t) - 415 * 1.2)], 1.2, 1840, sleeves=((-1, 1), (1, 1))), x=0, y=-2700, z=5); sw.y.k = [(0, -2700), (T - .12, -2700), (T + .05, 0)]
    def cr(cv, t):
        r = random.Random(3)
        for i in range(16):
            u = (t * 1.5 + r.random()) % 1
            if t < T: draw(cv, ell(470 + r.uniform(-260, 260) * u, 1440 + 480 * u * u - 160 * u, 12, 10), (214, 130, 66), w=4)
    return Scene(2.6, bg=[(.6, rays((255, 196, 40), (255, 232, 130)))], actors=[k, sw, Prop(cr, x=0, y=0, z=6), pow_(T, 470, 1400, 1.5), Prop(burst("$0", "RENT", WHITE), x=800, y=1010, s=.95, z=2)], vig=10, cam=Cam((470, 1200, 1.0), (470, 1190, 1.07), shake=(T, T + .3, 16)),
                 items=[big("HE ATE HIS HOUSE.", 0, 385, 175, until=T), big("SO HE WEARS ONE.", T, 385, 180, YELLOW)])


def s2():
    """Feature 1: heating."""
    T = 1.2
    hs, sw = trio(sleeves=((-1, 0), (1, 0)))
    hs[0].at(-1, expr="joy").at(T, expr="shock"); hs[1].at(-1, expr="joy", talk=1.1).at(T, expr="shock"); hs[2].at(-1, expr="neutral").at(T + .1, expr="smile")
    hs[0].x.k = [(0, 170), (T, 170), (T + .3, 130)]; hs[1].rot.k = [(0, 0), (T, 0), (T + .25, -12), (3, -14)]; hs[0].rot.k = [(0, 0), (T, 0), (T + .25, -12), (3, -14)]
    def gas(cv, t):
        r = random.Random(8)
        for i in range(22):
            u = (t - T + .25 - i * .06)
            if u <= 0: continue
            u = u % 1.3; x = (170, 480, 790)[i % 3] + r.uniform(-150, 150) * (u + .4); cv.drawCircle(x, 1500 - 640 * u, 34 + 70 * u, fillp((140, 220, 60), int(190 * max(0, 1 - u / 1.3))))
    return Scene(2.6, bg=[(.7, studio((240, 50, 130), (255, 120, 180), (90, 40, 150)))], actors=hs + [sw, Prop(gas, x=0, y=0, z=7)], vig=10, cam=Cam((480, 1180, 1.0), (480, 1180, 1.08)),
                 items=[big("FREE HEATING!", 0, 385, 210, until=T), big("GERALD ATE BEANS.", T, 385, 180, YELLOW)])


def s3():
    """No privacy at all."""
    T = 1.3; s = 1.3
    hs, sw = trio((235, 690), (2080, 2080), s, (MOM, KENJI), 2060, door=False, sleeves=())
    hs[0].at(-1, expr="worried", talk=1.2).at(T, expr="neutral", talk=1.3); hs[0].look.k = [(0, (1, 0)), (9, (1, 0))]
    hs[1].at(-1, expr="smile"); hs[1].flip.set(-1, False); hs[1].look.k = [(0, (0, -1)), (.8, (.8, -1)), (1.6, (-.8, -1)), (2.6, (0, -1))]; jiggle(hs[1], 4, .3)
    def notes(cv, t):
        for i in range(4):
            u = (t * .7 + i / 4) % 1; x, y = 720 + 70 * math.sin(u * 6 + i), 960 - 230 * u
            cv.save(); cv.translate(x, y); cv.rotate(14 * math.sin(t * 5 + i)); cv.scale(1.3, 1.3)
            for c, w in ((INK, 20), (GOLD, 9)): cv.drawPath(poly([(14, 20), (14, -44), (42, -30)], close=False), strokep(c, w)); cv.drawPath(ell(0, 22, 13, 9), strokep(c, w))
            cv.restore()
    return Scene(2.7, bg=[(.5, rays((60, 90, 230), (110, 150, 255)))], actors=hs + [sw, Prop(notes, x=0, y=0, z=8)], vig=15, cam=Cam((470, 1190, 1.0), (470, 1200, 1.08)),
                 items=[big("\"I can hear him THINK.\"", 0, 385, 160, until=T), big("\"it's mostly HUMMING.\"", T, 385, 160, YELLOW)])


def street(cv, t):
    sky(cv, (255, 150, 90), (255, 224, 170), 100, 1600)
    for i, c in enumerate(((120, 70, 190), (60, 130, 200), (210, 70, 120), (70, 160, 130), (150, 80, 170))):
        x = -260 + i * 300; h = 560 + 130 * (i % 2); draw(cv, rrect(x, 1660 - h, x + 280, 1700, 6), c, w=9); draw(cv, poly([(x - 20, 1664 - h), (x + 140, 1530 - h), (x + 300, 1664 - h)]), WHITE, w=9)
        for j in range(4): draw(cv, rrect(x + 40 + 120 * (j % 2), 1740 - h + 170 * (j // 2), x + 120 + 120 * (j % 2), 1830 - h + 170 * (j // 2), 8), (255, 236, 150), w=7)
    SN(cv, t); ground(cv, 1650, WHITE, (255, 226, 214))


def s4():
    """Everyone walks to a different job. The sweater stretches, then snaps back."""
    T = 1.9
    hs, sw = trio((330, 480, 630), (1870, 1830, 1870), .74, bottom=1800, door=True, sleeves=())
    m, k, g = hs
    for h in hs: h.at(0, walk=T, talk=9)
    m.flip.set(-1, True); m.x.k = [(0, 330), (.25, 300), (T, 60), (T + .1, 350), (3, 350)]; g.x.k = [(0, 630), (.25, 660), (T, 900), (T + .1, 610), (3, 610)]; g.flip.set(-1, False)
    m.at(-1, expr="angry").at(T, expr="shock"); g.at(-1, expr="angry").at(T, expr="shock"); k.at(-1, expr="joy").at(.85, expr="shout").at(T, expr="shock"); m.rot.k = [(0, 0), (T, -14), (T + .1, 12), (3, 8)]; g.rot.k = [(0, 0), (T, 14), (T + .1, -12), (3, -8)]
    k.y.k = [(0, 1830), (T, 1850), (T + .12, 1640), (T + .4, 1830)]
    return Scene(2.8, bg=[(.9, street)], fg=[SN2], actors=hs + [sw, pow_(T + .08, 480, 1300, 1.5)], vig=10, cam=Cam((480, 1200, 1.06), (480, 1200, 1.0), shake=(T + .08, T + .5, 24)),
                 items=[big("WALKS TO WORK!", 0, 385, 200, until=.95), big("3 DIFFERENT JOBS.", .95, 385, 185, YELLOW, until=T + .05), big("*BOING*", T + .05, 385, 240)])


def yarn(pts, w=13, c=KNIT):
    def f(cv, t):
        q = pts(t) if callable(pts) else pts; p = skia.Path(); p.moveTo(*q[0])
        for i in range(1, len(q) - 1, 2): p.quadTo(*q[i], *q[i + 1])
        cv.drawPath(p, strokep(INK, w + 13)); cv.drawPath(p, strokep(c, w))
    return f


def s5():
    """One loose thread. The cat has seen it."""
    T = 1.5
    k = Human(KENJI, 900, 2150, 1.7, seed=.4); k.hidden = [(-9, 99)]
    wall = Prop(lambda cv, t: sweater(cv, t, [(1010, 900)], 2.6, 1830, door=False, sleeves=()), x=0, y=0, z=2)
    end = lambda t: (500 + 22 * math.sin(t * 5), 1490) if t < T + .25 else (500 - 260 * smooth((t - T - .25) / .5), 1490 - 60 * smooth((t - T - .25) / .5))
    th = Prop(yarn(lambda t: [(640, 1290), ((640 + end(t)[0]) / 2 - 20, 1290 + (200 if t < T + .25 else 40)), end(t)]), x=0, y=0, z=6)
    c = Cat(255, 1890, 1.15, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="shock").at(.75, expr="stare").at(T, expr="smug"); c.look.k = [(0, (1, -.2)), (9, (1, -.2))]; c.rot.k = [(0, 0), (T, 3), (T + .25, 8), (T + .75, -13), (3, -13)]; c.tailspeed.k = [(0, 3), (9, 3)]
    def paw(cv, t):
        if t < T: return
        u = smooth((t - T) / .22); e = end(t); h = (lerp(390, e[0], u), lerp(1720, e[1] + 10, u)); tube(cv, (360, 1760), (470, 1700), h, 74, (250, 238, 218), ow=8); draw(cv, ell(h[0], h[1], 52, 46), WHITE, w=9)
    def tag(cv, t): cv.rotate(6 * math.sin(t * 4)); draw(cv, rrect(-165, -85, 165, 85, 12), YELLOW, w=10); text(cv, "DO NOT", 0, -32, 70, RED); text(cv, "PULL", 0, 40, 78, RED)
    return Scene(2.6, bg=[(.5, rays((130, 60, 210), (170, 100, 240), 300, 1300))], actors=[wall, c, th, Prop(paw, x=0, y=0, z=7), Prop(tag, x=705, y=1140, z=6)], vig=40, cam=Cam((460, 1190, 1.0), (460, 1220, 1.1)),
                 items=[big("ONE LOOSE THREAD.", 0, 385, 180, until=T), big("OH NO.", T, 385, 260, YELLOW)])


def s6():
    """Live unravelling. Long johns."""
    T = 1.5
    ed = lambda t: 1840 - 460 * min(1, max(0, (t - .1) / T)) ** 1.1
    hs, sw = trio(styles=(JM, JK, JG), edge=lambda t: ed(t) if t < T + .05 else -999, sleeves=((-1, 0), (1, 0)))
    for i, h in enumerate(hs): h.prop.set(-1, buttons); h.at(-1, expr="worried").at(.5, expr="shock", talk=9); jiggle(h, 3, .1, p=i); h.at(T + .1, pose=("cold", "panic", "hips")[i])
    hs[2].at(T + .35, expr="smug")
    c = Cat(200, 1940, .6, hat="santa", seed=1.0); c.z = 9; c.at(-1, expr="happy", walk=9); c.x.k = [(0, 150), (.7, 850), (.72, 850), (1.45, 120), (1.47, 120), (2.2, 1300)]
    th = Prop(yarn(lambda t: [(480 + 420 * math.sin(t * 16), min(ed(t), 1830)), (480, 1990), (c.x(t), 1850)] if t < T else [(-200, 1900), (300, 1840), (c.x(t), 1860)]), x=0, y=0, z=8)
    def live(cv, t): draw(cv, rrect(-120, -46, 120, 46, 14), RED, w=9); text(cv, "LIVE", 22, 0, 66, WHITE); 
    def dot(cv, t): live(cv, t); cv.drawCircle(-80, 0, 17, fillp(WHITE, 255 if t % .5 < .3 else 60))
    return Scene(3.0, bg=[(.7, studio((30, 60, 190), (70, 110, 240), (255, 190, 60)))], actors=hs + [sw, c, th, Prop(dot, x=190, y=800, z=2)], vig=10, cam=Cam((480, 1190, 1.0), (480, 1180, 1.06), shake=(0, T, 7)),
                 items=[big("NOOOOOO!", 0, 385, 260, until=T), big("6 MILLION WATCHING.", T, 385, 170, YELLOW)])


def ball(cv, t):
    """Giant yarn ball, r 400, centre at the origin."""
    r = 400; o = ell(0, 0, r, r * .84); draw(cv, o, KNIT, w=13); cv.save(); cv.clipPath(o, doAntiAlias=True)
    for a, c in ((-35, KNITD), (40, KNITD), (95, GRN), (8, CRM)):
        cv.save(); cv.rotate(a)
        for i in range(-3, 4):
            p = skia.Path(); y = i * 30 + (a % 60) * 2 - 60; p.moveTo(-500, y + 70); p.quadTo(0, y - 110, 500, y + 70); cv.drawPath(p, strokep(c, 11))
        cv.restore()
    cv.restore(); draw(cv, o, None, w=13)


def s7():
    """Loop: frame-1 studio, same three heads, now in a yarn ball. The cat sells it."""
    hs = []
    for i, (x, y, st, e) in enumerate(((190, 1870, JM, "angry"), (480, 1790, JK, "shout"), (770, 1870, JG, "worried"))):
        h = Human(st, x, y, .86, flip=i == 2, seed=.3 + i * .4); h.z = 3; h.at(-1, pose="tuck", expr=e, talk=9); jiggle(h, 4, .16, p=i); hs.append(h)
    b = Prop(ball, x=480, y=1800, s=1.12, z=5); b.rot.k = [(i * .3, 3 if i % 2 else -3) for i in range(20)]
    c = Cat(480, 1800, .68, hat="santa", seed=1.0); c.z = 8; c.at(-1, expr="smug", talk=1.5); c.y.k = [(i * .3, 1800 - (16 if i % 2 else 0)) for i in range(20)]
    return Scene(4.2, bg=[(.7, studio())], actors=hs + [b, c, Prop(burst("YARN", "$19.99"), x=815, y=985, s=.9, z=2)], vig=10, cam=Cam((480, 1170, 1.0), (480, 1180, 1.1)),
                 items=[big("3 PEOPLE. 1 YARN BALL.", 0, 345, 175), CS(["STUCK IN 1 SWEATER.", "WITH WHO?"], .9, 545, 64, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def toot(m, t, g=.5):
    tt = np.arange(int(.5 * music.SR)) / music.SR; f = 95 - 35 * tt + 10 * np.sin(2 * np.pi * 19 * tt); ph = 2 * np.pi * np.cumsum(f) / music.SR
    m._add(np.sign(np.sin(ph)) * .25 * np.exp(-tt * 4), t, g)


def boing(m, t, g=.6):
    tt = np.arange(int(.7 * music.SR)) / music.SR; f = 190 + 110 * np.sin(2 * np.pi * 13 * tt) * np.exp(-tt * 3); m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.exp(-tt * 4.5) * .6, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="triumph", bpm=216)
    m.cue("god_rest_ye", s[1], s[1] + 1.2, style="sneaky", bpm=176)
    m.cue("joy_to_the_world", s[1] + 1.25, s[2] + 1.15, style="triumph", bpm=204)
    m.cue("deck_the_halls", s[2] + 1.5, s[3], style="sneaky", bpm=160, minor=True)
    m.cue("silent_night", s[3], s[4], style="musicbox", bpm=150)
    m.cue("jingle_bells", s[4], s[4] + 1.85, style="jolly", bpm=222)
    m.cue("carol_of_the_bells", s[5], s[6], style="sneaky", bpm=184)
    m.cue("carol_of_the_bells", s[6], s[6] + 1.5, style="tension", bpm=232)
    m.cue("we_wish_you", s[6] + 1.75, s[7], style="musicbox", bpm=170)
    m.cue("deck_the_halls", s[7], end, style="triumph", bpm=216)
    m.sting(.05, "ding", .6); crunch(m, s[1] + .2); crunch(m, s[1] + .7); m.sfx("thud", s[1] + 1.27, .8); m.sting(s[1] + 1.35, "chime", .5)
    m.sting(s[2] + .1, "ding", .5); toot(m, s[2] + 1.18); m.sting(s[3] + 1.35, "ding", .4)
    boing(m, s[4] + 1.9, .9); m.sfx("slam", s[4] + 1.98, .8); m.sting(s[5] + .15, "question", .5); meow(m, s[5] + 1.55, .5); m.sfx("pop", s[5] + 1.75, .7)
    for i in range(12): m.sfx("pop", s[6] + .1 + i * .12, .3)
    m.sfx("whoosh", s[6] + .6, .5); m.sfx("whoosh", s[6] + 1.2, .5); m.sfx("boom", s[6] + 1.52, .7); m.sting(s[6] + 1.6, "ding", .5)
    meow(m, s[7] + .25, .35); m.sting(s[7] + .95, "question", .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep74", scenes, score, check="--check" in sys.argv)
