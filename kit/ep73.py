import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep69 import Bird

# Part 73: THEY'RE EATING HIS HOUSE. FORMAT: You decide. The town has no bread left, and Kenji just moved into a
# gingerbread house ($0 rent). The house gets eaten live: real bites are cut out of the walls (skia path ops).
# Vote: one piece is left, A = save it, B = eat it.

GING, GINGD, ICE, CHOC = (214, 130, 66), (172, 92, 42), (255, 250, 244), (92, 48, 40)
GUM = [(255, 80, 110), (90, 220, 130), (255, 214, 70), (90, 180, 255), (200, 120, 255)]
POSES["grab"] = ((150, -470), (120, -450)); POSES["hug"] = ((90, -380), (90, -380)); POSES["sill"] = ((235, -520), (235, -520))
SN, SN2 = Snow(80, seed=73), Snow(60, seed=74, near=True)


# ---------------------------------------------------------------- the house
def cut(path, bites, t):
    for t0, x, y, r in bites:
        if t < t0: continue
        for a, q in ((0, .72), (1.3, .6), (2.5, .62), (3.8, .6), (5.1, .62)):
            path = skia.Op(path, ell(x + r * .55 * math.cos(a), y + r * .55 * math.sin(a), r * q, r * q), skia.PathOp.kDifference_PathOp) or path
    return path


def icing(cv, x0, x1, y, n=9, d=44):
    w = (x1 - x0) / n; p = skia.Path(); p.moveTo(x0, y - 22); p.lineTo(x1, y - 22); p.lineTo(x1, y)
    for i in range(n): xx = x1 - i * w; p.cubicTo(xx, y + d * (1 + .5 * (i % 2)), xx - w, y + d * (1 + .5 * (i % 2)), xx - w, y)
    p.close(); draw(cv, p, ICE, w=8)


def house_(cv, t, who=None, bites=(), last=False):
    """Gingerbread house, 800 wide, origin at the bottom centre. `who` leans out of the window."""
    if last: wall = blob([(-290, -190), (-330, -420), (-270, -700), (-60, -745), (200, -730), (300, -560), (280, -260), (120, -150), (-120, -165)]); roof = None
    else: wall = rrect(-380, -740, 380, 0, 10); roof = poly([(-470, -700), (0, -1120), (470, -700)])
    wall = cut(wall, bites, t)
    draw(cv, wall, GING, w=12)
    cv.save(); cv.clipPath(wall, doAntiAlias=True)
    r = random.Random(4)
    for i in range(46): cv.drawCircle(r.uniform(-380, 380), r.uniform(-740, 0), r.uniform(5, 11), fillp(GINGD, 150))
    cv.drawPath(rrect(-380, -60, 380, 10, 0), fillp(ICE))
    if not last:
        for i in range(9): draw(cv, ell(-340 + i * 85, -95, 30, 26), GUM[i % 5], w=7)
    cv.restore(); draw(cv, wall, None, w=12)
    if roof:
        roof = cut(roof, bites, t); draw(cv, roof, CHOC, w=12); cv.save(); cv.clipPath(roof, doAntiAlias=True)
        for j in range(3):
            for i in range(-6, 7): draw(cv, ell(i * 84 + 42 * (j % 2), -770 - j * 110, 26, 22), GUM[(i + j) % 5], w=6)
        icing(cv, -470, 470, -705, 11); cv.restore(); draw(cv, roof, None, w=12)
    win = rrect(-205, -650, 205, -290, 26); draw(cv, win, (70, 30, 50), w=0)
    cv.drawPath(win, strokep(INK, 48)); cv.drawPath(win, strokep(ICE, 30))
    if who:
        cv.save(); cv.clipRect(skia.Rect(-700, -1500, 700, -290)); who.render(cv, t); cv.restore()
    draw(cv, rrect(-262, -306, 262, -244, 26), ICE, w=10)
    for i in range(5): draw(cv, ell(-190 + i * 95, -250, 24, 22), GUM[i], w=6)


def House(x, y, s, z=3, who=None, bites=(), last=False): return Prop(lambda cv, t: house_(cv, t, who, bites, last), x=x, y=y, s=s, z=z)


