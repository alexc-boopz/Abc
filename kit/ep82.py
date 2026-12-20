import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo
from ep80 import hearts, purr

# Part 82: 3 BIRDS CALL HIM DAD. FORMAT: You decide. The pigeon's chicks imprint on Kenji: pizza, bedtime, a "predator",
# a flying lesson, then the real dad comes back from getting bread. Who keeps the kids? A or B.

SNA, SNB = Snow(90, seed=82), Snow(60, seed=83)
POSES["wingu"] = ((330, -640), (330, -640)); POSES["wingd"] = ((310, -250), (310, -250)); POSES["arms"] = ((290, -460), (290, -460))
BARK, TWIG = (150, 82, 60), (240, 180, 90)


class Sit(Human):
    """A human sitting in a nest: nothing is drawn below y = cut."""
    cut = 1800
    def render(self, cv, t):
        cv.save(); cv.clipRect(skia.Rect(-900, -900, 2200, self.cut)); super().render(cv, t); cv.restore()


class Chick(Actor):
    """Round baby pigeon, about 230*s px tall, origin at the feet. k: 0 tuft, 1 glasses, 2 bow."""
    def __init__(self, x, y, s, k=0, flip=False, z=5, loud=True):
        super().__init__(x, y, s, flip); self.k, self.z, self.loud, self.expr = k, z, loud, Steps("open")
    def draw(self, cv, t):
        k = self.k; col = [(255, 222, 70), (255, 170, 190), (150, 225, 255)][k]; e = self.expr(t)[0]; talk = self.loud if not self.talks else self.talking(t)
        walk = self.walking(t); cv.translate(0, -16 * abs(math.sin(t * (16 if walk else 9) + k * 1.3)) if (talk or walk) else 0)
        for d in (-1, 1): cv.drawPath(poly([(d * 34, -40), (d * 34, -4), (d * 34 + 24, -2)], close=False), strokep((255, 120, 50), 12))
        f = 34 * math.sin(t * 26 + k) if (talk or walk) else 4
        for d in (-1, 1): draw(cv, poly([(d * 78, -140), (d * 160, -120 - f), (d * 92, -78)]), shade(col, .85), w=8)
        draw(cv, ell(0, -118, 104, 104), col, w=10); cv.drawPath(ell(0, -84, 62, 52), fillp(WHITE, 170))
        for d in (-1, 0, 1): cv.drawPath(poly([(0, -215), (d * 26, -258 + abs(d) * 14)], close=False), strokep(INK, 10))
        for d in (-1, 1):
            if e == "sleep": cv.drawPath(poly([(d * 46 - 20, -140), (d * 46, -130), (d * 46 + 20, -140)], close=False), strokep(INK, 9))
            else:
                draw(cv, ell(d * 46, -144, 27, 30), WHITE, w=7); draw(cv, ell(d * 40, -142, 14, 17), INK, w=0); cv.drawPath(ell(d * 40 + 5, -149, 5, 6), fillp(WHITE))
                if e == "angry": cv.drawPath(poly([(d * 78, -190), (d * 22, -172)], close=False), strokep(INK, 11))
        if k == 1: [cv.drawPath(ell(d * 46, -144, 38, 38), strokep((230, 40, 80), 9)) for d in (-1, 1)]
        if k == 2: draw(cv, poly([(0, -222), (-58, -256), (-58, -190)]), RED, w=7); draw(cv, poly([(0, -222), (58, -256), (58, -190)]), RED, w=7); draw(cv, ell(0, -222, 15, 15), YELLOW, w=6)
        o = (22 + 20 * math.sin(t * 24 + k * 2)) if talk else 2
        if talk: draw(cv, ell(0, -92, 26, 12 + o * .7), (190, 30, 60), w=7)
        draw(cv, poly([(-32, -104), (32, -104), (0, -128 - o * .3)]), (255, 140, 40), w=7); draw(cv, poly([(-26, -94 + o * .6), (26, -94 + o * .6), (0, -72 + o)]), (255, 140, 40), w=7)


