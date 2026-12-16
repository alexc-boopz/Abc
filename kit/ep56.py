import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music

# Part 56: the phone that rings once a year. STORY EXPERIMENT (slow, 4K, 60 fps). FORMAT: Story / mystery.
# A phone booth with a cut wire rings every Christmas Eve at 11:58. The voice sends Kenji to the bus stop, where Gerald
# sits alone in the snow. Dinner for one more. A year later the phone is silent... so Kenji picks it up. It was him.
smooth_mode()
anim.POSES["call"] = ((158, -545), (95, -330))
anim.POSES["reach"] = ((215, -520), (150, -270))
GOLD = (255, 214, 110)
RED = (214, 44, 52)
BOOTH = (206, 42, 50)
SCARF = (46, 150, 130)


# ---------------------------------------------------------------- light and sets
def pool(cv, x, y, rx, ry, c, a):
    cv.save(); cv.translate(x, y); cv.scale(1, ry / rx)
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), rx, [C(c, a), C(c, 0)]))
    cv.drawCircle(0, 0, rx, p); cv.restore()


def pine(cv, x, y, s, c):
    for j in range(4):
        w = (150 - j * 30) * s
        yy = y - j * 92 * s
        cv.drawPath(poly([(x - w, yy), (x + w, yy), (x, yy - 190 * s)]), fillp(shade(c, 1 + j * .05)))
        cv.drawPath(poly([(x - w * .52, yy - 92 * s), (x, yy - 190 * s), (x + w * .3, yy - 128 * s), (x, yy - 104 * s)]), fillp((226, 236, 255), 200))


def far(cv, t):
    sky(cv, (14, 18, 54), (86, 74, 140), 0, 1450)
    stars(cv, t * .5, 110, 5, 1000); moon(cv, 800, 690, 64)


def hills(cv, t):
    skyline(cv, t, base=1330, seed=6, col=(38, 38, 84), lit=(255, 206, 120))
    cv.drawPath(ell(120, 1640, 760, 360), fillp((92, 100, 168))); cv.drawPath(ell(1000, 1660, 700, 350), fillp((108, 116, 186)))
    for x, s in ((-60, .9), (90, .7), (1010, .95), (1170, .8), (330, .5)):
        pine(cv, x, 1400, s, (34, 62, 96))


def street(cv, t):
    ground(cv, 1500, (196, 208, 246), (104, 116, 186))
    for i, x in enumerate(range(-250, 1500, 210)):
        cv.drawPath(ell(x + (i % 3) * 30, 1512, 170, 34), fillp((214, 224, 252)))
    cv.drawPath(ell(540, 1900, 900, 120), fillp((170, 184, 234), 120))


def booth_back(cv, t, lit=1.0):
    """Phone booth, origin at the bottom centre, 380 x 1010."""
    glow(cv, 0, -520, 400, (255, 196, 110), int(105 * lit))
    draw(cv, rrect(-190, -900, 190, 0, 10), shade(BOOTH, .55), w=9)
    g = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, -820), skia.Point(0, -40)],
                   [C((255, 232, 170)), C((240, 160, 96))]))
    cv.drawRect(skia.Rect(-152, -820, 152, -40), g)
    payphone(cv, 62, -520, .62)


def payphone(cv, x, y, s, handset=True):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, rrect(-95, -150, 95, 150, 16), (58, 62, 84), w=8)
    draw(cv, rrect(-74, -128, 74, -78, 8), (150, 214, 190), w=5)
    for i in range(3):
        for j in range(3):
            draw(cv, rrect(-2 + i * 26, -50 + j * 34, 18 + i * 26, -26 + j * 34, 4), (228, 230, 240), w=3)
    if handset:
        hs(cv, -56, 20, 0, .95)
    cv.restore()


def hs(cv, x, y, rot, s=1.0):
    """The handset, vertical, centred on (x, y)."""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    draw(cv, rrect(-15, -80, 17, 80, 16), (34, 34, 48), w=6)
    draw(cv, rrect(-18, -100, 34, -52, 14), (34, 34, 48), w=6); draw(cv, rrect(-18, 52, 34, 100, 14), (34, 34, 48), w=6)
    cv.drawPath(poly([(-6, -60), (-6, 60)], close=False), strokep((96, 98, 126), 5))
    cv.restore()


