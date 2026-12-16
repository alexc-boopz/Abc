import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big

# Part 59: A BABY STOLE MY HUMAN. The chick from Part 57 moves in and calls Kenji Mama. FORMAT: Mochi's POV.
# It takes the cat's bed, tuna and hat. The cat plans revenge... and opens a 3 AM cat school instead. The chick is gifted.
# Its second word is MEOW. Ending: the cat gains an apprentice, Kenji loses the tree.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
POSES["cradle"] = ((80, -385), (80, -385))


# ---------------------------------------------------------------- cast
def santahat(cv, t, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s); sw = 12 * math.sin(t * 3)
    draw(cv, blob([(-125, 20), (0, -35), (125, 20), (110, -10), (90 + sw, -120), (170 + sw, -160), (40, -75), (-110, -10)]), (215, 40, 50), w=8)
    draw(cv, ell(178 + sw, -160, 30, 30), WHITE, w=7); draw(cv, rrect(-145, -10, 145, 40, 25), WHITE, w=7); cv.restore()


class Chick(Actor):
    """Baby pigeon, about 150*s px tall, origin at the base."""
    def __init__(self, x, y, s, z=5, hat=False, seed=0.0):
        super().__init__(x, y, s); self.z = z; self.hat = Steps(hat); self.expr = Steps("neutral"); self.fat = Track(1.0); self.seed = seed

    def draw(self, cv, t):
        e = self.expr(t)[0]; b = 4 * math.sin((t + self.seed) * 4); f = self.fat(t)
        if self.walking(t) or self.talking(t): b = -12 * abs(math.sin(t * 14))
        for sd in (-1, 1):
            cv.drawPath(poly([(sd * 22, -16), (sd * 24, 0), (sd * 40, 2)], close=False), strokep((255, 140, 80), 9))
        flap = 26 * math.sin(t * 26) if self.talking(t) else 4 * math.sin(t * 3)
        for sd in (-1, 1):
            draw(cv, blob([(sd * 50 * f, -70 + b), (sd * (94 * f), -62 + b - flap), (sd * 58 * f, -30 + b)]), (246, 204, 92), w=7)
        draw(cv, ell(0, -10 - 56 * f + b, 68 * f, 62 * f), (255, 226, 120), w=8)
        cv.drawPath(ell(0, -10 - 34 * f + b, 40 * f, 30 * f), fillp((255, 243, 196)))
        o = -10 - 56 * f + b - 56 * (f - 1) * .5
        if not self.hat(t)[0]:
            for i in (-1, 0, 1): cv.drawPath(poly([(i * 8, -10 - 116 * f + b), (i * 20, -10 - 142 * f + b + 4 * math.sin(t * 4 + i))], close=False), strokep(INK, 8))
        shut = e == "sleep" or ((t + self.seed) % 2.7) < .12
        for sd in (-1, 1):
            if shut or e == "happy":
                p = skia.Path(); p.moveTo(sd * 27 - 14, o - 8); p.quadTo(sd * 27, o + (6 if e != "happy" else -24), sd * 27 + 14, o - 8); cv.drawPath(p, strokep(INK, 7))
            else:
                draw(cv, ell(sd * 27, o - 10, 15, 19), INK, w=0); cv.drawCircle(sd * 27 - 5, o - 17, 6, fillp(WHITE))
                if e == "smug":
                    cv.drawRect(skia.Rect(sd * 27 - 18, o - 32, sd * 27 + 18, o - 12), fillp((255, 226, 120)))
                    cv.drawPath(poly([(sd * 27 - 18, o - 12), (sd * 27 + 18, o - 12)], close=False), strokep(INK, 7))
            cv.drawPath(ell(sd * 47, o + 12, 12, 8), fillp((255, 150, 130), 190))
        op = 8 + 24 * abs(math.sin(t * 13 + 1.4)) if self.talking(t) else 0
        if op: draw(cv, ell(0, o + 14 + op * .4, 17, op * .7 + 5), (150, 40, 60), w=6)
        draw(cv, poly([(-19, o + 6), (19, o + 6), (0, o + 24 - op * .6)]), (255, 150, 70), w=6)
        if op: draw(cv, poly([(-15, o + 16 + op), (15, o + 16 + op), (0, o + 28 + op)]), (240, 130, 56), w=5)
        if self.hat(t)[0]: santahat(cv, t, 0, o - 48 * f, .56)


