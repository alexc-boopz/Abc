import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, santahat, YELLOW, RED

# Part 62: WILD KENJI. FORMAT: Interview / documentary, as a whispered nature documentary. HANA narrates the "broke human" who
# followed the gift-stealing pigeon to a tropical island. He loses to a crab, then the apex predator arrives: MOM, with one
# flip-flop. Mom wins; both species row home. The narrator is left behind and goes wild too (loop).

SAND, SAND2, LEAF = (255, 232, 170), (250, 200, 124), (34, 176, 96)
CRABC = (255, 92, 70)
POSES["row"] = ((215, -330), (60, -330))
POSES["throw"] = ((250, -720), (112, -300))
POSES["binoc"] = ((92, -575), (92, -575))


# ---------------------------------------------------------------- sets
def leafp(a, l, w):
    q = math.radians(a); c, s = math.cos(q), math.sin(q)
    return blob([(0, 0), (c * l * .5 - s * w, s * l * .5 + c * w), (c * l, s * l + l * .18), (c * l * .5 + s * w, s * l * .5 - c * w)])


def palm(x, y, s=1.0, lean=60, lights=True):
    def f(cv, t):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        p = skia.Path(); p.moveTo(0, 0); p.quadTo(-lean, -450, lean, -860); cv.drawPath(p, strokep(INK, 80)); cv.drawPath(p, strokep((196, 128, 78), 60))
        for i in range(8): cv.drawPath(poly([(-24 - lean * .3 + i * lean * .12, -90 - i * 95), (24 - lean * .3 + i * lean * .12, -100 - i * 95)], close=False), strokep((150, 92, 56), 7))
        cv.translate(lean, -860)
        for i, a in enumerate((-165, -125, -85, -45, -5, 30, 160)):
            draw(cv, leafp(a + 4 * math.sin(t * 2 + i), 400, 62), LEAF if i % 2 else (64, 204, 110), w=9)
        for cx, cy in ((-40, 30), (36, 44)): draw(cv, ell(cx, cy, 44, 44), (140, 84, 52), w=8)
        cv.restore()
        if lights: string_lights(cv, t, [(x - 46 * s, y - 120 * s), (x + 34 * s, y - 440 * s), (x + 30 * s, y - 760 * s)], sag=24, n_per=4)
    return f


def bush(x, y, s=1.0, c=LEAF):
    def f(cv, t):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        for i, a in enumerate((-170, -10, -145, -35, -118, -62, -90)):
            draw(cv, leafp(a + 3 * math.sin(t * 3 + i), 300, 58), shade(c, (.8, .8, .92, .92, 1.1, 1.1, 1.2)[i]), w=9)
        cv.restore()
    return f


def waves(cv, t, y0, y1, c, hi):
    cv.drawRect(skia.Rect(-600, y0, 1700, y1), fillp(c))
    for j in range(int((y1 - y0) / 52)):
        for i in range(8):
            x = -160 + i * 200 + 60 * math.sin(t * 1.5 + j) + j % 2 * 90
            cv.drawPath(poly([(x, y0 + 34 + j * 52), (x + 80, y0 + 34 + j * 52)], close=False), strokep(hi, 9))


def beach_far(cv, t):
    sky(cv, (0, 150, 255), (150, 236, 255), 0, 1250)
    glow(cv, 130, 640, 240, (255, 250, 190), 190); cv.drawCircle(130, 640, 92, fillp((255, 244, 150)))
    for x, y, s in ((560, 720, 1.0), (900, 860, .7), (240, 900, .6)):
        x = x + 14 * t
        for k, (dx, r) in enumerate(((-90, 46), (-25, 70), (55, 58), (110, 36))): cv.drawCircle(x + dx * s, y - (r * .4) * s, r * s, fillp(WHITE, 235))
    draw(cv, blob([(560, 1260), (660, 1110), (780, 1040), (900, 1130), (1060, 1180), (1200, 1260)]), (60, 170, 130), w=9)
    waves(cv, t, 1240, 1560, (0, 196, 204), (150, 246, 238))


