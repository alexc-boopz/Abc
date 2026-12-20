import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo
from ep80 import Arms, heart, hearts, carl, badge, purr, GREEN, GREEN_D

# Part 81: THIS MAN IS A CACTUS. FORMAT: Classic. The cat only hugs Carl the cactus, so Kenji becomes one.
# He gets scratched, decorated, plugged in and nested on. Then the real Carl falls on him, and with real needles he finally gets his hug.

LEAF = (60, 205, 110)
POSES["pour"] = ((250, -800), (-170, -770))
POSES["wide"] = ((260, -520), (260, -520))
SNB = Snow(90, seed=81)


class Suit(Actor):
    """Kenji inside a homemade cactus costume. Origin at the pot's base."""
    def __init__(self, x, y, s, flip=False, lights=False, pot=True, needles=0):
        super().__init__(x, y, s, flip); self.expr = Steps("neutral"); self.look = Track((0.0, 0.0)); self.arms = Steps("up")
        self.h = Human(KENJI, 0, 0, 1, seed=.4); self.h.expr, self.h.look, self.h.talks = self.expr, self.look, self.talks
        self.lights, self.pot, self.needles, self.zap, self.rips, self.top = lights, pot, needles, None, None, None

    def arm(self, sd, t):
        cur, prev, since = self.arms(t); k = smooth(since / .25)
        P = dict(up=((250, -400), (300, -400), (300, -640)), out=((260, -420), (330, -430), (400, -470)), hug=((240, -380), (300, -330), (190, -240)), flail=((260, -430), (330, -520), (340, -690)))
        q = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(P.get(prev, P["up"]), P[cur])]
        if cur == "flail": q[2] = (q[2][0] + 30 * math.sin(t * 28 + sd), q[2][1] + 24 * math.sin(t * 23))
        return [(sd * x, y) for x, y in q]

    def draw(self, cv, t):
        z = self.zap is not None and self.zap[0] <= t < self.zap[1]
        col = LEAF if not (z and int(t * 22) % 2) else (255, 250, 120); dk = shade(col, .72)
        cv.save(); cv.rotate(1.8 * math.sin(t * 2.4) + (5 * math.sin(t * 60) if z else 0))
        for sd in (-1, 1):
            a, b, c = self.arm(sd, t)
            for w, cc in ((134, INK), (112, col)):
                p = skia.Path(); p.moveTo(sd * 120, -370); p.lineTo(*a); p.quadTo(*b, *c); cv.drawPath(p, strokep(cc, w))
            draw(cv, ell(c[0], c[1] - 8, 36, 36), KENJI["skin"], w=7)
        draw(cv, rrect(-215, -960, 215, -110, 205), col, w=12)
        for x in (-130, -45, 45, 130): cv.drawPath(poly([(x, -350), (x, -150)], close=False), strokep(dk, 10))
        for x in (-110, 0, 110): cv.drawPath(poly([(x, -935 + abs(x) * .35), (x, -900 + abs(x) * .35)], close=False), strokep(dk, 10))
        r = random.Random(5)
        for i in range(16): x, y = r.uniform(-165, 165), r.uniform(-360, -150); cv.drawPath(poly([(x - 14, y - 14), (x, y), (x + 14, y - 14)], close=False), strokep((255, 255, 220), 7))
        if self.rips and t > self.rips:
            n = int(min(5, (t - self.rips) * 6))
            for i in range(n):
                for j in range(3): x = -110 + i * 46 + j * 12; cv.drawPath(poly([(x, -350 + i * 8), (x - 26, -190 + i * 8)], close=False), strokep((250, 235, 215), 8))
        draw(cv, ell(0, -600, 196, 206), shade(col, .55), w=9)
        cv.save(); cv.translate(0, -575 + 4 * math.sin(t * 2.6)); cv.scale(.98, .98); self.h._head(cv, t, self.expr(t)[0]); cv.restore()
        if self.needles:
            for i in range(self.needles):
                an = i * 2.399; q = math.sqrt((i + .5) / self.needles); x, y = 185 * q * math.cos(an), -570 + 190 * q * math.sin(an)
                if abs(abs(x) - 62) < 46 and abs(y + 595) < 56: continue
                if i % 2: x, y = 190 * q * math.cos(an), -260 + 130 * q * math.sin(an)
                dx, dy = 56 * math.cos(an), 56 * math.sin(an) - 14; cv.drawPath(poly([(x, y), (x + dx, y + dy)], close=False), strokep(INK, 13)); cv.drawPath(poly([(x, y), (x + dx, y + dy)], close=False), strokep((190, 255, 120), 6))
        if self.lights and t > self.lights:
            k = min(1, (t - self.lights) * 4)
            for j, y in enumerate((-345, -230)):
                cv.drawPath(poly([(-200, y), (0, y + 50), (200, y)], close=False), strokep((30, 40, 30), 8))
                for i in range(6):
                    x = -175 + i * 70; yy = y + 50 - abs(x) * .25 + 14; c = [(255, 60, 70), (60, 160, 255), (255, 210, 50), (255, 90, 210)][(i + j + int(t * 5)) % 4]
                    glow(cv, x, yy, 50, c, 160 if not z else 255); draw(cv, ell(x, yy, 22 * k, 26 * k), c, w=6)
            for sd in (-1, 1): draw(cv, ell(sd * 300, -330, 46 * k, 46 * k), RED if sd > 0 else (60, 160, 255), w=8)
            draw(cv, poly([((105 if a % 2 == 0 else 46) * k * math.cos(a * math.pi / 5 - math.pi / 2), -1010 + (105 if a % 2 == 0 else 46) * k * math.sin(a * math.pi / 5 - math.pi / 2)) for a in range(10)]), YELLOW, w=10)
        elif self.top is None:
            for i in range(6): a = i * math.pi / 3 + .3; draw(cv, ell(44 * math.cos(a), -985 + 40 * math.sin(a), 32, 32), (255, 90, 170), w=7)
            draw(cv, ell(0, -985, 26, 26), YELLOW, w=6)
        if z:
            for i in range(7):
                a = i * .9 + int(t * 14) * .7; x, y = 330 * math.cos(a), -560 + 420 * math.sin(a); q = poly([(x, y), (x + 60 * math.cos(a + .5), y + 60 * math.sin(a + .5)), (x + 90 * math.cos(a - .3), y + 90 * math.sin(a - .3)), (x + 190 * math.cos(a), y + 190 * math.sin(a))], close=False)
                cv.drawPath(q, strokep(INK, 26)); cv.drawPath(q, strokep((255, 255, 140), 13))
        cv.restore()
        if self.pot: draw(cv, poly([(-235, -190), (235, -190), (185, 0), (-185, 0)]), (255, 110, 70), w=12); draw(cv, rrect(-258, -225, 258, -158, 12), (255, 150, 90), w=11)