def chunk(k=0, r=60):
    def f(cv, t):
        p = poly([(-r, -r * .5), (-r * .2, -r * .9), (r * .8, -r * .6), (r, r * .3), (r * .3, r * .3), (r * .2, r * .8), (-r * .8, r * .6)])
        draw(cv, p, GING, w=8); cv.drawPath(poly([(-r * .6, -r * .35), (-r * .1, -r * .1), (r * .5, -r * .3)], close=False), strokep(ICE, 13)); draw(cv, ell(r * .1, r * .18, 15, 14), GUM[k % 5], w=5)
    return f


def inhand(k, r=74):
    def f(cv, a, b, t):
        cv.save(); cv.translate(*a); cv.rotate(8 * math.sin(t * 16)); chunk(k, r)(cv, t); cv.restore(); draw(cv, ell(a[0], a[1] + 24, 28, 28), (255, 222, 196), w=6)
    return f


def fly(n, x, y, t0=0, spread=520, up=620, seed=1, z=8):
    out = []; r = random.Random(seed)
    for i in range(n):
        vx, vy = r.uniform(-spread, spread), r.uniform(-up, -up * .4); q = Prop(chunk(i, r.uniform(26, 52)), x=x, y=y, z=z)
        if t0 > 0: q.hidden = [(-9, t0)]
        pre = .16 if t0 == 0 else 0
        q.x.k = [(t0 + j * .12, x + vx * (j * .12 + pre) * 1.3) for j in range(14)]; q.y.k = [(t0 + j * .12, y + vy * (j * .12 + pre) * 1.5 + 900 * (j * .12 + pre) ** 2) for j in range(14)]
        q.rot.k = [(t0, 0), (t0 + 1.6, r.uniform(-700, 700))]; out.append(q)
    return out


# ---------------------------------------------------------------- sets
def cane(cv, x, y, h=420):
    p = skia.Path(); p.moveTo(x, y); p.lineTo(x, y - h); p.cubicTo(x, y - h - 130, x + 130, y - h - 130, x + 130, y - h)
    cv.drawPath(p, strokep(INK, 58)); cv.drawPath(p, strokep(WHITE, 42)); q = strokep(RED, 42, cap=False); q.setPathEffect(skia.DashPathEffect.Make([34, 34], 0)); cv.drawPath(p, q)


def village(a=(120, 110, 240), b=(255, 190, 200), g=(225, 232, 255)):
    def f(cv, t):
        sky(cv, a, b, 100, 1650)
        for i, (x, y, r) in enumerate(((80, 1560, 330), (620, 1600, 420), (1120, 1540, 320))): cv.drawCircle(x, y + 60, r, fillp(shade(b, .92 - .05 * i)))
        cane(cv, 20, 1700, 520); cane(cv, 930, 1700, 560); SN(cv, t); ground(cv, 1660, WHITE, g); snow_piles(cv, 1680)
    return f


def inside(cv, t):
    """Inside: walls of gingerbread, a door-shaped hole with a bite rim, blue snow outside."""
    sky(cv, (235, 152, 84), (206, 116, 56), 0, 1650)
    r = random.Random(9)
    for i in range(60): cv.drawCircle(r.uniform(-200, 1300), r.uniform(200, 1640), 9, fillp(GINGD, 130))
    icing(cv, -200, 1300, 640, 13, 60)
    hole = skia.Op(rrect(430, 760, 900, 1700, 20), skia.Path(), skia.PathOp.kUnion_PathOp)
    for x, y, q in ((430, 860, 60), (425, 1010, 70), (430, 1200, 64), (428, 1390, 70), (900, 900, 66), (905, 1080, 60), (898, 1270, 72), (560, 762, 70), (720, 758, 66), (840, 766, 60)): hole = skia.Op(hole, ell(x, y, q, q), skia.PathOp.kUnion_PathOp)
    draw(cv, hole, (90, 190, 250), w=12); cv.save(); cv.clipPath(hole, doAntiAlias=True); sky(cv, (60, 150, 240), (190, 236, 255), 760, 1600); ground(cv, 1500, WHITE, (220, 236, 255)); SN(cv, t); cv.restore()
    draw(cv, ell(200, 980, 110, 110), ICE, w=10); text(cv, "HOME", 200, 950, 70, RED); text(cv, "$0 RENT", 200, 1020, 50, INK)
    ground(cv, 1650, (255, 120, 140), (210, 70, 110))


