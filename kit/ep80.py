import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo

# Part 80: THIS CAT HUGGED EVERYONE (until Carl). FORMAT: Flashback. Baby Mochi was a hugger: the mailman, the turkey, even the pigeon.
# Then he met a guest with his arms wide open. Carl is a cactus. Today Mom knits Carl a sweater, and Kenji is still waiting.

TEAL, GREEN, GREEN_D = (30, 170, 170), (70, 190, 90), (36, 130, 70)
YOUNG = dict(KENJI, top=(60, 130, 255), top_sh=(36, 92, 210), pants=(90, 70, 60))
MAIL = dict(GERALD, top=(60, 110, 220), top_sh=(40, 80, 170), pants=(40, 60, 130), sash=False, tie=(255, 204, 50), hair=(120, 90, 70))
MOMY = dict(MOM, hair=(150, 90, 60), hair_hi=(190, 130, 90), top=(250, 130, 60), top_sh=(210, 95, 40))
POSES["flail"] = ((300, -560), (260, -700))
POSES["tray"] = ((275, -95), (275, -95))
POSES["half"] = ((165, -520), (300, -520))
POSES["open"] = ((300, -470), (300, -470))
POSES["tweeze"] = ((300, -420), (110, -330))
SNB, SNF = Snow(90, seed=80), Snow(24, seed=81, near=True)


class Arms(Actor):
    """Hugging forelegs of a cat, drawn at a higher z than the thing being hugged."""
    def __init__(self, c, r, l, z):
        super().__init__(0, 0, 1); self.c, self.r, self.l, self.z = c, r, l, z; self.x, self.y, self.s, self.rot, self.flip, self.hidden = c.x, c.y, c.s, c.rot, c.flip, c.hidden
    def draw(self, cv, t):
        q = 8 * math.sin(t * 9)
        for sd, h in ((1, self.r), (-1, self.l)):
            if not h: continue
            a = (sd * 105, -185); b = (h[0], h[1] + q); tube(cv, a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 45), b, 62, CAT_C); draw(cv, ell(b[0], b[1], 42, 34), WHITE, w=6)


def heart(cv, x, y, s=1.0, a=255):
    cv.save(); cv.translate(x, y); cv.scale(s, s); draw(cv, blob([(0, 44), (-50, -8), (-30, -44), (0, -20), (30, -44), (50, -8)]), (255, 80, 130), w=7, a=a); cv.restore()


def hearts(t0, t1=99, n=9, z=8):
    def f(cv, t):
        if not t0 <= t < t1: return
        for i in range(n): u = ((t - t0) * .6 + i / n) % 1; heart(cv, 50 + i * 900 / n, 1750 - 950 * u, .8 + .3 * (i % 3), int(255 * min(1, 3 * (1 - u))))
    return Prop(f, x=0, y=0, z=z)


def den(cv, t):
    """Tangerine den with a teal floor: frame 1 and the last shot."""
    sky(cv, (255, 150, 50), (255, 176, 80), 0, 1600)
    for i in range(9):
        for j in range(7): cv.save(); cv.translate(-40 + i * 150 + (j % 2) * 75, 560 + j * 150); cv.rotate(45); cv.drawRect(skia.Rect(-22, -22, 22, 22), fillp((255, 200, 120))); cv.restore()
    draw(cv, rrect(40, 720, 330, 1130, 10), (170, 80, 60), w=11); cv.save(); cv.clipPath(rrect(66, 746, 304, 1104, 4)); sky(cv, (70, 120, 250), (170, 220, 255), 746, 1104); SNB(cv, t); cv.restore(); cv.drawPath(poly([(185, 746), (185, 1104)], close=False), strokep((170, 80, 60), 14))
    string_lights(cv, t, [(-100, 620), (470, 690), (1180, 620)], sag=60)
    ground(cv, 1580, TEAL, (16, 120, 130)); cv.drawRect(skia.Rect(-600, 1556, 1700, 1586), fillp((160, 70, 50)))
    draw(cv, ell(480, 1850, 620, 150), (250, 90, 110), w=10); draw(cv, ell(480, 1850, 500, 112), (255, 220, 190), w=0)