def booth_front(cv, t):
    for x in (-171, 171):
        draw(cv, rrect(x - 21, -900, x + 21, 0, 6), BOOTH, w=8)
    for y in (-560, -300):
        cv.drawRect(skia.Rect(-150, y - 6, 150, y + 6), fillp(BOOTH))
    cv.drawPath(poly([(0, -820), (0, -40)], close=False), strokep(BOOTH, 10))
    cv.drawPath(poly([(-130, -300), (-30, -560), (10, -560), (-90, -300)]), fillp(WHITE, 46))
    draw(cv, rrect(-200, -60, 200, 4, 8), BOOTH, w=8)
    draw(cv, rrect(-206, -940, 206, -820, 14), BOOTH, w=9)
    draw(cv, rrect(-160, -916, 160, -846, 8), (255, 246, 214), w=6); text(cv, "TELEPHONE", 0, -880, 56, INK)
    draw(cv, blob([(-214, -930), (-120, -980), (0, -996), (130, -978), (214, -930), (120, -944), (0, -936), (-110, -946)]), (244, 248, 255), w=7)


def rings(x, y, t0=0, t1=99, every=1.9):
    def f(cv, t):
        if not t0 <= t < t1: return
        u = ((t - t0) % every) / every
        if u > .62: return
        for k in range(3):
            v = (u / .62 * 1.5 - k * .2)
            if 0 < v < 1:
                r = 70 + 210 * v
                for sd in (-1, 1):
                    p = skia.Path(); p.addArc(skia.Rect(x - r, y - r, x + r, y + r), (0 if sd > 0 else 180) - 32, 64)
                    cv.drawPath(p, strokep((255, 236, 160), 12, int(230 * (1 - v))))
    return f


def ringing(t, every=1.9):
    u = (t % every) / every
    return 1.0 if u < .55 else 0.0


def booth(ring=True, lit=1.0, who=None):
    def f(cv, t):
        cv.save()
        if ring: cv.rotate(.9 * math.sin(t * 46) * ringing(t) * math.sin(math.pi * min(1, ((t % 1.9) / 1.9) / .55)))
        booth_back(cv, t, lit)
        if who: who.render(cv, t)
        booth_front(cv, t)
        cv.restore()
    return f


def scarf(c=SCARF):
    def f(cv, hr, hl, t):
        sw = 9 * math.sin(t * 2.1)
        draw(cv, rrect(34, -420, 84, -250 + sw, 18), shade(c, .86), w=6)
        draw(cv, blob([(-118, -432), (0, -404), (118, -432), (124, -386), (0, -358), (-124, -386)]), c, w=7)
    return f


def handset_prop(sc=None):
    def f(cv, hr, hl, t):
        if sc: sc(cv, hr, hl, t)
        x, y = hr
        p = skia.Path(); p.moveTo(x + 8, y + 96); p.cubicTo(x + 30, y + 260, x + 130, y + 210, x + 210, y + 420)
        cv.drawPath(p, strokep(INK, 15)); cv.drawPath(p, strokep((120, 124, 150), 7))
        hs(cv, x + 12, y, 8, 1.0); draw(cv, ell(x + 14, y + 4, 34, 28), KENJI["skin"], w=6)
    return f


NEAR, MID = Snow(170, seed=3, near=True, wind=-26), Snow(170, seed=8, wind=-18)
BG = [(.15, far), (.5, hills), (1.0, street)]


def vg(cv, t):
    sky_ = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 760)], [C((8, 8, 30), 150), C((8, 8, 30), 0)]))
    cv.drawRect(skia.Rect(0, 0, W, 760), sky_)