# ---------------------------------------------------------------- sets
SNW = Snow(60, seed=8)


def nursery(night=False):
    """Lemon wall, sky-blue panelling, big snowy window, paper-star garland."""
    def f(cv, t):
        a, b = ((255, 224, 128), (255, 206, 104)) if not night else ((58, 62, 130), (44, 46, 108))
        sky(cv, a, b, 0, 1650)
        for i in range(11):
            for j in range(8):
                cv.drawCircle(-40 + i * 120 + (j % 2) * 60, 180 + j * 130, 11, fillp(WHITE, 120 if not night else 40))
        p1 = (120, 190, 226) if not night else (36, 60, 110)
        cv.drawRect(skia.Rect(-600, 1230, 1700, 1650), fillp(p1))
        for i in range(-3, 14): draw(cv, rrect(i * 130, 1280, i * 130 + 96, 1600, 8), shade(p1, 1.1), w=0)
        draw(cv, rrect(-600, 1205, 1700, 1245, 4), WHITE if not night else (150, 160, 210), w=7)
        draw(cv, rrect(395, 660, 765, 1120, 16), WHITE if not night else (150, 160, 210), w=9)
        cv.save(); cv.clipPath(rrect(425, 690, 735, 1090, 8), doAntiAlias=True)
        sky(cv, (130, 206, 255) if not night else (14, 18, 60), (226, 244, 255) if not night else (60, 70, 150), 690, 1090)
        cv.drawPath(ell(480, 1120, 220, 110), fillp((240, 248, 255))); cv.drawPath(ell(720, 1130, 190, 130), fillp((214, 232, 255)))
        if night: moon(cv, 650, 780, 36)
        SNW(cv, t); cv.restore()
        for q in ([(580, 690), (580, 1090)], [(425, 885), (735, 885)]): cv.drawPath(poly(q, close=False), strokep(WHITE if not night else (150, 160, 210), 13))
        string_lights(cv, t, [(-60, 620), (300, 590), (760, 590), (1140, 620)], sag=46, n_per=6)
        ground(cv, 1650, (232, 130, 110) if not night else (86, 66, 130), (186, 84, 84) if not night else (48, 38, 92))
        draw(cv, ell(500, 1830, 560, 120), (255, 244, 224) if not night else (116, 110, 180), w=9)
        cv.drawPath(ell(500, 1826, 470, 88), strokep((120, 190, 226), 12))
    return f


def rays(a, b, cx=470, cy=1150):
    def f(cv, t):
        sky(cv, a, shade(a, .82), 0, 1920)
        for k in range(14):
            q = k * math.pi / 7 + t * .5
            cv.drawPath(poly([(cx, cy), (cx + 2000 * math.cos(q), cy + 2000 * math.sin(q)), (cx + 2000 * math.cos(q + .22), cy + 2000 * math.sin(q + .22))]), fillp(b, 130))
    return f


def pantry(cv, t):
    sky(cv, (40, 158, 132), (24, 118, 108), 0, 1920)
    for j in range(3):
        y = 760 + j * 260
        draw(cv, rrect(-600, y, 1700, y + 34, 4), (196, 130, 78), w=8)
        for i in range(9):
            x = 30 + i * 125 + (j % 2) * 30
            c = ((255, 180, 90), (240, 110, 110), (250, 240, 220))[(i + j) % 3]
            draw(cv, rrect(x - 40, y - 120 - 26 * ((i * 3 + j) % 3), x + 40, y - 4, 14), shade(c, .8), w=7)
            draw(cv, rrect(x - 44, y - 140 - 26 * ((i * 3 + j) % 3), x + 44, y - 112 - 26 * ((i * 3 + j) % 3), 8), (110, 76, 60), w=6)
    ground(cv, 1560, (250, 236, 206), (226, 190, 140))


