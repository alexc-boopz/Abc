import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep75 import vac, hum, slurp, hid

# Part 76: A VACUUM STOLE HIS HOUSE. FORMAT: Kenji actually wins. Kicked out by the robot vacuum (Part 75),
# Kenji and the cat fight back. The disguise fails, the stairs fail, and then a sock from 2019 wins the war.

GREEN, LIME, TEAL, PJ = (96, 200, 60), (186, 240, 80), (24, 92, 120), (255, 170, 200)
POSES["sock"] = ((255, -700), (112, -300))
POSES["nose"] = ((24, -520), (150, -270))
SN, SN2 = Snow(80, seed=81), Snow(46, seed=82, near=True)
PYJAMA = KENJI | dict(top=PJ, top_sh=(236, 130, 168), pants=PJ, hood=False)


def pot(cv, y=-690, s=1.0):
    """A saucepan worn as a helmet."""
    cv.save(); cv.translate(0, y); cv.scale(s, s); cv.rotate(-6)
    draw(cv, rrect(170, -60, 400, -22, 18), (60, 60, 80), w=9)
    draw(cv, blob([(-196, 0), (-190, -150), (-120, -200), (120, -200), (190, -150), (196, 0), (0, 16)]), (170, 186, 210), w=10)
    draw(cv, rrect(-214, -22, 214, 20, 18), (206, 218, 236), w=9); cv.drawPath(rrect(-140, -160, -104, -50, 18), fillp(WHITE, 170)); cv.restore()


def sock(cv, t, s=1.0, stink=True):
    """The sock from 2019, hanging from its top edge (origin)."""
    cv.save(); cv.scale(s, s); cv.rotate(5 * math.sin(t * 6))
    if stink:
        glow(cv, 10, 120, 190, LIME, 120)
        for i in range(5):
            x = -170 + i * 85; p = skia.Path(); u = (t * .9 + i * .23) % 1; y = 60 - 200 * u; p.moveTo(x, y)
            p.cubicTo(x + 34, y - 30, x - 34, y - 60, x, y - 96); cv.drawPath(p, strokep(LIME, 15, int(255 * math.sin(math.pi * u))))
    draw(cv, blob([(-52, 0), (52, 0), (56, 120), (70, 176), (170, 206), (176, 262), (90, 284), (-30, 264), (-60, 180)]), (188, 190, 130), w=10)
    for y in (26, 56): cv.drawPath(poly([(-48, y), (48, y)], close=False), strokep((210, 80, 60), 13))
    draw(cv, ell(120, 246, 25, 19), (255, 222, 196), w=6); draw(cv, ell(0, 130, 22, 18), (120, 140, 60), w=0); draw(cv, ell(40, 210, 18, 15), (120, 140, 60), w=0)
    if stink:
        for i in range(3):
            a = t * 7 + i * 2.1; cv.drawCircle(20 + 170 * math.cos(a), 120 + 90 * math.sin(a * 1.4), 9, fillp(INK))
    cv.restore()


def bauble(c):
    def f(cv, t): draw(cv, rrect(-16, -82, 16, -54, 5), (250, 210, 90), w=7); draw(cv, ell(0, 0, 60, 60), c, w=10); cv.drawPath(ell(-20, -22, 14, 18), fillp(WHITE, 200))
    return f