# ---------------------------------------------------------------- scenes
BITES = [(-9, -390, -560, 120), (-9, 390, -420, 130), (-9, -400, -200, 90), (-9, 300, -860, 110), (-9, -330, -850, 80)]


def eat_scene(dur, items, last=False, cam=None, grow=True):
    k = Human(KENJI, 0, -90, .92, seed=.9); k.at(-1, pose="sill" if last else "panic", expr="shout" if not last else "worried", talk=9)
    k.rot.k = [(i * .13, 3 if i % 2 else -3) for i in range(40)]
    b = BITES + ([(.45, 385, -640, 110), (.95, -390, -370, 110), (1.4, 120, -1080, 120)] if grow else [])
    if last: b = [(-9, -330, -600, 70), (-9, 310, -420, 60), (-9, 60, -770, 60)]
    h = House(485, 1745, .98, who=k, bites=b, last=last)
    h.rot.k = [(i * .2, .8 if i % 2 else -.8) for i in range(26)]
    m = Human(MOM, 95, 1890, .8, seed=.2); m.z = 6; m.at(-1, pose="grab", expr="joy", talk=9); m.prop.set(-1, inhand(0)); m.look.k = [(0, (1, -.4)), (9, (1, -.4))]
    g = Human(GERALD, 900, 1890, .8, flip=True, seed=.5); g.z = 6; g.at(-1, pose="grab", expr="neutral", talk=9); g.prop.set(-1, inhand(3))
    c = Cat(500, 1900, .56, hat="santa", seed=1.0); c.z = 7; c.at(-1, expr="happy" if not last else "stare")
    return Scene(dur, bg=[(.85, village())], fg=[SN2], actors=[h, m, g, c] + fly(6, 160, 1180, seed=3) + fly(6, 820, 1300, seed=5) + (fly(5, 840, 1130, .45, seed=7) + fly(5, 100, 1390, .95, seed=8) if grow else []),
                 vig=10, cam=cam or Cam((485, 1170, 1.1), (485, 1160, 1.0), shake=(0, .35, 12)), items=items)


def s0():
    return eat_scene(2.2, [dict(big("THEY'RE EATING HIS HOUSE.", 0, 345, 165), pop=False), dict(cap("(he is still INSIDE.)", 0, 490, 66, bg=WHITE), pop=False)])


def s1():
    """Why he lives in a cookie."""
    T = 1.35
    k = Human(KENJI, 300, 1890, 1.0, seed=.4); k.z = 5; k.at(-1, pose="cheer", expr="joy", talk=1.2).at(T, pose="shrug", expr="smug", talk=1.2); k.x.k = [(0, 180), (.25, 310), (.35, 300)]
    def sold(cv, t): cv.rotate(4 * math.sin(t * 5)); draw(cv, rrect(-170, -110, 170, 90, 12), WHITE, w=10); text(cv, "RENT: $0", 0, -40, 84, RED); text(cv, "(town has no bread)", 0, 45, 36, INK); 
    return Scene(2.6, bg=[(.85, village((255, 120, 90), (255, 226, 130), (255, 236, 220)))], fg=[SN2], actors=[House(690, 1720, .7, z=2), k, Prop(sold, x=700, y=1640, z=6)], vig=10, cam=Cam((480, 1180, 1.0), (470, 1180, 1.08)),
                 items=[big("\"NO RENT! IT'S A COOKIE!\"", 0, 385, 155, until=T), big("\"what could go WRONG?\"", T, 385, 160, YELLOW)])


