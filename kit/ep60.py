import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import Chick, rays, pow_, YELLOW, RED

# Part 60: THE CAT IS ROBBING MOM. FORMAT: Against the clock. A 60-second heist movie: Mochi and the chick crack Mom's
# gift vault while Kenji is the night guard. They get away with a $300 cat tower... and only keep the box. Mom knew.


# ---------------------------------------------------------------- timer + sets
def timer(a, b, dur):
    """LED countdown from a to b seconds over the scene."""
    def f(cv, t):
        n = max(0, int(round(a + (b - a) * min(1, t / dur))))
        hot = n <= 12 and int(t * 6) % 2
        draw(cv, rrect(315, 150, 615, 262, 20), (30, 16, 30), w=9)
        cv.drawPath(rrect(328, 162, 602, 250, 12), fillp((120, 10, 30) if hot else (52, 10, 26)))
        text(cv, f"{n // 60}:{n % 60:02d}", 465, 208, 84, (255, 240, 120) if hot else (255, 84, 84))
    return f


def vault(red=False):
    def f(cv, t):
        a, b = ((30, 150, 160), (14, 84, 112)) if not red else ((214, 50, 70), (120, 18, 52))
        sky(cv, a, b, 0, 1700)
        for i in range(-3, 10):
            for j in range(8):
                draw(cv, rrect(i * 200 + 8, j * 220 + 8, i * 200 + 192, j * 220 + 212, 14), shade(a, .92 - .05 * j), w=5)
                for dx, dy in ((30, 30), (170, 30), (30, 190), (170, 190)): cv.drawCircle(i * 200 + dx, j * 220 + dy, 6, fillp(WHITE, 90))
        string_lights(cv, t, [(-60, 560), (300, 610), (760, 600), (1140, 560)], sag=44, n_per=6)
        ground(cv, 1690, shade(b, 1.5), shade(b, .8))
    return f


def gift(cv, t, w=150, h=190, c=(255, 200, 50), r=(226, 44, 80), lid=True):
    draw(cv, rrect(-w, -h, w, 0, 10), c, w=9)
    cv.drawRect(skia.Rect(-w * .16, -h + 4, w * .16, -4), fillp(r))
    if lid:
        draw(cv, rrect(-w - 16, -h - 44, w + 16, -h + 8, 8), shade(c, 1.08), w=9); cv.drawRect(skia.Rect(-w * .16, -h - 40, w * .16, -h + 4), fillp(r))
        for sd in (-1, 1): draw(cv, blob([(0, -h - 44), (sd * 40, -h - 112), (sd * 104, -h - 104), (sd * 84, -h - 52)]), r, w=8)
        draw(cv, ell(0, -h - 54, 24, 22), shade(r, .85), w=7)


def pedestal(cv, t):
    draw(cv, rrect(-130, -10, 130, 320, 8), (236, 240, 250), w=9); draw(cv, rrect(-165, -34, 165, 12, 10), WHITE, w=9)


def lasers(ys, seed=0):
    def f(cv, t):
        for i, (y0, y1) in enumerate(ys):
            w = 8 * math.sin(t * 2 + i)
            p = poly([(-300, y0 + w), (1400, y1 - w)], close=False)
            cv.drawPath(p, strokep((255, 30, 70), 30, 70)); cv.drawPath(p, strokep((255, 60, 90), 12)); cv.drawPath(p, strokep((255, 220, 220), 4))
    return f


def office(cv, t):
    """Guard room: hot orange wall, monitors."""
    sky(cv, (255, 158, 64), (240, 108, 58), 0, 1700)
    for i in range(-3, 12): cv.drawRect(skia.Rect(i * 130, 0, i * 130 + 60, 1700), fillp((255, 180, 90), 110))
    string_lights(cv, t, [(-60, 590), (460, 640), (1140, 590)], sag=44, n_per=8)
    ground(cv, 1690, (130, 64, 90), (92, 42, 76))


def lounge(cv, t):
    """Berry-pink living room at dawn."""
    sky(cv, (236, 92, 140), (250, 140, 130), 0, 1650)
    for i in range(12):
        for j in range(9):
            x, y = -60 + i * 110 + (j % 2) * 55, 120 + j * 170
            cv.drawPath(poly([(x, y - 26), (x + 20, y), (x, y + 26), (x - 20, y)]), fillp((255, 196, 200), 110))
    string_lights(cv, t, [(-60, 590), (460, 640), (1140, 590)], sag=44, n_per=8)
    ground(cv, 1640, (96, 60, 130), (66, 40, 100))
    draw(cv, ell(500, 1800, 560, 120), (255, 222, 150), w=9)


