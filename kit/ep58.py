import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music
from ep54 import face, cap, big
from ep52 import cctv, confetti
from ep55 import bakery, cookie, flyoff, Mk

# Part 58: THE COOKIE TRIAL. Pays off Part 55's vote with a real comment ("5 bcus same shoes"): the shoes were Kenji's.
# The feet weren't. FORMAT: Kenji actually wins (courtroom). He is cleared, the cat is caught for the first time,
# sentenced to bake 200 cookies (tuna), nobody wants them, so he eats all 200. Again.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
KEN = dict(KENJI, shoes=RED, sole=WHITE)


# ---------------------------------------------------------------- things
def sneaker(cv, x=0, y=0, s=1.0, d=1):
    """Side view, toe to the right, sole on y."""
    cv.save(); cv.translate(x, y); cv.scale(s * d, s)
    draw(cv, blob([(-130, -20), (-135, -150), (-60, -170), (-10, -120), (70, -95), (140, -60), (140, -18), (0, -10)]), RED, w=8)
    draw(cv, ell(112, -44, 40, 32), WHITE, w=6)
    draw(cv, rrect(-146, -28, 156, 8, 16), WHITE, w=8)
    for i in range(3):
        cv.drawPath(poly([(-44 + i * 34, -142 + i * 17), (-8 + i * 34, -92 + i * 10)], close=False), strokep(WHITE, 12))
    cv.restore()


class Shoed(Cat):
    chef = False
    shoes = True

    def draw(self, cv, t):
        super().draw(cv, t)
        if self.shoes:
            k = 7 * math.sin(t * 9)
            sneaker(cv, -105, 12, .85, -1)
            cv.save(); cv.rotate(k * .5); sneaker(cv, 105, 12, .85, 1); cv.restore()
        if self.chef:
            cv.save(); cv.translate(0, -468 + 3 * math.sin((t + self.seed) * 2.2))
            draw(cv, blob([(-95, 0), (-150, -90), (-80, -160), (0, -175), (80, -160), (150, -90), (95, 0)]), WHITE, w=8)
            draw(cv, rrect(-105, -22, 105, 36, 10), (236, 238, 250), w=7)
            cv.restore()


class Judge(Human):
    def _head(self, cv, t, expr):
        for sd in (-1, 1):
            for i in range(5):
                draw(cv, ell(sd * (150 + 8 * (i % 2)), -90 + i * 58, 50, 38), (246, 244, 252), w=6)
        super()._head(cv, t, expr)
        for i in range(7):
            a = math.pi * (1.06 + .88 * i / 6)
            draw(cv, ell(150 * math.cos(a), -60 + 130 * math.sin(a), 48, 42), (246, 244, 252), w=6)


def gavel(hits):
    def f(cv, t):
        a = -62
        for h in hits:
            if h - .22 < t <= h:
                a = lerp(-62, 8, ((t - h + .22) / .22) ** 2)
            elif h < t < h + .3:
                a = lerp(8, -62, smooth((t - h) / .3))
        cv.save(); cv.rotate(a)
        draw(cv, rrect(-230, -18, -10, 14, 10), (214, 150, 84), w=7)
        draw(cv, rrect(-300, -84, -195, 78, 18), (160, 88, 52), w=8)
        for x in (-284, -224):
            cv.drawPath(poly([(x, -80), (x, 74)], close=False), strokep(YELLOW, 9))
        cv.restore()
        for h in hits:
            if 0 <= t - h < .2:
                for q in range(7):
                    b = math.pi * (1 + q / 6)
                    cv.drawPath(poly([(-250 + 120 * math.cos(b), 60 + 90 * math.sin(b)), (-250 + 190 * math.cos(b), 60 + 150 * math.sin(b))], close=False), strokep(WHITE, 11))
    return f