def sand(cv, t):
    draw(cv, blob([(-500, 1540), (-100, 1500 + 8 * math.sin(t * 2)), (300, 1530), (700, 1496 + 8 * math.sin(t * 2 + 1)), (1200, 1530), (1700, 1540), (1700, 2500), (-500, 2500)]), SAND, outline=WHITE, w=22)
    ground(cv, 1640, SAND, SAND2)
    for i in range(16): cv.drawOval(skia.Rect(-120 + i * 90, 1690 + (i * 67) % 210, -90 + i * 90, 1700 + (i * 67) % 210), fillp((226, 176, 104)))


BEACH = [(.5, beach_far), (.9, sand), (.95, palm(960, 1650, .95, -70))]


def jungle(cv, t):
    """Deep teal jungle, huge leaves, magenta flowers."""
    sky(cv, (16, 128, 112), (8, 76, 92), 0, 1920)
    for i in range(6): cv.drawPath(poly([(-80 + i * 260, -100), (60 + i * 260, -100), (-260 + i * 260, 1700), (-460 + i * 260, 1700)]), fillp((190, 255, 170), 26))
    for i in range(8):
        x = -100 + i * 180; cv.drawRect(skia.Rect(x, 0, x + 46, 1700), fillp((10, 62, 74)))
    for i in range(7): bush(-60 + i * 200, 1640, 1.5, (20, 136, 96))(cv, t + i)
    for i, (x, y) in enumerate(((60, 1020), (980, 960), (930, 1380), (30, 1400), (520, 900))):
        for k in range(5):
            a = k * 2 * math.pi / 5 + .1 * math.sin(t * 2 + i); draw(cv, ell(x + 40 * math.cos(a), y + 40 * math.sin(a), 30, 30), (255, 90, 190), w=6)
        draw(cv, ell(x, y, 24, 24), YELLOW, w=6)
    string_lights(cv, t, [(-60, 620), (460, 680), (1140, 620)], sag=50, n_per=8)
    ground(cv, 1640, (96, 168, 72), (48, 110, 62))


def nightsea(cv, t):
    sky(cv, (40, 24, 110), (255, 110, 150), 0, 1300); stars(cv, t, 70, 6, 900); moon(cv, 800, 780, 84)
    waves(cv, t, 1270, 2300, (64, 60, 176), (150, 140, 246))
    draw(cv, blob([(-120, 1276), (40, 1180), (180, 1200), (300, 1276)]), (36, 30, 96), w=0)


# ---------------------------------------------------------------- actors and props
class Wild(Human):
    """Human gone feral: leaf crown and face paint."""
    def __init__(self, *a, **k): self.lens = k.pop("lens", False); self.hatk = k.pop("hatk", "leaf"); super().__init__(*a, **k)

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if self.hatk == "leaf":
            for sd in (-1, 1):
                for dy in (28, 56): cv.drawPath(poly([(sd * 78, dy), (sd * 134, dy - 8)], close=False), strokep((226, 50, 60), 13))
            for i, a in enumerate((-160, -20, -135, -45, -112, -68, -90)):
                cv.save(); cv.translate(0, -138); cv.scale(1, .9); draw(cv, leafp(a + 5 * math.sin(t * 8 + i), 215, 36), shade(LEAF, (.8, .8, 1, 1, 1.2, 1.2, 1.05)[i]), w=8); cv.restore()
            draw(cv, rrect(-150, -150, 150, -112, 18), (176, 112, 64), w=7)
        elif self.hatk == "safari":
            draw(cv, blob([(-128, -130), (-104, -250), (0, -284), (104, -250), (128, -130)]), (238, 206, 140), w=8)
            draw(cv, rrect(-126, -166, 126, -128, 6), (190, 70, 60), w=6); draw(cv, ell(0, -124, 226, 34), (238, 206, 140), w=8)
        elif self.hatk == "sun":
            draw(cv, blob([(-120, -140), (-90, -240), (0, -262), (90, -240), (120, -140)]), (255, 236, 150), w=8)
            draw(cv, rrect(-118, -176, 118, -138, 6), (255, 90, 150), w=6); draw(cv, ell(0, -134, 262, 40), (255, 236, 150), w=8)


def coconut(cv, t):
    draw(cv, ell(0, 0, 74, 74), (146, 88, 54), w=9)
    for x, y in ((-20, -18), (20, -18), (0, 16)): cv.drawCircle(x, y, 10, fillp(INK))


