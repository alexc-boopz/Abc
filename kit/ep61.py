import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, YELLOW, RED

# Part 61: HE FAKED BEING A PIGEON. FORMAT: Pigeon rivalry. Mom now hires ONLY pigeons to guard the gifts, so Kenji shows up in
# a pigeon suit. He passes the interview, fails at flying, and then learns that every "pigeon" on staff is a human (or a cat)
# in a suit. The one real pigeon is on a beach, with all the gifts. Nobody wins but the pigeon. Next job: CATS ONLY.

ORANGE = (255, 140, 100)
PLUMA = dict(top=GREY, top_sh=GREY_SH, pants=ORANGE, shoes=(255, 120, 80), sole=(214, 84, 60), hood=False, tie=None, sash=False, pearls=False)
BLUE, CREAM = (38, 84, 200), (255, 240, 214)


POSES["flap"] = ((285, -400), (285, -400))


# ---------------------------------------------------------------- the suit
def goggles(cv, t, y, r=46, dx=92):
    for sd in (-1, 1):
        draw(cv, ell(sd * dx, y, r, r), (255, 170, 60), w=8)
        a = t * 7 + sd
        draw(cv, ell(sd * dx + 13 * math.cos(a), y + 13 * math.sin(a), r * .42, r * .42), INK, w=0)


def beak(cv, y, k=1.0):
    draw(cv, blob([(-62 * k, y - 16 * k), (0, y - 36 * k), (62 * k, y - 16 * k), (14 * k, y + 52 * k), (-14 * k, y + 52 * k)]), (250, 205, 70), w=8)
    cv.drawPath(poly([(-40 * k, y + 6 * k), (40 * k, y + 6 * k)], close=False), strokep(INK, 6))


def fullhead(cv, t):
    """Closed mascot head, centred on the wearer's head."""
    draw(cv, blob([(-205, 120), (-225, -40), (-150, -215), (0, -270), (150, -215), (225, -40), (205, 120), (0, 178)]), GREY, w=9)
    cv.drawPath(blob([(150, -190), (214, -30), (190, 110), (120, 130), (150, -20)]), fillp(GREY_SH, 150))
    for i in (-1, 0, 1): cv.drawPath(poly([(i * 12, -262), (i * 40, -318 + 5 * math.sin(t * 6 + i))], close=False), strokep(INK, 12))
    goggles(cv, t, -70, 58, 98); beak(cv, 30, 1.25)
    cv.drawPath(poly([(-150, 138), (-75, 156), (0, 162), (75, 156), (150, 138)], close=False), strokep((240, 230, 120), 9))      # zip


