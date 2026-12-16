import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep56 import pool, pine, vg, steps, GOLD     # shared story-mode helpers

# Part 57: every night, one light disappears. STORY EXPERIMENT (slow, 4K, 60 fps). FORMAT: Story / mystery.
# Kenji stays up to catch whoever steals one Christmas light a night. It is Mochi, carrying them across town to the
# old bell tower, where the pigeon is keeping one egg warm. Kenji brings all the others. On Christmas morning it hatches.
smooth_mode()
anim.POSES["binoc"] = ((58, -565), (58, -565))
anim.POSES["cup"] = ((66, -395), (66, -395))
COL = [(255, 92, 92), (96, 230, 130), (255, 214, 80), (110, 180, 255), (255, 130, 220)]


# ---------------------------------------------------------------- props
def bulb(cv, x, y, c, s=1.0, on=1.0):
    if on > .02:
        glow(cv, x, y + 10 * s, 64 * s, c, int(170 * on))
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, blob([(-17, 2), (-21, 24), (0, 56), (21, 24), (17, 2)]), lerp((96, 96, 116), c, on), w=5)
    draw(cv, rrect(-13, -18, 13, 6, 4), (50, 70, 62), w=5)
    cv.drawCircle(-7, 20, 5, fillp(WHITE, int(80 + 150 * on)))
    cv.restore()


