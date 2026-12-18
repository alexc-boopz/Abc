import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, can, meow, YELLOW, RED
from ep62 import Crab
from ep69 import Bird
from ep70 import photo, PK, CAT_C

# Part 71: HIS CAT GOT EXPOSED. FORMAT: Classic (DAY cards). Kenji found the photo Mochi hugs at night and tells the
# whole town. T-shirts, a parade balloon, a press conference ("that photo is AI"). Then Hana unfolds the photo: the
# other half is a tuna. Kenji is crushed. At night Mochi tears off the TUNA half. The pigeon has a camera.

POSES["mega"] = ((330, -330), (250, -640)); POSES["present2"] = ((300, -420), (-60, -260)); POSES["limp"] = ((130, -190), (130, -190))
SN = Snow(90, seed=21)
COB, COB2 = (20, 96, 230), (120, 206, 255); PLUM = (96, 34, 110); MINT = (120, 236, 190); PINK = (255, 92, 150)
HC = Cat(0, 0, 1.0, hat="santa", seed=1.0); HC.at(-1, expr="sleep")


def fish(cv, x, y, s, t=0, eye=True):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    w = 10 * math.sin(t * 9)
    draw(cv, poly([(120, 0), (210, -80 + w), (186, 0), (210, 80 + w)]), (60, 110, 190), w=9)
    draw(cv, poly([(-20, -70), (40, -130), (70, -60)]), (60, 110, 190), w=9)
    draw(cv, blob([(-170, 6), (-100, -70), (20, -84), (140, -10), (140, 14), (20, 84), (-100, 74)]), (90, 150, 230), w=10)
    draw(cv, blob([(-150, 26), (-60, 34), (90, 22), (20, 74), (-90, 66)]), (226, 240, 255), w=0)
    cv.drawCircle(-104, -14, 22, fillp(WHITE)); cv.drawCircle(-104, -14, 22, strokep(INK, 6)); cv.drawCircle(-108, -12, 10, fillp(INK)); cv.drawPath(poly([(-160, 24), (-120, 34)], close=False), strokep(INK, 7)); cv.restore()


def heart(cv, x, y, r, c=RED, w=8):
    p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - 2 * r, y - r * .2, x - r, y - r * 1.5, x, y - r * .4); p.cubicTo(x + r, y - r * 1.5, x + 2 * r, y - r * .2, x, y + r); draw(cv, p, c, w=w)


def evidence(cv, t, x0, y0, x1, y1, bgc=PINK):
    """The picture everyone sees: Mochi asleep, hugging the photo."""
    cv.save(); cv.clipRect(skia.Rect(x0, y0, x1, y1)); w, h = x1 - x0, y1 - y0; cv.drawRect(skia.Rect(x0, y0, x1, y1), fillp(bgc))
    for i in range(6): heart(cv, x0 + w * (.1 + .16 * i), y0 + h * (.16 + .1 * (i % 2)), 18, WHITE, 0)
    k = h / 560; cv.translate((x0 + x1) / 2, y1 + 30 * k); cv.scale(k * .88, k * .88); HC.render(cv, t); cv.translate(60, -190); cv.rotate(-8); cv.scale(.9, .9); photo(cv, t); cv.restore()