class Crab(Actor):
    """Tiny crab in a tiny Santa hat, about 200*s px tall."""
    def __init__(self, x, y, s, z=5): super().__init__(x, y, s); self.z = z; self.snap = []

    def draw(self, cv, t):
        sn = any(a <= t < b for a, b in self.snap); shadow(cv, 0, 0, 130)
        for sd in (-1, 1):
            for i in range(3):
                w = 14 * math.sin(t * 18 + i * 2 + sd); cv.drawPath(poly([(sd * 70, -60), (sd * (130 + i * 14), -80 + i * 16), (sd * (150 + i * 16) + w, 0)], close=False), strokep(INK, 20)); cv.drawPath(poly([(sd * 70, -60), (sd * (130 + i * 14), -80 + i * 16), (sd * (150 + i * 16) + w, 0)], close=False), strokep(CRABC, 10))
            tube(cv, (sd * 90, -80), (sd * 190, -90), (sd * 170, -170), 22, CRABC)
            o = 26 + 22 * abs(math.sin(t * (22 if sn else 6)))
            for q in (-1, 1):
                cv.save(); cv.translate(sd * 170, -170); cv.rotate(q * o); draw(cv, blob([(-20, 0), (-30 * (q < 0) - 6, -50), (0, -96), (24 * (q > 0) + 6, -50), (20, 0)]), CRABC, w=7); cv.restore()
        for sd in (-1, 1): cv.drawPath(poly([(sd * 34, -110), (sd * 36, -164)], close=False), strokep(INK, 12))
        draw(cv, ell(0, -74, 116, 66), CRABC, w=9)
        for sd in (-1, 1):
            draw(cv, ell(sd * 36, -176, 25, 27), WHITE, w=7); cv.drawCircle(sd * 36 - 5, -174, 11, fillp(INK)); cv.drawPath(poly([(sd * 10, -192), (sd * 58, -214)], close=False), strokep(INK, 9))
        cv.drawPath(poly([(-26, -56), (0, -66), (26, -56)], close=False), strokep(INK, 8)); santahat(cv, t, 0, -214, .42)


def flop(cv, t):
    draw(cv, blob([(-60, -130), (0, -160), (60, -130), (52, 0), (60, 110), (0, 160), (-60, 110), (-52, 0)]), (255, 80, 150), w=10)
    cv.drawPath(poly([(-48, 20), (0, -84), (48, 20)], close=False), strokep(INK, 30)); cv.drawPath(poly([(-48, 20), (0, -84), (48, 20)], close=False), strokep(YELLOW, 16))


def gift(cv, t, w, h, c, r=WHITE):
    draw(cv, rrect(-w, -h, w, 0, 10), c, w=9); cv.drawRect(skia.Rect(-w * .16, -h + 4, w * .16, -4), fillp(r))
    for sd in (-1, 1): draw(cv, ell(sd * w * .3, -h - 20, w * .3, 24), r, w=7)


def gifts(specs, z=3):
    return [Prop(lambda cv, t, a=a: gift(cv, t, *a), x=x, y=y, z=z) for x, y, a in specs]


PILE = [(210, 1850, (130, 250, (255, 80, 110))), (480, 1850, (135, 290, (110, 90, 240))), (760, 1850, (130, 240, (255, 160, 40))), (350, 1600, (110, 190, (40, 180, 220))), (610, 1565, (110, 200, (255, 120, 200)))]


def shades(cv, t):
    draw(cv, rrect(84, -262, 124, -226, 8), (20, 20, 30), w=5); cv.drawPath(poly([(40, -246), (90, -246)], close=False), strokep(INK, 8))


# ---------------------------------------------------------------- scenes
def hook(style, dur, hit=.0):
    """Feral close-up, a coconut bouncing off the head."""
    k = Wild(style, x=440, y=2000, s=1.22, seed=.9); k.z = 4
    k.at(-1, pose="cheer", expr="shout", talk=dur + 1); k.rot.k = [(0, -6), (.25, 5), (.5, -4), (.75, 4), (1.1, -3), (1.5, 3), (2, -3), (2.5, 3), (3, -3), (3.5, 2)]
    c = Prop(coconut, x=590, y=890, s=1.15, z=6); c.x.k = [(0, 590), (.5, 800), (1.0, 900)]; c.y.k = [(0, 905), (.25, 800), (.62, 1250), (.95, 1690)]; c.rot.k = [(0, 0), (1.0, 420)]
    spear = lambda cv, r, l, t: None
    return k, c, Prop(bush(60, 1960, 1.15), x=0, y=0, z=7), Prop(bush(900, 1990, 1.0, (64, 204, 110)), x=0, y=0, z=7)


