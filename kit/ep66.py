import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, YELLOW, RED
from ep65 import lump, GOLD
from ep62 import gift

# Part 66: HE NAMED HIS COAL. FORMAT: Flashback (kid Kenji, age 6). Santa leaves him a lump of coal, he thinks it is a pet:
# Cole. Walks, show and tell, one terrible bath, and then Mom says Cole went to live "on a farm". 22 years later the coal
# delivery from Part 65 has a lump with googly eyes in it. Mochi pushes him off a shelf: he is a diamond. Kenji won't sell.

KID = dict(KENJI, top=(250, 210, 60), top_sh=(226, 170, 40), pants=(60, 130, 220), hood=False, shoes=(240, 70, 90))
SOOT = dict(KID, skin=(74, 70, 92), top=(64, 60, 82), top_sh=(48, 46, 66), hair=(30, 28, 44))
YMOM = dict(MOM, hair=(120, 60, 60), hair_hi=(170, 100, 90), top=(60, 180, 170), top_sh=(40, 140, 136))
TEACH = dict(GERALD, hair=(120, 76, 50), sash=False, top=(150, 90, 60), top_sh=(116, 66, 44), tie=(40, 150, 110))
KHANA = dict(HANA, top=(255, 140, 90), top_sh=(226, 104, 64))


class Kid(Human):
    """Same rig with a bigger head, a missing tooth and a plaster."""
    def _head(self, cv, t, e):
        cv.save(); cv.translate(0, -20); cv.scale(1.22, 1.22); super()._head(cv, t, e)
        cv.save(); cv.translate(96, 22); cv.rotate(-28); draw(cv, rrect(-30, -11, 30, 11, 8), (255, 170, 150), w=5); cv.restore()
        if e == "joy": draw(cv, rrect(-17, 78, -3, 92, 2), WHITE, w=3); draw(cv, rrect(5, 78, 19, 92, 2), WHITE, w=3)
        cv.restore()


# ---------------------------------------------------------------- Cole
def googly(cv, t, look=None, r=24):
    for sd in (-1, 1):
        a = t * 9 + sd; lx, ly = look or (.55 * math.sin(a), .5 + .4 * math.cos(a * 1.3))
        draw(cv, ell(sd * 25, -8, r, r), WHITE, w=6); cv.drawCircle(sd * 25 + lx * r * .5, -8 + ly * r * .5, r * .48, fillp(INK))


def cole(cv, t, look=None): lump(cv); googly(cv, t, look)


def gem(cv, t, look=None):
    glow(cv, 0, 0, 100, (150, 240, 255), 45)
    draw(cv, poly([(-76, -20), (-44, -62), (44, -62), (76, -20), (0, 74)]), (130, 226, 255), w=9)
    cv.drawPath(poly([(-76, -20), (-26, -20), (0, 74)]), fillp((190, 244, 255))); cv.drawPath(poly([(26, -20), (76, -20), (0, 74)]), fillp((90, 190, 240)))
    cv.drawPath(poly([(-44, -62), (-26, -20), (0, -62), (26, -20), (44, -62)], close=False), strokep(WHITE, 6)); draw(cv, poly([(-76, -20), (-44, -62), (44, -62), (76, -20), (0, 74)]), None, w=9)
    googly(cv, t, look)
    for i in range(5):
        a = i * 1.26 + t; q = max(0, math.sin(t * 5 + i * 2)) * 26; x, y = 125 * math.cos(a), 110 * math.sin(a)
        cv.drawPath(poly([(x, y - q), (x + q * .22, y - q * .22), (x + q, y), (x + q * .22, y + q * .22), (x, y + q), (x - q * .22, y + q * .22), (x - q, y), (x - q * .22, y - q * .22)]), fillp(WHITE))


def hold(f, s=1.9, dy=0):
    def g(cv, r, l, t):
        cv.save(); cv.translate((r[0] + l[0]) / 2, (r[1] + l[1]) / 2 + dy + 5 * math.sin(t * 9)); cv.rotate(6 * math.sin(t * 8)); cv.scale(s, s); f(cv, t); cv.restore()
        for h in (r, l): draw(cv, ell(h[0], h[1], 30, 30), KENJI["skin"], w=6)
    return g


POSES["hug"] = ((146, -285), (146, -285))
POSES["lift"] = ((96, -330), (96, -330))