# ---------------------------------------------------------------- sets
def court(cv, t):
    sky(cv, (30, 120, 170), (20, 84, 136), 0, 1700)
    for i in range(7):
        x = -120 + i * 215
        draw(cv, rrect(x, 250, x + 92, 1650, 8), (240, 232, 214), w=7)
        for j in (26, 48, 70):
            cv.drawPath(poly([(x + j, 290), (x + j, 1630)], close=False), strokep((206, 194, 172), 6))
        draw(cv, rrect(x - 18, 560, x + 110, 596, 6), (255, 208, 80), w=6)
    string_lights(cv, t, [(-60, 640), (300, 612), (760, 612), (1140, 640)], sag=50, n_per=6)
    ground(cv, 1640, (176, 58, 72), (110, 30, 52))
    for k in range(-3, 12):
        cv.drawPath(poly([(540 + (k - 4) * 150, 1640), (540 + (k - 4) * 350, 2300)], close=False), strokep((140, 40, 60), 6))


def bench(cv, t):
    draw(cv, rrect(-330, 0, 330, 520, 10), (134, 78, 48), w=10)
    draw(cv, rrect(-365, -34, 365, 22, 10), (170, 104, 62), w=9)
    draw(cv, rrect(-270, 70, 270, 440, 10), (112, 62, 40), w=7)
    draw(cv, ell(0, 230, 112, 112), YELLOW, w=8); cookie(cv, 0, 230, 76)
    xs = [(-320 + i * 40) for i in range(17)]
    for i, x in enumerate(xs):
        cv.drawCircle(x, 22 + (10 if i % 2 else 22), 11, fillp((90, 230, 120) if i % 2 else (255, 90, 90)))


def dock(cv, t):
    draw(cv, rrect(-250, -250, 250, -205, 10), (214, 150, 84), w=9)
    for i in range(6):
        draw(cv, rrect(-226 + i * 82, -205, -186 + i * 82, 0, 8), (186, 120, 66), w=7)


def snowfield(cv, t):
    sky(cv, (196, 216, 255), (140, 170, 240), 0, 1920)
    for i in range(40):
        cv.drawCircle((i * 271) % 1180 - 40, 560 + (i * 397) % 1400, 5 + i % 5, fillp(WHITE, 190))


def footprint(cv, x, y, s, rot, a=255):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    for dx, dy, c in ((7, 10, WHITE), (0, 0, (84, 112, 200))):
        cv.drawPath(blob([(x + dx, y + dy) for x, y in ((-150, -8), (-120, -62), (0, -44), (120, -66), (168, 0), (120, 60), (0, 40), (-120, 56))]), fillp(c, a))
    for i in range(7):
        cv.drawPath(poly([(-115 + i * 40, -34), (-98 + i * 40, 0), (-115 + i * 40, 34)], close=False), strokep((140, 166, 236), 10))
    cv.restore()


def rays(a, b):
    def f(cv, t):
        sky(cv, a, shade(a, .8), 0, 1920)
        for k in range(14):
            q = k * math.pi / 7 + t * .5
            cv.drawPath(poly([(470, 1150), (470 + 2000 * math.cos(q), 1150 + 2000 * math.sin(q)), (470 + 2000 * math.cos(q + .22), 1150 + 2000 * math.sin(q + .22))]), fillp(b, 130))
    return f


def kitchen(cv, t):
    sky(cv, (255, 244, 220), (255, 226, 180), 0, 1650)
    for i in range(12):
        for j in range(9):
            if (i + j) % 2:
                cv.drawRect(skia.Rect(-120 + i * 120, 560 + j * 120, i * 120, 680 + j * 120), fillp((255, 120, 96), 120))
    draw(cv, rrect(640, 900, 1060, 1660, 20), (90, 190, 190), w=10)
    draw(cv, rrect(690, 1060, 1010, 1330, 16), (60, 30, 30), w=9)
    glow(cv, 850, 1200, 210, (255, 150, 40), 200)
    for i in range(4):
        cv.drawCircle(720 + i * 88, 980, 24, fillp(WHITE)); cv.drawCircle(720 + i * 88, 980, 12, fillp(RED))
    for i in range(5):
        f_ = 30 + 18 * math.sin(t * 13 + i * 2)
        cv.drawPath(blob([(716 + i * 62, 1320), (740 + i * 62, 1290 - f_), (768 + i * 62, 1320)]), fillp((255, 170, 40)))
    ground(cv, 1650, (96, 150, 170), (50, 90, 120))