def outside(dur, kenji, items, cam, ring=True, cat=True, extra=(), lit=1.0):
    b = Prop(booth(ring, lit), x=790, y=1580, s=.84, z=1)
    lp = Prop(lambda cv, t: pool(cv, 0, 0, 460, 120, (255, 206, 130), 170), x=790, y=1600, z=0)
    a = [lp, b, kenji] + list(extra)
    if cat:
        c = Cat(x=560, y=1810, s=.5, hat="santa", seed=1.6); c.z = 4; c.at(-1, expr="neutral"); c.look.k = [(0, (.9, -.5))]
        a.append(c)
    return Scene(dur, bg=BG + [(1.0, MID)], actors=a, fg=[NEAR, vg], items=items, cam=cam, vig=90)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    k = Human(KENJI, x=300, y=1830, s=.96, seed=.8); k.z = 3
    k.look.k = [(0, (1, -.3))]
    k.at(-1, expr="shock", pose="idle")
    k.x.k = [(0, 285), (1.6, 312), (5, 316)]; k.walks = [(-1, 1.0)]
    items = [SUB(["THIS PHONE RINGS", "ONCE A YEAR."], -1, 360, 1e9, 118, WHITE, ANTON, stroke=22, gap=1.16)]
    if loop:
        items = [SUB(["You get ONE call", "to last year."], .5, 290, 1e9, 84, WHITE), SUB("What do you say?", 2.0, 455, 1e9, 70, GOLD)]
        k.prop = Steps(scarf())
    return outside(4.4 if not loop else 5.2, k, items, Cam((548, 1160, 1.06), (565, 1150, 1.13), ease=False), extra=[Prop(rings(0, 0), x=815, y=1120, z=5)])


def s1():
    """Down the cord: it was cut years ago."""
    def wall(cv, t):
        cv.drawRect(skia.Rect(-600, -600, 1700, 3600), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 200), skia.Point(0, 2700)], [C((250, 190, 120)), C((150, 70, 66))])))
        for x in range(-200, 1400, 190):
            cv.drawPath(poly([(x, -400), (x, 3200)], close=False), strokep((150, 60, 56), 12, 120))
        pool(cv, 540, 640, 900, 900, (255, 244, 190), 150)
    def ph(cv, t):
        r = ringing(t, 1.9)
        cv.save(); cv.rotate(1.2 * r * math.sin(t * 46)); payphone(cv, 0, 0, 2.5); cv.restore()
    def cord(cv, t):
        sw = 34 * math.sin(t * 1.5)
        p = skia.Path(); p.moveTo(0, 0); p.cubicTo(60, 330, -90 + sw * .4, 560, 20 + sw, 900)
        cv.drawPath(p, strokep(INK, 32)); cv.drawPath(p, strokep((70, 74, 100), 18))
        cv.save(); cv.translate(20 + sw, 900); cv.rotate(-sw * .25)
        for a, c in ((-24, (232, 70, 70)), (0, (250, 210, 80)), (24, (90, 190, 240))):
            q = skia.Path(); q.moveTo(a * .2, 0); q.quadTo(a * .5, 40, a * 1.5, 74)
            cv.drawPath(q, strokep(INK, 15)); cv.drawPath(q, strokep(c, 8))
        cv.restore()
    c = Cat(x=800, y=2370, s=.95, hat="santa", seed=1.0); c.at(0, expr="stare"); c.look.k = [(0, (-1, -.4))]; c.z = 3
    return Scene(4.6, bg=[(.8, wall)], actors=[Prop(cord, x=470, y=1330, z=2), Prop(ph, x=470, y=1010, z=1), c],
                 items=[SUB(["Nobody knows", "who calls."], .4, 385, 2.2, 74), SUB(["The wire was cut", "in 1998."], 2.5, 420, 1e9, 78, GOLD)],
                 cam=Cam((540, 1000, 1.0), (560, 2030, 1.0)), vig=100)


def inside(dur, expr, items, cam, sc=None, pose="call", script=(), seed=.6, talks=()):
    """Inside the booth: warm light, frosted panes, snow outside."""
    sn = Snow(120, seed=12, wind=-20)
    def bgf(cv, t):
        sky(cv, (26, 30, 78), (104, 92, 160), 300, 1700)
        for x, y, r, col in ((150, 1080, 60, (255, 190, 110)), (330, 1180, 44, (255, 120, 110)), (760, 1120, 54, (255, 214, 140)), (950, 1010, 40, (140, 200, 255)), (560, 1060, 36, (255, 170, 120))):
            cv.drawCircle(x, y, r, fillp(col, 120, blur=14))
        sn(cv, t)
        for x in (-40, 350, 740, 1130):
            draw(cv, rrect(x - 26, -200, x + 26, 2200, 4), BOOTH, w=8)
        for y in (760, 1420):
            draw(cv, rrect(-200, y - 20, 1300, y + 20, 4), BOOTH, w=8)
        for x in (-40, 350, 740):
            for y in (760 - 22, 1420 - 22):
                cv.drawPath(blob([(x + 26, y + 2), (x + 60, y - 44), (x + 150, y - 26), (x + 250, y - 14), (x + 364, y + 2)]), fillp((236, 242, 255), 235))
        pool(cv, 540, 560, 900, 1000, (255, 206, 120), 130)
    k = Human(KENJI, x=470, y=2230, s=1.62, seed=seed); k.z = 2
    k.prop = Steps(handset_prop(sc)); k.at(-1, pose=pose, expr=expr)
    for a in script: k.at(a[0], **a[1])
    br = Prop(lambda cv, t: [cv.drawCircle(60 * u + 10 * math.sin(i), -46 * u, 20 + 40 * u, fillp(WHITE, int(62 * (1 - u)), blur=12)) for i in range(3) for u in [((t * .5 + i / 3) % 1)]], x=420, y=1440, z=4)
    return Scene(dur, bg=[(.7, bgf)], actors=[k, br], fg=[vg], items=items, cam=cam, vig=110)