def item(f, x, y, s=1.0, z=4): return Prop(f, x=x, y=y, s=s, z=z)


# ---------------------------------------------------------------- sets
def home(cv, t):
    """Mustard 1990s living room, brown TV, orange rug."""
    room(cv, t, wall=(246, 190, 70), floor=(196, 96, 60), y=1600, window=False)
    for j in range(5):
        for i in range(7): x, y = 20 + i * 170 + (j % 2) * 85, 720 + j * 200; cv.drawCircle(x, y, 46, fillp((255, 224, 140))); cv.drawCircle(x, y, 24, fillp((240, 130, 60)))
    xmas_tree(cv, t, 850, 1720, 1.5)
    draw(cv, rrect(-30, 1270, 210, 1500, 24), (130, 74, 50), w=10); draw(cv, rrect(-6, 1296, 150, 1472, 20), (110, 220, 220), w=8)
    for i in range(6): cv.drawRect(skia.Rect(-4, 1306 + (i * 30 + t * 90) % 160, 148, 1314 + (i * 30 + t * 90) % 160), fillp(WHITE, 90))
    draw(cv, rrect(-60, 1500, 240, 1640, 8), (160, 96, 64), w=9)
    string_lights(cv, t, [(-60, 640), (460, 700), (1140, 640)], sag=44, n_per=8)


def street(scroll):
    """Bright cyan snow day: bg slides left by scroll(t)."""
    def f(cv, t):
        sky(cv, (30, 170, 240), (200, 244, 255), 0, 1600); clouds(cv, t, 760, a=230, speed=30); o = scroll(t)
        for i in range(7):
            x = -200 + i * 360 - o; c = ((255, 110, 110), (255, 200, 80), (120, 110, 230))[i % 3]; h = 420 + (i * 97) % 130
            draw(cv, rrect(x, 1600 - h, x + 280, 1620, 6), c, w=9); draw(cv, poly([(x - 30, 1600 - h), (x + 140, 1440 - h), (x + 310, 1600 - h)]), WHITE, w=9)
            for q in (40, 170): draw(cv, rrect(x + q, 1650 - h, x + q + 74, 1740 - h, 6), (255, 244, 180), w=7)
        ground(cv, 1600, WHITE, (186, 220, 250))
        for i in range(12): x = -300 + i * 210 - o * 1.4; cv.drawOval(skia.Rect(x - 70, 1840, x + 70, 1864), fillp((190, 216, 245)))
    return f


def classroom(cv, t):
    room(cv, t, wall=(250, 150, 130), floor=(120, 190, 120), y=1600, window=False)
    draw(cv, rrect(30, 700, 900, 1230, 12), (170, 110, 70), w=10); draw(cv, rrect(56, 726, 874, 1204, 6), (30, 110, 90), w=6)
    text(cv, "SHOW & TELL", 465, 800, 104, (240, 255, 240))
    for i in range(9): x = -20 + i * 130; draw(cv, rrect(x, 1280, x + 96, 1380, 6), ((255, 230, 110), (120, 210, 240), (250, 240, 230))[i % 3], w=6); text(cv, "ABCDEFGHI"[i], x + 48, 1330, 70, INK)


def bathroom(cv, t):
    sky(cv, (255, 170, 200), (255, 200, 216), 0, 1700)
    for i in range(-1, 10):
        for j in range(5, 15): cv.drawPath(rrect(i * 124 + 4, j * 124 + 4, i * 124 + 118, j * 124 + 118, 10), fillp((255, 190 + 14 * ((i + j) % 2), 222)))
    ground(cv, 1700, (90, 190, 210), (60, 150, 180))


def yard(cv, t):
    """Orange dusk garden with a very suspicious barbecue."""
    sky(cv, (255, 110, 90), (255, 206, 120), 0, 1600); skyline(cv, t, 1500, 9, (200, 80, 110), (255, 236, 150))
    for i in range(-1, 10): draw(cv, poly([(i * 124, 1640), (i * 124, 1330), (i * 124 + 54, 1280), (i * 124 + 108, 1330), (i * 124 + 108, 1640)]), (150, 90, 170), w=8)
    ground(cv, 1620, (250, 244, 255), (230, 200, 230))