def street(cv, t):
    """Raspberry evening street, mint houses."""
    sky(cv, (240, 70, 130), (255, 170, 170), 200, 1400)
    for x, y, s, c in ((20, 1360, 1.5, (110, 230, 200)), (500, 1340, 1.3, (255, 230, 120)), (960, 1370, 1.6, (120, 200, 255))):
        cv.save(); cv.translate(x, y); cv.scale(s, s); draw(cv, rrect(-110, -230, 110, 60, 6), c, w=8); draw(cv, poly([(-145, -220), (0, -350), (145, -220)]), WHITE, w=8)
        for sd in (-1, 1): draw(cv, rrect(sd * 52 - 28, -170, sd * 52 + 28, -105, 4), YELLOW, w=6)
        draw(cv, rrect(-28, -60, 28, 60, 4), RED, w=6); cv.restore()
    ground(cv, 1420, WHITE, (226, 206, 255)); SNB(cv, t)


def kitchen(cv, t):
    """Mint kitchen, violet checkered floor."""
    sky(cv, (120, 235, 200), (160, 245, 215), 0, 1500)
    for i in range(9): cv.drawRect(skia.Rect(-60 + i * 150, 0, -60 + i * 150 + 50, 1500), fillp((146, 245, 214)))
    draw(cv, rrect(-60, 700, 260, 960, 8), (255, 130, 160), w=10); draw(cv, rrect(700, 700, 1020, 960, 8), (255, 130, 160), w=10)
    for x in (230, 730): draw(cv, ell(x, 830, 12, 12), WHITE, w=5)
    ground(cv, 1500, (150, 90, 240), (110, 60, 200))
    for j in range(5):
        for i in range(12):
            if (i + j) % 2: cv.drawRect(skia.Rect(-120 + i * 110, 1500 + j * 110, -10 + i * 110, 1610 + j * 110), fillp((226, 206, 255)))


def darkroom(cv, t):
    """Midnight-blue living room with one green spotlight on the stranger."""
    sky(cv, (24, 26, 92), (48, 44, 140), 0, 1620); ground(cv, 1600, (70, 40, 130), (40, 22, 90))
    cv.drawPath(poly([(640, -100), (820, -100), (1050, 1900), (430, 1900)]), fillp((190, 255, 170), 70)); cv.drawPath(ell(740, 1890, 330, 70), fillp((210, 255, 190), 120))
    string_lights(cv, t, [(-100, 640), (470, 720), (1180, 640)], sag=60)


def carl(sweater=False, face=False):
    """Carl: a big cactus in a pot, two arms up, Santa hat. Origin at the pot's base."""
    def f(cv, t):
        sw = 2.2 * math.sin(t * 2.2); cv.save(); cv.rotate(sw)
        for sd, h in ((-1, -640), (1, -700)):
            for w, c in ((138, INK), (118, GREEN)):
                p = skia.Path(); p.moveTo(0, -380); p.lineTo(sd * 170, -390); p.quadTo(sd * 225, -395, sd * 225, -470); p.lineTo(sd * 225, h); cv.drawPath(p, strokep(c, w))
        draw(cv, rrect(-122, -860, 122, -130, 120), GREEN, w=12)
        for x in (-62, 0, 62): cv.drawPath(poly([(x, -780 + abs(x)), (x, -160)], close=False), strokep(GREEN_D, 9))
        r = random.Random(3)
        for i in range(44):
            x, y = r.uniform(-112, 112), r.uniform(-800, -170); cv.drawPath(poly([(x - 13, y - 13), (x, y), (x + 13, y - 13)], close=False), strokep((255, 255, 220), 6))
        for sd, h in ((-1, -640), (1, -700)):
            for i in range(9): y = h - 30 + i * 32; s2 = 1 if i % 2 else -1; x = sd * 225 + s2 * 56; cv.drawPath(poly([(x, y), (x + s2 * 30, y - 12)], close=False), strokep((255, 255, 220), 7))
        if sweater:
            draw(cv, rrect(-138, -560, 138, -130, 40), RED, w=12)
            for sd, h in ((-1, -560), (1, -620)):
                for w, c in ((156, INK), (134, RED)):
                    p = skia.Path(); p.moveTo(sd * 90, -380); p.lineTo(sd * 170, -390); p.quadTo(sd * 225, -395, sd * 225, -470); p.lineTo(sd * 225, h); cv.drawPath(p, strokep(c, w))
                draw(cv, rrect(sd * 225 - 80, h - 72, sd * 225 + 80, h - 22, 18), WHITE, w=9)
            cv.drawRect(skia.Rect(-128, -470, 128, -320), fillp(RED))
            for i in range(6): cv.drawPath(poly([(-120 + i * 42, -250), (-99 + i * 42, -290), (-78 + i * 42, -250)], close=False), strokep(WHITE, 10))
            heart(cv, 0, -420, 1.1); draw(cv, rrect(-142, -590, 142, -530, 22), WHITE, w=9)
        if face:
            for sd in (-1, 1): draw(cv, ell(sd * 46, -690, 24, 30), WHITE, w=7); draw(cv, ell(sd * 46 + 4, -686, 10, 14), INK, w=0)
            cv.drawPath(poly([(-28, -630), (0, -616), (28, -630)], close=False), strokep(INK, 9))
        dy = 12 * math.sin(t * 3); draw(cv, blob([(-120, -815), (-70, -960), (40, -1020), (190, -930 + dy), (220, -860 + dy), (130, -880), (118, -815)]), RED, w=10); draw(cv, rrect(-140, -842, 140, -780, 30), WHITE, w=9); draw(cv, ell(222, -850 + dy, 36, 36), WHITE, w=8)
        cv.restore(); draw(cv, poly([(-170, -190), (170, -190), (130, 0), (-130, 0)]), (230, 110, 60), w=12); draw(cv, rrect(-190, -220, 190, -160, 12), (250, 140, 80), w=11)
    return f