def s2():
    return inside(5.4, "worried", [SUB("\"...Hello?\"", .6, 400, 2.3, 84), SUB(["\"Kenji.", "Don't go home yet.\""], 2.6, 400, 1e9, 74, GOLD)],
                  Cam((540, 1060, 1.0), (520, 1080, 1.1), ease=False),
                  script=[(.6, dict(talk=1.0)), (3.0, dict(expr="shock"))])


def s3():
    s = inside(4.8, "shock", [SUB("\"Who IS this?!\"", .3, 400, 2.0, 84), SUB(["\"No time.", "Go to the bus stop.\""], 2.2, 400, 1e9, 72, GOLD)],
               Cam((490, 1190, 1.3), (480, 1200, 1.42), ease=False), script=[(.3, dict(talk=1.2)), (3.2, dict(expr="worried"))])
    return s


def gift(cv, t):
    draw(cv, rrect(-62, -92, 62, 0, 6), (70, 130, 214), w=7); draw(cv, rrect(-70, -112, 70, -78, 6), (90, 152, 236), w=7)
    cv.drawRect(skia.Rect(-12, -110, 12, -2), fillp(GOLD))
    for sd in (-1, 1): draw(cv, ell(sd * 28, -128, 28, 17), GOLD, w=6)


def snowcap(cv, hr, hl, t):
    draw(cv, blob([(-120, -712), (-70, -764), (0, -780), (80, -762), (122, -712), (60, -724), (0, -716), (-60, -726)]), (244, 248, 255), w=6)
    for sd in (-1, 1):
        draw(cv, blob([(sd * 60, -430), (sd * 108, -440), (sd * 140, -398), (sd * 100, -404)]), (244, 248, 255), w=5)


def stop(cv, t):
    draw(cv, rrect(150, 820, 930, 866, 10), (60, 92, 130), w=8)
    draw(cv, blob([(140, 826), (300, 780), (540, 768), (800, 778), (944, 826), (700, 812), (400, 814)]), (244, 248, 255), w=6)
    cv.drawRect(skia.Rect(196, 866, 884, 1520), fillp((150, 180, 230), 64))
    for x in (180, 900): draw(cv, rrect(x - 14, 860, x + 14, 1560, 4), (60, 92, 130), w=7)
    draw(cv, rrect(250, 1410, 830, 1450, 8), (170, 110, 72), w=8)
    for x in (300, 780): draw(cv, rrect(x - 12, 1450, x + 12, 1570, 4), (90, 60, 50), w=6)
    glow(cv, 540, 900, 160, (255, 230, 160), 150)
    cone = poly([(480, 880), (600, 880), (860, 1560), (220, 1560)])
    cv.drawPath(cone, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(0, 880), skia.Point(0, 1560)], [C((255, 232, 160), 110), C((255, 232, 160), 10)])))
    draw(cv, rrect(490, 866, 590, 890, 8), (255, 246, 200), w=6)


BLIZ = Snow(330, seed=21, near=True, wind=-120)