def s0():
    p = pow_(-.1, 560, 960, .8)
    return Scene(2.2, bg=BEACH, actors=[*hook(KENJI, 2.2), p], vig=20, cam=Cam((470, 1120, 1.1), (500, 1140, 1.0), shake=(0, .4, 16)),
                 items=[dict(big("1 DAY WITHOUT WIFI.", 0, 375, 170), pop=False), dict(cap("he has gone WILD.", 0, 535, 72), pop=False)])


def s1():
    """The whispering narrator."""
    h = Wild(HANA, 560, 2010, 1.18, hatk="safari", seed=.3); h.z = 4; h.at(0, pose="binoc", expr="neutral", talk=1.1).at(1.2, pose="think", expr="smug", talk=1.1)
    h.y.k = [(0, 2300), (.22, 1990), (.32, 2010)]; h.look.k = [(0, (-1, 0)), (1.1, (-1, 0)), (1.4, (0, 0))]
    def bino(cv, r, l, t):
        if t < 1.2:
            for sd in (-1, 1): draw(cv, rrect(sd * 62 - 50, -630, sd * 62 + 50, -530, 16), (60, 66, 90), w=8); draw(cv, ell(sd * 62, -580, 36, 36), (150, 226, 255), w=7)
    h.prop.set(-1, bino)
    k = Wild(KENJI, 60, 1560, .42, seed=.9); k.z = 1; k.at(0, pose="cheer", expr="shout", walk=3); k.x.k = [(0, -60), (2.4, 330)]
    bs = [Prop(bush(x, 1930, 1.2, c), x=0, y=0, z=6) for x, c in ((240, LEAF), (600, (64, 204, 110)), (940, LEAF))]
    return Scene(2.4, bg=[(.85, jungle)], actors=[k, h, *bs], vig=50, cam=Cam((500, 1110, 1.0), (530, 1120, 1.07)),
                 items=[cap("\"shhh... the BROKE HUMAN.\"", .1, 390, 68, bg=WHITE, until=1.2), cap("\"he came to get his GIFTS.\"", 1.2, 390, 68, bg=WHITE)])


def s2():
    p = Pigeon(x=480, y=1375, s=1.45, seed=1.0); p.z = 5; sh = Prop(shades, x=480, y=1375, s=1.45, z=6)
    for q in (p, sh): q.y.k = [(i * .5, 1373 + (9 if i % 2 else 0)) for i in range(8)]
    return Scene(2.2, bg=BEACH, actors=[*gifts(PILE), p, sh], vig=20, cam=Cam((480, 1180, 1.16), (500, 1140, 1.0)),
                 items=[big("THE GIFT THIEF.", 0, 380, 170), cap("he stole the whole TOWN'S.", .7, 535, 64, bg=WHITE)])


def s3():
    """Camouflage: a bush with legs."""
    T = 1.5
    k = Human(KENJI, 120, 1850, .8, seed=.9); k.z = 4; k.x.k = [(0, 60), (.7, 260), (1.0, 260), (T, 430), (9, 430)]; k.walks = [(0, .7), (1.0, T)]; k.at(0, pose="hold", expr="smug").at(T, expr="shock", pose="panic")
    k.look.k = [(0, (1, 0))]
    def cover(cv, t):
        cv.save(); cv.translate(k.x(t), 1850)
        if t > T: cv.translate(-200 * (t - T) / .5, 60 * (t - T)); cv.rotate(-60 * min(1, (t - T) / .5))
        bush(0, -190, 1.12)(cv, t); bush(0, -300, .9, (64, 204, 110))(cv, t)
        cv.restore()
    p = Pigeon(x=800, y=1850, s=1.15, flip=True, seed=1.0); p.z = 3; p.expr.set(0, "neutral"); p.expr.set(.7, "angry"); p.flip.k = [(-99, False), (.72, True)]
    c = Prop(coconut, x=430, y=300, s=1.0, z=8); c.hidden = [(0, T - .3)]; c.y.k = [(T - .3, 700), (T, 1230), (T + .2, 1120), (T + .5, 1830)]; c.x.k = [(T, 440), (T + .5, 640)]; c.rot.k = [(T - .3, 0), (T + .5, 400)]
    return Scene(2.5, bg=BEACH, actors=[p, k, Prop(cover, x=0, y=0, z=5), c, pow_(T, 440, 1270, 1.0)], vig=20, cam=Cam((500, 1140, 1.0), (480, 1160, 1.08), shake=(T, T + .35, 18)),
                 items=[big("HIS CAMOUFLAGE:", 0, 380, 160, until=T), cap("\"flawless.\"", .6, 530, 72, bg=WHITE, until=T), big("*BONK*", T, 390, 230, YELLOW)])