# ---------------------------------------------------------------- props
def rope(a, dx=0):
    """Rope from the ceiling to an actor (drawn behind it)."""
    def f(cv, t):
        x, y = a.x(t), a.y(t)
        p = skia.Path(); p.moveTo(x + dx, -200); p.lineTo(x, y - 60)
        cv.drawPath(p, strokep(INK, 22)); cv.drawPath(p, strokep((240, 214, 150), 11))
    return Prop(f, x=0, y=0, z=2)


class Guard(Human):
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        navy = (46, 70, 160)
        draw(cv, blob([(-175, -120), (-190, -230), (0, -300), (190, -230), (175, -120)]), navy, w=8)
        draw(cv, rrect(-172, -150, 172, -104, 14), shade(navy, .7), w=7)
        draw(cv, blob([(-130, -106), (0, -122), (130, -106), (96, -66), (-96, -66)]), INK, w=5)
        draw(cv, ell(0, -198, 34, 38), (255, 210, 60), w=6)
        draw(cv, poly([((24 if i % 2 == 0 else 11) * math.sin(i * math.pi / 5), -198 - (24 if i % 2 == 0 else 11) * math.cos(i * math.pi / 5)) for i in range(10)]), WHITE, w=4)


def monitor(cv, t):
    """Big security monitor: the cat slides down a rope."""
    draw(cv, rrect(-270, -420, 270, 0, 22), (60, 56, 84), w=10); draw(cv, rrect(-40, 0, 40, 70, 4), (60, 56, 84), w=8)
    cv.save(); cv.clipPath(rrect(-240, -392, 240, -30, 12), doAntiAlias=True)
    cv.drawRect(skia.Rect(-240, -392, 240, -30), fillp((30, 110, 110)))
    y = -120 + 34 * math.sin(t * 3)
    cv.drawPath(poly([(40, -400), (40, y - 60)], close=False), strokep((240, 214, 150), 8))
    cv.save(); cv.translate(40, y); cv.scale(.44, .44); _mc.draw(cv, t); cv.restore()
    for j in range(14): cv.drawRect(skia.Rect(-240, -392 + j * 28 + (t * 40) % 28, 240, -388 + j * 28 + (t * 40) % 28), fillp(WHITE, 34))
    cv.restore(); text(cv, "CAM 1", -160, -350, 40, (255, 90, 90))


_mc = Cat(0, 0, 1, hat="santa"); _mc.expr = Steps("stare")


def cookies(cv, t):
    draw(cv, ell(0, 0, 130, 30), WHITE, w=8)
    for x, y in ((-60, -22), (10, -26), (70, -20), (-20, -54), (40, -56)):
        draw(cv, ell(x, y, 42, 24), (214, 150, 84), w=6)
        for a in (-14, 8): cv.drawCircle(x + a, y - 4, 6, fillp((90, 50, 40)))


def desk(cv, t):
    draw(cv, rrect(-700, 0, 900, 50, 8), (150, 84, 70), w=10); cv.drawRect(skia.Rect(-700, 54, 900, 700), fillp((116, 60, 62)))


def door(openat):
    def f(cv, t):
        k = smooth((t - openat) / .5)
        draw(cv, ell(0, 0, 345, 345), (120, 136, 160), w=14); draw(cv, ell(0, 0, 285, 285), (255, 226, 120), w=10)
        if k > 0: cv.drawCircle(0, 0, 280, fillp((255, 250, 200), int(160 * k), blur=30))
        cv.save(); cv.translate(-285, 0); cv.scale(max(.12, 1 - .9 * k), 1); cv.translate(285, 0)
        draw(cv, ell(0, 0, 292, 292), (190, 204, 224), w=12); draw(cv, ell(0, 0, 226, 226), (160, 176, 204), w=8)
        cv.save(); cv.rotate(-40 * math.sin(min(t, openat) * 5))
        for i in range(4):
            cv.rotate(90); cv.drawPath(poly([(40, 0), (150, 0)], close=False), strokep(INK, 40)); cv.drawPath(poly([(40, 0), (150, 0)], close=False), strokep((240, 90, 90), 24))
        draw(cv, ell(0, 0, 54, 54), (240, 90, 90), w=9); cv.restore()
        cv.save(); cv.translate(60, -190); cv.rotate(6)                           # sticky note
        draw(cv, rrect(-150, -80, 150, 90, 4), (255, 240, 120), w=7); text(cv, "CODE: 1234", 0, -32, 56, INK); text(cv, "(KENJI, SHHH)", 0, 38, 44, (200, 40, 60)); cv.restore()
        cv.restore()
    return f