def greenhouse(cv, t):
    """Aqua glass house full of plants, snow outside, hot-pink tiles: frame 1 and the last shot."""
    sky(cv, (70, 190, 255), (200, 245, 255), 0, 1500); SNB(cv, t)
    for x, h, s in ((40, 1400, 1), (330, 1420, .8), (700, 1410, 1.1), (980, 1400, .9)): draw(cv, poly([(x - 120 * s, h), (x, h - 420 * s), (x + 120 * s, h)]), (236, 250, 255), w=0)
    for x in range(-160, 1300, 230): cv.drawPath(poly([(x, -100), (x, 1520)], close=False), strokep(WHITE, 20))
    for y in (640, 1010, 1350): cv.drawPath(poly([(-400, y), (1500, y)], close=False), strokep(WHITE, 20))
    ground(cv, 1500, (255, 80, 150), (220, 50, 120))
    for i in range(-6, 14): cv.drawPath(poly([(470 + (i - 3.5) * 150, 1500), (470 + (i - 3.5) * 320, 2000)], close=False), strokep((255, 150, 195), 7))
    for y in (1580, 1700, 1860): cv.drawPath(poly([(-400, y), (1500, y)], close=False), strokep((255, 150, 195), 7))
    for x, s, c in ((30, 1.0, (30, 160, 90)), (985, 1.15, (50, 180, 80))):
        for i in range(7): a = -2.7 + i * .38 + .04 * math.sin(t * 2 + i); ex, ey = x + 250 * s * math.cos(a), 1400 + 270 * s * math.sin(a); tube(cv, (x, 1440), (x + 110 * s * math.cos(a), 1270), (ex, ey), 46 * s, c)
        draw(cv, poly([(x - 95, 1420), (x + 95, 1420), (x + 70, 1580), (x - 70, 1580)]), YELLOW, w=10)
    string_lights(cv, t, [(-100, 600), (470, 680), (1180, 600)], sag=60)