# ---------------------------------------------------------------- sets
def square(kind=0):
    """Bright snowy town square with a giant billboard."""
    def f(cv, t):
        sky(cv, COB, COB2, 0, 1500)
        for i in range(4): x = (i * 360 + t * 26) % 1500 - 200; cv.drawOval(skia.Rect(x, 640 + 70 * (i % 2), x + 260, 720 + 70 * (i % 2)), fillp(WHITE, 190))
        for i, c in enumerate(((255, 150, 60), (255, 214, 70), (240, 90, 110), (110, 210, 170), (255, 150, 60))):
            x = -80 + i * 250; h = 300 + 80 * (i % 2); draw(cv, rrect(x, 1480 - h, x + 244, 1560, 4), c, w=9); draw(cv, poly([(x - 14, 1480 - h), (x + 122, 1380 - h), (x + 258, 1480 - h)]), WHITE, w=9)
            for q in (44, 140): draw(cv, rrect(x + q, 1530 - h, x + q + 56, 1600 - h, 5), (90, 60, 130), w=6)
        for x in (250, 710): draw(cv, rrect(x - 18, 1280, x + 18, 1580, 4), (90, 80, 120), w=8)
        draw(cv, rrect(110, 690, 850, 1290, 14), WHITE, w=12)
        if kind == 0: evidence(cv, t, 136, 716, 824, 1264)
        else: night_pic(cv, t, 136, 716, 824, 1264)
        for i in range(8):
            on = (i + int(t * 5)) % 2; draw(cv, ell(160 + i * 92, 690, 20, 20), YELLOW if on else (255, 250, 220), w=6)
        ground(cv, 1540, WHITE, (196, 218, 255)); SN(cv, t)
    return f


def night_pic(cv, t, x0, y0, x1, y1):
    """The pigeon's photo: Mochi caught with the torn half."""
    cv.save(); cv.clipRect(skia.Rect(x0, y0, x1, y1)); cv.drawRect(skia.Rect(x0, y0, x1, y1), fillp((50, 40, 110)))
    cv.save(); cv.translate(390, y1 + 40); cv.scale(1.0, 1.0); NC.render(cv, t); cv.restore()
    cv.save(); cv.translate(660, 1060); cv.rotate(10); cv.scale(1.05, 1.05); photo(cv, t); cv.restore()
    tube(cv, (480, 1250), (580, 1240), (610, 1140), 50, CAT_C); draw(cv, ell(612, 1130, 42, 38), WHITE, w=7)
    text(cv, "CAUGHT", 480, 766, 80, RED, stroke=14, scol=WHITE); cv.restore()


NC = Cat(0, 0, .92, hat="santa", seed=1.0); NC.at(-1, expr="shock")


def lane(cv, t):
    """Parade street: lemon sky, plum towers, confetti."""
    sky(cv, (255, 214, 60), (255, 244, 170), 0, 1500)
    for i in range(6): x = -60 + i * 210; h = 520 + 170 * ((i * 2) % 3); draw(cv, rrect(x, 1500 - h * .8, x + 190, 1560, 4), (PLUM, (140, 60, 150))[i % 2], w=8)
    for i in range(6):
        for j in range(4): draw(cv, rrect(-30 + i * 210, 1210 + j * 80, 20 + i * 210, 1256 + j * 80, 4), (255, 226, 120), w=5); draw(cv, rrect(60 + i * 210, 1210 + j * 80, 110 + i * 210, 1256 + j * 80, 4), (255, 226, 120), w=5)
    ground(cv, 1540, WHITE, (255, 226, 190))
    for i in range(40):
        y = 500 + ((i * 173) % 1100 + t * (200 + i % 5 * 50)) % 1300; cv.save(); cv.translate((i * 271) % 1080, y); cv.rotate(t * 200 + i * 40); cv.drawRect(skia.Rect(-13, -7, 13, 7), fillp((RED, COB, PINK, MINT)[i % 4])); cv.restore()


def press(cv, t):
    """Press room: emerald curtain, flashing cameras."""
    sky(cv, (10, 140, 110), (6, 96, 90), 0, 1800)
    for i in range(12): cv.drawPath(poly([(i * 100 - 20 + 8 * math.sin(t + i), 0), (i * 100 - 40, 1800)], close=False), strokep((20, 176, 136), 26))
    draw(cv, rrect(90, 840, 850, 1020, 18), WHITE, w=10); text(cv, "EMERGENCY PRESS", 470, 886, 72, INK); text(cv, "CONFERENCE", 470, 966, 72, RED)
    ground(cv, 1640, (180, 60, 80), (130, 36, 70))