# ---------------------------------------------------------------- props
def can(cv, t=0):
    draw(cv, rrect(-78, -84, 78, 0, 14), (70, 140, 226), w=8); draw(cv, ell(0, -84, 78, 22), (216, 222, 236), w=7)
    draw(cv, ell(-6, -40, 30, 17), WHITE, w=5); draw(cv, poly([(20, -40), (48, -58), (48, -22)]), WHITE, w=5); cv.drawCircle(-18, -44, 5, fillp(INK))


def bottle(cv, t):
    draw(cv, rrect(-38, -70, 38, 70, 18), (236, 246, 255), w=8); draw(cv, rrect(-38, -10, 38, 70, 18), WHITE, w=6)
    draw(cv, rrect(-42, -94, 42, -66, 8), (90, 180, 240), w=7); draw(cv, blob([(-24, -94), (-14, -134), (14, -134), (24, -94)]), (255, 190, 150), w=7)


def catbed(front):
    def f(cv, t):
        if not front:
            draw(cv, ell(0, -90, 300, 110), (150, 64, 110), w=10); draw(cv, ell(0, -84, 225, 72), (250, 210, 226), w=7)
        else:
            p = skia.Path(); p.moveTo(-300, -96); p.cubicTo(-310, 60, 310, 60, 300, -96); p.cubicTo(230, -10, -230, -10, -300, -96); p.close()
            draw(cv, p, (214, 96, 150), w=10); text(cv, "MOCHI", 0, -4, 66, WHITE, stroke=12)
    return f


def mug(cv, t):
    draw(cv, ell(62, -62, 36, 40), None, w=22); cv.drawPath(ell(62, -62, 36, 40), strokep((240, 90, 90), 12))
    draw(cv, rrect(-62, -130, 62, 0, 16), (240, 90, 90), w=8); text(cv, "BOSS", 0, -62, 44, WHITE, stroke=8)


def shards(x, y, t0):
    def f(cv, t):
        u = t - t0
        if 0 <= u < 1.2:
            r = random.Random(2)
            for i in range(14):
                a = -math.pi * r.random(); v = r.uniform(300, 900); px, py = x + v * u * math.cos(a), min(y + 20, y + v * u * math.sin(a) + 1500 * u * u)
                cv.save(); cv.translate(px, py); cv.rotate(u * r.uniform(-700, 700) if py < y + 20 else i * 40)
                draw(cv, poly([(-20, 12), (4, -22), (22, 10)]), (240, 90, 90), w=5); cv.restore()
    return Prop(f, x=0, y=0, z=8)


def board(cv, t):
    draw(cv, rrect(-250, -410, 250, 0, 12), (190, 126, 74), w=10); draw(cv, rrect(-224, -384, 224, -26, 6), (30, 84, 72), w=6)
    text(cv, "CAT SCHOOL", 0, -325, 54, YELLOW, path=ARCH)
    for i, s in enumerate(("1. PUSH", "2. NAP", "3. SCREAM")):
        if t > .35 + i * .3: text(cv, s, -180, -240 + i * 78, 58, WHITE, path=ARCH, align="l")


def pow_(t0, x, y, r=1.0):
    def f(cv, t):
        u = (t - t0) / .4
        if 0 <= u < 1:
            for i in range(12):
                a = i * math.pi / 6
                cv.drawPath(poly([(x + r * (110 + 160 * u) * math.cos(a), y + r * (110 + 160 * u) * math.sin(a)), (x + r * (190 + 240 * u) * math.cos(a), y + r * (190 + 240 * u) * math.sin(a))], close=False), strokep(WHITE, 16 * (1 - u) + 1))
    return Prop(f, x=0, y=0, z=9)


def tree(x, y, s, falls=None, d=-84):
    p = Prop(lambda cv, t: xmas_tree(cv, t, 0, 0, s), x=x, y=y, z=1)
    if falls is not None: p.rot.k = [(falls, 0), (falls + .12, -d * .06), (falls + .5, d), (falls + .6, d * .94), (falls + .7, d)]
    return p