def parlor(cv, t):
    """Violet scallop wallpaper, lemon floor."""
    sky(cv, (140, 80, 230), (170, 110, 250), 0, 1560)
    for j in range(8):
        for i in range(9): cv.drawPath(ell(-40 + i * 140 + (j % 2) * 70, 520 + j * 140, 46, 46), strokep((200, 160, 255), 10))
    ground(cv, 1540, (255, 214, 70), (240, 180, 40)); cv.drawRect(skia.Rect(-600, 1510, 1700, 1546), fillp(WHITE))
    draw(cv, ell(475, 1870, 600, 130), (70, 210, 220), w=10)


def desert(cv, t):
    """Sunset showdown: red sky, orange dunes (in a living room, if you look at the socket)."""
    sky(cv, (235, 50, 90), (255, 190, 70), 200, 1450); draw(cv, ell(475, 1240, 250, 250), (255, 240, 130), w=0)
    draw(cv, blob([(-700, 1500), (-100, 1330), (350, 1440), (800, 1330), (1500, 1480), (1500, 1700), (-700, 1700)]), (205, 60, 100), w=0)
    ground(cv, 1500, (255, 150, 60), (225, 100, 50)); string_lights(cv, t, [(-100, 640), (470, 720), (1180, 640)], sag=50)


def can(cv, t):
    draw(cv, poly([(95, -40), (245, -135), (262, -105), (95, 40)]), (60, 130, 255), w=10); draw(cv, ell(262, -125, 26, 46), (250, 210, 60), w=8); cv.drawPath(ell(-70, -60, 110, 100), strokep(INK, 40)); cv.drawPath(ell(-70, -60, 110, 100), strokep((250, 210, 60), 20))
    draw(cv, rrect(-115, -100, 115, 110, 24), (60, 130, 255), w=11); heart(cv, 0, 10, .9)


def water(t0, x0, y0, x1, y1, n=26):
    def f(cv, t):
        if t < t0: return
        for i in range(n):
            u = ((t - t0) * 2.4 + i / n) % 1; off = (i * 37) % 50 - 25; x = lerp(x0, x1, u) + off * u; y = lerp(y0, y1, u) - 120 * math.sin(math.pi * u) * .8 + off * u
            draw(cv, ell(x, y, 22, 27), (90, 200, 255), w=6)
        for i in range(12):
            u = ((t - t0) * 2 + i / 12) % 1; a = -math.pi * (i + .5) / 12; draw(cv, ell(x1 + 260 * u * math.cos(a), y1 + 230 * u * math.sin(a) + 260 * u * u, 14 * (1 - u) + 4, 14 * (1 - u) + 4), (170, 230, 255), w=5)
    return Prop(f, x=0, y=0, z=8)


def day(n, t0=0, until=99, c=WHITE, x=165):
    b = Prop(lambda cv, t: badge(cv, f"DAY {n}", 150, c, 84), x=x, y=815, s=.85, z=12); b.rot.k = [(0, -6)]; b.hidden = [(-9, t0), (until, 99)]
    return b


D = [2.6, 2.9, 2.8, 3.0, 2.8, 3.1, 2.4, 4.2]