def grill(cv, t):
    for i in range(9):
        u = (t * .7 + i / 9) % 1; cv.drawCircle(60 * math.sin(i * 2 + t * 2) * u, -420 - 560 * u, 40 + 90 * u, fillp((90, 80, 110), int(210 * (1 - u)), blur=10))
    for i in range(6): h = 90 + 40 * math.sin(t * 14 + i * 2); x = -110 + i * 44; draw(cv, blob([(x - 26, -370), (x, -370 - h), (x + 26, -370)]), (255, 140 + 20 * (i % 3), 40), w=0)
    for sd in (-1, 1): cv.drawPath(poly([(sd * 60, -220), (sd * 130, 0)], close=False), strokep(INK, 22))
    draw(cv, blob([(-170, -370), (170, -370), (120, -210), (0, -170), (-120, -210)]), (210, 40, 50), w=10); draw(cv, rrect(-184, -384, 184, -352, 10), (190, 196, 210), w=8)
    for x in (-80, 0, 80): draw(cv, rrect(x - 30, -408, x + 30, -380, 14), (200, 90, 60), w=7)


def garage(cv, t):
    """Today: royal-blue night garage, a warm bulb, a mountain of coal."""
    sky(cv, (40, 60, 170), (90, 100, 220), 0, 1700)
    for j in range(12): cv.drawRect(skia.Rect(-200, 600 + j * 100, 1280, 606 + j * 100), fillp((30, 44, 130)))
    for j in range(2):
        draw(cv, rrect(560, 900 + j * 220, 1140, 926 + j * 220, 6), (190, 130, 80), w=8)
        for i in range(4): x = 590 + i * 110; draw(cv, rrect(x, 820 + j * 220 + (i % 2) * 20, x + 84, 900 + j * 220, 8), ((255, 120, 90), (90, 220, 190), (255, 214, 90))[(i + j) % 3], w=7)
    q = 20 * math.sin(t * 2); glow(cv, 300 + q, 790, 200, (255, 230, 140), 130); cv.drawPath(poly([(300, 400), (300 + q, 760)], close=False), strokep(INK, 8)); draw(cv, ell(300 + q, 790, 34, 40), (255, 244, 190), w=7)
    ground(cv, 1700, (90, 80, 130), (60, 50, 100))


def heap(y0, n=6, z=5, hole=None):
    def f(cv, t):
        for j in range(n):
            for i in range(12):
                x, y = -60 + i * 108 + (j % 2) * 52, y0 + abs(i - 8) * 24 + j * 78
                cv.save(); cv.translate(x, y); cv.rotate(i * 47 + j * 80); cv.scale(1.15, 1.15); lump(cv); cv.restore()
    return Prop(f, x=0, y=0, z=z)


# ---------------------------------------------------------------- scenes
def confetti(cv, t):
    """Torn wrapping paper flying out of the box."""
    for i in range(22):
        a = -math.pi * (.1 + .8 * ((i * .37) % 1)); v = 900 + 60 * (i % 7); u = t + .42; x, y = 440 + v * u * math.cos(a), 1560 + v * 1.15 * u * math.sin(a) + 620 * u * u
        cv.save(); cv.translate(x, y); cv.rotate(i * 50 + t * 300); draw(cv, poly([(-34, -20), (30, -30), (38, 18), (-26, 28)]), ((255, 80, 110), (60, 200, 190), WHITE, (110, 90, 240))[i % 4], w=6); cv.restore()


def s0():
    k = Kid(KID, 430, 1960, 1.12, seed=.9); k.z = 3; k.at(-1, pose="hug", expr="joy", talk=3.2); k.prop.set(-1, hold(cole, 2.3, 10))
    k.rot.k = [(i * .2, 4 if i % 2 else -4) for i in range(14)]; k.y.k = [(i * .2, 1960 - (34 if i % 2 else 0)) for i in range(14)]
    return Scene(2.2, bg=[(.9, home)], actors=[Prop(confetti, x=0, y=0, z=2), k], vig=20, cam=Cam((460, 1230, 1.12), (460, 1220, 1.0)),
                 items=[dict(big("SANTA GAVE HIM COAL.", 0, 385, 155), pop=False), cap("he thought it was a PET.", .85, 535, 70, bg=GOLD), dict(cap("AGE 6", 0, 1490, 62, bg=WHITE, x=170), pop=False)])