def lights(pts, n, missing=(), off=None, s=1.0, sag=70, dark=None):
    """String of n bulbs through pts. missing = empty sockets; off = (index, t): that bulb flickers out and vanishes."""
    def f(cv, t):
        p = skia.Path(); p.moveTo(*pts[0]); P = []
        segs = len(pts) - 1
        for a, b in zip(pts, pts[1:]):
            p.quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag, *b)
        cv.drawPath(p, strokep((24, 44, 40), 7))
        for i in range(n):
            q = (i + .5) / n * segs; k = min(int(q), segs - 1); u = q - k
            a, b = pts[k], pts[k + 1]; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
            x = (1 - u) ** 2 * a[0] + 2 * u * (1 - u) * mx + u * u * b[0]; y = (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * my + u * u * b[1]
            on = .8 + .2 * math.sin(t * 2 + i * 1.7)
            if dark: on *= 1 - smooth((t - dark - i * .05) / .3)
            gone = i in missing
            if off and i == off[0]:
                if t > off[1]: gone = True
                elif t > off[1] - .7: on = .5 + .5 * math.sin(t * 40)
            if gone:
                draw(cv, rrect(x - 11 * s, y - 14 * s, x + 11 * s, y + 8 * s, 4), (40, 44, 52), w=4)
            else:
                bulb(cv, x, y + 12 * s, COL[i % 5], s, max(0, on))
    return f


def egg(crack=99):
    def f(cv, t):
        w = 0
        if t > crack - 1.6 and t < crack: w = 7 * math.sin(t * 22) * max(0, math.sin((t - crack) * 4))
        cv.rotate(w)
        glow(cv, 0, -70, 110, (255, 224, 150), 90)
        draw(cv, blob([(-58, -50), (-40, -124), (0, -150), (40, -124), (58, -50), (0, 0)]), (255, 246, 226), w=7)
        for x, y in ((-22, -70), (18, -100), (24, -44), (-8, -120)): cv.drawCircle(x, y, 7, fillp((222, 180, 140)))
        if t > crack - 1.0:
            cv.drawPath(poly([(-50, -78), (-26, -62), (-10, -86), (12, -62), (30, -84), (52, -72)], close=False), strokep(INK, 6))
    return f


def nest(cv, t):
    r = random.Random(3)
    draw(cv, ell(0, -14, 205, 58), (150, 100, 60), w=8)
    for i in range(60):
        x = r.uniform(-190, 190); y = -14 + r.uniform(-40, 38) * math.sqrt(max(0, 1 - (x / 200) ** 2)); a = r.uniform(-.5, .5)
        cv.drawPath(poly([(x - 40 * math.cos(a), y - 40 * math.sin(a)), (x + 40 * math.cos(a), y + 40 * math.sin(a))], close=False), strokep(r.choice([(196, 144, 88), (120, 78, 48), (222, 178, 116)]), 6))


def chick(cv, t, shell=True, s=1.0):
    """Baby pigeon, origin at the base."""
    cv.save(); cv.scale(s, s); b = 3 * math.sin(t * 3.4)
    draw(cv, ell(0, -64 + b, 66, 62), (255, 226, 120), w=7)
    for i in (-1, 0, 1): cv.drawPath(poly([(i * 8, -122 + b), (i * 20, -150 + b + 4 * math.sin(t * 4 + i))], close=False), strokep(INK, 7))
    lid = anim._lid((t + .9) % 2.7)
    for sd in (-1, 1):
        draw(cv, ell(sd * 25, -76 + b, 13, max(2, 17 * lid)), INK, w=0)
        if lid > .5: cv.drawCircle(sd * 25 - 4, -82 + b, 5, fillp(WHITE))
        cv.drawPath(ell(sd * 44, -54 + b, 11, 7), fillp((255, 150, 130), 170))
    op = 6 + 6 * max(0, math.sin(t * 8)) * (1 if (t % 2.4) < 1.2 else 0)
    draw(cv, poly([(-15, -60 + b), (15, -60 + b), (0, -46 + b + op)]), (255, 150, 70), w=5)
    if shell:
        draw(cv, poly([(-72, -56), (-44, -38), (-24, -62), (0, -38), (24, -62), (46, -38), (72, -56), (56, -6), (0, 8), (-56, -6)]), (255, 246, 226), w=7)
    cv.restore()


# ---------------------------------------------------------------- sets
def dusk(cv, t):
    sky(cv, (22, 34, 84), (230, 122, 120), 0, 1500); stars(cv, t * .5, 60, 5, 760)
    clouds(cv, t * .6, 960, (255, 190, 180), 60)


def night(cv, t):
    sky(cv, (8, 16, 48), (48, 78, 140), 0, 1500); stars(cv, t * .5, 120, 9, 1150); moon(cv, 250, 720, 78)


def farhills(cv, t):
    cv.drawPath(ell(160, 1600, 800, 380), fillp((86, 112, 176))); cv.drawPath(ell(1000, 1620, 760, 360), fillp((104, 132, 194)))
    for x, s in ((-40, .8), (100, .6), (560, .5), (700, .7), (1120, .9)): pine(cv, x, 1370, s, (30, 70, 96))


def yard(cv, t):
    ground(cv, 1500, (206, 220, 250), (118, 136, 200))
    for i, x in enumerate(range(-250, 1500, 210)): cv.drawPath(ell(x + (i % 3) * 30, 1512, 170, 34), fillp((226, 236, 255)))


def home(lit=True):
    def f(cv, t):
        house(cv, t, x0=420, y0=1560, w=700, h=700, wall=(112, 146, 170) if lit else (66, 88, 126), roof=(120, 60, 84), lights=False, window_lit=lit, door=(176, 70, 62))
    return f


GUT = [(370, 900), (770, 850), (1170, 900)]
MIS = (1, 4, 6)
SN, SNN = Snow(150, seed=4, wind=-14), Snow(150, seed=15, near=True, wind=-22)


def s0():
    k = Human(KENJI, x=300, y=1840, s=1.0, seed=.8); k.z = 4; k.at(-1, pose="idle", expr="worried").at(1.55, expr="shock", pose="panic").at(2.5, pose="think", expr="worried")
    k.look.k = [(0, (.9, -.8))]
    li = Prop(lights(GUT, 10, MIS, off=(2, 1.5), s=1.45), x=0, y=0, z=2)
    li.x.k = [(0, 0)]; li.y.k = [(0, 0)]
    return Scene(4.6, bg=[(.15, dusk), (.5, farhills), (1, yard), (1, home()), (1, SN)], actors=[k, li], fg=[SNN, vg], vig=90,
                 items=[SUB(["EVERY NIGHT,", "ONE LIGHT DISAPPEARS."], -1, 350, 1e9, 104, WHITE, ANTON, stroke=20, gap=1.16)],
                 cam=Cam((540, 1150, 1.0), (560, 1130, 1.09), ease=False))


def s1():
    """Nine empty sockets, close."""
    def wall(cv, t):
        sky(cv, (70, 104, 140), (110, 148, 172), 0, 1920)
        for y in range(-200, 2300, 120): cv.drawPath(poly([(-900, y), (2200, y)], close=False), strokep((58, 84, 116), 8))
    li = Prop(lights([(-900, 900), (0, 860), (900, 900), (1900, 860)], 18, (1, 3, 4, 6, 8, 9, 11, 13, 14), s=2.5, sag=120), x=0, y=0)
    k = Human(KENJI, x=470, y=2420, s=1.35, seed=.8); k.at(-1, expr="neutral", pose="think").at(2.6, expr="worried")
    k.look.k = [(0, (-.9, -.9)), (3.4, (.9, -.9)), (5, (.9, -.9))]
    return Scene(4.6, bg=[(1, wall)], actors=[li, k], fg=[SNN, vg], vig=100,
                 items=[SUB(["Nine nights.", "Nine lights."], .5, 385, 2.4, 82), SUB(["And no human", "footprints."], 2.6, 385, 1e9, 78, GOLD)],
                 cam=Cam((500, 1080, 1.0), (600, 1080, 1.04), ease=False))


def blanket(cv, hr, hl, t):
    draw(cv, blob([(-150, -440), (0, -412), (150, -440), (196, -200), (206, 6), (0, 22), (-206, 6), (-196, -200)]), (72, 130, 160), w=8)
    for y in (-300, -170): cv.drawPath(poly([(-176, y), (0, y + 22), (176, y)], close=False), strokep((236, 206, 130), 12))
    for (x, y), sd in ((hr, 1), (hl, -1)): draw(cv, ell(x, y, 32, 30), KENJI["skin"], w=6)
    for sd in (-1, 1): draw(cv, rrect(sd * 44 - 36, -628, sd * 44 + 36, -536, 16), (46, 52, 72), w=7); cv.drawCircle(sd * 44, -582, 22, fillp((150, 210, 240)))


def bush(cv, t):
    for x, y, r in ((-230, -50, 150), (0, -90, 180), (240, -50, 150)): draw(cv, ell(x, y, r, r * .72), (38, 92, 88), w=8)
    draw(cv, blob([(-370, -80), (-240, -160), (-100, -170), (0, -226), (110, -170), (250, -158), (380, -80), (240, -110), (120, -120), (0, -160), (-120, -118), (-240, -110)]), (240, 246, 255), w=6)


def s2():
    k = Human(KENJI, x=470, y=1800, s=1.12, seed=.8); k.prop = Steps(blanket); k.at(-1, pose="binoc", expr="neutral")
    k.rot.k = [(0, -5), (2.4, 5), (4.6, -2)]; k.z = 1
    return Scene(4.4, bg=[(.15, night), (.5, farhills), (1, yard), (1, SN)], actors=[k, Prop(bush, x=480, y=1870, s=1.15, z=3)], fg=[SNN, vg], vig=120,
                 items=[SUB(["On night ten,", "he didn't sleep."], .5, 385, 2.5, 80), SUB("2:47 AM.", 2.7, 385, 1e9, 92, GOLD)],
                 cam=Cam((520, 1180, 1.0), (490, 1190, 1.1), ease=False))


def mouth_bulb(cat_, c=(255, 214, 80), dx=0):
    """A lit bulb that follows a cat's mouth."""
    class B(Prop):
        def render(self, cv, t):
            s = cat_.s(t); sd = -1 if cat_.flip(t)[0] else 1
            bulb(cv, cat_.x(t) + sd * dx * s, cat_.y(t) - 262 * s, c, 1.9 * s)
    b = B(lambda cv, t: None); b.z = cat_.z + .5
    return b


def s3():
    """Cat silhouette on the snowy roof, one bulb glowing."""
    def roof(cv, t):
        draw(cv, poly([(-300, 1640), (540, 1190), (1400, 1640), (1400, 2500), (-300, 2500)]), (104, 54, 84), w=9)
        for j in range(8):
            for i in range(14):
                cv.drawPath(ell(-220 + i * 130 + (j % 2) * 65, 1700 + j * 92, 62, 40), strokep((72, 36, 64), 7))
        draw(cv, blob([(-320, 1650), (540, 1172), (1420, 1650), (1180, 1600), (900, 1440), (540, 1300), (200, 1430), (-80, 1590)]), (214, 226, 252), w=7)
    c = Cat(x=1000, y=1440, s=.82, seed=1.6, hat="santa"); c.z = 3
    c.x.k = [(0, 1080), (2.2, 560), (8, 552)]; c.y.k = [(0, 1500), (2.2, 1222), (8, 1220)]; c.walks = [(0, 2.1)]; c.flip = Steps(False)
    c.at(-1, expr="neutral").at(2.5, expr="shock")
    halo = Prop(lambda cv, t: moon(cv, 0, 0, 290), x=560, y=1010, z=0)
    return Scene(4.8, bg=[(.15, lambda cv, t: (sky(cv, (8, 16, 48), (48, 78, 140), 0, 1500), stars(cv, t * .5, 120, 9, 1150)))], actors=[halo, Prop(roof, x=0, y=0, z=1), Prop(SN, x=0, y=0, z=2), c, mouth_bulb(c)], fg=[SNN, vg], vig=120,
                 items=[SUB("\"...Mochi?!\"", 2.5, 385, 1e9, 100)], cam=Cam((560, 1080, 1.0), (560, 1090, 1.16), ease=False))


def tower(lit=0.0):
    def f(cv, t):
        L = lit(t) if callable(lit) else lit
        c = (84, 92, 140)
        if L: glow(cv, 0, -610, 330, (255, 206, 110), int(190 * L))
        draw(cv, rrect(-105, -520, 105, 20, 4), c, w=8)
        for y in range(-480, 0, 70):
            for x in (-60, 10): cv.drawRect(skia.Rect(x + (y // 70 % 2) * 26, y, x + 44 + (y // 70 % 2) * 26, y + 22), fillp(shade(c, .84)))
        draw(cv, rrect(-130, -720, 130, -510, 4), shade(c, 1.12), w=8)
        o = skia.Path(); o.moveTo(-76, -516); o.lineTo(-76, -620); o.arcTo(skia.Rect(-76, -696, 76, -544), 180, 180, False); o.lineTo(76, -516); o.close()
        draw(cv, o, lerp((22, 26, 60), (255, 216, 130), L), w=7)
        draw(cv, blob([(-34, -590), (-24, -650), (24, -650), (34, -590), (46, -578), (-46, -578)]), (206, 150, 70), w=6)
        draw(cv, poly([(-165, -712), (0, -960), (165, -712)]), (66, 60, 110), w=8)
        draw(cv, blob([(-165, -716), (0, -966), (165, -716), (70, -790), (0, -860), (-66, -792)]), (236, 242, 255), w=6)
    return f


def town(cv, t):
    skyline(cv, t, base=1440, seed=12, col=(30, 44, 92), lit=(255, 206, 130))


def s4():
    def slope(cv, t):
        h = blob([(-500, 1760), (-100, 1610), (400, 1560), (860, 1420), (1300, 1370), (1700, 1400), (1700, 2700), (-500, 2700)])
        cv.drawPath(h, fillp((176, 194, 240))); cv.drawPath(h, strokep((232, 240, 255), 16))
        for i in range(15):
            u = i / 14; x = -40 + u * 760; y = 1650 - 130 * u
            if t > u * 3.9: cv.drawPath(ell(x, y + 14, 10, 6), fillp((120, 140, 200)))
        for x, y, s in ((60, 1900, 1.2), (980, 1960, 1.4)): pine(cv, x, y, s, (26, 60, 90))
    c = Cat(x=0, y=0, s=.3, hat="santa", seed=1.6); c.z = 3; c.walks = [(0, 9)]; c.x.k = [(0, 200), (5.2, 800)]; c.y.k = [(0, 1598), (2.6, 1552), (5.2, 1466)]
    k = Human(KENJI, x=0, y=0, s=.34, seed=.8); k.z = 2; k.walks = [(0, 9)]; k.at(-1, expr="worried", pose="cold"); k.look.k = [(0, (1, 0))]
    k.x.k = [(0, -90), (5.2, 470)]; k.y.k = [(0, 1650), (2.6, 1600), (5.2, 1566)]
    return Scene(5.2, bg=[(.15, night), (.45, town), (.8, lambda cv, t: (cv.save(), cv.translate(900, 1440), cv.scale(.95, .95), tower()(cv, t), cv.restore())), (1, slope), (1, SN)], actors=[c, k, mouth_bulb(c)], fg=[SNN, vg], vig=110,
                 items=[SUB(["He followed the light", "across the whole town."], .5, 385, 2.8, 66), SUB(["To a tower nobody", "had climbed in years."], 3.0, 385, 1e9, 66)],
                 cam=Cam((500, 1170, 1.0), (600, 1130, 1.12), ease=False))


def belfry(glow_a=1.0, day=False):
    def f(cv, t):
        w = (150, 118, 120) if day else (62, 62, 104)
        sky(cv, shade(w, 1.1), shade(w, .75), 0, 1600)
        for j in range(17):
            for i in range(8):
                if (i * 7 + j * 5) % 3: cv.drawPath(rrect(-120 + i * 180 + (j % 2) * 90, j * 100, 40 + i * 180 + (j % 2) * 90, j * 100 + 82, 10), fillp(shade(w, 1.12 if (i + j) % 2 else .92)))
        o = skia.Path(); o.moveTo(250, 1500); o.lineTo(250, 900); o.arcTo(skia.Rect(250, 610, 830, 1190), 180, 180, False); o.lineTo(830, 1500); o.close()
        cv.save(); cv.clipPath(o, doAntiAlias=True)
        if day: sky(cv, (120, 190, 250), (255, 224, 170), 600, 1400); cv.drawCircle(700, 1080, 70, fillp((255, 246, 200))); glow(cv, 700, 1080, 220, (255, 236, 160), 170)
        else: sky(cv, (8, 16, 48), (60, 92, 156), 600, 1400); stars(cv, t * .5, 120, 4, 1300)
        skyline(cv, t, base=1480, seed=12, col=(150, 160, 200) if day else (30, 44, 92)); SN(cv, t); cv.restore()
        cv.drawPath(o, strokep(INK, 26)); cv.drawPath(o, strokep(shade(w, 1.3), 14))
        ground(cv, 1500, shade(w, .9), shade(w, .5)); cv.drawRect(skia.Rect(-600, 1490, 1700, 1506), fillp(INK))
        pool(cv, 540, 1560, 760, 430, (255, 204, 110), int(150 * glow_a))
    return f


def ring_of_lights(n, x, y, rx, ry, front, new=None):
    def f(cv, t):
        for i in range(n):
            a = 2 * math.pi * i / n + .3
            if (math.sin(a) > 0) != front: continue
            on = .8 + .2 * math.sin(t * 2 + i * 2)
            bulb(cv, x + rx * math.cos(a), y + ry * math.sin(a), COL[i % 5], 1.3, on)
    return f


def s5():
    p = Pigeon(x=560, y=1640, s=1.35, seed=1.5, flip=True); p.z = 2; p.x.k = [(i * .11, 560 + (3 if i % 2 else -3)) for i in range(60)]
    e = Prop(egg(), x=400, y=1672, s=.95, z=4)
    return Scene(5.6, bg=[(.8, belfry())], actors=[Prop(ring_of_lights(9, 510, 1670, 360, 95, False), x=0, y=0, z=1), p, Prop(nest, x=500, y=1720, s=1.25, z=3), e,
                                                Prop(lambda cv, t: (cv.save(), cv.translate(500, 1738), cv.scale(1.2, .62), nest(cv, t), cv.restore()), x=0, y=0, z=5),
                                                Prop(ring_of_lights(9, 510, 1690, 400, 120, True), x=0, y=0, z=6)], fg=[vg], vig=120,
                 items=[SUB("It was the pigeon.", .8, 385, 2.7, 78), SUB(["One nest. One egg.", "The coldest night of the year."], 2.9, 385, 1e9, 52)],
                 cam=Cam((540, 1150, 1.0), (500, 1330, 1.34), ease=False))


def s6():
    c = Cat(x=690, y=1810, s=.92, hat="santa", seed=1.6); c.z = 3; c.flip = Steps(True); c.at(-1, expr="neutral").at(2.5, expr="happy")
    k = Human(KENJI, x=250, y=2050, s=1.25, seed=.8); k.z = 2; k.at(-1, expr="shock", pose="idle").at(1.7, expr="sad").at(3.0, expr="smile", pose="cup"); k.look.k = [(0, (.9, .3))]
    b = Prop(lambda cv, t: bulb(cv, 0, 0, (255, 214, 80), 1.9), x=0, y=0, z=5); b.x.k = [(0, 690), (1.0, 690), (1.8, 780), (9, 780)]; b.y.k = [(0, 1570), (1.0, 1570), (1.8, 1800), (9, 1800)]
    return Scene(5.0, bg=[(.8, belfry(1.2))], actors=[k, c, b, Prop(ring_of_lights(5, 820, 1830, 170, 50, True), x=0, y=0, z=4)], fg=[vg], vig=120,
                 items=[SUB(["Mochi wasn't", "stealing them."], .4, 385, 2.4, 78), SUB(["He was keeping", "it warm."], 2.6, 385, 1e9, 86, GOLD)],
                 cam=Cam((500, 1230, 1.0), (500, 1240, 1.12), ease=False))


def s7():
    up = lambda t: smooth((t - 1.9) / 1.6)
    def slope(cv, t):
        h = blob([(-500, 1800), (0, 1660), (540, 1600), (1100, 1640), (1700, 1740), (1700, 2800), (-500, 2800)])
        cv.drawPath(h, fillp(lerp((150, 170, 226), (226, 206, 220), up(t) * .5))); cv.drawPath(h, strokep((236, 242, 255), 16))
        for x, y, s in ((40, 1760, 1.1), (200, 1830, .8), (1040, 1800, 1.2)): pine(cv, x, y, s, (26, 60, 90))
    tw = Prop(tower(up), x=560, y=1640, s=1.12, z=1)
    spiral = Prop(lambda cv, t: lights([(-118, -40), (118, -120), (-118, -230), (118, -330), (-118, -440), (130, -520)], 22, s=.62, sag=26)(cv, t) if up(t) > .02 else None, x=560, y=1640, s=1.12, z=2)
    class Fade(Prop):
        def render(self, cv, t):
            cv.saveLayerAlpha(None, int(255 * up(t))); super().render(cv, t); cv.restore()
    sp = Fade(spiral.f, x=560, y=1640, s=1.12, z=2)
    return Scene(5.2, bg=[(.15, night), (.45, town), (1, SN), (1, slope)], actors=[tw, sp], fg=[SNN, vg], vig=110,
                 items=[SUB("So Kenji went home...", .4, 385, 2.1, 72), SUB(["...and brought", "ALL the others."], 2.4, 385, 1e9, 84, GOLD)],
                 cam=Cam((560, 1290, 1.3), (550, 1130, 1.0), ease=False))


def s8():
    CR = 2.5
    e = Prop(egg(CR), x=470, y=1690, s=1.5, z=4); e.hidden = [(CR, 99)]
    ch = Prop(lambda cv, t: chick(cv, t), x=470, y=1695, s=1.45, z=4); ch.hidden = [(-1, CR)]; ch.s.k = [(CR, 1.2), (CR + .35, 1.5), (9, 1.45)]
    bits = []
    for i in range(7):
        a = -2.8 + i * .42
        q = Prop(lambda cv, t: draw(cv, poly([(-18, 10), (4, -18), (20, 8)]), (255, 246, 226), w=5), x=470, y=1500, z=6); q.hidden = [(-1, CR), (CR + 1.0, 99)]
        q.x.k = [(CR, 470), (CR + 1.0, 470 + 330 * math.cos(a))]; q.y.k = [(CR, 1520), (CR + .4, 1520 + 230 * math.sin(a)), (CR + 1.0, 1740)]; q.rot.k = [(CR, 0), (CR + 1.0, 300 * (1 if i % 2 else -1))]
        bits.append(q)
    p = Pigeon(x=200, y=1640, s=1.15, seed=1.5); p.z = 2
    c = Cat(x=830, y=1760, s=.72, hat="santa", seed=1.6); c.z = 2; c.at(-1, expr="neutral").at(CR + .1, expr="shock").at(CR + 1.3, expr="happy"); c.look.k = [(0, (-.9, .6))]
    rays = lambda cv, t: [cv.drawPath(poly([(700 + i * 60, 1060), (760 + i * 60, 1060), (300 + i * 190, 2000), (120 + i * 190, 2000)]), fillp((255, 240, 180), 26)) for i in range(-3, 4)]
    return Scene(5.2, bg=[(.8, belfry(.8, True)), (.9, rays)], actors=[p, c, Prop(nest, x=470, y=1730, s=1.35, z=3), e, ch, Prop(lambda cv, t: (cv.save(), cv.translate(470, 1752), cv.scale(1.3, .66), nest(cv, t), cv.restore()), x=0, y=0, z=5)] + bits, fg=[], vig=70,
                 items=[SUB("Christmas morning.", .4, 385, 2.2, 80), SUB("...hello.", CR + .5, 385, 1e9, 92, GOLD)],
                 cam=Cam((520, 1200, 1.04), (490, 1330, 1.3), ease=False))


def s9():
    k = Human(KENJI, x=470, y=2140, s=1.5, seed=.8); k.at(-1, expr="smile", pose="cup").at(2.4, expr="shock"); k.look.k = [(0, (0, .9))]
    ch = Prop(lambda cv, t: chick(cv, t, False), x=470, y=1600, s=.95, z=4); ch.rot.k = [(0, -4), (1.6, 5), (3.2, -4), (5, 3)]
    hd = Prop(lambda cv, t: [draw(cv, ell(sd * 70, 0, 62, 44), KENJI["skin"], w=8) for sd in (-1, 1)], x=470, y=1600, z=5)
    return Scene(4.6, bg=[(.6, belfry(.6, True))], actors=[k, ch, hd], vig=70, items=[SUB("The first face it saw:", .3, 340, 2.1, 66), SUB("\"...Mama?\"", 2.3, 340, 1e9, 110, GOLD)],
                 cam=Cam((480, 1200, 1.0), (470, 1250, 1.14), ease=False))


def s10():
    k = Human(KENJI, x=300, y=1840, s=1.0, seed=.8); k.z = 4; k.at(-1, pose="hips", expr="joy").at(2.6, expr="smile"); k.look.k = [(0, (.3, -1))]
    ch = Prop(lambda cv, t: chick(cv, t, False), x=300, y=1038, s=.85, z=5); ch.rot.k = [(0, -6), (1.4, 6), (2.8, -6), (4.2, 6), (6, -4)]
    c = Cat(x=620, y=1850, s=.52, hat="santa", seed=1.6); c.z = 4; c.at(-1, expr="happy")
    li = Prop(lights(GUT, 10, (), s=1.45), x=0, y=0, z=2)
    return Scene(5.4, bg=[(.15, dusk), (.5, farhills), (1, yard), (1, home()), (1, SN)], actors=[k, ch, c, li], fg=[SNN, vg], vig=90,
                 items=[SUB("NAME THE BABY.", .5, 320, 1e9, 130, WHITE, ANTON, stroke=22), SUB("Best name becomes real.", 1.6, 450, 1e9, 58, GOLD)],
                 cam=Cam((540, 1150, 1.0), (560, 1130, 1.07), ease=False))


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9(), s10()]
scenes[5].xf = .8; scenes[8].xf = 1.0


def score(path, st, end):
    m = music.Mix(end)
    for a, b, g in ((0, st[2], .08), (st[2], st[5], .13), (st[5], st[7], .05), (st[7], st[8], .1)): m.bed("wind", a, b, g)
    m.cue("god_rest_ye", .2, st[2], style="musicbox", bpm=88, gain=.85)
    m.cue("carol_of_the_bells", st[2], st[3] + 2.4, style="sneaky", bpm=92, gain=.7)
    m.sting(st[3] + 2.5, "question", .6)
    m.cue("god_rest_ye", st[4], st[5], style="musicbox", bpm=80, gain=.9)
    m.cue("silent_night", st[5] + .6, st[7], style="musicbox", bpm=60, gain=.95)
    m.cue("joy_to_the_world", st[7] + 1.9, st[8], style="musicbox", bpm=84, gain=1.0); m.sting(st[7] + 2.0, "chime", .7)
    m.cue("silent_night", st[8], st[8] + 2.4, style="musicbox", bpm=66, gain=.9)
    m.sfx("pop", st[8] + 1.5, .4); m.sfx("pop", st[8] + 2.5, .7); m.sting(st[8] + 2.6, "chime", .7)
    m.cue("silent_night", st[8] + 3.2, st[9] + 2.2, style="musicbox", bpm=72, gain=1.0); m.sting(st[9] + 2.4, "ding", .5)
    m.cue("god_rest_ye", st[10], end, style="musicbox", bpm=88, gain=.85)
    m.sfx("pop", 1.5, .7); steps(m, st[4], 12, .42, .1)
    for k, t in ((76, 9.0), (76, 10.2)): pass
    m.save(path, fade=.25)


if __name__ == "__main__":
    run_hq("ep57", scenes, score)