def s0():
    """Mom waters her son."""
    k = Suit(680, 1950, 1.0); k.z = 3; k.at(-1, expr="shout", talk=9); k.arms.set(-9, "flail"); k.look.k = [(0, (-.8, -.4)), (9, (-.8, -.4))]; k.rot.k = [(i * .2, 4 if i % 2 else -3) for i in range(16)]
    m = Human(MOM, 45, 2040, 1.0, seed=.6); m.z = 5; m.at(-1, pose="pour", expr="joy", talk=9)
    c = Prop(can, x=190, y=1150, s=.95, z=7); c.rot.k = [(i * .3, 24 if i % 2 else 14) for i in range(12)]
    ca = Cat(905, 2010, .6, flip=True, hat="santa", acc=("glasses",), seed=1.0); ca.z = 6; ca.at(-1, expr="stare")
    return Scene(D[0], bg=[(.9, greenhouse)], actors=[k, m, c, ca, water(-2, 440, 1110, 670, 1270)], vig=0, cam=Cam((500, 1200, 1.12), (500, 1190, 1.0), shake=(0, .4, 12)),
                 items=[dict(big("THIS MAN IS A CACTUS.", 0, 345, 190), pop=False), dict(cap("(he wants ONE hug.)", 0, 485, 66, bg=WHITE), pop=False)])


def s1():
    """The reason is called Carl."""
    T = 1.5
    q = Prop(carl(True, True), x=640, y=1890, s=.98, z=2); q.hidden = [(T, 99)]
    c = Cat(440, 1920, .8, hat="santa", acc=("glasses",), seed=1.0); c.z = 3; c.at(-1, expr="happy"); c.rot.k = [(i * .35, 9 if i % 2 else 2) for i in range(12)]; c.hidden = [(T, 99)]
    a1 = Arms(c, (320, -330), None, 6); a1.hidden = [(T, 99)]
    k = Human(KENJI, 130, 2030, .95, seed=.4); k.z = 5; k.at(-1, pose="beg", expr="sad"); k.look.k = [(0, (.9, -.2)), (9, (.9, -.2))]; k.hidden = [(T, 99)]; k.x.k = [(0, 60), (.5, 160), (9, 160)]
    s = Suit(475, 1960, 1.1); s.z = 3; s.hidden = [(-9, T)]; s.at(-1, expr="smug").at(T + .6, expr="joy", talk=.6); s.arms.set(-9, "up"); s.arms.set(T + .6, "out"); s.y.k = [(0, 900), (T, 900), (T + .2, 1990), (T + .32, 1940), (T + .42, 1960), (9, 1960)]
    h = hearts(0, T, z=1)
    a, b = rays((255, 150, 190), (255, 190, 215)), rays((20, 150, 150), (50, 190, 180))
    return Scene(D[1], bg=[(.6, lambda cv, t: (a if t < T else b)(cv, t))], actors=[q, c, a1, k, s, h, pow_(T + .18, 475, 1450, 2.4)], vig=0, cam=Cam((475, 1220, 1.0), (475, 1220, 1.06), shake=(T + .18, T + .5, 18)),
                 items=[big("HIS CAT ONLY HUGS CARL.", 0, 385, 200, until=T), cap("(Carl is a cactus.)", .5, 545, 68, bg=WHITE, until=T), big("SO... BE CARL.", T, 385, 230, YELLOW)])