def tower(cv, t):
    for y, w in ((0, 230), (-260, 170), (-500, 130)): draw(cv, rrect(-w, y - 40, w, y, 14), (120, 206, 200), w=9)
    for x, y0, y1 in ((-110, -40, -260), (100, -40, -260), (0, -300, -500)):
        draw(cv, rrect(x - 26, y1, x + 26, y0, 4), (240, 206, 150), w=8)
        for q in range(y1 + 20, y0, 26): cv.drawPath(poly([(x - 24, q), (x + 24, q + 8)], close=False), strokep((190, 144, 92), 5))
    cv.drawPath(poly([(110, -500), (110, -400)], close=False), strokep(INK, 6)); draw(cv, ell(110, -386, 24, 24), (240, 90, 130), w=6)
    draw(cv, rrect(-96, -190, 70, -120, 8), WHITE, w=7); text(cv, "$300", -13, -155, 54, (220, 40, 70))


def carton(front):
    def f(cv, t):
        w, h = 330, 250; c = (255, 200, 50)
        if not front:
            draw(cv, poly([(-w, -h), (w, -h), (w - 40, -h - 70), (-w + 40, -h - 70)]), (170, 116, 40), w=9)
        else:
            for sd in (-1, 1): draw(cv, poly([(sd * w, -h), (sd * (w + 100), -h + 70), (sd * (w + 90), -h + 110), (sd * w, -h + 60)]), shade(c, .86), w=8)
            draw(cv, rrect(-w, -h, w, 0, 8), c, w=10); cv.drawRect(skia.Rect(-44, -h + 5, 44, -5), fillp((226, 44, 80)))
    return f


# ---------------------------------------------------------------- scenes
class Roped(Cat):
    def draw(self, cv, t):
        super().draw(cv, t)
        draw(cv, rrect(-142, -152, 142, -112, 14), (232, 60, 80), w=7); draw(cv, rrect(-32, -164, 32, -100, 10), (255, 214, 70), w=7)