def badge(cv, s, w=230, c=YELLOW, size=80):
    draw(cv, rrect(-w, -56, w, 56, 16), c, w=10); text(cv, s, 0, 4, size, INK)


D = [2.5, 2.8, 2.8, 2.6, 2.8, 2.9, 3.0, 4.1]


def s0():
    """Mid-hug: baby Mochi is stuck to Kenji's head."""
    k = Human(YOUNG, 560, 1900, 1.12, seed=.4); k.z = 3; k.at(-1, pose="flail", expr="shout", talk=9); k.look.k = [(0, (-.9, -.1)), (9, (-.9, -.1))]; k.rot.k = [(i * .2, 6 if i % 2 else -5) for i in range(16)]; k.x.k = [(0, 560), (.6, 620), (1.3, 500), (2.5, 560)]; k.walks = [(0, 9)]
    c = Cat(0, 0, .78, flip=True, seed=.3); c.at(-1, expr="happy"); c.rot.k = [(0, 16)]
    def cling(cv, a, b, t):
        sq = 1 + .05 * math.sin(t * 12); cv.save(); cv.translate(-205, -480); cv.scale(sq, 2 - sq); c.render(cv, t); cv.restore()
        for p, q, r in (((-120, -620), (-30, -770), (80, -700)), ((-150, -520), (-70, -430), (40, -440))): tube(cv, p, q, r, 52, CAT_C); draw(cv, ell(r[0], r[1], 36, 30), WHITE, w=6)
    k.prop.set(-9, cling)
    T = Prop(lambda cv, t: xmas_tree(cv, t, 0, 0, .95), x=900, y=1640, z=1); T.rot.k = [(0, 0), (.4, 8), (.8, -4), (1.2, 5), (2.5, 0)]
    fl = []
    for i in range(6):
        col = [(255, 60, 90), (60, 200, 255), YELLOW][i % 3]; q = Prop(lambda cv, t, col=col: (draw(cv, ell(0, 0, 44, 44), col, w=8), draw(cv, rrect(-12, -60, 12, -40, 4), WHITE, w=5)), x=0, y=0, z=5); a = -.25 + i * .3
        q.hidden = [(-9, a), (a + .8, 99)]; q.x.k = [(a, 860), (a + .8, 80 + 170 * i)]; q.y.k = [(a, 1300), (a + .3, 900 + 40 * i), (a + .8, 1900)]; fl.append(q)
    return Scene(D[0], bg=[(.9, den)], actors=[T, k, hearts(-2, n=7, z=2)] + fl, fg=[], vig=0, cam=Cam((480, 1200, 1.12), (500, 1190, 1.0), shake=(0, .5, 14)),
                 items=[dict(big("THIS CAT HUGGED EVERYONE.", 0, 345, 170), pop=False), dict(cap("(until THE INCIDENT.)", 0, 485, 66, bg=WHITE), pop=False)])