def s2():
    """The cat comes closer. With claws."""
    T = 1.25
    k = Suit(590, 1940, 1.02); k.z = 3; k.at(-1, expr="joy", talk=.9).at(T + .1, expr="shout", talk=2); k.arms.set(-9, "out"); k.arms.set(T + .1, "flail"); k.look.k = [(0, (-.9, .4)), (9, (-.9, .5))]; k.rips = T
    c = Cat(120, 1990, .85, flip=True, hat="santa", acc=("glasses",), seed=1.0); c.z = 6; c.at(-1, expr="neutral").at(T, expr="happy"); c.x.k = [(0, -80), (T - .1, 290), (9, 310)]; c.y.k = [(0, 1990), (T, 1990), (T + .2, 1850), (9, 1850)]; c.walks = [(0, T - .1)]; c.rot.k = [(0, 0), (T, 0)] + [(T + .1 + i * .09, 14 if i % 2 else 4) for i in range(17)]
    def paws(cv, t):
        if t < T + .1: return
        x, y, s = c.x(t), c.y(t), .85
        for i in range(2):
            q = 90 * math.sin(t * 34 + i * math.pi); b = (x + 235 + 12 * i, y - 235 + q); tube(cv, (x + 70, y - 150 - 40 * i), (x + 140, y - 160), b, 52, CAT_C); draw(cv, ell(b[0], b[1], 34, 30), WHITE, w=6)
            for j in (-1, 0, 1): cv.drawPath(poly([(b[0] + 26, b[1] + j * 15), (b[0] + 54, b[1] + j * 18 + 8)], close=False), strokep(INK, 7))
    sh = []
    for i in range(14):
        a = T + .15 + i * .09; q = Prop(lambda cv, t: draw(cv, poly([(-34, -10), (6, -20), (36, 6), (-8, 18)]), LEAF, w=7), x=0, y=0, z=7); q.hidden = [(-9, a), (a + .8, 99)]; q.x.k = [(a, 500), (a + .8, 60 + (i * 211) % 800)]; q.y.k = [(a, 1600), (a + .3, 1050 + 40 * (i % 6)), (a + .8, 1950)]; q.rot.k = [(a, 0), (a + .8, 500)]; sh.append(q)
    return Scene(D[2], bg=[(.85, parlor)], actors=[k, c, Prop(paws, x=0, y=0, z=8), day(1)] + sh, vig=0, cam=Cam((475, 1220, 1.0), (480, 1240, 1.1), shake=(T, 9, 9)),
                 items=[big("HE'S COMING CLOSER!", 0, 385, 200, until=T), big("SCRATCHING POST.", T, 385, 220, YELLOW)])


def s3():
    """Mom needs a tree."""
    T = 1.6
    k = Suit(520, 1960, 1.04, lights=.45); k.z = 3; k.at(-1, expr="worried").at(.5, expr="neutral").at(T, expr="shock").at(T + .95, expr="sleep"); k.arms.set(-9, "up"); k.arms.set(T, "flail"); k.arms.set(T + .95, "out"); k.zap = (T, T + .95); k.look.k = [(0, (-.7, .3)), (9, (-.7, .3))]
    m = Human(MOM, 90, 2030, .95, seed=.6); m.z = 5; m.at(-1, pose="present", expr="joy", talk=1.4).at(T - .3, pose="hold").at(T + .9, pose="cheer", expr="joy", talk=1.2)
    def plug(cv, a, b, t):
        if t > T + .7 or t < T - .35: return
        draw(cv, rrect(a[0] - 20, a[1] - 50, a[0] + 90, a[1] + 30, 12), WHITE, w=8); [cv.drawPath(poly([(a[0] + 90, a[1] - 28 + d), (a[0] + 125, a[1] - 28 + d)], close=False), strokep(INK, 11)) for d in (0, 34)]
    m.prop.set(-9, plug)
    def smoke(cv, t):
        if t < T + .95: return
        for i in range(8): u = ((t - T) * .8 + i / 8) % 1; cv.drawPath(ell(380 + i * 40 + 30 * math.sin(t * 3 + i), 1000 - 330 * u, 36 + 50 * u, 36 + 50 * u), fillp((70, 60, 80), int(190 * (1 - u))))
    def flash_(cv, t):
        if T <= t < T + .1: cv.drawRect(skia.Rect(-500, 0, 1600, 2100), fillp(WHITE, 220))
    a, b = rays((30, 110, 230), (60, 150, 255)), rays((50, 20, 90), (120, 60, 190))
    return Scene(D[3], bg=[(.6, lambda cv, t: (b if T <= t < T + .95 else a)(cv, t))], actors=[k, m, Prop(smoke, x=0, y=0, z=8), Prop(flash_, x=0, y=0, z=11), pow_(.45, 520, 1400, 2.0), day(2, until=T + .95)], vig=0, cam=Cam((475, 1200, 1.0), (475, 1210, 1.07), shake=(T, T + .95, 20)),
                 items=[big('MOM: "OUR TREE!"', 0, 385, 210, until=T), big("SHE PLUGGED HIM IN.", T, 385, 200, YELLOW), cap('"so PRETTY, honey."', T + .95, 545, 68, bg=WHITE)])