def s1():
    """Close-up of the good boy."""
    T = .9
    def big_cole(cv, t): cv.save(); cv.rotate(7 * math.sin(t * 7)); k = 1 + .05 * math.sin(t * 14); cv.scale(4.2 * k, 4.2 / k); cole(cv, t); cv.restore()
    def heart(cv, t):
        for i in range(7):
            u = (t * .8 + i / 7) % 1; x, y = 130 + i * 110 + 30 * math.sin(t * 3 + i), 1650 - 800 * u; cv.save(); cv.translate(x, y); cv.scale(1.1, 1.1)
            draw(cv, blob([(0, 40), (-46, -8), (-28, -40), (0, -18), (28, -40), (46, -8)]), WHITE, w=7, a=int(255 * min(1, 3 * (1 - u)))); cv.restore()
    p = item(big_cole, 460, 1240, 1, 3); p.y.k = [(0, 1240), (T, 1240), (T + .15, 1110), (T + .3, 1240), (T + .45, 1170), (T + .6, 1240)]
    return Scene(1.9, bg=[(.6, rays((255, 90, 120), (255, 140, 160)))], actors=[Prop(heart, x=0, y=0, z=1), p], vig=15, cam=Cam((460, 1180, 1.0), (460, 1190, 1.1)),
                 items=[big("MEET COLE.", 0, 385, 190), cap("he's a good BOY.", .6, 560, 78, bg=WHITE)])


def snowman(cv, t):
    for y, r in ((-120, 150), (-330, 115), (-510, 88)): draw(cv, ell(0, y, r, r), WHITE, w=9)
    for x, y in ((-30, -530), (30, -530), (0, -370), (0, -300), (0, -150)): cv.save(); cv.translate(x, y); cv.scale(.32, .32); lump(cv); cv.restore()
    draw(cv, poly([(0, -512), (-96, -494), (0, -486)]), (255, 140, 40), w=6); draw(cv, rrect(-92, -446, 92, -410, 18), (110, 90, 240), w=7)
    draw(cv, rrect(-96, -604, 96, -584, 6), INK); draw(cv, rrect(-62, -700, 62, -590, 8), (50, 46, 70), w=8)


def s2():
    T = 1.25
    sc = lambda t: 620 * min(t, T)
    k = Kid(KID, 300, 1830, .84, seed=.9); k.z = 4; k.at(0, pose="idle", expr="joy", walk=T).at(T, pose="panic", expr="shock", talk=1.2); k.look.k = [(0, (0, 0)), (T, (0, 0)), (T + .1, (.9, 0))]
    def leash(cv, t):
        b = 60 * abs(math.sin(t * 9)) if t < T else 0; x, y = 560, 1800 - b; a = (426, 1600) if t < T else (440, 1270)
        p = skia.Path(); p.moveTo(*a); p.quadTo(500, 1800, x - 50, y); cv.drawPath(p, strokep(INK, 20)); cv.drawPath(p, strokep(RED, 10))
        cv.save(); cv.translate(x, y); cv.rotate(14 * math.sin(t * 9) if t < T else 0); cv.scale(1.5, 1.5); cole(cv, t, None if t < T else (.9, -.6)); cv.restore()
    m = Prop(snowman, x=1500, y=1830, s=1.0, z=3); m.x.k = [(0, 1560), (.4, 1560), (T, 800), (9, 800)]
    return Scene(2.6, bg=[(1.0, street(sc)), (1.0, Snow(70, seed=3))], actors=[k, m, Prop(leash, x=0, y=0, z=5)], vig=15, cam=Cam((470, 1230, 1.0), (500, 1230, 1.07), shake=(T, T + .25, 12)),
                 items=[big("3 WALKS A DAY.", 0, 385, 175, until=T), big("DON'T LOOK, COLE!", T, 385, 165), cap("(those are his COUSINS.)", T + .35, 540, 66, bg=WHITE)])