def s1():
    """The mailman. For 9 hours."""
    T = 1.3
    g = Human(MAIL, 430, 2010, 1.02, seed=.9); g.z = 3; g.at(-1, pose="flail", expr="shout", talk=1.1).at(T, pose="idle", expr="neutral"); g.rot.k = [(i * .16, 5 if i % 2 else -5) for i in range(8)] + [(T, 0), (9, 0)]
    c = Cat(0, 0, .74, seed=.3); c.at(-1, expr="happy")
    def hat(cv, a, b, t):
        k = min(1, max(0, t / .22)); 
        if t >= T:
            h = min(1, (t - T) * 2.2)
        cv.save(); cv.translate(lerp(500, 0, k), lerp(-1000, -668, k)); c.render(cv, t); cv.restore()
        if k >= 1:
            for sd in (-1, 1): tube(cv, (sd * 80, -800), (sd * 190, -720), (sd * 140, -560), 50, CAT_C); draw(cv, ell(sd * 138, -556, 34, 32), WHITE, w=6)
        if t >= T:
            for sd in (-1, 1): draw(cv, blob([(sd * 90, -330), (sd * 190, -330), (sd * 170, -300), (sd * 100, -300)]), WHITE, w=6)
            draw(cv, rrect(-105, -452, 105, -424, 12), WHITE, w=6)
    g.prop.set(-9, hat)
    L = []
    def letter(cv, t): draw(cv, rrect(-64, -42, 64, 42, 5), WHITE, w=8); cv.drawPath(poly([(-60, -38), (0, 12), (60, -38)], close=False), strokep(INK, 6)); draw(cv, ell(0, 6, 13, 13), RED, w=0)
    for i in range(16):
        q = Prop(letter, x=0, y=0, z=4 if i % 2 else 2); a = .2 + (i % 8) * .05; tx = 40 + (i * 173) % 860; q.hidden = [(-9, a)]; q.x.k = [(a, 430), (a + .7, tx)]; q.y.k = [(a, 1500), (a + .3, 950 + 30 * (i % 6)), (a + .9, 1900 + 14 * (i % 5))]; q.rot.k = [(a, 0), (a + .9, 360 + 25 * (i % 5 - 2))]; L.append(q)
    def clock(cv, t):
        draw(cv, ell(0, 0, 130, 130), WHITE, w=14); u = max(0, t - T)
        for i in range(12): a = i * math.pi / 6; cv.drawPath(ell(104 * math.cos(a), 104 * math.sin(a), 8, 8), fillp(INK))
        for L_, sp, w in ((56, 4.4, 15), (88, 53, 10)): a = min(u, 1.07) * sp - 1.57; cv.drawPath(poly([(0, 0), (L_ * math.cos(a), L_ * math.sin(a))], close=False), strokep(INK if w > 10 else RED, w))
    ck = Prop(clock, x=815, y=1000, s=1.0, z=6); ck.hidden = [(-9, T)]; ck.rot.k = [(i * .12, 5 if i % 2 else -5) for i in range(28)]
    def drift(cv, t):
        if t > T: h = 130 * min(1, (t - T) / 1.0); draw(cv, blob([(-900, 60), (-420, -h * .7), (0, -h), (460, -h * .8), (900, 60)]), WHITE, w=9)
    return Scene(D[1], bg=[(.85, street)], actors=[g, ck, Prop(drift, x=430, y=1990, z=5)] + L, fg=[SNF], vig=0, cam=Cam((480, 1230, 1.0), (475, 1220, 1.08), shake=(.2, .6, 16)),
                 items=[big("HE HUGGED THE MAILMAN.", 0, 385, 190, until=T), big("FOR 9 HOURS.", T, 385, 230, YELLOW), cap('"I have a ROUTE."', T + .55, 545, 72, bg=WHITE)])