def s4():
    """The pigeon finds a home with a view."""
    T = 1.35
    k = Suit(475, 2090, 1.1); k.z = 3; k.top = "nest"; k.at(-1, expr="neutral").at(.6, expr="angry").at(T, expr="worried", talk=1.4); k.look.k = [(0, (0, -.9)), (9, (0, -.9))]
    def nest(cv, t):
        r = random.Random(4); draw(cv, blob([(-240, -60), (-200, 40), (0, 80), (200, 40), (240, -60), (0, -30)]), (190, 120, 60), w=11)
        for i in range(26): x, y = r.uniform(-215, 215), r.uniform(-35, 45); cv.drawPath(poly([(x - 40, y - r.uniform(-18, 18)), (x + 40, y + r.uniform(-18, 18))], close=False), strokep((240, 190, 100), 8))
    n = Prop(nest, x=475, y=1060, s=1.0, z=6); n.y.k = [(0, 620), (.25, 1060), (9, 1060)]
    p = Pigeon(475, 1060, 1.05, seed=.4); p.z = 5; p.x.k = [(0, 1100), (.5, 475), (T, 475), (T + .3, 300), (9, 300)]; p.y.k = [(0, 700), (.5, 1050), (9, 1050)]; p.flap = [(0, .55), (T, T + .35)]; p.flip.set(-9, True)
    def chicks(cv, t):
        if t < T: return
        for i, x in enumerate((480, 580, 680)):
            u = ease_out_back(min(1, max(0, t - T - .12 * i) * 5)); y = 1040 - 14 * abs(math.sin(t * 11 + i)); cv.save(); cv.translate(x, y); cv.scale(u, u)
            draw(cv, ell(0, -42, 46, 44), YELLOW, w=8); [draw(cv, ell(d * 15, -54, 7, 8), INK, w=0) for d in (-1, 1)]; op = 10 + 8 * math.sin(t * 22 + i); draw(cv, poly([(-12, -40), (12, -40), (0, -40 + op + 8)]), (255, 120, 40), w=5); draw(cv, poly([(-48, -18), (-30, -34), (-10, -20), (10, -34), (30, -20), (48, -18), (36, 12), (-36, 12)]), WHITE, w=7); cv.restore()
    return Scene(D[4], bg=[(.6, rays((250, 110, 60), (255, 150, 90)))], actors=[k, p, Prop(chicks, x=0, y=0, z=5.5), n, day(3, x=800)], vig=0, cam=Cam((475, 1210, 1.0), (475, 1180, 1.07), shake=(.2, .4, 12)),
                 items=[big("THE PIGEON MOVED IN.", 0, 385, 200, until=T), big("WITH 3 KIDS.", T, 385, 230, YELLOW), dict(cap('"they call me DAD."', T + .6, 1470, 72, bg=WHITE))])