def s3():
    T, U = 1.25, 2.0
    k = Kid(KID, 300, 1850, .8, seed=.9); k.z = 4; k.at(0, pose="point", expr="shout", talk=.8).at(.85, expr="intense").at(T, pose="cheer", expr="joy", talk=.8).at(U, pose="panic", expr="shock")
    g = Human(TEACH, 800, 1700, .78, seed=.3); g.z = 2; g.at(0, pose="hips", expr="neutral").at(U, expr="neutral", pose="facepalm", talk=.9); g.look.k = [(0, (-.8, .6)), (9, (-.8, .6))]
    def desk(cv, t):
        draw(cv, rrect(430, 1640, 760, 1672, 8), (236, 170, 96), w=9)
        for x in (456, 716): draw(cv, rrect(x, 1672, x + 22, 1880, 4), (200, 130, 70), w=7)
        cv.save(); cv.translate(590, 1576); cv.scale(1.25, 1.25); cole(cv, t, (0, 0) if t < U else (.8, -.7)); cv.restore()
    h = Kid(KHANA, 120, 2130, .5, seed=.2); h.z = 6; h.at(0, expr="neutral", pose="idle").at(T, pose="cheer", expr="joy", talk=1.5)
    return Scene(3.0, bg=[(.8, classroom)], actors=[g, Prop(desk, x=0, y=0, z=3), k], vig=15, cam=Cam((480, 1240, 1.0), (500, 1240, 1.06), shake=(T, T + .25, 8)),
                 items=[cap("\"he does TRICKS! Cole...\"", 0, 390, 70, bg=WHITE, until=.7), big("\"STAY.\"", .7, 390, 190, until=T), big("\"GOOD BOY!!\"", T, 390, 190), cap("\"...it's a ROCK.\"", U, 560, 78)])


def s4():
    k = Kid(SOOT, 400, 1868, .95, seed=.9); k.z = 2; k.at(-1, pose="cheer", expr="shock", talk=.1).at(.9, expr="joy", talk=1.2)
    def tub(cv, t):
        draw(cv, blob([(40, 1560), (780, 1560), (760, 1800), (650, 1880), (170, 1880), (60, 1800)]), WHITE, w=11)
        cv.drawOval(skia.Rect(60, 1526, 760, 1600), fillp((40, 38, 58))); cv.drawOval(skia.Rect(40, 1520, 780, 1606), strokep(INK, 10))
        for i in range(13):
            u = (t * .8 + i * .17) % 1; x = 90 + (i * 137) % 640; cv.drawCircle(x, 1560 - 420 * u, 20 + (i % 3) * 10, fillp((84, 80, 110), 220)); cv.drawCircle(x - 7, 1552 - 420 * u, 6, fillp(WHITE, 200))
        cv.save(); cv.translate(620, 1530 + 10 * math.sin(t * 5)); cv.scale(1.3, 1.3); cole(cv, t); cv.restore()
    m = Human(YMOM, 1240, 1900, .84, seed=.4); m.z = 1; m.x.k = [(.8, 1240), (1.0, 840), (9, 840)]; m.at(0, pose="panic", expr="shout").at(.95, talk=1.5); m.look.k = [(0, (-.8, .4)), (9, (-.8, .4))]
    return Scene(2.2, bg=[(.8, bathroom)], actors=[m, k, Prop(tub, x=0, y=0, z=4)], vig=15, cam=Cam((450, 1260, 1.06), (480, 1230, 1.0), shake=(1.0, 1.3, 14)),
                 items=[big("THE BATH WAS A MISTAKE.", 0, 385, 140), cap("\"that was a WHITE tub!\"", 1.0, 525, 70, bg=WHITE)])


def s5():
    T = 1.2
    k = Kid(KID, 250, 1870, .74, seed=.9); k.z = 4; k.at(0, pose="beg", expr="sad", talk=.9); k.look.k = [(0, (.8, -.3)), (9, (.8, -.3))]
    def lead(cv, t): p = skia.Path(); p.moveTo(250, 1560); p.quadTo(380, 1900, 440, 1850); cv.drawPath(p, strokep(INK, 20)); cv.drawPath(p, strokep(RED, 10))
    m = Human(YMOM, 590, 1800, .92, seed=.4); m.z = 3; m.at(0, pose="idle", expr="worried").at(T, pose="present", expr="joy", talk=1.2); m.look.k = [(0, (-.8, .2)), (T, (.9, 0)), (T + .4, (-.8, .2))]
    return Scene(2.9, bg=[(.8, yard)], actors=[Prop(grill, x=880, y=1840, s=.95, z=2), k, Prop(lead, x=0, y=0, z=5), m], vig=15, cam=Cam((470, 1230, 1.0), (520, 1240, 1.1)),
                 items=[big("\"MOM, WHERE'S COLE?\"", 0, 385, 150), cap("\"he's... on a FARM.\"", T, 530, 78, bg=WHITE)])