def s2():
    """Christmas dinner is a hug as well."""
    T = 1.15
    m = Human(MOMY, 470, 1800, 1.18, seed=.6); m.z = 2; m.at(-1, pose="tray", expr="joy", talk=.9).at(T, expr="shock").at(T + .75, expr="smile", talk=.9); m.look.k = [(0, (0, .6)), (9, (0, .9))]
    c = Cat(470, 1665, .78, seed=.3); c.z = 4; c.at(-1, expr="happy").at(T + .2, expr="neutral").at(T + .75, expr="happy"); c.hidden = [(-9, T)]
    def turkey(cv, t):
        draw(cv, ell(0, 16, 350, 56), (235, 240, 250), w=12); draw(cv, ell(0, 6, 290, 36), (190, 200, 225), w=0)
        for sd in (-1, 1): draw(cv, ell(sd * 250, -40, 60, 34), (220, 130, 50), w=9); draw(cv, ell(sd * 312, -56, 24, 20), WHITE, w=7)
        draw(cv, blob([(-235, 10), (-220, -150), (-90, -240), (90, -240), (220, -150), (235, 10)]), (232, 140, 56), w=12); cv.drawPath(ell(-90, -150, 60, 26), fillp((255, 196, 120)))
    tk = Prop(turkey, x=470, y=1700, z=5); tk.y.k = [(i * .18, 1700 + (12 if i % 2 else 0)) for i in range(17)]
    def lid(cv, t): draw(cv, blob([(-330, 0), (-300, -230), (-110, -380), (110, -380), (300, -230), (330, 0)]), (200, 215, 245), w=13); draw(cv, ell(0, -410, 40, 34), YELLOW, w=10); cv.drawPath(ell(-150, -220, 34, 80), fillp(WHITE, 190))
    ld = Prop(lid, x=470, y=1690, s=.84, z=7); ld.y.k = [(0, 1690), (T - .05, 1690), (T + .25, 380), (9, 380)]; ld.rot.k = [(i * .12, 3 if i % 2 else -3) for i in range(9)] + [(T - .05, 0), (T + .25, 60)]; ld.hidden = [(T + .25, 99)]
    def steam(cv, t):
        if t < T: return
        for i in range(5): u = (t * .7 + i / 5) % 1; cv.drawPath(ell(140 + i * 165 + 24 * math.sin(t * 4 + i), 1380 - 420 * u, 46 + 30 * u, 46 + 30 * u), fillp(WHITE, int(170 * (1 - u))))
    return Scene(D[2], bg=[(.85, kitchen)], actors=[m, c, tk, Arms(c, (215, -60), (-215, -60), 6), ld, Prop(steam, x=0, y=0, z=3), pow_(T, 470, 1400, 1.8)], vig=0, cam=Cam((475, 1220, 1.0), (475, 1250, 1.1), shake=(T, T + .3, 14)),
                 items=[big("DINNER IS READY!", 0, 385, 210, until=T), big("HE HUGGED DINNER.", T, 385, 210, YELLOW), cap('MOM: "so... SOUP?"', T + .75, 545, 72, bg=WHITE)])


def s3():
    """Yes, the pigeon too."""
    T = 1.25
    c = Cat(330, 1900, 1.35, seed=.3); c.z = 3; c.at(-1, expr="happy"); c.rot.k = [(i * .35, 7 if i % 2 else 1) for i in range(10)]
    p = Pigeon(660, 1900, 1.75, flip=True, seed=.4); p.z = 4; p.flap = [(0, .5), (T, T + .4)]; p.rot.k = [(i * .35, -7 if i % 2 else 0) for i in range(10)]
    def scarf(cv, t): cv.drawPath(poly([(330, 1560), (450, 1600), (580, 1575)], close=False), strokep(INK, 66)); cv.drawPath(poly([(330, 1560), (450, 1600), (580, 1575)], close=False), strokep(RED, 48))
    def frame_(cv, t):
        if t < T: return
        u = min(1, (t - T) * 6); cv.save(); cv.translate(475, 1430); cv.scale(1.25 - .25 * u, 1.25 - .25 * u); cv.rotate(-3)
        o = skia.Path(); o.addRect(skia.Rect(-1500, -1500, 1500, 1500)); o.addRect(skia.Rect(-420, -600, 420, 480)); o.setFillType(skia.PathFillType.kEvenOdd); cv.drawPath(o, fillp((255, 120, 170)))
        for q, w in ((-450, 0),): draw(cv, rrect(-440, -620, 440, 500, 10), None, w=12); cv.drawPath(rrect(-462, -642, 462, 522, 14), strokep(WHITE, 34)); cv.drawPath(rrect(-484, -664, 484, 544, 14), strokep(INK, 10))
        for i in range(7): heart(cv, -420 + i * 140, 540, .6)
        cv.restore()
        if t < T + .12: cv.drawRect(skia.Rect(-500, 0, 1500, 2000), fillp(WHITE, int(255 * (1 - (t - T) / .12))))
    return Scene(D[3], bg=[(.6, rays((60, 190, 255), (130, 220, 255)))], actors=[c, p, Arms(c, (330, -200), None, 5), hearts(0, T, z=2), Prop(frame_, x=0, y=0, z=9)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1230, 1.06)),
                 items=[big("EVEN THE PIGEON?!", 0, 385, 210, until=T), big("THEY WERE BFFs.", T, 385, 230, YELLOW)])