def dangling():
    c = Roped(x=640, y=1560, s=1.12, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare"); c.tailspeed = Track(2.2)
    c.y.k = [(0, 1500), (.5, 1570), (1.1, 1530), (1.7, 1580), (2.4, 1540), (3.2, 1580), (4, 1550)]; c.rot.k = [(0, -5), (.7, 5), (1.4, -5), (2.1, 5), (2.8, -5), (3.6, 4)]
    c.look.k = [(0, (-.8, .5)), (1.1, (-.8, .5)), (1.35, (0, 0))]
    ch = Chick(215, 1130, 1.35, z=6, seed=.5); ch.at(-1, talk=5)                     # hangs upside down, screaming
    ch.rot.k = [(i * .35, 180 + (16 if i % 2 else -16)) for i in range(12)]; ch.x.k = [(i * .35, 215 + (26 if i % 2 else -26)) for i in range(12)]
    def r2(cv, t):
        p = poly([(215, -200), (ch.x(t), 1136)], close=False); cv.drawPath(p, strokep(INK, 22)); cv.drawPath(p, strokep((240, 214, 150), 11))
    return c, ch, Prop(r2, x=0, y=0, z=2)


def s0():
    c, ch, r2 = dangling()
    g = Prop(gift, x=270, y=1690, s=.95, z=3); p = Prop(pedestal, x=270, y=1724, z=2)
    return Scene(2.4, bg=[(.85, vault())], actors=[c, ch, r2, rope(c), g, p, Prop(lasers([(1720, 1560), (1500, 1760)]), x=0, y=0, z=7)], fg=[timer(60, 54, 2.4)], vig=60,
                 cam=Cam((540, 1110, 1.06), (550, 1130, 1.0)),
                 items=[dict(big("THE CAT IS ROBBING MOM.", 0, 375, 130), pop=False), dict(cap("60 seconds until she wakes up.", 0, 505, 58), pop=False)])


def s1():
    c = Cat(x=300, y=1640, s=1.05, hat="santa", seed=1.0, acc=("glasses",)); c.z = 4; c.at(0, expr="smug"); c.x.k = [(0, -300), (.25, 250), (9, 235)]
    ch = Chick(650, 1640, 1.9, z=5); ch.x.k = [(0, 1500), (1.0, 1500), (1.25, 720), (9, 725)]; ch.at(1.2, expr="smug", talk=1.1)
    def bar(cv, t):                                                                  # dumbbell over the chick
        if t > 1.2:
            y = 1250 - 40 * abs(math.sin(t * 7)); cv.drawPath(poly([(580, y), (860, y)], close=False), strokep(INK, 24)); cv.drawPath(poly([(580, y), (860, y)], close=False), strokep((210, 220, 236), 12))
            for x in (580, 860): draw(cv, rrect(x - 34, y - 70, x + 34, y + 70, 14), (240, 80, 110), w=8)
            text(cv, "2 oz", 720, y - 70, 64, WHITE, stroke=12)
    return Scene(2.5, bg=[(.6, rays((122, 70, 210), (164, 110, 240)))], actors=[c, ch, Prop(bar, x=0, y=0, z=7)], fg=[timer(54, 48, 2.5)], vig=40, cam=Cam((500, 1100, 1.0), (500, 1130, 1.07)),
                 items=[big("THE BRAIN.", 0, 380, 180, until=1.15), big("THE MUSCLE.", 1.15, 380, 180, YELLOW), cap("(he lifts 2 ounces.)", 1.5, 540, 62, bg=WHITE)])


def s2():
    k = Guard(KENJI, x=270, y=1880, s=1.02, seed=.8); k.z = 3; k.at(0, pose="hold", expr="smile", talk=1.1).at(1.5, pose="shrug", expr="joy", talk=1.0)
    k.look.k = [(0, (.2, .8)), (.6, (.2, .8)), (.85, (1, -.1)), (1.5, (1, -.1)), (1.7, (0, 0))]
    m = Prop(monitor, x=700, y=1440, s=.92, z=4); d = Prop(desk, x=540, y=1500, z=5); ck = Prop(cookies, x=280, y=1496, z=6)
    return Scene(2.9, bg=[(.85, office)], actors=[k, m, d, ck], fg=[timer(48, 41, 2.9)], vig=50, cam=Cam((500, 1090, 1.0), (560, 1130, 1.12)),
                 items=[big("THE GUARD.", 0, 380, 180, until=1.45), cap("(paid in cookies.)", .4, 540, 62, until=1.45), cap("\"just a cat. on a rope.\"", 1.5, 390, 66, bg=WHITE), cap("\"NORMAL.\"", 2.05, 510, 80)])


def s3():
    """The cat pours itself under the lasers like a liquid."""
    class Liquid(Cat):
        def draw(self, cv, t):
            q = lerp(1, .24, smooth((t - .45) / .3) * (1 - smooth((t - 1.75) / .2)))
            cv.save(); cv.scale(1 + (1 - q) * .75, q); super().draw(cv, t); cv.restore()
    c = Liquid(x=180, y=1780, s=.86, hat="santa", seed=1.0); c.z = 5; c.at(0, expr="neutral").at(.45, expr="happy").at(1.9, expr="smug")
    c.x.k = [(0, 170), (.7, 200), (1.75, 760), (9, 770)]
    ch = Chick(60, 1800, 1.05, z=6); ch.x.k = [(0, 40), (.8, 60), (2.0, 420), (9, 440)]; ch.walks = [(.8, 2.0)]; ch.at(2.0, expr="happy")
    return Scene(2.5, bg=[(.85, vault())], actors=[c, ch, Prop(lasers([(1560, 1600), (1330, 1250), (1040, 1130), (800, 720)]), x=0, y=0, z=4)], fg=[timer(41, 33, 2.5)], vig=60, cam=Cam((520, 1180, 1.04), (560, 1230, 1.14)),
                 items=[big("LASERS?", 0, 380, 190, RED, until=.7), big("CATS ARE LIQUID.", .7, 380, 155)])


def s4():
    d = Prop(door(1.75), x=500, y=1150, s=1.1, z=1)
    c = Cat(x=760, y=1860, s=.82, hat="santa", seed=1.0, acc=("glasses",)); c.z = 5; c.at(0, expr="neutral").at(1.8, expr="happy"); c.look.k = [(0, (-.5, -1))]
    ch = Chick(280, 1850, 1.4, z=6); ch.at(0, expr="neutral").at(1.0, talk=.5).at(1.8, expr="happy", talk=.8)
    return Scene(2.6, bg=[(.85, vault())], actors=[d, c, ch], fg=[timer(33, 24, 2.6)], vig=60, cam=Cam((540, 1150, 1.0), (510, 1130, 1.1), shake=(1.75, 2.1, 12)),
                 items=[big("THE UNCRACKABLE VAULT.", 0, 380, 135, until=1.0), cap("(kenji's password help)", 1.0, 385, 66, until=1.8), big("WE'RE IN!", 1.8, 380, 190, YELLOW)])


def s5():
    T = 1.15
    k = Guard(KENJI, x=640, y=1860, s=1.08, seed=.8, flip=True); k.z = 3; k.x.k = [(0, 1400), (.35, 640), (9, 640)]; k.walks = [(0, .35)]; k.at(0, pose="point", expr="shout", talk=1.1).at(T + .1, pose="beg", expr="joy")
    ch = Chick(235, 1840, 1.5, z=6); ch.at(0, expr="neutral").at(T, talk=.7).at(T + .7, expr="happy")
    def siren(cv, t):
        if t < T: cv.drawRect(skia.Rect(0, 0, W, H), fillp((255, 30, 60), int(60 + 50 * math.sin(t * 20))))
    def hearts(cv, t):
        if t > T:
            for i in range(9):
                u = ((t - T) * .8 + i * .13) % 1; x = 70 + i * 105; y = 1400 - 720 * u; r = 26 + 8 * (i % 3)
                p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - 2 * r, y - r * .2, x - r, y - r * 1.5, x, y - r * .4); p.cubicTo(x + r, y - r * 1.5, x + 2 * r, y - r * .2, x, y + r)
                draw(cv, p, (255, 120, 160), w=6)
    return Scene(2.6, bg=[(.85, vault(True)), (1, hearts)], actors=[k, ch], fg=[siren, timer(24, 12, 2.6)], vig=50, cam=Cam((540, 1110, 1.0), (500, 1150, 1.08), shake=(.33, .7, 16)),
                 items=[big("\"FREEZE!!\"", .1, 380, 200, until=T), big("\"MAMA?\"", T, 380, 200, YELLOW), cap("guard: DEFEATED.", T + .5, 545, 70, bg=WHITE)])