def twigs(w, h, seed, front=True):
    def f(cv, t):
        r = random.Random(seed)
        draw(cv, blob([(-w, -h * .55), (-w * .86, h * .4), (0, h * .75), (w * .86, h * .4), (w, -h * .55), (0, -h * .2)]), (176, 104, 56) if front else (110, 60, 44), w=12)
        for i in range(60 if front else 20):
            u = r.uniform(-.92, .92); x = u * w; y = lerp(-h * .3, h * .5 * (1 - u * u) + 10, r.random()); cv.drawPath(poly([(x - 62, y - r.uniform(-30, 30)), (x + 62, y + r.uniform(-30, 30))], close=False), strokep([TWIG, (214, 140, 70), (120, 66, 44)][i % 3], 10))
        if front:
            for i in range(9): x = -w * .85 + i * w * .212; c = [(255, 60, 90), (60, 200, 255), YELLOW][(i + int(t * 4)) % 3]; glow(cv, x, h * .12 + 40 * math.cos(x / w * 1.5), 50, c, 170); draw(cv, ell(x, h * .12 + 40 * math.cos(x / w * 1.5), 20, 25), c, w=6)
    return f


def treetop(cv, t):
    """High up a snowy tree at a candy-pink sunrise: frame 1 and the last shot."""
    sky(cv, (255, 120, 170), (255, 226, 150), 100, 1700); draw(cv, ell(800, 900, 190, 190), (255, 246, 190), w=0); clouds(cv, t, 720, WHITE, 190, 26)
    for x, y, s in ((-60, 1700, 1.2), (260, 1780, .8), (700, 1770, .9), (1050, 1700, 1.2)): draw(cv, poly([(x - 200 * s, 2500), (x, y - 420 * s), (x + 200 * s, 2500)]), (120, 90, 190), w=0); draw(cv, poly([(x - 62 * s, y - 290 * s), (x, y - 420 * s), (x + 62 * s, y - 290 * s), (x, y - 320 * s)]), WHITE, w=0)
    cv.drawRect(skia.Rect(-600, 1740, 1700, 2600), fillp((120, 90, 190)))
    tube(cv, (1050, 2100), (900, 1500), (1010, 300), 170, BARK, ow=10); tube(cv, (1000, 1700), (500, 1860), (-200, 1760), 110, BARK, ow=10)
    for p in (((960, 900), (800, 820), (690, 860), 44), ((980, 640), (860, 600), (770, 620), 36)): tube(cv, *p, BARK, ow=8)
    for x, y in ((700, 846), (780, 610), (-60, 1720), (900, 1660)): draw(cv, ell(x, y, 74, 24), WHITE, w=7)
    SNA(cv, t)


def nightnest(cv, t):
    sky(cv, (20, 30, 110), (70, 60, 190), 0, 1920); stars(cv, t, 80, 5, 1500); moon(cv, 760, 800, 120)
    tube(cv, (-300, 1890), (500, 1980), (1300, 1860), 130, (90, 52, 80), ow=10); SNB(cv, t)


def bushes(cv, t):
    """Mint forest, aqua light, red berries."""
    sky(cv, (60, 220, 200), (210, 255, 220), 0, 1600)
    for x in range(-100, 1200, 190): draw(cv, poly([(x - 150, 1560), (x, 900 + (x * 7) % 160), (x + 150, 1560)]), (30, 160, 140), w=0)
    ground(cv, 1540, WHITE, (190, 235, 250)); SNA(cv, t)


def pizza(cv, t):
    draw(cv, poly([(-190, -110), (190, -110), (0, 230)]), (255, 205, 70), w=11); draw(cv, rrect(-212, -160, 212, -96, 30), (214, 130, 60), w=11)
    for x, y in ((-80, -40), (70, -30), (0, 70)): draw(cv, ell(x, y, 36, 34), (230, 50, 50), w=7)


def blanket(cv, t):
    p = blob([(-400, -40), (-200, -100), (60, -80), (330, -110), (430, 0), (420, 200), (-410, 200)]); draw(cv, p, (235, 50, 90), w=12); cv.save(); cv.clipPath(p)
    for x in range(-400, 440, 110): cv.drawPath(poly([(x, -150), (x, 220)], close=False), strokep((255, 190, 200), 16))
    for y in range(-60, 220, 90): cv.drawPath(poly([(-450, y), (450, y)], close=False), strokep((255, 190, 200), 16))
    cv.restore(); draw(cv, p, None, w=12)


def zzz(cv, t):
    for i in range(3): u = (t * .6 + i / 3) % 1; text(cv, "Z", 690 + 130 * u, 1170 - 190 * u, 80 + 70 * u, WHITE, stroke=12)