def s2():
    """Gerald ate the door."""
    T = 1.3
    k = Human(KENJI, 190, 1930, .95, seed=.9); k.z = 6; k.at(-1, pose="point", expr="shout", talk=1.2).at(T, pose="panic", expr="shock"); k.x.k = [(0, 60), (.2, 200), (.3, 190)]
    g = Human(GERALD, 690, 1800, 1.0, flip=True, seed=.3); g.z = 4; g.at(-1, pose="grab", expr="neutral", talk=.01).at(T, pose="grab", expr="smile", talk=1.3); 
    def knob(cv, a, b, t):
        cv.save(); cv.translate(a[0], a[1]); cv.rotate(6 * math.sin(t * 14)); draw(cv, poly([(-90, -110), (40, -130), (70, -20), (90, 70), (-20, 90), (-100, 40)]), CHOC, w=9); draw(cv, ell(10, -10, 34, 34), (255, 206, 60), w=9); cv.restore(); draw(cv, ell(a[0], a[1] + 50, 30, 30), GERALD["skin"], w=6)
    g.prop.set(-1, knob)
    return Scene(2.6, bg=[(.9, inside)], actors=[g, k], vig=15, cam=Cam((480, 1180, 1.0), (500, 1180, 1.08), shake=(0, .2, 10)),
                 items=[big("WHO ATE THE DOOR?!", 0, 385, 175, until=T), big("GERALD: \"what door?\"", T, 385, 165, YELLOW)])


def star(cx, cy, r): return poly([(cx + r * (1 if a % 2 == 0 else .46) * math.sin(a * math.pi / 5), cy - r * (1 if a % 2 == 0 else .46) * math.cos(a * math.pi / 5)) for a in range(10)])


def s3():
    """Mom reviews the chimney."""
    T = 1.2
    m = Human(MOM, 440, 1960, 1.15, seed=.2); m.z = 3; m.at(-1, pose="grab", expr="neutral", talk=1.1).at(T, pose="grab", expr="joy", talk=1.5); m.prop.set(-1, inhand(1, 120)); m.rot.k = [(i * .2, 2 if i % 2 else -2) for i in range(16)]
    def stars_(cv, t):
        for i in range(5):
            k = ease_out_back(min(1, max(0, (t - .35 - i * .12) / .2)))
            if k > .15: draw(cv, star(140 + i * 160, 620, 78 * k), YELLOW if i < 2 else (110, 120, 110), w=9)
    return Scene(2.5, bg=[(.5, rays((70, 200, 110), (120, 235, 140)))], actors=[m], fg=[stars_], vig=15, cam=Cam((460, 1180, 1.0), (460, 1170, 1.1)),
                 items=[big("MOM: \"too much ginger.\"", 0, 385, 155, until=T), big("SHE ATE THE CHIMNEY.", T, 385, 165, YELLOW)])