def s6():
    T = 1.0
    g = Prop(lambda cv, t: gift(cv, t, 230, 300, lid=t < .45), x=470, y=1780, s=1.2, z=4)
    g.rot.k = [(0, -4), (.12, 4), (.24, -4), (.36, 4), (.45, 0)]
    tw = Prop(tower, x=470, y=1760, s=1.0, z=3); tw.hidden = [(-1, .45)]; tw.y.k = [(.45, 1800), (.75, 1500), (1.3, 1510), (9, 1510)]; tw.s.k = [(.45, .5), (.75, 1.0)]
    c = Cat(x=175, y=1880, s=.72, hat="santa", seed=1.0); c.z = 6; c.at(0, expr="neutral").at(.5, expr="shock").at(1.45, expr="stare"); c.look.k = [(0, (.6, -.8)), (1.4, (.6, -.8)), (1.6, (0, 0))]
    ch = Chick(795, 1870, 1.3, z=6); ch.at(.5, talk=.9)
    tw.x.k = [(1.95, 470), (2.3, 1500)]; tw.rot.k = [(1.95, 0), (2.3, 200)]
    return Scene(2.6, bg=[(.6, rays((20, 150, 130), (60, 196, 160)))], actors=[tw, g, c, ch, pow_(.45, 470, 1300, 1.3)], fg=[timer(12, 5, 2.6)], vig=40, cam=Cam((500, 1120, 1.0), (500, 1160, 1.06), shake=(.45, .8, 14)),
                 items=[big("A $300 CAT TOWER!", .5, 380, 150, YELLOW, until=1.5), cap("the cat: \"no.\"", 1.5, 390, 80, bg=WHITE)])