def s6():
    T = 1.35
    k = Human(KENJI, 330, 1850, .9, seed=.9); k.z = 3; k.at(0, pose="shrug", expr="sad").at(T, pose="cheer", expr="shock", talk=1.4); k.look.k = [(0, (0, 0)), (.9, (.9, .6)), (9, (.9, .6))]
    k.x.k = [(T + .3, 330), (T + .7, 450), (9, 450)]
    def eyes(cv, t):
        if t < .7: return
        pop = min(1, (t - .7) / .12); cv.save(); cv.translate(760, 1560 - (70 * smooth((t - T) / .2) if t > T else 0)); cv.scale(1.9, 1.9 * pop); cole(cv, t, (-.8, -.4)); cv.restore()
    return Scene(2.7, bg=[(.8, garage)], actors=[k, heap(1660), Prop(eyes, x=0, y=0, z=6), pow_(T, 760, 1500, .8)], vig=40, cam=Cam((470, 1230, 1.0), (560, 1300, 1.2), shake=(T, T + .25, 10)),
                 items=[big("TODAY, AGE 28.", 0, 385, 175, until=T), cap("Santa sent MORE coal.", .25, 535, 70, bg=WHITE, until=T), big("\"COLE?!\"", T, 400, 200)])


def s7():
    """Mochi does what Mochi does."""
    T = .95
    c = Cat(x=330, y=1410, s=.8, hat="santa", seed=1.0); c.z = 4; c.at(0, expr="stare").at(T + .2, expr="shock").at(T + 1.4, expr="smug"); c.look.k = [(0, (.9, .3)), (9, (.9, .6))]
    def shelf(cv, t):
        draw(cv, rrect(-60, 1406, 700, 1446, 8), (255, 190, 90), w=10)
        for x in (60, 560): draw(cv, poly([(x, 1446), (x + 70, 1446), (x, 1540)]), (226, 140, 60), w=8)
    def paw(cv, t):
        u = smooth((t - .45) / .25) * (1 - smooth((t - .85) / .2)); tube(cv, (410, 1320), (490, 1280), (460 + 90 * u, 1350), 44, (250, 238, 218)); draw(cv, ell(466 + 90 * u, 1350, 34, 30), WHITE, w=7)
    def fall(cv, t):
        if t < T + .28:
            x = 590 + 110 * smooth((t - .6) / .25); u = max(0, t - .8); cv.save(); cv.translate(x + 60 * u, 1350 + 2700 * u * u); cv.rotate(u * 500); cv.scale(1.4, 1.4); cole(cv, t, (.0, 1) if u else None); cv.restore()
        else:
            q = t - T - .28
            for i in range(10):
                a = -math.pi * (.05 + .9 * i / 9); x, y = 720 + 900 * q * math.cos(a), 1700 + 1000 * q * math.sin(a) + 1500 * q * q; cv.save(); cv.translate(x, y); cv.rotate(q * 600 + i * 40); cv.scale(.45, .45); lump(cv); cv.restore()
            k = ease_out_back(min(1, q / .25)); cv.save(); cv.translate(650, 1640 - 20 * math.sin(t * 4)); cv.scale(2.1 * k, 2.1 * k); gem(cv, t); cv.restore()
    return Scene(3.4, bg=[(.6, rays((110, 60, 220), (150, 100, 250)))], actors=[Prop(shelf, x=0, y=0, z=2), c, Prop(paw, x=0, y=0, z=5), Prop(fall, x=0, y=0, z=6), pow_(T + .28, 660, 1650, 1.5)], vig=20, cam=Cam((460, 1220, 1.0), (490, 1260, 1.08), shake=(T + .28, T + .6, 20)),
                 items=[big("THE CAT. NO.", 0, 385, 185, until=T + .28), big("HE'S A DIAMOND.", T + .28, 385, 180), cap("worth $2,000,000", T + 1.0, 545, 80, bg=GOLD)])