def fish(cv, t=0, s=1.0):
    cv.save(); cv.scale(s, s)
    draw(cv, poly([(-60, 0), (-125, -50), (-112, 0), (-125, 50)]), (90, 150, 220), w=7)
    draw(cv, ell(0, 0, 84, 44), (120, 180, 240), w=7)
    cv.drawCircle(42, -10, 11, fillp(WHITE)); cv.drawCircle(44, -10, 6, fillp(INK))
    cv.restore()


def tunacookie(cv, x, y, r):
    cv.save(); cv.translate(x, y); cv.scale(r / 80, r / 80)
    draw(cv, poly([(40, -50), (90, -130), (112, -70), (150, -62), (66, -20)]), (120, 180, 240), w=7)
    cookie(cv, 0, 0, 80); cv.restore()


# ---------------------------------------------------------------- scenes
def courtroom(hits, cat=True, judge_expr="shout", kx=285):
    g = Judge(GERALD, x=720, y=1500, s=.86, seed=1.0); g.z = 1
    g.at(0, pose="point", expr=judge_expr, talk=.9)
    g.st = dict(GERALD, top=(40, 34, 60), top_sh=(26, 22, 44), sash=False, tie=None)
    b = Prop(bench, x=720, y=1235, s=.92, z=2)
    v = Prop(gavel(hits), x=985, y=1150, s=.95, z=3)
    k = Human(KEN, x=kx, y=1790, s=.98, seed=.6); k.z = 5
    d = Prop(dock, x=kx, y=1830, s=.98, z=6)
    c = Shoed(x=790, y=1800, s=.62, hat="santa", seed=1.0); c.shoes = False; c.z = 7
    return g, b, v, k, d, c


def scene0():
    g, b, v, k, d, c = courtroom((.1, .5, .9))
    k.at(0, pose="panic", expr="shock", talk=2.0); c.at(0, expr="smug")
    return Scene(2.2, bg=[(.8, court)], actors=[g, b, v, k, d, c], fg=[], vig=50,
                 cam=Cam((540, 1080, 1.06), (520, 1060, 1.0), shake=(0, .4, 14)),
                 items=[dict(big("CAUGHT BY HIS SHOES.", 0, 345, 150), pop=False), cap("200 stolen cookies. 1 suspect.", .75, 500, 62)])


def scene1():
    T = 1.05
    def prints(cv, t):
        for i, (x, y, r) in enumerate(((90, 1780, -20), (330, 1640, -14), (210, 1420, -24))):
            footprint(cv, x, y, .62, r)
        footprint(cv, 590, 1400, 1.55, -14)
    s = Prop(lambda cv, t: sneaker(cv, 0, 0, 1.9), x=590, y=1400, s=1.0, z=4)
    s.y.k = [(0, 950), (.55, 1010), (T - .15, 930), (T, 1440), (T + .1, 1420), (9, 1425)]; s.rot.k = [(0, -30), (T - .15, -22), (T, -12), (9, -12)]
    s.x.k = [(0, 900), (.5, 640), (T, 590), (9, 590)]
    def puff(cv, t):
        if T < t < T + .6:
            u = (t - T) / .6
            for i in range(14):
                a = i * math.pi / 7
                cv.drawCircle(590 + (260 + 260 * u) * math.cos(a), 1420 + (90 + 170 * u) * math.sin(a), 46 * (1 - u), fillp(WHITE, 230))
    return Scene(2.6, bg=[(.8, snowfield), (1, prints)], actors=[s, Prop(puff, x=0, y=0, z=5)], fg=[Snow(90, seed=4, near=True)], vig=40,
                 cam=Cam((540, 1080, 1.0), (560, 1160, 1.12), shake=(T, T + .3, 20)),
                 items=[cap("\"5 bcus same shoes\"", 0, 345, 84, bg=WHITE), cap("(a REAL viewer solved it.)", .45, 475, 60), big("IT FITS!", T, 640, 170, YELLOW)])