def shades(p):
    """Sunglasses, suitcase tag and bread for the pigeon's big return."""
    def f(cv, t):
        cv.save(); cv.translate(p.x(t), p.y(t)); s = p.s(t); cv.scale(-s if p.flip(t)[0] else s, s); cv.translate(70, -232)
        draw(cv, rrect(-6, -32, 62, 8, 12), INK, w=5); cv.drawPath(poly([(-50, -22), (0, -20)], close=False), strokep(INK, 9)); cv.drawPath(poly([(10, -22), (26, -6)], close=False), strokep(WHITE, 6))
        cv.restore()
    return Prop(f, x=0, y=0, z=p.z + .1)


def case(cv, t):
    cv.drawPath(rrect(-50, -250, 50, -170, 20), strokep(INK, 22)); draw(cv, rrect(-160, -200, 160, 0, 24), (40, 190, 190), w=11); draw(cv, ell(-70, -110, 44, 44), YELLOW, w=7); draw(cv, rrect(0, -140, 120, -70, 8), WHITE, w=7); text(cv, "BALI", 60, -88, 44, RED)
def loaf(cv, t):
    draw(cv, blob([(-150, 0), (-130, -60), (0, -84), (130, -60), (150, 0), (0, 22)]), (232, 160, 80), w=10)
    for x in (-70, 0, 70): cv.drawPath(poly([(x - 18, -66), (x + 18, -26)], close=False), strokep((255, 226, 170), 13))


def nest(x, y, w=430, h=200, z=5, dz=-3):
    return [Prop(twigs(w, h * .9, 3, False), x=x, y=y - 60, z=z + dz), Prop(twigs(w, h, 7), x=x, y=y, z=z)]


D = [2.6, 2.7, 3.0, 3.2, 2.9, 3.0, 2.2, 4.2]


def crew(x0, y, s, z=4, dx=0):
    return [Chick(x0 + i * dx, y, s, i, z=z) for i in range(3)]


def s0():
    """He is in a nest. They are hungry."""
    k = Sit(KENJI, 480, 2080, 1.08, seed=.4); k.z = 3; k.at(-1, pose="panic", expr="shock", talk=9); k.rot.k = [(i * .2, 4 if i % 2 else -4) for i in range(16)]; k.look.k = [(0, (-.8, .3)), (1.2, (.8, .2)), (9, (.8, .2))]
    a, b, c = Chick(150, 1730, 1.05, 0, z=4), Chick(800, 1730, 1.05, 1, z=4), Chick(480, 1165, .72, 2, z=6)
    for i, q in enumerate((a, b)): q.rot.k = [(j * .22, (12 if j % 2 else -8) * (1 - 2 * i)) for j in range(14)]
    return Scene(D[0], bg=[(.9, treetop)], actors=[k, a, b, c] + nest(475, 1760), vig=0, cam=Cam((480, 1230, 1.12), (480, 1200, 1.0), shake=(0, .4, 12)),
                 items=[dict(big("3 BIRDS CALL HIM DAD.", 0, 345, 195), pop=False), dict(cap("(he is NOT a bird.)", 0, 485, 66, bg=WHITE), pop=False)])