def s5():
    """High noon. The real Carl."""
    T = 1.75
    q = Prop(carl(True, True), x=230, y=1900, s=.95, z=5); q.rot.k = [(0, 0), (T - .35, -4), (T, 30), (9, 30)]; q.x.k = [(0, 210), (T - .35, 200), (T, 140), (9, 140)]
    k = Suit(750, 1960, .98, flip=True); k.z = 3; k.at(-1, expr="intense").at(T - .3, expr="shock").at(T, expr="shout", talk=2); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]; k.arms.set(T, "flail"); k.rot.k = [(0, 0), (T, 0), (T + .12, 7), (9, 6)]
    c = Cat(475, 1640, .5, hat="santa", acc=("glasses",), seed=1.0); c.z = 1; c.at(-1, expr="stare"); c.look.k = [(0, (-1, 0)), (.7, (1, 0)), (1.3, (-1, 0)), (9, (1, 0))]
    def weed(cv, t):
        r = random.Random(2)
        for i in range(12): a = r.uniform(0, 6.3); cv.drawPath(ell(22 * math.cos(a), 22 * math.sin(a), 62 - i * 3, 46 + i), strokep((150, 90, 40), 7))
    w = Prop(weed, x=0, y=1860, z=6); w.x.k = [(0, -80), (T, 1100), (9, 1400)]; w.rot.k = [(0, 0), (T, 900), (9, 1400)]; w.y.k = [(i * .25, 1890 if i % 2 else 1810) for i in range(12)]
    fl = []
    for i in range(16):
        a = T + (i % 4) * .04; qn = Prop(lambda cv, t: (cv.drawPath(poly([(-40, 0), (40, 0)], close=False), strokep(INK, 15)), cv.drawPath(poly([(-40, 0), (40, 0)], close=False), strokep((190, 255, 120), 7))), x=0, y=0, z=8); an = i * .4; qn.hidden = [(-9, a), (a + .8, 99)]; qn.x.k = [(a, 620), (a + .8, 620 + 800 * math.cos(an))]; qn.y.k = [(a, 1350), (a + .8, 1350 + 800 * math.sin(an))]; qn.rot.k = [(a, 0), (a + .8, 400)]; fl.append(qn)
    return Scene(D[5], bg=[(.8, desert)], actors=[c, k, q, w, pow_(T, 600, 1350, 2.6)] + fl, vig=0, cam=Cam((475, 1220, 1.0), (500, 1230, 1.1), shake=(T, T + .6, 30)),
                 items=[big("THEN CARL SAW HIM.", 0, 385, 210, until=T), cap('"1 cactus per HOUSE."', .7, 545, 66, bg=WHITE, until=T), big("CARL HUGGED HIM.", T, 385, 220, RED)])


def s6():
    """Now with real needles."""
    k = Suit(475, 2300, 1.42, needles=90); k.z = 3; k.at(-1, expr="shock").at(1.1, expr="sad", talk=1.2); k.rot.k = [(i * .05, 1.6 if i % 2 else -1.6) for i in range(22)] + [(1.15, 0), (9, 0)]
    c = Cat(820, 2160, .8, flip=True, hat="santa", acc=("glasses",), seed=1.0); c.z = 5; c.at(-1, expr="stare").at(1.5, expr="happy"); c.x.k = [(0, 1300), (1.0, 1300), (1.5, 810), (9, 780)]; c.walks = [(1.0, 1.5)]
    return Scene(D[6], bg=[(.6, rays((240, 40, 70), (255, 90, 100)))], actors=[k, c], vig=0, cam=Cam((475, 1230, 1.12), (475, 1220, 1.0), shake=(0, .5, 16)),
                 items=[big("NOW HE'S A REAL CACTUS.", 0, 385, 190), cap("(so the cat looked twice.)", 1.2, 545, 62, bg=WHITE)])