# ---------------------------------------------------------------- scenes
def s0():
    k = Human(KENJI, x=300, y=1830, s=1.0, seed=.8); k.z = 4; k.at(-1, pose="panic", expr="shock", talk=3.2); k.look.k = [(0, (.2, -1))]
    k.x.k = [(i * .22, 300 + (16 if i % 2 else -16)) for i in range(12)]
    ch = Chick(300, 1032, 1.35, z=5, seed=.5); ch.at(-1, talk=4); ch.x.k = list(k.x.k); ch.y.k = [(i * .15, 1032 - (46 if i % 2 else 0)) for i in range(17)]
    c = Cat(x=770, y=1860, s=.84, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (-.8, -.8)), (1.0, (-.8, -.8)), (1.3, (0, 0))]
    fl = []
    for i, (x0, x1, a) in enumerate(((560, 1000, -.35), (120, -150, .1), (520, 900, .6), (150, -120, 1.1))):
        q = Prop(bottle, x=0, y=0, s=.9, z=7); q.x.k = [(a, x0), (a + .9, x1)]; q.y.k = [(a, 1330), (a + .4, 1010), (a + .9, 1400)]; q.rot.k = [(a, 0), (a + .9, 460)]; q.hidden = [(-1, a), (a + .9, 99)]; fl.append(q)
    return Scene(2.3, bg=[(.85, nursery())], actors=[k, ch, c] + fl, vig=40, cam=Cam((540, 1110, 1.06), (560, 1130, 1.0)),
                 items=[dict(big("A BABY STOLE MY HUMAN.", 0, 345, 140), pop=False), dict(cap("(I'm the cat.)", 0, 485, 64), pop=False)])


def s1():
    k = Human(KENJI, x=450, y=2130, s=1.5, seed=.6); k.z = 3; k.at(0, pose="cradle", expr="angry", talk=.8).at(1.15, expr="joy"); k.look.k = [(0, (0, .9))]
    ch = Chick(450, 1600, 1.75, z=6); ch.at(0, expr="neutral").at(.75, talk=.6).at(1.4, expr="happy")
    hd = Prop(lambda cv, t: [draw(cv, ell(sd * 100, 0, 56, 42), KENJI["skin"], w=8) for sd in (-1, 1)], x=450, y=1590, z=7)
    def hearts(cv, t):
        if t > 1.2:
            for i in range(9):
                u = ((t - 1.2) * .8 + i * .13) % 1; x = 70 + i * 100; y = 1350 - 620 * u; r = 24 + 8 * (i % 3)
                p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - 2 * r, y - r * .2, x - r, y - r * 1.5, x, y - r * .4); p.cubicTo(x + r, y - r * 1.5, x + 2 * r, y - r * .2, x, y + r)
                draw(cv, p, (255, 90, 130), w=6, a=255)
    return Scene(2.4, bg=[(.7, rays((120, 196, 255), (176, 222, 255))), (1, hearts)], actors=[k, ch, hd], vig=30, cam=Cam((480, 1080, 1.0), (455, 1150, 1.14)),
                 items=[cap("\"I am NOT your mama.\"", 0, 345, 68, bg=WHITE, until=.75), big("\"MAMA!\"", .75, 345, 200, YELLOW), cap("my human: gone.", 1.35, 515, 64)])