def s7():
    b = Prop(carton(False), x=400, y=1790, s=1.0, z=2); f = Prop(carton(True), x=400, y=1790, s=1.0, z=5)
    c = Cat(x=340, y=1720, s=.95, hat="santa", seed=1.0); c.z = 4; c.at(0, expr="happy").at(1.5, expr="shock").at(2.1, expr="smug"); c.look.k = [(0, (1, 0))]
    ch = Chick(590, 1585, 1.3, z=4, seed=.4); ch.at(0, expr="happy").at(1.5, talk=.5)
    m = Human(MOM, x=1400, y=1840, s=.98, seed=.4, flip=True); m.z = 6; m.x.k = [(1.2, 1400), (1.55, 830), (9, 830)]; m.walks = [(1.2, 1.55)]; m.at(0, pose="hips", expr="neutral", talk=0).at(1.6, talk=1.2)
    return Scene(3.0, bg=[(.85, lounge)], actors=[b, c, ch, f, m], fg=[timer(5, 0, 1.5)], vig=40, cam=Cam((480, 1140, 1.08), (540, 1140, 1.0)),
                 items=[big("HE KEPT THE BOX.", 0, 380, 160, until=1.5), cap("MOM: \"Every. Single. Year.\"", 1.55, 390, 64, bg=WHITE)])


def s8():
    c, ch, r2 = dangling()
    c.at(1.3, expr="smug")
    g = Prop(lambda cv, t: gift(cv, t, 150, 190, (110, 220, 140), (250, 250, 250)), x=270, y=1690, s=.95, z=3); p = Prop(pedestal, x=270, y=1724, z=2)
    return Scene(3.6, bg=[(.85, vault())], actors=[c, ch, r2, rope(c), g, p, Prop(lasers([(1720, 1560), (1500, 1760)]), x=0, y=0, z=7)], fg=[timer(60, 60, 3.6)], vig=60,
                 cam=Cam((540, 1110, 1.0), (540, 1110, 1.06)),
                 items=[big("NEXT: MORE BOXES.", 0, 375, 150), CS(["be honest. comment:", "GIFT or BOX?"], .6, 560, 70, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    from ep59 import chirp
    st = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, st[1], style="sneaky", bpm=192)
    m.cue("god_rest_ye", st[1], st[2], style="triumph", bpm=200)
    m.cue("jingle_bells", st[2], st[3], style="musicbox", bpm=150)
    m.cue("god_rest_ye", st[3], st[4], style="sneaky", bpm=196)
    m.cue("carol_of_the_bells", st[4], st[4] + 1.7, style="tension", bpm=200)
    m.cue("joy_to_the_world", st[4] + 1.8, st[5], style="triumph", bpm=196)
    m.cue("carol_of_the_bells", st[5], st[5] + 1.1, style="tension", bpm=216)
    m.cue("silent_night", st[5] + 1.15, st[6], style="musicbox", bpm=124)
    m.cue("we_wish_you", st[6] + .4, st[6] + 1.5, style="triumph", bpm=204)
    m.cue("deck_the_halls", st[7], st[7] + 1.45, style="jolly", bpm=200)
    m.cue("deck_the_halls", st[7] + 1.6, st[8], style="musicbox", bpm=120, minor=True)
    m.cue("carol_of_the_bells", st[8], end, style="sneaky", bpm=192)
    for t in np.arange(0, st[7] + 1.4, .5): m.sfx("scratch", float(t), .1)           # ticking
    for i in range(12): chirp(m, .05 + i * .19, .32, 2300 + 250 * (i % 3))
    m.sfx("slam", st[1] + .25, .7); m.sfx("slam", st[1] + 1.22, .8); m.sting(st[1] + 1.6, "ding", .5)
    m.sfx("pop", st[2] + 1.5, .6); m.sting(st[2] + 2.05, "ding", .6)
    m.sfx("pop", st[3] + .55, .8); m.sfx("pop", st[3] + 1.8, .8)
    for i in range(4): m.sfx("pop", st[4] + 1.05 + i * .14, .5)
    m.sfx("boom", st[4] + 1.78, .8); chirp(m, st[4] + 1.95, .5); chirp(m, st[4] + 2.15, .5, 2600)
    m.sfx("slam", st[5] + .35, 1.0); chirp(m, st[5] + 1.17, .7, 1900); chirp(m, st[5] + 1.4, .7, 1900); m.sting(st[5] + 1.7, "chime", .6)
    m.sfx("boom", st[6] + .45, .8); m.sting(st[6] + 1.5, "sad", .5); m.sfx("whoosh", st[6] + 1.98, .9); m.sfx("slam", st[6] + 2.4, .9)
    m.sting(st[7] + 1.5, "ding", .9); m.sfx("thud", st[7] + 1.55, .8)
    m.sting(st[8] + .6, "question", .5)
    for i in range(16): chirp(m, st[8] + .05 + i * .22, .2, 2300 + 250 * (i % 3))
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep60", scenes, score, check="--check" in sys.argv)