def bedroom(cv, t):
    """Navy-violet bedroom with a moonlit window (the pigeon sits outside at the end)."""
    sky(cv, (44, 34, 112), (84, 60, 160), 0, 1600)
    for i in range(9): cv.drawPath(poly([(i * 130, 600), (i * 130, 1600)], close=False), strokep((66, 50, 140), 44))
    draw(cv, rrect(560, 700, 920, 1160, 20), WHITE, w=10); cv.save(); cv.clipPath(rrect(588, 728, 892, 1132, 8), doAntiAlias=True); sky(cv, (30, 60, 170), (110, 160, 240), 728, 1132); moon(cv, 660, 820, 46); SN(cv, t); cv.restore()
    cv.drawPath(poly([(588, 930), (892, 930)], close=False), strokep(WHITE, 12))
    draw(cv, rrect(100, 740, 420, 1020, 8), (255, 150, 60), w=9); text(cv, "GRIND", 260, 840, 92, WHITE, stroke=12); text(cv, "SET", 260, 940, 92, WHITE, stroke=12)
    ground(cv, 1560, (230, 120, 100), (180, 80, 90))


# ---------------------------------------------------------------- props
def shirt(txt="MY CAT", sub="LOVES ME", c=WHITE, cross=None):
    def f(cv, r, l, t):
        draw(cv, rrect(-140, -420, 140, -205, 18), c, w=8); text(cv, txt, 0, -362, 58, INK); text(cv, sub, 0, -296, 56, RED)
        if cross is not None and t > cross:
            cv.drawPath(poly([(-120, -294), (120, -298)], close=False), strokep(INK, 16)); text(cv, "TUNA", 0, -234, 62, COB, stroke=12, scol=WHITE)
    return f


def megaphone(cv, r, l, t):
    cv.save(); cv.translate(r[0], r[1] - 20); cv.rotate(-14 + 4 * math.sin(t * 16)); draw(cv, poly([(-60, -26), (110, -96), (110, 96), (-60, 26)]), RED, w=9); draw(cv, ell(110, 0, 28, 98), WHITE, w=9); draw(cv, rrect(-92, -30, -56, 30, 8), WHITE, w=8); cv.restore()
    draw(cv, ell(r[0], r[1], 30, 30), KENJI["skin"], w=6)


def flyer(cv, t):
    draw(cv, rrect(-80, -96, 80, 96, 6), WHITE, w=7); draw(cv, rrect(-64, -80, 64, 30, 4), PINK, w=0); heart(cv, 0, -26, 30, RED, 5); text(cv, "PROOF", 0, 62, 50, INK)


def mics(cv, t):
    for x, c, a in ((-190, RED, 16), (-70, YELLOW, 6), (60, (90, 170, 255), -6), (180, MINT, -16)):
        cv.save(); cv.translate(x, 0); cv.rotate(a); draw(cv, rrect(-12, -150, 12, 60, 6), (70, 60, 90), w=7); draw(cv, ell(0, -180, 40, 48), (130, 130, 150), w=8); draw(cv, rrect(-46, -132, 46, -92, 8), c, w=7); cv.restore()
    draw(cv, rrect(-330, 40, 330, 110, 12), (150, 90, 50), w=10); draw(cv, rrect(-290, 110, 290, 560, 8), (190, 120, 70), w=10)


def flashes(times):
    def f(cv, t):
        for i, a in enumerate(times):
            u = (t - a) / .16
            if 0 <= u < 1: x, y = ((90, 1750), (860, 1700), (470, 1820), (180, 1650))[i % 4]; glow(cv, x, y, 420 * (1 - u) + 60, (255, 255, 255), 230)
    return f


def snapcam(cv, t):
    draw(cv, rrect(-90, -56, 90, 60, 14), (60, 54, 80), w=8); draw(cv, rrect(-40, -82, 30, -54, 6), (60, 54, 80), w=8); draw(cv, ell(0, 4, 44, 44), (150, 210, 255), w=9); draw(cv, ell(62, -32, 12, 12), RED, w=4)