class Suit(Human):
    """A human in a pigeon suit. mode: face = face hole, full = closed head, off = suit without the head."""
    def __init__(self, style, x, y, s, mode="face", beakoff=None, ears=False, **k):
        st = dict(style, **PLUMA)
        if ears: st.update(top=(250, 180, 90), top_sh=(224, 146, 60), pants=(250, 180, 90), shoes=WHITE, sole=(200, 190, 180))
        super().__init__(st, x, y, s, **k); self.mode = Steps(mode); self.beakoff = beakoff; self.ears = ears

    def _hands(self, t):
        out = super()._hands(t)
        if self.pose(t)[0] == "flap": out = [(x, y + 130 * math.sin(t * 15)) for x, y in out]
        return out

    def draw(self, cv, t):
        c = self.st["top"]
        sw = 10 * math.sin(t * 5)
        if self.ears: 
            p = skia.Path(); p.moveTo(90, -260); p.cubicTo(330, -220, 200 + sw, -480, 330 + sw, -520); cv.drawPath(p, strokep(INK, 54)); cv.drawPath(p, strokep(c, 38))
        else:
            for i, a in enumerate((-34, 0, 34)):                                      # tail fan
                cv.save(); cv.translate(-96, -240); cv.rotate(-118 + a * .6 + sw * .5); draw(cv, ell(0, -110, 34, 100), shade(c, .8 + .08 * i), w=7); cv.restore()
            for sd, (hx, hy) in zip((1, -1), self._hands(t)):                         # feather sleeves
                for q in (.35, .6, .85):
                    x, y = sd * lerp(112, hx, q), lerp(-398, hy, q); draw(cv, ell(x + sd * 4, y + 46, 30, 52), GREY_SH, w=6)
        super().draw(cv, t)
        cv.drawPath(ell(0, -300, 62, 88), fillp(shade(c, 1.45)))
        if self.st["hair_style"] and not self.ears:
            draw(cv, blob([(-112, -452), (0, -428), (112, -452), (122, -400), (60, -374), (0, -386), (-60, -374), (-122, -400)]), NECK, w=7)
        # hands and head again on top of the bib
        super_head = self._head
        cv.save(); cv.translate(0, -560 + 4 * math.sin((t + self.seed) * 2.6)); super_head(cv, t, self.expr(t)[0]); cv.restore()

    def _head(self, cv, t, expr):
        m = self.mode(t)[0]
        if m == "full": return fullhead(cv, t)
        if m == "off": return super()._head(cv, t, expr)
        hs = self.st["hair_style"]; self.st["hair_style"] = "none"; super()._head(cv, t, expr); self.st["hair_style"] = hs
        c = self.st["top"]
        p = blob([(-200, 150), (-222, -40), (-160, -230), (0, -300), (160, -230), (222, -40), (200, 150), (0, 196)])
        p.addPath(blob([(-136, -50), (-100, -128), (0, -146), (100, -128), (136, -50), (118, 66), (56, 126), (0, 138), (-56, 126), (-118, 66)])); p.setFillType(skia.PathFillType.kEvenOdd)
        if self.ears:
            for sd in (-1, 1):
                draw(cv, poly([(sd * 60, -230), (sd * 190, -370), (sd * 205, -150)]), c, w=9); cv.drawPath(poly([(sd * 108, -240), (sd * 174, -318), (sd * 180, -200)]), fillp((255, 175, 185)))
        draw(cv, p, c, w=9)
        if self.ears:
            for x in (-60, 0, 60): cv.drawPath(poly([(x, -278 + abs(x) * .25), (x * .8, -200)], close=False), strokep((214, 116, 40), 16))
            for sd in (-1, 1):
                for dy in (34, 62): cv.drawPath(poly([(sd * 92, dy), (sd * 250, dy - 22 + (dy - 34))], close=False), strokep(INK, 6))
            draw(cv, poly([(-18, 34), (18, 34), (0, 54)]), (255, 120, 145), w=5)
        else:
            goggles(cv, t, -226, 46, 106)
            if self.beakoff is None or t < self.beakoff: beak(cv, -168, .95)
            else: cv.drawPath(ell(0, -176, 34, 18), fillp((90, 94, 112)))


class SuitCat(Cat):
    off = 0.0

    def draw(self, cv, t):
        super().draw(cv, t)
        draw(cv, blob([(-120, -226), (0, -200), (120, -226), (126, -176), (0, -150), (-126, -176)]), NECK, w=7)
        if t < self.off: cv.save(); cv.translate(0, -340); fullhead(cv, t); cv.restore()


def flyhead(a, t0, dx=700, up=620, hy=-560):
    """The mascot head pops off actor a at t0 and tumbles away."""
    def f(cv, t):
        u = (t - t0) / .75
        if 0 <= u < 1:
            s = a.s(t0); x = a.x(t0) + dx * u; y = a.y(t0) + hy * s - up * 2.4 * u + up * 2.9 * u * u
            cv.save(); cv.translate(x, y); cv.rotate(dx * .7 * u); cv.scale(s, s); fullhead(cv, t); cv.restore()
    return Prop(f, x=0, y=0, z=8)


def feathers(t0=0.0, n=16, seed=3, x=470, y=1250):
    r = random.Random(seed); fs = [(r.uniform(-520, 520), r.uniform(-560, 260), r.uniform(0, 360), r.uniform(.7, 1.25)) for _ in range(n)]
    def f(cv, t):
        for i, (dx, dy, a, s) in enumerate(fs):
            u = t - t0
            if u < 0 or (t0 < 0 and dx < 120 and -420 < dy < 60): continue
            k = min(1, .45 + u * 2)
            cv.save(); cv.translate(x + dx * k + 40 * math.sin(u * 3 + i), y + dy * k + 150 * u); cv.rotate(a + 40 * math.sin(u * 4 + i)); cv.scale(s, s)
            draw(cv, blob([(0, -60), (20, -10), (8, 46), (-8, 46), (-20, -10)]), (196, 202, 218), w=6); cv.drawPath(poly([(0, -46), (0, 66)], close=False), strokep(INK, 4)); cv.restore()
    return Prop(f, x=0, y=0, z=9)