def scene2():
    k = Human(KEN, x=440, y=2110, s=1.5, seed=.6); k.z = 3; k.at(0, pose="panic", expr="shout", talk=1.5)
    return Scene(1.6, bg=[(.7, rays((240, 130, 50), (255, 170, 90)))], actors=[k], vig=40, cam=Cam((480, 1060, 1.0), (460, 1080, 1.14)),
                 items=[big("\"MY SHOES WERE STOLEN!\"", 0, 345, 135)])


def scene3():
    m = Human(MOM, x=450, y=2060, s=1.42, seed=2.2); m.z = 3
    m.at(0, pose="hips", expr="neutral", talk=1.3).at(1.5, pose="shrug", expr="smile")
    r = Prop(dock, x=450, y=1960, s=1.5, z=5)
    return Scene(2.2, bg=[(.8, court)], actors=[m, r], vig=50, cam=Cam((500, 1070, 1.0), (460, 1080, 1.1)),
                 items=[big("WITNESS: HIS MOM", 0, 345, 140), cap("\"he says that about his JOB too.\"", .4, 495, 60, bg=WHITE)])


def scene4():
    T = 1.75
    k = Mk(dict(KEN, top=(90, 70, 60), top_sh=(64, 48, 44), pants=(64, 48, 44), hood=False), x=1150, y=1690, s=.98, seed=.3)
    k.on, k.e, k.z = -1, "joy", 4
    k.at(0, pose="hold", x=500, move=1.3, walk=1.3); k.rot.k = [(i * .17, 9 if i % 2 else -9) for i in range(9)] + [(T, 24)]
    k.hidden = [(T, 99)]
    c = Shoed(x=500, y=1690, s=1.05, seed=1.0); c.z = 4; c.hidden = [(-1, T)]; c.at(0, expr="shock").at(T + .95, expr="smug")
    c.y.k = [(T, 1690), (T + .15, 1600), (T + .3, 1690), (9, 1690)]
    def coat(cv, t):
        draw(cv, blob([(-120, -170), (0, -192), (120, -170), (190, 60), (60, 90), (-60, 70), (-190, 60)]), (90, 70, 60), w=8)
    q = Prop(coat, x=500, y=1400, s=1.1, z=6); q.x.k = [(T, 500), (T + .7, -300)]; q.y.k = [(T, 1400), (T + .3, 1000), (T + .7, 1250)]
    q.rot.k = [(T, 0), (T + .7, -220)]; q.hidden = [(-1, T), (T + .7, 99)]
    return Scene(3.5, bg=[(.8, bakery)], actors=[k, c, q, flyoff(500, 1130, T, 1, "joy", .95)], fg=[cctv(2, "02", 2)], vig=70, grade=None,
                 cam=Cam((540, 1080, 1.0), (520, 1180, 1.16), shake=(T, T + .3, 16)),
                 items=[big("ROLL THE TAPE.", 0, 345, 150, until=T), cap("his face... his SHOES...", .6, 495, 62, until=T), big("...WRONG FEET.", T + .1, 345, 165, YELLOW)])


def scene5():
    g, b, v, k, d, c = courtroom((.15, .5), judge_expr="joy")
    k.at(0, pose="cheer", expr="joy", talk=2.2); k.y.k = [(i * .2, 1790 - (110 if i % 2 else 0)) for i in range(14)]
    c.shoes = True; c.at(0, expr="shock").at(1.4, expr="stare")
    def spot(cv, t):
        if t > .9:
            cv.drawPath(poly([(760, 0), (860, 0), (1010, 1830), (570, 1830)]), fillp((255, 255, 190), 80, blur=14))
    return Scene(2.4, bg=[(.8, court)], actors=[g, b, v, k, d, c], fg=[confetti, spot], vig=50,
                 cam=Cam((540, 1060, 1.0), (560, 1100, 1.07), shake=(.15, .5, 14)),
                 items=[big("NOT GUILTY!", 0, 345, 180, YELLOW), cap("KENJI WINS. the cat: CAUGHT.", .85, 505, 62, bg=WHITE)])