def tears(cv, t):
    for i in range(2):
        u = (t * .9 + i * .5) % 1
        for sd in (-1, 1): draw(cv, ell(400 + sd * 78, 1340 + 95 * u, 15, 22), (110, 200, 255), w=5)


# ---------------------------------------------------------------- scenes
def cast(c_expr):
    """Frame-1 framing: Kenji left shouting, Mochi right."""
    k = Human(KENJI, 235, 2030, .98, seed=.9); k.z = 7; k.at(-1, pose="mega", expr="joy", talk=9); k.rot.k = [(i * .22, 4 if i % 2 else -4) for i in range(24)]; k.prop.set(-1, megaphone)
    c = Cat(790, 1960, .95, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr=c_expr, talk=2); c.rot.k = [(i * .09, 3 if i % 2 else -3) for i in range(40)]
    return k, c


def rain(n=8, f=flyer, seed=2):
    out = []
    for i in range(n):
        q = Prop(f, x=(30, 985, 70, 930, 20, 1000, 60, 960)[i % 8], y=0, s=.8, z=7 if i % 3 == 0 else 2); y0 = 560 + (i * 211) % 900; q.y.k = [(0, y0), (3, y0 + 1100)]; q.rot.k = [(0, i * 37 % 50 - 25), (3, i * 37 % 50 + (200 if i % 2 else -200))]; out.append(q)
    return out


def s0():
    k, c = cast("shock")
    return Scene(2.2, bg=[(.85, square())], actors=[k, c] + rain(), vig=15, cam=Cam((480, 1150, 1.08), (490, 1130, 1.0), shake=(0, .35, 10)),
                 items=[dict(big("HIS CAT GOT EXPOSED.", 0, 385, 165), pop=False), dict(cap("(he HUGS a photo of him.)", 0, 535, 66, bg=WHITE), pop=False)])