def peg(cv, x, y, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for sd in (-1, 1): draw(cv, poly([(sd * 3, -62), (sd * 30, -54), (sd * 24, 44), (sd * 5, 50)]), (240, 180, 90), w=7)
    cv.restore()


def night(inside):
    """Frame 1 and the last shot: snowy night, the stolen house, a snow fort."""
    def f(cv, t):
        sky(cv, (14, 44, 96), (60, 190, 190), 0, 1600); stars(cv, t, n=60, y1=1000)
        draw(cv, poly([(470, 900), (1300, 900), (1300, 1640), (470, 1640)]), (255, 120, 90), w=11)
        draw(cv, poly([(400, 920), (560, 640), (1300, 640), (1300, 920)]), WHITE, w=11)
        c = (255, 226, 120) if inside == "vac" else (190, 250, 90)
        glow(cv, 740, 1170, 250, c, 200); draw(cv, rrect(540, 990, 940, 1350, 18), c, w=14)
        string_lights(cv, t, [(430, 930), (700, 946), (1000, 936), (1300, 946)], sag=44); ground(cv, 1600, (226, 240, 255), (180, 206, 240)); SN(cv, t)
    return f


def fort(cv, t):
    p = skia.Path(); p.moveTo(-300, 2400); p.lineTo(-300, 1790)
    for i in range(9): p.quadTo(-300 + i * 190 + 95, 1700, -300 + (i + 1) * 190, 1790)
    p.lineTo(1410, 2400); p.close(); draw(cv, p, WHITE, w=11)
    for j in range(3): cv.drawPath(poly([(-300, 1850 + j * 90), (1400, 1850 + j * 90)], close=False), strokep((196, 216, 244), 9))


def s0():
    k = Human(KENJI, 250, 2000, 1.0, seed=.4); k.z = 4; k.at(-1, pose="panic", expr="shock", talk=9); k.prop.set(-9, lambda cv, a, b, t: pot(cv)); k.look.k = [(0, (.9, -.1)), (9, (.9, -.1))]; k.rot.k = [(i * .14, 5 if i % 2 else -4) for i in range(20)]
    c = Cat(760, 2010, .82, hat="santa", seed=1.0); c.z = 4; c.at(-1, expr="stare"); c.look.k = [(0, (-1, -.2)), (9, (-1, -.2))]; c.y.k = [(0, 2010), (.5, 1960), (1.2, 1960), (1.35, 2110), (1.8, 1980), (9, 1980)]
    v = Prop(vac("angry", hat=False, tie=True, r=160), x=740, y=1335, z=1); v.y.k = [(i * .2, 1335 - (16 if i % 2 else 0)) for i in range(20)]
    A = [k, c, v, Prop(fort, x=0, y=0, z=5)]
    for i, (t0, hx, hy, x1) in enumerate(((-.2, 400, 1230, 760), (.35, 180, 1150, -260), (.95, 350, 1190, 900), (1.5, 260, 1150, -200))):
        b = Prop(bauble((RED, YELLOW, (80, 130, 255), (200, 80, 240))[i]), x=0, y=0, s=1, z=8); b.x.k = [(t0, 740), (t0 + .32, hx), (t0 + .85, x1)]; b.y.k = [(t0, 1230), (t0 + .32, hy), (t0 + .52, hy - 130), (t0 + .95, 2150)]; b.s.k = [(t0, .4), (t0 + .32, 1.15), (t0 + .9, 1.3)]; b.rot.k = [(t0, 0), (t0 + .9, 300)]; b.hidden = [(-9, t0)]; A.append(b)
    return Scene(2.5, bg=[(.9, night("vac"))], fg=[SN2], actors=A, vig=10, cam=Cam((470, 1200, 1.0), (500, 1210, 1.08), shake=(0, .5, 12)),
                 items=[dict(big("A VACUUM STOLE HIS HOUSE.", 0, 345, 165), pop=False), dict(cap("(he wants it BACK.)", 0, 500, 66, bg=WHITE), pop=False)])


def hall(a, b, fl, fls):
    def f(cv, t):
        sky(cv, a, a, 0, 1700)
        for i in range(10): draw(cv, ell(-120 + i * 150, 700 + 190 * (i % 2), 40, 40), b, w=0); draw(cv, ell(-120 + i * 150, 1080 + 190 * (i % 2), 40, 40), b, w=0)
        ground(cv, 1690, fl, fls)
    return f


def s1():
    """Plan A: a dust bunny costume. Vacuums eat dust."""
    T = 1.35
    r = random.Random(3); F = [(480 + 310 * math.cos(a) * q, 1745 + 225 * math.sin(a) * q, r.uniform(62, 96)) for q in (1, .55, .15) for a in [i * math.pi / 8 + q for i in range(16)]]
    H = [(480 + 235 * math.cos(a), 1330 + 225 * math.sin(a), 74) for a in [i * math.pi / 8 for i in range(16)]]
    def fluff(P, ears=False):
        def f(cv, t):
            u = max(0, (t - T) / .45)
            if u >= 1: return
            if ears and u == 0:
                for sd in (-1, 1): cv.save(); cv.translate(480 + sd * 100, 1150); cv.rotate(sd * (12 + 5 * math.sin(t * 9))); draw(cv, ell(0, -120, 56, 160), (176, 172, 196), w=9); draw(cv, ell(0, -110, 26, 110), (240, 190, 210), w=0); cv.restore()
            for out in (1, 0):
                for i, (x, y, q) in enumerate(P):
                    w = smooth(min(1, max(0, u * 1.7 - .7 * (i % 7) / 7))); x2, y2, q2 = lerp(x, 900, w), lerp(y, 1800, w) - 160 * math.sin(math.pi * w), q * (1 - .85 * w)
                    if w < 1: cv.drawCircle(x2 + 4 * math.sin(t * 8 + i), y2, q2 + 8 * out, fillp(INK if out else ((176, 172, 196) if i % 3 else (206, 202, 222))))
        return Prop(f, x=0, y=0)
    back, fr = fluff(H, True), fluff(F); back.z = 2; fr.z = 4
    k = Human(KENJI, 480, 1890, 1.0, seed=.4); k.z = 3; k.at(-1, expr="smug"); k.hidden = [(T + .2, 99)]; k.look.k = [(0, (.8, 0)), (9, (.8, 0))]
    k2 = Human(PYJAMA, 480, 1890, 1.0, seed=.4); k2.z = 3; k2.hidden = [(-9, T + .2)]; k2.at(-1, pose="cold", expr="shock"); k2.look.k = [(0, (.7, .4)), (9, (.7, .4))]
    def hearts(cv, t):
        if t < T + .2: return
        for x, y in ((420, 1560), (530, 1620), (440, 1680)): text(cv, "♥", x, y, 50, RED, path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    c = Cat(190, 1960, .72, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (1, -.4)), (9, (1, -.4))]
    v = Prop(vac(lambda t: "happy" if t > T else "smile", hat=False, tie=True, r=185), x=0, y=1930, z=5); v.x.k = [(0, 1400), (T, 860), (3, 840)]; v.s.k = [(0, 1), (T, 1), (T + .4, 1.18), (T + .6, 1.1)]
    return Scene(2.7, bg=[(.8, hall((255, 206, 60), (255, 226, 120), (90, 70, 190), (60, 46, 140)))], actors=[back, k, k2, Prop(hearts, x=0, y=0, z=3.5), fr, c, v, pow_(T + .25, 480, 1500, 1.5)], vig=10, cam=Cam((480, 1200, 1.0), (500, 1210, 1.07), shake=(T, T + .4, 14)),
                 items=[big("PLAN A: BE DUST.", 0, 385, 215, until=T), big("VACUUMS EAT DUST.", T, 385, 195, YELLOW)])


def s2():
    """Plan B: go upstairs. There is an elevator."""
    T = 1.55
    def bg(cv, t):
        sky(cv, (250, 110, 150), (255, 150, 176), 0, 1500)
        for i in range(8): cv.drawRect(skia.Rect(-300 + i * 220, 0, -190 + i * 220, 1500), fillp((255, 134, 168)))
        draw(cv, rrect(560, 830, 980, 1480, 10), (210, 220, 236), w=12); u = smooth((t - T + .1) / .3)
        draw(cv, rrect(600, 880, 940, 1480, 4), (255, 240, 170), w=9)
        if u > 0: glow(cv, 770, 1200, 180, (255, 250, 200), 220)
        cv.save(); cv.translate(770, 1476); vac("smug", hat=False, tie=True, r=158)(cv, t); cv.restore()
        cv.save(); cv.clipRect(skia.Rect(600, 880, 940, 1480))
        for sd in (-1, 1): draw(cv, rrect(770 + (sd * 175 * u) - (170 if sd < 0 else 0), 880, 770 + (sd * 175 * u) + (170 if sd > 0 else 0), 1484, 2), (150, 170, 206), w=9)
        cv.restore(); draw(cv, rrect(680, 760, 860, 826, 10), INK, w=6); text(cv, "DING" if t >= T else ("1" if t < .9 else "2"), 770, 793, 54, (255, 90, 70))
        for j in range(9): w = 560 + j * 70; draw(cv, rrect(480 - w, 1480 + j * 96, 480 + w, 1480 + (j + 1) * 96 + 10, 4), ((140, 80, 200), (120, 64, 180))[j % 2], w=10); cv.drawRect(skia.Rect(480 - w + 6, 1486 + j * 96, 480 + w - 6, 1500 + j * 96), fillp((190, 140, 240)))
    v = Prop(vac("angry", hat=False, tie=True, r=180), x=480, y=1900, z=6); v.y.k = [(i * .2, 1900 - (34 if i % 2 else 0)) for i in range(5)]; v.x.k = [(0, 480), (.85, 480), (1.2, -420)]; v.rot.k = [(0, 0), (.8, 0), (.95, -12)]
    k = Human(PYJAMA, 250, 1560, .86, seed=.4); k.z = 4; k.at(-1, pose="hips", expr="smug", talk=1.2).at(T + .12, pose="panic", expr="shock", talk=2); k.prop.set(-9, lambda cv, a, b, t: pot(cv)); k.look.k = [(0, (.3, .8)), (T, (.3, .8)), (T + .12, (1, 0))]
    c = Cat(520, 1600, .52, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="smug").at(T + .12, expr="shock"); c.look.k = [(0, (0, .8)), (T, (0, .8)), (T + .12, (1, -.3))]
    return Scene(2.9, bg=[(1, bg)], actors=[v, k, c], vig=10, cam=Cam((480, 1190, 1.0), (500, 1180, 1.06), shake=(T, T + .3, 14)),
                 items=[big("VACUUMS CAN'T DO STAIRS!", 0, 385, 165, until=T), big("IT TOOK THE ELEVATOR.", T, 385, 180, YELLOW)])


def s3():
    """The last weapon."""
    T = 1.2
    k = Human(PYJAMA, 430, 2060, 1.2, seed=.4); k.z = 3; k.at(-1, expr="sad").at(T - .1, pose="sock", expr="intense"); k.look.k = [(0, (0, .8)), (T, (0, .5)), (T + .1, (.9, -.5))]
    def hold(cv, a, b, t):
        pot(cv)
        if t >= T - .05: cv.save(); cv.translate(a[0] + 10, a[1] - 6); sock(cv, t, .95); cv.restore()
    k.prop.set(-9, hold)
    c = Cat(800, 1980, .8, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare").at(T, expr="shock").at(T + .75, expr="sleep"); c.rot.k = [(0, 0), (T + .6, 0), (T + .95, 82)]; c.x.k = [(0, 800), (T + .6, 800), (T + .95, 700)]; c.look.k = [(0, (-.8, -.3)), (9, (-.8, -.3))]
    d = rays((34, 60, 150), (54, 90, 190)); g = rays((60, 130, 30), (110, 190, 40))
    return Scene(2.8, bg=[(.6, lambda cv, t: (d if t < T else g)(cv, t))], actors=[k, c, pow_(T, 700, 1150, 1.5)], vig=10, cam=Cam((480, 1200, 1.0), (500, 1190, 1.08), shake=(T, T + .3, 14)),
                 items=[big("HE HAS 1 WEAPON LEFT.", 0, 385, 180, until=T), big("A SOCK. FROM 2019.", T, 385, 205, LIME)])


def sickvac(r, T, tie=True):
    base = vac("happy", hat=False, tie=tie, r=r)
    def f(cv, t):
        base(cv, t)
        if t < T: return
        draw(cv, rrect(-r * .66, -r * .42, r * .66, -r * .06, 26), (16, 20, 40), w=7); c = LIME
        for sd in (-1, 1):
            x, y, q = sd * r * .32, -r * .25, r * .075
            for s in (-1, 1): cv.drawPath(poly([(x - q, y - s * q), (x + q, y + s * q)], close=False), strokep(c, 12))
        p = skia.Path(); p.moveTo(-r * .16, -r * .13); p.cubicTo(-r * .08, -r * .22, r * .02, -r * .04, r * .16, -r * .14); cv.drawPath(p, strokep(c, 9))
        cv.drawPath(rrect(-r, -r * .62, r, 0, r * .28), fillp(GREEN, 70))
    return f


def s4():
    """It eats the sock. It regrets it."""
    T = 1.1
    v = Prop(sickvac(330, T + .1), x=480, y=1840, z=4); v.s.k = [(0, 1), (T - .25, 1), (T, 1.12), (T + .1, 1), (T + .5, 1.1), (T + .8, 1.06), (T + 1.2, 1.3), (T + 1.35, 1.26), (T + 1.6, 1.5)]; v.rot.k = [(0, 0), (T, 0)] + [(T + .1 + i * .06, 5 if i % 2 else -5) for i in range(26)]
    def fly(cv, t):
        u = smooth((t - .1) / (T - .15)); cv.save(); cv.translate(lerp(170, 480, u), lerp(800, 1600, u) - 220 * math.sin(math.pi * u)); cv.rotate(400 * u); cv.scale(1.2 - .5 * u, 1.2 - .5 * u); sock(cv, t, 1, stink=u < .85); cv.restore()
    s = Prop(fly, x=0, y=0, z=5); s.hidden = [(T - .05, 99)]
    def gas(cv, t):
        if t < T + .1: return
        for i in range(22):
            u = ((t - T) * 1.3 + i / 22) % 1; a = i * 2.4; cv.drawCircle(480 + math.cos(a) * (240 + 420 * u), 1640 - 420 * u + 90 * math.sin(a), 34 + 60 * u, fillp(LIME, int(150 * (1 - u))))
    return Scene(2.7, bg=[(.6, rays((150, 50, 200), (184, 90, 230)))], actors=[v, s, Prop(gas, x=0, y=0, z=3), pow_(T, 480, 1640, 2)], vig=10, cam=Cam((480, 1210, 1.0), (480, 1260, 1.1), shake=(T, 2.7, 10)),
                 items=[big("IT ATE THE SOCK.", 0, 385, 215, until=T + .1), big("IT REGRETS IT.", T + .1, 385, 235, LIME)])


def deed(cv, t):
    draw(cv, rrect(-150, -190, 150, 150, 10), (255, 248, 222), w=10); text(cv, "DEED", 0, -120, 92, RED); text(cv, "whoever", 0, -30, 56, INK); text(cv, "HAS THIS", 0, 34, 66, INK); cv.drawPath(poly([(-90, 96), (90, 96)], close=False), strokep(INK, 7))


def mug(cv, t): draw(cv, ell(64, 0, 34, 36), None, w=24); draw(cv, ell(64, 0, 34, 36), None, WHITE, 10); draw(cv, rrect(-58, -62, 58, 62, 14), (90, 190, 255), w=10); text(cv, "BOSS", 0, 0, 46, WHITE)


def ducky(cv, t): draw(cv, ell(0, 0, 70, 46), YELLOW, w=9); draw(cv, ell(44, -56, 40, 38), YELLOW, w=9); draw(cv, poly([(78, -62), (118, -50), (78, -38)]), (255, 130, 40), w=7); cv.drawCircle(54, -64, 7, fillp(INK))


def s5():
    """It throws up everything, Mom included."""
    T = 1.2
    v = Prop(sickvac(220, 0), x=480, y=1900, z=6); v.s.k = [(i * .12, 1.16 if i % 2 else .9) for i in range(24)]
    r = random.Random(8); A = [v]
    fs = [deed, mug, ducky, lambda cv, t: sock(cv, t, .6, False), bauble(RED)]
    for i in range(26):
        t0 = -.5 + i * .12; f = fs[1 + i % 4] if i != 6 else deed; a = r.uniform(-1, 1); q = Prop(f, x=0, y=0, s=r.uniform(.75, 1.1), z=2 + i % 3); q.hidden = [(-9, t0)]
        x1 = 480 + a * 560; q.x.k = [(t0, 480), (t0 + 1.2, x1)]; q.y.k = [(t0, 1740), (t0 + .5, r.uniform(680, 1050)), (t0 + 1.2, 2150)]; q.rot.k = [(t0, 0), (t0 + 1.2, a * 500)]; A.append(q)
    m = Human(MOM, 480, 1500, .92, seed=.3); m.z = 5; m.hidden = [(-9, T)]; m.at(-1, pose="cheer", expr="joy", talk=0); m.talks = [(T + .2, 9)]; m.s.k = [(0, .2), (T, .2), (T + .25, .95), (3, .95)]; m.y.k = [(0, 1800), (T, 1800), (T + .25, 1560), (T + .5, 1790), (T + .8, 1760), (9, 1780)]; m.rot.k = [(T, -40), (T + .3, 8), (T + .5, 0)]
    A += [m, pow_(T, 480, 1400, 2)]
    return Scene(2.7, bg=[(.6, rays((255, 110, 50), (255, 160, 80)))], actors=A, vig=10, cam=Cam((480, 1200, 1.0), (480, 1200, 1.07), shake=(0, 1.6, 10)),
                 items=[big("IT SPAT OUT EVERYTHING.", 0, 385, 170, until=T), big("...MOM?!", T, 350, 215, YELLOW), cap("MOM: \"so CLEAN in there!\"", T + .25, 560, 58, bg=WHITE)])


def s6():
    """He wins. Really."""
    T = 1.5
    k = Human(PYJAMA, 470, 1960, 1.08, seed=.4); k.z = 4; k.at(-1, pose="cheer", expr="joy"); k.y.k = [(i * .2, 1960 - (44 if i % 2 else 0)) for i in range(8)] + [(1.6, 1960), (9, 1960)]
    def hold(cv, a, b, t): pot(cv); cv.save(); cv.translate(a[0] + 30, a[1] - 60); cv.rotate(8 * math.sin(t * 8)); cv.scale(.85, .85); deed(cv, t); cv.restore()
    k.prop.set(-9, hold)
    c = Cat(170, 1950, .72, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="happy").at(T, expr="shock").at(T + .55, expr="stare"); c.look.k = [(0, (1, 0)), (9, (1, 0))]
    def noses(cv, t):
        if t > T + .5: peg(cv, c.x(t), c.y(t) - 225, .8)
    def conf(cv, t):
        r = random.Random(4)
        for i in range(44):
            x, y = r.uniform(-60, 1060), (r.uniform(0, 1500) + t * r.uniform(420, 760)) % 1500 + 560; cv.save(); cv.translate(x, y); cv.rotate(t * 300 + i * 40); cv.drawRect(skia.Rect(-14, -9, 14, 9), fillp((YELLOW, WHITE, (90, 220, 255), RED)[i % 4])); cv.restore()
    def fog(cv, t):
        u = smooth((t - T) / .6)
        for i in range(16): cv.drawCircle(-60 + i * 76 + 40 * math.sin(t * 2 + i), 1980 - 260 * u - 90 * math.sin(i * 1.7) * u + 20 * math.sin(t * 3 + i), 130, fillp(LIME, int(120 * u), blur=24))
    return Scene(2.9, bg=[(.8, hall((60, 120, 240), (110, 164, 255), (255, 150, 90), (220, 100, 60)))], actors=[Prop(conf, x=0, y=0, z=1), k, c, Prop(noses, x=0, y=0, z=6), Prop(fog, x=0, y=0, z=7)], vig=10, cam=Cam((480, 1190, 1.0), (480, 1200, 1.08)),
                 items=[big("HE ACTUALLY WON.", 0, 385, 215, until=T), big("BUT... THE SMELL.", T, 385, 210, LIME)])


def s7():
    """Loop: the frame-1 shot, but now Kenji has the house and everyone else is outside."""
    c = Cat(250, 1925, 1.0, seed=1.0); c.z = 4; c.at(-1, expr="stare"); c.look.k = [(0, (1, -.4)), (9, (1, -.4))]
    def on(cv, t): cv.save(); cv.translate(c.x(t), c.y(t)); pot(cv, -470, .92); cv.restore(); peg(cv, c.x(t), c.y(t) - 285, 1.0)
    k = Human(PYJAMA, 740, 1545, .56, seed=.4); k.z = 1; k.at(-1, pose="wave", expr="joy", talk=9)
    kd = k.render
    def inwin(cv, t): cv.save(); cv.clipRect(skia.Rect(548, 998, 932, 1342)); [cv.drawCircle(560 + i * 60, 1330 + 14 * math.sin(t * 3 + i), 60, fillp(LIME, 190)) for i in range(7)]; kd(cv, t); cv.restore()
    v = Prop(sickvac(170, 0), x=770, y=1755, z=4); v.rot.k = [(i * .3, 4 if i % 2 else -4) for i in range(18)]
    def puff(cv, t):
        for i in range(12): u = (t * .5 + i / 12) % 1; cv.drawCircle(560 + (i * 97) % 380 + 40 * math.sin(t * 2 + i), 1000 - 300 * u, 30 + 46 * u, fillp(LIME, int(150 * (1 - u))))
    return Scene(4.3, bg=[(.9, night("kenji"))], fg=[SN2], actors=[Prop(inwin, x=0, y=0, z=1), Prop(puff, x=0, y=0, z=2), c, Prop(on, x=0, y=0, z=4.5), v, Prop(fort, x=0, y=0, z=5)], vig=10, cam=Cam((500, 1210, 1.06), (470, 1200, 1.0)),
                 items=[big("NOBODY WANTS IT NOW.", 0, 345, 180), CS(["HOW OLD IS YOUR", "OLDEST SOCK?"], .9, 512, 56, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="triumph", bpm=226)
    m.cue("jingle_bells", s[1], s[1] + 1.3, style="sneaky", bpm=190)
    m.cue("god_rest_ye", s[1] + 1.5, s[2], style="jolly", bpm=210)
    m.cue("deck_the_halls", s[2], s[2] + 1.45, style="jolly", bpm=206)
    m.cue("deck_the_halls", s[2] + 1.75, s[3], style="tension", bpm=196, minor=True)
    m.cue("silent_night", s[3], s[3] + 1.15, style="musicbox", bpm=130, minor=True)
    m.cue("joy_to_the_world", s[3] + 1.2, s[4], style="triumph", bpm=190)
    m.cue("god_rest_ye", s[4], s[4] + 1.0, style="sneaky", bpm=200)
    m.cue("carol_of_the_bells", s[4] + 1.2, s[5], style="tension", bpm=230)
    m.cue("we_wish_you", s[5], s[6], style="triumph", bpm=224)
    m.cue("joy_to_the_world", s[6], s[6] + 1.5, style="triumph", bpm=206)
    m.cue("silent_night", s[6] + 1.6, s[7], style="sneaky", bpm=150, minor=True)
    m.cue("jingle_bells", s[7], end, style="jolly", bpm=220)
    for t in (.12, .67, 1.27, 1.82): m.sfx("thud", t, .7); m.sting(t, "ding", .3)
    hum(m, s[1] + .2, 1.1, .2); slurp(m, s[1] + 1.35, .8); m.sfx("pop", s[1] + 1.6, .6)
    for i in range(4): m.sfx("thud", s[2] + .2 * i + .05, .4)
    m.sting(s[2] + 1.5, "chime", .7); m.sting(s[2] + 1.75, "sad", .4)
    m.sfx("boom", s[3] + 1.2, .7); meow(m, s[3] + 1.5, .4); m.sfx("thud", s[3] + 2.1, .7)
    slurp(m, s[4] + .8, .8); m.sfx("scratch", s[4] + 1.15, .6); hum(m, s[4] + 1.3, 1.35, .35, 110)
    m.sfx("boom", s[5], .9)
    for i in range(16): m.sfx("pop", s[5] + i * .14, .3)
    m.sfx("slam", s[5] + 1.2, .6); m.sting(s[6], "fanfare", .6); m.sting(s[6] + 1.55, "sad", .5); meow(m, s[6] + 1.7, .4)
    hum(m, s[7] + .2, .7, .2, 100); m.sting(s[7] + .95, "question", .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep76", scenes, score, check="--check" in sys.argv)