def s1():
    """Dinner: worms or pizza."""
    T = 1.25
    k = Human(KENJI, 475, 1990, 1.1, seed=.4); k.z = 3; k.at(-1, pose="think", expr="worried").at(T - .2, pose="cheer", expr="joy", talk=1.5); k.hidden = []
    def worm(cv, t):
        pts = [(x, 26 * math.sin(x * .03 + t * 12)) for x in range(-110, 111, 22)]; p = poly(pts, close=False); cv.drawPath(p, strokep(INK, 62)); cv.drawPath(p, strokep((255, 120, 150), 44)); hx, hy = pts[-1]; [draw(cv, ell(hx + d * 12, hy - 14, 10, 12), WHITE, w=4) for d in (-1, 1)]
    w = Prop(worm, x=700, y=1330, s=.95, z=6); w.hidden = [(T, 99)]; w.rot.k = [(0, -80), (9, -80)]
    p = Prop(pizza, x=475, y=1010, s=1.05, z=6); p.hidden = [(-9, T)]; p.y.k = [(T, 600), (T + .2, 1010), (9, 1010)]; p.rot.k = [(T + i * .12, 9 if i % 2 else -9) for i in range(14)]
    ch = [Chick(130, 1960, .95, 0, z=5), Chick(820, 1960, .95, 1, z=5), Chick(475, 2030, .95, 2, z=7)]
    ch[0].y.k = [(0, 1960), (T + .3, 1960), (T + .5, 1230), (9, 1230)]; ch[0].x.k = [(0, 130), (T + .3, 130), (T + .5, 190), (9, 200)]; ch[1].y.k = [(0, 1960), (T + .4, 1960), (T + .6, 1230), (9, 1230)]; ch[1].x.k = [(0, 820), (T + .4, 820), (T + .6, 760), (9, 790)]
    a, b = rays((60, 190, 90), (110, 220, 120)), rays((255, 120, 40), (255, 160, 70))
    return Scene(D[1], bg=[(.6, lambda cv, t: (a if t < T else b)(cv, t))], actors=[k, w, p, pow_(T + .15, 475, 1300, 1.8)] + ch, vig=0, cam=Cam((475, 1210, 1.0), (475, 1210, 1.07), shake=(T + .15, T + .5, 16)),
                 items=[big("THEY EAT WORMS.", 0, 385, 220, until=T), big("DAD EATS PIZZA.", T, 385, 220, YELLOW), cap('"now WE eat pizza."', T + .6, 545, 64, bg=WHITE)])


def s2():
    """Bedtime. For dad."""
    T = 1.45
    k = Sit(KENJI, 480, 2060, 1.1, seed=.4); k.z = 3; k.at(-1, pose="present", expr="joy", talk=1.1).at(1.05, pose="idle", expr="sleep"); k.rot.k = [(0, 0), (1.0, 0), (1.3, 9), (9, 11)]
    ch = [Chick(130, 1770, .9, 0, z=4, loud=False), Chick(800, 1770, .9, 1, z=4, loud=False), Chick(250, 1790, .8, 2, z=4.5, loud=False)]
    for q in ch: q.walks = [(T + .1, T + .7)]
    ch[0].x.k = [(0, 130), (T, 130), (T + .5, 200), (9, 200)]; ch[2].hidden = [(T + .2, 99)]
    c2 = Chick(590, 1190, .62, 2, z=6, loud=False); c2.hidden = [(-9, T + .2)]; c2.expr.set(T + .9, "sleep"); c2.rot.k = [(0, 10), (9, 12)]
    b = Prop(blanket, x=480, y=1640, s=.95, z=5); b.y.k = [(0, 2400), (T, 2400), (T + .35, 1620), (9, 1620)]
    z = Prop(zzz, x=0, y=0, z=8); z.hidden = [(-9, 1.3)]
    return Scene(D[2], bg=[(.7, nightnest)], actors=[k, b, c2, z] + ch + nest(475, 1780, z=5.5, dz=-3.5), vig=0, cam=Cam((475, 1200, 1.0), (490, 1230, 1.12)),
                 items=[big("HE SANG A LULLABY.", 0, 385, 210, until=T), big("HE FELL ASLEEP.", T, 385, 220, YELLOW), cap("(they tucked HIM in.)", T + .5, 545, 64, bg=WHITE)])