def scene6():
    c = Shoed(x=330, y=1480, s=1.15, seed=1.0); c.shoes = False; c.chef = True; c.z = 2; c.at(0, expr="stare").at(1.2, expr="happy")
    def table(cv, t):
        draw(cv, rrect(-200, 1440, 1300, 1530, 10), (255, 250, 240), w=10); draw(cv, rrect(-200, 1530, 1300, 2300, 10), (70, 150, 160), w=10)
        for i in range(min(12, int(t * 7))):
            tunacookie(cv, 120 + (i % 6) * 150, 1640 + (i // 6) * 130, 52)
    def bowl(cv, t):
        cv.rotate(5 * math.sin(t * 16))
        draw(cv, blob([(-170, -150), (170, -150), (130, -20), (0, 10), (-130, -20)]), WHITE, w=9); draw(cv, ell(0, -150, 172, 32), (240, 200, 130), w=8)
    fs = []
    for i in range(9):
        a = -.15 + i * .25; sd = 1 if i % 2 else -1
        q = Prop(lambda cv, t: fish(cv, t, .95), x=0, y=0, z=5); q.x.k = [(a, 660 + sd * 520), (a + .42, 660)]; q.y.k = [(a, 1000), (a + .2, 830), (a + .42, 1300)]
        q.rot.k = [(a, 0), (a + .42, 360)]; q.hidden = [(-1, a), (a + .42, 99)]; fs.append(q)
    return Scene(2.3, bg=[(.8, kitchen)], actors=[c, Prop(table, x=0, y=0, z=3), Prop(bowl, x=660, y=1450, s=1.0, z=6)] + fs, vig=40,
                 cam=Cam((540, 1060, 1.0), (500, 1110, 1.08)),
                 items=[big("SENTENCE: BAKE 200 COOKIES", 0, 345, 120), cap("he only knows ONE recipe.", .7, 490, 62)])


def scene7():
    T = .75
    out = []
    for i, (st, x, y, s) in enumerate(((GERALD, 190, 1780, 1.0), (MOM, 860, 1780, 1.0), (KEN, 520, 1930, 1.15))):
        h = Human(st, x=x, y=y, s=s, seed=.2 + i * .4); h.z = 2 + i
        h.at(0, pose="hold", expr="joy").at(T, pose="panic", expr="shock")
        ck = Prop(lambda cv, t: tunacookie(cv, 0, 0, 88), x=x, y=y - 330 * s, s=s, z=6)
        ck.y.k = [(0, y - 320 * s), (.35, y - 330 * s), (T - .08, y - 470 * s), (T + .1, y - 470 * s), (T + .35, y - 760 * s), (T + .8, 2100)]
        ck.x.k = [(T + .1, x), (T + .8, x + (-1, 1, .7)[i] * 190)]; ck.rot.k = [(T + .1, 0), (T + .8, 400)]
        out += [h, ck]
    return Scene(2.1, bg=[(.7, rays((150, 90, 220), (190, 130, 250)))], actors=out, vig=40, cam=Cam((540, 1080, 1.0), (520, 1110, 1.08), shake=(T, T + .35, 16)),
                 items=[big("*CRUNCH*", .1, 345, 190, until=T + .05), big("TUNA CHIP.", T + .05, 345, 190, YELLOW), cap("nobody took a second one.", T + .45, 515, 62, bg=WHITE)])


def scene8():
    c = Shoed(x=470, y=1700, s=1.45, seed=1.0, hat="santa"); c.shoes = False; c.z = 2; c.at(0, expr="happy", talk=1.5).at(1.6, expr="smug")
    c.s.k = [(0, 1.25), (1.6, 1.5), (9, 1.52)]
    cs = []
    for i in range(18):
        a = .1 + i * .085; sd = 1 if i % 2 else -1; x0 = 470 + sd * (330 + 40 * (i % 4)); y0 = 1740 - 62 * (i // 4)
        q = Prop(lambda cv, t: tunacookie(cv, 0, 0, 62), x=x0, y=y0, z=3 if y0 > 1600 else 4)
        q.x.k = [(a, x0), (a + .26, 470)]; q.y.k = [(a, y0), (a + .13, y0 - 260), (a + .26, 1330)]; q.s.k = [(a, 1), (a + .2, 1), (a + .26, .4)]; q.hidden = [(a + .26, 99)]; cs.append(q)
    return Scene(2.2, bg=[(.7, rays((40, 170, 150), (90, 210, 180)))], actors=[c] + cs, vig=40, cam=Cam((500, 1090, 1.0), (480, 1130, 1.1)),
                 items=[big("SO HE ATE ALL 200.", 0, 345, 150), big("AGAIN.", 1.2, 510, 170, YELLOW)])


def scene9():
    g, b, v, k, d, c = courtroom((.1, .5, .9, 2.4, 2.8))
    k.at(0, pose="point", expr="angry", talk=1.2).at(2.3, pose="panic", expr="shock", talk=1.2)
    c.shoes = True; c.at(0, expr="smug")
    return Scene(3.7, bg=[(.8, court)], actors=[g, b, v, k, d, c], vig=50, cam=Cam((520, 1060, 1.0), (540, 1080, 1.06), shake=(0, .3, 12)),
                 items=[big("TRIAL #2. YOU'RE THE JUDGE.", 0, 345, 125), CS(["the cat: JAIL or FREE?", "comment your verdict"], .7, 520, 64, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8(), scene9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("joy_to_the_world", 0, st[1], style="tension", bpm=172, minor=True)
    m.cue("jingle_bells", st[1], st[2], style="sneaky", bpm=176)
    m.cue("carol_of_the_bells", st[2], st[3], style="tension", bpm=200)
    m.cue("we_wish_you", st[3], st[4], style="sneaky", bpm=172)
    m.cue("carol_of_the_bells", st[4], st[4] + 1.75, style="sneaky", bpm=168)
    m.cue("jingle_bells", st[4] + 1.9, st[5], style="sneaky", bpm=190, minor=True)
    m.cue("joy_to_the_world", st[5], st[6], style="triumph", bpm=176)
    m.cue("deck_the_halls", st[6], st[7], style="jolly", bpm=208)
    m.cue("silent_night", st[7] + .8, st[8], style="musicbox", bpm=130, minor=True)
    m.cue("we_wish_you", st[8], st[9], style="jolly", bpm=206)
    m.cue("joy_to_the_world", st[9], end, style="tension", bpm=172, minor=True)
    for s, hs in ((0, (.1, .5, .9)), (5, (.15, .5)), (9, (.1, .5, .9, 2.4, 2.8))):
        for h in hs:
            m.sfx("slam", st[s] + h, .7)
    m.sfx("thud", st[1] + 1.05, 1.0); m.sting(st[1] + 1.15, "ding", .7)
    m.sting(st[3] + 1.5, "sad", .5)
    for i in range(7):
        m.sfx("thud", st[4] + .1 + i * .18, .35)
    m.sfx("whoosh", st[4] + 1.7, .9); m.sfx("scratch", st[4] + 1.78, .8); m.sting(st[4] + 2.1, "question", .6)
    m.sting(st[5] + .1, "fanfare", .7)
    for i in range(9):
        m.sfx("pop", st[6] + .27 + i * .25, .6)
    m.sfx("scratch", st[7] + .72, .7); m.sfx("pop", st[7] + .75, 1.0); m.sting(st[7] + .95, "sad", .6)
    for i in range(18):
        m.sfx("pop", st[8] + .33 + i * .085, .45)
    m.sting(st[8] + 1.25, "ding", .7); m.sting(st[9] + .8, "question", .5)
    for t in st[1:]:
        m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep58", scenes, score, check="--check" in sys.argv)