def s2():
    b = Prop(catbed(False), x=400, y=1740, s=1.25, z=2); f = Prop(catbed(True), x=400, y=1740, s=1.25, z=5)
    ch = Chick(400, 1640, .95, z=4); ch.at(0, expr="sleep"); ch.s.k = [(0, .95), (.6, 1.0), (1.2, .95), (1.8, 1.0), (2.4, .95)]
    c = Cat(x=1150, y=1800, s=.9, hat="santa", seed=1.0); c.z = 6; c.at(0, x=820, move=.7, walk=.7, expr="neutral").at(.8, expr="shock").at(1.5, expr="stare"); c.look.k = [(0, (-.9, .3))]
    def zz(cv, t):
        for i in range(3):
            u = (t * .7 + i / 3) % 1; text(cv, "z", 470 + 90 * u + i * 8, 1450 - 210 * u, 50 + 40 * u, WHITE, stroke=10)
    return Scene(2.1, bg=[(.85, nursery())], actors=[b, ch, f, c, Prop(zz, x=0, y=0, z=7)], vig=40, cam=Cam((540, 1140, 1.0), (500, 1230, 1.14)),
                 items=[big("HE TOOK MY BED.", 0, 345, 165), cap("he is 3 inches tall.", .8, 500, 64, bg=WHITE)])