def s4():
    """Kenji vs a very small crab."""
    k = Wild(KENJI, 320, 1960, 1.02, seed=.9); k.z = 3; k.at(0, pose="cheer", expr="shout", talk=1.3); k.look.k = [(0, (.9, .9))]; k.rot.k = [(0, -5), (.3, 5), (.6, -5), (.9, 5), (1.2, 0)]
    c = Crab(790, 1870, .62); c.snap = [(.2, 1.2)]
    return Scene(1.6, bg=[(.6, rays((255, 120, 40), (255, 168, 70)))], actors=[k, c], vig=30, cam=Cam((500, 1120, 1.0), (560, 1180, 1.1)),
                 items=[big("HE FIGHTS FOR FOOD.", 0, 380, 160), cap("(the food is 4 inches.)", .6, 530, 66, bg=WHITE)])


def s5():
    k = Wild(KENJI, 450, 2090, 1.3, seed=.9); k.z = 3; k.at(0, pose="panic", expr="shout", talk=2); k.rot.k = [(i * .16, 7 if i % 2 else -7) for i in range(14)]
    c = Crab(450, 0, .66, z=6)
    def on_nose(cv, t):
        a = math.radians(k.rot(t)); r = 560 * 1.3
        cv.save(); cv.translate(450 + r * math.sin(a), 2090 - r * math.cos(a) + 66); cv.rotate(k.rot(t) * 2.4); cv.scale(.72, .72); cv.translate(0, 190); c.draw(cv, t); cv.restore()
    return Scene(1.9, bg=[(.6, rays((232, 40, 96), (255, 92, 130)))], actors=[k, Prop(on_nose, x=0, y=0, z=6), pow_(0, 450, 1400, 1.4)], vig=40, cam=Cam((470, 1130, 1.0), (460, 1170, 1.1), shake=(0, 1.2, 14)),
                 items=[big("HE LOST TO A CRAB.", 0, 380, 165, YELLOW)])


def s6():
    """The jungle goes quiet. Glowing glasses, then MOM."""
    T = 1.35
    m = Wild(MOM, 480, 2010, 1.16, hatk="sun", seed=.4); m.z = 4; m.hidden = [(-1, T)]; m.at(0, pose="throw", expr="shout", talk=.1); m.prop.set(-1, lambda cv, r, l, t: (cv.save(), cv.translate(r[0], r[1] - 60), cv.rotate(14 + 10 * math.sin(t * 9)), cv.scale(.95, .95), flop(cv, t), cv.restore()))
    m.s.k = [(T, 1.0), (T + .15, 1.2), (T + .3, 1.16), (4, 1.2)]
    def dark(cv, t):
        if t < T:
            cv.drawRect(skia.Rect(-600, -600, 1700, 2600), fillp((4, 10, 34), int(225 * smooth(t / .25))))
            if t > .35:
                for sd in (-1, 1): glow(cv, 480 + sd * 72, 1330, 90, (255, 60, 60), 150); draw(cv, ell(480 + sd * 72, 1330, 58, 58 if t % .9 > .1 else 8), (255, 240, 230), w=12); cv.drawCircle(480 + sd * 72, 1334, 16, fillp((220, 20, 30)))
    c = Crab(150, 1860, .6, z=5); c.x.k = [(T + .35, 150), (T + .95, -320)]
    return Scene(2.9, bg=[(.85, jungle)], actors=[m, c, Prop(dark, x=0, y=0, z=8)], vig=50, cam=Cam((490, 1120, 1.0), (490, 1130, 1.07), shake=(T, T + .45, 24)),
                 items=[cap("then the island went quiet.", .15, 390, 68, bg=WHITE, until=T), big("THE APEX PREDATOR:", T, 370, 140), big("HIS MOM.", T + .35, 545, 210, YELLOW)])