def s1():
    """Day 1: shirts."""
    P = []
    for i, (st, x) in enumerate(((GERALD, 150), (MOM, 450), (HANA, 750))):
        h = Human(st, x, 1900, .8, seed=i * .4); h.z = 3; h.at(-1, pose="cheer", expr="joy", talk=2); h.prop.set(-1, shirt()); h.y.k = [(j * .2 + i * .07, 1900 - (46 if j % 2 else 0)) for j in range(16)]; P.append(h)
    c = Cat(450, 2010, .72, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare").at(1.2, expr="shock"); c.look.k = [(0, (-.9, -.5)), (.6, (.9, -.5)), (1.2, (0, 0))]
    return Scene(2.3, bg=[(.6, rays((255, 140, 30), (255, 176, 70)))], actors=P + [c], vig=15, cam=Cam((460, 1200, 1.0), (460, 1250, 1.1)),
                 items=[big("DAY 1: T-SHIRTS.", 0, 385, 185), cap("(the cat: dying inside.)", .9, 540, 68, bg=WHITE)])


def s2():
    """Day 2: a parade balloon. Mochi has a pin."""
    T = 1.75
    def balloon(cv, t):
        if t < T:
            x = lerp(760, 470, smooth(t / T)); y = 1010 + 24 * math.sin(t * 3)
            for q in (-170, 170): cv.drawPath(poly([(x + q, y + 180), (430 + q * .5, 1640)], close=False), strokep(INK, 6))
            draw(cv, ell(x, y, 330, 300), PINK, w=12); cv.save(); cv.clipPath(ell(x, y, 322, 292), doAntiAlias=True); cv.translate(x - 480, y - 990); evidence(cv, t, 150, 690, 810, 1290); cv.restore()
            cv.drawPath(ell(x, y, 330, 300), strokep(INK, 12)); cv.save(); cv.translate(x - 190, y - 170); cv.rotate(-40); cv.drawOval(skia.Rect(-60, -22, 60, 22), fillp(WHITE, 200)); cv.restore()
        else:
            u = t - T
            for i in range(16): a = i * .393; d = 900 * u; draw(cv, blob([(470 + math.cos(a) * d + p, 1010 + math.sin(a) * d + 900 * u * u + q) for p, q in ((-34, 0), (0, -26), (36, 6), (4, 30))]), PINK, w=7)
    k = Human(KENJI, 340, 1880, .72, seed=.9); k.z = 4; k.at(-1, pose="cheer", expr="joy", talk=T, walk=T).at(T, pose="panic", expr="shock"); k.prop.set(-1, shirt())
    cr = Crab(100, 1900, .7, z=6); cr.snap = [(0, 9)]; cr.x.k = [(0, 40), (2.8, 190)]
    c = Cat(790, 1930, .85, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare").at(T, expr="smug"); c.look.k = [(0, (-.6, -.9)), (T, (-.6, -.9)), (T + .2, (0, 0))]
    def pin(cv, t):
        e = smooth((t - T + .35) / .35); x, y = lerp(690, 600, e), lerp(1640, 1330, e)
        tube(cv, (735, 1800), (680, 1720), (x, y), 48, CAT_C); cv.drawPath(poly([(x, y), (x - 26, y - 120)], close=False), strokep(INK, 18)); cv.drawPath(poly([(x, y), (x - 26, y - 120)], close=False), strokep((220, 230, 245), 8)); draw(cv, ell(x, y, 40, 36), WHITE, w=7)
    return Scene(2.9, bg=[(.85, lane)], actors=[Prop(balloon, x=0, y=0, z=3), k, cr, c, Prop(pin, x=0, y=0, z=7), pow_(T, 470, 1010, 1.5)], vig=15, cam=Cam((480, 1180, 1.0), (470, 1190, 1.05), shake=(T, T + .3, 18)),
                 items=[big("DAY 2: A PARADE.", 0, 385, 185, until=T), big("*POP*", T, 385, 250, YELLOW)])


def s3():
    """Day 3: press conference."""
    T = 1.25
    c = Cat(470, 1760, 1.05, hat="santa", seed=1.0); c.acc = ("tie",); c.z = 3; c.at(-1, expr="stare", talk=T).at(T, expr="smug", talk=1.4)
    return Scene(2.8, bg=[(.85, press)], actors=[c, Prop(mics, x=470, y=1690, s=1.0, z=5), Prop(flashes((.1, .45, .8, 1.3, 1.6, 2.0, 2.4)), x=0, y=0, z=8)], vig=40, cam=Cam((470, 1180, 1.0), (470, 1260, 1.15)),
                 items=[big("\"I DENY EVERYTHING.\"", 0, 385, 165, until=T), big("\"THAT PHOTO IS A.I.\"", T, 385, 165, YELLOW)])


def s4():
    """Hana unfolds it."""
    T = 1.35
    def pic(cv, t):
        u = ease_out_back(min(1, max(0, (t - T) / .3))) if t > T else 0
        x = lerp(470, 280, min(1, u)); w = 190; cv.save(); cv.translate(0, 8 * math.sin(t * 4))
        if u > 0:
            cv.save(); cv.translate(x + w, 1120); cv.scale(max(.02, u), 1); draw(cv, rrect(0, -260, 2 * w, 260, 8), WHITE, w=11); draw(cv, rrect(8, -230, 2 * w - 30, 230, 4), (150, 235, 220), w=0); fish(cv, w - 14, 0, .84, t); cv.restore()
        draw(cv, rrect(x - w, 860, x + w, 1380, 8), WHITE, w=11); cv.save(); cv.clipRect(skia.Rect(x - w + 28, 890, x + w - 6, 1350)); cv.drawPaint(fillp((130, 206, 255))); cv.translate(x + 8, 1170); cv.scale(1.0, 1.0); PK._head(cv, .5, "joy"); cv.restore()
        if u > 0: cv.drawPath(poly([(x + w, 862), (x + w, 1378)], close=False), strokep((190, 190, 210), 7))
        cv.restore()
    h = Human(HANA, 250, 2060, .85, seed=.5); h.z = 5; h.at(-1, pose="point", expr="intense", talk=1.2).at(T, pose="panic", expr="shock")
    k = Human(KENJI, 700, 2060, .85, seed=.9); k.z = 4; k.at(-1, pose="idle", expr="smug").at(T, expr="joy").at(T + .6, pose="panic", expr="shock", talk=.8); k.prop.set(-1, shirt())
    return Scene(3.4, bg=[(.6, rays((130, 60, 230), (166, 100, 255)))], actors=[Prop(pic, x=0, y=0, z=2), h, k, pow_(T + .02, 470, 1120, 1.0)], vig=15, cam=Cam((470, 1200, 1.0), (470, 1200, 1.05), shake=(T, T + .25, 14)),
                 items=[big("HANA: \"it's... FOLDED.\"", 0, 385, 145, until=T), big("HE HUGGED THE TUNA.", T, 385, 165, YELLOW)])


def s5():
    """Crushed."""
    k = Human(KENJI, 400, 1900, 1.0, seed=.9); k.z = 4; k.at(-1, pose="limp", expr="sad", talk=1.6); k.prop.set(-1, shirt(cross=.55)); k.rot.k = [(0, 0), (2.4, 4)]
    def empty(cv, t):
        sky(cv, (90, 120, 170), (180, 200, 226), 0, 1500)
        for i, x in enumerate((60, 800, 960)): draw(cv, poly([(x, 1050 + 50 * (i % 2)), (x - 110, 1500), (x + 110, 1500)]), (96, 120, 160), w=0)
        ground(cv, 1500, (232, 240, 252), (190, 206, 232)); SN(cv, t)
    q = Prop(flyer, x=760, y=1850, s=.9, z=3); q.rot.k = [(0, 70), (1, 84), (2.4, 70)]
    return Scene(2.3, bg=[(.85, empty)], actors=[k, q, Prop(tears, x=0, y=0, z=8)], fg=[Snow(50, seed=3, near=True)], vig=80, cam=Cam((470, 1190, 1.0), (430, 1260, 1.14)),
                 items=[big("\"so... it wasn't ME.\"", 0, 385, 165)])


def s6():
    """Night. Mochi tears off the tuna."""
    T, U = 1.2, 2.75
    c = Cat(400, 1860, 1.15, hat="santa", seed=1.0); c.z = 4; c.at(-1, expr="stare").at(T + .5, expr="happy").at(U, expr="shock"); c.look.k = [(0, (-.9, 0)), (.4, (.9, 0)), (.8, (0, .6)), (U - .1, (0, .6)), (U, (.9, -.8))]
    def halves(cv, t):
        e = max(0, t - T); x = 400
        cv.save(); cv.translate(x - 120 + 120 * smooth(e / .5), 1690); cv.rotate(-5 * smooth(e / .4)); cv.scale(1.05, 1.05); photo(cv, t); cv.restore()
        if e < 1.2:
            cv.save(); cv.translate(x + 118 + 620 * e, 1690 - 520 * e + 1300 * e * e); cv.rotate(260 * e); draw(cv, rrect(-115, -136, 115, 136, 10), WHITE, w=9); draw(cv, rrect(-90, -110, 90, 110, 4), (150, 235, 220), w=0); fish(cv, -6, 0, .44, t); cv.restore()
        for sd in (-1, 1): draw(cv, ell(x + sd * (190 - 70 * smooth(e / .5)), 1730, 52, 46), WHITE, w=8)
    b = Bird(760, 1150, .5); b.z = 1; b.at(-1, hide=1 + U)
    cam_ = Prop(snapcam, x=690, y=1080, s=.75, z=2); cam_.at(-1, hide=1 + U)
    fl = Prop(lambda cv, t: glow(cv, 690, 1080, 900, (255, 255, 255), int(250 * max(0, 1 - (t - U - .12) / .4))) if U + .12 < t < U + .52 else None, x=0, y=0, z=9)
    return Scene(3.8, bg=[(.85, bedroom)], actors=[b, cam_, c, Prop(halves, x=0, y=0, z=6), fl], vig=60, cam=Cam((470, 1200, 1.0), (500, 1200, 1.08)),
                 items=[big("THAT NIGHT...", 0, 385, 170, until=T), big("*RIIIP*", T, 385, 220, until=T + .6), cap("(he kept the KENJI half.)", T + .6, 400, 74, bg=WHITE, until=U), big("*CLICK*", U, 385, 230, YELLOW)])


def s7():
    """Loop: a new billboard."""
    k, c = cast("shock"); k.x.k = [(0, 200)]
    b = Bird(480, 1900, .8); b.z = 8; b.at(-1, talk=2); b.flap = [(0, .5)]
    q = Prop(snapcam, x=480, y=1800, s=.8, z=9)
    def note(cv, t): cv.save(); cv.rotate(4 * math.sin(t * 5)); draw(cv, rrect(-170, -60, 170, 60, 10), YELLOW, w=9); text(cv, "40 BREADS", 0, 0, 74, INK); cv.restore()
    return Scene(3.9, bg=[(.85, square(1))], actors=[k, c, b, q, Prop(note, x=490, y=1610, s=.85, z=9)] + rain(6, seed=5), vig=15, cam=Cam((490, 1130, 1.0), (480, 1150, 1.08)),
                 items=[big("THE PIGEON SAW.", 0, 350, 180), CS(["it wants 40 breads.", "PAY or DENY?"], .9, 550, 68, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, s[1], style="jolly", bpm=206)
    m.cue("deck_the_halls", s[1], s[2], style="jolly", bpm=212)
    m.cue("we_wish_you", s[2], s[2] + 1.75, style="triumph", bpm=200)
    m.cue("god_rest_ye", s[3], s[4], style="sneaky", bpm=176)
    m.cue("carol_of_the_bells", s[4], s[4] + 1.35, style="tension", bpm=190)
    m.cue("carol_of_the_bells", s[4] + 1.6, s[5], style="triumph", bpm=200)
    m.cue("joy_to_the_world", s[5], s[6], style="musicbox", bpm=88, minor=True)
    m.cue("silent_night", s[6], s[6] + 2.7, style="musicbox", bpm=100)
    m.cue("joy_to_the_world", s[7], end, style="jolly", bpm=206)
    m.sting(.2, "fanfare", .5); meow(m, .9, .6)
    for i in range(5): m.sfx("pop", s[1] + .1 + i * .4, .4)
    m.sting(s[1] + .95, "sad", .5)
    m.sfx("boom", s[2] + 1.75, 1.0); m.sfx("pop", s[2] + 1.76, 1.0); meow(m, s[2] + 2.2, .5)
    for a in (.1, .45, .8, 1.3, 1.6, 2.0, 2.4): m.sfx("pop", s[3] + a, .35)
    m.sting(s[3] + 1.3, "ding", .6)
    m.sfx("slam", s[4] + 1.36, 1.0)
    m.bed("wind", s[5], s[6], .8); m.sfx("scratch", s[5] + .55, .6)
    m.sfx("scratch", s[6] + 1.2, 1.0); m.sting(s[6] + 1.85, "chime", .6); m.sfx("slam", s[6] + 2.87, .7)
    m.sting(s[7] + .1, "ding", .6); meow(m, s[7] + .5, .6); m.sting(s[7] + 1.0, "question", .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep71", scenes, score, check="--check" in sys.argv)