def s4():
    """A stranger with his arms wide open."""
    T = 1.35
    q = Prop(carl(), x=735, y=1890, s=.98, z=3)
    c = Cat(210, 1930, .72, seed=.3); c.z = 5; c.at(-1, expr="shock").at(.7, expr="neutral").at(T, expr="happy"); c.look.k = [(0, (1, -.6)), (9, (1, -.6))]
    c.x.k = [(0, 210), (T, 210), (D[4], 520)]; c.y.k = [(0, 1930), (T - .2, 1930), (T, 1950), (T + .8, 1480), (D[4], 1440)]; c.rot.k = [(0, 0), (T, 0), (T + .5, 14), (9, 18)]; c.s.k = [(0, .72), (T, .72), (D[4], .95)]
    k = Human(YOUNG, 170, 2060, .85, seed=.4); k.z = 4; k.x.k = [(0, -300), (T + .1, -300), (T + .6, 160), (9, 200)]; k.at(-1, pose="flail", expr="shout", talk=9); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]; k.walks = [(T, 9)]
    return Scene(D[4], bg=[(.85, darkroom)], actors=[q, c, Arms(c, (270, -330), (-270, -330), 6), k], vig=60, cam=Cam((520, 1230, 1.0), (560, 1250, 1.14)),
                 items=[big("THEN HE MET CARL.", 0, 385, 210, until=T), cap("(his arms were OPEN.)", .55, 545, 66, bg=WHITE, until=T), big('"NOOOOOO!"', T, 385, 250, RED)])


def s5():
    """Carl is a cactus."""
    T = 1.2
    c = Cat(470, 1900, 1.7, seed=.3); c.z = 3; c.at(-1, expr="shock").at(T, expr="stare"); c.rot.k = [(i * .06, 4 if i % 2 else -4) for i in range(19)] + [(T, 0), (9, 0)]
    r = random.Random(8); N = [(r.uniform(-150, 150), r.uniform(-430, -30), r.uniform(-60, 60)) for _ in range(64)]
    def needles(cv, t):
        cv.save(); cv.translate(470, 1900); cv.rotate(c.rot(t)); cv.scale(1.7, 1.7)
        for i, (x, y, a) in enumerate(N):
            if t > T + .5 + i * .022: continue
            if abs(abs(x) - 66) < 44 and abs(y + 340) < 48: continue
            an = math.atan2(y + 220, x) ; dx, dy = 62 * math.cos(an), 62 * math.sin(an); cv.drawPath(poly([(x, y), (x + dx, y + dy)], close=False), strokep(INK, 11)); cv.drawPath(poly([(x, y), (x + dx, y + dy)], close=False), strokep((180, 255, 120), 5))
        cv.restore()
    k = Human(YOUNG, 900, 2080, .95, flip=True, seed=.4); k.z = 5; k.hidden = [(-9, T)]; k.at(-1, pose="tweeze", expr="sad"); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]
    def tw(cv, a, b, t):
        for d in (-1, 1): cv.drawPath(poly([a, (a[0] + 130, a[1] - 40 + d * (12 + 12 * math.sin(t * 24)))], close=False), strokep(INK, 22)); cv.drawPath(poly([a, (a[0] + 130, a[1] - 40 + d * (12 + 12 * math.sin(t * 24)))], close=False), strokep((220, 230, 250), 11))
    k.prop.set(-9, tw)
    def cnt(cv, t): badge(cv, f"{max(0, min(417, int((t - T) * 270)))} / 417", 250, WHITE, 92)
    ct = Prop(cnt, x=230, y=1000, s=.85, z=7); ct.hidden = [(-9, T)]; ct.rot.k = [(0, -6)]
    a, b = rays((255, 60, 70), (255, 120, 90)), rays((150, 120, 240), (180, 156, 255))
    return Scene(D[5], bg=[(.6, lambda cv, t: (a if t < T else b)(cv, t))], actors=[c, Prop(needles, x=0, y=0, z=4), k, ct, pow_(0, 470, 1450, 2.4)], vig=0, cam=Cam((475, 1230, 1.06), (475, 1220, 1.0), shake=(0, .6, 26)),
                 items=[big("CARL IS A CACTUS.", 0, 385, 215, until=T), big("417 NEEDLES.", T, 385, 230, YELLOW), cap("he never hugged AGAIN.", T + .7, 545, 66, bg=WHITE)])