def s7():
    """One flip-flop, two species."""
    A, B = .75, 1.1
    k = Wild(KENJI, 330, 1850, .82, seed=.9); k.z = 3; k.at(0, pose="panic", expr="shock", talk=.8); k.x.k = [(0, 60), (A, 320), (A + .4, 170)]; k.walks = [(0, A)]; k.rot.k = [(A, 0), (A + .35, 84)]; k.y.k = [(A, 1850), (A + .35, 1800)]
    p = Pigeon(x=700, y=1800, s=1.15, seed=1.0); p.z = 4; p.flap = [(0, B)]; p.x.k = [(0, 400), (B, 780), (B + .4, 470)]; p.y.k = [(0, 1500), (B, 1370), (B + .4, 1350)]; p.rot.k = [(B, 0), (B + .4, 178)]
    c = Cat(x=820, y=1890, s=.66, hat="santa", seed=1.0); c.z = 6; c.at(0, expr="stare").at(B + .2, expr="smug"); c.look.k = [(0, (-1, 0)), (9, (-1, 0))]
    f = Prop(flop, x=-200, y=1200, s=.95, z=7); f.x.k = [(.3, -220), (A, 250), (B, 760), (1.7, 1400)]; f.y.k = [(.3, 1080), (A, 1390), (B, 1250), (1.7, 900)]; f.rot.k = [(.3, 0), (1.7, 1500)]
    return Scene(2.3, bg=BEACH, actors=[k, p, f, c, pow_(A, 320, 1380, .9), pow_(B, 790, 1260, .9)], vig=20, cam=Cam((500, 1150, 1.0), (520, 1170, 1.07), shake=(A, B + .4, 20)),
                 items=[big("*SMACK*", A, 380, 190, YELLOW, until=B), big("*SMACK* *SMACK*", B, 380, 165, YELLOW), cap("one flip-flop. two species.", B + .25, 535, 66, bg=WHITE)])


def s8():
    """Captivity: both row."""
    def raft(cv, t):
        for i in range(7): draw(cv, rrect(-40 + i * 150, 1690, 104 + i * 150, 1760, 34), (190, 122, 74) if i % 2 else (212, 146, 90), w=9)
    bob = lambda a, y: setattr(a.y, "k", [(i * .45, y + (12 if i % 2 else -6)) for i in range(9)])
    m = Wild(MOM, 455, 1700, .86, hatk="sun", seed=.4); m.z = 3; m.at(0, pose="hips", expr="smug").at(1.1, pose="point", expr="smile", talk=1.2)
    k = Human(KENJI, 180, 1700, .72, seed=.9); k.z = 4; k.at(0, pose="row", expr="sad")
    def oar(cv, r, l, t): cv.save(); cv.translate(r[0], r[1]); cv.rotate(24 * math.sin(t * 6)); cv.drawPath(poly([(0, -170), (0, 420)], close=False), strokep(INK, 40)); cv.drawPath(poly([(0, -170), (0, 420)], close=False), strokep((240, 190, 110), 24)); draw(cv, rrect(-44, 330, 44, 500, 30), (240, 190, 110), w=9); cv.restore()
    k.prop.set(-1, oar)
    p = Pigeon(x=905, y=1700, s=.95, flip=True, seed=1.0); p.z = 5; p.expr.set(-1, "angry"); p.rot.k = [(i * .3, -8 if i % 2 else 8) for i in range(12)]
    def oar2(cv, t): cv.rotate(-20 + 24 * math.sin(t * 6 + 1)); cv.drawPath(poly([(0, -120), (0, 300)], close=False), strokep(INK, 36)); cv.drawPath(poly([(0, -120), (0, 300)], close=False), strokep((240, 190, 110), 20)); draw(cv, rrect(-38, 230, 38, 370, 26), (240, 190, 110), w=8)
    o = Prop(oar2, x=830, y=1560, z=6)
    g = gifts([(350, 1696, (72, 150, (255, 80, 110))), (690, 1696, (80, 130, (40, 180, 220)))], z=2)
    r = Prop(raft, x=0, y=0, z=2.5)
    c = Cat(x=690, y=1545, s=.42, hat="santa", seed=1.0); c.z = 4; c.at(0, expr="sleep").at(1.3, expr="smug")
    for a, y in ((m, 1700), (k, 1700), (p, 1700), (r, 0), (g[0], 1696), (g[1], 1696), (o, 1560), (c, 1545)): bob(a, y)
    w = Prop(lambda cv, t: waves(cv, t, 1775, 2400, (54, 50, 160), (150, 140, 246)), x=0, y=0, z=1)
    return Scene(2.4, bg=[(.5, nightsea)], actors=[w, r, *g, m, k, p, o, c], vig=40, cam=Cam((500, 1170, 1.08), (500, 1140, 1.0)),
                 items=[big("NOW THEY BOTH ROW.", 0, 380, 165), cap("MOM: \"faster, honey.\"", 1.0, 535, 68, bg=WHITE)])