def s3():
    """The cat comes for a snack, and gets adopted."""
    T = 1.6
    c = Cat(-60, 1960, 1.05, flip=True, hat="santa", acc=("glasses",), seed=1.0); c.z = 5; c.at(-1, expr="smug").at(.95, expr="shock"); c.x.k = [(0, -100), (.75, 300), (9, 300)]; c.walks = [(0, .75)]; c.hidden = [(T, 99)]
    fk = Prop(lambda cv, t: (tube(cv, (0, 0), (0, -100), (0, -230), 26, (210, 220, 235)), [tube(cv, (d * 44, -330), (d * 44, -240), (0, -225), 18, (210, 220, 235)) for d in (-1, 0, 1)]), x=540, y=1700, s=1.0, z=6); fk.x.k = [(0, 140), (.75, 540), (9, 540)]; fk.rot.k = [(i * .2, 10 if i % 2 else 22) for i in range(12)]; fk.hidden = [(.95, 99)]
    ch = [Chick(1100, 1930 + 40 * i, .9, i, flip=True, z=4 + i) for i in range(3)]
    for i, q in enumerate(ch): q.walks = [(.7, T)]; q.x.k = [(0, 1150 + 120 * i), (.7, 1150 + 120 * i), (1.15, (720, 830, 600)[i]), (9, (720, 830, 600)[i])]; q.hidden = [(T, 99)]
    c2 = Cat(470, 1940, 1.1, flip=False, acc=("glasses",), seed=1.0); c2.z = 4; c2.hidden = [(-9, T)]; c2.at(-1, expr="stare")
    def beak(cv, t):
        x, y = BK; cv.save(); cv.translate(x, y); cv.rotate(3 * math.sin(t * 5)); draw(cv, poly([(-70, -44), (70, -44), (0, 70)]), (255, 150, 40), w=10); cv.drawPath(poly([(-44, -6), (44, -6)], close=False), strokep(INK, 7))
        cv.drawPath(poly([(-70, -38), (-190, -90)], close=False), strokep(INK, 7)); cv.drawPath(poly([(70, -38), (190, -90)], close=False), strokep(INK, 7)); cv.restore()
        [draw(cv, poly([(x + d, y - 290), (x + d * 1.8 - 10, y - 430 + abs(d)), (x + d + 34, y - 285)]), col, w=8) for d, col in ((-50, RED), (0, YELLOW), (50, (60, 190, 255)))]
    bk = Prop(beak, x=0, y=0, z=4.5); bk.hidden = [(-9, T)]
    d2 = [Chick(130, 1830, .9, 0, z=4.6), Chick(820, 1830, .9, 1, z=4.6), Chick(690, 1880, .75, 2, z=4.8)]
    for q in d2: q.hidden = [(-9, T)]
    nn = nest(475, 1850, 450, 190, z=5); [setattr(q, "hidden", [(-9, T)]) for q in nn]
    ray = rays((150, 60, 230), (185, 100, 250))
    return Scene(D[3], bg=[(.7, lambda cv, t: (bushes if t < T else ray)(cv, t))], actors=[c, fk, c2, bk, pow_(T, 470, 1400, 2.4)] + ch + d2 + nn, vig=0, cam=Cam((475, 1210, 1.0), (475, 1220, 1.06), shake=(T, T + .3, 14)),
                 items=[big("THE CAT WANTS A SNACK.", 0, 385, 200, until=T), big("HE GOT ADOPTED.", T, 385, 225, YELLOW), cap("(chick number 4.)", T + .6, 545, 68, bg=WHITE)])
BK = (464, 1655)


def s4():
    """Flying lesson."""
    T = 1.45
    k = Human(KENJI, 420, 1690, .95, seed=.4); k.z = 3; k.at(-1, expr="intense", talk=1.2); k.y.k = [(0, 1690), (T - .25, 1690), (T - .05, 1560), (T + .12, 1650), (T + .65, 1650), (T + .95, 3300), (9, 3300)]; k.x.k = [(0, 330), (T - .3, 330), (T, 640), (9, 660)]
    for i in range(7): k.pose.set(i * .2, "wingu" if i % 2 else "wingd")
    for i in range(6): k.pose.set(T + i * .1, "wingu" if i % 2 else "wingd")
    k.pose.set(T + .62, "wave"); k.expr.set(T - .1, "joy"); k.expr.set(T + .2, "shock"); k.expr.set(T + .5, "sad")
    def cliff(cv, t):
        sky(cv, (40, 130, 255), (190, 235, 255), 0, 1920); clouds(cv, t, 900, WHITE, 220, 40); clouds(cv, t * 1.3, 1500, WHITE, 230, 50, seed=3)
        for x in (760, 980): draw(cv, poly([(x - 120, 2100), (x, 1780), (x + 120, 2100)]), (30, 150, 120), w=8)
    def branch(cv, t): tube(cv, (-250, 1780), (200, 1690), (500, 1730), 100, BARK, ow=10); draw(cv, ell(60, 1690, 200, 24), WHITE, w=6)
    ch = [Chick(40 + 115 * i, 1700, .62, i, z=5) for i in range(3)]
    for q in ch: q.talks = [(0, T), (T + 1.0, 9)]; q.rot.k = [(0, 0), (T + .7, 0), (T + .95, 22), (9, 24)]
    def poof(cv, t):
        if t < T + 1.02: return
        u = min(1, (t - T - 1.02) / .9); [cv.drawPath(ell(660 + 190 * u * math.cos(i), 1850 + 80 * u * math.sin(i * 2) - 60 * u, 90 * (1 - u * .5), 80 * (1 - u * .5)), fillp(WHITE, int(255 * (1 - u)))) for i in range(9)]
    return Scene(D[4], bg=[(.8, cliff)], actors=[k, Prop(branch, x=0, y=0, z=2), Prop(poof, x=0, y=0, z=9)] + ch, vig=0, cam=Cam((475, 1200, 1.0), (500, 1230, 1.05), shake=(T + 1.02, T + 1.3, 26)),
                 items=[big("STEP 1: FLAP!", 0, 385, 230, until=T), big("STEP 2: ...OH.", T, 385, 230, RED, until=T + 1.02), big("STEP 2: DON'T.", T + 1.02, 385, 230, YELLOW)])