def s8():
    """Loop: same room, same hug, 22 years older."""
    k = Human(KENJI, 430, 1960, 1.12, seed=.9); k.z = 3; k.at(-1, pose="hug", expr="joy", talk=2.6).at(1.6, expr="intense").at(2.2, expr="joy", talk=2); k.prop.set(-1, hold(gem, 2.1, 10))
    k.rot.k = [(i * .2, 4 if i % 2 else -4) for i in range(22)]; k.y.k = [(i * .2, 1960 - (34 if i % 2 else 0)) for i in range(22)]
    c = Cat(x=705, y=2500, s=.56, hat="santa", seed=1.0); c.z = 5; c.y.k = [(.9, 2500), (1.15, 1750), (9, 1750)]; c.at(0, expr="smug")
    seat = Prop(lambda cv, t: gift(cv, t, 120, 230, (110, 90, 240)), x=705, y=2720, z=4); seat.y.k = [(a, b + 225) for a, b in c.y.k]
    def sign(cv, t):
        y = c.y(t); cv.save(); cv.translate(705, y - 50); cv.rotate(4 * math.sin(t * 5)); cv.scale(.84, .84); draw(cv, rrect(-124, -54, 124, 54, 10), (255, 250, 230), w=9); text(cv, "FOR SALE", 0, 2, 66, RED); cv.restore()
    return Scene(4.0, bg=[(.9, home)], actors=[Prop(confetti, x=0, y=0, z=2), k, seat, c, Prop(sign, x=0, y=0, z=6)], vig=20, cam=Cam((460, 1220, 1.0), (460, 1230, 1.12)),
                 items=[big("\"HE'S NOT FOR SALE!\"", 0, 385, 155), CS(["$2,000,000 or COLE?", "comment your pick"], 1.1, 570, 70, bg=GOLD)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, st[1], style="jolly", bpm=198)
    m.cue("silent_night", st[1], st[2], style="musicbox", bpm=150)
    m.cue("deck_the_halls", st[2], st[2] + 1.25, style="jolly", bpm=212)
    m.cue("carol_of_the_bells", st[2] + 1.25, st[3], style="tension", bpm=200)
    m.cue("jingle_bells", st[3], st[3] + 1.25, style="sneaky", bpm=176)
    m.cue("joy_to_the_world", st[3] + 1.25, st[3] + 2.0, style="triumph", bpm=200)
    m.cue("god_rest_ye", st[4], st[5], style="jolly", bpm=206)
    m.cue("silent_night", st[5], st[6] + 1.35, style="musicbox", bpm=104, minor=True)
    m.cue("joy_to_the_world", st[6] + 1.35, st[7], style="triumph", bpm=204)
    m.cue("carol_of_the_bells", st[7], st[7] + .9, style="sneaky", bpm=190)
    m.cue("joy_to_the_world", st[7] + 1.4, st[8], style="triumph", bpm=190)
    m.cue("we_wish_you", st[8], end, style="jolly", bpm=198)
    m.sfx("pop", .02, .9); m.sfx("scratch", .1, .35); m.sting(.85, "ding", .5)
    for q in (.9, 1.2): m.sfx("pop", st[1] + q, .5)
    for i in range(4): m.sfx("thud", st[2] + .17 + i * .349, .4)
    m.sting(st[2] + 1.27, "question", .6)
    m.sting(st[3] + 1.25, "fanfare", .6); m.sfx("scratch", st[3] + 2.0, .6); m.sting(st[3] + 2.1, "sad", .5)
    for i in range(6): m.sfx("pop", st[4] + .1 + i * .3, .35)
    m.sfx("slam", st[4] + 1.0, .8); m.bed("wind", st[5], st[6], .4); m.sting(st[5] + 1.6, "sad", .5)
    m.sfx("pop", st[6] + .7, .9); m.sfx("boom", st[6] + 1.35, .6); m.sting(st[6] + 1.4, "chime", .7)
    m.sfx("whoosh", st[7] + .85, .9); m.sfx("slam", st[7] + 1.23, 1.0); m.sfx("boom", st[7] + 1.23, .8); m.sting(st[7] + 1.3, "chime", .9); m.sting(st[7] + 1.95, "ding", .8)
    m.sfx("pop", st[8] + 1.1, .8); m.sting(st[8] + 1.2, "question", .5)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep66", scenes, score, check="--check" in sys.argv)