def s9():
    """Loop: they forgot the narrator."""
    H2 = dict(HANA)
    return Scene(3.9, bg=BEACH, actors=[*hook(H2, 3.9), pow_(0, 560, 960, .8)], vig=20, cam=Cam((500, 1140, 1.0), (470, 1120, 1.1), shake=(0, .4, 16)),
                 items=[big("THEY FORGOT THE NARRATOR.", 0, 375, 125), CS(["NO WIFI. how long", "before YOU go wild?"], .9, 565, 68, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)

    def drum(t0, t1, step, g=.5):                                                      # jungle toms
        i = 0
        while t0 + i * step < t1 - .05:
            tt = np.arange(int(.22 * music.SR)) / music.SR; f = (150, 110, 190, 110, 150, 220)[i % 6] * (1 + .5 * np.exp(-tt * 40))
            m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.exp(-tt * 17) * .5, t0 + i * step, g * (1.2 if i % 3 == 0 else .7)); i += 1
    drum(0, st[1], .14, .7); drum(st[2], st[4], .17, .35); drum(st[4], st[6], .13, .6); drum(st[7], st[8], .12, .6); drum(st[9], end, .14, .7)
    m.cue("jingle_bells", 0, st[1], style="jolly", bpm=212)
    m.cue("silent_night", st[1], st[2], style="sneaky", bpm=150)
    m.cue("we_wish_you", st[2], st[3], style="triumph", bpm=184)
    m.cue("god_rest_ye", st[3], st[3] + 1.5, style="sneaky", bpm=184)
    m.cue("carol_of_the_bells", st[4], st[6], style="tension", bpm=220)
    m.cue("silent_night", st[6], st[6] + 1.2, style="musicbox", bpm=90, minor=True)
    m.cue("joy_to_the_world", st[6] + 1.35, st[7], style="triumph", bpm=160, minor=True)
    m.cue("deck_the_halls", st[7], st[8], style="jolly", bpm=214)
    m.cue("god_rest_ye", st[8], st[9], style="musicbox", bpm=150)
    m.cue("jingle_bells", st[9], end, style="jolly", bpm=212)
    m.sfx("thud", .0, 1.0); m.sfx("thud", .95, .5)
    m.bed("wind", st[1], st[2], .35); m.sfx("pop", st[1] + .1, .7)
    m.sting(st[2] + .7, "ding", .5)
    m.sfx("pop", st[3] + .7, .5); m.sfx("slam", st[3] + 1.5, 1.0); m.sting(st[3] + 1.65, "sad", .5)
    for i in range(5): m.sfx("pop", st[4] + .25 + i * .2, .6)
    m.sfx("slam", st[5], 1.0); m.sfx("scratch", st[5] + .3, .4); m.sfx("scratch", st[5] + .9, .4)
    m.bed("wind", st[6], st[6] + 1.35, .7); m.sfx("boom", st[6] + 1.35, 1.0); m.sfx("slam", st[6] + 1.7, .8)
    m.sfx("whoosh", st[7] + .4, 1.0); m.sfx("slam", st[7] + .75, 1.0); m.sfx("slam", st[7] + 1.1, 1.0); m.sfx("thud", st[7] + 1.5, .7)
    m.bed("rain", st[8], st[9], .2)
    for i in range(4): m.sfx("whoosh", st[8] + .2 + i * .52, .5)
    m.sting(st[8] + 1.0, "chime", .5)
    m.sfx("thud", st[9], 1.0); m.sting(st[9] + .9, "question", .6)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep62", scenes, score, check="--check" in sys.argv)