def s3():
    ch = Chick(430, 1690, 1.45, z=5); ch.at(0, expr="neutral", talk=1.65).at(1.75, expr="happy")
    ch.fat.k = [(.2, 1.0)] + [(.3 + i * .14, 1.0 + .13 * (i + 1)) for i in range(9)] + [(9, 2.17)]
    cs = []
    for i in range(12):
        a = .08 + i * .12; sd = 1 if i % 2 else -1; x0 = 430 + sd * (330 + 60 * (i // 2 % 2)); y0 = 1740 - 86 * (i // 2 % 3)
        q = Prop(can, x=x0, y=y0, z=4 if i < 6 else 3); q.x.k = [(a, x0), (a + .24, 430)]; q.y.k = [(a, y0), (a + .12, 1270), (a + .24, 1560 - i * 12)]; q.s.k = [(a, 1), (a + .15, .9), (a + .24, .25)]
        q.rot.k = [(a, 0), (a + .24, 200 * sd)]; q.hidden = [(a + .24, 99)]; cs.append(q)
    c = Cat(x=850, y=1830, s=.78, hat="santa", seed=1.0); c.z = 7; c.at(0, expr="shock"); c.look.k = [(0, (-.9, -.2))]
    return Scene(2.4, bg=[(.85, pantry)], actors=[ch, c] + cs, vig=40, cam=Cam((520, 1130, 1.0), (490, 1200, 1.1), shake=(1.6, 1.9, 12)),
                 items=[big("HE ATE MY TUNA.", 0, 345, 165), big("ALL 12 CANS.", 1.1, 510, 130, YELLOW)])


def s4():
    k = Human(KENJI, x=215, y=1830, s=.95, seed=.8); k.z = 3; k.at(0, pose="phone", expr="joy", talk=2.2); k.look.k = [(0, (.9, .4))]
    def ph(cv, hr, hl, t): draw(cv, rrect(hr[0] - 6, hr[1] - 80, hr[0] + 44, hr[1] + 40, 10), (40, 44, 70), w=7)
    k.prop = Steps(ph)
    ch = Chick(640, 1700, 1.7, z=5, hat=True); ch.at(0, expr="happy"); ch.rot.k = [(0, -8), (.5, 8), (1.0, -8), (1.5, 8), (2.2, -8)]
    st = Prop(lambda cv, t: (draw(cv, rrect(-170, 0, 170, 300, 12), (214, 96, 150), w=9), draw(cv, rrect(-200, -26, 200, 24, 12), (250, 210, 226), w=9)), x=640, y=1726, z=4)
    c = Cat(x=905, y=1880, s=.72, seed=1.0); c.z = 6; c.at(0, expr="stare")
    def fl(cv, t):
        for a in (.35, .95, 1.5):
            if 0 <= t - a < .14: cv.drawRect(skia.Rect(0, 0, W, H), fillp(WHITE, int(190 * (1 - (t - a) / .14))))
    return Scene(2.1, bg=[(.85, nursery())], actors=[k, ch, st, c], fg=[fl], vig=40, cam=Cam((540, 1120, 1.0), (580, 1180, 1.1)),
                 items=[big("HE TOOK MY HAT.", 0, 345, 165), cap("photos of him: 900. me: 0.", .6, 500, 62, bg=WHITE)])


def s5():
    b = Prop(board, x=330, y=1440, s=1.15, z=2)
    c = Cat(x=800, y=1790, s=.95, seed=1.0, acc=("glasses",)); c.z = 4; c.at(0, expr="neutral", talk=1.7); c.look.k = [(0, (-.6, 0))]
    ch = Chick(340, 1790, 1.35, z=5, hat=True); ch.at(0, expr="neutral").at(1.4, expr="happy")
    glowp = Prop(lambda cv, t: cv.drawPath(poly([(430, 560), (560, 560), (1060, 1900), (-60, 1900)]), fillp((255, 236, 150), 46, blur=16)), x=0, y=0, z=1)
    return Scene(2.4, bg=[(.85, nursery(True))], actors=[b, c, ch, glowp], vig=110, cam=Cam((540, 1130, 1.0), (520, 1180, 1.08)),
                 items=[big("3 AM. I HAD A PLAN.", 0, 345, 145), cap("can't beat him? TRAIN him.", .6, 490, 62)])


def s6():
    T = 1.2
    tb = Prop(lambda cv, t: (draw(cv, rrect(-700, 0, 250, 46, 10), (214, 150, 94), w=10), draw(cv, rrect(130, 46, 190, 700, 8), (176, 112, 70), w=9)), x=470, y=1480, z=2)
    ch = Chick(250, 1482, 1.5, z=5, hat=True); ch.x.k = [(0, 250), (.35, 400), (.6, 400), (T, 535), (9, 535)]; ch.walks = [(0, .35), (.6, T)]; ch.at(0, expr="neutral").at(T + .25, expr="smug")
    g = Prop(mug, x=560, y=1480, s=1.15, z=4); g.x.k = [(.6, 560), (T, 705), (T + .35, 850)]; g.y.k = [(T, 1480), (T + .12, 1500), (T + .36, 1880)]; g.rot.k = [(T - .06, 0), (T + .36, 130)]; g.hidden = [(T + .36, 99)]
    c = Cat(x=180, y=1920, s=.8, seed=1.0, acc=("glasses",)); c.z = 7; c.at(0, expr="stare").at(T + .4, expr="shock"); c.look.k = [(0, (.9, -.8))]
    return Scene(2.3, bg=[(.7, nursery(True))], actors=[tb, ch, g, c, shards(850, 1850, T + .36), pow_(T + .36, 850, 1820, .7)], vig=90, cam=Cam((540, 1140, 1.0), (580, 1250, 1.12), shake=(T + .36, T + .65, 16)),
                 items=[big("LESSON 1: PUSH.", 0, 345, 160, until=T + .36), big("*CRASH*", T + .36, 345, 200, RED), cap("...he's GIFTED.", T + .6, 515, 66)])


def s7():
    k = Human(KENJI, x=450, y=2080, s=1.4, seed=.6); k.z = 2; k.at(0, pose="beg", expr="joy", talk=.8).at(1.05, pose="panic", expr="shock"); k.look.k = [(0, (.3, .9))]
    ch = Chick(300, 1880, 1.75, z=5, hat=True); ch.at(0, expr="neutral").at(.95, talk=.6).at(1.6, expr="smug")
    c = Cat(x=800, y=1900, s=.95, seed=1.0, acc=("glasses",)); c.z = 5; c.at(0, expr="neutral").at(1.2, expr="smug")
    return Scene(2.6, bg=[(.7, rays((255, 140, 110), (255, 178, 140)))], actors=[k, ch, c], vig=40, cam=Cam((500, 1090, 1.0), (520, 1150, 1.1), shake=(.95, 1.2, 12)),
                 items=[cap("\"Say it again! Say MAMA!\"", 0, 345, 66, bg=WHITE, until=.93), big("\"MEOW.\"", .95, 345, 220, YELLOW), cap("that's MY boy.", 1.6, 525, 70)])


def s8():
    T = .8
    k = Human(KENJI, x=300, y=1830, s=1.0, seed=.8); k.z = 4; k.at(-1, pose="panic", expr="shock", talk=3.6)
    k.x.k = [(i * .22, 300 + (16 if i % 2 else -16)) for i in range(5)]; k.rot.k = [(T + .4, 0), (T + .55, 0)]
    c = Cat(x=770, y=1860, s=.84, seed=1.0); c.z = 6; c.at(0, expr="smug")
    ch = Chick(770, 1500, 1.35, z=7, hat=True); ch.at(0, expr="smug").at(T + .5, expr="happy", talk=2.6); ch.y.k = [(0, 1468), (T + .5, 1468)] + [(T + .5 + i * .15, 1468 - (46 if i % 2 else 0)) for i in range(1, 18)]
    tr = tree(960, 1730, 1.6, falls=T, d=-64); tr.z = 5
    return Scene(3.9, bg=[(.85, nursery())], actors=[k, tr, c, ch, pow_(T + .5, 330, 1380)], vig=40, cam=Cam((540, 1110, 1.0), (540, 1110, 1.06), shake=(T + .48, T + .85, 22)),
                 items=[big("LESSON 2: THE TREE.", 0, 345, 145), CS(["he needs a NAME:", "TUNA or NUGGET?"], T + .75, 530, 66, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def chirp(m, t, g=.5, f0=2300):
    tt = np.arange(int(.11 * music.SR)) / music.SR
    f = f0 + 1500 * np.sin(np.pi * tt / .11)
    m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.sin(np.pi * tt / .11) * .35, t, g)


def meow(m, t, g=.7):
    d = .62; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d
    f = 620 + 420 * np.sin(np.pi * np.minimum(1, u * 1.25)) - 120 * u
    ph = 2 * np.pi * np.cumsum(f) / music.SR
    s = sum(np.sin(k * ph) * a for k, a in ((1, .6), (2, .5 * np.sin(np.pi * u)), (3, .34 * np.sin(np.pi * u)), (4, .14)))
    m._add(s * np.minimum(1, u * 10) * (1 - u) ** .7 * .4, t, g)


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, st[1], style="jolly", bpm=208)
    m.cue("silent_night", st[1] + .75, st[2], style="musicbox", bpm=120)
    m.cue("god_rest_ye", st[2], st[3], style="sneaky", bpm=176)
    m.cue("god_rest_ye", st[3], st[4], style="jolly", bpm=212)
    m.cue("jingle_bells", st[4], st[5], style="musicbox", bpm=168, minor=True)
    m.cue("carol_of_the_bells", st[5], st[6], style="sneaky", bpm=178)
    m.cue("carol_of_the_bells", st[6], st[6] + 1.5, style="tension", bpm=196)
    m.cue("we_wish_you", st[6] + 1.7, st[7] + .9, style="sneaky", bpm=190)
    m.cue("we_wish_you", st[7] + 1.55, st[8], style="triumph", bpm=196)
    m.cue("deck_the_halls", st[8], end, style="jolly", bpm=208)
    for i in range(13): chirp(m, .02 + i * .17, .42, 2200 + 300 * (i % 3))
    for a in (.78, 1.0): chirp(m, st[1] + a, .6, 1900)
    m.sting(st[1] + 1.3, "chime", .7)
    m.sting(st[2] + .85, "sad", .5)
    for i in range(12): m.sfx("pop", st[3] + .3 + i * .12, .55)
    m.sfx("thud", st[3] + 1.65, .9)
    for a in (.35, .95, 1.5): m.sfx("scratch", st[4] + a, .22)
    for i in range(3): m.sfx("pop", st[5] + .35 + i * .3, .5)
    m.sfx("slam", st[6] + 1.56, 1.1); m.sting(st[6] + 1.85, "ding", .7)
    meow(m, st[7] + .95, 1.0)
    m.sfx("whoosh", st[8] + .95, .9); m.sfx("boom", st[8] + 1.28, 1.0); m.sting(st[8] + 1.6, "question", .5)
    for i in range(12): chirp(m, st[8] + 1.35 + i * .2, .3, 2200 + 300 * (i % 3))
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep59", scenes, score, check="--check" in sys.argv)