def s5():
    """The real dad."""
    T = 1.5
    p = Pigeon(480, 1900, 2.1, seed=.4); p.z = 4; p.x.k = [(0, -300), (.45, 400), (9, 420)]; p.walks = [(0, .45)]
    cs = Prop(case, x=800, y=1960, s=1.0, z=5); cs.y.k = [(0, 900), (.5, 900), (.7, 1960), (9, 1960)]; cs.hidden = [(-9, .5)]
    lf = Prop(loaf, x=850, y=1330, s=1.0, z=6); lf.hidden = [(-9, T)]; lf.y.k = [(T, 900), (T + .2, 1425), (9, 1425)]; lf.rot.k = [(T + i * .2, 10 if i % 2 else -14) for i in range(10)]
    ch = [Chick(160 + 290 * i, 2060, .72, i, z=7, loud=False) for i in range(3)]
    for q in ch: q.expr.set(T + .5, "angry"); q.y.k = [(0, 2400), (.8, 2400), (1.0, 2030), (9, 2030)]
    return Scene(D[5], bg=[(.6, rays((250, 60, 90), (255, 110, 120)))], actors=[p, shades(p), cs, lf, pow_(.68, 800, 1880, 1.4)] + ch, vig=0, cam=Cam((475, 1210, 1.0), (475, 1230, 1.07), shake=(.7, .95, 14)),
                 items=[big("THEN REAL DAD CAME BACK.", 0, 385, 195, until=T), big("HE WENT OUT FOR BREAD.", T, 385, 200, YELLOW), cap("(for 3 weeks.)", T + .6, 545, 70, bg=WHITE)])


def s6():
    """Face-off with the kids in the middle."""
    k = Human(KENJI, 190, 2010, 1.1, seed=.4); k.z = 3; k.at(-1, pose="arms", expr="shout", talk=9); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]; k.rot.k = [(i * .15, 5 if i % 2 else 1) for i in range(16)]
    p = Pigeon(800, 1900, 1.75, flip=True, seed=.4); p.z = 3; p.expr.set(-9, "angry"); p.flap = [(0, 9)]; p.rot.k = [(i * .15, -4 if i % 2 else 2) for i in range(16)]
    ch = [Chick(350 + 120 * i, 2040 - 20 * (i % 2), .7, i, z=6, loud=False) for i in range(3)]
    for i, q in enumerate(ch): q.flip.k = [] if False else getattr(q.flip, "k", []); q.rot.k = [(j * .3, 9 if j % 2 else -9) for j in range(9)]
    l, r = rays((30, 110, 250), (70, 150, 255)), rays((250, 140, 20), (255, 180, 60))
    def split(cv, t):
        l(cv, t); cv.save(); cv.clipPath(poly([(560, -200), (1700, -200), (1700, 2300), (400, 2300)]), doAntiAlias=True); r(cv, t); cv.restore(); cv.drawPath(poly([(560, -200), (400, 2300)], close=False), strokep(WHITE, 26))
    return Scene(D[6], bg=[(.6, split)], actors=[k, p] + ch, vig=0, cam=Cam((475, 1230, 1.1), (475, 1210, 1.0), shake=(0, .6, 12)),
                 items=[big('"MY KIDS!" "coo!"', 0, 385, 215, YELLOW), cap("(the court is a nest.)", .8, 545, 64, bg=WHITE)])