# ---------------------------------------------------------------- sets
def hq(cv, t):
    """Gift guard office: cobalt wall, cream checker floor, gift shelf."""
    sky(cv, (74, 124, 240), BLUE, 0, 1650)
    for i in range(-3, 12): cv.drawRect(skia.Rect(i * 150, 0, i * 150 + 18, 1650), fillp((120, 164, 255), 120))
    for y in (860, 1180):
        for i in range(8):
            x = -120 + i * 180; c = [(255, 90, 110), (255, 214, 80), (90, 214, 150), (255, 140, 210)][(i + y // 100) % 4]; h = 120 + 34 * ((i * 7 + y) % 3)
            draw(cv, rrect(x, y - h, x + 136, y, 8), c, w=8); cv.drawRect(skia.Rect(x + 56, y - h + 4, x + 80, y - 4), fillp(WHITE))
            for sd in (-1, 1): draw(cv, ell(x + 68 + sd * 22, y - h - 14, 22, 15), WHITE, w=6)
        draw(cv, rrect(-400, y, 1500, y + 34, 4), CREAM, w=8)
    string_lights(cv, t, [(-60, 590), (460, 640), (1140, 590)], sag=44, n_per=8)
    ground(cv, 1640, CREAM, (236, 208, 176))
    for j in range(4):
        for i in range(-3, 10):
            if (i + j) % 2: cv.drawRect(skia.Rect(i * 170, 1640 + j * 90, i * 170 + 170, 1730 + j * 90), fillp((255, 120, 110)))
    draw(cv, rrect(-400, 1620, 1500, 1646, 2), CREAM, w=7)


SN = Snow(90, seed=4)


def outside(cv, t):
    sky(cv, (40, 190, 255), (206, 244, 255), 0, 1700)
    clouds(cv, t, 760, WHITE, 230, 30)
    for x, h in ((-160, 420), (190, 560), (640, 460), (980, 600)):
        draw(cv, poly([(x, 1700), (x + 150, 1700 - h), (x + 300, 1700)]), (44, 150, 110), w=9); draw(cv, poly([(x + 96, 1700 - h * .64), (x + 150, 1700 - h), (x + 204, 1700 - h * .64), (x + 150, 1700 - h * .7)]), WHITE, w=7)
    SN(cv, t)
    ground(cv, 1680, WHITE, (196, 226, 250))


def roof(cv, t):
    draw(cv, poly([(-400, 1150), (330, 1150), (400, 1230), (-400, 1230)]), (226, 70, 80), w=10); draw(cv, rrect(-400, 1230, 340, 2200, 2), (255, 210, 130), w=10)
    draw(cv, blob([(-400, 1100), (100, 1112), (330, 1120), (404, 1160), (330, 1184), (200, 1168), (60, 1192), (-120, 1166), (-400, 1190)]), WHITE, w=8)
    draw(cv, rrect(60, 1380, 250, 1620, 10), (110, 200, 240), w=9)


def lunch(cv, t):
    """Lime break room."""
    sky(cv, (186, 232, 70), (120, 204, 70), 0, 1650)
    for i in range(12):
        for j in range(8): draw(cv, rrect(-120 + i * 120, 620 + j * 120, -10 + i * 120, 730 + j * 120, 8), (206, 242, 110), w=0)
    string_lights(cv, t, [(-60, 590), (460, 640), (1140, 590)], sag=44, n_per=8)
    draw(cv, rrect(640, 830, 1000, 1090, 10), (255, 250, 230), w=9); text(cv, "EMPLOYEE", 820, 890, 62, INK); text(cv, "OF THE MONTH", 820, 952, 52, INK); text(cv, "\"coo.\"", 820, 1032, 66, RED)
    ground(cv, 1650, (60, 140, 90), (36, 100, 76))


def beach(cv, t):
    sky(cv, (255, 120, 120), (255, 214, 110), 0, 1230)
    glow(cv, 720, 1080, 260, (255, 250, 190), 190); cv.drawCircle(720, 1090, 140, fillp((255, 250, 200)))
    cv.drawRect(skia.Rect(-600, 1200, 1700, 1800), fillp((20, 190, 196)))
    for j in range(5):
        for i in range(7): cv.drawPath(poly([(-100 + i * 200 + 60 * math.sin(t * 1.4 + j) + j * 40, 1240 + j * 52), (-10 + i * 200 + 60 * math.sin(t * 1.4 + j) + j * 40, 1240 + j * 52)], close=False), strokep((170, 246, 236), 9))
    ground(cv, 1500, (255, 226, 160), (246, 196, 120))


def palm(cv, t):
    p = skia.Path(); p.moveTo(0, 0); p.quadTo(-60, -420, 60, -800); cv.drawPath(p, strokep(INK, 76)); cv.drawPath(p, strokep((186, 122, 76), 58))
    for i, a in enumerate((-160, -125, -60, -20, 15, 165)):
        q = math.radians(a + 4 * math.sin(t * 2 + i)); ex, ey = 60 + 330 * math.cos(q), -800 + 250 * math.sin(q) + 110
        draw(cv, blob([(60, -800), (60 + 170 * math.cos(q), -870 + 180 * math.sin(q)), (ex, ey), (60 + 150 * math.cos(q), -790 + 170 * math.sin(q))]), (40, 170, 90), w=8)
    string_lights(cv, t, [(-30, -120), (10, -430), (50, -700)], sag=30, n_per=4)


# ---------------------------------------------------------------- props
def gift(cv, t, w, h, c, r=WHITE):
    draw(cv, rrect(-w, -h, w, 0, 10), c, w=9); cv.drawRect(skia.Rect(-w * .16, -h + 4, w * .16, -4), fillp(r))
    for sd in (-1, 1): draw(cv, ell(sd * w * .3, -h - 20, w * .3, 24), r, w=7)


def desk(cv, t):
    draw(cv, rrect(-900, 0, 900, 54, 8), (255, 214, 80), w=10); draw(cv, rrect(-900, 54, 900, 800, 2), (240, 168, 50), w=10)


def form(t0):
    def f(cv, t):
        draw(cv, rrect(-165, -215, 165, 215, 8), WHITE, w=9); text(cv, "JOB FORM", 0, -165, 62, INK)
        for i, s in enumerate(("SPECIES:", "pigeon", "WINGS:", "yes?")): text(cv, s, 0, -92 + i * 56, 48, INK if i % 2 == 0 else (40, 90, 220))
        if t > t0:
            k = 1 + 1.4 * max(0, 1 - (t - t0) / .12); cv.save(); cv.rotate(-14); cv.scale(k, k); cv.drawPath(rrect(-170, -66, 170, 66, 14), fillp(WHITE, 225)); cv.drawPath(rrect(-170, -66, 170, 66, 14), strokep((30, 160, 80), 14)); text(cv, "HIRED", 0, 0, 120, (30, 160, 80)); cv.restore()
    return f


def sign(lines, cols):
    def f(cv, t):
        for sd in (-1, 1): cv.drawPath(poly([(sd * 250, -1200), (sd * 250, -160)], close=False), strokep(INK, 10))
        draw(cv, rrect(-350, -170, 350, 170, 22), CREAM, w=12)
        for (s, y, z), c in zip(lines, cols): text(cv, s, 0, y, z, c)
    return f


def loosebeak(x, y, s, t0, floor):
    p = Prop(lambda cv, t: beak(cv, 0, 1.0), x=x, y=y, s=s, z=8); p.hidden = [(-9, t0)]
    p.y.k = [(t0, y), (t0 + .28, floor), (t0 + .42, floor - 90), (t0 + .56, floor)]; p.rot.k = [(t0, 0), (t0 + .56, 160)]; return p


# ---------------------------------------------------------------- scenes
def hook(dur, ears=False):
    k = Suit(KENJI, 330, 1880, 1.1, ears=ears, seed=.9); k.z = 4; k.at(-1, pose="flap", expr="worried", talk=dur + 1)
    k.look.k = [(0, (1, 0)), (.9, (1, 0)), (1.1, (0, 0)), (1.8, (0, 0)), (2.0, (1, 0))]; k.y.k = [(i * .2, 1880 - (46 if i % 2 else 0)) for i in range(int(dur / .2) + 2)]
    p = Pigeon(x=905, y=1850, s=1.75, flip=True, seed=1.0); p.z = 5; p.expr.set(-1, "angry"); p.x.k = [(0, 905), (.8, 860), (1.1, 850), (9, 850)]; p.walks = [(0, .8)]
    return k, p


def s0():
    k, p = hook(2.4)
    fe = feathers(-.25); fe.z = 1
    return Scene(2.4, bg=[(.85, hq)], actors=[k, p, fe], vig=50, cam=Cam((500, 1110, 1.1), (530, 1130, 1.0)),
                 items=[dict(big("HE FAKED BEING A PIGEON.", 0, 375, 130), pop=False), dict(cap("(it's for a job.)", 0, 510, 66), pop=False)])


def s1():
    g = Prop(sign([("NOW HIRING:", -110, 72), ("GIFT GUARD", -20, 120), ("PIGEONS ONLY", 96, 104)], [INK, BLUE, RED]), x=470, y=830, s=.85, z=2)
    g.y.k = [(0, 300), (.18, 850), (.3, 810), (.42, 830)]; g.rot.k = [(.18, 5), (.5, -4), (.9, 3), (1.4, -1), (2.4, 1)]
    m = Human(MOM, x=700, y=1880, s=.98, seed=.4); m.z = 4; m.at(0, pose="hips", expr="neutral", talk=1.2).at(1.3, pose="point", expr="neutral", talk=.9); m.flip = Steps(True)
    k = Human(KENJI, x=230, y=1880, s=.98, seed=.9); k.z = 3; k.at(0, pose="shrug", expr="smile").at(1.15, pose="panic", expr="shock"); k.look.k = [(0, (.4, -1))]
    return Scene(2.4, bg=[(.85, hq)], actors=[g, m, k], vig=50, cam=Cam((500, 1130, 1.0), (500, 1150, 1.06), shake=(.18, .5, 12)),
                 items=[cap("MOM: \"humans fall asleep.\"", .1, 400, 64, bg=WHITE, until=1.2), cap("(only ONE human did.)", 1.2, 400, 68)])


def s2():
    T = 1.75
    k = Suit(KENJI, 245, 1990, 1.0, seed=.9); k.z = 2; k.at(0, pose="idle", expr="worried").at(.85, expr="smile", talk=.5).at(T, pose="cheer", expr="joy"); k.look.k = [(0, (1, 0)), (9, (1, 0))]
    m = Human(MOM, x=745, y=1990, s=1.0, seed=.4, flip=True); m.z = 2; m.at(0, pose="hold", expr="neutral", talk=.75).at(T - .15, pose="point", expr="smile"); m.look.k = [(0, (1, 0))]
    d = Prop(desk, x=540, y=1640, z=4); f = Prop(form(T), x=500, y=1440, s=.98, z=5); f.rot.k = [(0, -4), (1.7, 3)]
    return Scene(2.6, bg=[(.6, rays((255, 96, 130), (255, 146, 160)))], actors=[k, m, d, f], vig=40, cam=Cam((500, 1130, 1.0), (500, 1150, 1.07), shake=(T, T + .35, 16)),
                 items=[cap("\"Work experience?\"", 0, 390, 76, bg=WHITE, until=.8), big("\"...coo?\"", .8, 390, 200, YELLOW, until=T), big("HIRED.", T, 390, 210)])


def s3():
    J, L = .75, 1.5
    k = Suit(KENJI, 215, 1150, .74, seed=.9); k.z = 4; k.at(0, pose="cheer", expr="worried").at(J, pose="flap", expr="shout", talk=.8)
    k.x.k = [(0, 190), (J, 250), (J + .28, 470), (L, 660)]; k.y.k = [(0, 1320), (J, 1320), (J + .28, 1230), (L, 2000)]; k.rot.k = [(J, 0), (J + .2, 10), (L, 175)]; k.hidden = [(L, 99)]
    def hole(cv, t):
        if t > L:
            u = min(1, (t - L) / .2)
            for i in range(14):
                q = (t - L) * 1.7; a = math.pi * (1 + (i + .5) / 14)
                if q < 1: cv.drawCircle(660 + 420 * q * math.cos(a), 1740 + 600 * q * math.sin(a) + 520 * q * q, 34 * (1 - q) + 6, fillp(WHITE))
            for sd in (-1, 1):                                                         # legs stick out
                kx = 16 * math.sin(t * 16 + sd); tube(cv, (660 + sd * 46, 1780), (660 + sd * 60, 1660), (660 + sd * 74 + kx, 1540), 48, ORANGE)
                draw(cv, ell(660 + sd * 74 + kx, 1520, 30, 52), (255, 120, 80), w=8)
            draw(cv, blob([(400, 1830), (480, 1752), (660, 1770 - 10 * u), (850, 1752), (930, 1830), (660, 1870)]), WHITE, w=9)
    p = Pigeon(x=120, y=1080, s=.95, seed=1.0); p.z = 5; p.flap = [(0, 9)]; p.x.k = [(0, -260), (L, 160), (2.7, 800)]; p.y.k = [(0, 1060), (1.2, 1060), (1.9, 1090), (2.7, 1090)]
    return Scene(2.7, bg=[(.5, outside), (1, lambda cv, t: (cv.save(), cv.translate(0, 170), roof(cv, t), cv.restore()))], actors=[k, p, Prop(hole, x=0, y=0, z=6)], fg=[Snow(50, seed=9, near=True)], vig=30, cam=Cam((500, 1140, 1.0), (560, 1240, 1.06), shake=(L, L + .4, 22)),
                 items=[big("TEST 1: FLY.", 0, 380, 180, until=J), big("\"COO-AAAAH!!\"", J, 380, 170, YELLOW, until=L), cap("(he passed OUT.)", L + .15, 385, 76)])


def s4():
    k = Suit(KENJI, 290, 2010, 1.08, seed=.9); k.z = 2; k.at(0, pose="hold", expr="joy").at(.7, expr="shock").at(1.5, expr="sad"); k.look.k = [(0, (.3, 1)), (1.4, (1, .5))]
    p = Pigeon(x=800, y=1645, s=1.45, flip=True, seed=1.0); p.z = 3; p.rot.k = [(0, 0), (1.3, 0), (1.42, -32), (1.6, 0)]
    def plates(cv, t):
        for x in (320, 640): draw(cv, ell(x, 1650, 130, 30), WHITE, w=8)
        if t < 1.45: draw(cv, ell(640, 1636, 16, 12), (214, 150, 84), w=5)
        draw(cv, ell(320, 1636, 16, 12), (214, 150, 84), w=5)
    return Scene(2.4, bg=[(.85, lunch)], actors=[k, Prop(desk, x=540, y=1660, z=2.5), Prop(plates, x=0, y=0, z=4), p], vig=40, cam=Cam((500, 1120, 1.0), (440, 1170, 1.12)),
                 items=[big("LUNCH: 1 CRUMB.", 0, 380, 165), cap("(you may not have seconds.)", 1.45, 530, 62, bg=WHITE)])


def s5():
    """Too close. The beak drops."""
    T = 1.2
    k = Suit(KENJI, 300, 2080, 1.35, seed=.9, beakoff=T); k.z = 3; k.at(0, pose="idle", expr="worried").at(T + .1, pose="panic", expr="shock"); k.look.k = [(0, (1, 0)), (T, (1, 0)), (T + .2, (0, 1)), (1.9, (1, 0))]
    b = Suit(GERALD, 1150, 2080, 1.35, mode="full", flip=True, seed=.3); b.z = 4; b.x.k = [(0, 1250), (T - .1, 790), (9, 790)]; b.walks = [(0, T - .1)]; b.at(0, pose="hips")
    return Scene(2.2, bg=[(.6, rays((110, 60, 200), (146, 96, 236)))], actors=[k, b, loosebeak(300, 2080 - 728 * 1.35, 1.35, T, 1760)], vig=60, cam=Cam((500, 1130, 1.0), (440, 1140, 1.1), shake=(T + .2, T + .5, 10)),
                 items=[cap("THE BOSS: \"nice beak.\"", .1, 390, 74, bg=WHITE, until=T), big("*plop*", T + .15, 390, 210, YELLOW)])


def s6():
    T = .7
    b = Suit(GERALD, 620, 2060, 1.35, mode="full", flip=True, seed=.3); b.z = 4; b.mode.set(T, "off"); b.at(0, pose="cheer").at(T + .1, pose="shrug", expr="smile", talk=1.6)
    k = Suit(KENJI, 190, 1960, .95, seed=.9, beakoff=-1); k.z = 3; k.at(0, pose="panic", expr="worried").at(T, expr="shock", pose="point")
    k.look.k = [(0, (1, 0))]
    return Scene(2.5, bg=[(.6, rays((255, 140, 40), (255, 178, 80)))], actors=[b, k, flyhead(b, T, 620, 900), pow_(T, 620, 1300, 1.3), feathers(T, 10, 5, 620, 1300)], vig=40, cam=Cam((520, 1130, 1.0), (530, 1140, 1.07), shake=(T, T + .3, 14)),
                 items=[big("\"GERALD?!\"", T, 380, 200), cap("\"they offer DENTAL.\"", 1.4, 562, 72, bg=WHITE)])


def s7():
    h = Suit(HANA, 190, 1860, .84, mode="full", seed=.3); h.z = 3; h.mode.set(.35, "off"); h.at(0, pose="hips").at(.4, pose="wave", expr="joy", talk=.6)
    w = Suit(dict(MOM), 490, 1860, .84, mode="full", seed=.6); w.z = 3; w.mode.set(.8, "off"); w.at(0, pose="hips").at(.85, pose="shrug", expr="smug", talk=.5)
    c = SuitCat(x=800, y=1860, s=.95, seed=1.0); c.z = 4; c.off = 1.25; c.at(0, expr="stare").at(2.0, expr="smug")
    return Scene(2.9, bg=[(.85, hq)], actors=[h, w, c, flyhead(h, .35, -420, 620), flyhead(w, .8, 60, 800), flyhead(c, 1.25, 480, 620, -340), pow_(.35, 190, 1390), pow_(.8, 490, 1390), pow_(1.25, 800, 1530)], vig=50,
                 cam=Cam((500, 1140, 1.0), (520, 1150, 1.05), shake=(1.25, 1.5, 10)),
                 items=[big("*POP* *POP* *POP*", .3, 380, 140, YELLOW, until=1.6), cap("(even MOM?!)", .95, 520, 70, until=1.6), big("REAL PIGEONS: 1", 1.6, 380, 160), cap("(and he's GONE.)", 2.05, 525, 70, bg=WHITE)])


def s8():
    def shades(cv, t):
        draw(cv, rrect(84, -262, 124, -226, 8), (20, 20, 30), w=5); cv.drawPath(poly([(40, -246), (90, -246)], close=False), strokep(INK, 8))
    p = Pigeon(x=440, y=1480, s=2.0, seed=1.0); p.z = 5
    sh = Prop(shades, x=440, y=1480, s=2.0, z=6)
    for q in (p, sh): q.y.k = [(i * .6, 1478 + (8 if i % 2 else 0)) for i in range(8)]
    gs = [Prop(lambda cv, t, a=a: gift(cv, t, *a), x=x, y=y, z=z) for x, y, z, a in (
        (190, 1800, 3, (150, 300, (255, 90, 110))), (500, 1800, 3, (150, 310, (90, 120, 240))), (790, 1800, 3, (130, 260, (70, 200, 130))), (330, 1880, 7, (90, 130, (255, 210, 70))), (660, 1880, 7, (80, 110, (255, 130, 200))))]
    return Scene(2.7, bg=[(.4, beach)], actors=[Prop(palm, x=910, y=1700, z=1), p, sh] + gs, vig=20, cam=Cam((500, 1200, 1.22), (500, 1130, 1.0)),
                 items=[big("THE REAL ONE:", 0, 380, 170, until=1.0), big("ON VACATION.", 1.0, 380, 180, YELLOW), cap("(with ALL the gifts.)", 1.5, 530, 68, bg=WHITE)])


def s9():
    k, p = hook(3.6, ears=True)
    c = Cat(x=800, y=1870, s=.98, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare"); c.x.k = [(0, 830), (9, 800)]
    g = Prop(sign([("NOW HIRING:", -110, 72), ("GIFT GUARD", -20, 120), ("CATS ONLY", 96, 116)], [INK, BLUE, RED]), x=800, y=1010, s=.62, z=2); g.rot.k = [(0, 3), (1, -3), (2, 3), (3, -3), (4, 2)]
    return Scene(3.6, bg=[(.85, hq)], actors=[k, c, g], vig=50, cam=Cam((530, 1130, 1.0), (500, 1110, 1.08)),
                 items=[big("\"...meow?\"", 0, 375, 190), CS(["what would YOU pretend", "to be for a paycheck?"], .6, 560, 62, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8(), s9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)

    def coo(t, g=.6, f0=430):                                                        # soft two-note pigeon call
        tt = np.arange(int(.42 * music.SR)) / music.SR; u = tt / .42
        f = f0 + 90 * np.sin(np.pi * u) + 14 * np.sin(2 * np.pi * 24 * tt)
        m._add((np.sin(2 * np.pi * np.cumsum(f) / music.SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / music.SR)) * np.sin(np.pi * u) * .35, t, g)
    m.cue("deck_the_halls", 0, st[1], style="jolly", bpm=200)
    m.cue("god_rest_ye", st[1], st[2], style="sneaky", bpm=190)
    m.cue("we_wish_you", st[2], st[2] + 1.65, style="sneaky", bpm=170)
    m.cue("joy_to_the_world", st[2] + 1.75, st[3] + .7, style="triumph", bpm=190)
    m.cue("carol_of_the_bells", st[3] + .75, st[3] + 1.5, style="tension", bpm=220)
    m.cue("silent_night", st[3] + 1.6, st[4], style="musicbox", bpm=120)
    m.cue("jingle_bells", st[4], st[5], style="sneaky", bpm=180)
    m.cue("carol_of_the_bells", st[5], st[5] + 1.2, style="tension", bpm=200)
    m.cue("god_rest_ye", st[6], st[6] + .65, style="tension", bpm=200)
    m.cue("jingle_bells", st[6] + .75, st[8], style="jolly", bpm=206)
    m.cue("joy_to_the_world", st[8], st[9], style="musicbox", bpm=140)
    m.cue("deck_the_halls", st[9], end, style="jolly", bpm=200)
    for i in range(6): m.sfx("scratch", .1 + i * .4, .25)
    coo(.3); coo(1.2)
    m.sfx("slam", st[1] + .18, .9); m.sting(st[1] + 1.2, "ding", .6)
    coo(st[2] + .85, 1.0, 560); m.sfx("slam", st[2] + 1.75, 1.0); m.sting(st[2] + 1.85, "fanfare", .5)
    m.sfx("whoosh", st[3] + .75, .9); m.sfx("boom", st[3] + 1.5, 1.0); coo(st[3] + 2.1, .8)
    m.sfx("pop", st[4] + 1.42, .8); m.sting(st[4] + 1.6, "sad", .5)
    for i in range(4): m.sfx("thud", st[5] + .1 + i * .27, .5)
    m.sfx("pop", st[5] + 1.2, .9); m.sfx("thud", st[5] + 1.48, .8); m.sfx("thud", st[5] + 1.76, .5)
    m.sfx("pop", st[6] + .7, 1.0); m.sfx("boom", st[6] + .72, .6); m.sting(st[6] + 1.45, "chime", .6)
    for a in (.35, .8, 1.25): m.sfx("pop", st[7] + a, 1.0); m.sfx("whoosh", st[7] + a, .5)
    m.sting(st[7] + 1.55, "question", .6)
    m.bed("wind", st[8], st[9], .5); coo(st[8] + 1.0, .9); m.sting(st[8] + 1.5, "ding", .6)
    m.sting(st[9] + .6, "question", .5)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep61", scenes, score, check="--check" in sys.argv)