def s6():
    """Today: ten years without a hug. Mom has an idea."""
    T = 1.7
    k = Human(KENJI, 285, 1990, 1.1, seed=.4); k.z = 3; k.at(-1, pose="open", expr="joy").at(.75, pose="beg", expr="sad"); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]; k.x.k = [(0, 170), (.5, 310), (.8, 250), (9, 250)]
    c = Cat(770, 1960, 1.1, hat="santa", acc=("glasses",), seed=1.0); c.z = 4; c.at(-1, expr="stare")
    arm = Arms(c, None, (-250, -420), 6); arm.hidden = [(-9, .42), (T, 99)]
    m = Human(MOM, 470, 2010, 1.2, seed=.6); m.z = 7; m.hidden = [(-9, T)]; m.at(-1, pose="cheer", expr="joy", talk=3); m.y.k = [(0, 2900), (T, 2900), (T + .28, 1970), (T + .4, 2010), (9, 2010)]
    def swt(cv, a, b, t):
        cv.save(); cv.translate(0, -745); cv.scale(1.1, 1.1)
        draw(cv, blob([(-150, -110), (150, -110), (160, 60), (140, 150), (-140, 150), (-160, 60)]), RED, w=10)
        for sd in (-1, 1): draw(cv, rrect(sd * 190 - 52, -250, sd * 190 + 52, -20, 26), RED, w=10); draw(cv, rrect(sd * 190 - 62, -270, sd * 190 + 62, -225, 14), WHITE, w=8)
        draw(cv, rrect(-92, -140, 92, -92, 18), WHITE, w=8); text(cv, "CARL", 0, 20, 120, WHITE); cv.restore()
        for q in (a, b): draw(cv, ell(q[0], q[1], 30, 30), MOM["skin"], w=6)
    m.prop.set(-9, swt)
    a, b = rays((40, 90, 220), (70, 130, 250)), rays((20, 180, 140), (80, 220, 170))
    return Scene(D[6], bg=[(.6, lambda cv, t: (a if t < T else b)(cv, t))], actors=[k, c, arm, m, pow_(T + .25, 470, 1200, 2.2)], vig=0, cam=Cam((475, 1220, 1.0), (475, 1220, 1.06), shake=(T + .2, T + .45, 12)),
                 items=[big("10 YEARS. 0 HUGS.", 0, 385, 215, until=T), cap('"no."', .6, 545, 90, bg=WHITE, until=T), big('MOM: "I KNITTED!"', T, 385, 215, YELLOW)])