def s4():
    g = Human(GERALD, x=540, y=1600, s=.72, seed=1.0); g.z = 3; g.prop = Steps(snowcap)
    g.at(-1, expr="sad", pose="hold"); g.look.k = [(0, (0, .8)), (3.4, (0, .8)), (4.0, (-.9, 0))]
    return Scene(5.2, bg=[(.15, far), (.5, hills), (1, street), (1, stop), (1, MID)], actors=[g, Prop(gift, x=540, y=1402, s=.86, z=4)], fg=[BLIZ, vg],
                 items=[SUB(["The last bus left", "an hour ago."], .5, 385, 2.7, 80), SUB(["He had a gift.", "And no one to give it to."], 2.9, 385, 1e9, 60)],
                 cam=Cam((560, 1130, .98), (540, 1200, 1.22), ease=False), vig=120)


def s5():
    g = Human(GERALD, x=700, y=1890, s=1.12, seed=1.0); g.prop = Steps(snowcap); g.look.k = [(0, (-1, 0))]
    g.at(-1, expr="sad", pose="hold").at(2.6, expr="smile")
    k = Human(KENJI, x=60, y=1900, s=1.12, seed=.6); k.look.k = [(0, (1, 0))]
    k.x.k = [(0, -260), (1.3, 270), (6, 275)]; k.walks = [(0, 1.2)]
    k.at(-1, expr="worried").at(1.5, pose="reach", expr="smile", talk=1.1)
    return Scene(4.8, bg=[(.15, far), (.5, hills), (1, street), (1, MID)], actors=[g, k, Prop(gift, x=700, y=1572, s=1.2, z=3)], fg=[BLIZ, vg],
                 items=[SUB("\"Hey... you hungry?\"", 1.5, 400, 1e9, 78)], cam=Cam((500, 1230, 1.0), (500, 1230, 1.1), ease=False), vig=110)


def s6():
    def rm(cv, t):
        room(cv, t, wall=(176, 84, 76), floor=(150, 92, 62), y=1420, window=True)
        xmas_tree(cv, t, 130, 1460, 1.25)
        string_lights(cv, t, [(-60, 600), (540, 560), (1140, 600)], sag=70, n_per=9)
        pool(cv, 560, 1300, 900, 620, (255, 196, 110), 130)
    def table(cv, t):
        draw(cv, rrect(-560, -250, 560, 0, 16), (214, 60, 62), w=9)
        for i in range(12): cv.drawPath(poly([(-550 + i * 96, -246), (-502 + i * 96, -200), (-454 + i * 96, -246)]), fillp((255, 244, 226)))
        for x in (-330, -20, 300):
            draw(cv, blob([(x - 78, -292), (x + 78, -292), (x + 52, -240), (x - 52, -240)]), WHITE, w=7)
            draw(cv, ell(x, -294, 78, 19), (250, 200, 110), w=6)
            for q in range(3):
                u = (t * .4 + q / 3 + x * .01) % 1
                cv.drawCircle(x - 20 + q * 20 + 14 * math.sin(u * 6 + q), -320 - 130 * u, 12 + 14 * u, fillp(WHITE, int(80 * (1 - u)), blur=8))
        for x in (-178, 150):
            draw(cv, rrect(x - 13, -350, x + 13, -250, 4), (255, 250, 236), w=5)
            fl = 1 + .12 * math.sin(t * 9 + x); glow(cv, x, -376, 60, (255, 200, 90), 150)
            draw(cv, blob([(x - 11, -358), (x, -396 * fl), (x + 11, -358), (x, -350)]), (255, 206, 80), w=4)
    m = Human(MOM, x=250, y=1830, s=.86, seed=2.2); m.at(-1, expr="joy", pose="hold"); m.talks = [(.3, 1.6)]
    g = Human(GERALD, x=560, y=1830, s=.86, seed=1.0); g.at(-1, expr="smile", pose="hold").at(1.4, expr="joy", pose="cheer").at(2.8, pose="hold")
    k = Human(KENJI, x=860, y=1830, s=.86, seed=.6); k.at(-1, expr="joy", pose="hold").at(3.0, expr="worried"); k.look.k = [(0, (-.6, 0)), (3.0, (-.6, 0)), (3.6, (.9, -.7))]
    c = Cat(x=905, y=1890, s=.52, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="happy")
    return Scene(5.4, bg=[(.8, rm)], actors=[m, g, k, Prop(table, x=540, y=1830, z=4), c], fg=[],
                 items=[SUB(["Nobody ate alone", "that night."], .5, 385, 2.9, 78), SUB("But who had called?", 3.2, 385, 1e9, 78, GOLD)],
                 cam=Cam((540, 1180, 1.0), (580, 1200, 1.1), ease=False), vig=90)