def s7():
    """Loop: the greenhouse. He finally gets the hug."""
    k = Suit(680, 1950, 1.0, needles=60); k.z = 3; k.at(-1, expr="joy", talk=2.4).at(3.3, expr="shout", talk=2); k.arms.set(-9, "hug"); k.arms.set(3.3, "flail"); k.look.k = [(0, (-.8, .5)), (9, (-.8, -.2))]
    c = Cat(430, 1970, .86, flip=True, hat="santa", acc=("glasses",), seed=1.0); c.z = 5; c.at(-1, expr="happy"); c.rot.k = [(i * .4, 11 if i % 2 else 5) for i in range(14)]
    q = Prop(carl(True, True), x=95, y=1650, s=.5, z=1); q.rot.k = [(0, -6), (9, -6)]
    def tear(cv, t):
        for sd in (-1, 1):
            u = (t * .9 + .4 * sd) % 1; draw(cv, ell(680 + sd * 78, 1370 + 190 * u, 15, 20), (90, 200, 255), w=6)
    m = Human(MOM, 45, 2040, 1.0, seed=.6); m.z = 7; m.at(-1, pose="pour", expr="joy", talk=9); m.x.k = [(0, -500), (2.6, -500), (3.2, 45), (9, 45)]
    w = Prop(can, x=190, y=1150, s=.95, z=8); w.x.k = [(0, -370), (2.6, -370), (3.2, 190), (9, 190)]; w.rot.k = [(3.1, -10), (3.4, 20), (9, 20)]
    return Scene(D[7], bg=[(.9, greenhouse)], actors=[q, k, c, Arms(c, None, (-330, -320), 6), Prop(tear, x=0, y=0, z=4), hearts(0, z=2), m, w, water(3.35, 440, 1110, 670, 1270)], vig=0, cam=Cam((500, 1200, 1.1), (500, 1190, 1.02)),
                 items=[big("HE GOT THE HUG.", 0, 335, 230), dict(CS(['"ow. ow. WORTH IT."'], .7, 480, 66, bg=WHITE), until=2.2), CS(["YOU MUST HUG ONE:", "THE CAT or CARL?"], 2.2, 525, 58, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def drip(m, t, d=1.2, g=.25):
    r = np.random.default_rng(4); n = int(d * music.SR); x = r.standard_normal(n); x = x - np.convolve(x, np.ones(6) / 6, "same"); m._add(x * np.sin(np.pi * np.arange(n) / n) * .4, t, g)


def zap(m, t, d=.95, g=.4):
    tt = np.arange(int(d * music.SR)) / music.SR; s = np.sign(np.sin(2 * np.pi * 110 * tt)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 23 * tt))); m._add(s * .3 + np.random.default_rng(1).standard_normal(len(tt)) * .12, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="jolly", bpm=216)
    m.cue("silent_night", s[1], s[1] + 1.4, style="musicbox", bpm=170)
    m.cue("joy_to_the_world", s[1] + 1.6, s[2], style="triumph", bpm=210)
    m.cue("god_rest_ye", s[2], s[2] + 1.2, style="sneaky", bpm=180)
    m.cue("jingle_bells", s[2] + 1.25, s[3], style="jolly", bpm=236)
    m.cue("deck_the_halls", s[3], s[3] + 1.55, style="musicbox", bpm=200)
    m.cue("deck_the_halls", s[3] + 2.5, s[4], style="sneaky", bpm=170, minor=True)
    m.cue("jingle_bells", s[4], s[5], style="sneaky", bpm=204)
    m.cue("carol_of_the_bells", s[5], s[5] + 1.7, style="tension", bpm=150)
    m.cue("carol_of_the_bells", s[6], s[7], style="triumph", bpm=210)
    m.cue("we_wish_you", s[7], end, style="jolly", bpm=216)
    drip(m, 0, 2.5, .3); m.sfx("pop", .1, .5); meow(m, 1.6, .4)
    purr(m, s[1] + .2, 1.1); m.sting(s[1] + .6, "sad", .35); m.sfx("slam", s[1] + 1.68, .9); m.sting(s[1] + 2.1, "ding", .6)
    for i in range(9): m.sfx("scratch", s[2] + 1.35 + i * .15, .55)
    meow(m, s[2] + 1.3, .5)
    m.sting(s[3] + .45, "chime", .7); zap(m, s[3] + 1.6); m.sfx("boom", s[3] + 1.6, .7); m.sting(s[3] + 2.6, "ding", .6)
    m.sfx("thud", s[4] + .25, .7); coo(m, s[4] + .6, .5)
    for i in range(3): m.sfx("pop", s[4] + 1.35 + .12 * i, .6)
    coo(m, s[4] + 2.0, .4); m.sting(s[4] + 1.95, "sad", .3)
    m.sfx("wind", s[5] + .1, .5); m.sfx("boom", s[5] + 1.75, 1.0); m.sfx("slam", s[5] + 1.78, 1.0); m.sting(s[5] + 2.2, "sad", .6)
    m.sfx("slam", s[6], .7); meow(m, s[6] + 1.5, .6)
    purr(m, s[7] + .2, 2.2); meow(m, s[7] + .3, .5); m.sting(s[7] + .1, "fanfare", .5); m.sting(s[7] + 2.2, "ding", .6); drip(m, s[7] + 3.3, .9, .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep81", scenes, score, check="--check" in sys.argv)