def s7():
    """Loop: the same den, today. Carl gets the hug."""
    T = 1.5
    q = Prop(carl(True, True), x=660, y=1890, s=1.1, z=3)
    c = Cat(440, 1930, .84, hat="santa", acc=("glasses",), seed=1.0); c.z = 4; c.at(-1, expr="happy"); c.rot.k = [(i * .4, 9 if i % 2 else 3) for i in range(12)]
    k = Human(KENJI, 130, 1990, .92, seed=.4); k.z = 5; k.at(-1, pose="half", expr="joy").at(.5, expr="shock").at(T, expr="sad"); k.look.k = [(0, (.9, -.2)), (9, (.9, -.2))]; k.rot.k = [(0, 0), (T, 0), (T + .3, -5), (9, -5)]
    T_ = Prop(lambda cv, t: xmas_tree(cv, t, 0, 0, .95), x=900, y=1640, z=1)
    p = Pigeon(930, 1960, .85, flip=True, seed=.4); p.z = 6; p.x.k = [(0, 1300), (T, 1300), (T + .6, 850), (9, 850)]; p.walks = [(T, T + .6)]; p.flap = [(T + .7, T + 1.2)]
    return Scene(D[7], bg=[(.9, den)], actors=[T_, q, c, Arms(c, (330, -330), None, 7), k, p, hearts(0, z=2)], vig=0, cam=Cam((500, 1190, 1.0), (480, 1200, 1.1)),
                 items=[big("HE HUGGED CARL.", 0, 335, 215), dict(CS(["(Kenji is still waiting.)"], .9, 480, 62, bg=WHITE), until=2.6), CS(["WHO GETS YOUR", "CHRISTMAS HUG?"], 2.6, 525, 60, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def purr(m, t, d=.9, g=.4):
    tt = np.arange(int(d * music.SR)) / music.SR; m._add(np.sin(2 * np.pi * 92 * tt) * (.55 + .45 * np.sin(2 * np.pi * 25 * tt)) * np.sin(np.pi * tt / d) * .6, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="jolly", bpm=218)
    m.cue("jingle_bells", s[1], s[1] + 1.25, style="triumph", bpm=214)
    m.cue("silent_night", s[1] + 1.35, s[2], style="musicbox", bpm=150)
    m.cue("we_wish_you", s[2], s[2] + 1.1, style="triumph", bpm=206)
    m.cue("we_wish_you", s[2] + 1.2, s[3], style="sneaky", bpm=190)
    m.cue("joy_to_the_world", s[3], s[4], style="jolly", bpm=200)
    m.cue("carol_of_the_bells", s[4], s[5], style="tension", bpm=176)
    m.cue("god_rest_ye", s[5] + .5, s[5] + 1.15, style="tension", bpm=200)
    m.cue("silent_night", s[5] + 1.2, s[6], style="musicbox", bpm=132, minor=True)
    m.cue("jingle_bells", s[6], s[6] + 1.6, style="sneaky", bpm=168, minor=True)
    m.cue("joy_to_the_world", s[6] + 1.7, s[7], style="triumph", bpm=214)
    m.cue("deck_the_halls", s[7], end, style="jolly", bpm=218)
    meow(m, .1, .6); purr(m, .7, 1.4); m.sfx("slam", .05, .6)
    for i in range(6): m.sfx("pop", .3 + i * .3, .3)
    m.sfx("slam", s[1] + .22, .8); meow(m, s[1] + .25, .6); m.sting(s[1] + 1.3, "ding", .6); purr(m, s[1] + 1.5, 1.1)
    m.sting(s[2] + 1.15, "chime", .7); m.sfx("pop", s[2] + 1.15, .6); meow(m, s[2] + 1.35, .6)
    coo(m, s[3] + .3, .5); purr(m, s[3] + .5, .8); m.sfx("pop", s[3] + 1.25, .8); m.sting(s[3] + 1.3, "ding", .6); coo(m, s[3] + 1.6, .5)
    m.sting(s[4] + .1, "question", .7); m.sfx("whoosh", s[4] + 1.4, .7); meow(m, s[4] + 1.5, .6)
    m.sfx("boom", s[5], 1.0); m.sfx("slam", s[5] + .02, .9); meow(m, s[5] + .12, 1.0)
    for i in range(14): m.sfx("pop", s[5] + 1.7 + i * .08, .28)
    m.sfx("thud", s[6] + .45, .7); m.sting(s[6] + .7, "sad", .5); m.sfx("slam", s[6] + 1.95, .7); m.sting(s[6] + 1.95, "fanfare", .5)
    meow(m, s[7] + .2, .6); purr(m, s[7] + .5, 1.8); coo(m, s[7] + 2.2, .4); m.sting(s[7] + 2.6, "ding", .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep80", scenes, score, check="--check" in sys.argv)