def s7():
    k = Human(KENJI, x=300, y=1830, s=.96, seed=.8); k.z = 3; k.prop = Steps(scarf()); k.look.k = [(0, (1, -.3))]
    k.x.k = [(0, 60), (1.8, 312), (6, 316)]; k.walks = [(0, 1.6)]; k.at(-1, expr="neutral").at(2.6, expr="worried")
    return outside(4.8, k, [SUB(["ONE YEAR LATER.", "11:58 PM."], .4, 370, 2.3, 92, WHITE, ANTON, stroke=18), SUB(["This time,", "it didn't ring."], 2.5, 385, 1e9, 80)],
                   Cam((540, 1140, 1.0), (590, 1150, 1.12), ease=False), ring=False, lit=.7)


def s8():
    return inside(6.6, "neutral", [SUB("So he picked it up.", .4, 400, 2.0, 74), SUB("\"...Hello?\"", 2.2, 400, 3.5, 84, GOLD), SUB(["It was his", "own voice."], 3.6, 400, 1e9, 84)],
                  Cam((540, 1060, 1.0), (520, 1100, 1.14), ease=False), sc=scarf(), script=[(2.4, dict(expr="shock"))])


def s9():
    return inside(4.8, "shock", [SUB(["\"Kenji.", "Don't go home yet.\""], 1.2, 400, 1e9, 74)], Cam((490, 1190, 1.3), (480, 1200, 1.42), ease=False), sc=scarf(),
                  script=[(.7, dict(expr="smile")), (1.3, dict(talk=1.9))])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9(), s0(True)]
scenes[-1].xf = .8; scenes[7].xf = .9


def ring_sfx(m, t, g=.5):
    """An old mechanical double bell (synthesized)."""
    n = int(1.05 * music.SR); tt = np.arange(n) / music.SR
    trem = (np.sin(2 * np.pi * 20 * tt) > -.2) * 1.0
    trem = np.convolve(trem, np.ones(120) / 120, mode="same")
    s = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((1180, .5), (1480, .4), (2950, .16), (3700, .1))) * trem
    m._add(s * np.minimum(1, tt * 60) * np.exp(-np.maximum(0, tt - .8) * 12) * .22, t, g)


def steps(m, t0, n, dt=.42, g=.16):
    for i in range(n):
        k = int(.16 * music.SR); e = np.exp(-np.arange(k) / music.SR * 26)
        m._add(np.convolve(m.rng.standard_normal(k), np.ones(9) / 9, mode="same") * e, t0 + i * dt, g * 4)


def score(path, st, end):
    m = music.Mix(end)
    m.bed("wind", 0, st[2], .10); m.bed("wind", st[2], st[4], .04); m.bed("wind", st[4], st[6], .17); m.bed("wind", st[7], end, .09)
    m.cue("carol_of_the_bells", .4, st[2], style="musicbox", bpm=88, gain=.8)
    m.cue("carol_of_the_bells", st[2], st[4], style="tension", bpm=84, gain=.62)
    m.cue("silent_night", st[4], st[6], style="musicbox", bpm=58, minor=True, gain=.85)
    m.cue("silent_night", st[6], st[6] + 3.1, style="musicbox", bpm=76, gain=1.0)
    m.sting(st[6] + 3.2, "question", .55)
    m.cue("carol_of_the_bells", st[7], st[8] + 2.0, style="musicbox", bpm=80, gain=.7)
    m.sting(st[8] + 3.6, "chime", .6)
    m.cue("silent_night", st[8] + 3.8, st[10], style="musicbox", bpm=70, gain=1.0)
    m.cue("carol_of_the_bells", st[10] + .4, end, style="musicbox", bpm=88, gain=.8)
    for a, n in ((0, 3), (st[1], 2), (st[10], 3)):
        for i in range(n): ring_sfx(m, a + i * 1.9 + .02, .55 if a else .7)
    m.sfx("pop", st[2] + .05, .5); m.sfx("pop", st[8] + .3, .5)
    steps(m, st[5], 4); steps(m, st[7], 5)
    m.save(path, fade=.25)


if __name__ == "__main__":
    run_hq("ep56", scenes, score, crf=22)