def s7():
    """Loop: same nest, two dads."""
    k = Sit(KENJI, 285, 2060, 1.0, seed=.4); k.z = 3; k.at(-1, pose="hips", expr="angry").at(2.1, pose="panic", expr="shout", talk=3); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]
    p = Pigeon(745, 1790, 1.5, flip=True, seed=.4); p.z = 3; p.expr.set(-9, "angry"); p.flap = [(2.1, 9)]
    a, b, c = Chick(120, 1770, .72, 0, z=4.5, loud=False), Chick(850, 1800, .72, 1, z=4.5, loud=False), Chick(500, 1770, .95, 2, z=4.6, loud=False)
    for i, q in enumerate((a, b, c)): q.talks = [(2.1, 9)]; q.rot.k = [(j * .4, 8 if j % 2 else -8) for j in range(14)]
    m = Cat(490, 1300, .42, acc=("glasses",), hat="santa", seed=1.0); m.z = 1; m.at(-1, expr="smug")
    br = Prop(lambda cv, t: tube(cv, (1050, 1230), (760, 1300), (380, 1310), 46, BARK, ow=9), x=0, y=0, z=.5)
    return Scene(D[7], bg=[(.9, treetop)], actors=[k, p, a, b, c, m, br] + nest(475, 1780), vig=0, cam=Cam((480, 1230, 1.06), (480, 1200, 1.0)),
                 items=[big("1 NEST. 2 DADS.", 0, 335, 230), CS(["WHO KEEPS THE KIDS?"], .9, 500, 64, bg=WHITE), CS(["A: KENJI   B: THE PIGEON"], 1.6, 605, 62, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def peep(m, t, n=4, g=.3, f0=2300):
    for i in range(n):
        d = .11; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d; f = f0 * (1 + .1 * (i % 3)) * (1 + .35 * np.sin(np.pi * u)); m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.sin(np.pi * u) * .4, t + i * .15, g)


def fall(m, t, d=.45, g=.35):
    tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d; m._add(np.sin(2 * np.pi * np.cumsum(1500 - 1150 * u) / music.SR) * np.minimum(1, (1 - u) * 8) * .4, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="jolly", bpm=224)
    m.cue("god_rest_ye", s[1], s[1] + 1.2, style="sneaky", bpm=176)
    m.cue("jingle_bells", s[1] + 1.25, s[2], style="triumph", bpm=216)
    m.cue("silent_night", s[2], s[3], style="musicbox", bpm=120)
    m.cue("carol_of_the_bells", s[3], s[3] + 1.55, style="sneaky", bpm=190)
    m.cue("we_wish_you", s[3] + 1.6, s[4], style="jolly", bpm=212)
    m.cue("joy_to_the_world", s[4], s[4] + 1.5, style="triumph", bpm=200)
    m.cue("god_rest_ye", s[5], s[5] + 1.5, style="triumph", bpm=170)
    m.cue("jingle_bells", s[5] + 1.5, s[6], style="sneaky", bpm=180, minor=True)
    m.cue("carol_of_the_bells", s[6], s[7], style="tension", bpm=230)
    m.cue("deck_the_halls", s[7], end, style="jolly", bpm=224)
    peep(m, 0, 14); peep(m, s[1] + .1, 5); m.sfx("slam", s[1] + 1.4, .6); peep(m, s[1] + 1.6, 6)
    m.sting(s[2] + 1.15, "sad", .35); purr(m, s[2] + 1.6, 1.2); peep(m, s[2] + 1.6, 2, .15)
    meow(m, s[3] + .1, .4); peep(m, s[3] + .75, 5); m.sfx("pop", s[3] + 1.6, .9); m.sting(s[3] + 1.65, "ding", .6); meow(m, s[3] + 2.3, .5); peep(m, s[3] + 1.9, 3)
    for i in range(6): m.sfx("whoosh", s[4] + i * .2, .3)
    m.sting(s[4] + 1.5, "question", .5); fall(m, s[4] + 2.05); m.sfx("boom", s[4] + 2.47, 1.0); peep(m, s[4] + 2.5, 2, .25)
    coo(m, s[5] + .15, .6); m.sfx("thud", s[5] + .68, .9); m.sfx("pop", s[5] + 1.55, .6); coo(m, s[5] + 1.8, .5); m.sting(s[5] + 2.15, "sad", .5)
    m.sfx("slam", s[6], .7); coo(m, s[6] + .5, .6, 520); coo(m, s[6] + 1.2, .6, 560)
    m.sting(s[7] + .05, "fanfare", .45); m.sting(s[7] + 1.6, "ding", .6); peep(m, s[7] + 2.1, 12, .28); coo(m, s[7] + 2.4, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep82", scenes, score, check="--check" in sys.argv)