def s4():
    """The cat guards the wall. The cat licks the glue."""
    T = 1.3
    c = Cat(330, 1880, 1.15, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare").at(T, expr="happy"); c.rot.k = [(0, 0), (T, 0)] + [(T + .12 * i, 9 if i % 2 else 3) for i in range(1, 14)]
    h = House(760, 1740, .98, z=2, bites=[(T + .5, -385, -520, 110)]); h.rot.k = [(0, 0), (T + .55, 0), (T + .8, 5), (T + 1.0, 4), (T + 1.5, 13)]
    def tongue(cv, t):
        if t < T: return
        a = 24 * math.sin(t * 26); draw(cv, blob([(-30, 0), (30, 0), (46, 70 + a), (0, 112 + a), (-40, 70 + a)]), (255, 110, 140), w=8)
    tg = Prop(tongue, x=340, y=1535, s=1.0, z=7)
    def night(cv, t):
        sky(cv, (14, 30, 110), (60, 120, 220), 100, 1600); stars(cv, t, 60); moon(cv, 160, 760, 80); SN(cv, t); ground(cv, 1640, (200, 224, 255), (120, 160, 230))
    return Scene(2.9, bg=[(.85, night)], fg=[SN2], actors=[h, c, tg] + fly(4, 420, 1250, T + .5, seed=12), vig=25, cam=Cam((480, 1180, 1.0), (440, 1220, 1.1), shake=(T + .5, T + 1.5, 9)),
                 items=[big("THE CAT IS ON GUARD.", 0, 385, 170, until=T), big("HE LICKED THE GLUE.", T, 385, 170, YELLOW)])


BD = Bird(0, 0, .8); BD.expr.set(-1, "angry")


def truck(cv, t):
    """Faces left. Origin: bottom middle."""
    draw(cv, rrect(-130, -400, 430, -80, 130), WHITE, w=12); cv.save(); cv.clipPath(rrect(-130, -400, 430, -80, 130), doAntiAlias=True)
    for x, y, r in ((10, -360, 60), (330, -130, 70), (390, -330, 50)): cv.drawCircle(x, y, r, fillp((60, 50, 70)))
    cv.restore(); text(cv, "MILK", 170, -240, 170, (40, 120, 240))
    draw(cv, blob([(-390, -60), (-396, -230), (-330, -400), (-200, -420), (-110, -400), (-110, -60)]), (255, 70, 110), w=12)
    draw(cv, rrect(-350, -370, -170, -210, 18), (160, 230, 255), w=9); cv.save(); cv.clipRect(skia.Rect(-350, -500, -165, -212)); cv.translate(-255, -170); cv.scale(-.9, .9); BD.render(cv, t); cv.restore()
    draw(cv, rrect(-410, -90, 440, -50, 8), (70, 60, 90), w=9)
    for x in (-270, 60, 320): cv.save(); cv.translate(x, -40); cv.rotate(-t * 700); draw(cv, ell(0, 0, 66, 66), (50, 44, 60), w=9); draw(cv, ell(0, 0, 26, 26), (230, 230, 240), w=6); cv.drawPath(poly([(0, -24), (0, 24)], close=False), strokep(INK, 6)); cv.restore()


def s5():
    """The pigeon drives a milk truck."""
    T = 1.25
    k = Human(KENJI, 0, -90, .92, seed=.9); k.at(-1, pose="panic", expr="shock", talk=9); k.look.k = [(0, (1, .3)), (9, (1, .3))]
    h = House(330, 1745, .9, z=2, who=k, bites=BITES)
    base = h.f
    def soggy(cv, t):
        if t > T: u = smooth((t - T) / 1.2); cv.scale(1 + .14 * u, 1 - .3 * u); cv.skew(.05 * math.sin(t * 7) * u, 0)
        base(cv, t)
    h.f = soggy
    tr = Prop(truck, x=1500, y=1800, s=.98, z=5); tr.x.k = [(0, 1400), (.4, 960), (T, 690), (T + .15, 730)]; tr.rot.k = [(0, 0), (T, 0), (T + .12, -7), (T + .4, -3)]
    def milk(cv, t):
        if t < T: return
        u = t - T; y = 1700 - 420 * math.exp(-u * 4.5) + 30 * math.sin(u * 5)
        p = skia.Path(); p.moveTo(-600, 2600); p.lineTo(-600, y)
        for i in range(13): x = -600 + i * 190; p.quadTo(x + 95, y - 70 * math.sin(t * 6 + i * 1.7), x + 190, y)
        p.lineTo(1900, 2600); p.close(); draw(cv, p, (252, 252, 255), w=12)
        r = random.Random(6)
        for i in range(26):
            vx, vy = r.uniform(-900, 900), r.uniform(-1500, -500); x, yy = 480 + vx * u, 1560 + vy * u + 1900 * u * u
            if yy < 1700: draw(cv, ell(x, yy, r.uniform(14, 42), r.uniform(14, 42)), WHITE, w=7)
    return Scene(2.9, bg=[(.85, village((255, 70, 150), (255, 200, 120), (255, 220, 230)))], actors=[h, tr, Prop(milk, x=0, y=0, z=7), pow_(T, 520, 1500, 1.5)], vig=15, cam=Cam((500, 1170, 1.0), (440, 1170, 1.08), shake=(T, T + .5, 26)),
                 items=[big("NOT THE MILK TRUCK!", 0, 385, 175, until=T), big("*SPLASH*", T, 385, 230, YELLOW, until=T + .55), big("HE LIVES IN CEREAL NOW.", T + .55, 385, 155)])


def s6():
    """Dark. Hungry eyes. One piece left, and it smells good."""
    T = 1.4
    k = Human(KENJI, 450, 1960, 1.15, seed=.9); k.z = 4; k.at(-1, pose="hug", expr="worried").at(T, pose="hug", expr="smug", talk=1.3); k.look.k = [(0, (-1, 0)), (.5, (1, 0)), (1.0, (-1, 0)), (T, (0, 1)), (3, (0, 1))]
    def hug(cv, a, b, t):
        cv.save(); cv.translate(0, -300); chunk(0, 150)(cv, t); cv.restore()
        for h in (a, b): draw(cv, ell(h[0], h[1] + 40, 32, 32), KENJI["skin"], w=6)
    k.prop.set(-1, hug)
    def dark(cv, t):
        sky(cv, (40, 10, 70), (110, 24, 90), 200, 1800)
        for i, (x, y, s) in enumerate(((110, 760, 1), (830, 720, 1.1), (60, 1090, .8), (900, 1060, .9), (470, 660, .8), (120, 1420, 1), (850, 1400, 1.1))):
            if t < .1 * i: continue
            bl = .1 if (t * 1.1 + i * .37) % 1.6 < .1 else 1
            for sd in (-1, 1): draw(cv, ell(x + sd * 48 * s, y, 38 * s, 44 * s * bl), (255, 240, 130), w=0); draw(cv, ell(x + sd * 48 * s + (470 - x) * .03, y, 15 * s, 20 * s * bl), INK, w=0)
            cv.drawPath(poly([(x - 30, y + 80), (x, y + 96), (x + 30, y + 80)], close=False), strokep((255, 140, 160), 9))
    return Scene(2.7, bg=[(.6, dark)], actors=[k], vig=50, cam=Cam((465, 1190, 1.0), (460, 1200, 1.12)),
                 items=[big("1 PIECE LEFT.", 0, 385, 210, until=T), big("\"...it DOES smell good.\"", T, 385, 155, YELLOW)])


def s7():
    """Loop: frame-1 village, one wall left. Vote."""
    return eat_scene(4.3, [big("SAVE IT... OR EAT IT?", 0, 345, 165), CS(["A: SAVE THE HOUSE", "B: TAKE A BITE"], .9, 560, 70, bg=YELLOW)], last=True, grow=False, cam=Cam((485, 1110, 1.0), (485, 1100, 1.06)))


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def crunch(m, t, g=.6):
    for j in range(3):
        n = int(.07 * music.SR); tt = np.arange(n) / music.SR; m._add(m.rng.standard_normal(n) * np.exp(-tt * 55) * .5, t + j * .075, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="triumph", bpm=212)
    m.cue("we_wish_you", s[1], s[2], style="jolly", bpm=206)
    m.cue("god_rest_ye", s[2], s[3], style="sneaky", bpm=180)
    m.cue("deck_the_halls", s[3], s[4], style="musicbox", bpm=176)
    m.cue("silent_night", s[4], s[4] + 1.3, style="sneaky", bpm=160)
    m.cue("jingle_bells", s[4] + 1.35, s[5], style="sneaky", bpm=190, minor=True)
    m.cue("carol_of_the_bells", s[5], s[5] + 1.25, style="tension", bpm=220)
    m.cue("joy_to_the_world", s[5] + 1.5, s[6], style="triumph", bpm=186)
    m.cue("silent_night", s[6], s[7], style="musicbox", bpm=130, minor=True)
    m.cue("jingle_bells", s[7], end, style="triumph", bpm=212)
    for t in (.05, .45, .95, 1.4): crunch(m, t, .7)
    m.sting(s[1] + .2, "chime", .5); m.sting(s[2] + 1.35, "ding", .5); crunch(m, s[2] + 1.9); crunch(m, s[3] + .1)
    for i in range(5): m.sfx("pop", s[3] + .35 + i * .12, .6)
    crunch(m, s[3] + 1.5); crunch(m, s[3] + 1.95); meow(m, s[4] + .3, .35)
    for i in range(6): m.sfx("pop", s[4] + 1.4 + i * .22, .4)
    crunch(m, s[4] + 1.8, .8); m.sfx("thud", s[4] + 1.9, .7)
    m.sfx("boom", s[5] + 1.25, 1.0); m.sfx("slam", s[5] + 1.26, .9); m.sfx("wind", s[5] + 1.3, .8)
    m.sfx("scratch", s[6] + 1.35, .5); m.sting(s[7] + .95, "question", .6); crunch(m, s[7] + .3); crunch(m, s[7] + 2.4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep73", scenes, score, check="--check" in sys.argv)
